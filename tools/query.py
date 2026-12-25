#!/usr/bin/env python3
"""CLI query interface for Research_KB v2.0 (9-axis MECE + CJK FTS5)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from kb_client import ResearchKB  # noqa: E402


def _load_known_ids(path: str | None) -> tuple[set[str], set[str]]:
    if not path:
        return set(), set()
    p = Path(path)
    raw = p.read_text(encoding="utf-8").strip()
    if not raw:
        return set(), set()
    fids: set[str] = set()
    dids: set[str] = set()
    if p.suffix == ".json":
        obj = json.loads(raw)
        if isinstance(obj, list):
            for item in obj:
                if isinstance(item, str):
                    fids.add(item)
                elif isinstance(item, dict):
                    if item.get("factor_id"):
                        fids.add(str(item["factor_id"]))
                    if item.get("doc_id"):
                        dids.add(str(item["doc_id"]))
        elif isinstance(obj, dict):
            fids.update(str(x) for x in obj.get("factor_ids") or obj.get("known_factor_ids") or ())
            dids.update(str(x) for x in obj.get("doc_ids") or obj.get("known_doc_ids") or ())
    elif p.suffix == ".jsonl":
        for ln in raw.splitlines():
            s = ln.strip()
            if not s:
                continue
            item = json.loads(s)
            if isinstance(item, dict):
                if item.get("factor_id"):
                    fids.add(str(item["factor_id"]))
                if item.get("doc_id"):
                    dids.add(str(item["doc_id"]))
    else:
        for ln in raw.splitlines():
            s = ln.strip()
            if s and not s.startswith("#"):
                fids.add(s)
    return fids, dids


def print_summary(s: dict) -> None:
    meta = s["meta"]
    print(
        f"Research_KB v{meta.get('schema_version')} (api={meta.get('api_version', '2.0')}, "
        f"rev={meta.get('catalog_revision', '')}) Summary ({s['kb_root']})"
    )
    print(f"  built_at  : {meta.get('built_at')}  | git_commit: {meta.get('git_commit', 'unknown')}")
    print(f"  reports   : {meta.get('reports_count')}  (aliases={meta.get('aliases_count')})")
    print(f"  factors   : {meta.get('factors_count')}  (dsl={s['factors_dsl_count']}, superseded={s['factors_superseded_count']})")
    print(f"  archetypes: {meta.get('archetypes_count')}  | syntheses: {meta.get('syntheses_count')}")
    for k in (
        "reports_by_curation_tier",
        "reports_by_content_genre",
        "reports_by_source_type",
        "reports_by_research_domain",
        "reports_by_primary_assets",
        "reports_by_institution_type",
        "reports_by_institution_top15",
        "reports_by_input_freq",
        "factors_by_source_collection",
        "factors_by_primary_assets",
        "factors_by_economic_l1",
        "factors_by_empirical_status",
    ):
        print(f"  {k}: {s[k]}")
    if "factors_by_desk_status" in s:
        print(f"  factors_by_desk_status: {s['factors_by_desk_status']}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Query unified Research_KB v2.0")
    parser.add_argument("--summary", action="store_true")
    parser.add_argument("--version", action="store_true", help="Print catalog_revision and content fingerprints")
    parser.add_argument("--factor", metavar="FACTOR_ID", help="O(1) lookup by exact factor_id")
    parser.add_argument("--check-updates", action="store_true", help="Check delta updates since revision/known IDs")
    parser.add_argument("--since-revision", help="Previous catalog_revision watermark")
    parser.add_argument("--known-ids-file", help="JSON/JSONL/text file containing known factor_ids / doc_ids")
    parser.add_argument("--desk", help="Trading desk for isolated empirical status (cn_equity/futures_commodity/futures_index/futures_treasury/hft_maker)")
    parser.add_argument("--factors", action="store_true")
    parser.add_argument("--archetypes", action="store_true")
    parser.add_argument("--benchmarks", action="store_true")
    parser.add_argument("--read", metavar="DOC_ID_OR_LEGACY_ID")
    parser.add_argument("--q", default="", help="CJK/English FTS5 search query")
    parser.add_argument("--tier", help="curation_tier filter")
    parser.add_argument("--genre", help="content_genre filter")
    parser.add_argument("--include-periodic", action="store_true")
    parser.add_argument("--collection", help="provenance channel filter (curated_digest/broker_extracted/factor_calendar)")
    parser.add_argument("--asset", help="asset filter (primary or applicable)")
    parser.add_argument("--market-region", help="market_region filter")
    parser.add_argument("--domain", help="research_domain filter")
    parser.add_argument("--track", help="strategy_track filter")
    parser.add_argument("--economic-l1", help="economic_l1 filter")
    parser.add_argument("--economic-l2", help="economic_l2 filter")
    parser.add_argument("--data-tier", help="data_tier filter")
    parser.add_argument("--input-freq", help="input_freq filter")
    parser.add_argument("--horizon", help="holding_horizon filter")
    parser.add_argument("--migration-desk", help="desk key with native/direct/approx_500ms")
    parser.add_argument("--empirical-status", help="factor empirical_status filter")
    parser.add_argument("--dsl-only", action="store_true")
    parser.add_argument("--include-superseded", action="store_true")
    parser.add_argument("--institution")
    parser.add_argument("--year-from")
    parser.add_argument("--year-to")
    parser.add_argument("--doc-id")
    parser.add_argument("--limit", type=int, default=30, help="Max rows (0 = unlimited)")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    with ResearchKB() as kb:
        eff_limit = None if args.limit <= 0 else args.limit

        if args.version:
            v = kb.version_info()
            if args.json:
                print(json.dumps(v, ensure_ascii=False, indent=2))
            else:
                print(
                    f"schema={v['schema_version']} api={v['api_version']} "
                    f"catalog_revision={v['catalog_revision']} git={v['git_commit']}"
                )
                print(
                    f"  reports={v['reports_count']} (digests={v['digests_count']}, fp={v['reports_fingerprint']})"
                )
                print(
                    f"  factors={v['factors_count']} (active={v['active_factors_count']}, fp={v['factors_fingerprint']})"
                )
                print(f"  desk_status={v['desk_status_count']} (fp={v['desk_status_fingerprint']})")
                print(f"  archetypes={v['archetypes_count']} (fp={v['archetypes_fingerprint']})")
            return 0

        if args.factor:
            rec = kb.get_factor(args.factor, desk=args.desk)
            if rec is None:
                print(f"FACTOR_ID not found: {args.factor}", file=sys.stderr)
                return 1
            if args.json:
                print(json.dumps(rec, ensure_ascii=False, indent=2))
            else:
                st = rec.get("desk_empirical_status") or rec.get("empirical_status")
                desk_tag = f" desk={rec['desk']}({st})" if rec.get("desk") else ""
                print(f"[{rec['factor_id']}] {rec['title_zh']} | {st}{desk_tag}")
                print(f"  doc_id={rec['doc_id']} | src={rec['source_collection']}/{rec.get('extraction_method')}")
                print(f"  econ={rec['economic_l1']}/{rec['economic_l2']} | assets={rec['primary_assets']}")
                print(f"  expr={rec.get('expression')}")
            return 0

        if args.check_updates:
            known_f, known_d = _load_known_ids(args.known_ids_file)
            delta = kb.diff_since(
                since_revision=args.since_revision,
                known_factor_ids=known_f if args.known_ids_file else None,
                known_doc_ids=known_d if args.known_ids_file else None,
                asset=args.asset,
                collections=[args.collection] if args.collection else None,
                desk=args.desk,
                migration_desk=args.migration_desk,
                include_periodic=args.include_periodic,
                include_superseded=args.include_superseded,
            )
            if args.json:
                print(json.dumps(delta, ensure_ascii=False, indent=2))
            else:
                cv = delta["current_version"]
                print(
                    f"Updates check: has_updates={delta['has_updates']} "
                    f"rev_changed={delta['revision_changed']} "
                    f"({args.since_revision or '-'} -> {cv['catalog_revision']})"
                )
                print(
                    f"  matching_factors={delta['total_matching_factors']} | "
                    f"matching_reports={delta['total_matching_reports']}"
                )
                if args.known_ids_file:
                    print(
                        f"  new_factors={len(delta['new_factor_ids'])} | "
                        f"missing_known={len(delta['missing_or_superseded_known_factor_ids'])} | "
                        f"new_reports={len(delta['new_doc_ids'])} (tier1={len(delta['new_tier1_digests'])})"
                    )
            return 0

        if args.summary:
            s = kb.summary()
            print(json.dumps(s, ensure_ascii=False, indent=2) if args.json else "")
            if not args.json:
                print_summary(s)
            return 0

        if args.read:
            text = kb.read_digest(args.read)
            if text is None:
                print(f"DOC_ID/alias not found: {args.read}", file=sys.stderr)
                return 1
            print(text)
            return 0

        if args.benchmarks:
            names = kb.list_benchmarks()
            if args.json:
                data = {n: kb.get_benchmark(n) for n in names}
                print(json.dumps(data, ensure_ascii=False, indent=2))
            else:
                print(f"Empirical benchmarks ({len(names)}):")
                for n in names:
                    b = kb.get_benchmark(n) or {}
                    print(f"  - {n}: experiment={b.get('experiment_id')} generated={b.get('generated_date')}")
            return 0

        if args.archetypes:
            rows = kb.list_archetypes(domain=args.domain, asset=args.asset)
            if args.json:
                print(json.dumps(rows, ensure_ascii=False, indent=2))
            else:
                print(f"Archetypes ({len(rows)}):")
                for a in rows:
                    print(
                        f"  - [{a['archetype_id']}] cnt={a['report_count']:4d} | "
                        f"{a['research_domain']} | {a['strategy_track']} | {a['primary_assets']} | {a['name']}"
                    )
            return 0

        if args.factors:
            rows = kb.search_factors(
                q=args.q,
                collection=args.collection,
                asset=args.asset,
                desk=args.desk,
                economic_l1=args.economic_l1,
                economic_l2=args.economic_l2,
                data_tier=args.data_tier,
                empirical_status=args.empirical_status,
                dsl_only=args.dsl_only,
                include_superseded=args.include_superseded,
                institution=args.institution,
                doc_id=args.doc_id,
                limit=eff_limit,
            )
            if args.json:
                print(json.dumps(rows, ensure_ascii=False, indent=2))
            else:
                print(f"Matched {len(rows)} factors:")
                for f in rows:
                    dsl_tag = "DSL" if f.get("is_executable_dsl") else "TXT"
                    ext_method = f.get("extraction_method") or "unspecified"
                    st = f.get("desk_empirical_status") or f["empirical_status"]
                    print(
                        f"  - [{f['factor_id']}] {st} | {dsl_tag} | "
                        f"{f['economic_l1']}/{f['economic_l2']} | {f['primary_assets']} | "
                        f"src={f['source_collection']}/{ext_method} | {f['title_zh']}"
                    )
            return 0

        rows = kb.search_reports(
            q=args.q,
            genre=args.genre,
            include_periodic=args.include_periodic,
            tier=args.tier,
            asset=args.asset,
            market_region=args.market_region,
            domain=args.domain,
            track=args.track,
            economic_l1=args.economic_l1,
            economic_l2=args.economic_l2,
            data_tier=args.data_tier,
            input_freq=args.input_freq,
            horizon=args.horizon,
            migration_desk=args.migration_desk,
            institution=args.institution,
            year_from=args.year_from,
            year_to=args.year_to,
            limit=eff_limit,
        )
        if args.json:
            print(json.dumps(rows, ensure_ascii=False, indent=2))
        else:
            print(f"Matched {len(rows)} reports:")
            for r in rows:
                sc = f" score={r['_score']}" if "_score" in r else ""
                print(
                    f"  - [{r['doc_id']}] {r.get('report_date')} | {r['institution']} | "
                    f"{r['curation_tier']} | {r['content_genre']} | {r['research_domain']} | "
                    f"{r['primary_assets']}{sc} | {r['title']}"
                )
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
