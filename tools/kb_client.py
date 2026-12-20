"""Zero-dependency Python SDK for Research_KB v2.0 (9-axis MECE + CJK FTS5).

Downstream usage (Ashare_LFT / Futures / standalone scripts):
    import sys
    sys.path.insert(0, "/home/xav/project/Research_KB/tools")
    from kb_client import ResearchKB

    kb = ResearchKB()
    reports = kb.search_reports(q="聪明钱", migration_desk="futures_commodity", limit=10)
    factors = kb.search_factors(asset="futures_commodity", dsl_only=False, limit=20)
    digest_md = kb.read_digest("8370385")  # resolves legacy report_id via doc_aliases
"""

from __future__ import annotations

import json
import re
import sqlite3
from pathlib import Path
from typing import Any, Sequence

KB_ROOT_DEFAULT = Path(__file__).resolve().parents[1]
CJK_RUN_RE = re.compile(r"[\u4e00-\u9fff]+")


def build_fts_query(raw_query: str) -> str:
    """Convert natural CJK/English search text into safe SQLite FTS5 phrase queries."""
    cleaned = raw_query.replace('"', " ").replace("'", " ").strip()
    if not cleaned:
        return ""

    def _repl(match: re.Match[str]) -> str:
        chars = " ".join(list(match.group(0)))
        return f'"{chars}"'

    # Keep boolean OR/AND/NOT intact while quoting CJK runs
    return CJK_RUN_RE.sub(_repl, cleaned).strip()


def _json_array_like(val: str) -> str:
    # Exact element match inside JSON-encoded string array like ["equity", "etf_lof"]
    return f'%"{val}"%'


