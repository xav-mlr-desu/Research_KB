#!/usr/bin/env python3
"""Polite, zero-retry, circuit-breaking WeChat single-article batch crawler with 1-hop link discovery.

Must be run via we-mp-rss's venv with proxy env vars unset:
  unset http_proxy https_proxy HTTP_PROXY HTTPS_PROXY all_proxy ALL_PROXY ftp_proxy FTP_PROXY
  /home/xav/project/we-mp-rss/.venv/bin/python /home/xav/project/Research_KB/tools/crawl_wechat_batch.py
"""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
import logging
import os
import random
import re
import sys
import warnings
from datetime import datetime
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse

warnings.filterwarnings("ignore")

WEMPRSS_DIR = Path("/home/xav/project/we-mp-rss")
KB_ROOT = Path("/home/xav/project/Research_KB")
MANIFEST_PATH = KB_ROOT / "catalog" / "raw_manifest.jsonl"
FRONTIER_PATH = KB_ROOT / "catalog" / "links_frontier.jsonl"

if str(WEMPRSS_DIR) not in sys.path:
    sys.path.insert(0, str(WEMPRSS_DIR))
if str(KB_ROOT) not in sys.path:
    sys.path.insert(0, str(KB_ROOT))

import requests  # noqa: E402
from bs4 import BeautifulSoup, NavigableString, Tag  # noqa: E402
from schema.taxonomy import normalize_institution  # noqa: E402

SEED_URLS: list[str] = [
    "https://mp.weixin.qq.com/s?__biz=MzI1NTYxMjE1Mw==&mid=2247606415&idx=1&sn=53706091f1979add2fbaf850857df748&scene=21#wechat_redirect",
    "https://mp.weixin.qq.com/s?__biz=MzI1NTYxMjE1Mw==&mid=2247604325&idx=1&sn=c8efe21afb264812aa6354c89ad2ca30&scene=21#wechat_redirect",
    "https://mp.weixin.qq.com/s?__biz=MzI1NTYxMjE1Mw==&mid=2247499023&idx=1&sn=24dbad4491cbe6be1452b86848d829ab&scene=21#wechat_redirect",
    "https://mp.weixin.qq.com/s?__biz=MzI1NTYxMjE1Mw==&mid=2247550740&idx=1&sn=b6da8dfb0107c66ec284c3751ec61676&scene=21#wechat_redirect",
    "https://mp.weixin.qq.com/s?__biz=MzI1NTYxMjE1Mw==&mid=2247603995&idx=1&sn=a158bbb584d79b43c2141beff45f2014&scene=21#wechat_redirect",
    "https://mp.weixin.qq.com/s?__biz=MzI1NTYxMjE1Mw==&mid=2247486891&idx=1&sn=cffcefaa95b11ac1860eaf8ceaa899bd&scene=21#wechat_redirect",
    "https://mp.weixin.qq.com/s?__biz=MzI1NTYxMjE1Mw==&mid=2247483960&idx=1&sn=ce495ee32c8b6a3ce3ae6887c9b39465&scene=21#wechat_redirect",
    "https://mp.weixin.qq.com/s?__biz=MzI1NTYxMjE1Mw==&mid=2247606148&idx=1&sn=329cde0dcefb3f042ccb99210a2a8ed9&scene=21#wechat_redirect",
    "https://mp.weixin.qq.com/s?__biz=MzI1NTYxMjE1Mw==&mid=2247583994&idx=1&sn=1ab10570eb29e7d8e3457eb58835955f&scene=21#wechat_redirect",
    "https://mp.weixin.qq.com/s?__biz=MzI1NTYxMjE1Mw==&mid=2247602470&idx=1&sn=1c541d2ff021828ca9bc7ea875d735ba&scene=21#wechat_redirect",
    "https://mp.weixin.qq.com/s?__biz=MzI1NTYxMjE1Mw==&mid=2247600780&idx=1&sn=dbcb78a8c8e6f371bc167de1e5c9cd02&scene=21#wechat_redirect",
    "https://mp.weixin.qq.com/s?__biz=MzI1NTYxMjE1Mw==&mid=2247594283&idx=1&sn=395653fb20a7106eb8cb081603b53056&scene=21#wechat_redirect",
]

CIRCUIT_BREAKER_KEYWORDS = (
    "环境异常",
    "完成验证",
    "captcha",
    "访问过于频繁",
    "操作频繁",
    "频率限制",
    "200013",
)

SKIP_LINK_KEYWORDS = (
    "招聘",
    "实习",
    "诚聘",
    "团队介绍",
    "会议",
    "邀请函",
    "报名",
    "直播",
    "论坛",
    "峰会",
    "交流会",
    "路演",
    "答谢",
    "拜年",
    "新春",
    "中秋",
    "合集",
    "目录",
    "汇总",
    "读者群",
    "关注我们",
)

SKIP_MENTION_SUBSTRINGS = (
    "免责声明",
    "法律声明",
    "证券法",
    "证券研究报告",
    "执业证书",
    "开源量化评论",
    "市场微观结构",
    "开源基金研究",
    "阅读原文",
    "提取码",
    "风险提示",
    "开源证券",
)


def redact(s: Any) -> str:
    txt = str(s)
    txt = re.sub(r"(token=)[^&\s'\"]+", r"\1<REDACTED>", txt, flags=re.I)
    txt = re.sub(r"(cookie[=:]\s*)[^\n]+", r"\1<REDACTED>", txt, flags=re.I)
    return txt


