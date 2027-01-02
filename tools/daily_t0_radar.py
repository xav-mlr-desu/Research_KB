#!/usr/bin/env python3
"""Zero-risk daily T+0 quantitative research radar for Research_KB.

Aggregates 4 independent channels without touching WeChat MP `appmsgpublish` or
consuming WeRead MP quotas:
  1. Local `we-mp-rss/data/db.db` recently pulled Official Account articles;
  2. Verified public WeChat `appmsgalbum` JSON feeds (latest page only, optional);
  3. Sina Finance institutional research reports (`vReport_List`, domestic direct);
  4. Eastmoney public report API (`reportapi.eastmoney.com`, direct PDF links) +
     arXiv `q-fin` recent submissions (Atom API, optional proxy-aware).

Outputs a deduplicated, noise-filtered Markdown digest to
`raw_sources/daily_radar/radar_<YYYY-MM-DD>.md` (gitignored) and cross-checks
against `catalog/kb.sqlite` to flag already-ingested reports.
"""

from __future__ import annotations

import argparse
import datetime
import html
import json
import os
import pathlib
import re
import sqlite3
import sys
import urllib.parse
import xml.etree.ElementTree as ET
from typing import Any

import requests
from bs4 import BeautifulSoup

KB_ROOT = pathlib.Path("/home/xav/project/Research_KB")
KB_SQLITE = KB_ROOT / "catalog" / "kb.sqlite"
WEMPRSS_DB = pathlib.Path("/home/xav/project/we-mp-rss/data/db.db")
OUT_DIR = KB_ROOT / "raw_sources" / "daily_radar"

TZ_CN = datetime.timezone(datetime.timedelta(hours=8))
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "zh-CN,zh;q=0.9",
}

# Direct-egress session so domestic hosts never ride an overseas proxy
_DIRECT_SESSION = requests.Session()
_DIRECT_SESSION.trust_env = False

SINA_KEYWORDS: tuple[str, ...] = (
    "金融工程",
    "量化",
    "国债期货",
    "转债",
    "全天候",
    "因子",
    "期权",
    "CTA",
)

PUBLIC_ALBUMS: list[dict[str, str]] = [
    {
        "institution": "开源证券",
        "channel": "建榕量化研究",
        "biz": "MzI1NTYxMjE1Mw==",
        "album_id": "2193362638645051400",
        "album_title": "资产配置研究",
    },
]

NOISE_SUBSTRINGS: tuple[str, ...] = (
    "周报",
    "日报",
    "早报",
    "晨报",
    "月报",
    "双周报",
    "每日报告",
    "每日资讯",
    "朝闻",
    "轻量化",  # false positive for automotive 轻量化
    "招聘",
    "实习",
    "邀请函",
    "直播",
    "论坛",
    "路演",
    "周观察",
    "周度跟踪",
    "月度观点",
    "月度配置",
    "观点汇总",
)

QUANT_HIGH_SIGNAL: tuple[str, ...] = (
    "量化",
    "金工",
    "金融工程",
    "因子",
    "CTA",
    "全天候",
    "期权",
    "期货",
    "转债",
    "ETF",
    "择时",
    "轮动",
    "风险平价",
    "配置框架",
    "资产配置",
    "衍生",
    "高频",
    "微观结构",
    "机器学习",
    "深度学习",
    "大模型",
    "久期",
    "套利",
    "基差",
    "波动率",
)

CIRCUIT_BREAKER_MARKERS: tuple[str, ...] = (
    "环境异常",
    "wappoc_appmsgcaptcha",
    "secitptpage",
    "请完成验证",
    "200013",
)


def norm_title(text: str) -> str:
    return re.sub(
        r"[\s|｜丨_—\-:：,.，。！？!?【】\[\]()（）《》\"'“”‘’]+",
        "",
        (text or ""),
    ).lower()


def is_noise(title: str) -> bool:
    return any(k in (title or "") for k in NOISE_SUBSTRINGS)


def is_quant_signal(text: str) -> bool:
    tl = (text or "").lower()
    return any(k.lower() in tl for k in QUANT_HIGH_SIGNAL)