class ResearchKB:
    """Read-only SQLite + Markdown client over the unified Research_KB v2.0 hub."""

    def __init__(self, kb_root: str | Path | None = None) -> None:
        self.kb_root = Path(kb_root) if kb_root else KB_ROOT_DEFAULT
        self.db_path = self.kb_root / "catalog" / "kb.sqlite"
        if not self.db_path.is_file():
            raise FileNotFoundError(
                f"Research_KB SQLite index not found at {self.db_path}. "
                "Run `python3 tools/migrate_to_v2.py` first."
            )
        self._conn = sqlite3.connect(f"file:{self.db_path}?mode=ro", uri=True)
        self._conn.row_factory = sqlite3.Row

    def close(self) -> None:
        self._conn.close()

    def __enter__(self) -> ResearchKB:
        return self

    def __exit__(self, *_: Any) -> None:
        self.close()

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

    def summary(self) -> dict[str, Any]:
        meta = {r[0]: r[1] for r in self._conn.execute("SELECT key, value FROM meta").fetchall()}
        return {
            "kb_root": str(self.kb_root),
            "meta": meta,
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

    def read_digest(self, doc_or_alias_id: str) -> str | None:
        rec = self.get_report(doc_or_alias_id)
        if not rec:
            return None
        rel = rec.get("digest_rel_path") or ""
        if rel:
            p = self.kb_root / rel
            if p.is_file():
                return p.read_text(encoding="utf-8")
        # Fallback structured view for Tier-2 / Tier-3 reports
        linked = self.search_factors(doc_id=rec["doc_id"], include_superseded=True, limit=50)
        lines = [
            f"# {rec.get('title')}",
            "",
            f"- **doc_id**: `{rec.get('doc_id')}` | **tier**: `{rec.get('curation_tier')}` | **genre**: `{rec.get('content_genre')}`",
            f"- **institution**: {rec.get('institution')} ({rec.get('institution_type')}) | **date**: {rec.get('report_date')}",
            f"- **assets**: {rec.get('primary_assets')} | **domain**: `{rec.get('research_domain')}` | **tracks**: {rec.get('strategy_tracks')}",
            f"- **economic_l1**: {rec.get('economic_l1')} | **economic_l2**: {rec.get('economic_l2')}",
            f"- **freq/horizon**: `{rec.get('input_freq')}` -> `{rec.get('holding_horizon')}` | **data_tiers**: {rec.get('data_tiers')}",
        ]
        if rec.get("backtest_window"):
            lines.append(f"- **backtest_window**: {rec['backtest_window']}")
        if rec.get("abstract"):
            lines += ["", "## 摘要", rec["abstract"]]
        if rec.get("thesis"):
            lines += ["", "## 核心论点（Thesis）", rec["thesis"]]
        if rec.get("metrics_snippet"):
            lines += ["", "## 关键指标片段", rec["metrics_snippet"]]
        if linked:
            lines += ["", f"## 关联因子卡片（{len(linked)}）"]
            for fc in linked:
                lines.append(
                    f"- `{fc['factor_id']}` **{fc['title_zh']}** "
                    f"(`{fc['economic_l1']}/{fc['economic_l2']}`, `{fc['empirical_status']}`): {fc.get('expression') or fc.get('formula_desc')}"
                )
        return "\n".join(lines) + "\n"

    def search_reports(
        self,
        q: str = "",
        *,
        genre: str | None = None,
        include_periodic: bool = False,
        tier: str | None = None,
        asset: str | None = None,
        market_region: str | None = None,
        domain: str | None = None,
        track: str | None = None,
        economic_l1: str | None = None,
        economic_l2: str | None = None,
        data_tier: str | None = None,
        input_freq: str | None = None,
        horizon: str | None = None,
        migration_desk: str | None = None,
        migration_verdicts: Sequence[str] = ("native", "direct", "approx_500ms"),
        institution: str | None = None,
        year_from: str | None = None,
        year_to: str | None = None,
        limit: int = 30,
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
        if market_region:
            where.append("r.market_region = ?")
            params.append(market_region)
        if domain:
            where.append("r.research_domain = ?")
            params.append(domain)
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
            placeholders = ",".join("?" for _ in migration_verdicts)
            where.append(f"json_extract(r.migration_matrix, '$.{migration_desk}') IN ({placeholders})")
            params.extend(list(migration_verdicts))
        if institution:
            where.append("r.institution = ?")
            params.append(institution)
        if year_from:
            where.append("r.year >= ?")
            params.append(str(year_from))
        if year_to:
            where.append("r.year <= ?")
            params.append(str(year_to))

        fts_q = build_fts_query(q)
        if fts_q:
            where.append("reports_fts MATCH ?")
            params.append(fts_q)
            sql = (
                "SELECT r.json_payload, bm25(reports_fts) AS rank "
                "FROM reports_fts JOIN reports r ON r.doc_id = reports_fts.doc_id "
                f"WHERE {' AND '.join(where)} "
                "ORDER BY CASE r.curation_tier "
                "  WHEN 'tier1_chart_verified' THEN 0 "
                "  WHEN 'tier2_structured_mined' THEN 1 "
                "  ELSE 2 END ASC, rank ASC, r.report_date DESC "
                "LIMIT ?"
            )
        else:
            clause = f"WHERE {' AND '.join(where)}" if where else ""
            sql = (
                f"SELECT r.json_payload, 0.0 AS rank FROM reports r {clause} "
                "ORDER BY CASE r.curation_tier "
                "  WHEN 'tier1_chart_verified' THEN 0 "
                "  WHEN 'tier2_structured_mined' THEN 1 "
                "  ELSE 2 END ASC, r.year DESC, r.report_date DESC, r.doc_id ASC "
                "LIMIT ?"
            )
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
        asset: str | None = None,
        economic_l1: str | None = None,
        economic_l2: str | None = None,
        data_tier: str | None = None,
        empirical_status: str | None = None,
        dsl_only: bool = False,
        include_superseded: bool = False,
        institution: str | None = None,
        doc_id: str | None = None,
        limit: int = 50,
    ) -> list[dict[str, Any]]:
        where: list[str] = []
        params: list[Any] = []

        if not include_superseded:
            where.append("f.superseded_by_curated = 0")
        if collection:
            where.append("f.source_collection = ?")
            params.append(collection)
        if asset:
            where.append("(f.primary_assets LIKE ? OR f.applicable_assets LIKE ?)")
            pat = _json_array_like(asset)
            params.extend([pat, pat])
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
            where.append("f.empirical_status = ?")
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

        emp_order = (
            "CASE f.empirical_status "
            "  WHEN 'local_oos_verified_strong' THEN 0 "
            "  WHEN 'local_oos_verified_weak' THEN 1 "
            "  WHEN 'broker_reported' THEN 2 "
            "  WHEN 'untested' THEN 3 "
            "  WHEN 'local_redundant' THEN 4 "
            "  WHEN 'blocked_data' THEN 5 "
            "  WHEN 'impl_bug_flagged' THEN 6 "
            "  WHEN 'local_falsified' THEN 7 "
            "  ELSE 8 END ASC"
        )
        fts_q = build_fts_query(q)
        if fts_q:
            where.append("factors_fts MATCH ?")
            params.append(fts_q)
            sql = (
                "SELECT f.json_payload, bm25(factors_fts) AS rank "
                "FROM factors_fts JOIN factors f ON f.factor_id = factors_fts.factor_id "
                f"WHERE {' AND '.join(where)} "
                f"ORDER BY rank ASC, {emp_order}, f.is_executable_dsl DESC, f.year DESC, f.factor_id ASC "
                "LIMIT ?"
            )
        else:
            clause = f"WHERE {' AND '.join(where)}" if where else ""
            sql = (
                f"SELECT f.json_payload, 0.0 AS rank FROM factors f {clause} "
                f"ORDER BY {emp_order}, f.is_executable_dsl DESC, f.year DESC, f.factor_id ASC "
                "LIMIT ?"
            )
        params.append(int(limit))
        rows = self._conn.execute(sql, params).fetchall()
        out = []
        for row in rows:
            rec = json.loads(row[0])
            if fts_q:
                rec["_score"] = round(-float(row[1]), 4)
            out.append(rec)
        return out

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
