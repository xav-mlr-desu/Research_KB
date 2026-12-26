"""Comprehensive unit & adversarial edge-case tests for Research_KB Asset Dossiers & Pre-Design Gate."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

KB_ROOT = Path(__file__).resolve().parents[1]
TOOLS_DIR = KB_ROOT / "tools"
if str(KB_ROOT) not in sys.path:
    sys.path.insert(0, str(KB_ROOT))
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from kb_client import DOSSIER_ALIASES, ResearchKB, build_fts_query, normalize_dossier_key  # noqa: E402
from schema import (  # noqa: E402
    DOSSIER_ASSET_ALIASES,
    REQUIRED_DOSSIER_SECTIONS,
    compute_dossiers_fingerprint,
    parse_dossier_markdown,
    validate_dossier_record,
)

EXPECTED_EIGHT_ASSETS = {
    "futures_treasury",
    "futures_index",
    "futures_commodity",
    "equity",
    "etf_lof",
    "convertible_bond",
    "options_equity",
    "options_commodity",
}


def test_all_eight_dossiers_exist_and_schema_valid() -> None:
    dossier_files = sorted((KB_ROOT / "asset_dossiers").glob("*.md"))
    assert len(dossier_files) == 8
    seen_assets = set()
    for p in dossier_files:
        fm, body = parse_dossier_markdown(p)
        errs = validate_dossier_record(
            fm,
            body,
            actual_rel_path=str(p.relative_to(KB_ROOT)),
        )
        assert errs == [], f"Schema errors in {p.name}: {errs}"
        for sec in REQUIRED_DOSSIER_SECTIONS:
            assert sec in body
        seen_assets.add(fm["asset_id"])
    assert seen_assets == EXPECTED_EIGHT_ASSETS


def test_commodity_dossier_covers_all_five_subsectors() -> None:
    with ResearchKB() as kb:
        d = kb.get_asset_dossier("futures_commodity", include_markdown=True)
        assert d is not None
        sub_blob = " ".join(d["sub_sectors"])
        for sector in ("黑色", "有色", "能化", "农产品", "贵金属"):
            assert sector in sub_blob
            assert sector in d["markdown"]


def test_aliases_and_lookup_edge_cases() -> None:
    assert DOSSIER_ALIASES == DOSSIER_ASSET_ALIASES
    assert normalize_dossier_key("dossier_futures_treasury") == "futures_treasury"
    assert normalize_dossier_key("TS") == "futures_treasury"
    assert normalize_dossier_key("TF") == "futures_treasury"
    assert normalize_dossier_key("T") == "futures_treasury"
    assert normalize_dossier_key("TL") == "futures_treasury"
    assert normalize_dossier_key("IM") == "futures_index"
    assert normalize_dossier_key("CTA") == "futures_commodity"
    assert normalize_dossier_key("A_Share") == "equity"
    assert normalize_dossier_key("QDII") == "etf_lof"
    assert normalize_dossier_key("cbond") == "convertible_bond"
    assert normalize_dossier_key("options_eq") == "options_equity"
    assert normalize_dossier_key("IO") == "options_equity"
    assert normalize_dossier_key("HO") == "options_equity"
    assert normalize_dossier_key("MO") == "options_equity"
    assert normalize_dossier_key("options_comm") == "options_commodity"
    assert normalize_dossier_key("") == ""

    with ResearchKB() as kb:
        assert kb.get_asset_dossier("") is None
        assert kb.get_asset_dossier("   ") is None
        assert kb.get_asset_dossier("nonexistent_asset_xyz") is None

        for flagship_alias, expected_asset in (
            ("T", "futures_treasury"),
            ("IO", "options_equity"),
            ("HO", "options_equity"),
            ("MO", "options_equity"),
        ):
            d_hit = kb.get_asset_dossier(flagship_alias, include_markdown=False)
            assert d_hit is not None and d_hit["asset_id"] == expected_asset

        d_alias = kb.get_asset_dossier("treasury", include_markdown=False)
        d_full = kb.get_asset_dossier("dossier_futures_treasury", include_markdown=True)
        assert d_alias is not None and d_full is not None
        assert d_alias["dossier_id"] == "dossier_futures_treasury"
        assert "markdown" not in d_alias
        assert len(d_full["markdown"]) > 1000

        # Filter by desk
        opt_dos = kb.list_asset_dossiers(desk="options")
        assert {x["asset_id"] for x in opt_dos} == {"options_equity", "options_commodity"}
        hft_dos = kb.list_asset_dossiers(desk="hft")
        assert {"futures_commodity", "equity"}.issubset({x["asset_id"] for x in hft_dos})


def test_fts5_search_and_adversarial_queries() -> None:
    assert build_fts_query("涨停 OR 集合竞价 AND L2") == '"涨 停" OR "集 合 竞 价" AND L2'
    assert build_fts_query("首板Alpha") == '"首 板" Alpha'
    assert build_fts_query("AND OR NOT") == ""
    assert build_fts_query("---") == ""
    assert build_fts_query("foo AND NOT bar") == "foo NOT bar"
    assert build_fts_query("股指AND") == '"股 指" "AND"'
    assert build_fts_query("(OR)中文") == '"OR" "中 文"'
    assert build_fts_query("NEAR") == '"NEAR"'

    with ResearchKB() as kb:
        expected_hits = {
            "CTD": "futures_treasury",
            "30Y-10Y": "futures_treasury",
            "雪球": "futures_index",
            "平今仓": "futures_commodity",
            "微盘": "equity",
            "QDII": "etf_lof",
            "强赎": "convertible_bond",
            "除息": "options_equity",
            "自动行权": "options_commodity",
        }
        for q, expected_asset in expected_hits.items():
            hits = kb.search_asset_dossiers(q, limit=5)
            assert expected_asset in [h["asset_id"] for h in hits], f"Query {q!r} missed {expected_asset}"

        # Adversarial punctuation / embedded boolean / empty queries must never raise sqlite3.OperationalError
        # and must strictly obey limit (non-empty symbol-only queries return [])
        for weird in (
            "±20%", "T+0", "30Y-10Y", "AND", "OR", "NOT", "NEAR", "NEAR/3",
            "股指AND", "股指OR", "股指NOT", "(OR)中文", "中文(OR)", "中文(AND)",
            "title_seg:foo", "foo AND NOT bar", "((()))", "", "   ",
        ):
            res_d = kb.search_asset_dossiers(weird, limit=2)
            res_r = kb.search_reports(weird, limit=2)
            res_f = kb.search_factors(weird, limit=2)
            assert isinstance(res_d, list) and len(res_d) <= 2
            assert isinstance(res_r, list) and len(res_r) <= 2
            assert isinstance(res_f, list) and len(res_f) <= 2

        assert kb.search_asset_dossiers("((()))", limit=5) == []
        assert kb.search_asset_dossiers("AND", limit=5) == []
        assert len(kb.search_asset_dossiers("", limit=3)) == 3

        # Desk & asset filters compose cleanly with FTS5 queries
        opt_margin_hits = kb.search_asset_dossiers("保证金", desk="options", limit=5)
        assert opt_margin_hits and {h["asset_id"] for h in opt_margin_hits}.issubset(
            {"options_equity", "options_commodity"}
        )


def test_pre_design_checklist_gate_semantics() -> None:
    with ResearchKB() as kb:
        with pytest.raises(KeyError):
            kb.check_design_checklist("nonexistent_asset_xyz")

        # 1. Empty attestation blocks every asset
        for aid in sorted(EXPECTED_EIGHT_ASSETS):
            res = kb.check_design_checklist(aid)
            assert res["passed"] is False
            assert res["gate_verdict"] == "BLOCKED"
            assert len(res["missing_blocker_checks"]) >= 1

        # 2. Assets with locally live mandatory data pass (or PASS_WITH_WARNINGS) once checks addressed
        ts_doc = kb.get_asset_dossier("futures_treasury", include_markdown=False)
        assert ts_doc is not None
        ts_all_checks = [c["check_id"] for c in ts_doc["design_checklist"]]
        ts_gate = kb.check_design_checklist(
            "futures_treasury",
            addressed_check_ids=ts_all_checks,
            use_local_data_status=True,
            strict=True,
        )
        assert ts_gate["passed"] is True
        # Cash bond quote is recommended + missing_critical -> triggers warning, not blocker
        assert ts_gate["gate_verdict"] == "PASS_WITH_WARNINGS"
        assert len(ts_gate["partial_data_warnings"]) == 1

        # 3. Assets with mandatory missing_critical data stay BLOCKED even if all checks addressed,
        #    until available_data_fields explicitly proves data supply!
        for blocked_aid in ("convertible_bond", "options_equity", "options_commodity", "etf_lof"):
            doc = kb.get_asset_dossier(blocked_aid, include_markdown=False)
            assert doc is not None
            all_cids = [c["check_id"] for c in doc["design_checklist"]]
            g_missing = kb.check_design_checklist(
                blocked_aid,
                addressed_check_ids=all_cids,
                use_local_data_status=True,
                strict=True,
            )
            assert g_missing["passed"] is False
            assert g_missing["gate_verdict"] == "BLOCKED"
            assert len(g_missing["unmet_mandatory_data_fields"]) >= 1

            all_fids = [f["field_id"] for f in doc["mandatory_data_contract"]]
            g_supplied = kb.check_design_checklist(
                blocked_aid,
                addressed_check_ids=all_cids,
                available_data_fields=all_fids,
                use_local_data_status=False,
                strict=True,
            )
            assert g_supplied["passed"] is True
            assert g_supplied["gate_verdict"] == "PASS"

        # 4. Unknown check_id / unknown data field_id must BLOCK (anti-typo / anti-hallucination)
        g_bad = kb.check_design_checklist(
            "futures_treasury",
            addressed_check_ids=ts_all_checks + ["FAKE_CHECK_ID"],
            use_local_data_status=True,
        )
        assert g_bad["passed"] is False
        assert g_bad["unknown_check_ids"] == ["FAKE_CHECK_ID"]

        g_bad_f = kb.check_design_checklist(
            "futures_treasury",
            addressed_check_ids=ts_all_checks,
            available_data_fields=["FAKE_FIELD_ID"],
            use_local_data_status=True,
        )
        assert g_bad_f["passed"] is False
        assert g_bad_f["unknown_data_fields"] == ["FAKE_FIELD_ID"]

        # 5. strict=False allows unaddressed critical checks when all blockers are satisfied
        ts_blockers = [c["check_id"] for c in ts_doc["design_checklist"] if c["severity"] == "blocker"]
        g_strict = kb.check_design_checklist("futures_treasury", addressed_check_ids=ts_blockers, strict=True)
        g_nonstrict = kb.check_design_checklist("futures_treasury", addressed_check_ids=ts_blockers, strict=False)
        assert g_strict["passed"] is False
        assert g_nonstrict["passed"] is True
        assert g_nonstrict["gate_verdict"] == "PASS_WITH_WARNINGS"

        # 6. Single-string guard (must NOT split string into individual characters) + watermark fields
        g_single_str = kb.check_design_checklist(
            "futures_treasury",
            addressed_check_ids="TS_CHK_01_DV01_WEIGHTING",
        )
        assert g_single_str["unknown_check_ids"] == []
        assert g_single_str["satisfied_checks"] == ["TS_CHK_01_DV01_WEIGHTING"]
        assert str(g_single_str["catalog_revision"]).startswith("kb2-")
        assert len(str(g_single_str["dossiers_fingerprint"])) == 16

        # 7. Multi-asset TPA portfolio gate aggregation (4 ready assets + etf_lof with full-universe missing_critical)
        tpa_assets = ("equity", "futures_treasury", "futures_index", "futures_commodity", "etf_lof")
        tpa_results = {}
        for aid in tpa_assets:
            doc = kb.get_asset_dossier(aid, include_markdown=False)
            assert doc is not None
            cids = [c["check_id"] for c in doc["design_checklist"]]
            tpa_results[aid] = kb.check_design_checklist(aid, addressed_check_ids=cids, use_local_data_status=True)
        assert all(tpa_results[a]["passed"] is True for a in tpa_assets[:4])
        # etf_lof stays BLOCKED because etf_full_universe_pcf_and_shares is mandatory + missing_critical
        assert tpa_results["etf_lof"]["passed"] is False
        assert [f["field_id"] for f in tpa_results["etf_lof"]["unmet_mandatory_data_fields"]] == [
            "etf_full_universe_pcf_and_shares"
        ]


def test_dossiers_fingerprint_sensitivity_and_local_parquet_columns() -> None:
    dossiers = []
    for p in sorted((KB_ROOT / "asset_dossiers").glob("*.md")):
        fm, body = parse_dossier_markdown(p)
        rec = dict(fm)
        rec["dossier_rel_path"] = str(p.relative_to(KB_ROOT))
        rec["_body_md"] = body
        dossiers.append(rec)

    fp_orig = compute_dossiers_fingerprint(dossiers)
    with ResearchKB() as kb:
        assert kb.version_info()["dossiers_fingerprint"] == fp_orig

    # Mutating body or frontmatter MUST change fingerprint so validate_kb detects stale SQLite
    mutated = [dict(d) for d in dossiers]
    mutated[0]["_body_md"] = str(mutated[0]["_body_md"]) + "\n<!-- drift -->\n"
    assert compute_dossiers_fingerprint(mutated) != fp_orig

    # Verify every live/partial parquet file declared in mandatory_data_contract has all declared exact_columns
    try:
        import pyarrow.parquet as pq
    except ImportError:
        return
    for d in dossiers:
        for f in d["mandatory_data_contract"]:
            if f["local_status"] not in ("live", "partial"):
                continue
            primary = str(f["local_lake_path"]).split(" ")[0].split("（")[0].strip()
            pp = Path(primary)
            if pp.is_file() and pp.suffix == ".parquet":
                actual_cols = set(pq.read_schema(pp).names)
                missing = [c for c in f["exact_columns"] if c not in actual_cols]
                assert missing == [], (
                    f"{d['asset_id']}.{f['field_id']} declares columns {missing} missing from {pp}"
                )


def test_query_cli_dossier_and_gate_commands() -> None:
    py = sys.executable
    qpy = str(KB_ROOT / "tools" / "query.py")

    r_list = subprocess.run([py, qpy, "--dossiers", "--json"], capture_output=True, text=True, check=True)
    listed = json.loads(r_list.stdout)
    assert len(listed) == 8

    r_get = subprocess.run([py, qpy, "--dossier", "futures_treasury", "--json"], capture_output=True, text=True, check=True)
    got = json.loads(r_get.stdout)
    assert got["asset_id"] == "futures_treasury"
    assert "## 1. 合约物理与交易所制度规则" in got["markdown"]

    r_missing = subprocess.run([py, qpy, "--dossier", "no_such_asset"], capture_output=True, text=True)
    assert r_missing.returncode == 1

    r_blocked = subprocess.run([py, qpy, "--check-design", "futures_treasury", "--enforce"], capture_output=True, text=True)
    assert r_blocked.returncode == 2
    assert "VERDICT=BLOCKED" in r_blocked.stdout

    all_cids = ",".join(c["check_id"] for c in got["design_checklist"])
    r_pass = subprocess.run(
        [py, qpy, "--check-design", "futures_treasury", "--addressed", all_cids, "--enforce", "--json"],
        capture_output=True,
        text=True,
        check=True,
    )
    payload = json.loads(r_pass.stdout)
    assert payload["passed"] is True

    r_ver = subprocess.run([py, qpy, "--version", "--json"], capture_output=True, text=True, check=True)
    ver = json.loads(r_ver.stdout)
    assert ver["api_version"] == "2.1"
    assert ver["schema_version"] == "2.0"
    assert ver["dossiers_count"] == 8
    assert len(ver["dossiers_fingerprint"]) == 16

    # Verify CLI --dossiers respects --desk with --q and --limit on garbage queries
    r_filt = subprocess.run(
        [py, qpy, "--dossiers", "--q", "保证金", "--desk", "options", "--json"],
        capture_output=True,
        text=True,
        check=True,
    )
    filt_rows = json.loads(r_filt.stdout)
    assert filt_rows and {x["asset_id"] for x in filt_rows}.issubset({"options_equity", "options_commodity"})

    r_weird = subprocess.run(
        [py, qpy, "--dossiers", "--q", "股指AND", "--json"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert isinstance(json.loads(r_weird.stdout), list)

    r_flagship = subprocess.run([py, qpy, "--dossier", "T", "--json"], capture_output=True, text=True, check=True)
    assert json.loads(r_flagship.stdout)["asset_id"] == "futures_treasury"
