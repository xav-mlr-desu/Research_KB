#!/usr/bin/env python3
"""Idempotent empirical writeback of Ashare_LFT P0/P1 OOS results (2026-12-20) into Research_KB v2.0.

Reads single-source-of-truth outputs from Ashare_LFT:
  - configs/champions.yaml
  - outputs/screens/p1_kb_intraday_v2/factor_screen_v2_summary.csv
  - outputs/research_kb_p1_screen/p37_ablation/p37_overlay_ablation_summary.csv
  - outputs/ablations/p38_kb_p1_neut_and_veto/summary.csv

Writes:
  - catalog/empirical_benchmarks/p0_p1_ashare_oos_20261220.json
  - Updates `empirical_status` & `empirical_metrics["ashare_lft_oos_20261220"]` identically in:
      * catalog/factors_curated.jsonl
      * catalog/factors_unified.jsonl.gz
"""

from __future__ import annotations

import csv
import gzip
import json
from pathlib import Path
from typing import Any

import yaml

KB_ROOT = Path(__file__).resolve().parents[1]
ASHARE_ROOT = Path("/home/xav/project/Ashare_LFT")

BENCHMARK_OUT = KB_ROOT / "catalog" / "empirical_benchmarks" / "p0_p1_ashare_oos_20261220.json"
CURATED_PATH = KB_ROOT / "catalog" / "factors_curated.jsonl"
UNIFIED_PATH = KB_ROOT / "catalog" / "factors_unified.jsonl.gz"

STAMP_KEY = "ashare_lft_oos_20261220"