def norm_title(title: str) -> str:
    return re.sub(r"[\s|｜丨_—\-:：,.，。！？!?【】\[\]()（）《》\"'“”‘’]+", "", (title or "")).lower()


def safe_filename(name: str, max_len: int = 56) -> str:
    s = re.sub(r"[\\/:*?\"<>|\r\n\t]+", "_", name or "untitled").strip(" ._")
    s = re.sub(r"_+", "_", s)
    return s[:max_len] or "untitled"


def parse_wx_url(url: str) -> dict[str, str]:
    u = (url or "").strip()
    parsed = urlparse(u)
    qs = parse_qs(parsed.query)
    if "__biz" in qs and "mid" in qs:
        biz = qs["__biz"][0]
        mid = qs["mid"][0]
        idx = qs.get("idx", ["1"])[0]
        return {
            "url": u,
            "biz": biz,
            "mid": mid,
            "idx": idx,
            "raw_id": f"{mid}_{idx}",
            "canonical_key": f"{biz}:{mid}:{idx}",
        }
    m = re.search(r"/s/([A-Za-z0-9_-]+)", u)
    if m:
        code = m.group(1)
        return {
            "url": u,
            "biz": "",
            "mid": "",
            "idx": "",
            "raw_id": code,
            "canonical_key": f"short:{code}",
        }
    h = hashlib.md5(u.encode("utf-8")).hexdigest()[:12]
    return {
        "url": u,
        "biz": "",
        "mid": "",
        "idx": "",
        "raw_id": h,
        "canonical_key": f"hash:{h}",
    }


def extract_report_date(text: str, fallback_date: str) -> str:
    m = re.search(r"报告(?:发布)?日期[:：]\s*(\d{4})[-/年](\d{1,2})[-/月](\d{1,2})", text)
    if m:
        y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
        return f"{y:04d}-{mo:02d}-{d:02d}"
    return fallback_date


def extract_code(text: str) -> str:
    m = re.search(r"提取码[:：]\s*([A-Za-z0-9]{3,12})", text)
    return m.group(1) if m else ""


def extract_links_and_mentions(content_html: str, self_title: str, self_doc_id: str, self_biz: str) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    soup = BeautifulSoup(content_html or "", "html.parser")
    full_text = soup.get_text("\n", strip=True)

    # Locate start of footer "相关报告" / "往期回顾" / "往期推荐"
    footer_pos = len(full_text)
    for marker in ("相关报告", "往期回顾", "往期推荐", "往期精选", "延伸阅读", "更多交流"):
        pos = full_text.find(marker)
        if pos != -1 and pos < footer_pos:
            footer_pos = pos

    links: list[dict[str, Any]] = []
    linked_titles_norm: set[str] = set()
    seen_link_keys: set[str] = set()

    for a in soup.find_all("a"):
        href = (a.get("href") or "").strip()
        if "mp.weixin.qq.com/s" not in href:
            continue
        anchor = re.sub(r"\s+", " ", a.get_text(" ", strip=True)).strip()
        info = parse_wx_url(href)
        ck = info["canonical_key"]
        if ck in seen_link_keys:
            continue
        seen_link_keys.add(ck)
        # Heuristic: check whether anchor appears after footer marker
        pos = full_text.find(anchor) if anchor else -1
        zone = "footer_related" if (pos != -1 and pos >= footer_pos) else "inline_body"
        if anchor:
            linked_titles_norm.add(norm_title(anchor))
        same_biz = bool(self_biz and info["biz"] == self_biz)
        links.append({
            "kind": "hyperlink",
            "canonical_key": ck,
            "url": href,
            "biz": info["biz"],
            "mid": info["mid"],
            "idx": info["idx"],
            "title": anchor,
            "zone": zone,
            "same_biz": same_biz,
            "discovered_from": self_doc_id,
            "status": "queued",
        })

    # Find unlinked 《...》 report mentions (limit to body before legal disclaimer)
    legal_pos = len(full_text)
    for marker in ("团队介绍", "法 律 声 明", "法律声明", "免责声明", "更多交流"):
        pos = full_text.find(marker)
        if pos != -1 and pos < legal_pos:
            legal_pos = pos
    body_text = full_text[:legal_pos]
    self_norm = norm_title(self_title)

    mentions: list[dict[str, Any]] = []
    seen_mentions: set[str] = set()
    for m in re.finditer(r"《([^《》\n]{4,70})》", body_text):
        title = re.sub(r"\s+", " ", m.group(1)).strip()
        nt = norm_title(title)
        if not nt or nt == self_norm or nt in linked_titles_norm or nt in seen_mentions:
            continue
        if any(sk in title for sk in SKIP_MENTION_SUBSTRINGS):
            continue
        if len(title) <= 5:
            continue
        seen_mentions.add(nt)
        mentions.append({
            "kind": "unlinked_mention",
            "canonical_key": f"mention:{nt}",
            "url": "",
            "biz": "",
            "mid": "",
            "idx": "",
            "title": title,
            "zone": "inline_body",
            "same_biz": False,
            "discovered_from": self_doc_id,
            "status": "unlinked_mention",
        })

    return links, mentions


