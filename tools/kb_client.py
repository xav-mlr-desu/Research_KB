"""Zero-dependency Python SDK for Research_KB v2.0 (API v2.1 adaptive contract).

Downstream usage (Ashare_LFT / Futures / hft_maker / standalone scripts):
    import sys
    sys.path.insert(0, "/home/xav/project/Research_KB/tools")
    from kb_client import ResearchKB

    with ResearchKB() as kb:
        ver = kb.version_info()  # deterministic catalog_revision + fingerprints
        delta = kb.diff_since(
            since_revision="kb2-...",
            known_factor_ids=local_audited_ids,
            assets=("futures_commodity", "futures_index", "futures_treasury"),
            desk="futures_commodity",
            migration_desk="futures_commodity",
        )
        fac = kb.get_factor("CAL_0884", desk="futures_commodity")
        all_fut = kb.search_factors(asset="futures_commodity", desk="futures_commodity", limit=None)
        reports = kb.search_reports(q="聪明钱", migration_desk="futures_commodity", limit=10)
        digest_md = kb.read_digest("8370385")  # resolves legacy report_id via doc_aliases
"""

from __future__ import annotations

import json
import re
import sqlite3
from collections.abc import Iterable, Sequence
from pathlib import Path
from typing import Any

KB_ROOT_DEFAULT = Path(__file__).resolve().parents[1]
CJK_RUN_RE = re.compile(r"[\u4e00-\u9fff]+")

DESK_ALIASES: dict[str, str] = {
    "ashare": "cn_equity",
    "ashare_equity": "cn_equity",
    "ashare_lft": "cn_equity",
    "equity": "cn_equity",
    "cn_equity": "cn_equity",
    "futures": "futures_commodity",
    "cta": "futures_commodity",
    "commodity": "futures_commodity",
    "futures_commodity": "futures_commodity",
    "futures_index": "futures_index",
    "index_futures": "futures_index",
    "futures_treasury": "futures_treasury",
    "treasury": "futures_treasury",
    "rates": "futures_treasury",
    "hft": "hft_maker",
    "hft_maker": "hft_maker",
    "etf": "etf_lof",
    "etf_lof": "etf_lof",
    "cbond": "convertible_bond",
    "convertible_bond": "convertible_bond",
    "option": "options",
    "options": "options",
}