# Verified curated factor_id -> (empirical_status, matched P0/P1 panel names, concise verdict note)
FACTOR_UPDATES: dict[str, tuple[str, list[str], str]] = {
    "KB_wx_3255612153_2247484599_1_01_IDEAL_AMP": (
        "local_oos_verified_strong",
        ["NEG_KB_IDEAL_AMP_20D"],
        "P0 KB_Slicing3_Comp member; promoted in Champion P36_Arm4_SG08_W206_KB06_On_Arm6 (SmartAuc 698d IR=2.011, Cont_VWAP IR=1.828).",
    ),
    "KB_wx_3255612153_2247513706_1_04_IDEAL_AMP": (
        "local_oos_verified_strong",
        ["NEG_KB_IDEAL_AMP_20D"],
        "P0 KB_Slicing3_Comp member (V(0.25) ideal amplitude); promoted in Champion P36_Arm4_SG08_W206_KB06_On_Arm6.",
    ),
    "KB_wx_3255612153_2247486891_1_01_IDEAL_REV": (
        "local_oos_verified_strong",
        ["NEG_KB_IDEAL_REV_AMT_20D"],
        "P0 KB_Slicing3_Comp member (ideal reversal); promoted in Champion P36_Arm4_SG08_W206_KB06_On_Arm6.",
    ),
    "KB_wx_3255612153_2247486200_1_04_TURN_CUT_MOM": (
        "local_oos_verified_strong",
        ["KB_TURN_PULSE_RET_60D"],
        "P0 KB_Slicing3_Comp member (turnover-cut momentum); promoted in Champion P36_Arm4_SG08_W206_KB06_On_Arm6.",
    ),
    "KB_wx_3255612153_2247606415_1_01_SMART_PRICE_IMPACT": (
        "local_oos_verified_strong",
        ["KB_SM_PX_IMPACT", "KB_SM_PX_IMPACT_5D", "KB_SM_PX_IMPACT_10D"],
        "P1 Factor Screen V2 LONG_ALPHA/FAST_ALPHA (1932d x 5466 tickers); tree-external overlays rejected vs P36_Arm4; candidate for upstream GBDT retraining.",
    ),
    "KB_wx_3255612153_2247606415_1_02_SMART_VOL_DECAY": (
        "local_oos_verified_strong",
        ["KB_SM_VOL_DECAY_5D", "KB_SM_VOL_DECAY_10D"],
        "P1 Factor Screen V2 LONG_ALPHA (strong CNE6-neut 5d ICIR); tree-external overlays rejected vs P36_Arm4; candidate for upstream GBDT retraining.",
    ),
    "KB_wx_3255612153_2247606415_1_04_SMART_ORDER_IMPACT": (
        "local_oos_verified_strong",
        ["KB_SM_ORD_IMP_DIR", "KB_SM_ORD_IMP_DIR_5D", "KB_SM_ORD_IMP_DIR_10D"],
        "P1 Factor Screen V2 FAST_ALPHA/CANDIDATE_NEEDS_ABLATION; strong positive orthogonal ICIR; candidate for upstream GBDT retraining.",
    ),
    "KB_wx_3255612153_2247606415_1_03_SMART_TRADE_PATIENT": (
        "local_oos_verified_weak",
        ["KB_SM_TRD_PATIENT_5D", "KB_SM_TRD_PATIENT_10D"],
        "P1 Factor Screen V2 CANDIDATE_NEEDS_ABLATION; weaker CNE6-neutralized 5d ICIR than price/vol/order impact variants.",
    ),
    "KB_wx_3255612153_H5sjSY_Y5Jawii3jWkjtuw_01_JUMPVAR": (
        "local_oos_verified_strong",
        ["KB_JV_RKURT", "KB_JV_RKURT_5D", "KB_JV_RSKEW_5D", "KB_JV_RS_ASYM_5D", "KB_JV_JUMP_RATIO"],
        "P1 Factor Screen V2 top LONG_ALPHA (KB_JV_RKURT) + SHORT_VETO (KB_JV_JUMP_RATIO); P38 risk-toxicity penalty (1.997) >> linear additive (1.887), yet below P36_Arm4 (2.011).",
    ),
    "KB_wx_3255612153_H5sjSY_Y5Jawii3jWkjtuw_03_BASISFP": (
        "local_oos_verified_strong",
        ["KB_BF_AMT_CURV", "KB_BF_AMT_CURV_5D", "KB_BF_AMT_CURV_10D"],
        "P1 Factor Screen V2 strong orthogonal & CNE6-neut signal with notable size tilt & SH/SZ gap; exchange-neut beat raw in P37; candidate for upstream retraining.",
    ),
    "KB_wx_3255612153_H5sjSY_Y5Jawii3jWkjtuw_02_SPECTRAL": (
        "local_oos_verified_weak",
        ["KB_SP_RET_CENTROID", "KB_SP_RET_LOWFREQ", "KB_SP_RET_LOWFREQ_5D"],
        "P1 Factor Screen V2 mixed signals (1 LONG_ALPHA KB_SP_RET_LOWFREQ_5D, others weaker CNE6-neut ICIR).",
    ),
}