def html_to_markdown(html: str, img_map: dict[str, dict[str, str]]) -> str:
    soup = BeautifulSoup(html or "", "html.parser")
    for tag in soup.find_all(["script", "style", "noscript"]):
        tag.decompose()

    lines: list[str] = []

    def render_inline(node: Any) -> str:
        if isinstance(node, NavigableString):
            return str(node)
        if not isinstance(node, Tag):
            return ""
        name = node.name.lower()
        if name == "br":
            return "\n"
        if name == "img":
            src = (node.get("data-src") or node.get("src") or "").strip()
            if src in img_map:
                rel = img_map[src]
                return f"\n![{rel['name']}]({rel['path']})\n"
            return f"\n![image]({src})\n" if src else ""
        if name == "a":
            href = (node.get("href") or "").strip()
            text = "".join(render_inline(c) for c in node.children).strip()
            if href and not href.startswith("javascript:"):
                return f"[{text or href}]({href})"
            return text
        if name in ("strong", "b"):
            t = "".join(render_inline(c) for c in node.children)
            return f"**{t.strip()}**" if t.strip() else ""
        if name in ("em", "i"):
            t = "".join(render_inline(c) for c in node.children)
            return f"*{t.strip()}*" if t.strip() else ""
        if name == "code":
            t = "".join(render_inline(c) for c in node.children)
            return f"`{t}`" if t else ""
        return "".join(render_inline(c) for c in node.children)

    def render_table(tbl: Tag) -> None:
        rows: list[list[str]] = []
        for tr in tbl.find_all("tr"):
            cells = []
            for cell in tr.find_all(["th", "td"]):
                txt = re.sub(r"\s+", " ", cell.get_text(" ", strip=True)).replace("|", "\\|")
                cells.append(txt)
            if cells:
                rows.append(cells)
        if not rows:
            return
        max_cols = max(len(r) for r in rows)
        rows = [r + [""] * (max_cols - len(r)) for r in rows]
        lines.append("")
        lines.append("| " + " | ".join(rows[0]) + " |")
        lines.append("| " + " | ".join(["---"] * max_cols) + " |")
        for r in rows[1:]:
            lines.append("| " + " | ".join(r) + " |")
        lines.append("")

    def walk(node: Any) -> None:
        if isinstance(node, NavigableString):
            txt = str(node).strip()
            if txt:
                lines.append(txt)
            return
        if not isinstance(node, Tag):
            return
        name = node.name.lower()
        if name in ("h1", "h2", "h3", "h4", "h5", "h6"):
            lvl = int(name[1])
            txt = "".join(render_inline(c) for c in node.children).strip()
            if txt:
                lines.append("")
                lines.append("#" * lvl + " " + txt)
                lines.append("")
            return
        if name == "table":
            render_table(node)
            return
        if name == "img":
            src = (node.get("data-src") or node.get("src") or "").strip()
            if src in img_map:
                rel = img_map[src]
                lines.append("")
                lines.append(f"![{rel['name']}]({rel['path']})")
                lines.append("")
            return
        if name == "li":
            txt = "".join(render_inline(c) for c in node.children).strip()
            if txt:
                lines.append(f"- {txt}")
            return
        if name == "blockquote":
            txt = re.sub(r"\n{2,}", "\n", "".join(render_inline(c) for c in node.children).strip())
            if txt:
                lines.append("")
                for ln in txt.splitlines():
                    lines.append(f"> {ln}")
                lines.append("")
            return
        if name == "p":
            if node.find(["table"]):
                for c in node.children:
                    walk(c)
                return
            txt = "".join(render_inline(c) for c in node.children).strip()
            if txt:
                lines.append(txt)
                lines.append("")
            return
        if name in ("div", "section", "article", "ul", "ol", "main", "header", "footer"):
            has_block = node.find(["div", "section", "p", "h1", "h2", "h3", "h4", "h5", "h6", "table", "ul", "ol", "blockquote", "img"])
            if not has_block:
                txt = "".join(render_inline(c) for c in node.children).strip()
                if txt:
                    lines.append(txt)
                    lines.append("")
            else:
                for c in node.children:
                    walk(c)
            return
        txt = "".join(render_inline(c) for c in node.children).strip()
        if txt:
            lines.append(txt)

    walk(soup)
    md = "\n".join(lines)
    return re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s:
            out.append(json.loads(s))
    return out


def save_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
    path.write_text(text, encoding="utf-8")


def is_low_value_link(title: str) -> bool:
    t = (title or "").strip()
    if not t:
        return False
    return any(k in t for k in SKIP_LINK_KEYWORDS)


def priority_score(item: dict[str, Any], seed_biz: str) -> tuple[int, int, int]:
    # Higher is better
    zone_score = 2 if item.get("zone") == "inline_body" else 1
    biz_score = 1 if (item.get("biz") == seed_biz or item.get("same_biz")) else 0
    quant_score = 1 if any(k in (item.get("title") or "") for k in ("因子", "量化", "高频", "深度学习", "AI", "微观", "聪明钱", "CTA", "期货", "选股", "模型", "择时", "波动")) else 0
    return (zone_score, biz_score, quant_score)