DOSSIER_ALIASES: dict[str, str] = {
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


def normalize_dossier_key(asset_or_dossier_id: str | None) -> str:
    """Normalize an asset_id, dossier_id, or common alias to canonical asset_id."""
    raw = str(asset_or_dossier_id or "").strip().lower()
    if not raw:
        return ""
    if raw.startswith("dossier_"):
        raw = raw[len("dossier_"):]
    return DOSSIER_ALIASES.get(raw, raw)

EMPIRICAL_RANK_SQL = (
    "CASE {col} "
    "  WHEN 'local_oos_verified_strong' THEN 0 "
    "  WHEN 'local_oos_verified_weak' THEN 1 "
    "  WHEN 'broker_reported' THEN 2 "
    "  WHEN 'untested' THEN 3 "
    "  WHEN 'local_redundant' THEN 4 "
    "  WHEN 'blocked_data' THEN 5 "
    "  WHEN 'impl_bug_flagged' THEN 6 "
    "  WHEN 'local_falsified' THEN 7 "
    "  ELSE 8 END"
)


def normalize_desk(desk: str | None) -> str | None:
    if not desk:
        return None
    key = str(desk).strip().lower()
    return DESK_ALIASES.get(key, key)


_FTS_SAFE_ASCII_RE = re.compile(r"^[A-Za-z0-9_]+$")
_FTS_BOOL_OPS = {"AND", "OR", "NOT"}
_FTS_RESERVED_KEYWORDS = {"AND", "OR", "NOT", "NEAR"}


def _normalize_id_iterable(vals: Iterable[str] | str | None) -> set[str]:
    """Normalize a collection (or single string) of IDs without splitting strings into chars."""
    if vals is None:
        return set()
    if isinstance(vals, (str, bytes)):
        s = vals.decode("utf-8") if isinstance(vals, bytes) else vals
        s = s.strip()
        return {s} if s else set()
    return {str(x).strip() for x in vals if str(x).strip()}


def build_fts_query(raw_query: str) -> str:
    """Convert natural CJK/English search text into safe SQLite FTS5 phrase queries.

    Guarantees that arbitrary user punctuation, embedded/dangling boolean keywords
    (e.g. ``股指AND``, ``(OR)中文``, ``NEAR``), or ``AND NOT`` patterns never raise
    ``sqlite3.OperationalError`` on SQLite FTS5.
    """
    cleaned = str(raw_query or "").replace('"', " ").replace("'", " ").strip()
    if not cleaned:
        return ""

    out_tokens: list[str] = []
    for tok in cleaned.split():
        if tok in _FTS_BOOL_OPS:
            if not out_tokens:
                continue
            if out_tokens[-1] in _FTS_BOOL_OPS:
                # SQLite FTS5 supports binary `A NOT B` (not `A AND NOT B`): preserve negation semantics
                if out_tokens[-1] == "AND" and tok == "NOT":
                    out_tokens[-1] = "NOT"
                continue
            out_tokens.append(tok)
            continue

        if CJK_RUN_RE.search(tok):
            sanitized = re.sub(r"[^\u4e00-\u9fffA-Za-z0-9_\s]", " ", tok)
            sub_pieces: list[str] = []
            for part in re.findall(r"[\u4e00-\u9fff]+|[A-Za-z0-9_]+", sanitized):
                if CJK_RUN_RE.fullmatch(part):
                    sub_pieces.append(f'"{" ".join(list(part))}"')
                elif part in _FTS_RESERVED_KEYWORDS:
                    # Quote embedded FTS5 keywords so `股指AND` / `(OR)中文` never break syntax
                    sub_pieces.append(f'"{part}"')
                else:
                    sub_pieces.append(part)
            if sub_pieces:
                out_tokens.append(" ".join(sub_pieces))
        elif _FTS_SAFE_ASCII_RE.match(tok):
            # Quote bare reserved keyword `NEAR` so it is matched as text instead of FTS5 operator
            out_tokens.append(f'"{tok}"' if tok in _FTS_RESERVED_KEYWORDS else tok)
        else:
            # Quote hyphenated / symbolic tokens like '30Y-10Y', 'T+0', '±20%', 'title:foo'
            inner = re.sub(r"[^A-Za-z0-9_]+", " ", tok).strip()
            if inner:
                out_tokens.append(f'"{inner}"')

    while out_tokens and out_tokens[-1] in _FTS_BOOL_OPS:
        out_tokens.pop()
    return " ".join(out_tokens).strip()


def _json_array_like(val: str) -> str:
    # Exact element match inside JSON-encoded string array like ["equity", "etf_lof"]
    return f'%"{val}"%'


def _safe_int(val: Any, default: int = 0) -> int:
    try:
        return int(val)
    except (TypeError, ValueError):
        return default


class ResearchKB:
    """Read-only SQLite + Markdown client over the unified Research_KB v2.0 hub."""

    def __init__(self, kb_root: str | Path | None = None) -> None:
        self.kb_root = Path(kb_root) if kb_root else KB_ROOT_DEFAULT
        self.db_path = self.kb_root / "catalog" / "kb.sqlite"
        if not self.db_path.is_file():
            raise FileNotFoundError(
                f"Research_KB SQLite index not found at {self.db_path}. "
                "Run `python3 tools/migrate_to_v2.py --rebuild-sqlite` first."
            )
        self._conn = sqlite3.connect(f"file:{self.db_path}?mode=ro", uri=True)
        self._conn.row_factory = sqlite3.Row
        self._objects_cache: set[str] = {
            str(r[0])
            for r in self._conn.execute(
                "SELECT name FROM sqlite_master WHERE type IN ('table', 'view')"
            ).fetchall()
        }

    def close(self) -> None:
        self._conn.close()

    def __enter__(self) -> ResearchKB:
        return self

    def __exit__(self, *_: Any) -> None:
        self.close()

    def _has_object(self, name: str) -> bool:
        return name in self._objects_cache

    def _count_by(self, table: str, col: str, top_n: int | None = None) -> dict[str, int]:
        sql = f"SELECT {col}, COUNT(*) AS cnt FROM {table} GROUP BY {col} ORDER BY cnt DESC, {col} ASC"
        if top_n:
            sql += f" LIMIT {int(top_n)}"
        return {str(r[0]): int(r[1]) for r in self._conn.execute(sql).fetchall()}

    def _count_json_array(self, table: str, col: str) -> dict[str, int]:
        counts: dict[str, int] = {}
        for (raw,) in self._conn.execute(f"SELECT {col} FROM {table}").fetchall():
            for item in json.loads(raw or "[]"):
                counts[item] = counts.get(item, 0) + 1
        return dict(sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])))

    def version_info(self) -> dict[str, Any]:
        """Return deterministic catalog revision, content fingerprints, and counts."""
        meta = {r[0]: r[1] for r in self._conn.execute("SELECT key, value FROM meta").fetchall()}
        return {
            "kb_root": str(self.kb_root),
            "schema_version": meta.get("schema_version", "2.0"),
            "api_version": meta.get("api_version", "2.0"),
            "catalog_revision": meta.get("catalog_revision", ""),
            "reports_fingerprint": meta.get("reports_fingerprint", ""),
            "factors_fingerprint": meta.get("factors_fingerprint", ""),
            "desk_status_fingerprint": meta.get("desk_status_fingerprint", ""),
            "archetypes_fingerprint": meta.get("archetypes_fingerprint", ""),
            "dossiers_fingerprint": meta.get("dossiers_fingerprint", ""),
            "git_commit": meta.get("git_commit", "unknown"),
            "built_at": meta.get("built_at", ""),
            "reports_count": _safe_int(meta.get("reports_count")),
            "digests_count": _safe_int(meta.get("digests_count")),
            "factors_count": _safe_int(meta.get("factors_count")),
            "active_factors_count": _safe_int(meta.get("active_factors_count")),
            "desk_status_count": _safe_int(meta.get("desk_status_count")),
            "aliases_count": _safe_int(meta.get("aliases_count")),
            "archetypes_count": _safe_int(meta.get("archetypes_count")),
            "syntheses_count": _safe_int(meta.get("syntheses_count")),
            "dossiers_count": _safe_int(meta.get("dossiers_count")),
        }

    def summary(self) -> dict[str, Any]:
        meta = {r[0]: r[1] for r in self._conn.execute("SELECT key, value FROM meta").fetchall()}
        out: dict[str, Any] = {
            "kb_root": str(self.kb_root),
            "meta": meta,
            "version": self.version_info(),
            "reports_by_curation_tier": self._count_by("reports", "curation_tier"),
            "reports_by_content_genre": self._count_by("reports", "content_genre"),
            "reports_by_source_type": self._count_by("reports", "source_type"),
            "reports_by_research_domain": self._count_by("reports", "research_domain"),
            "reports_by_primary_assets": self._count_json_array("reports", "primary_assets"),
            "reports_by_institution_top15": self._count_by("reports", "institution", top_n=15),
            "reports_by_institution_type": self._count_by("reports", "institution_type"),
            "reports_by_input_freq": self._count_by("reports", "input_freq"),
            "factors_by_source_collection": self._count_by("factors", "source_collection"),
            "factors_by_economic_l1": self._count_by("factors", "economic_l1"),
            "factors_by_empirical_status": self._count_by("factors", "empirical_status"),
            "factors_by_primary_assets": self._count_json_array("factors", "primary_assets"),
            "factors_dsl_count": int(
                self._conn.execute("SELECT COUNT(*) FROM factors WHERE is_executable_dsl = 1").fetchone()[0]
            ),
            "factors_superseded_count": int(
                self._conn.execute("SELECT COUNT(*) FROM factors WHERE superseded_by_curated = 1").fetchone()[0]
            ),
        }
        if self._has_object("factor_desk_status"):
            desk_counts: dict[str, dict[str, int]] = {}
            for desk, status, cnt in self._conn.execute(
                "SELECT desk, empirical_status, COUNT(*) FROM factor_desk_status "
                "GROUP BY desk, empirical_status ORDER BY desk ASC, COUNT(*) DESC"
            ).fetchall():
                desk_counts.setdefault(str(desk), {})[str(status)] = int(cnt)
            out["factors_by_desk_status"] = desk_counts
        if self._has_object("asset_dossiers"):
            dossiers = self.list_asset_dossiers(status=None)
            out["dossiers_count"] = len(dossiers)
            out["asset_dossiers"] = [
                {
                    "dossier_id": d["dossier_id"],
                    "asset_id": d["asset_id"],
                    "title_zh": d["title_zh"],
                    "status": d["status"],
                    "n_traps": d["n_traps"],
                    "n_checklist_items": d["n_checklist_items"],
                    "n_blockers": d["n_blockers"],
                    "n_data_live": d["n_data_live"],
                    "n_data_partial": d["n_data_partial"],
                    "n_data_missing_critical": d["n_data_missing_critical"],
                }
                for d in dossiers
            ]
        return out

    def resolve_doc_id(self, doc_or_alias_id: str) -> str | None:
        key = str(doc_or_alias_id or "").strip()
        if not key:
            return None
        row = self._conn.execute("SELECT doc_id FROM reports WHERE doc_id = ?", (key,)).fetchone()
        if row:
            return str(row[0])
        row = self._conn.execute("SELECT doc_id FROM doc_aliases WHERE alias_id = ?", (key,)).fetchone()
        if row:
            return str(row[0])
        return None

    def get_report(self, doc_or_alias_id: str) -> dict[str, Any] | None:
        doc_id = self.resolve_doc_id(doc_or_alias_id)
        if not doc_id:
            return None
        row = self._conn.execute("SELECT json_payload FROM reports WHERE doc_id = ?", (doc_id,)).fetchone()
        return json.loads(row[0]) if row else None

    def get_desk_status(self, factor_id: str, desk: str | None = None) -> list[dict[str, Any]]:
        """Return isolated per-desk status rows for a factor_id."""
        if not self._has_object("factor_desk_status"):
            return []
        fid = str(factor_id or "").strip()
        if not fid:
            return []
        norm_desk = normalize_desk(desk)
        if norm_desk:
            rows = self._conn.execute(
                "SELECT factor_id, desk, empirical_status, source_project, updated_at, metrics_json "
                "FROM factor_desk_status WHERE factor_id = ? AND desk = ?",
                (fid, norm_desk),
            ).fetchall()
        else:
            rows = self._conn.execute(
                "SELECT factor_id, desk, empirical_status, source_project, updated_at, metrics_json "
                "FROM factor_desk_status WHERE factor_id = ? ORDER BY desk ASC",
                (fid,),
            ).fetchall()
        return [
            {
                "factor_id": str(r[0]),
                "desk": str(r[1]),
                "empirical_status": str(r[2]),
                "source_project": str(r[3]),
                "updated_at": str(r[4]),
                "metrics": json.loads(r[5] or "{}"),
            }
            for r in rows
        ]

    def get_factor(self, factor_id: str, *, desk: str | None = None) -> dict[str, Any] | None:
        """O(1) exact factor lookup by factor_id with optional per-desk status overlay."""
        fid = str(factor_id or "").strip()
        if not fid:
            return None
        row = self._conn.execute("SELECT json_payload FROM factors WHERE factor_id = ?", (fid,)).fetchone()
        if not row:
            return None
        rec = json.loads(row[0])
        norm_desk = normalize_desk(desk)
        if norm_desk and self._has_object("factor_desk_status"):
            st_rows = self.get_desk_status(fid, norm_desk)
            rec["desk"] = norm_desk
            if st_rows:
                rec["desk_empirical_status"] = st_rows[0]["empirical_status"]
                rec["desk_source_project"] = st_rows[0]["source_project"]
                rec["desk_updated_at"] = st_rows[0]["updated_at"]
                rec["desk_metrics"] = st_rows[0]["metrics"]
            else:
                rec["desk_empirical_status"] = (
                    rec.get("empirical_status") if norm_desk == "cn_equity" else "broker_reported"
                )
        return rec

    def read_digest(self, doc_or_alias_id: str, *, max_chars: int = 0) -> str | None:
        rec = self.get_report(doc_or_alias_id)
        if not rec:
            return None
        text: str | None = None
        rel = rec.get("digest_rel_path") or ""
        if rel:
            p = self.kb_root / rel
            if p.is_file():
                text = p.read_text(encoding="utf-8")
        if text is None:
            # Fallback structured view for Tier-2 / Tier-3 reports
            linked = self.search_factors(doc_id=rec["doc_id"], include_superseded=True, limit=None)
            lines = [
                f"# {rec.get('title')}",
                "",
                f"- **doc_id**: `{rec.get('doc_id')}` | **tier**: `{rec.get('curation_tier')}` | **genre**: `{rec.get('content_genre')}`",
                f"- **institution**: {rec.get('institution')} ({rec.get('institution_type')}) | **date**: {rec.get('report_date')}",
                f"- **assets**: {rec.get('primary_assets')} | **domain**: `{rec.get('research_domain')}` | **tracks**: {rec.get('strategy_tracks')}",
                f"- **economic_l1**: {rec.get('economic_l1')} | **economic_l2**: {rec.get('economic_l2')}",
                f"- **freq/horizon**: `{rec.get('input_freq')}` -> `{rec.get('holding_horizon')}` | **data_tiers**: {rec.get('data_tiers')}",
            ]
            if rec.get("external_report_ids"):
                lines.append(f"- **external_report_ids**: {rec['external_report_ids']}")
            if rec.get("backtest_window"):
                lines.append(f"- **backtest_window**: {rec['backtest_window']}")
            if rec.get("abstract"):
                lines += ["", "## 摘要", str(rec["abstract"])]
            if rec.get("thesis"):
                lines += ["", "## 核心论点（Thesis）", str(rec["thesis"])]
            if rec.get("metrics_snippet"):
                lines += ["", "## 关键指标片段", str(rec["metrics_snippet"])]
            if linked:
                lines += ["", f"## 关联因子卡片（{len(linked)}）"]
                for fc in linked:
                    lines.append(
                        f"- `{fc['factor_id']}` **{fc['title_zh']}** "
                        f"(`{fc['economic_l1']}/{fc['economic_l2']}`, `{fc['empirical_status']}`): "
                        f"{fc.get('expression') or fc.get('formula_desc')}"
                    )
            text = "\n".join(lines) + "\n"
        return text[:max_chars] if max_chars and max_chars > 0 else text

    def search_reports(
        self,
        q: str = "",
        *,
        genre: str | None = None,
        include_periodic: bool = False,
        tier: str | None = None,
        asset: str | None = None,
        assets: Sequence[str] | None = None,
        market_region: str | None = None,
        domain: str | None = None,
        domains: Sequence[str] | None = None,
        track: str | None = None,
        economic_l1: str | None = None,
        economic_l2: str | None = None,
        data_tier: str | None = None,
        input_freq: str | None = None,
        horizon: str | None = None,
        migration_desk: str | None = None,
        migration_verdicts: Sequence[str] = ("native", "direct", "approx_500ms"),
        institution: str | None = None,
        institution_substr: str | None = None,
        legacy_category: str | None = None,
        years: Sequence[str] | None = None,
        year_from: str | None = None,
        year_to: str | None = None,
        limit: int | None = 30,
    ) -> list[dict[str, Any]]:
        where: list[str] = []
        params: list[Any] = []

        if genre:
            where.append("r.content_genre = ?")
            params.append(genre)
        elif not include_periodic:
            where.append("r.content_genre NOT IN ('periodic_monitor', 'product_roadshow', 'tool_news_note')")

        if tier:
            where.append("r.curation_tier = ?")
            params.append(tier)
        if asset:
            where.append("(r.primary_assets LIKE ? OR r.applicable_assets LIKE ?)")
            pat = _json_array_like(asset)
            params.extend([pat, pat])
        elif assets:
            clauses = []
            for a in assets:
                clauses.append("(r.primary_assets LIKE ? OR r.applicable_assets LIKE ?)")
                pat = _json_array_like(str(a))
                params.extend([pat, pat])
            if clauses:
                where.append("(" + " OR ".join(clauses) + ")")
        if market_region:
            where.append("r.market_region = ?")
            params.append(market_region)
        if domain:
            where.append("r.research_domain = ?")
            params.append(domain)
        elif domains:
            dom_list = [str(d) for d in domains if str(d).strip()]
            if dom_list:
                placeholders = ",".join("?" for _ in dom_list)
                where.append(f"r.research_domain IN ({placeholders})")
                params.extend(dom_list)
        if track:
            where.append("r.strategy_tracks LIKE ?")
            params.append(_json_array_like(track))
        if economic_l1:
            where.append("r.economic_l1 LIKE ?")
            params.append(_json_array_like(economic_l1))
        if economic_l2:
            where.append("r.economic_l2 LIKE ?")
            params.append(_json_array_like(economic_l2))
        if data_tier:
            where.append("r.data_tiers LIKE ?")
            params.append(_json_array_like(data_tier))
        if input_freq:
            where.append("r.input_freq = ?")
            params.append(input_freq)
        if horizon:
            where.append("r.holding_horizon = ?")
            params.append(horizon)
        if migration_desk:
            norm_mdesk = normalize_desk(migration_desk) or migration_desk
            placeholders = ",".join("?" for _ in migration_verdicts)
            where.append(f"json_extract(r.migration_matrix, '$.{norm_mdesk}') IN ({placeholders})")
            params.extend(list(migration_verdicts))
        if institution:
            where.append("r.institution = ?")
            params.append(institution)
        elif institution_substr:
            where.append("r.institution LIKE ?")
            params.append(f"%{institution_substr}%")
        if legacy_category:
            where.append("json_extract(r.json_payload, '$.legacy_category') = ?")
            params.append(legacy_category)
        if years:
            yr_list = [str(y) for y in years if str(y).strip()]
            if yr_list:
                placeholders = ",".join("?" for _ in yr_list)
                where.append(f"r.year IN ({placeholders})")
                params.extend(yr_list)
        if year_from:
            where.append("r.year >= ?")
            params.append(str(year_from))
        if year_to:
            where.append("r.year <= ?")
            params.append(str(year_to))

        use_view = self._has_object("v_reports_ranked")
        rep_source = "v_reports_ranked" if use_view else "reports"
        tier_order = (
            "r.tier_rank ASC"
            if use_view
            else (
                "CASE r.curation_tier "
                "  WHEN 'tier1_chart_verified' THEN 0 "
                "  WHEN 'tier2_structured_mined' THEN 1 "
                "  ELSE 2 END ASC"
            )
        )

        limit_sql = ""
        if limit is not None and int(limit) > 0:
            limit_sql = " LIMIT ?"

        fts_q = build_fts_query(q)
        if fts_q:
            where.append("reports_fts MATCH ?")
            params.append(fts_q)
            sql = (
                "SELECT r.json_payload, bm25(reports_fts) AS rank "
                f"FROM reports_fts JOIN {rep_source} r ON r.doc_id = reports_fts.doc_id "
                f"WHERE {' AND '.join(where)} "
                f"ORDER BY {tier_order}, rank ASC, r.report_date DESC"
                f"{limit_sql}"
            )
        else:
            clause = f"WHERE {' AND '.join(where)}" if where else ""
            sql = (
                f"SELECT r.json_payload, 0.0 AS rank FROM {rep_source} r {clause} "
                f"ORDER BY {tier_order}, r.year DESC, r.report_date DESC, r.doc_id ASC"
                f"{limit_sql}"
            )
        if limit_sql:
            params.append(int(limit))
        rows = self._conn.execute(sql, params).fetchall()
        out = []
        for row in rows:
            rec = json.loads(row[0])
            if fts_q:
                rec["_score"] = round(-float(row[1]), 4)
            out.append(rec)
        return out

    def search_factors(
        self,
        q: str = "",
        *,
        collection: str | None = None,
        collections: Sequence[str] | None = None,
        asset: str | None = None,
        assets: Sequence[str] | None = None,
        desk: str | None = None,
        economic_l1: str | None = None,
        economic_l2: str | None = None,
        data_tier: str | None = None,
        empirical_status: str | None = None,
        dsl_only: bool = False,
        include_superseded: bool = False,
        institution: str | None = None,
        doc_id: str | None = None,
        limit: int | None = 50,
    ) -> list[dict[str, Any]]:
        """Query the unified factor bank equitably by BM25 relevance & empirical status.

        When ``desk`` is provided (e.g., ``futures_commodity`` or ``cn_equity``), ranking and
        ``empirical_status`` filtering use the isolated ``factor_desk_status`` table so
        A-share ``blocked_data`` verdicts never contaminate futures or HFT rankings.
        Passing ``limit=None`` (or ``limit <= 0``) returns all matching rows without truncation.
        """
        where: list[str] = []
        params: list[Any] = []
        norm_desk = normalize_desk(desk)
        use_desk_table = bool(norm_desk and self._has_object("factor_desk_status"))

        if use_desk_table:
            join_desk = "LEFT JOIN factor_desk_status ds ON ds.factor_id = f.factor_id AND ds.desk = ?"
            join_params: list[Any] = [norm_desk]
            fallback_status = "f.empirical_status" if norm_desk == "cn_equity" else "'broker_reported'"
            status_expr = f"COALESCE(ds.empirical_status, {fallback_status})"
            select_status = f", {status_expr} AS _desk_empirical_status"
            emp_order = f"{EMPIRICAL_RANK_SQL.format(col=status_expr)} ASC"
        else:
            join_desk = ""
            join_params = []
            status_expr = "f.empirical_status"
            select_status = ""
            if self._has_object("v_factors_ranked"):
                emp_order = "f.empirical_rank ASC"
            else:
                emp_order = f"{EMPIRICAL_RANK_SQL.format(col='f.empirical_status')} ASC"

        if not include_superseded:
            where.append("f.superseded_by_curated = 0")
        if collection:
            where.append("f.source_collection = ?")
            params.append(collection)
        elif collections:
            col_list = [str(c) for c in collections if str(c).strip()]
            if col_list:
                placeholders = ",".join("?" for _ in col_list)
                where.append(f"f.source_collection IN ({placeholders})")
                params.extend(col_list)
        if asset:
            where.append("(f.primary_assets LIKE ? OR f.applicable_assets LIKE ?)")
            pat = _json_array_like(asset)
            params.extend([pat, pat])
        elif assets:
            clauses = []
            for a in assets:
                clauses.append("(f.primary_assets LIKE ? OR f.applicable_assets LIKE ?)")
                pat = _json_array_like(str(a))
                params.extend([pat, pat])
            if clauses:
                where.append("(" + " OR ".join(clauses) + ")")
        if economic_l1:
            where.append("f.economic_l1 = ?")
            params.append(economic_l1)
        if economic_l2:
            where.append("f.economic_l2 = ?")
            params.append(economic_l2)
        if data_tier:
            where.append("f.data_tiers LIKE ?")
            params.append(_json_array_like(data_tier))
        if empirical_status:
            where.append(f"{status_expr} = ?")
            params.append(empirical_status)
        if dsl_only:
            where.append("f.is_executable_dsl = 1")
        if institution:
            where.append("f.institution = ?")
            params.append(institution)
        if doc_id:
            resolved = self.resolve_doc_id(doc_id) or doc_id
            where.append("f.doc_id = ?")
            params.append(resolved)

        fac_source = "v_factors_ranked" if (not use_desk_table and self._has_object("v_factors_ranked")) else "factors"
        limit_sql = ""
        if limit is not None and int(limit) > 0:
            limit_sql = " LIMIT ?"

        fts_q = build_fts_query(q)
        if fts_q:
            where.append("factors_fts MATCH ?")
            params.append(fts_q)
            sql = (
                f"SELECT f.json_payload, bm25(factors_fts) AS rank{select_status} "
                f"FROM factors_fts JOIN {fac_source} f ON f.factor_id = factors_fts.factor_id "
                f"{join_desk} "
                f"WHERE {' AND '.join(where)} "
                f"ORDER BY rank ASC, {emp_order}, f.is_executable_dsl DESC, f.year DESC, f.factor_id ASC"
                f"{limit_sql}"
            )
        else:
            clause = f"WHERE {' AND '.join(where)}" if where else ""
            sql = (
                f"SELECT f.json_payload, 0.0 AS rank{select_status} FROM {fac_source} f "
                f"{join_desk} {clause} "
                f"ORDER BY {emp_order}, f.is_executable_dsl DESC, f.year DESC, f.factor_id ASC"
                f"{limit_sql}"
            )
        exec_params = join_params + params
        if limit_sql:
            exec_params.append(int(limit))
        rows = self._conn.execute(sql, exec_params).fetchall()
        out = []
        for row in rows:
            rec = json.loads(row[0])
            if fts_q:
                rec["_score"] = round(-float(row[1]), 4)
            if use_desk_table:
                rec["desk"] = norm_desk
                rec["desk_empirical_status"] = str(row[2])
            out.append(rec)
        return out

    def iter_reports(
        self,
        *,
        years: Sequence[str] | None = None,
        include_periodic: bool = True,
    ) -> list[dict[str, Any]]:
        """Return all matching report records with zero silent truncation."""
        return self.search_reports(years=years, include_periodic=include_periodic, limit=None)

    def iter_factors(
        self,
        *,
        collections: Sequence[str] | None = None,
        asset: str | None = None,
        assets: Sequence[str] | None = None,
        desk: str | None = None,
        include_superseded: bool = False,
    ) -> list[dict[str, Any]]:
        """Return all matching factor records with zero silent truncation."""
        return self.search_factors(
            collections=collections,
            asset=asset,
            assets=assets,
            desk=desk,
            include_superseded=include_superseded,
            limit=None,
        )

    def diff_since(
        self,
        *,
        since_revision: str | None = None,
        known_factor_ids: Iterable[str] | None = None,
        known_doc_ids: Iterable[str] | None = None,
        asset: str | None = None,
        assets: Sequence[str] | None = None,
        collections: Sequence[str] | None = None,
        desk: str | None = None,
        migration_desk: str | None = None,
        migration_verdicts: Sequence[str] = ("native", "direct", "approx_500ms"),
        include_periodic: bool = False,
        include_superseded: bool = False,
    ) -> dict[str, Any]:
        """Compute delta updates for downstream watermark-based adaptive ingestion."""
        ver = self.version_info()
        cur_factors = self.search_factors(
            collections=collections,
            asset=asset,
            assets=assets,
            desk=desk,
            include_superseded=include_superseded,
            limit=None,
        )
        cur_reports = self.search_reports(
            asset=asset,
            assets=assets,
            migration_desk=migration_desk,
            migration_verdicts=migration_verdicts,
            include_periodic=include_periodic,
            limit=None,
        )

        cur_factor_map = {str(f["factor_id"]): f for f in cur_factors}
        cur_report_map = {str(r["doc_id"]): r for r in cur_reports}

        if known_factor_ids is not None:
            known_fset = {str(x).strip() for x in known_factor_ids if str(x).strip()}
            new_factor_ids = sorted(set(cur_factor_map.keys()) - known_fset)
            missing_known_factor_ids = sorted(known_fset - set(cur_factor_map.keys()))
        else:
            new_factor_ids = []
            missing_known_factor_ids = []

        if known_doc_ids is not None:
            known_dset = {str(x).strip() for x in known_doc_ids if str(x).strip()}
            new_doc_ids = sorted(set(cur_report_map.keys()) - known_dset)
        else:
            new_doc_ids = []

        new_factors = [cur_factor_map[fid] for fid in new_factor_ids]
        new_reports = [cur_report_map[did] for did in new_doc_ids]
        new_tier1_digests = [
            r for r in new_reports if r.get("curation_tier") == "tier1_chart_verified"
        ]
        rev_changed = bool(since_revision and since_revision != ver["catalog_revision"])
        return {
            "current_version": ver,
            "since_revision": since_revision,
            "revision_changed": rev_changed,
            "has_updates": bool(rev_changed or new_factor_ids or new_doc_ids),
            "total_matching_factors": len(cur_factors),
            "total_matching_reports": len(cur_reports),
            "new_factor_ids": new_factor_ids,
            "new_factors": new_factors,
            "missing_or_superseded_known_factor_ids": missing_known_factor_ids,
            "new_doc_ids": new_doc_ids,
            "new_reports": new_reports,
            "new_tier1_digests": new_tier1_digests,
        }

    def list_archetypes(
        self,
        *,
        domain: str | None = None,
        asset: str | None = None,
    ) -> list[dict[str, Any]]:
        where: list[str] = []
        params: list[Any] = []
        if domain:
            where.append("research_domain = ?")
            params.append(domain)
        if asset:
            where.append("primary_assets LIKE ?")
            params.append(_json_array_like(asset))
        clause = f"WHERE {' AND '.join(where)}" if where else ""
        sql = f"SELECT json_payload FROM archetypes {clause} ORDER BY report_count DESC, archetype_id ASC"
        return [json.loads(r[0]) for r in self._conn.execute(sql, params).fetchall()]

    def list_benchmarks(self) -> list[str]:
        bdir = self.kb_root / "catalog" / "empirical_benchmarks"
        if not bdir.is_dir():
            return []
        return sorted(p.stem for p in bdir.glob("*.json"))

    def get_benchmark(self, name: str = "calendar_107_orth34_l2") -> dict[str, Any] | None:
        p = self.kb_root / "catalog" / "empirical_benchmarks" / f"{name}.json"
        if not p.is_file():
            return None
        return json.loads(p.read_text(encoding="utf-8"))

    # ------------------------------------------------------------------
    # First-class Asset Dossiers & Pre-Design Mandatory Gate API
    # ------------------------------------------------------------------
    def _read_dossier_markdown(self, rel_path: str) -> str:
        if not rel_path:
            return ""
        p = self.kb_root / rel_path
        if p.is_file():
            return p.read_text(encoding="utf-8")
        return ""

    def list_asset_dossiers(
        self,
        *,
        asset: str | None = None,
        desk: str | None = None,
        status: str | None = "active",
        include_payload: bool = False,
    ) -> list[dict[str, Any]]:
        """List structured Asset Dossiers with summary contract/checklist metrics."""
        if not self._has_object("asset_dossiers"):
            return []
        where: list[str] = []
        params: list[Any] = []
        if status:
            where.append("status = ?")
            params.append(status)
        if asset:
            norm_asset = normalize_dossier_key(asset)
            where.append("(asset_id = ? OR dossier_id = ?)")
            params.extend([norm_asset, str(asset).strip()])
        if desk:
            norm_desk = normalize_desk(desk) or str(desk).strip()
            where.append("target_desks LIKE ?")
            params.append(_json_array_like(norm_desk))
        clause = f"WHERE {' AND '.join(where)}" if where else ""
        sql = (
            "SELECT dossier_id, asset_id, title_zh, title_en, status, version, "
            "last_verified_date, market_region, exchanges, instruments, target_desks, "
            "sub_sectors, summary, dossier_rel_path, n_traps, n_data_fields, "
            "n_data_live, n_data_partial, n_data_missing_critical, n_checklist_items, "
            "n_blockers, json_payload "
            f"FROM asset_dossiers {clause} ORDER BY asset_id ASC"
        )
        out: list[dict[str, Any]] = []
        for r in self._conn.execute(sql, params).fetchall():
            rec: dict[str, Any] = {
                "dossier_id": str(r[0]),
                "asset_id": str(r[1]),
                "title_zh": str(r[2]),
                "title_en": str(r[3]),
                "status": str(r[4]),
                "version": str(r[5]),
                "last_verified_date": str(r[6]),
                "market_region": str(r[7]),
                "exchanges": json.loads(r[8] or "[]"),
                "instruments": json.loads(r[9] or "[]"),
                "target_desks": json.loads(r[10] or "[]"),
                "sub_sectors": json.loads(r[11] or "[]"),
                "summary": str(r[12]),
                "dossier_rel_path": str(r[13]),
                "n_traps": int(r[14]),
                "n_data_fields": int(r[15]),
                "n_data_live": int(r[16]),
                "n_data_partial": int(r[17]),
                "n_data_missing_critical": int(r[18]),
                "n_checklist_items": int(r[19]),
                "n_blockers": int(r[20]),
            }
            if include_payload:
                rec["payload"] = json.loads(r[21])
            out.append(rec)
        return out

    def get_asset_dossier(
        self,
        asset_or_dossier_id: str,
        *,
        include_markdown: bool = True,
    ) -> dict[str, Any] | None:
        """Fetch one full Asset Dossier by asset_id, dossier_id, or common alias."""
        if not self._has_object("asset_dossiers"):
            return None
        raw = str(asset_or_dossier_id or "").strip()
        if not raw:
            return None
        norm = normalize_dossier_key(raw)
        row = self._conn.execute(
            "SELECT json_payload, dossier_rel_path FROM asset_dossiers "
            "WHERE asset_id = ? OR dossier_id = ? OR dossier_id = ?",
            (norm, raw, f"dossier_{norm}"),
        ).fetchone()
        if not row:
            return None
        rec = json.loads(row[0])
        if include_markdown:
            rec["markdown"] = self._read_dossier_markdown(str(row[1] or ""))
        return rec

    def search_asset_dossiers(
        self,
        q: str,
        *,
        asset: str | None = None,
        desk: str | None = None,
        status: str | None = "active",
        limit: int | None = 10,
    ) -> list[dict[str, Any]]:
        """Full-text CJK/English FTS5 search over asset dossiers (mechanics, traps, checklists)."""
        if not self._has_object("asset_dossiers") or not self._has_object("asset_dossiers_fts"):
            return []
        raw_q = str(q or "").strip()
        if not raw_q:
            rows = self.list_asset_dossiers(asset=asset, desk=desk, status=status)
            return rows[: int(limit)] if (limit is not None and int(limit) > 0) else rows
        fts_q = build_fts_query(raw_q)
        if not fts_q:
            return []

        where: list[str] = ["asset_dossiers_fts MATCH ?"]
        params: list[Any] = [fts_q]
        if status:
            where.append("d.status = ?")
            params.append(status)
        if asset:
            norm_asset = normalize_dossier_key(asset)
            where.append("(d.asset_id = ? OR d.dossier_id = ?)")
            params.extend([norm_asset, str(asset).strip()])
        if desk:
            norm_desk = normalize_desk(desk) or str(desk).strip()
            where.append("d.target_desks LIKE ?")
            params.append(_json_array_like(norm_desk))

        limit_sql = " LIMIT ?" if (limit is not None and int(limit) > 0) else ""
        if limit_sql:
            params.append(int(limit))
        sql = (
            "SELECT d.dossier_id, d.asset_id, d.title_zh, d.title_en, d.status, d.version, "
            "d.last_verified_date, d.exchanges, d.instruments, d.target_desks, d.sub_sectors, "
            "d.summary, d.dossier_rel_path, d.n_traps, d.n_checklist_items, d.n_blockers, "
            "d.n_data_live, d.n_data_partial, d.n_data_missing_critical, "
            "bm25(asset_dossiers_fts) AS rank "
            "FROM asset_dossiers_fts JOIN asset_dossiers d ON d.dossier_id = asset_dossiers_fts.dossier_id "
            f"WHERE {' AND '.join(where)} "
            f"ORDER BY rank ASC, d.asset_id ASC{limit_sql}"
        )
        out: list[dict[str, Any]] = []
        for r in self._conn.execute(sql, params).fetchall():
            out.append({
                "dossier_id": str(r[0]),
                "asset_id": str(r[1]),
                "title_zh": str(r[2]),
                "title_en": str(r[3]),
                "status": str(r[4]),
                "version": str(r[5]),
                "last_verified_date": str(r[6]),
                "exchanges": json.loads(r[7] or "[]"),
                "instruments": json.loads(r[8] or "[]"),
                "target_desks": json.loads(r[9] or "[]"),
                "sub_sectors": json.loads(r[10] or "[]"),
                "summary": str(r[11]),
                "dossier_rel_path": str(r[12]),
                "n_traps": int(r[13]),
                "n_checklist_items": int(r[14]),
                "n_blockers": int(r[15]),
                "n_data_live": int(r[16]),
                "n_data_partial": int(r[17]),
                "n_data_missing_critical": int(r[18]),
                "_score": round(-float(r[19]), 4),
            })
        return out

    def check_design_checklist(
        self,
        asset_or_dossier_id: str,
        *,
        addressed_check_ids: Iterable[str] | None = None,
        available_data_fields: Iterable[str] | None = None,
        use_local_data_status: bool = True,
        strict: bool = True,
    ) -> dict[str, Any]:
        """Run the Pre-Design Mandatory Gate against an asset's checklist & Mandatory Data Contract.

        Args:
            asset_or_dossier_id: Asset ID, dossier ID, or alias (e.g. ``"futures_treasury"``).
            addressed_check_ids: Check IDs explicitly verified & documented in the design spec.
            available_data_fields: Field IDs confirmed available to the strategy (supplements local
                ``live`` fields when ``use_local_data_status=True``; acts as the complete set when
                ``use_local_data_status=False``).
            use_local_data_status: When True, fields marked ``local_status == "live"`` in the
                dossier automatically count as satisfied, ``partial`` raises a warning, and
                ``missing_critical`` blocks unless explicitly supplied in ``available_data_fields``.
            strict: When True (default), both ``blocker`` and ``critical`` checklist items must be
                addressed to pass; when False, only ``blocker`` items block passing.
        """
        dossier = self.get_asset_dossier(asset_or_dossier_id, include_markdown=False)
        if dossier is None:
            raise KeyError(f"Asset dossier not found for {asset_or_dossier_id!r}")

        checklist = list(dossier.get("design_checklist") or [])
        data_contract = list(dossier.get("mandatory_data_contract") or [])

        addressed = _normalize_id_iterable(addressed_check_ids)
        supplied_fields = _normalize_id_iterable(available_data_fields)
        ver = self.version_info()

        valid_check_ids = {str(c["check_id"]) for c in checklist}
        valid_field_ids = {str(f["field_id"]) for f in data_contract}

        unknown_check_ids = sorted(addressed - valid_check_ids)
        unknown_data_fields = sorted(supplied_fields - valid_field_ids)

        missing_blockers: list[dict[str, Any]] = []
        missing_criticals: list[dict[str, Any]] = []
        missing_warnings: list[dict[str, Any]] = []
        satisfied_checks: list[str] = []

        for item in checklist:
            cid = str(item["check_id"])
            sev = str(item["severity"])
            if cid in addressed:
                satisfied_checks.append(cid)
            elif sev == "blocker":
                missing_blockers.append(item)
            elif sev == "critical":
                missing_criticals.append(item)
            else:
                missing_warnings.append(item)

        unmet_mandatory_data: list[dict[str, Any]] = []
        partial_data_warnings: list[dict[str, Any]] = []
        satisfied_data_fields: list[str] = []

        for f in data_contract:
            fid = str(f["field_id"])
            imp = str(f.get("importance") or "mandatory")
            lstat = str(f.get("local_status") or "missing_critical")

            if fid in supplied_fields:
                satisfied_data_fields.append(fid)
                continue

            if not use_local_data_status:
                if imp == "mandatory":
                    unmet_mandatory_data.append(f)
                else:
                    partial_data_warnings.append(f)
                continue

            if lstat == "live":
                satisfied_data_fields.append(fid)
            elif lstat == "partial":
                satisfied_data_fields.append(fid)
                partial_data_warnings.append(f)
            elif lstat == "missing_critical":
                if imp == "mandatory":
                    unmet_mandatory_data.append(f)
                else:
                    partial_data_warnings.append(f)
            else:
                # missing_optional
                if imp == "mandatory":
                    unmet_mandatory_data.append(f)

        blocking_reasons: list[str] = []
        if unknown_check_ids:
            blocking_reasons.append(f"Unknown check_id(s): {unknown_check_ids}")
        if unknown_data_fields:
            blocking_reasons.append(f"Unknown data field_id(s): {unknown_data_fields}")
        if missing_blockers:
            blocking_reasons.append(
                f"{len(missing_blockers)} unaddressed blocker check(s): {[c['check_id'] for c in missing_blockers]}"
            )
        if strict and missing_criticals:
            blocking_reasons.append(
                f"{len(missing_criticals)} unaddressed critical check(s) (strict=True): {[c['check_id'] for c in missing_criticals]}"
            )
        if unmet_mandatory_data:
            blocking_reasons.append(
                f"{len(unmet_mandatory_data)} unmet mandatory data field(s): {[f['field_id'] for f in unmet_mandatory_data]}"
            )

        passed = not blocking_reasons
        has_warnings = bool(
            missing_warnings
            or partial_data_warnings
            or (not strict and missing_criticals)
        )
        if not passed:
            verdict = "BLOCKED"
        elif has_warnings:
            verdict = "PASS_WITH_WARNINGS"
        else:
            verdict = "PASS"

        return {
            "dossier_id": dossier["dossier_id"],
            "asset_id": dossier["asset_id"],
            "title_zh": dossier["title_zh"],
            "version": dossier["version"],
            "last_verified_date": dossier["last_verified_date"],
            "catalog_revision": ver.get("catalog_revision", ""),
            "dossiers_fingerprint": ver.get("dossiers_fingerprint", ""),
            "strict": strict,
            "use_local_data_status": use_local_data_status,
            "passed": passed,
            "gate_verdict": verdict,
            "blocking_reasons": blocking_reasons,
            "summary_counts": {
                "total_checks": len(checklist),
                "addressed_checks": len(satisfied_checks),
                "missing_blockers": len(missing_blockers),
                "missing_criticals": len(missing_criticals),
                "missing_warnings": len(missing_warnings),
                "total_data_fields": len(data_contract),
                "satisfied_data_fields": len(satisfied_data_fields),
                "unmet_mandatory_data": len(unmet_mandatory_data),
                "partial_data_warnings": len(partial_data_warnings),
            },
            "unknown_check_ids": unknown_check_ids,
            "unknown_data_fields": unknown_data_fields,
            "satisfied_checks": sorted(satisfied_checks),
            "missing_blocker_checks": missing_blockers,
            "missing_critical_checks": missing_criticals,
            "missing_warning_checks": missing_warnings,
            "satisfied_data_fields": sorted(satisfied_data_fields),
            "unmet_mandatory_data_fields": unmet_mandatory_data,
            "partial_data_warnings": partial_data_warnings,
            "regime_guardrails": dossier.get("regime_guardrails") or [],
        }