def _read_csv_rows(path: Path) -> list[dict[str, Any]]:
    with path.open("r", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def _to_float_or_none(val: Any) -> float | None:
    if val is None or val == "":
        return None
    try:
        return round(float(val), 6)
    except (TypeError, ValueError):
        return None


def _build_benchmark_payload() -> tuple[dict[str, Any], dict[str, dict[str, Any]]]:
    champ_doc = yaml.safe_load((ASHARE_ROOT / "configs" / "champions.yaml").read_text(encoding="utf-8"))
    mainline = champ_doc["champions"]["zz1000_100m_mainline"]

    screen_rows = _read_csv_rows(
        ASHARE_ROOT / "outputs" / "screens" / "p1_kb_intraday_v2" / "factor_screen_v2_summary.csv"
    )
    role_counts: dict[str, int] = {}
    screen_by_name: dict[str, dict[str, Any]] = {}
    for row in screen_rows:
        tag = str(row.get("role_tag", "UNKNOWN"))
        role_counts[tag] = role_counts.get(tag, 0) + 1
        screen_by_name[row["name"]] = {
            "name": row["name"],
            "is_icir": _to_float_or_none(row.get("is_icir")),
            "oos_orth_arm2_1d_icir": _to_float_or_none(row.get("oos_orth_arm2_1d_icir")),
            "oos_cne6_neut_5d_icir": _to_float_or_none(row.get("oos_cne6_neut_5d_icir")),
            "corr_size": _to_float_or_none(row.get("corr_size")),
            "top10_minus_mkt_5d_bp": _to_float_or_none(row.get("top10_minus_mkt_5d_bp")),
            "bot10_minus_mkt_5d_bp": _to_float_or_none(row.get("bot10_minus_mkt_5d_bp")),
            "ac1": _to_float_or_none(row.get("ac1")),
            "sh_sz_gap": _to_float_or_none(row.get("sh_sz_gap")),
            "role_tag": tag,
        }

    p37_rows = _read_csv_rows(
        ASHARE_ROOT / "outputs" / "research_kb_p1_screen" / "p37_ablation" / "p37_overlay_ablation_summary.csv"
    )
    p37_compact = [
        {
            "arm": r["arm"],
            "exec_mode": r["exec_mode"],
            "698d_ir": _to_float_or_none(r.get("698d_ir")),
            "698d_ann_net_pct": _to_float_or_none(r.get("698d_ann_net_pct")),
            "698d_excess_ann_pct": _to_float_or_none(r.get("698d_excess_ann_pct")),
            "698d_active_mdd_pct": _to_float_or_none(r.get("698d_active_mdd_pct")),
            "493d_ir": _to_float_or_none(r.get("493d_ir")),
            "rev924_cum_exc_pct": _to_float_or_none(r.get("rev924_cum_exc_pct")),
            "verdict": r.get("verdict"),
        }
        for r in p37_rows
        if r.get("arm", "").startswith("P37_")
    ]

    p38_rows = _read_csv_rows(
        ASHARE_ROOT / "outputs" / "ablations" / "p38_kb_p1_neut_and_veto" / "summary.csv"
    )
    p38_compact = [
        {
            "arm": r["arm"],
            "exec_mode": r["exec_mode"],
            "698d_ir": _to_float_or_none(r.get("698d_ir")),
            "698d_ann_net_pct": _to_float_or_none(r.get("698d_ann_net_pct")),
            "698d_excess_ann_pct": _to_float_or_none(r.get("698d_excess_ann_pct")),
            "698d_active_mdd_pct": _to_float_or_none(r.get("698d_active_mdd_pct")),
            "493d_ir": _to_float_or_none(r.get("493d_ir")),
            "rev924_cum_exc_pct": _to_float_or_none(r.get("rev924_cum_exc_pct")),
            "verdict": r.get("verdict"),
        }
        for r in p38_rows
    ]

    benchmark: dict[str, Any] = {
        "benchmark_id": STAMP_KEY,
        "source_repo": "Ashare_LFT",
        "source_commit": "e6dcb46",
        "evaluated_at": "2026-12-20",
        "universe_and_cost": "100M CNY ZZ1000 Index Enhance, strict L2 spread + sqrt(p)/power_1_5 impact, SmartAuc & Cont_VWAP",
        "windows": {
            "is": ["2019-01-02", "2023-12-29"],
            "oos_698d": ["2024-01-02", "2026-11-20"],
            "panel_extraction": "1932d (2019-01-02..2026-12-18) x 5466 tickers x 21 .fea panels",
        },
        "p0_champion": {
            "arm": mainline["arm"],
            "experiment_id": mainline["experiment_id"],
            "promoted_at": mainline["promoted_at"],
            "metrics": mainline["metrics"],
            "overlay_members": ["NEG_KB_IDEAL_AMP_20D", "NEG_KB_IDEAL_REV_AMT_20D", "KB_TURN_PULSE_RET_60D"],
        },
        "p1_factor_screen_v2": {
            "screen_id": "p1_kb_intraday_v2",
            "total_candidates": len(screen_rows),
            "role_tag_counts": dict(sorted(role_counts.items())),
            "short_veto_candidates": [v for v in screen_by_name.values() if v["role_tag"] == "SHORT_VETO"],
            "top_10_by_abs_oos_orth_1d": sorted(
                screen_by_name.values(),
                key=lambda x: abs(x["oos_orth_arm2_1d_icir"] or 0.0),
                reverse=True,
            )[:10],
        },
        "p37_tree_external_ablation": p37_compact,
        "p38_declarative_ablation": p38_compact,
        "key_findings": [
            "P0 KB_Slicing3_Comp promoted into Champion P36_Arm4_SG08_W206_KB06_On_Arm6 (SmartAuc 698d IR=2.011, Cont_VWAP IR=1.828).",
            "All 21 P1 intraday/L3 panels achieved high coverage (99.4%-99.8%) and strong CNE6-neutralized orthogonal signals.",
            "All tree-external P1 overlays in P37 and P38 returned REJECT_NO_NET_EDGE vs P36_Arm4.",
            "In P38, injecting P1 into the risk toxicity cone (P38_Arm3: 1.997/1.815) decisively beat linear additive blending (P38_Arm1: 1.887/1.699).",
            "Recommended path: feed IS-selected P1 features into upstream GBDT/Huber retraining (P39).",
        ],
    }
    return benchmark, screen_by_name


def _apply_updates(rows: list[dict[str, Any]], screen_by_name: dict[str, dict[str, Any]], label: str) -> int:
    seen: set[str] = set()
    updated = 0
    for rec in rows:
        fid = rec.get("factor_id")
        if fid not in FACTOR_UPDATES:
            continue
        seen.add(fid)
        status, panel_names, note = FACTOR_UPDATES[fid]
        rec["empirical_status"] = status
        metrics = dict(rec.get("empirical_metrics") or {})
        panel_metrics = [screen_by_name[nm] for nm in panel_names if nm in screen_by_name]
        metrics[STAMP_KEY] = {
            "status": status,
            "source_commit": "e6dcb46",
            "evaluated_at": "2026-12-20",
            "matched_panels": panel_names,
            "panel_screen_v2": panel_metrics,
            "verdict_note": note,
        }
        rec["empirical_metrics"] = metrics
        updated += 1

    missing = sorted(set(FACTOR_UPDATES) - seen)
    if missing:
        raise AssertionError(f"{label}: missing expected factor_ids: {missing}")
    return updated


def main() -> int:
    benchmark, screen_by_name = _build_benchmark_payload()
    BENCHMARK_OUT.parent.mkdir(parents=True, exist_ok=True)
    BENCHMARK_OUT.write_text(json.dumps(benchmark, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[writeback] Wrote {BENCHMARK_OUT}")

    # Update curated JSONL
    cur_rows = [json.loads(ln) for ln in CURATED_PATH.read_text(encoding="utf-8").splitlines() if ln.strip()]
    n_cur = _apply_updates(cur_rows, screen_by_name, "factors_curated.jsonl")
    CURATED_PATH.write_text(
        "\n".join(json.dumps(r, ensure_ascii=False) for r in cur_rows) + "\n",
        encoding="utf-8",
    )
    print(f"[writeback] Updated {n_cur}/{len(FACTOR_UPDATES)} rows in {CURATED_PATH}")

    # Update unified JSONL.GZ
    uni_rows: list[dict[str, Any]] = []
    with gzip.open(UNIFIED_PATH, "rt", encoding="utf-8") as fh:
        for ln in fh:
            if ln.strip():
                uni_rows.append(json.loads(ln))
    n_uni = _apply_updates(uni_rows, screen_by_name, "factors_unified.jsonl.gz")
    with gzip.open(UNIFIED_PATH, "wt", encoding="utf-8") as fh:
        for r in uni_rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"[writeback] Updated {n_uni}/{len(FACTOR_UPDATES)} rows in {UNIFIED_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