def load_kb_index() -> tuple[set[str], set[str]]:
    """Return (normalized_titles, doc_ids_and_external_ids) from Research_KB SQLite."""
    titles: set[str] = set()
    ids: set[str] = set()
    if not KB_SQLITE.is_file():
        return titles, ids
    conn = sqlite3.connect(f"file:{KB_SQLITE}?mode=ro", uri=True)
    try:
        for did, tit in conn.execute("SELECT doc_id, title FROM reports").fetchall():
            if did:
                ids.add(str(did))
            if tit:
                titles.add(norm_title(str(tit)))
        for (aid,) in conn.execute("SELECT alias_id FROM doc_aliases").fetchall():
            if aid:
                ids.add(str(aid))
    finally:
        conn.close()
    return titles, ids


def fetch_local_wemprss(days: int, kb_titles: set[str]) -> list[dict[str, Any]]:
    if not WEMPRSS_DB.is_file():
        return []
    cutoff = int((datetime.datetime.now(TZ_CN) - datetime.timedelta(days=days)).timestamp())
    conn = sqlite3.connect(f"file:{WEMPRSS_DB}?mode=ro", uri=True)
    items: list[dict[str, Any]] = []
    try:
        rows = conn.execute(
            """
            SELECT f.mp_name, a.title, a.url, a.publish_time, a.has_content, LENGTH(COALESCE(a.content,''))
            FROM articles a JOIN feeds f ON a.mp_id = f.id
            WHERE a.publish_time >= ?
            ORDER BY a.publish_time DESC
            """,
            (cutoff,),
        ).fetchall()
        for mp_name, title, url, pt, hc, clen in rows:
            dt_s = datetime.datetime.fromtimestamp(int(pt), tz=TZ_CN).strftime("%Y-%m-%d")
            nt = norm_title(title or "")
            items.append({
                "channel": "we-mp-rss",
                "source": str(mp_name or ""),
                "date": dt_s,
                "title": str(title or ""),
                "url": str(url or ""),
                "extra": f"has_content={hc} ({clen}B)",
                "is_noise": is_noise(str(title or "")),
                "in_kb": nt in kb_titles,
            })
    finally:
        conn.close()
    return items


def fetch_public_albums(
    days: int,
    kb_titles: set[str],
    kb_ids: set[str],
) -> tuple[list[dict[str, Any]], list[str]]:
    items: list[dict[str, Any]] = []
    warnings: list[str] = []
    cutoff_date = (datetime.datetime.now(TZ_CN) - datetime.timedelta(days=max(days, 30))).strftime("%Y-%m-%d")
    for alb in PUBLIC_ALBUMS:
        try:
            r = _DIRECT_SESSION.get(
                "https://mp.weixin.qq.com/mp/appmsgalbum",
                params={
                    "__biz": alb["biz"],
                    "action": "getalbum",
                    "album_id": alb["album_id"],
                    "count": "10",
                    "f": "json",
                },
                headers=HEADERS,
                timeout=15,
            )
            blk = next((m for m in CIRCUIT_BREAKER_MARKERS if m in r.text), "")
            if blk:
                warnings.append(f"appmsgalbum {alb['album_title']} circuit-breaker: {blk}")
                break
            resp = (r.json().get("getalbum_resp") or {})
            for art in resp.get("article_list") or []:
                ct = int(art.get("create_time") or 0)
                dt_s = datetime.datetime.fromtimestamp(ct, tz=TZ_CN).strftime("%Y-%m-%d") if ct else ""
                if dt_s and dt_s < cutoff_date:
                    continue
                mid = str(art.get("msgid") or "")
                idx = str(art.get("itemidx") or "1")
                title = html.unescape(str(art.get("title") or ""))
                in_kb = (norm_title(title) in kb_titles) or (f"wx_3255612153_{mid}_{idx}" in kb_ids)
                items.append({
                    "channel": "wx_public_album",
                    "source": f"{alb['institution']}({alb['album_title']})",
                    "date": dt_s,
                    "title": title,
                    "url": str(art.get("url") or "").replace("#rd", "#wechat_redirect"),
                    "extra": f"msgid={mid}",
                    "is_noise": is_noise(title),
                    "in_kb": in_kb,
                })
        except Exception as exc:
            warnings.append(f"appmsgalbum {alb['album_title']} error: {exc}")
    return items, warnings