async def _persist_article(
    url: str,
    wave: int,
    info: dict[str, Any],
    DB: Any,
    Feed: Any,
    Article: Any,
    DATA_STATUS: Any,
    FEATURED_MP_ID: str,
    FEATURED_MP_NAME: str,
    FEATURED_MP_INTRO: str,
    clear_cache_pattern: Any,
    http_sess: requests.Session,
    get_desc_fn: Any,
) -> tuple[str, dict[str, Any] | None, list[dict[str, Any]], list[dict[str, Any]], str]:
    url_info = parse_wx_url(url)
    content_html = info.get("content") or ""
    if content_html == "DELETED":
        return ("deleted", None, [], [], "article deleted")
    if not content_html.strip():
        return ("error", None, [], [], "empty content html")

    title = (info.get("title") or "").strip()
    author = (info.get("author") or "").strip()
    description = (info.get("description") or "").strip()
    mp_info = info.get("mp_info") or {}
    mp_name = (mp_info.get("mp_name") or "").strip()
    biz = (mp_info.get("biz") or url_info["biz"] or "").strip()
    publish_ts = info.get("publish_time") or 0
    if not isinstance(publish_ts, int):
        try:
            publish_ts = int(publish_ts)
        except Exception:
            publish_ts = int(datetime.now().timestamp())
    if publish_ts <= 0:
        publish_ts = int(datetime.now().timestamp())
    wechat_pub_date = datetime.fromtimestamp(publish_ts).strftime("%Y-%m-%d")
    wechat_pub_dt = datetime.fromtimestamp(publish_ts).strftime("%Y-%m-%d %H:%M:%S")

    soup_check = BeautifulSoup(content_html, "html.parser")
    plain_text = soup_check.get_text("\n", strip=True)
    if len(plain_text) < 200 and any(k in plain_text.lower() for k in CIRCUIT_BREAKER_KEYWORDS):
        return ("circuit_break", None, [], [], plain_text[:120])

    raw_id = url_info["raw_id"]
    if not raw_id:
        raw_id = hashlib.md5(url.encode("utf-8")).hexdigest()[:12]

    # DB Upsert
    session = DB.get_session()
    try:
        feed = None
        if mp_name:
            feed = session.query(Feed).filter(Feed.mp_name == mp_name).first()
        if feed:
            target_mp_id = feed.id
            target_mp_name = feed.mp_name
        else:
            target_mp_id = FEATURED_MP_ID
            target_mp_name = FEATURED_MP_NAME
            existing_featured = session.query(Feed).filter(Feed.id == FEATURED_MP_ID).first()
            if not existing_featured:
                now_dt = datetime.now()
                session.add(Feed(
                    id=FEATURED_MP_ID,
                    mp_name=FEATURED_MP_NAME,
                    mp_cover="",
                    mp_intro=FEATURED_MP_INTRO,
                    status=1,
                    sync_time=0,
                    update_time=0,
                    created_at=now_dt,
                    updated_at=now_dt,
                    faker_id=FEATURED_MP_ID,
                ))
        article_id = f"{target_mp_id}-{raw_id}".replace("MP_WXS_", "")
        doc_id = f"wx_{article_id.replace('-', '_')}"
        now = datetime.now()
        cols = {c.name for c in Article.__table__.columns}
        desc_val = description or (get_desc_fn(content_html) if get_desc_fn else "")
        existing = session.query(Article).filter(Article.id == article_id).first()
        if existing:
            existing.mp_id = target_mp_id
            existing.title = title or url
            existing.description = desc_val
            existing.content = content_html
            existing.publish_time = publish_ts
            existing.url = url
            existing.pic_url = info.get("topic_image") or info.get("pic_url") or ""
            existing.status = DATA_STATUS.ACTIVE
            existing.updated_at = int(now.timestamp())
            existing.updated_at_millis = int(now.timestamp() * 1000)
            if "has_content" in cols:
                existing.has_content = 1
            if "content_html" in cols:
                existing.content_html = content_html
        else:
            kwargs = dict(
                id=article_id,
                mp_id=target_mp_id,
                title=title or url,
                description=desc_val,
                content=content_html,
                publish_time=publish_ts,
                url=url,
                pic_url=info.get("topic_image") or info.get("pic_url") or "",
                status=DATA_STATUS.ACTIVE,
                created_at=now,
                updated_at=int(now.timestamp()),
                updated_at_millis=int(now.timestamp() * 1000),
                is_read=0,
                is_favorite=0,
            )
            if "has_content" in cols:
                kwargs["has_content"] = 1
            if "content_html" in cols:
                kwargs["content_html"] = content_html
            session.add(Article(**kwargs))
        session.commit()
        for pat in ("articles_list", "article_detail", "home_page"):
            try:
                clear_cache_pattern(pat)
            except Exception:
                pass
    except Exception as e:
        session.rollback()
        return ("error", None, [], [], f"DB: {type(e).__name__}: {redact(e)}")
    finally:
        session.close()

    # Download images
    img_dir = WEMPRSS_DIR / "data" / "files" / "article_images" / article_id
    img_dir.mkdir(parents=True, exist_ok=True)
    img_map: dict[str, dict[str, str]] = {}
    seen_imgs: list[tuple[str, Tag]] = []
    for img in soup_check.find_all("img"):
        src = (img.get("data-src") or img.get("src") or "").strip()
        if not src or src.startswith("data:") or src in img_map:
            continue
        seen_imgs.append((src, img))
        img_map[src] = {"name": "", "path": ""}

    ok_imgs = 0
    for idx, (src, img_tag) in enumerate(seen_imgs, 1):
        wx_fmt = img_tag.get("data-type") or ""
        if not wx_fmt:
            m = re.search(r"wx_fmt=([a-zA-Z0-9]+)", src)
            wx_fmt = m.group(1) if m else "png"
        ext = wx_fmt.lower().replace("jpeg", "jpg")
        if ext not in ("png", "jpg", "gif", "webp", "svg", "bmp"):
            ext = "png"
        fname = f"img_{idx:03d}.{ext}"
        fpath = img_dir / fname
        try:
            r = http_sess.get(src, timeout=15)
            if r.status_code == 200 and r.content:
                ct = (r.headers.get("Content-Type") or "").lower()
                if "jpeg" in ct:
                    ext = "jpg"
                elif "png" in ct:
                    ext = "png"
                elif "webp" in ct:
                    ext = "webp"
                elif "gif" in ct:
                    ext = "gif"
                fname = f"img_{idx:03d}.{ext}"
                fpath = img_dir / fname
                fpath.write_bytes(r.content)
                ok_imgs += 1
        except Exception:
            pass
        img_map[src] = {"name": fname, "path": str(fpath)}

    # Export Markdown
    md_dir = WEMPRSS_DIR / "data" / "markdown"
    md_dir.mkdir(parents=True, exist_ok=True)
    md_path = md_dir / f"{wechat_pub_date}_{article_id}_{safe_filename(title)}.md"
    report_date = extract_report_date(plain_text, wechat_pub_date)
    ext_code = extract_code(plain_text)
    header = [
        f"# {title}",
        "",
        f"- **公众号**: {mp_name or target_mp_name}",
        f"- **作者**: {author or '未标注'}",
        f"- **研报日期**: {report_date}",
        f"- **推文发布时间**: {wechat_pub_dt}",
        f"- **原文链接**: {url}",
        f"- **提取码**: {ext_code or '未标注'}",
        f"- **DB Article ID**: `{article_id}`",
        f"- **KB Doc ID**: `{doc_id}`",
        f"- **图片目录**: `{img_dir}`",
        "",
        "---",
        "",
    ]
    body_md = html_to_markdown(content_html, img_map)
    md_path.write_text("\n".join(header) + body_md, encoding="utf-8")

    links, mentions = extract_links_and_mentions(content_html, title, doc_id, biz)
    institution, _ = normalize_institution(raw_broker=author, channel=mp_name or target_mp_name)

    rec = {
        "doc_id": doc_id,
        "article_id": article_id,
        "canonical_key": url_info["canonical_key"],
        "biz": biz,
        "mid": url_info["mid"],
        "idx": url_info["idx"],
        "wave": wave,
        "title": title,
        "normalized_title": norm_title(title),
        "source_channel": mp_name or target_mp_name,
        "institution": institution,
        "authors": [a for a in [author] if a],
        "report_date": report_date,
        "wechat_publish_date": wechat_pub_date,
        "source_url": url,
        "extract_code": ext_code,
        "raw_markdown_path": str(md_path),
        "images_dir": str(img_dir),
        "images_count": ok_imgs,
        "text_chars": len(plain_text),
        "outbound_links_count": len(links),
        "status": "fetched",
    }
    return ("ok", rec, links, mentions, "")


