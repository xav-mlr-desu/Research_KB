#!/usr/bin/env python3
"""Strict schema, referential integrity, FTS5, and secret-hygiene validator for Research_KB v2.0."""

from __future__ import annotations

import gzip
import json
import re
import sqlite3
import sys
from pathlib import Path
from typing import Any

import yaml

KB_ROOT = Path(__file__).resolve().parents[1]
if str(KB_ROOT) not in sys.path:
    sys.path.insert(0, str(KB_ROOT))
TOOLS_DIR = KB_ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from schema import (  # noqa: E402
    ASSETS,
    CONTENT_GENRES,
    CURATION_TIERS,
    DATA_TIERS,
    ECONOMIC_L1,
    ECONOMIC_L2,
    EMPIRICAL_STATUS,
    FACTOR_SOURCE_COLLECTIONS,
    HOLDING_HORIZONS,
    INPUT_FREQS,
    INSTITUTION_TYPES,
    KB_STATUS,
    L2_TO_L1,
    MARKET_REGIONS,
    METHODOLOGIES,
    MIGRATION_DESKS,
    MIGRATION_VERDICTS,
    REPRODUCIBILITY,
    REQUIRED_FACTOR_FIELDS,
    REQUIRED_REPORT_FIELDS,
    RESEARCH_DOMAINS,
    SCHEMA_VERSION,
    SOURCE_TYPES,
    STRATEGY_TRACKS,
    compute_dossiers_fingerprint,
    parse_dossier_markdown,
    validate_dossier_record,
)
from kb_client import ResearchKB  # noqa: E402

SECRET_RE = re.compile(
    r"(?i)(?:SECRET_KEY\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{12,}|"
    r"cookie\s*[:=]\s*['\"]?(?:slave_sid|data_bizuin|bizuin)=|"
    r"token\s*[:=]\s*['\"]?\d{8,}|"
    r"api_key\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,})"
)


def _check_enum_list(val: Any, allowed: set[str], label: str, errors: list[str], allow_empty: bool = False) -> None:
    if not isinstance(val, list):
        errors.append(f"{label}: expected list, got {type(val).__name__}")
        return
    if not allow_empty and not val:
        errors.append(f"{label}: empty list not allowed")
    bad = [x for x in val if x not in allowed]
    if bad:
        errors.append(f"{label}: invalid values {bad}")


def _validate_report(rec: dict[str, Any], ctx: str, errors: list[str]) -> None:
    if str(rec.get("schema_version") or "") != SCHEMA_VERSION:
        errors.append(f"{ctx}: schema_version={rec.get('schema_version')!r} != {SCHEMA_VERSION!r}")
    for k in REQUIRED_REPORT_FIELDS:
        if k not in rec:
            errors.append(f"{ctx}: missing required field {k!r}")
    if not str(rec.get("institution") or "").strip():
        errors.append(f"{ctx}: empty institution")
    for key, allowed in (
        ("source_type", SOURCE_TYPES),
        ("institution_type", INSTITUTION_TYPES),
        ("content_genre", CONTENT_GENRES),
        ("curation_tier", CURATION_TIERS),
        ("market_region", MARKET_REGIONS),
        ("research_domain", RESEARCH_DOMAINS),
        ("input_freq", INPUT_FREQS),
        ("holding_horizon", HOLDING_HORIZONS),
        ("reproducibility", REPRODUCIBILITY),
        ("kb_status", KB_STATUS),
    ):
        if rec.get(key) not in allowed:
            errors.append(f"{ctx}: invalid {key}={rec.get(key)!r}")
    _check_enum_list(rec.get("primary_assets"), set(ASSETS), f"{ctx}.primary_assets", errors)
    _check_enum_list(rec.get("applicable_assets"), set(ASSETS), f"{ctx}.applicable_assets", errors)
    _check_enum_list(
        rec.get("strategy_tracks"),
        set(STRATEGY_TRACKS),
        f"{ctx}.strategy_tracks",
        errors,
        allow_empty=(rec.get("curation_tier") != "tier1_chart_verified"),
    )
    _check_enum_list(rec.get("economic_l1"), set(ECONOMIC_L1), f"{ctx}.economic_l1", errors)
    _check_enum_list(rec.get("economic_l2"), set(ECONOMIC_L2), f"{ctx}.economic_l2", errors, allow_empty=True)
    _check_enum_list(rec.get("data_tiers"), set(DATA_TIERS), f"{ctx}.data_tiers", errors)
    _check_enum_list(rec.get("methodology"), set(METHODOLOGIES), f"{ctx}.methodology", errors)

    mm = rec.get("migration_matrix")
    if not isinstance(mm, dict):
        errors.append(f"{ctx}.migration_matrix: expected dict")
    else:
        for desk in MIGRATION_DESKS:
            if mm.get(desk) not in MIGRATION_VERDICTS:
                errors.append(f"{ctx}.migration_matrix[{desk}]={mm.get(desk)!r} invalid")

    if rec.get("curation_tier") == "tier1_chart_verified":
        rel = str(rec.get("digest_rel_path") or "")
        if not rel or not (KB_ROOT / rel).is_file():
            errors.append(f"{ctx}: missing digest file {rel!r}")