def fetch_sina_reports(days: int, kb_titles: set[str]) -> tuple[list[dict[str, Any]], list[str]]:
    cutoff_date = (datetime.datetime.now(TZ_CN) - datetime.timedelta(days=days)).strftime("%Y-%m-%d")
    seen_urls: set[str] = set()
    items: list[dict[str, Any]] = []
    warnings: list[str] = []

    for kw in SINA_KEYWORDS:
        try:
            enc = urllib.parse.quote(kw.encode("gb18030"))
            u = (
                "https://stock.finance.sina.com.cn/stock/go.php/"
                f"vReport_List/kind/search/index.phtml?t1=all&symbol=&pubdate=&orgname=&title={enc}"
            )
            r = _DIRECT_SESSION.get(u, headers=HEADERS, timeout=12)
            r.encoding = "gb18030"
            soup = BeautifulSoup(r.text, "html.parser")
            for tr in soup.select("table.tb_01 tr")[1:25]:
                tds = [td.get_text(" ", strip=True) for td in tr.find_all("td")]
                if len(tds) < 5:
                    continue
                title = tds[1]
                category = tds[2]
                dt_s = tds[3][:10]
                org = tds[4].replace("股份有限公司", "").replace("有限责任公司", "")
                if not re.match(r"^\d{4}-\d{2}-\d{2}$", dt_s) or dt_s < cutoff_date:
                    continue
                a = tr.find("a")
                href = (a.get("href") or "") if a else ""
                if href.startswith("//"):
                    href = "https:" + href
                if href in seen_urls:
                    continue
                seen_urls.add(href)
                if is_noise(title):
                    continue
                items.append({
                    "channel": "sina_vreport",
                    "source": f"{org}({category})",
                    "date": dt_s,
                    "title": title,
                    "url": href,
                    "extra": f"kw={kw}",
                    "is_noise": False,
                    "in_kb": norm_title(title) in kb_titles,
                })
        except Exception as exc:
            warnings.append(f"sina kw={kw} error: {exc}")
    items.sort(key=lambda x: (x["date"], x["title"]), reverse=True)
    return items, warnings


def fetch_eastmoney_reports(days: int, kb_titles: set[str]) -> tuple[list[dict[str, Any]], list[str]]:
    today = datetime.datetime.now(TZ_CN).strftime("%Y-%m-%d")
    begin = (datetime.datetime.now(TZ_CN) - datetime.timedelta(days=days)).strftime("%Y-%m-%d")
    items: list[dict[str, Any]] = []
    warnings: list[str] = []
    seen_codes: set[str] = set()

    # qType=2 industry/ETF/quant with direct PDF infoCode; jg qType=3 strategy/macro (encodeUrl metadata)
    queries = [
        ("https://reportapi.eastmoney.com/report/list", {"pageNo": 1, "pageSize": 100, "qType": 1, "beginTime": begin, "endTime": today}, "list_q1"),
        ("https://reportapi.eastmoney.com/report/list", {"pageNo": 1, "pageSize": 100, "qType": 2, "beginTime": begin, "endTime": today}, "list_q2"),
        ("https://reportapi.eastmoney.com/report/jg", {"pageNo": 1, "pageSize": 100, "qType": 3, "beginTime": begin, "endTime": today}, "jg_q3"),
    ]
    for url, params, tag in queries:
        try:
            r = _DIRECT_SESSION.get(url, params=params, headers=HEADERS, timeout=15)
            rows = r.json().get("data") or []
            for x in rows:
                title = str(x.get("title") or "").strip()
                org = str(x.get("orgSName") or "").strip()
                dt_s = str(x.get("publishDate") or "")[:10]
                if is_noise(title) or not is_quant_signal(title):
                    continue
                ic = str(x.get("infoCode") or "").strip()
                key = ic or f"{org}:{title}:{dt_s}"
                if key in seen_codes:
                    continue
                seen_codes.add(key)
                pdf_url = f"https://pdf.dfcfw.com/pdf/H3_{ic}_1.pdf" if ic else ""
                items.append({
                    "channel": "eastmoney",
                    "source": org,
                    "date": dt_s,
                    "title": title,
                    "url": pdf_url or "https://data.eastmoney.com/report/",
                    "extra": f"{tag} {'PDF直链' if pdf_url else '仅索引'}",
                    "is_noise": False,
                    "in_kb": norm_title(title) in kb_titles,
                })
        except Exception as exc:
            warnings.append(f"eastmoney {tag} error: {exc}")
    items.sort(key=lambda x: (x["date"], x["title"]), reverse=True)
    return items, warnings