async def _extract_from_visible_page(page: Any, url: str) -> dict[str, Any]:
    """Read article metadata and cleaned HTML directly from an already-loaded visible page."""
    from driver.wxarticle import Web

    # Scroll to load lazy images
    try:
        height = await page.evaluate("() => document.body.scrollHeight || 0")
        step = 600
        y = 0
        for _ in range(40):
            if y >= height:
                break
            y += step
            await page.evaluate(f"() => window.scrollTo(0, {y})")
            await asyncio.sleep(0.25)
            height = await page.evaluate("() => document.body.scrollHeight || 0")
        await asyncio.sleep(1.0)
    except Exception:
        pass

    meta = await page.evaluate(
        """() => {
            const getMeta = (sel) => {
                const el = document.querySelector(sel);
                return el ? (el.getAttribute('content') || '') : '';
            };
            const jsContent = document.querySelector('#js_content') || document.querySelector('#js_article');
            const nameEl = document.getElementById('js_wx_follow_nickname');
            let pubTs = 0;
            try {
                if (typeof window.ct === 'number' || (typeof window.ct === 'string' && /^\\d+$/.test(window.ct))) {
                    pubTs = parseInt(window.ct, 10);
                }
            } catch (e) {}
            if (!pubTs) {
                const m = document.documentElement.innerHTML.match(/var\\s+ct\\s*=\\s*["']?(\\d{9,11})["']?/);
                if (m) pubTs = parseInt(m[1], 10);
            }
            const biz = (typeof window.biz === 'string' && window.biz) ? window.biz : '';
            return {
                title: getMeta('meta[property="og:title"]') || document.title || '',
                author: getMeta('meta[property="og:article:author"]') || '',
                description: getMeta('meta[property="og:description"]') || '',
                topic_image: getMeta('meta[property="twitter:image"]') || getMeta('meta[property="og:image"]') || '',
                mp_name: nameEl ? (nameEl.textContent || '').trim() : getMeta('meta[property="og:article:author"]'),
                biz: biz,
                publish_time: pubTs,
                content_html: jsContent ? jsContent.innerHTML : '',
            };
        }"""
    )
    cleaned = Web.clean_article_content(str(meta.get("content_html") or ""))
    return {
        "title": (meta.get("title") or "").strip(),
        "author": (meta.get("author") or "").strip(),
        "description": (meta.get("description") or "").strip(),
        "topic_image": (meta.get("topic_image") or "").strip(),
        "publish_time": int(meta.get("publish_time") or 0),
        "content": cleaned or "",
        "mp_info": {
            "mp_name": (meta.get("mp_name") or "").strip(),
            "biz": (meta.get("biz") or parse_wx_url(url)["biz"] or "").strip(),
            "logo": "",
        },
    }


