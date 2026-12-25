#!/usr/bin/env python3
"""Idempotent per-desk empirical writeback importer for Research_KB v2.x.

Merges a validated downstream writeback bundle (schema_version="2.1") strictly
into `catalog/factor_desk_overrides.jsonl` keyed by `(factor_id, desk)`.

Guarantees:
  - Strict `catalog_revision` check against current `catalog/kb.sqlite` (unless
    `--allow-revision-mismatch` is passed).
  - Zero mutation of global `factors.empirical_status` or `factors_unified.jsonl.gz`.
  - Zero mutation of any other trading desk's overrides.
  - Non-empty `metrics` dict on every override row (packing `stamp_key`,
    `kb_catalog_revision`, `wave`, and `note` fallback from `reason`), matching
    `validate_kb.py`'s `ashare_lft` attribution invariant.
"""

from __future__ import annotations

import argparse
import collections
import gzip
import json
import os
import sys
from pathlib import Path
from typing import Any

KB_ROOT = Path(__file__).resolve().parents[1]
if str(KB_ROOT) not in sys.path:
    sys.path.insert(0, str(KB_ROOT))
TOOLS_DIR = KB_ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from kb_client import ResearchKB, normalize_desk  # noqa: E402
from schema import EMPIRICAL_STATUS  # noqa: E402

CATALOG_DIR = KB_ROOT / "catalog"
UNIFIED_FACTORS_PATH = CATALOG_DIR / "factors_unified.jsonl.gz"
OVERRIDES_PATH = CATALOG_DIR / "factor_desk_overrides.jsonl"

ALLOWED_DESKS = frozenset(
    {
        "cn_equity",
        "futures_commodity",
        "futures_index",
        "futures_treasury",
        "hft_maker",
        "etf_lof",
        "convertible_bond",
        "options",
    }
)
ALLOWED_STATUS = frozenset(EMPIRICAL_STATUS)


def _load_unified_factors(path: Path) -> dict[str, dict[str, Any]]:
    factors: dict[str, dict[str, Any]] = {}
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        for ln in fh:
            if not ln.strip():
                continue
            rec = json.loads(ln)
            factors[str(rec["factor_id"])] = rec
    return factors


def _load_existing_overrides(path: Path) -> dict[tuple[str, str], dict[str, Any]]:
    by_key: dict[tuple[str, str], dict[str, Any]] = {}
    if not path.is_file():
        return by_key
    for idx, ln in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        s = ln.strip()
        if not s or s.startswith("#"):
            continue
        rec = json.loads(s)
        key = (str(rec["factor_id"]).strip(), str(rec["desk"]).strip())
        if key in by_key:
            raise ValueError(f"{path}:{idx}: duplicate override key {key}")
        by_key[key] = rec
    return by_key


def _canonical_json(obj: dict[str, Any]) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True)


def _atomic_write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_suffix(path.suffix + ".tmp")
    tmp_path.write_text(text, encoding="utf-8")
    os.replace(tmp_path, path)