def fetch_arxiv_qfin(days: int, kb_titles: set[str], kb_ids: set[str]) -> tuple[list[dict[str, Any]], list[str]]:
    """Fetch recent arXiv q-fin submissions (uses default env proxy if configured)."""
    items: list[dict[str, Any]] = []
    warnings: list[str] = []
    cutoff_date = (datetime.datetime.now(TZ_CN) - datetime.timedelta(days=max(days, 10))).strftime("%Y-%m-%d")
    q = "cat:q-fin.PM+OR+cat:q-fin.TR+OR+cat:q-fin.ST+OR+cat:q-fin.RM+OR+cat:q-fin.CP"
    url = f"https://export.arxiv.org/api/query?search_query={q}&sortBy=submittedDate&sortOrder=descending&max_results=30"
    try:
        r = requests.get(url, headers=HEADERS, timeout=20)
        if r.status_code != 200:
            warnings.append(f"arXiv returned HTTP {r.status_code}")
            return items, warnings
        root = ET.fromstring(r.text)
        ns = {"atom": "http://www.w3.org/2005/Atom"}
        for entry in root.findall("atom:entry", ns):
            eid = (entry.findtext("atom:id", "", ns) or "").strip()
            aid_m = re.search(r"(\d{4}\.\d{4,5})(?:v\d+)?$", eid)
            aid_base = aid_m.group(1) if aid_m else eid
            pub = (entry.findtext("atom:published", "", ns) or "")[:10]
            if pub and pub < cutoff_date:
                continue
            title = " ".join((entry.findtext("atom:title", "", ns) or "").split())
            cats = [c.get("term", "") for c in entry.findall("atom:category", ns)]
            pdf_url = f"https://arxiv.org/pdf/{aid_base}.pdf"
            in_kb = (
                (norm_title(title) in kb_titles)
                or (f"arXiv:{aid_base}" in kb_ids)
                or (f"arxiv_{aid_base.replace('.', '_')}" in kb_ids)
            )
            items.append({
                "channel": "arxiv_qfin",
                "source": ",".join(cats[:2]) or "q-fin",
                "date": pub,
                "title": title,
                "url": pdf_url,
                "extra": f"arXiv:{aid_base}",
                "is_noise": False,
                "in_kb": in_kb,
            })
    except Exception as exc:
        warnings.append(f"arXiv error: {type(exc).__name__}: {exc}")
    return items, warnings