def main() -> int:
    errors: list[str] = []
    cat = KB_ROOT / "catalog"

    # 1. Validate curated Markdown frontmatters
    digests_by_id: dict[str, dict[str, Any]] = {}
    for md_path in sorted((KB_ROOT / "digests").rglob("*.md")):
        raw = md_path.read_text(encoding="utf-8")
        if SECRET_RE.search(raw):
            errors.append(f"secret hygiene failure in {md_path}")
        if not raw.startswith("---\n"):
            errors.append(f"{md_path}: missing YAML frontmatter")
            continue
        end = raw.find("\n---\n", 4)
        if end == -1:
            errors.append(f"{md_path}: unclosed YAML frontmatter")
            continue
        try:
            fm = yaml.safe_load(raw[4:end])
        except Exception as exc:
            errors.append(f"{md_path}: YAML parse error: {exc}")
            continue
        if not isinstance(fm, dict):
            errors.append(f"{md_path}: frontmatter not dict")
            continue
        doc_id = str(fm.get("doc_id") or "")
        _validate_report(fm, f"digest:{doc_id}", errors)
        actual_rel = str(md_path.relative_to(KB_ROOT))
        if str(fm.get("digest_rel_path") or "") != actual_rel:
            errors.append(
                f"digest:{doc_id}: digest_rel_path={fm.get('digest_rel_path')!r} != actual path {actual_rel!r}"
            )
        if doc_id in digests_by_id:
            errors.append(f"duplicate digest doc_id: {doc_id}")
        digests_by_id[doc_id] = fm

    # 2. Validate reports_curated.jsonl matches digests
    curated_path = cat / "reports_curated.jsonl"
    curated_rows = [json.loads(l) for l in curated_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    curated_ids = {r["doc_id"] for r in curated_rows}
    if curated_ids != set(digests_by_id.keys()):
        errors.append(f"reports_curated mismatch vs digests: curated={len(curated_ids)}, digests={len(digests_by_id)}")

    # 3. Validate reports_unified.jsonl.gz
    unified_reports_path = cat / "reports_unified.jsonl.gz"
    unified_reports: list[dict[str, Any]] = []
    seen_doc_ids: set[str] = set()
    with gzip.open(unified_reports_path, "rt", encoding="utf-8") as fh:
        for idx, ln in enumerate(fh, 1):
            if not ln.strip():
                continue
            rec = json.loads(ln)
            did = str(rec.get("doc_id") or "")
            if did in seen_doc_ids:
                errors.append(f"reports_unified dup doc_id: {did}")
            seen_doc_ids.add(did)
            _validate_report(rec, f"report:{did}", errors)
            unified_reports.append(rec)
            if len(errors) > 50:
                break

    # 4. Validate factors_unified.jsonl.gz + 100% referential integrity
    unified_factors_path = cat / "factors_unified.jsonl.gz"
    unified_factors: list[dict[str, Any]] = []
    seen_fids: set[str] = set()
    with gzip.open(unified_factors_path, "rt", encoding="utf-8") as fh:
        for ln in fh:
            if not ln.strip():
                continue
            fc = json.loads(ln)
            fid = str(fc.get("factor_id") or "")
            ctx = f"factor:{fid}"
            if fid in seen_fids:
                errors.append(f"{ctx}: duplicate factor_id")
            seen_fids.add(fid)
            if str(fc.get("schema_version") or "") != SCHEMA_VERSION:
                errors.append(f"{ctx}: schema_version mismatch")
            for k in REQUIRED_FACTOR_FIELDS:
                if k not in fc:
                    errors.append(f"{ctx}: missing required field {k!r}")
            if fc.get("doc_id") not in seen_doc_ids:
                errors.append(f"{ctx}: broken FK doc_id={fc.get('doc_id')!r}")
            if fc.get("source_collection") not in FACTOR_SOURCE_COLLECTIONS:
                errors.append(f"{ctx}: invalid source_collection={fc.get('source_collection')!r}")
            if fc.get("empirical_status") not in EMPIRICAL_STATUS:
                errors.append(f"{ctx}: invalid empirical_status={fc.get('empirical_status')!r}")
            l1 = fc.get("economic_l1")
            l2 = fc.get("economic_l2")
            if l1 not in ECONOMIC_L1:
                errors.append(f"{ctx}: invalid economic_l1={l1!r}")
            if l2 not in ECONOMIC_L2 or L2_TO_L1.get(l2) != l1:
                errors.append(f"{ctx}: mismatched economic_l1={l1!r} / economic_l2={l2!r}")
            _check_enum_list(fc.get("primary_assets"), set(ASSETS), f"{ctx}.primary_assets", errors)
            _check_enum_list(fc.get("applicable_assets"), set(ASSETS), f"{ctx}.applicable_assets", errors)
            _check_enum_list(fc.get("data_tiers"), set(DATA_TIERS), f"{ctx}.data_tiers", errors)
            _check_enum_list(fc.get("methodology"), set(METHODOLOGIES), f"{ctx}.methodology", errors)
            if fc.get("input_freq") not in INPUT_FREQS:
                errors.append(f"{ctx}: invalid input_freq={fc.get('input_freq')!r}")
            if fc.get("holding_horizon") not in HOLDING_HORIZONS:
                errors.append(f"{ctx}: invalid holding_horizon={fc.get('holding_horizon')!r}")
            unified_factors.append(fc)
            if len(errors) > 50:
                break

    # 4B. Validate catalog/factor_desk_overrides.jsonl if present
    overrides_path = cat / "factor_desk_overrides.jsonl"
    override_by_key: dict[tuple[str, str], dict[str, Any]] = {}
    if overrides_path.is_file():
        for idx, ln in enumerate(overrides_path.read_text(encoding="utf-8").splitlines(), 1):
            s = ln.strip()
            if not s or s.startswith("#"):
                continue
            try:
                ov = json.loads(s)
            except Exception as exc:
                errors.append(f"factor_desk_overrides.jsonl:{idx}: JSON error: {exc}")
                continue
            fid = str(ov.get("factor_id") or "").strip()
            desk = str(ov.get("desk") or "").strip()
            emp = str(ov.get("empirical_status") or "").strip()
            metrics = ov.get("metrics")
            if not fid or fid not in seen_fids:
                errors.append(f"factor_desk_overrides.jsonl:{idx}: unknown factor_id={fid!r}")
            if not desk:
                errors.append(f"factor_desk_overrides.jsonl:{idx}: empty desk")
            if emp not in EMPIRICAL_STATUS:
                errors.append(f"factor_desk_overrides.jsonl:{idx}: invalid empirical_status={emp!r}")
            if not isinstance(metrics, dict) or not metrics:
                errors.append(f"factor_desk_overrides.jsonl:{idx}: empty/non-dict metrics for {(fid, desk)}")
            key = (fid, desk)
            if key in override_by_key:
                errors.append(f"factor_desk_overrides.jsonl:{idx}: duplicate key {key}")
            override_by_key[key] = ov

    # 4C. Validate structured Asset Dossiers under asset_dossiers/*.md
    dossiers_dir = KB_ROOT / "asset_dossiers"
    dossiers_by_id: dict[str, dict[str, Any]] = {}
    dossiers_by_asset: dict[str, str] = {}
    dossier_records_for_fp: list[dict[str, Any]] = []
    if dossiers_dir.is_dir():
        for d_path in sorted(dossiers_dir.glob("*.md")):
            raw = d_path.read_text(encoding="utf-8")
            if SECRET_RE.search(raw):
                errors.append(f"secret hygiene failure in {d_path}")
            try:
                fm, body = parse_dossier_markdown(d_path)
            except Exception as exc:
                errors.append(f"{d_path}: dossier parse error: {exc}")
                continue
            actual_rel = str(d_path.relative_to(KB_ROOT))
            d_errs = validate_dossier_record(
                fm,
                body,
                actual_rel_path=actual_rel,
                valid_report_ids=seen_doc_ids,
            )
            errors.extend(d_errs)
            did = str(fm.get("dossier_id") or "")
            aid = str(fm.get("asset_id") or "")
            if aid and d_path.name != f"{aid}.md":
                errors.append(f"dossier:{did}: filename {d_path.name!r} != expected '{aid}.md'")
            if did in dossiers_by_id:
                errors.append(f"duplicate dossier_id: {did}")
            if aid in dossiers_by_asset:
                errors.append(f"duplicate dossier asset_id: {aid}")
            if did:
                dossiers_by_id[did] = fm
            if aid:
                dossiers_by_asset[aid] = did
            rec_fp = dict(fm)
            rec_fp["dossier_rel_path"] = actual_rel
            rec_fp["_body_md"] = body
            dossier_records_for_fp.append(rec_fp)
    expected_dossiers_fp = compute_dossiers_fingerprint(dossier_records_for_fp)

    # 5. Validate SQLite integrity, counts, and CJK FTS5
    db_path = cat / "kb.sqlite"
    if not db_path.is_file():
        errors.append(f"missing SQLite database: {db_path}")
    else:
        conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
        try:
            ic = conn.execute("PRAGMA integrity_check").fetchone()[0]
            if ic != "ok":
                errors.append(f"SQLite integrity_check failed: {ic}")
            n_rep = conn.execute("SELECT COUNT(*) FROM reports").fetchone()[0]
            n_fac = conn.execute("SELECT COUNT(*) FROM factors").fetchone()[0]
            if n_rep != len(unified_reports):
                errors.append(f"SQLite reports count {n_rep} != JSONL {len(unified_reports)}")
            if n_fac != len(unified_factors):
                errors.append(f"SQLite factors count {n_fac} != JSONL {len(unified_factors)}")
            meta = {r[0]: r[1] for r in conn.execute("SELECT key, value FROM meta").fetchall()}
            if dossiers_by_id:
                n_dos = conn.execute("SELECT COUNT(*) FROM asset_dossiers").fetchone()[0]
                if n_dos != len(dossiers_by_id):
                    errors.append(f"SQLite asset_dossiers count {n_dos} != files {len(dossiers_by_id)}")
                if str(meta.get("dossiers_count") or "") != str(len(dossiers_by_id)):
                    errors.append(
                        f"SQLite meta.dossiers_count={meta.get('dossiers_count')!r} != {len(dossiers_by_id)}"
                    )
                if str(meta.get("dossiers_fingerprint") or "") != expected_dossiers_fp:
                    errors.append(
                        f"SQLite meta.dossiers_fingerprint={meta.get('dossiers_fingerprint')!r} "
                        f"!= live files {expected_dossiers_fp!r} (run migrate_to_v2.py --rebuild-sqlite)"
                    )
            if meta.get("api_version") != "2.1":
                errors.append(f"SQLite meta.api_version={meta.get('api_version')!r} != '2.1'")
            if not str(meta.get("catalog_revision") or "").startswith("kb2-"):
                errors.append(f"SQLite meta.catalog_revision invalid: {meta.get('catalog_revision')!r}")
            for view_name in ("v_factors_ranked", "v_factor_desk_ranked", "v_reports_ranked"):
                row_v = conn.execute(
                    "SELECT name FROM sqlite_master WHERE type='view' AND name=?", (view_name,)
                ).fetchone()
                if not row_v:
                    errors.append(f"missing SQLite view: {view_name}")
            n_fds = conn.execute("SELECT COUNT(*) FROM factor_desk_status").fetchone()[0]
            if n_fds <= 0:
                errors.append("factor_desk_status table is empty")
            fut_blocked = conn.execute(
                """
                SELECT COUNT(*) FROM factor_desk_status ds
                JOIN factors f ON f.factor_id = ds.factor_id
                WHERE ds.desk = 'futures_commodity'
                  AND f.source_collection = 'factor_calendar'
                  AND ds.empirical_status = 'blocked_data'
                """
            ).fetchone()[0]
            if fut_blocked != 0:
                errors.append(
                    f"futures_commodity factor_desk_status contaminated by {fut_blocked} A-share blocked_data rows"
                )
            bogus_rpt_aliases = conn.execute(
                """
                SELECT COUNT(*) FROM doc_aliases
                WHERE alias_kind = 'legacy_rpt_prefix_overlap'
                  AND (alias_id NOT GLOB 'rpt_[0-9]*' OR substr(alias_id, 5) GLOB '*[^0-9]*')
                """
            ).fetchone()[0]
            if bogus_rpt_aliases != 0:
                errors.append(
                    f"doc_aliases contains {bogus_rpt_aliases} bogus non-numeric legacy_rpt_prefix_overlap rows"
                )
            false_ashare_src = conn.execute(
                """
                SELECT COUNT(*) FROM factor_desk_status ds
                JOIN factors f ON f.factor_id = ds.factor_id
                WHERE f.source_collection = 'curated_digest'
                  AND ds.desk = 'cn_equity'
                  AND ds.source_project = 'ashare_lft'
                  AND (ds.metrics_json = '{}' OR ds.metrics_json = '')
                """
            ).fetchone()[0]
            if false_ashare_src != 0:
                errors.append(
                    f"factor_desk_status falsely attributes {false_ashare_src} curated_digest cards to source_project='ashare_lft' without Ashare_LFT metrics"
                )
            # Verify every explicit desk override matches SQLite factor_desk_status
            if override_by_key:
                fds_map = {
                    (str(r[0]), str(r[1])): (str(r[2]), str(r[3]))
                    for r in conn.execute(
                        "SELECT factor_id, desk, empirical_status, source_project FROM factor_desk_status"
                    ).fetchall()
                }
                for key, ov in override_by_key.items():
                    exp = (str(ov.get("empirical_status") or ""), str(ov.get("source_project") or ""))
                    got = fds_map.get(key)
                    if got != exp:
                        errors.append(
                            f"factor_desk_status mismatch for override {key}: sqlite={got!r} != override={exp!r}"
                        )
            # Verify non-cn_equity desks have no undeclared blocked_data / local_falsified leakage
            for iso_desk in ("futures_commodity", "futures_index", "futures_treasury", "hft_maker"):
                for fid, st in conn.execute(
                    "SELECT factor_id, empirical_status FROM factor_desk_status "
                    "WHERE desk = ? AND empirical_status IN ('blocked_data', 'local_falsified')",
                    (iso_desk,),
                ).fetchall():
                    ov = override_by_key.get((str(fid), iso_desk))
                    if not ov or str(ov.get("empirical_status")) != str(st):
                        errors.append(
                            f"cross-desk contamination: desk={iso_desk} factor={fid} has undeclared status={st}"
                        )
        finally:
            conn.close()

        with ResearchKB() as kb:
            for kw in ("聪明钱", "期限结构", "可转债"):
                hits = kb.search_reports(q=kw, include_periodic=True, limit=3)
                if not hits:
                    errors.append(f"FTS5 smoke query returned 0 results for {kw!r}")
            # Verify overlap alias resolution & academic external identifier resolution
            resolved = kb.resolve_doc_id("8370385")
            if resolved != "wx_3255612153_2247604325_1":
                errors.append(f"alias 8370385 resolved to {resolved!r}, expected wx_3255612153_2247604325_1")
            resolved_ext = kb.resolve_doc_id("arXiv:1808.03668v6")
            if resolved_ext != "arxiv_1808_03668":
                errors.append(f"external alias arXiv:1808.03668v6 resolved to {resolved_ext!r}, expected arxiv_1808_03668")
            # Adaptive v2.1 contract smoke checks
            ver = kb.version_info()
            if not ver.get("catalog_revision"):
                errors.append("version_info() missing catalog_revision")
            f884 = kb.get_factor("CAL_0884", desk="futures_commodity")
            if not f884 or f884.get("desk_empirical_status") != "broker_reported":
                errors.append(
                    f"get_factor(CAL_0884, desk=futures_commodity) expected broker_reported, got {f884 and f884.get('desk_empirical_status')!r}"
                )
            all_fut = kb.search_factors(asset="futures_commodity", desk="futures_commodity", limit=None)
            if len(all_fut) < 263:
                errors.append(f"unlimited futures_commodity search returned only {len(all_fut)} cards")
            delta = kb.diff_since(
                since_revision="kb2-old",
                known_factor_ids={"CAL_0884"},
                asset="futures_commodity",
                desk="futures_commodity",
            )
            if not delta.get("has_updates") or not delta.get("revision_changed") or not delta.get("new_factor_ids"):
                errors.append("diff_since() smoke check failed to detect revision change & delta factors")
            # Asset Dossier & Pre-Design Gate smoke checks
            if dossiers_by_id:
                listed_dos = kb.list_asset_dossiers(status=None)
                if len(listed_dos) != len(dossiers_by_id):
                    errors.append(
                        f"list_asset_dossiers() returned {len(listed_dos)} != {len(dossiers_by_id)}"
                    )
                for aid in sorted(dossiers_by_asset):
                    got = kb.get_asset_dossier(aid, include_markdown=True)
                    if not got or not got.get("markdown"):
                        errors.append(f"get_asset_dossier({aid!r}) failed or returned empty markdown")
                        continue
                    gate_empty = kb.check_design_checklist(aid)
                    if gate_empty["passed"] is not False or gate_empty["gate_verdict"] != "BLOCKED":
                        errors.append(
                            f"check_design_checklist({aid!r}) with empty attestation should be BLOCKED, got {gate_empty['gate_verdict']!r}"
                        )
                    all_cids = [c["check_id"] for c in got["design_checklist"]]
                    all_fids = [f["field_id"] for f in got["mandatory_data_contract"]]
                    gate_full = kb.check_design_checklist(
                        aid,
                        addressed_check_ids=all_cids,
                        available_data_fields=all_fids,
                        use_local_data_status=False,
                        strict=True,
                    )
                    if gate_full["passed"] is not True or gate_full["gate_verdict"] != "PASS":
                        errors.append(
                            f"check_design_checklist({aid!r}) with full attestation should PASS, got {gate_full['gate_verdict']!r} ({gate_full['blocking_reasons']})"
                        )
                for dkw in ("久期", "基差", "展期", "涨跌停"):
                    if not kb.search_asset_dossiers(dkw, limit=3):
                        errors.append(f"asset_dossiers_fts smoke query returned 0 results for {dkw!r}")

    # 6. Secret hygiene on small JSON/JSONL files in catalog/
    for p in cat.glob("*.json*"):
        if p.name.endswith(".gz"):
            continue
        if SECRET_RE.search(p.read_text(encoding="utf-8")):
            errors.append(f"secret hygiene failure in {p}")

    # 7. Ensure obsolete v1 files are gone
    for old_name in ("reports_index.jsonl", "factors_cards.jsonl"):
        if (cat / old_name).exists():
            errors.append(f"legacy v1 file still present: catalog/{old_name}")

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} error(s)):")
        for e in errors[:50]:
            print(f"  - {e}")
        return 1

    print(
        f"VALIDATION OK (v{SCHEMA_VERSION}): "
        f"digests={len(digests_by_id)}, "
        f"reports_unified={len(unified_reports)}, "
        f"factors_unified={len(unified_factors)}, "
        f"asset_dossiers={len(dossiers_by_id)}, "
        f"sqlite=OK, fts5_cjk=OK, secrets=CLEAN"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