def _validate_and_normalize_bundle(
    bundle: dict[str, Any],
    *,
    allow_revision_mismatch: bool,
) -> tuple[str, list[dict[str, Any]], dict[str, Any]]:
    schema_ver = str(bundle.get("schema_version") or "")
    if schema_ver != "2.1":
        raise ValueError(f"Expected schema_version='2.1', got {schema_ver!r}")

    desk = normalize_desk(bundle.get("desk"))
    if not desk or desk not in ALLOWED_DESKS:
        raise ValueError(f"Invalid bundle desk: {bundle.get('desk')!r} (normalized={desk!r})")

    bundle_rev = str(bundle.get("kb_catalog_revision") or "").strip()
    if not bundle_rev:
        raise ValueError("Bundle missing kb_catalog_revision")

    with ResearchKB(KB_ROOT) as kb:
        cur_rev = str(kb.version_info().get("catalog_revision") or "")
    if cur_rev != bundle_rev and not allow_revision_mismatch:
        raise ValueError(
            f"kb_catalog_revision mismatch: bundle={bundle_rev!r} != current kb.sqlite={cur_rev!r}. "
            "Pass --allow-revision-mismatch only if intentionally re-importing against a newer revision."
        )

    updates = bundle.get("updates")
    if not isinstance(updates, list):
        raise ValueError("Bundle 'updates' must be a list")

    expected_total = bundle.get("total_unique_updates")
    if expected_total is not None and len(updates) != int(expected_total):
        raise ValueError(
            f"len(updates)={len(updates)} != total_unique_updates={expected_total}"
        )

    factors = _load_unified_factors(UNIFIED_FACTORS_PATH)
    source_project = str(bundle.get("source_repo") or "ashare_lft").strip().lower()
    updated_at = str(bundle.get("generated_at_utc") or "").strip()
    stamp_key = str(bundle.get("stamp_key") or "").strip()

    seen_fids: set[str] = set()
    status_counter: collections.Counter[str] = collections.Counter()
    wave_x_status: dict[str, dict[str, int]] = collections.defaultdict(lambda: collections.defaultdict(int))
    override_rows: list[dict[str, Any]] = []
    strong_highlights: list[dict[str, Any]] = []

    for idx, u in enumerate(updates):
        if not isinstance(u, dict):
            raise ValueError(f"updates[{idx}] is not a dict")
        fid = str(u.get("factor_id") or "").strip()
        if not fid:
            raise ValueError(f"updates[{idx}] missing factor_id")
        if fid in seen_fids:
            raise ValueError(f"Duplicate factor_id in bundle: {fid}")
        seen_fids.add(fid)

        u_desk = normalize_desk(u.get("desk"))
        if u_desk != desk:
            raise ValueError(
                f"updates[{idx}] ({fid}) desk={u.get('desk')!r} (normalized={u_desk!r}) != bundle desk {desk!r}"
            )

        emp_status = str(u.get("empirical_status") or "").strip()
        if emp_status not in ALLOWED_STATUS:
            raise ValueError(f"updates[{idx}] ({fid}) invalid empirical_status={emp_status!r}")

        fac = factors.get(fid)
        if fac is None:
            raise ValueError(f"updates[{idx}] factor_id not found in factors_unified.jsonl.gz: {fid}")
        if bool(fac.get("superseded_by_curated")):
            raise ValueError(f"updates[{idx}] targets superseded_by_curated factor_id: {fid}")

        note = str(u.get("note") or u.get("reason") or "").strip()
        if not note:
            raise ValueError(f"updates[{idx}] ({fid}) missing both note and reason")

        wave = str(u.get("wave") or "").strip()
        metrics_payload: dict[str, Any] = {
            "stamp_key": stamp_key,
            "kb_catalog_revision": bundle_rev,
            "wave": wave,
            "note": note,
        }
        for opt_key in ("panel_id", "base_panel", "dup_of", "tag"):
            if opt_key in u and u[opt_key] is not None:
                metrics_payload[opt_key] = u[opt_key]
        raw_metrics = u.get("metrics")
        if isinstance(raw_metrics, dict) and len(raw_metrics) > 0:
            metrics_payload["metrics"] = raw_metrics

        ov = {
            "factor_id": fid,
            "desk": desk,
            "empirical_status": emp_status,
            "source_project": source_project,
            "updated_at": updated_at,
            "metrics": metrics_payload,
        }
        override_rows.append(ov)
        status_counter[emp_status] += 1
        wave_x_status[wave or "unknown"][emp_status] += 1

        if emp_status == "local_oos_verified_strong":
            strong_highlights.append(
                {
                    "factor_id": fid,
                    "wave": wave,
                    "panel_id": u.get("panel_id"),
                    "note": note,
                    "metrics": raw_metrics if isinstance(raw_metrics, dict) else {},
                }
            )

    expected_counts = bundle.get("status_counts")
    if isinstance(expected_counts, dict):
        expected_norm = {str(k): int(v) for k, v in expected_counts.items()}
        actual_norm = dict(status_counter)
        if actual_norm != expected_norm:
            raise ValueError(
                f"status_counts mismatch: actual={actual_norm} != bundle={expected_norm}"
            )

    benchmark_summary: dict[str, Any] = {
        "benchmark_id": stamp_key,
        "schema_version": schema_ver,
        "source_repo": bundle.get("source_repo"),
        "desk": desk,
        "kb_catalog_revision_input": bundle_rev,
        "generated_at_utc": updated_at,
        "source_wave_counts": bundle.get("source_wave_counts") or {},
        "total_unique_updates": len(override_rows),
        "skipped_unknown_factor_ids": bundle.get("skipped_unknown_factor_ids"),
        "status_counts": dict(sorted(status_counter.items())),
        "wave_x_status": {
            w: dict(sorted(counts.items()))
            for w, counts in sorted(wave_x_status.items())
        },
        "local_oos_verified_strong_highlights": sorted(
            strong_highlights, key=lambda r: (r["wave"], r["factor_id"])
        ),
    }
    return desk, override_rows, benchmark_summary


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Idempotently import a downstream per-desk empirical writeback bundle into Research_KB."
    )
    parser.add_argument("--bundle", required=True, help="Path to writeback bundle JSON file")
    parser.add_argument(
        "--allow-revision-mismatch",
        action="store_true",
        help="Allow import even if bundle kb_catalog_revision differs from current kb.sqlite",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Validate and report planned changes without modifying files",
    )
    parser.add_argument(
        "--benchmark-out",
        help="Optional path to write compact empirical benchmark summary JSON",
    )
    args = parser.parse_args()

    bundle_path = Path(args.bundle)
    bundle = json.loads(bundle_path.read_text(encoding="utf-8"))

    desk, new_rows, benchmark_summary = _validate_and_normalize_bundle(
        bundle,
        allow_revision_mismatch=args.allow_revision_mismatch,
    )

    by_key = _load_existing_overrides(OVERRIDES_PATH)
    other_desk_before = sum(1 for (_, d) in by_key if d != desk)

    inserted = 0
    updated = 0
    unchanged = 0
    for row in new_rows:
        key = (row["factor_id"], row["desk"])
        prev = by_key.get(key)
        if prev is None:
            inserted += 1
            by_key[key] = row
        elif _canonical_json(prev) != _canonical_json(row):
            updated += 1
            by_key[key] = row
        else:
            unchanged += 1

    other_desk_after = sum(1 for (_, d) in by_key if d != desk)
    if other_desk_after != other_desk_before:
        raise RuntimeError(
            f"Safety invariant failed: other-desk override count changed {other_desk_before} -> {other_desk_after}"
        )

    print(
        f"[import_desk_writeback] validated desk={desk} rev={benchmark_summary['kb_catalog_revision_input']} "
        f"total={len(new_rows)} | inserted={inserted} updated={updated} unchanged={unchanged} | "
        f"other_desk_rows={other_desk_after} dry_run={args.dry_run}"
    )

    if args.dry_run:
        return 0

    ordered_keys = sorted(by_key.keys(), key=lambda kd: (kd[1], kd[0]))
    content = "".join(
        json.dumps(by_key[k], ensure_ascii=False) + "\n" for k in ordered_keys
    )
    _atomic_write_text(OVERRIDES_PATH, content)
    print(f"[import_desk_writeback] wrote {len(ordered_keys)} total override rows -> {OVERRIDES_PATH}")

    if args.benchmark_out:
        bench_path = Path(args.benchmark_out)
        _atomic_write_text(
            bench_path,
            json.dumps(benchmark_summary, ensure_ascii=False, indent=2) + "\n",
        )
        print(f"[import_desk_writeback] wrote benchmark summary -> {bench_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