def render_markdown(
    today_str: str,
    days: int,
    sections: dict[str, list[dict[str, Any]]],
    warnings: list[str],
) -> str:
    lines = [
        f"# 全市场 T+0 量化研报雷达（{today_str}，回看 {days} 天）",
        "",
        f"> 生成时间：`{datetime.datetime.now(TZ_CN).strftime('%Y-%m-%d %H:%M:%S')}` · 零风控（不触碰微信 `appmsgpublish`、不耗 WeRead 配额）",
        "",
    ]
    total_all = sum(len(v) for v in sections.values())
    total_fresh = sum(sum(1 for x in v if not x["in_kb"] and not x["is_noise"]) for v in sections.values())
    lines.append(f"**总计命中 `{total_all}` 条 · 过滤周报/已入库后待关注新研报 `{total_fresh}` 条**")
    lines.append("")
    if warnings:
        lines.append("## 告警")
        for w in warnings:
            lines.append(f"- ⚠️ {w}")
        lines.append("")

    labels = [
        ("we-mp-rss", "1. 本地 `we-mp-rss` 新抓公众号推文"),
        ("wx_public_album", "2. 微信公开合集 `appmsgalbum` 最新深度（零 Cookie）"),
        ("sina_vreport", "3. 新浪财经机构研报（全市场 50+ 券商 T+0，已去周报噪声）"),
        ("eastmoney", "4. 东方财富研报 API（含直连官方 PDF）"),
        ("arxiv_qfin", "5. arXiv `q-fin` 前沿论文"),
    ]
    for key, heading in labels:
        rows = sections.get(key) or []
        lines.append(f"## {heading}（{len(rows)} 条）")
        if not rows:
            lines.append("- （无新增命中）")
            lines.append("")
            continue
        lines.append("| 日期 | 状态 | 来源 | 标题 | 附加 | 链接 |")
        lines.append("| :---: | :---: | :--- | :--- | :--- | :--- |")
        for x in rows:
            if x["in_kb"]:
                st = "✅ 已入库"
            elif x["is_noise"]:
                st = "⏭ 噪声/周报"
            else:
                st = "🆕 待精读"
            tit = x["title"].replace("|", "\\|")
            url_md = f"[链接]({x['url']})" if x["url"] else "-"
            lines.append(f"| `{x['date']}` | {st} | {x['source']} | {tit} | {x['extra']} | {url_md} |")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Daily zero-risk T+0 quant report radar")
    parser.add_argument("--days", type=int, default=7, help="Lookback window in days (default: 7)")
    parser.add_argument("--skip-wechat", action="store_true", help="Skip public appmsgalbum check")
    parser.add_argument("--skip-arxiv", action="store_true", help="Skip arXiv q-fin API check")
    parser.add_argument("--json", action="store_true", help="Print JSON summary to stdout")
    args = parser.parse_args()

    today_str = datetime.datetime.now(TZ_CN).strftime("%Y-%m-%d")
    kb_titles, kb_ids = load_kb_index()

    warnings: list[str] = []
    sections: dict[str, list[dict[str, Any]]] = {}

    sections["we-mp-rss"] = fetch_local_wemprss(args.days, kb_titles)

    if args.skip_wechat:
        sections["wx_public_album"] = []
    else:
        alb_rows, alb_w = fetch_public_albums(args.days, kb_titles, kb_ids)
        sections["wx_public_album"] = alb_rows
        warnings.extend(alb_w)

    sina_rows, sina_w = fetch_sina_reports(args.days, kb_titles)
    sections["sina_vreport"] = sina_rows
    warnings.extend(sina_w)

    em_rows, em_w = fetch_eastmoney_reports(args.days, kb_titles)
    sections["eastmoney"] = em_rows
    warnings.extend(em_w)

    if args.skip_arxiv:
        sections["arxiv_qfin"] = []
    else:
        ax_rows, ax_w = fetch_arxiv_qfin(args.days, kb_titles, kb_ids)
        sections["arxiv_qfin"] = ax_rows
        warnings.extend(ax_w)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out_md = OUT_DIR / f"radar_{today_str}.md"
    out_md.write_text(render_markdown(today_str, args.days, sections, warnings), encoding="utf-8")

    summary = {
        "date": today_str,
        "days": args.days,
        "output_md": str(out_md),
        "counts": {k: len(v) for k, v in sections.items()},
        "fresh_non_noise": {
            k: sum(1 for x in v if not x["in_kb"] and not x["is_noise"])
            for k, v in sections.items()
        },
        "warnings": warnings,
    }
    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    else:
        print(f"Daily T+0 Radar DONE -> {out_md}")
        for k, cnt in summary["counts"].items():
            print(f"  {k:18s}: total={cnt:3d}, fresh_deep={summary['fresh_non_noise'][k]:3d}")
        for w in warnings:
            print(f"  WARN: {w}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