async def fetch_one_headed(
    page: Any,
    url: str,
    wave: int,
    DB: Any,
    Feed: Any,
    Article: Any,
    DATA_STATUS: Any,
    FEATURED_MP_ID: str,
    FEATURED_MP_NAME: str,
    FEATURED_MP_INTRO: str,
    clear_cache_pattern: Any,
    http_sess: requests.Session,
) -> tuple[str, dict[str, Any] | None, list[dict[str, Any]], list[dict[str, Any]], str]:
    ck = parse_wx_url(url)["canonical_key"]
    try:
        await page.goto(url, wait_until="domcontentloaded", timeout=30000)
        await asyncio.sleep(2.5)
    except Exception as e:
        return ("error", None, [], [], f"goto: {type(e).__name__}: {redact(e)}")

    async def _check_state() -> tuple[str, str]:
        try:
            body_text = (await page.locator("body").text_content(timeout=5000)) or ""
        except Exception:
            body_text = ""
        if any(k in body_text for k in ("该内容已被发布者删除", "内容审核中", "该内容暂时无法查看", "违规无法查看")):
            return ("deleted", body_text[:80])
        if any(k in body_text.lower() for k in CIRCUIT_BREAKER_KEYWORDS):
            return ("need_verify", "当前环境异常，请人工在可见浏览器窗口完成验证")
        try:
            has_js = await page.locator("#js_content").count()
            if has_js > 0:
                inner_len = await page.evaluate("() => (document.querySelector('#js_content')?.innerText || '').trim().length")
                if inner_len > 100:
                    return ("ready", "")
        except Exception:
            pass
        return ("need_verify", "未检测到 #js_content 正文（可能需要人工验证或页面未完全加载）")

    state, msg = await _check_state()
    if state == "deleted":
        return ("deleted", None, [], [], msg)
    if state == "need_verify":
        print(f"NEED_HUMAN_VERIFY: {ck} | {url} | reason={msg}", flush=True)
        # Wait strictly for human confirmation after manual verification in the visible window
        await asyncio.to_thread(sys.stdin.readline)
        await asyncio.sleep(1.5)
        state2, msg2 = await _check_state()
        if state2 != "ready":
            return ("error", None, [], [], f"after_human_verify_still_{state2}: {msg2}")

    info = await _extract_from_visible_page(page, url)
    return await _persist_article(
        url, wave, info, DB, Feed, Article, DATA_STATUS,
        FEATURED_MP_ID, FEATURED_MP_NAME, FEATURED_MP_INTRO,
        clear_cache_pattern, http_sess, None,
    )


async def fetch_one(
    url: str,
    wave: int,
    DB: Any,
    Feed: Any,
    Article: Any,
    DATA_STATUS: Any,
    FEATURED_MP_ID: str,
    FEATURED_MP_NAME: str,
    FEATURED_MP_INTRO: str,
    clear_cache_pattern: Any,
    WXArticleFetcher: Any,
    http_sess: requests.Session,
) -> tuple[str, dict[str, Any] | None, list[dict[str, Any]], list[dict[str, Any]], str]:
    fetcher = WXArticleFetcher(wait_timeout=25000)
    try:
        info = await fetcher.get_article_content(url)
    except Exception as e:
        err = redact(e)
        if any(k in err.lower() for k in CIRCUIT_BREAKER_KEYWORDS):
            return ("circuit_break", None, [], [], err)
        return ("error", None, [], [], f"{type(e).__name__}: {err}")
    finally:
        try:
            await fetcher.Close()
        except Exception:
            pass

    if not info:
        return ("error", None, [], [], "empty info")
    ferr = redact(info.get("fetch_error") or "")
    if ferr:
        if any(k in ferr.lower() for k in CIRCUIT_BREAKER_KEYWORDS):
            return ("circuit_break", None, [], [], ferr)
        return ("error", None, [], [], ferr)
    return await _persist_article(
        url, wave, info, DB, Feed, Article, DATA_STATUS,
        FEATURED_MP_ID, FEATURED_MP_NAME, FEATURED_MP_INTRO,
        clear_cache_pattern, http_sess, fetcher.get_description,
    )


