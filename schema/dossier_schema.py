"""Structured Asset Dossier schema (v2.0) for Research_KB.

Asset dossiers (`asset_dossiers/<asset_id>.md`) encode institutional domain
mechanics, first/second-order pricing anchors, real historical asymmetric traps,
Mandatory Data Contracts mapped to local data lakes, extreme-regime risk
guardrails, and Pre-Design Mandatory Gate checklists.
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Sequence
from pathlib import Path
from typing import Any

import yaml

from .taxonomy import ASSETS, MARKET_REGIONS, MIGRATION_DESKS, SCHEMA_VERSION

DOSSIER_SCHEMA_VERSION = SCHEMA_VERSION

DOSSIER_STATUSES: tuple[str, ...] = (
    "active",
    "draft",
    "deprecated",
)

DOSSIER_DATA_STATUSES: tuple[str, ...] = (
    "live",
    "partial",
    "missing_critical",
    "missing_optional",
)

DATA_FIELD_IMPORTANCE: tuple[str, ...] = (
    "mandatory",
    "recommended",
)

PRICING_ANCHOR_ORDERS: tuple[str, ...] = (
    "first_order",
    "second_order",
)

CHECKLIST_SEVERITIES: tuple[str, ...] = (
    "blocker",
    "critical",
    "warning",
)

# Allowed target_desks values (MIGRATION_DESKS + hft_maker + multi_asset)
DOSSIER_TARGET_DESKS: tuple[str, ...] = tuple(
    list(MIGRATION_DESKS) + ["hft_maker", "multi_asset"]
)

REQUIRED_DOSSIER_FIELDS: tuple[str, ...] = (
    "schema_version",
    "dossier_id",
    "asset_id",
    "title_zh",
    "title_en",
    "status",
    "version",
    "last_verified_date",
    "market_region",
    "exchanges",
    "instruments",
    "target_desks",
    "sub_sectors",
    "summary",
    "contract_mechanics",
    "pricing_anchors",
    "historical_traps",
    "mandatory_data_contract",
    "regime_guardrails",
    "design_checklist",
    "authoritative_reports",
    "exchange_rulebooks",
    "dossier_rel_path",
)

REQUIRED_DOSSIER_SECTIONS: tuple[str, ...] = (
    "## 1. 合约物理与交易所制度规则",
    "## 2. 一阶与二阶定价锚及核心驱动因素",
    "## 3. 历史真实踩坑案例与非对称死亡陷阱",
    "## 4. 实盘必接字段清单（Mandatory Data Contract）",
    "## 5. Regime 极端分位风控护栏建议",
    "## 6. 权威溯源研报与交易所手册索引",
)

DOSSIER_ASSET_ALIASES: dict[str, str] = {
    "treasury": "futures_treasury",
    "treasury_futures": "futures_treasury",
    "bond_futures": "futures_treasury",
    "cgb_futures": "futures_treasury",
    "rates": "futures_treasury",
    "ts": "futures_treasury",
    "tf": "futures_treasury",
    "t": "futures_treasury",
    "tl": "futures_treasury",
    "index_futures": "futures_index",
    "idx_futures": "futures_index",
    "if": "futures_index",
    "ih": "futures_index",
    "ic": "futures_index",
    "im": "futures_index",
    "commodity": "futures_commodity",
    "commodities": "futures_commodity",
    "cta": "futures_commodity",
    "futures": "futures_commodity",
    "ashare": "equity",
    "a_share": "equity",
    "cn_equity": "equity",
    "stock": "equity",
    "stocks": "equity",
    "etf": "etf_lof",
    "lof": "etf_lof",
    "qdii": "etf_lof",
    "cbond": "convertible_bond",
    "cb": "convertible_bond",
    "convertible": "convertible_bond",
    "options_eq": "options_equity",
    "equity_options": "options_equity",
    "index_options": "options_equity",
    "etf_options": "options_equity",
    "options": "options_equity",
    "io": "options_equity",
    "ho": "options_equity",
    "mo": "options_equity",
    "options_comm": "options_commodity",
    "commodity_options": "options_commodity",
    "futures_options": "options_commodity",
}


def parse_dossier_markdown(path: Path) -> tuple[dict[str, Any], str]:
    """Parse a structured asset dossier Markdown file into (frontmatter_dict, body_markdown)."""
    raw = path.read_text(encoding="utf-8")
    if not raw.startswith("---\n"):
        raise ValueError(f"Missing YAML frontmatter in dossier: {path}")
    end = raw.find("\n---\n", 4)
    if end == -1:
        raise ValueError(f"Unclosed YAML frontmatter in dossier: {path}")
    fm = yaml.safe_load(raw[4:end])
    if not isinstance(fm, dict):
        raise ValueError(f"Dossier frontmatter is not a YAML mapping: {path}")
    body = raw[end + 5:]
    return fm, body


def validate_dossier_record(
    fm: dict[str, Any],
    body: str,
    *,
    actual_rel_path: str | None = None,
    valid_report_ids: set[str] | None = None,
) -> list[str]:
    """Validate one asset dossier frontmatter + Markdown body; returns list of error messages."""
    errors: list[str] = []
    did = str(fm.get("dossier_id") or fm.get("asset_id") or actual_rel_path or "unknown")
    ctx = f"dossier:{did}"

    if str(fm.get("schema_version") or "") != DOSSIER_SCHEMA_VERSION:
        errors.append(
            f"{ctx}: schema_version={fm.get('schema_version')!r} != {DOSSIER_SCHEMA_VERSION!r}"
        )

    for k in REQUIRED_DOSSIER_FIELDS:
        if k not in fm:
            errors.append(f"{ctx}: missing required field {k!r}")

    asset_id = str(fm.get("asset_id") or "")
    if asset_id not in ASSETS:
        errors.append(f"{ctx}: invalid asset_id={asset_id!r} (must be in schema.ASSETS)")
    expected_did = f"dossier_{asset_id}" if asset_id else ""
    if expected_did and str(fm.get("dossier_id") or "") != expected_did:
        errors.append(f"{ctx}: dossier_id={fm.get('dossier_id')!r} != expected {expected_did!r}")

    if fm.get("status") not in DOSSIER_STATUSES:
        errors.append(f"{ctx}: invalid status={fm.get('status')!r}")
    if fm.get("market_region") not in MARKET_REGIONS:
        errors.append(f"{ctx}: invalid market_region={fm.get('market_region')!r}")

    for sfield in ("title_zh", "title_en", "version", "last_verified_date", "summary"):
        if not str(fm.get(sfield) or "").strip():
            errors.append(f"{ctx}: empty {sfield}")

    for lfield in ("exchanges", "instruments", "target_desks"):
        val = fm.get(lfield)
        if not isinstance(val, list) or not val:
            errors.append(f"{ctx}.{lfield}: must be non-empty list")
    if isinstance(fm.get("target_desks"), list):
        bad_desks = [d for d in fm["target_desks"] if d not in DOSSIER_TARGET_DESKS]
        if bad_desks:
            errors.append(f"{ctx}.target_desks: invalid desks {bad_desks}")

    sub_sectors = fm.get("sub_sectors")
    if not isinstance(sub_sectors, list):
        errors.append(f"{ctx}.sub_sectors: expected list")
    elif asset_id == "futures_commodity":
        joined = " ".join(str(x) for x in sub_sectors)
        for req_sec in ("黑色", "有色", "能化", "农产品", "贵金属"):
            if req_sec not in joined:
                errors.append(f"{ctx}.sub_sectors: futures_commodity missing sub-sector {req_sec!r}")

    cm = fm.get("contract_mechanics")
    if not isinstance(cm, dict) or len(cm) < 4:
        errors.append(f"{ctx}.contract_mechanics: expected dict with >= 4 structured rule keys")

    # Pricing anchors
    anchors = fm.get("pricing_anchors")
    if not isinstance(anchors, list) or len(anchors) < 2:
        errors.append(f"{ctx}.pricing_anchors: expected list with >= 2 entries")
    else:
        orders_seen: set[str] = set()
        for idx, item in enumerate(anchors):
            if not isinstance(item, dict):
                errors.append(f"{ctx}.pricing_anchors[{idx}]: expected dict")
                continue
            order = item.get("order")
            if order not in PRICING_ANCHOR_ORDERS:
                errors.append(f"{ctx}.pricing_anchors[{idx}]: invalid order={order!r}")
            else:
                orders_seen.add(str(order))
            for rk in ("name", "formula_or_mechanism", "primary_drivers", "blind_spot_if_ignored"):
                if not item.get(rk):
                    errors.append(f"{ctx}.pricing_anchors[{idx}]: missing {rk!r}")
        if orders_seen != set(PRICING_ANCHOR_ORDERS):
            errors.append(f"{ctx}.pricing_anchors: must cover both first_order and second_order")

    # Historical traps
    traps = fm.get("historical_traps")
    seen_traps: set[str] = set()
    if not isinstance(traps, list) or len(traps) < 2:
        errors.append(f"{ctx}.historical_traps: expected list with >= 2 real historical traps")
    else:
        for idx, item in enumerate(traps):
            if not isinstance(item, dict):
                errors.append(f"{ctx}.historical_traps[{idx}]: expected dict")
                continue
            tid = str(item.get("trap_id") or "").strip()
            if not tid:
                errors.append(f"{ctx}.historical_traps[{idx}]: missing trap_id")
            elif tid in seen_traps:
                errors.append(f"{ctx}.historical_traps: duplicate trap_id={tid!r}")
            seen_traps.add(tid)
            for rk in ("event_date", "title", "mechanism", "asymmetric_loss_profile", "prevention_rule"):
                if not str(item.get(rk) or "").strip():
                    errors.append(f"{ctx}.historical_traps[{idx}]: missing {rk!r}")

    # Mandatory Data Contract
    mdc = fm.get("mandatory_data_contract")
    seen_fields: set[str] = set()
    if not isinstance(mdc, list) or len(mdc) < 3:
        errors.append(f"{ctx}.mandatory_data_contract: expected list with >= 3 fields")
    else:
        for idx, item in enumerate(mdc):
            if not isinstance(item, dict):
                errors.append(f"{ctx}.mandatory_data_contract[{idx}]: expected dict")
                continue
            fid = str(item.get("field_id") or "").strip()
            if not fid:
                errors.append(f"{ctx}.mandatory_data_contract[{idx}]: missing field_id")
            elif fid in seen_fields:
                errors.append(f"{ctx}.mandatory_data_contract: duplicate field_id={fid!r}")
            seen_fields.add(fid)
            if item.get("importance") not in DATA_FIELD_IMPORTANCE:
                errors.append(f"{ctx}.mandatory_data_contract[{idx}]: invalid importance={item.get('importance')!r}")
            if item.get("local_status") not in DOSSIER_DATA_STATUSES:
                errors.append(
                    f"{ctx}.mandatory_data_contract[{idx}]: invalid local_status={item.get('local_status')!r}"
                )
            for rk in ("name", "local_lake_path", "update_freq"):
                if not str(item.get(rk) or "").strip():
                    errors.append(f"{ctx}.mandatory_data_contract[{idx}]: missing {rk!r}")
            if "exact_columns" not in item or not isinstance(item.get("exact_columns"), list):
                errors.append(f"{ctx}.mandatory_data_contract[{idx}]: exact_columns must be a list")

    # Regime guardrails
    guardrails = fm.get("regime_guardrails")
    seen_gr: set[str] = set()
    if not isinstance(guardrails, list) or len(guardrails) < 2:
        errors.append(f"{ctx}.regime_guardrails: expected list with >= 2 guardrails")
    else:
        for idx, item in enumerate(guardrails):
            if not isinstance(item, dict):
                errors.append(f"{ctx}.regime_guardrails[{idx}]: expected dict")
                continue
            gid = str(item.get("guardrail_id") or "").strip()
            if not gid:
                errors.append(f"{ctx}.regime_guardrails[{idx}]: missing guardrail_id")
            elif gid in seen_gr:
                errors.append(f"{ctx}.regime_guardrails: duplicate guardrail_id={gid!r}")
            seen_gr.add(gid)
            for rk in ("indicator", "normal_regime", "extreme_threshold", "action_rule", "rationale"):
                if not str(item.get(rk) or "").strip():
                    errors.append(f"{ctx}.regime_guardrails[{idx}]: missing {rk!r}")

    # Pre-Design Checklist
    checklist = fm.get("design_checklist")
    seen_checks: set[str] = set()
    if not isinstance(checklist, list) or len(checklist) < 4:
        errors.append(f"{ctx}.design_checklist: expected list with >= 4 items")
    else:
        has_blocker = False
        for idx, item in enumerate(checklist):
            if not isinstance(item, dict):
                errors.append(f"{ctx}.design_checklist[{idx}]: expected dict")
                continue
            cid = str(item.get("check_id") or "").strip()
            if not cid:
                errors.append(f"{ctx}.design_checklist[{idx}]: missing check_id")
            elif cid in seen_checks:
                errors.append(f"{ctx}.design_checklist: duplicate check_id={cid!r}")
            seen_checks.add(cid)
            sev = item.get("severity")
            if sev not in CHECKLIST_SEVERITIES:
                errors.append(f"{ctx}.design_checklist[{idx}]: invalid severity={sev!r}")
            if sev == "blocker":
                has_blocker = True
            for rk in ("category", "question", "required_evidence", "failure_consequence"):
                if not str(item.get(rk) or "").strip():
                    errors.append(f"{ctx}.design_checklist[{idx}]: missing {rk!r}")
            linked = item.get("linked_data_fields")
            if not isinstance(linked, list):
                errors.append(f"{ctx}.design_checklist[{idx}]: linked_data_fields must be a list")
            else:
                unknown_f = [x for x in linked if x not in seen_fields]
                if unknown_f:
                    errors.append(
                        f"{ctx}.design_checklist[{cid}]: linked_data_fields references unknown field_id(s): {unknown_f}"
                    )
        if not has_blocker:
            errors.append(f"{ctx}.design_checklist: must contain at least one 'blocker' check")

    # Authoritative reports FK check
    auth_reps = fm.get("authoritative_reports")
    if not isinstance(auth_reps, list) or len(auth_reps) < 3:
        errors.append(f"{ctx}.authoritative_reports: expected list with >= 3 Research_KB reports")
    else:
        for idx, item in enumerate(auth_reps):
            if not isinstance(item, dict):
                errors.append(f"{ctx}.authoritative_reports[{idx}]: expected dict")
                continue
            rdoc = str(item.get("doc_id") or "").strip()
            if not rdoc:
                errors.append(f"{ctx}.authoritative_reports[{idx}]: missing doc_id")
            elif valid_report_ids is not None and rdoc not in valid_report_ids:
                errors.append(f"{ctx}.authoritative_reports[{idx}]: broken FK doc_id={rdoc!r}")
            for rk in ("role", "takeaway"):
                if not str(item.get(rk) or "").strip():
                    errors.append(f"{ctx}.authoritative_reports[{idx}]: missing {rk!r}")

    # Exchange rulebooks
    rulebooks = fm.get("exchange_rulebooks")
    if not isinstance(rulebooks, list) or len(rulebooks) < 1:
        errors.append(f"{ctx}.exchange_rulebooks: expected non-empty list")
    else:
        for idx, item in enumerate(rulebooks):
            if not isinstance(item, dict):
                errors.append(f"{ctx}.exchange_rulebooks[{idx}]: expected dict")
                continue
            for rk in ("exchange", "title", "url_or_ref", "key_clauses"):
                if not str(item.get(rk) or "").strip():
                    errors.append(f"{ctx}.exchange_rulebooks[{idx}]: missing {rk!r}")

    # Rel path check
    if actual_rel_path is not None and str(fm.get("dossier_rel_path") or "") != actual_rel_path:
        errors.append(
            f"{ctx}: dossier_rel_path={fm.get('dossier_rel_path')!r} != actual {actual_rel_path!r}"
        )

    # Mandatory 6 Markdown sections check
    for sec in REQUIRED_DOSSIER_SECTIONS:
        if sec not in body:
            errors.append(f"{ctx}: missing mandatory Markdown section {sec!r}")

    return errors


def compute_dossiers_fingerprint(dossiers: Sequence[dict[str, Any]]) -> str:
    """Compute deterministic 16-char SHA-256 content fingerprint over asset dossiers.

    Each item may hold its Markdown body in ``_body_md``; private ``_*`` keys are
    excluded from the JSON payload hash so builder and validator produce identical
    fingerprints regardless of load order.
    """
    ordered = sorted(
        dossiers,
        key=lambda d: str(d.get("asset_id") or d.get("dossier_id") or ""),
    )
    lines: list[str] = []
    for d in ordered:
        body_md = str(d.get("_body_md") or "")
        payload = {k: v for k, v in d.items() if not k.startswith("_")}
        lines.append(
            json.dumps(
                [
                    str(payload.get("dossier_id") or ""),
                    str(payload.get("asset_id") or ""),
                    str(payload.get("version") or ""),
                    str(payload.get("last_verified_date") or ""),
                    hashlib.sha256(
                        json.dumps(payload, ensure_ascii=False, sort_keys=True).encode("utf-8")
                    ).hexdigest()[:16],
                    hashlib.sha256(body_md.encode("utf-8")).hexdigest()[:16],
                ],
                ensure_ascii=False,
            )
        )
    h = hashlib.sha256()
    for ln in sorted(lines):
        h.update(ln.encode("utf-8"))
        h.update(b"\n")
    return h.hexdigest()[:16]