async def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-follow", type=int, default=12)
    parser.add_argument("--sleep-min", type=float, default=4.0)
    parser.add_argument("--sleep-max", type=float, default=7.5)
    parser.add_argument("--headed-human-verify", action="store_true", help="Open a visible persistent browser window and pause for manual verification if prompted")
    parser.add_argument("--only-seeds", action="store_true", help="Only fetch remaining unfetched user seed URLs")
    parser.add_argument("--keys-file", type=str, default="", help="Optional newline-separated canonical_key allowlist for Wave 2")
    args = parser.parse_args()

    bad_proxy = [k for k in os.environ if k.lower() in ("http_proxy", "https_proxy", "all_proxy", "ftp_proxy")]
    if bad_proxy:
        print(f"ENV_ERROR: proxy vars still set: {bad_proxy}")
        return 2
    print(
        f"ENV_OK: direct egress (no proxy), BROWSER_TYPE={os.environ.get('BROWSER_TYPE')}, "
        f"headed={args.headed_human_verify}, only_seeds={args.only_seeds}, DISPLAY={os.environ.get('DISPLAY')!r}",
        flush=True,
    )

    # Reduce SQLAlchemy echo noise
    logging.getLogger("sqlalchemy").setLevel(logging.WARNING)
    logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)

    os.chdir(WEMPRSS_DIR)
    from core.cache import clear_cache_pattern
    from core.db import DB
    from core.models.article import Article
    from core.models.base import DATA_STATUS
    from core.models.feed import FEATURED_MP_ID, FEATURED_MP_INTRO, FEATURED_MP_NAME, Feed
    from driver.wxarticle import WXArticleFetcher

    try:
        DB.engine.echo = False
    except Exception:
        pass

    manifest = load_jsonl(MANIFEST_PATH)
    frontier = load_jsonl(FRONTIER_PATH)

    fetched_keys: set[str] = {r["canonical_key"] for r in manifest if r.get("canonical_key")}
    fetched_titles: set[str] = {r["normalized_title"] for r in manifest if r.get("normalized_title")}
    frontier_map: dict[str, dict[str, Any]] = {f["canonical_key"]: f for f in frontier if f.get("canonical_key")}

    seed_biz = "MzI1NTYxMjE1Mw=="
    sess0 = DB.get_session()
    try:
        for r in manifest:
            aid = r.get("article_id")
            if not aid or str(r.get("source_type") or "") == "broker_pdf":
                continue
            art = sess0.query(Article).filter(Article.id == aid).first()
            if art and art.content:
                lk, mn = extract_links_and_mentions(art.content, art.title or "", r["doc_id"], r.get("biz") or seed_biz)
                for item in lk + mn:
                    ck = item["canonical_key"]
                    if ck in fetched_keys:
                        item["status"] = "fetched"
                    if ck not in frontier_map:
                        frontier_map[ck] = item
    finally:
        sess0.close()

    http_sess = requests.Session()
    http_sess.headers.update({
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15",
        "Referer": "https://mp.weixin.qq.com/",
    })

    circuit_broken = False
    fetched_w1 = 0
    fetched_w2 = 0
    failed = 0

    def record_discovery(links: list[dict[str, Any]], mentions: list[dict[str, Any]]) -> None:
        for item in links:
            ck = item["canonical_key"]
            if ck in fetched_keys:
                if ck in frontier_map:
                    frontier_map[ck]["status"] = "fetched"
                continue
            if ck not in frontier_map:
                if is_low_value_link(item.get("title") or ""):
                    item["status"] = "skipped_low_value"
                frontier_map[ck] = item
        for m in mentions:
            ck = m["canonical_key"]
            if ck not in frontier_map:
                frontier_map[ck] = m

    unique_seeds: list[str] = []
    seen_seed_keys: set[str] = set()
    for u in SEED_URLS:
        ck = parse_wx_url(u)["canonical_key"]
        if ck in seen_seed_keys:
            continue
        seen_seed_keys.add(ck)
        if ck in fetched_keys:
            continue
        unique_seeds.append(u)

    pw = None
    context = None
    page = None
    if args.headed_human_verify:
        from playwright.async_api import async_playwright

        profile_dir = WEMPRSS_DIR / "data" / "cache" / "wx_visible_profile"
        profile_dir.mkdir(parents=True, exist_ok=True)
        btype = os.environ.get("BROWSER_TYPE", "webkit").lower()
        print(f"LAUNCHING_VISIBLE_BROWSER: type={btype}, profile={profile_dir}", flush=True)
        pw = await async_playwright().start()
        launcher = getattr(pw, btype, pw.webkit)
        # Ordinary visible browser context with ZERO anti-crawler spoofing/hooks
        context = await launcher.launch_persistent_context(
            user_data_dir=str(profile_dir),
            headless=False,
            viewport={"width": 1280, "height": 900},
        )
        page = context.pages[0] if context.pages else await context.new_page()

    try:
        print(f"=== WAVE 1: {len(unique_seeds)} unique unfetched seed URLs ===", flush=True)
        for i, url in enumerate(unique_seeds, 1):
            ck = parse_wx_url(url)["canonical_key"]
            print(f"[W1 {i}/{len(unique_seeds)}] Fetching {ck} ...", flush=True)
            if args.headed_human_verify:
                status, rec, links, mentions, err = await fetch_one_headed(
                    page, url, 1, DB, Feed, Article, DATA_STATUS,
                    FEATURED_MP_ID, FEATURED_MP_NAME, FEATURED_MP_INTRO,
                    clear_cache_pattern, http_sess,
                )
            else:
                status, rec, links, mentions, err = await fetch_one(
                    url, 1, DB, Feed, Article, DATA_STATUS,
                    FEATURED_MP_ID, FEATURED_MP_NAME, FEATURED_MP_INTRO,
                    clear_cache_pattern, WXArticleFetcher, http_sess,
                )
            if status == "circuit_break":
                print(f"CIRCUIT_BREAKER_TRIGGERED on {ck}: {err}", flush=True)
                circuit_broken = True
                frontier_map[ck] = {
                    "kind": "hyperlink", "canonical_key": ck, "url": url,
                    "biz": parse_wx_url(url)["biz"], "mid": parse_wx_url(url)["mid"],
                    "idx": parse_wx_url(url)["idx"], "title": frontier_map.get(ck, {}).get("title", ""),
                    "zone": "seed", "same_biz": True, "discovered_from": "user_seed",
                    "status": "circuit_break", "error": err,
                }
                break
            elif status == "ok" and rec is not None:
                manifest.append(rec)
                fetched_keys.add(rec["canonical_key"])
                fetched_keys.add(ck)
                if rec["normalized_title"]:
                    fetched_titles.add(rec["normalized_title"])
                if ck in frontier_map:
                    frontier_map[ck]["status"] = "fetched"
                record_discovery(links, mentions)
                fetched_w1 += 1
                print(
                    f"  OK | {rec['report_date']} | {rec['institution']} | chars={rec['text_chars']} | "
                    f"imgs={rec['images_count']} | links={len(links)} | mentions={len(mentions)} | code={rec['extract_code'] or '-'} | {rec['title']}",
                    flush=True,
                )
            else:
                failed += 1
                print(f"  FAIL ({status}): {err}", flush=True)
                frontier_map[ck] = {
                    "kind": "hyperlink", "canonical_key": ck, "url": url,
                    "biz": parse_wx_url(url)["biz"], "mid": parse_wx_url(url)["mid"],
                    "idx": parse_wx_url(url)["idx"], "title": frontier_map.get(ck, {}).get("title", ""),
                    "zone": "seed", "same_biz": True, "discovered_from": "user_seed",
                    "status": f"failed_{status}", "error": err,
                }
            save_jsonl(MANIFEST_PATH, manifest)
            save_jsonl(FRONTIER_PATH, list(frontier_map.values()))
            if i < len(unique_seeds):
                await asyncio.sleep(random.uniform(args.sleep_min, args.sleep_max))

        # Wave 2 (skipped when --only-seeds is set)
        if not circuit_broken and not args.only_seeds and args.max_follow > 0:
            print(f"\n=== WAVE 2: 1-hop link discovery (max_follow={args.max_follow}) ===", flush=True)
            allow_keys: set[str] | None = None
            if args.keys_file:
                allow_keys = {
                    ln.strip()
                    for ln in Path(args.keys_file).read_text(encoding="utf-8").splitlines()
                    if ln.strip()
                }
            candidates = [
                f for f in frontier_map.values()
                if f.get("kind") == "hyperlink"
                and f.get("status") == "queued"
                and f.get("canonical_key") not in fetched_keys
                and f.get("url")
                and (allow_keys is None or f.get("canonical_key") in allow_keys)
            ]
            filtered_candidates = []
            for c in candidates:
                nt = norm_title(c.get("title") or "")
                if nt and nt in fetched_titles:
                    c["status"] = "skipped_dup_title"
                    continue
                filtered_candidates.append(c)
            filtered_candidates.sort(key=lambda x: priority_score(x, seed_biz), reverse=True)
            to_follow = filtered_candidates[: args.max_follow]
            print(f"Queued candidates={len(filtered_candidates)}, following={len(to_follow)}", flush=True)

            for i, item in enumerate(to_follow, 1):
                ck = item["canonical_key"]
                url = item["url"]
                print(f"[W2 {i}/{len(to_follow)}] Fetching {ck} | zone={item.get('zone')} | {item.get('title')!r} ...", flush=True)
                if args.headed_human_verify:
                    status, rec, links, mentions, err = await fetch_one_headed(
                        page, url, 2, DB, Feed, Article, DATA_STATUS,
                        FEATURED_MP_ID, FEATURED_MP_NAME, FEATURED_MP_INTRO,
                        clear_cache_pattern, http_sess,
                    )
                else:
                    status, rec, links, mentions, err = await fetch_one(
                        url, 2, DB, Feed, Article, DATA_STATUS,
                        FEATURED_MP_ID, FEATURED_MP_NAME, FEATURED_MP_INTRO,
                        clear_cache_pattern, WXArticleFetcher, http_sess,
                    )
                if status == "circuit_break":
                    print(f"CIRCUIT_BREAKER_TRIGGERED on {ck}: {err}", flush=True)
                    circuit_broken = True
                    item["status"] = "circuit_break"
                    item["error"] = err
                    break
                elif status == "ok" and rec is not None:
                    item["status"] = "fetched"
                    manifest.append(rec)
                    fetched_keys.add(rec["canonical_key"])
                    fetched_keys.add(ck)
                    if rec["normalized_title"]:
                        fetched_titles.add(rec["normalized_title"])
                    record_discovery(links, mentions)
                    fetched_w2 += 1
                    print(
                        f"  OK | {rec['report_date']} | {rec['institution']} | chars={rec['text_chars']} | "
                        f"imgs={rec['images_count']} | links={len(links)} | mentions={len(mentions)} | code={rec['extract_code'] or '-'} | {rec['title']}",
                        flush=True,
                    )
                else:
                    failed += 1
                    item["status"] = f"failed_{status}"
                    item["error"] = err
                    print(f"  FAIL ({status}): {err}", flush=True)
                save_jsonl(MANIFEST_PATH, manifest)
                save_jsonl(FRONTIER_PATH, list(frontier_map.values()))
                if i < len(to_follow):
                    await asyncio.sleep(random.uniform(args.sleep_min, args.sleep_max))
    finally:
        if context is not None:
            try:
                await context.close()
            except Exception:
                pass
        if pw is not None:
            try:
                await pw.stop()
            except Exception:
                pass

    save_jsonl(MANIFEST_PATH, manifest)
    save_jsonl(FRONTIER_PATH, list(frontier_map.values()))
    print(
        f"\nBATCH_SUMMARY: circuit_broken={circuit_broken}, wave1_ok={fetched_w1}, wave2_ok={fetched_w2}, "
        f"failed={failed}, total_manifest={len(manifest)}, total_frontier={len(frontier_map)}",
        flush=True,
    )
    return 0 if not circuit_broken else 20


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
