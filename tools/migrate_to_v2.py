#!/usr/bin/env python3
"""Deterministic, idempotent unification & migration builder for Research_KB v2.0.

Unifies (read-only import from Ashare_LFT; zero edits to Ashare_LFT / Futures / we-mp-rss):
  1. 64 Tier-1 chart-verified digests (`digests/**/*.md`) -> upgraded in-place to v2.0 YAML
  2. 255 Tier-1 chart-verified factor cards (`factors_cards.jsonl` or `factors_curated.jsonl`)
  3. 16,440 historical broker reports (`catalog_quant_2015_2026.jsonl.gz`)
     + 7,539 mined strategy cards (`mined_strategy_cards.jsonl.gz`)
     -> deduplicated across 8 exact Kaiyuan overlaps + 1 Factor Calendar compendium
  4. 2,404 broker-extracted factor cards (`extracted_broker_factors.jsonl`)
  5. 913 Factor Calendar 2023-2026 audited cards (`catalog_factor_calendar_915.jsonl.gz`,
     dropping 2 NON_FACTOR_DIVIDER rows; unlocking 69 native futures cards)
  6. 33 strategy archetypes, 4 panorama syntheses, 107-card empirical benchmark ledger
  7. Atomic CJK-aware SQLite FTS5 index (`catalog/kb.sqlite`)
"""

from __future__ import annotations

import argparse
import collections
import datetime as dt
import gzip
import hashlib
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path
from typing import Any

import yaml

KB_ROOT = Path(__file__).resolve().parents[1]
if str(KB_ROOT) not in sys.path:
    sys.path.insert(0, str(KB_ROOT))

from schema import (  # noqa: E402
    ASSETS,
    DATA_TIERS,
    ECONOMIC_L1,
    ECONOMIC_L2_BY_L1,
    L2_TO_L1,
    LEGACY_ARCHETYPE_TO_TRACK,
    MIGRATION_DESKS,
    SCHEMA_VERSION,
    normalize_institution,
    parse_dossier_markdown,
)

CATALOG_DIR = KB_ROOT / "catalog"
DIGESTS_DIR = KB_ROOT / "digests"
SYNTHESES_DIR = KB_ROOT / "syntheses"
ASSET_DOSSIERS_DIR = KB_ROOT / "asset_dossiers"
BENCHMARKS_DIR = CATALOG_DIR / "empirical_benchmarks"

ASHARE_REP_DIR = Path("/home/xav/project/Ashare_LFT/engine/research/reports")
ASHARE_DOC_DIR = Path("/home/xav/project/Ashare_LFT/docs/research")

SYNTHESIS_FILES: tuple[str, ...] = (
    "STRATEGY_DIRECTIONS_PANORAMA_2015_2026.md",
    "STRATEGY_MINING_REPORT_2015_2026.md",
    "FE_2020_2026_OPERATORS_AND_STRATEGIES.md",
    "BROKER_STRATEGY_PANORAMA_2024_2026.md",
)

# Exact verified Kaiyuan Securities overlaps: legacy report_id -> canonical Research_KB doc_id
KNOWN_OVERLAPS: dict[str, str] = {
    "8370385": "wx_3255612153_2247604325_1",
    "5468120": "wx_3255612153_2247575582_1",
    "5129460": "wx_3255612153_2247555307_1",
    "4744213": "wx_3255612153_2247526832_1",
    "4704711": "wx_3255612153_2247521228_1",
    "4619057": "wx_3255612153_2247513049_1",
    "4601981": "wx_3255612153_2247506730_1",
    "4551519": "wx_3255612153_2247501771_1",
}

COMPENDIUM_DOC_ID = "compendium_factor_calendar_2023_2026"

# ---------------------------------------------------------------------------
# CJK-aware FTS5 Helpers
# ---------------------------------------------------------------------------
CJK_RUN_RE = re.compile(r"[\u4e00-\u9fff]+")
CJK_TRANS = {cp: f" {chr(cp)} " for cp in range(0x4E00, 0xA000)}


def segment_cjk(text: str) -> str:
    if not text:
        return ""
    return " ".join(str(text).translate(CJK_TRANS).split())


# ---------------------------------------------------------------------------
# Genre / Classification Regexes (adapted cleanly from strategy_miner.py)
# ---------------------------------------------------------------------------
_OVERSEAS_RE = re.compile(
    r"学海拾珠|西学东渐|海外文献|他山之石|海外量化|海外研究系列|海外精华|海外拾珠|海外前沿"
)
_PERIODIC_RE = re.compile(
    r"周报|月报|双周报|半月报|日报|早报|季报|旬报|周刊|月刊|"
    r"一周回顾|本周市场|上周市场|每周观察|月度观察|周度观察|"
    r"金工周观点|量化周观点|宏观周观点|资产配置周观点|策略周观点|"
    r"择时雷达六面图|策略更新[（(]?\d{4,8}|周环比|配置视点|月度配置|月度视角|"
    r"组合跟踪|量化月度|配置月报|主动量化组合月报|公募量化.*月度|基金月度|"
    r"月度金股|季度持仓分析|持仓季报|季报深度|季度调仓|调仓点评|市场资金流向观察|"
    r"金融工程定期|驭龙量化评估报告|第\d+期|20\d{2}年第\d+[周月期]|"
    r"(?:1|2|3|4|5|6|7|8|9|10|11|12)月(?:份)?(?:市场|配置|金工|量化|盘点)?(?:视点|展望|策略|观察|聚焦|回顾|组合|金股|月度)"
)
_OUTLOOK_RE = re.compile(
    r"半年度策略|年度策略|年度展望|中期展望|年度回顾|年度盘点|策略总结|投资策略报告|开门红|收官|展望全扫描"
)
_ROADSHOW_RE = re.compile(
    r"投资价值分析|产品分析报告|新发基金|基金发行|ETF\s*投资价值|"
    r"(?:发起式|混合型|指数型|联接|增强)(?:证券)?投资基金(?:分析|评价|研究)|"
    r"(?:易方达|华夏|南方|广发|富国|博时|嘉实|汇添富|招商|鹏华|华泰柏瑞|国泰|华安|天弘|银华|海富通|万家|景顺|工银|建信|交银|兴全|中欧|永赢|平安|宝盈|国联安)"
    r"[\u4e00-\u9fffA-Za-z0-9]{2,18}(?:ETF|LOF|FOF|基金|指增|优选|价值|成长)[A-C]?"
)
_TOOL_NEWS_RE = re.compile(
    r"大模型评测|DeepSeek.*评测|GPT.*评测|Claude.*评测|AI工具|Copilot|AI动态汇总|Vibe\s*_?Coding|OpenClaw|WorkBuddy|会议纪要|电话会议|路演纪要"
)

# ---------------------------------------------------------------------------
# Exhaustive Factor Calendar Category Map (all 61 non-empty categories -> (L1, L2))
# ---------------------------------------------------------------------------
CALENDAR_CATEGORY_MAP: dict[str, tuple[str, str]] = {
    "估值因子": ("valuation_carry_term", "equity_valuation_ep_bp"),
    "公司治理因子": ("fundamental_quality_growth", "investment_leverage_solvency"),
    "分析师、机构持仓": ("expectations_events", "analyst_revision_target"),
    "分析师因子": ("expectations_events", "analyst_revision_target"),
    "动量因子": ("momentum_trend", "cs_momentum"),
    "技术因子-动量反转类": ("reversal_mean_reversion", "short_term_reversal"),
    "技术因子-动量反转型": ("reversal_mean_reversion", "short_term_reversal"),
    "技术因子-趋势型": ("momentum_trend", "breakout_technical"),
    "技术因子-成交量型": ("liquidity_microstructure", "turnover_amihud_illiq"),
    "技术因子": ("momentum_trend", "breakout_technical"),
    "技术因子-波动型": ("volatility_higher_moments", "range_amplitude"),
    "技术因子-超买超卖型": ("reversal_mean_reversion", "short_term_reversal"),
    "另类因子-动量溢出": ("momentum_trend", "lead_lag_spillover"),
    "另类因子-因子改进": ("ml_composite_meta", "multi_factor_combiner"),
    "另类因子-招聘信息": ("network_graph_alt", "nlp_text_sentiment"),
    "另类因子-文本分析": ("network_graph_alt", "nlp_text_sentiment"),
    "另类因子-网络结构": ("network_graph_alt", "supply_chain_industry_graph"),
    "图谱网络-动量溢出": ("momentum_trend", "lead_lag_spillover"),
    "图谱网络-网络结构": ("network_graph_alt", "supply_chain_industry_graph"),
    "基本面因子改进": ("fundamental_quality_growth", "profitability_quality"),
    "成长因子": ("fundamental_quality_growth", "growth_acceleration"),
    "投资因子": ("fundamental_quality_growth", "investment_leverage_solvency"),
    "无形资产因子": ("fundamental_quality_growth", "profitability_quality"),
    "杠杆因子": ("fundamental_quality_growth", "investment_leverage_solvency"),
    "波动率因子": ("volatility_higher_moments", "realized_vol_idiosyncratic"),
    "流动性因子": ("liquidity_microstructure", "turnover_amihud_illiq"),
    "股东因子": ("order_flow_positioning", "fund_institution_holdings"),
    "行为金融因子-前景理论": ("behavioral_crowding", "disposition_cgo_salience"),
    "行为金融因子-处置效应": ("behavioral_crowding", "disposition_cgo_salience"),
    "行为金融因子-遗憾规避": ("behavioral_crowding", "disposition_cgo_salience"),
    "行为金融因子-羊群效应": ("behavioral_crowding", "herding_attention_noise"),
    "行为金融因子-投资者注意力": ("behavioral_crowding", "herding_attention_noise"),
    "行为金融因子-筹码分布": ("behavioral_crowding", "disposition_cgo_salience"),
    "行为金融因子-锚定效应": ("behavioral_crowding", "disposition_cgo_salience"),
    "规模因子": ("macro_cross_asset", "style_risk_beta"),
    "财务质量因子": ("fundamental_quality_growth", "profitability_quality"),
    "财务质量因子-盈利能力": ("fundamental_quality_growth", "profitability_quality"),
    "财务质量因子-营运能力": ("fundamental_quality_growth", "profitability_quality"),
    "财务质量因子-偿债能力": ("fundamental_quality_growth", "investment_leverage_solvency"),
    "财务质量因子-资本结构": ("fundamental_quality_growth", "investment_leverage_solvency"),
    "财务质量因子-每股指标": ("fundamental_quality_growth", "profitability_quality"),
    "质量因子": ("fundamental_quality_growth", "profitability_quality"),
    "量价因子改进": ("ml_composite_meta", "multi_factor_combiner"),
    "高频因子": ("liquidity_microstructure", "order_flow_ofi_trade"),
    "高频因子-动量反转类": ("reversal_mean_reversion", "intraday_overnight_reversal"),
    "高频因子-成交分布类": ("liquidity_microstructure", "smart_money_cutting"),
    "高频因子-收益分布类": ("volatility_higher_moments", "skewness_kurtosis_jump"),
    "高频因子-波动跳跃类": ("volatility_higher_moments", "skewness_kurtosis_jump"),
    "高频因子-流动性类": ("liquidity_microstructure", "turnover_amihud_illiq"),
    "高频因子-资金流类": ("order_flow_positioning", "order_size_flow"),
    "高频因子-量价相关性类": ("liquidity_microstructure", "order_flow_ofi_trade"),
    "高频技术因子": ("momentum_trend", "breakout_technical"),
    # Native futures factors (69 rows across 9 categories)
    "期货-高频因子": ("liquidity_microstructure", "order_flow_ofi_trade"),
    "期货-Bate 因子": ("macro_cross_asset", "style_risk_beta"),
    "期货-价值因子": ("valuation_carry_term", "futures_roll_basis_carry"),
    "期货-动量趋势因子": ("momentum_trend", "ts_momentum"),
    "期货-基本面因子": ("fundamental_quality_growth", "commodity_inventory_profit"),
    "期货-持仓类因子": ("order_flow_positioning", "futures_oi_seat_holdings"),
    "期货-期限结构因子": ("valuation_carry_term", "futures_roll_basis_carry"),
    "期货-波动率因子": ("volatility_higher_moments", "realized_vol_idiosyncratic"),
    "期货-流动性因子": ("liquidity_microstructure", "turnover_amihud_illiq"),
}

CALENDAR_AI_STATUS_MAP: dict[str, str] = {
    "OOS_ORTH_STRONG": "local_oos_verified_strong",
    "SELECTED_TOP6_IS": "local_oos_verified_strong",
    "SELECTED_TOP12_IS": "local_oos_verified_strong",
    "LIBRARY_ACCEPT": "local_oos_verified_strong",
    "OOS_ORTH_POSITIVE": "local_oos_verified_strong",
    "WEAK_ORTH_SIGNAL": "local_oos_verified_weak",
    "IMPL_OK": "local_oos_verified_weak",
    "IMPL_APPROX": "local_oos_verified_weak",
    "DUP_OK": "local_oos_verified_weak",
    "REDUNDANT_WITH_34": "local_redundant",
    "REPRINT_CONFIRMED": "local_redundant",
    "FALSIFIED_OR_SIGN_FLIP_OOS": "local_falsified",
    "LIBRARY_REJECT": "local_falsified",
    "DUP_FALSE": "local_falsified",
    "IMPL_DIRECTION_BUG": "impl_bug_flagged",
    "IMPL_FORMULA_BUG": "impl_bug_flagged",
    "BLOCKED_EXTERNAL_DATA": "blocked_data",
    "DEFERRED_NEEDS_MINUTE": "blocked_data",
    "DEFERRED_NEEDS_L2": "blocked_data",
    "TRUE_BLOCKED_OTHER": "blocked_data",
    "LIBRARY_INSUFFICIENT": "blocked_data",
}

V1_DATA_TIER_TO_V2: dict[str, str] = {
    "daily_panel": "price_daily_ohlcv",
    "intraday_1m": "price_intraday_1m",
    "intraday_l2_snapshot": "l2_orderbook_snapshot",
    "intraday_l2": "l2_orderbook_snapshot",
    "intraday_l3_tick": "l3_tick_order_trade",
    "order_flow_daily": "order_flow_tiered",
    "futures_oi_term": "futures_oi_term_seats",
    "futures_fundamental": "futures_spot_inventory",
    "pit_fundamental": "fundamental_pit",
    "alt_text_graph": "alt_text_nlp_graph",
}

V1_ASSET_TO_V2: dict[str, str] = {
    "equity_ashare": "equity",
    "limit_up_board": "equity",
    "etf": "etf_lof",
    "futures_commodity": "futures_commodity",
    "futures_index": "futures_index",
    "futures_treasury": "futures_treasury",
    "futures_cta": "futures_commodity",
    "treasury_bond": "rates_bond",
    "bond_cash": "rates_bond",
    "options_deriv": "options_equity",
    "multi_asset": "multi_asset",
    "cross_market_methodology": "multi_asset",
    "equity": "equity",
    "futures": "futures_commodity",
    "cross_asset": "multi_asset",
}

V1_DESK_TO_V2: dict[str, str] = {
    "equity_ashare": "cn_equity",
    "futures_commodity": "futures_commodity",
    "futures_index": "futures_index",
    "futures_treasury": "futures_treasury",
}


def dedup_preserve(seq: list[str]) -> list[str]:
    return list(dict.fromkeys(x for x in seq if x))


def map_factor_econ(primary_cat: str, sub_cat: str, text_blob: str) -> tuple[str, str]:
    """Deterministically map legacy broker/curated factor category + context to (L1, L2)."""
    pc = (primary_cat or "").strip()
    sc = (sub_cat or "").strip()
    tb = f"{sc} {text_blob}".lower()

    if pc == "动量与反转":
        if any(k in tb for k in ("w式", "理想反转", "m_high", "m_low", "切割反转")):
            return ("reversal_mean_reversion", "w_cut_reversal")
        if any(k in tb for k in ("极端收益", "暴涨", "暴跌", "err")):
            return ("reversal_mean_reversion", "extreme_return_reversal")
        if any(k in tb for k in ("隔夜", "日内反转", "早盘", "尾盘", "开盘", "apm")):
            return ("reversal_mean_reversion", "intraday_overnight_reversal")
        if any(k in tb for k in ("缺口", "gap")):
            return ("reversal_mean_reversion", "gap_reversion")
        if any(k in tb for k in ("溢出", "关联动量", "领先", "滞后", "spillover")):
            return ("momentum_trend", "lead_lag_spillover")
        if any(k in tb for k in ("振幅切割", "低振幅", "长端动量", "切割动量", "momlong", "波动切割")):
            return ("momentum_trend", "amplitude_vol_cut_momentum")
        if any(k in tb for k in ("突破", "均线", "rsrs", "趋势", "形态")):
            return ("momentum_trend", "breakout_technical")
        if any(k in tb for k in ("反转", "reversal", "rev", "超跌", "均值回归")):
            return ("reversal_mean_reversion", "short_term_reversal")
        if any(k in tb for k in ("ts_mom", "时序动量", "趋势动量")):
            return ("momentum_trend", "ts_momentum")
        return ("momentum_trend", "cs_momentum")

    if pc == "动量与趋势":
        if any(k in tb for k in ("突破", "均线", "rsrs", "形态")):
            return ("momentum_trend", "breakout_technical")
        if any(k in tb for k in ("振幅", "波动切割", "切割动量", "momlong")):
            return ("momentum_trend", "amplitude_vol_cut_momentum")
        if any(k in tb for k in ("截面", "横截面", "cs_mom")):
            return ("momentum_trend", "cs_momentum")
        return ("momentum_trend", "ts_momentum")

    if pc == "技术指标":
        if any(k in tb for k in ("缺口", "gap")):
            return ("reversal_mean_reversion", "gap_reversion")
        if any(k in tb for k in ("lstm", "deep", "dl", "cnn", "transformer", "gru", "神经网络")):
            return ("ml_composite_meta", "dl_sequence_embedding")
        if any(k in tb for k in ("遗传", "gp", "deap", "符号")):
            return ("ml_composite_meta", "gp_symbolic_alpha")
        return ("momentum_trend", "breakout_technical")

    if pc == "波动率与流动性":
        if any(k in tb for k in ("换手", "turnover", "amihud", "非流动", "流动性", "illiq", "成交额")):
            return ("liquidity_microstructure", "turnover_amihud_illiq")
        if any(k in tb for k in ("振幅", "ideal_amp", "理想振幅", "amplitude", "极差")):
            return ("volatility_higher_moments", "range_amplitude")
        if any(k in tb for k in ("偏度", "峰度", "跳跃", "jump", "skew", "kurt")):
            return ("volatility_higher_moments", "skewness_kurtosis_jump")
        if any(k in tb for k in ("隐波", "隐含波动", "vrp", "vix")):
            return ("volatility_higher_moments", "implied_vol_vrp_skew")
        return ("volatility_higher_moments", "realized_vol_idiosyncratic")

    if pc == "波动率与偏度":
        if any(k in tb for k in ("偏度", "峰度", "跳跃", "jump", "skew", "kurt")):
            return ("volatility_higher_moments", "skewness_kurtosis_jump")
        if any(k in tb for k in ("振幅", "极差")):
            return ("volatility_higher_moments", "range_amplitude")
        if any(k in tb for k in ("隐含", "vrp", "vix")):
            return ("volatility_higher_moments", "implied_vol_vrp_skew")
        return ("volatility_higher_moments", "realized_vol_idiosyncratic")

    if pc == "流动性":
        if any(k in tb for k in ("价差", "spread", "滑点", "冲击")):
            return ("liquidity_microstructure", "spread_impact_exec")
        if any(k in tb for k in ("盘口", "深度", "lob", "imbalance")):
            return ("liquidity_microstructure", "lob_imbalance_depth")
        return ("liquidity_microstructure", "turnover_amihud_illiq")

    if pc == "高频与微观结构":
        if any(k in tb for k in ("聪明钱", "smart", "s因子", "q因子")):
            return ("liquidity_microstructure", "smart_money_cutting")
        if any(k in tb for k in ("盘口", "委托簿", "lob", "depth", "挂单", "五档", "十档", "imbalance")):
            return ("liquidity_microstructure", "lob_imbalance_depth")
        if any(k in tb for k in ("价差", "spread", "滑点", "冲击", "modelprice", "执行")):
            return ("liquidity_microstructure", "spread_impact_exec")
        if any(k in tb for k in ("大单", "小单", "超大单", "中单", "资金流", "net_inflow")):
            return ("order_flow_positioning", "order_size_flow")
        if any(k in tb for k in ("lstm", "gru", "transformer", "himae", "phaseformer", "fsq", "plants", "深度学习")):
            return ("ml_composite_meta", "dl_sequence_embedding")
        if any(k in tb for k in ("遗传", "deap", "gp", "cogalpha")):
            return ("ml_composite_meta", "gp_symbolic_alpha")
        if any(k in tb for k in ("跳跃", "jump", "spectral", "basisfp", "偏度", "峰度")):
            return ("volatility_higher_moments", "skewness_kurtosis_jump")
        if any(k in tb for k in ("振幅", "ideal_amp", "理想振幅")):
            return ("volatility_higher_moments", "range_amplitude")
        if any(k in tb for k in ("apm", "隔夜", "反转")):
            return ("reversal_mean_reversion", "intraday_overnight_reversal")
        if any(k in tb for k in ("非流动", "amihud", "换手")):
            return ("liquidity_microstructure", "turnover_amihud_illiq")
        return ("liquidity_microstructure", "order_flow_ofi_trade")

    if pc == "估值与规模":
        if any(k in tb for k in ("股息", "红利", "dividend", "分红")):
            return ("valuation_carry_term", "dividend_yield")
        if any(k in tb for k in ("转债", "纯债", "转股溢价", "双低")):
            return ("valuation_carry_term", "cbond_premium_parity")
        if any(k in tb for k in ("市值", "规模", "size", "mkt_cap", "mcap")) and not any(k in tb for k in ("pb", "pe", "ep", "bp", "估值")):
            return ("macro_cross_asset", "style_risk_beta")
        return ("valuation_carry_term", "equity_valuation_ep_bp")

    if pc == "财务质量与成长":
        if any(k in tb for k in ("成长", "增速", "同比", "环比", "growth", "营收", "净利增")):
            return ("fundamental_quality_growth", "growth_acceleration")
        if any(k in tb for k in ("超预期", "sue", "pead", "业绩预告", "盈余")):
            return ("expectations_events", "earnings_surprise_pead")
        if any(k in tb for k in ("杠杆", "负债", "偿债", "资本开支", "投资", "capex")):
            return ("fundamental_quality_growth", "investment_leverage_solvency")
        return ("fundamental_quality_growth", "profitability_quality")

    if pc == "投资与杠杆":
        return ("fundamental_quality_growth", "investment_leverage_solvency")

    if pc == "行为金融":
        if any(k in tb for k in ("北向", "北上", "外资", "陆股通")):
            return ("order_flow_positioning", "northbound_foreign_flow")
        if any(k in tb for k in ("龙虎榜", "席位", "私募")):
            return ("expectations_events", "corporate_action_event")
        if any(k in tb for k in ("羊群", "herd", "注意力", "csad")):
            return ("behavioral_crowding", "herding_attention_noise")
        if any(k in tb for k in ("拥挤", "抱团", "泡沫", "茅指数", "lppl")):
            return ("behavioral_crowding", "crowding_bubble_risk")
        if any(k in tb for k in ("日历", "季节", "效应", "月初", "月末")):
            return ("behavioral_crowding", "calendar_seasonality")
        if any(k in tb for k in ("大单", "小单", "超大单", "资金流")):
            return ("order_flow_positioning", "order_size_flow")
        return ("behavioral_crowding", "disposition_cgo_salience")

    if pc == "股东与分析师":
        if any(k in tb for k in ("调研", "金股", "关注")):
            return ("expectations_events", "survey_goldstock_attention")
        if any(k in tb for k in ("sue", "超预期", "pead", "业绩预告", "盈余")):
            return ("expectations_events", "earnings_surprise_pead")
        if any(k in tb for k in ("回购", "增持", "减持", "并购", "定增", "股权激励", "分红")):
            return ("expectations_events", "corporate_action_event")
        if any(k in tb for k in ("持仓", "基金", "机构")):
            return ("order_flow_positioning", "fund_institution_holdings")
        return ("expectations_events", "analyst_revision_target")

    if pc == "另类与图谱网络":
        if any(k in tb for k in ("文本", "nlp", "bert", "llama", "llm", "情感", "情绪", "招聘", "年报")):
            return ("network_graph_alt", "nlp_text_sentiment")
        if any(k in tb for k in ("相似", "形态匹配", "k线", "smilarity", "similarity")):
            return ("network_graph_alt", "similarity_pattern")
        if any(k in tb for k in ("产业链", "供应链", "行业图")):
            return ("network_graph_alt", "supply_chain_industry_graph")
        return ("network_graph_alt", "holding_flow_network")

    if pc == "持仓与席位":
        if any(k in tb for k in ("北向", "北上", "外资")):
            return ("order_flow_positioning", "northbound_foreign_flow")
        if any(k in tb for k in ("两融", "融资", "融券")):
            return ("order_flow_positioning", "margin_lending_flow")
        if any(k in tb for k in ("基金", "公募", "机构持仓")):
            return ("order_flow_positioning", "fund_institution_holdings")
        return ("order_flow_positioning", "futures_oi_seat_holdings")

    if pc == "期限结构与展期":
        if any(k in tb for k in ("国债", "利率", "收益率曲线", "利差")):
            return ("valuation_carry_term", "rates_yield_curve_carry")
        return ("valuation_carry_term", "futures_roll_basis_carry")

    if pc == "基本面与库存":
        return ("fundamental_quality_growth", "commodity_inventory_profit")

    if pc == "价值与宏观Beta":
        if any(k in tb for k in ("商品", "上游", "周期", "黄金")):
            return ("macro_cross_asset", "commodity_equity_linkage")
        if any(k in tb for k in ("利率", "汇率", "货币", "流动性", "shibor", "国债")):
            return ("macro_cross_asset", "liquidity_rates_fx")
        if any(k in tb for k in ("style", "风格", "beta", "pb", "roe", "价值")):
            return ("macro_cross_asset", "style_risk_beta")
        return ("macro_cross_asset", "growth_inflation_credit")

    return ("ml_composite_meta", "multi_factor_combiner")


def parse_direction(val: Any) -> int:
    if isinstance(val, (int, float)):
        if val > 0:
            return 1
        if val < 0:
            return -1
        return 0
    s = str(val or "").strip().lower()
    if s in ("1", "+1", "positive", "pos", "long", "正向", "正"):
        return 1
    if s in ("-1", "negative", "neg", "short", "负向", "负"):
        return -1
    return 0


def horizon_days_to_bucket(days: Any) -> str:
    try:
        d = float(days)
    except Exception:
        return "unspecified"
    if d <= 0:
        return "unspecified"
    if d < 0.05:
        return "ultra_hft_sec"
    if d <= 1:
        return "intraday"
    if d <= 7:
        return "short_swing"
    if d <= 45:
        return "medium_swing"
    return "long_term"


def infer_freq_from_data_tiers(data_tiers: list[str], fallback: str = "daily") -> str:
    s = set(data_tiers)
    if "l3_tick_order_trade" in s:
        return "tick_l3"
    if "l2_orderbook_snapshot" in s:
        return "snapshot_500ms"
    if "price_intraday_1m" in s:
        return "intraday_1m"
    if "corporate_events_pit" in s:
        return "event_irregular"
    if "price_daily_ohlcv" in s or "order_flow_tiered" in s or "futures_oi_term_seats" in s:
        return "daily"
    if "fundamental_pit" in s:
        return "monthly_quarterly"
    return fallback


def infer_methodology(blob: str, is_dsl: bool = False) -> list[str]:
    bl = blob.lower()
    out: list[str] = []
    if is_dsl:
        out.append("closed_form_formula")
    if any(k in bl for k in ("强化学习", "sac", "ppo", "dqn", "reinforcement")):
        out.append("reinforcement_learning")
    if any(k in bl for k in ("transformer", "lstm", "gru", "tcn", "cnn", "himae", "gat", "深度学习", "神经网络", "自监督")):
        out.append("deep_learning")
    if any(k in bl for k in ("遗传算法", "遗传编程", "deap", "cogalpha", "agent", "智能体", "符号回归")):
        out.append("symbolic_gp_agent")
    if any(k in bl for k in ("xgboost", "lightgbm", "catboost", "gbdt", "随机森林", "决策树", "boosting")):
        out.append("tree_boosting")
    if any(k in bl for k in ("bert", "llama", "gpt", "llm", "nlp", "情感", "文本分析", "词典")):
        out.append("nlp_llm")
    if any(k in bl for k in ("关联网络", "图谱", "图网络", "共持网络", "供应链网络", "溢出网络")):
        out.append("graph_network")
    if any(k in bl for k in ("vmd", "hht", "fft", "小波", "频谱", "spectral", "希尔伯特", "滤波器")):
        out.append("signal_processing")
    if any(k in bl for k in ("优化", "风险平价", "erc", "cvar", "均值方差", "组合构建", "epo", "black-litterman")):
        out.append("convex_portfolio_opt")
    if any(k in bl for k in ("套利", "平价", "定价", "隐含波动率", "曲面", "贴水", "期权")):
        out.append("pricing_arbitrage")
    if any(k in bl for k in ("事件研究", "业绩预告", "公告", "调研", "定增", "并购", "回购", "缺口", "龙虎榜")):
        out.append("event_study")
    if any(k in bl for k in ("回归", "残差", "正交", "中性化", "ols", "相关系数", "rankcorr", "rankic", "统计")):
        out.append("statistical_econometric")
    if not out:
        out.append("cross_sectional_sorting")
    return dedup_preserve(out)


def classify_content_genre(title: str, legacy_category: str = "", source_type: str = "") -> tuple[str, bool]:
    t = (title or "").strip()
    is_overseas = bool(_OVERSEAS_RE.search(t))
    if source_type == "factor_calendar":
        return ("factor_compendium", False)
    if _TOOL_NEWS_RE.search(t):
        return ("tool_news_note", is_overseas)
    if _ROADSHOW_RE.search(t):
        return ("product_roadshow", is_overseas)
    if is_overseas:
        return ("overseas_digest", True)
    if _PERIODIC_RE.search(t):
        return ("periodic_monitor", False)
    if _OUTLOOK_RE.search(t):
        return ("macro_outlook", False)
    if legacy_category in ("宏观经济", "投资策略") and any(k in t for k in ("展望", "策略会", "春季", "秋季", "夏季", "冬季")):
        return ("macro_outlook", False)
    return ("deep_research", False)


def parse_markdown_frontmatter(path: Path) -> tuple[dict[str, Any], str]:
    raw = path.read_text(encoding="utf-8")
    if not raw.startswith("---\n"):
        raise ValueError(f"Missing YAML frontmatter: {path}")
    end = raw.find("\n---\n", 4)
    if end == -1:
        raise ValueError(f"Unclosed YAML frontmatter: {path}")
    fm = yaml.safe_load(raw[4:end])
    if not isinstance(fm, dict):
        raise ValueError(f"Frontmatter not dict: {path}")
    body = raw[end + 5:]
    return fm, body


def build_v2_frontmatter_for_curated(
    fm: dict[str, Any],
    ext_rids: list[str],
    mined_by_rid: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    """Upgrade a Tier-1 digest YAML frontmatter (v1 or already v2) to strict v2.0 9-axis."""
    doc_id = str(fm["doc_id"])
    title = str(fm.get("title") or "")
    report_date = str(fm.get("report_date") or fm.get("wechat_publish_date") or "")
    year = report_date[:4] if len(report_date) >= 4 else str(fm.get("year") or "")
    publish_date = str(fm.get("publish_date") or fm.get("wechat_publish_date") or report_date)

    # Check if already v2
    is_v2 = str(fm.get("schema_version") or "") == SCHEMA_VERSION

    raw_inst = str(fm.get("institution") or "").strip()
    raw_type = str(fm.get("institution_type") or "").strip()
    if is_v2 and raw_inst and raw_type in ("academic", "buy_side_quant", "independent_research"):
        inst, inst_type = raw_inst, raw_type
    else:
        inst, inst_type = normalize_institution(
            raw_broker=raw_inst,
            title=title,
            channel=str(fm.get("source_channel") or ""),
        )

    if is_v2:
        out = dict(fm)
        out["institution"] = inst
        out["institution_type"] = inst_type
        out["report_date"] = report_date
        out["year"] = year
        out["publish_date"] = publish_date
        out["external_report_ids"] = dedup_preserve(list(out.get("external_report_ids") or []) + ext_rids)
        return out

    # v1 -> v2 deterministic upgrade
    raw_primary = [V1_ASSET_TO_V2.get(a, "multi_asset") for a in (fm.get("primary_assets") or ["equity_ashare"])]
    primary_assets = dedup_preserve([a for a in raw_primary if a in ASSETS]) or ["equity"]

    raw_app = [V1_ASSET_TO_V2.get(a, "multi_asset") for a in (fm.get("applicable_assets") or primary_assets)]
    applicable_assets = dedup_preserve(primary_assets + [a for a in raw_app if a in ASSETS])

    # Market region
    if "港股" in title:
        market_region = "hk_connect"
    elif "美股" in title or "全球" in title:
        market_region = "us_global"
    else:
        market_region = "cn_onshore"

    # Migration matrix across all 7 desks
    v1_mm = fm.get("migration_matrix") or {}
    mm: dict[str, str] = {d: "unassessed" for d in MIGRATION_DESKS}
    for k_v1, k_v2 in V1_DESK_TO_V2.items():
        if k_v1 in v1_mm:
            verdict = str(v1_mm[k_v1])
            if k_v2 == "cn_equity" and "equity" in primary_assets and verdict == "direct":
                mm[k_v2] = "native"
            elif k_v2 in primary_assets and verdict == "direct":
                mm[k_v2] = "native"
            elif verdict in ("direct", "approx_500ms", "adapt_needed", "blocked_l3", "not_applicable"):
                mm[k_v2] = verdict
    for pa in primary_assets:
        desk = "cn_equity" if pa == "equity" else (pa if pa in MIGRATION_DESKS else None)
        if desk:
            mm[desk] = "native"

    # Research domain
    doc_type_map = {
        "ml_dl_framework": "ai_ml_infrastructure",
        "factor_alpha": "alpha_factor",
        "survey_review": "market_survey",
        "strategy_system": "sector_style_rotation" if any(k in title for k in ("轮动", "行业", "消费", "配置")) else "alpha_factor",
        "microstructure_exec": "microstructure_execution",
        "portfolio_risk": "portfolio_risk",
        "timing_macro": "timing_regime",
        "event_driven": "event_driven",
    }
    research_domain = doc_type_map.get(str(fm.get("doc_type") or ""), "alpha_factor")

    # Strategy tracks
    tracks: list[str] = []
    for rid in ext_rids:
        mc = mined_by_rid.get(rid)
        if mc:
            for aid in (mc.get("matched_archetypes") or [mc.get("primary_archetype")]):
                if aid in LEGACY_ARCHETYPE_TO_TRACK:
                    tracks.append(LEGACY_ARCHETYPE_TO_TRACK[aid][0])
    blob = f"{title} {fm.get('series') or ''} {fm.get('abstract') or ''}"
    if any(k in blob for k in ("深度学习", "AI赋能", "LSTM", "Transformer", "GRU", "TCN", "遗传算法", "AI智能体", "CogAlpha")):
        tracks.append("dl_rl_gp_mining")
    if any(k in blob for k in ("可转债", "转债")):
        if "择时" in blob:
            tracks.append("cbond_clause_pricing")
        else:
            tracks.append("cbond_multifactor_doublelow")
    if "行业配置" in blob or "行业轮动" in blob or "大消费" in blob:
        tracks.append("industry_rotation")
    if "风格轮动" in blob:
        tracks.append("microcap_style")
    if "宏观择时" in blob:
        tracks.append("macro_cycle_clock")
    if "上游周期" in blob:
        tracks.append("macro_cycle_clock")
    if "金股" in blob:
        tracks.append("broker_gold_stocks")
    if "机构调研" in blob:
        tracks.append("institutional_survey")
    if "龙虎榜" in blob:
        tracks.append("dragon_tiger_seats")
    if "盈利预期" in blob or "业绩超预期" in blob or "目标价" in blob or "分析师" in blob:
        tracks.append("earnings_pead_analyst")
    if "做市" in blob or "高频收益" in blob:
        tracks.append("hft_market_making_lob")
    if "关联网络" in blob or "北向关联" in blob:
        tracks.append("graph_network_spillover")
    if "茅指数" in blob or "抱团" in blob or "知情交易" in blob:
        tracks.append("crowding_sentiment_timing")
    if "文本" in blob or "情感" in blob or "Llama" in blob or "Bert" in blob:
        tracks.append("nlp_filings_sentiment")
    if "指增" in blob or "跑赢沪深300" in blob or "超越创成长" in blob:
        tracks.append("index_enhancement")
    if "价值Plus" in blob or "估值因子" in blob or "景气度" in blob:
        tracks.append("quant_fundamental")
    if "缺口" in blob or "动量因子" in blob:
        tracks.append("technical_morphology")
    if "futures_commodity" in primary_assets and "做市" not in blob:
        tracks.append("cta_trend_momentum")
    if not tracks:
        tracks.append("cs_multifactor")
    tracks = dedup_preserve(tracks)

    # Economic L1/L2 from v1 economic_categories + text
    l1_list: list[str] = []
    l2_list: list[str] = []
    for ec in (fm.get("economic_categories") or []):
        l1, l2 = map_factor_econ(str(ec), "", blob)
        l1_list.append(l1)
        l2_list.append(l2)
    if not l1_list:
        l1_list.append("ml_composite_meta")
        l2_list.append("multi_factor_combiner")
    economic_l1 = dedup_preserve(l1_list)
    economic_l2 = dedup_preserve(l2_list)

    # Temporal
    freq_map = {
        "weekly_monthly": "weekly",
    }
    raw_freq = str(fm.get("input_freq") or "daily")
    input_freq = freq_map.get(raw_freq, raw_freq)
    if input_freq not in (
        "tick_l3", "snapshot_500ms", "snapshot_3s", "intraday_1m",
        "intraday_multi_min", "daily", "weekly", "monthly_quarterly",
        "event_irregular", "unspecified",
    ):
        input_freq = "daily"
    holding_horizon = str(fm.get("holding_horizon") or "medium_swing")

    # Data tiers
    data_tiers = dedup_preserve([V1_DATA_TIER_TO_V2.get(t, "") for t in (fm.get("data_tiers") or []) if V1_DATA_TIER_TO_V2.get(t, "") in DATA_TIERS])
    if "convertible_bond" in primary_assets:
        data_tiers = dedup_preserve(data_tiers + ["cbond_terms_quotes"])
    if any(k in blob for k in ("分析师", "预期调整", "目标价", "盈利预期", "业绩超预期")):
        data_tiers = dedup_preserve(data_tiers + ["analyst_consensus"])
    if any(k in blob for k in ("北向", "北上", "基金持仓", "机构持仓")):
        data_tiers = dedup_preserve(data_tiers + ["holdings_flow_inst"])
    if not data_tiers:
        data_tiers = ["price_daily_ohlcv"]

    # Reproducibility
    repro_map = {
        "ready_local": "ready_formula",
        "needs_feature_eng": "needs_feature_eng",
        "blocked_missing_data": "needs_alt_or_external_data",
        "conceptual_only": "conceptual_only",
    }
    reproducibility = repro_map.get(str(fm.get("reproducibility") or ""), "needs_feature_eng")

    content_genre, is_overseas = classify_content_genre(title, "", str(fm.get("source_type") or ""))
    # Keep curated factor/alpha reports as deep_research unless clearly periodic/outlook
    if content_genre == "periodic_monitor" and any(k in title for k in ("大幅反弹", "回暖")):
        content_genre = "periodic_monitor"

    out = {
        "schema_version": SCHEMA_VERSION,
        "doc_id": doc_id,
        "title": title,
        "source_type": str(fm.get("source_type") or "wechat_mp"),
        "institution": inst,
        "institution_type": inst_type,
        "source_channel": str(fm.get("source_channel") or ""),
        "series": str(fm.get("series") or ""),
        "authors": list(fm.get("authors") or []),
        "report_date": report_date,
        "year": year,
        "publish_date": publish_date,
        "content_genre": content_genre,
        "curation_tier": "tier1_chart_verified",
        "is_overseas_translation": is_overseas,
        "market_region": market_region,
        "primary_assets": primary_assets,
        "applicable_assets": applicable_assets,
        "migration_matrix": mm,
        "research_domain": research_domain,
        "strategy_tracks": tracks,
        "economic_l1": economic_l1,
        "economic_l2": economic_l2,
        "input_freq": input_freq,
        "holding_horizon": holding_horizon,
        "data_tiers": data_tiers,
        "reproducibility": reproducibility,
        "methodology": infer_methodology(blob),
        "kb_status": "tier1_verified",
        "external_report_ids": dedup_preserve(ext_rids),
        "canonical_key": str(fm.get("canonical_key") or ""),
        "source_url": str(fm.get("source_url") or ""),
        "original_pdf_hint": str(fm.get("original_pdf_hint") or ""),
        "digest_rel_path": str(fm.get("digest_rel_path") or ""),
        "abstract": str(fm.get("abstract") or ""),
    }
    return out


def classify_historical_report(
    cat_row: dict[str, Any] | None,
    mined_row: dict[str, Any] | None,
    has_extracted_factors: bool,
) -> dict[str, Any]:
    """Classify one historical broker archive report into v2.0 9-axis MECE schema."""
    base = cat_row or {}
    mc = mined_row or {}
    rid = str(base.get("report_id") or mc.get("report_id") or "")
    title = str(base.get("title") or mc.get("title") or "").strip()
    raw_broker = str(base.get("broker") or mc.get("broker") or "").strip()
    legacy_category = str(base.get("category") or mc.get("category") or "").strip()
    abstract = str(base.get("abstract") or mc.get("thesis") or "").strip()
    thesis = str(mc.get("thesis") or "").strip()
    metrics_snippet = str(mc.get("metrics_snippet") or "").strip()
    backtest_window = str(mc.get("backtest_window") or "").strip()
    data_used = str(mc.get("data_used") or "").strip()
    publish_date = str(base.get("publish_date") or mc.get("publish_date") or "").strip()
    year = str(base.get("year") or mc.get("year") or (publish_date[:4] if len(publish_date) >= 4 else "")).strip()
    pages = int(base.get("pages") or mc.get("pages") or 0)
    chars = int(base.get("chars") or 0)

    inst, inst_type = normalize_institution(raw_broker=raw_broker, title=title, abstract=abstract)
    content_genre, is_overseas = classify_content_genre(title, legacy_category, "broker_archive")
    if mc.get("is_overseas_translation"):
        is_overseas = True
        if content_genre == "deep_research":
            content_genre = "overseas_digest"

    curation_tier = (
        "tier2_structured_mined"
        if (mined_row is not None or has_extracted_factors)
        else "tier3_catalog_abstract"
    )
    kb_status = "tier2_mined" if curation_tier == "tier2_structured_mined" else "tier3_indexed"

    blob = f"{title} {legacy_category} {abstract} {thesis} {data_used}"
    bl = blob.lower()

    # Strategy tracks & domain from mined archetypes first
    matched_archs = list(mc.get("matched_archetypes") or [])
    primary_arch = str(mc.get("primary_archetype") or "")
    if primary_arch and primary_arch not in matched_archs:
        matched_archs.insert(0, primary_arch)

    tracks: list[str] = []
    domains: list[str] = []
    for aid in matched_archs:
        if aid in LEGACY_ARCHETYPE_TO_TRACK:
            tr, dom = LEGACY_ARCHETYPE_TO_TRACK[aid]
            tracks.append(tr)
            domains.append(dom)

    # Market region
    if any(k in title for k in ("港股", "恒生", "港股通")):
        market_region = "hk_connect"
    elif any(k in title for k in ("美股", "标普", "纳斯达克", "海外", "全球")):
        market_region = "us_global"
    elif any(k in title for k in ("加密", "比特币", "BTC", "ETH")):
        market_region = "crypto_global"
    elif any(k in title for k in ("跨境", "AH溢价", "中日", "QDII")):
        market_region = "cross_border"
    else:
        market_region = "cn_onshore"

    # Primary assets (pure instruments!)
    primary_assets: list[str] = []
    if any(k in title for k in ("可转债", "转债")):
        primary_assets.append("convertible_bond")
    if any(k in title for k in ("期权", "波动率风险溢价", "VRP", "隐含波动率", "雪球")):
        if any(k in title for k in ("商品期权", "豆粕期权", "白糖期权", "黄金期权")):
            primary_assets.append("options_commodity")
        else:
            primary_assets.append("options_equity")
    if any(k in title for k in ("国债期货", "利率债", "收益率曲线", "长端利率", "债券市场", "债市", "中债", "信用债")):
        if "信用债" in title or "城投" in title or "违约" in title:
            primary_assets.append("credit_bond")
        elif "国债期货" in title:
            primary_assets.append("futures_treasury")
        else:
            primary_assets.append("rates_bond")
    if any(k in title for k in ("股指期货", "基差", "贴水", "IF", "IC", "IM", "IH")):
        if any(k in title for k in ("股指期货", "基差", "贴水", "套保")):
            primary_assets.append("futures_index")
    if legacy_category == "期货研究" or inst_type == "futures_institute" or any(k in title for k in ("商品期货", "CTA", "商品策略", "期限结构", "仓单", "库存")):
        if not any(a in primary_assets for a in ("futures_index", "futures_treasury")):
            primary_assets.append("futures_commodity")
    if any(k in title for k in ("ETF", "LOF", "REITs")):
        primary_assets.append("etf_lof")
    if any(k in title for k in ("FOF", "固收+", "公募基金", "私募基金", "选基", "基金研究", "基金经理")):
        primary_assets.append("fund_public_private")
    if any(k in title for k in ("大类资产", "资产配置", "全天候", "风险平价", "美林时钟")):
        primary_assets.append("multi_asset")
    if any(k in title for k in ("外汇", "汇率", "美元", "人民币", "比特币", "加密货币")):
        if not primary_assets:
            primary_assets.append("fx_crypto")
    if not primary_assets:
        # Fallback to legacy asset tags cleanly
        l_assets = set(base.get("asset_tags") or [])
        if "options_deriv" in l_assets:
            primary_assets.append("options_equity")
        elif "multi_asset" in l_assets and legacy_category in ("宏观经济", "投资策略"):
            primary_assets.append("multi_asset")
        elif "futures_cta" in l_assets and legacy_category == "期货研究":
            primary_assets.append("futures_commodity")
        elif "treasury_bond" in l_assets and legacy_category == "宏观经济":
            primary_assets.append("rates_bond")
        elif "etf" in l_assets and legacy_category == "基金研究":
            primary_assets.append("etf_lof")
        else:
            primary_assets.append("equity")
    primary_assets = dedup_preserve(primary_assets)

    # Applicable assets (conservative: primary + any explicitly tagged cross-asset instruments)
    app_assets = list(primary_assets)
    for t in (base.get("asset_tags") or []):
        v2a = V1_ASSET_TO_V2.get(t)
        if v2a and v2a in ASSETS and v2a not in ("futures_commodity", "futures_index", "futures_treasury"):
            pass
    # Keep applicable_assets strictly honest for uncurated records
    applicable_assets = dedup_preserve(app_assets)

    # Migration matrix: mark native ONLY on primary asset desks, unassessed elsewhere
    mm: dict[str, str] = {d: "unassessed" for d in MIGRATION_DESKS}
    for pa in primary_assets:
        if pa == "equity":
            mm["cn_equity"] = "native"
        elif pa in ("options_equity", "options_commodity"):
            mm["options"] = "native"
        elif pa in MIGRATION_DESKS:
            mm[pa] = "native"

    # Research domain
    if domains:
        research_domain = domains[0]
    elif content_genre in ("periodic_monitor", "macro_outlook", "tool_news_note"):
        research_domain = "market_survey"
    elif any(k in title for k in ("择时", "拥挤", "情绪", "时钟", "拐点")):
        research_domain = "timing_regime"
    elif any(k in title for k in ("行业轮动", "风格轮动", "板块", "ETF轮动")):
        research_domain = "sector_style_rotation"
    elif any(k in title for k in ("资产配置", "全天候", "风险平价", "FOF", "固收+")):
        research_domain = "asset_allocation_fof"
    elif any(k in title for k in ("期权", "套利", "基差", "贴水", "可转债")):
        research_domain = "derivatives_arb"
    elif any(k in title for k in ("事件", "业绩预告", "定增", "并购", "回购", "解禁", "龙虎榜")):
        research_domain = "event_driven"
    elif any(k in title for k in ("高频", "逐笔", "盘口", "订单簿", "执行", "冲击成本", "微结构", "做市")):
        research_domain = "microstructure_execution"
    elif any(k in title for k in ("深度学习", "机器学习", "强化学习", "神经网络", "LLM", "大模型", "NLP")):
        research_domain = "ai_ml_infrastructure"
    elif any(k in title for k in ("组合优化", "风控", "回撤", "风险模型", "Barra")):
        research_domain = "portfolio_risk"
    else:
        research_domain = "alpha_factor"

    # Economic L1/L2 heuristic from text
    l1_list: list[str] = []
    l2_list: list[str] = []
    kw_rules = [
        (("深度学习", "lstm", "transformer", "gru", "神经网络", "自监督"), ("ml_composite_meta", "dl_sequence_embedding")),
        (("遗传", "gp", "符号回归", "智能体", "agent"), ("ml_composite_meta", "gp_symbolic_alpha")),
        (("强化学习", "ppo", "sac"), ("ml_composite_meta", "rl_dynamic_weighting")),
        (("聪明钱",), ("liquidity_microstructure", "smart_money_cutting")),
        (("盘口", "订单簿", "lob", "委托簿", "逐笔"), ("liquidity_microstructure", "lob_imbalance_depth")),
        (("高频", "微观结构", "主动买", "ofi"), ("liquidity_microstructure", "order_flow_ofi_trade")),
        (("流动性", "换手率", "amihud", "非流动性"), ("liquidity_microstructure", "turnover_amihud_illiq")),
        (("大单", "小单", "资金流"), ("order_flow_positioning", "order_size_flow")),
        (("北向", "北上", "陆股通", "外资"), ("order_flow_positioning", "northbound_foreign_flow")),
        (("两融", "融资", "融券"), ("order_flow_positioning", "margin_lending_flow")),
        (("持仓", "席位", "会员持仓"), ("order_flow_positioning", "futures_oi_seat_holdings")),
        (("基金持仓", "公募重仓", "机构持仓"), ("order_flow_positioning", "fund_institution_holdings")),
        (("期限结构", "展期", "基差", "贴水", "carry"), ("valuation_carry_term", "futures_roll_basis_carry")),
        (("收益率曲线", "久期", "利差", "利率"), ("valuation_carry_term", "rates_yield_curve_carry")),
        (("双低", "转股溢价", "纯债溢价", "可转债"), ("valuation_carry_term", "cbond_premium_parity")),
        (("股息", "红利", "高股息"), ("valuation_carry_term", "dividend_yield")),
        (("估值", "pe", "pb", "ep", "bp"), ("valuation_carry_term", "equity_valuation_ep_bp")),
        (("库存", "仓单", "产业链利润"), ("fundamental_quality_growth", "commodity_inventory_profit")),
        (("成长", "增速", "盈利能力", "roe", "质量"), ("fundamental_quality_growth", "profitability_quality")),
        (("目标价", "一致预期", "分析师", "盈利预测"), ("expectations_events", "analyst_revision_target")),
        (("超预期", "pead", "sue", "业绩预告"), ("expectations_events", "earnings_surprise_pead")),
        (("并购", "定增", "回购", "股权激励", "减持", "龙虎榜"), ("expectations_events", "corporate_action_event")),
        (("调研", "金股"), ("expectations_events", "survey_goldstock_attention")),
        (("羊群", "注意力"), ("behavioral_crowding", "herding_attention_noise")),
        (("拥挤", "抱团", "情绪", "泡沫"), ("behavioral_crowding", "crowding_bubble_risk")),
        (("日历", "季节"), ("behavioral_crowding", "calendar_seasonality")),
        (("图谱", "关联网络", "溢出", "供应链"), ("network_graph_alt", "supply_chain_industry_graph")),
        (("文本", "nlp", "bert", "llm", "大模型", "舆情", "情感"), ("network_graph_alt", "nlp_text_sentiment")),
        (("隐含波动率", "vrp", "偏度", "vix"), ("volatility_higher_moments", "implied_vol_vrp_skew")),
        (("跳跃", "偏度", "峰度", "高阶矩"), ("volatility_higher_moments", "skewness_kurtosis_jump")),
        (("波动率", "振幅", "低波"), ("volatility_higher_moments", "realized_vol_idiosyncratic")),
        (("反转", "均值回归", "超跌"), ("reversal_mean_reversion", "short_term_reversal")),
        (("动量", "趋势", "cta", "突破", "rsrs"), ("momentum_trend", "ts_momentum" if "futures_commodity" in primary_assets else "cs_momentum")),
        (("宏观", "周期", "通胀", "信用", "美林时钟", "全天候", "风险平价"), ("macro_cross_asset", "growth_inflation_credit")),
        (("风格", "微盘", "市值", "barra"), ("macro_cross_asset", "style_risk_beta")),
    ]
    for kws, (l1, l2) in kw_rules:
        if any(k in bl for k in kws):
            l1_list.append(l1)
            l2_list.append(l2)
            if len(l1_list) >= 3:
                break
    if not l1_list:
        if "rates_bond" in primary_assets or "futures_treasury" in primary_assets:
            l1_list, l2_list = ["macro_cross_asset"], ["liquidity_rates_fx"]
        elif "fund_public_private" in primary_assets:
            l1_list, l2_list = ["ml_composite_meta"], ["multi_factor_combiner"]
        else:
            l1_list, l2_list = ["ml_composite_meta"], ["multi_factor_combiner"]
    economic_l1 = dedup_preserve(l1_list)
    economic_l2 = dedup_preserve(l2_list)

    # Data tiers
    d_tiers: list[str] = []
    if any(k in bl for k in ("逐笔", "l3", "mbo")):
        d_tiers.append("l3_tick_order_trade")
    if any(k in bl for k in ("五档", "十档", "盘口", "订单簿", "l2", "level2", "快照")):
        d_tiers.append("l2_orderbook_snapshot")
    if any(k in bl for k in ("分钟", "intraday", "高频", "日内")):
        d_tiers.append("price_intraday_1m")
    if any(k in bl for k in ("大单", "小单", "资金流")):
        d_tiers.append("order_flow_tiered")
    if any(k in bl for k in ("财报", "基本面", "roe", "估值", "pe", "pb", "营收", "利润")):
        d_tiers.append("fundamental_pit")
    if any(k in bl for k in ("分析师", "一致预期", "目标价", "盈利预测")):
        d_tiers.append("analyst_consensus")
    if any(k in bl for k in ("北向", "北上", "机构持仓", "公募重仓", "基金持仓")):
        d_tiers.append("holdings_flow_inst")
    if any(k in bl for k in ("事件", "公告", "并购", "定增", "回购", "龙虎榜", "调研", "金股")):
        d_tiers.append("corporate_events_pit")
    if any(k in bl for k in ("持仓", "席位", "期限结构", "展期", "基差")) and any(a.startswith("futures") for a in primary_assets):
        d_tiers.append("futures_oi_term_seats")
    if any(k in bl for k in ("库存", "仓单", "现货", "产业链利润")):
        d_tiers.append("futures_spot_inventory")
    if any(k in bl for k in ("宏观", "利率", "通胀", "社融", "pmi", "美债", "收益率")):
        d_tiers.append("rates_macro_indicators")
    if "convertible_bond" in primary_assets:
        d_tiers.append("cbond_terms_quotes")
    if any(a.startswith("options") for a in primary_assets):
        d_tiers.append("options_iv_greeks")
    if any(a in ("etf_lof", "fund_public_private") for a in primary_assets):
        d_tiers.append("etf_iopv_pcf_fund_nav")
    if any(k in bl for k in ("nlp", "文本", "bert", "llm", "图谱", "网络")):
        d_tiers.append("alt_text_nlp_graph")
    if not d_tiers:
        d_tiers.append("price_daily_ohlcv")
    data_tiers = dedup_preserve(d_tiers)

    # Temporal
    if "l3_tick_order_trade" in data_tiers:
        input_freq = "tick_l3"
    elif "l2_orderbook_snapshot" in data_tiers:
        input_freq = "snapshot_500ms"
    elif "price_intraday_1m" in data_tiers:
        input_freq = "intraday_1m"
    elif any(k in title for k in ("事件", "公告", "定增", "并购", "回购", "解禁", "龙虎榜")):
        input_freq = "event_irregular"
    elif any(k in title for k in ("周频", "周度", "周报")):
        input_freq = "weekly"
    elif any(k in title for k in ("月度", "月频", "季报", "宏观", "景气", "年度")):
        input_freq = "monthly_quarterly"
    elif content_genre == "deep_research":
        input_freq = "daily"
    else:
        input_freq = "unspecified"

    if input_freq == "tick_l3":
        holding_horizon = "intraday"
    elif input_freq == "intraday_1m":
        holding_horizon = "short_swing"
    elif any(k in bl for k in ("长期", "年度", "全天候", "红利", "fof", "资产配置")):
        holding_horizon = "long_term"
    elif content_genre == "deep_research":
        holding_horizon = "medium_swing"
    else:
        holding_horizon = "unspecified"

    return {
        "schema_version": SCHEMA_VERSION,
        "doc_id": f"rpt_{rid}",
        "title": title,
        "source_type": "broker_archive",
        "institution": inst,
        "institution_type": inst_type,
        "source_channel": "",
        "series": "",
        "authors": [],
        "report_date": publish_date or year,
        "year": year,
        "publish_date": publish_date,
        "content_genre": content_genre,
        "curation_tier": curation_tier,
        "is_overseas_translation": is_overseas,
        "market_region": market_region,
        "primary_assets": primary_assets,
        "applicable_assets": applicable_assets,
        "migration_matrix": mm,
        "research_domain": research_domain,
        "strategy_tracks": dedup_preserve(tracks),
        "economic_l1": economic_l1,
        "economic_l2": economic_l2,
        "input_freq": input_freq,
        "holding_horizon": holding_horizon,
        "data_tiers": data_tiers,
        "reproducibility": "unassessed" if not has_extracted_factors else "needs_feature_eng",
        "methodology": infer_methodology(blob),
        "kb_status": kb_status,
        "external_report_ids": [rid],
        "canonical_key": f"rpt:{rid}",
        "source_url": "",
        "original_pdf_hint": "",
        "digest_rel_path": "",
        "abstract": abstract,
        # Optional provenance fields (preserved losslessly)
        "thesis": thesis,
        "metrics_snippet": metrics_snippet,
        "backtest_window": backtest_window,
        "data_used": data_used,
        "pages": pages,
        "chars": chars,
        "legacy_category": legacy_category,
        "legacy_archetype_id": primary_arch,
        "has_legacy_curated_synthesis": bool(base.get("has_curated") or mc.get("has_curated")),
    }


def make_compendium_report() -> dict[str, Any]:
    mm = {d: "unassessed" for d in MIGRATION_DESKS}
    mm["cn_equity"] = "native"
    mm["futures_commodity"] = "native"
    return {
        "schema_version": SCHEMA_VERSION,
        "doc_id": COMPENDIUM_DOC_ID,
        "title": "因子日历（2023–2026）全量 913 张审计因子合集",
        "source_type": "factor_calendar",
        "institution": "开源证券/市场公开发表汇总",
        "institution_type": "sellside_broker",
        "source_channel": "",
        "series": "因子日历（2023–2026）",
        "authors": [],
        "report_date": "2026-12-09",
        "year": "2026",
        "publish_date": "2026-12-09",
        "content_genre": "factor_compendium",
        "curation_tier": "tier2_structured_mined",
        "is_overseas_translation": False,
        "market_region": "cn_onshore",
        "primary_assets": ["equity", "futures_commodity"],
        "applicable_assets": ["equity", "futures_commodity", "futures_index", "futures_treasury"],
        "migration_matrix": mm,
        "research_domain": "alpha_factor",
        "strategy_tracks": ["cs_multifactor", "cta_trend_momentum", "cta_term_structure_carry", "cta_seat_oi_flow"],
        "economic_l1": list(ECONOMIC_L1),
        "economic_l2": [],
        "input_freq": "daily",
        "holding_horizon": "multi_horizon",
        "data_tiers": [
            "price_daily_ohlcv", "price_intraday_1m", "l2_orderbook_snapshot",
            "order_flow_tiered", "fundamental_pit", "analyst_consensus",
            "holdings_flow_inst", "futures_oi_term_seats", "futures_spot_inventory",
            "alt_text_nlp_graph",
        ],
        "reproducibility": "ready_formula",
        "methodology": ["closed_form_formula", "cross_sectional_sorting", "time_series_signal"],
        "kb_status": "tier2_mined",
        "external_report_ids": ["factor_calendar_915"],
        "canonical_key": "compendium:factor_calendar_2023_2026",
        "source_url": "",
        "original_pdf_hint": "",
        "digest_rel_path": "",
        "abstract": "汇总 2023–2026 年《因子日历》经审计的 913 个量化因子（已剔除 2 个分隔页），涵盖 844 个股票因子及 69 个商品/股指期货原生因子，附完整 LaTeX 公式、DSL 表达式、数据需求与历史/正交实证状态。",
    }


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows),
        encoding="utf-8",
    )


def write_jsonl_gz(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")


API_VERSION = "2.1"
DESK_OVERRIDES_PATH = CATALOG_DIR / "factor_desk_overrides.jsonl"


def _sha256_lines(rows: list[str]) -> str:
    h = hashlib.sha256()
    for ln in sorted(rows):
        h.update(ln.encode("utf-8"))
        h.update(b"\n")
    return h.hexdigest()[:16]


def _get_git_commit() -> str:
    try:
        out = subprocess.check_output(
            ["git", "-C", str(KB_ROOT), "rev-parse", "--short=12", "HEAD"],
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
        return out or "unknown"
    except Exception:
        return "unknown"


def _load_desk_overrides(path: Path = DESK_OVERRIDES_PATH) -> list[dict[str, Any]]:
    if not path.is_file():
        return []
    out: list[dict[str, Any]] = []
    for ln in path.read_text(encoding="utf-8").splitlines():
        s = ln.strip()
        if not s or s.startswith("#"):
            continue
        out.append(json.loads(s))
    return out


def _build_factor_desk_rows(
    factors: list[dict[str, Any]],
    overrides: list[dict[str, Any]],
) -> list[tuple[str, str, str, str, str, str]]:
    """Derive isolated per-desk empirical status rows without cross-market contamination."""
    by_key: dict[tuple[str, str], tuple[str, str, str, str, str, str]] = {}

    for f in factors:
        fid = str(f["factor_id"])
        emp = str(f.get("empirical_status") or "broker_reported")
        sc = str(f.get("source_collection") or "")
        all_assets = set(f.get("primary_assets") or []) | set(f.get("applicable_assets") or [])
        data_tiers = set(f.get("data_tiers") or [])

        # 1) cn_equity preserves existing Ashare_LFT / Factor Calendar verdicts verbatim
        has_ashare_oos = bool((f.get("empirical_metrics") or {}).get("ashare_lft_oos_20261220"))
        cn_src = "ashare_lft" if (has_ashare_oos or (sc == "factor_calendar" and emp != "broker_reported")) else sc
        cn_metrics = json.dumps(
            (f.get("empirical_metrics") or {}).get("ashare_lft_oos_20261220") or {},
            ensure_ascii=False,
        )
        by_key[(fid, "cn_equity")] = (fid, "cn_equity", emp, cn_src, "", cn_metrics)

        # 2) Futures desks start neutrally at broker_reported (never inherit A-share blocked_data)
        for fut_desk in ("futures_commodity", "futures_index", "futures_treasury"):
            if fut_desk in all_assets:
                by_key[(fid, fut_desk)] = (fid, fut_desk, "broker_reported", sc, "", "{}")

        # 3) HFT maker desk: factors requiring L2/L3 orderbook or tick data
        if data_tiers & {"l2_orderbook_snapshot", "l3_tick_order_trade"}:
            by_key[(fid, "hft_maker")] = (fid, "hft_maker", "broker_reported", sc, "", "{}")

        # 4) Other trading desks
        if "etf_lof" in all_assets:
            by_key[(fid, "etf_lof")] = (fid, "etf_lof", "broker_reported", sc, "", "{}")
        if "convertible_bond" in all_assets:
            by_key[(fid, "convertible_bond")] = (fid, "convertible_bond", "broker_reported", sc, "", "{}")
        if all_assets & {"options_equity", "options_commodity"}:
            by_key[(fid, "options")] = (fid, "options", "broker_reported", sc, "", "{}")

    # Apply explicit tracked overrides (INSERT OR REPLACE semantics)
    valid_fids = {str(f["factor_id"]) for f in factors}
    for ov in overrides:
        fid = str(ov.get("factor_id") or "").strip()
        desk = str(ov.get("desk") or "").strip()
        if not fid or not desk or fid not in valid_fids:
            continue
        emp = str(ov.get("empirical_status") or "broker_reported")
        src = str(ov.get("source_project") or "")
        upd = str(ov.get("updated_at") or "")
        metrics = ov.get("metrics") or {}
        metrics_json = json.dumps(metrics, ensure_ascii=False) if not isinstance(metrics, str) else metrics
        by_key[(fid, desk)] = (fid, desk, emp, src, upd, metrics_json)

    return [by_key[k] for k in sorted(by_key.keys())]


def _load_asset_dossiers(dossiers_dir: Path = ASSET_DOSSIERS_DIR) -> list[dict[str, Any]]:
    """Deterministically load all structured asset dossiers under asset_dossiers/*.md."""
    if not dossiers_dir.is_dir():
        return []
    out: list[dict[str, Any]] = []
    for p in sorted(dossiers_dir.glob("*.md")):
        fm, body = parse_dossier_markdown(p)
        rec = dict(fm)
        rec["dossier_rel_path"] = str(p.relative_to(KB_ROOT))
        rec["_body_md"] = body
        out.append(rec)
    out.sort(key=lambda d: str(d.get("asset_id") or d.get("dossier_id") or ""))
    return out


def build_sqlite(
    reports: list[dict[str, Any]],
    aliases: list[tuple[str, str, str]],
    factors: list[dict[str, Any]],
    archetypes: list[dict[str, Any]],
    syntheses: list[dict[str, Any]],
    db_path: Path,
    asset_dossiers: list[dict[str, Any]] | None = None,
) -> None:
    asset_dossiers = list(asset_dossiers or [])
    tmp_path = db_path.with_suffix(".sqlite.tmp")
    if tmp_path.exists():
        tmp_path.unlink()
    conn = sqlite3.connect(str(tmp_path))
    try:
        conn.execute("PRAGMA journal_mode=OFF;")
        conn.execute("PRAGMA synchronous=OFF;")
        conn.executescript(
            """
            CREATE TABLE meta (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            );

            CREATE TABLE reports (
                doc_id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                source_type TEXT NOT NULL,
                institution TEXT NOT NULL,
                institution_type TEXT NOT NULL,
                report_date TEXT,
                year TEXT,
                content_genre TEXT NOT NULL,
                curation_tier TEXT NOT NULL,
                is_overseas_translation INTEGER NOT NULL,
                market_region TEXT NOT NULL,
                primary_assets TEXT NOT NULL,
                applicable_assets TEXT NOT NULL,
                migration_matrix TEXT NOT NULL,
                research_domain TEXT NOT NULL,
                strategy_tracks TEXT NOT NULL,
                economic_l1 TEXT NOT NULL,
                economic_l2 TEXT NOT NULL,
                input_freq TEXT NOT NULL,
                holding_horizon TEXT NOT NULL,
                data_tiers TEXT NOT NULL,
                reproducibility TEXT NOT NULL,
                methodology TEXT NOT NULL,
                kb_status TEXT NOT NULL,
                digest_rel_path TEXT,
                abstract TEXT,
                thesis TEXT,
                metrics_snippet TEXT,
                json_payload TEXT NOT NULL
            );

            CREATE INDEX idx_reports_institution ON reports(institution);
            CREATE INDEX idx_reports_year ON reports(year);
            CREATE INDEX idx_reports_genre ON reports(content_genre);
            CREATE INDEX idx_reports_tier ON reports(curation_tier);
            CREATE INDEX idx_reports_domain ON reports(research_domain);
            CREATE INDEX idx_reports_freq ON reports(input_freq);
            CREATE INDEX idx_reports_status ON reports(kb_status);

            CREATE TABLE doc_aliases (
                alias_id TEXT PRIMARY KEY,
                doc_id TEXT NOT NULL,
                alias_kind TEXT NOT NULL
            );
            CREATE INDEX idx_aliases_doc_id ON doc_aliases(doc_id);

            CREATE TABLE factors (
                factor_id TEXT PRIMARY KEY,
                doc_id TEXT NOT NULL,
                source_collection TEXT NOT NULL,
                title_zh TEXT NOT NULL,
                primary_assets TEXT NOT NULL,
                applicable_assets TEXT NOT NULL,
                economic_l1 TEXT NOT NULL,
                economic_l2 TEXT NOT NULL,
                data_tiers TEXT NOT NULL,
                input_freq TEXT NOT NULL,
                holding_horizon TEXT NOT NULL,
                direction INTEGER NOT NULL,
                is_executable_dsl INTEGER NOT NULL,
                expression TEXT,
                formula_desc TEXT,
                economic_rationale TEXT,
                methodology TEXT NOT NULL,
                empirical_status TEXT NOT NULL,
                superseded_by_curated INTEGER NOT NULL,
                institution TEXT,
                year TEXT,
                report_title TEXT,
                json_payload TEXT NOT NULL
            );

            CREATE INDEX idx_factors_doc_id ON factors(doc_id);
            CREATE INDEX idx_factors_collection ON factors(source_collection);
            CREATE INDEX idx_factors_l1 ON factors(economic_l1);
            CREATE INDEX idx_factors_l2 ON factors(economic_l2);
            CREATE INDEX idx_factors_emp_status ON factors(empirical_status);
            CREATE INDEX idx_factors_dsl ON factors(is_executable_dsl);
            CREATE INDEX idx_factors_superseded ON factors(superseded_by_curated);
            CREATE INDEX idx_factors_institution ON factors(institution);

            CREATE TABLE archetypes (
                archetype_id TEXT PRIMARY KEY,
                strategy_track TEXT,
                research_domain TEXT,
                primary_assets TEXT,
                report_count INTEGER,
                json_payload TEXT NOT NULL
            );

            CREATE TABLE syntheses (
                synthesis_id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                rel_path TEXT NOT NULL,
                bytes INTEGER NOT NULL
            );

            CREATE TABLE asset_dossiers (
                dossier_id TEXT PRIMARY KEY,
                asset_id TEXT NOT NULL UNIQUE,
                title_zh TEXT NOT NULL,
                title_en TEXT NOT NULL,
                status TEXT NOT NULL,
                version TEXT NOT NULL,
                last_verified_date TEXT NOT NULL,
                market_region TEXT NOT NULL,
                exchanges TEXT NOT NULL,
                instruments TEXT NOT NULL,
                target_desks TEXT NOT NULL,
                sub_sectors TEXT NOT NULL,
                summary TEXT NOT NULL,
                dossier_rel_path TEXT NOT NULL,
                n_traps INTEGER NOT NULL,
                n_data_fields INTEGER NOT NULL,
                n_data_live INTEGER NOT NULL,
                n_data_partial INTEGER NOT NULL,
                n_data_missing_critical INTEGER NOT NULL,
                n_checklist_items INTEGER NOT NULL,
                n_blockers INTEGER NOT NULL,
                json_payload TEXT NOT NULL
            );
            CREATE INDEX idx_dossiers_asset ON asset_dossiers(asset_id);
            CREATE INDEX idx_dossiers_status ON asset_dossiers(status);

            CREATE VIRTUAL TABLE asset_dossiers_fts USING fts5(
                dossier_id UNINDEXED,
                asset_id UNINDEXED,
                title_seg,
                instruments_seg,
                summary_seg,
                traps_seg,
                checklist_seg,
                body_seg,
                tokenize='unicode61'
            );

            CREATE TABLE factor_desk_status (
                factor_id TEXT NOT NULL,
                desk TEXT NOT NULL,
                empirical_status TEXT NOT NULL,
                source_project TEXT NOT NULL DEFAULT '',
                updated_at TEXT NOT NULL DEFAULT '',
                metrics_json TEXT NOT NULL DEFAULT '{}',
                PRIMARY KEY (factor_id, desk)
            );
            CREATE INDEX idx_fds_desk_status ON factor_desk_status(desk, empirical_status);
            CREATE INDEX idx_fds_factor ON factor_desk_status(factor_id);

            CREATE VIEW v_factors_ranked AS
            SELECT f.*,
                CASE f.empirical_status
                    WHEN 'local_oos_verified_strong' THEN 0
                    WHEN 'local_oos_verified_weak' THEN 1
                    WHEN 'broker_reported' THEN 2
                    WHEN 'untested' THEN 3
                    WHEN 'local_redundant' THEN 4
                    WHEN 'blocked_data' THEN 5
                    WHEN 'impl_bug_flagged' THEN 6
                    WHEN 'local_falsified' THEN 7
                    ELSE 8
                END AS empirical_rank
            FROM factors f;

            CREATE VIEW v_factor_desk_ranked AS
            SELECT f.*,
                s.desk,
                s.empirical_status AS desk_empirical_status,
                CASE s.empirical_status
                    WHEN 'local_oos_verified_strong' THEN 0
                    WHEN 'local_oos_verified_weak' THEN 1
                    WHEN 'broker_reported' THEN 2
                    WHEN 'untested' THEN 3
                    WHEN 'local_redundant' THEN 4
                    WHEN 'blocked_data' THEN 5
                    WHEN 'impl_bug_flagged' THEN 6
                    WHEN 'local_falsified' THEN 7
                    ELSE 8
                END AS desk_empirical_rank,
                s.source_project AS desk_source_project,
                s.updated_at AS desk_updated_at,
                s.metrics_json AS desk_metrics_json
            FROM factors f
            JOIN factor_desk_status s ON f.factor_id = s.factor_id;

            CREATE VIEW v_reports_ranked AS
            SELECT r.*,
                CASE r.curation_tier
                    WHEN 'tier1_chart_verified' THEN 0
                    WHEN 'tier2_structured_mined' THEN 1
                    ELSE 2
                END AS tier_rank
            FROM reports r;

            CREATE VIRTUAL TABLE reports_fts USING fts5(
                doc_id UNINDEXED,
                title_seg,
                institution_seg,
                abstract_seg,
                thesis_seg,
                tracks_seg,
                econ_seg,
                tokenize='unicode61'
            );

            CREATE VIRTUAL TABLE factors_fts USING fts5(
                factor_id UNINDEXED,
                title_seg,
                expr_seg,
                desc_seg,
                rationale_seg,
                econ_seg,
                report_title_seg,
                tokenize='unicode61'
            );
            """
        )

        # Insert reports + FTS
        rep_rows = []
        rep_fts = []
        for r in reports:
            rep_rows.append((
                r["doc_id"],
                r["title"],
                r["source_type"],
                r["institution"],
                r["institution_type"],
                r.get("report_date") or "",
                r.get("year") or "",
                r["content_genre"],
                r["curation_tier"],
                1 if r.get("is_overseas_translation") else 0,
                r["market_region"],
                json.dumps(r["primary_assets"], ensure_ascii=False),
                json.dumps(r["applicable_assets"], ensure_ascii=False),
                json.dumps(r["migration_matrix"], ensure_ascii=False),
                r["research_domain"],
                json.dumps(r["strategy_tracks"], ensure_ascii=False),
                json.dumps(r["economic_l1"], ensure_ascii=False),
                json.dumps(r["economic_l2"], ensure_ascii=False),
                r["input_freq"],
                r["holding_horizon"],
                json.dumps(r["data_tiers"], ensure_ascii=False),
                r["reproducibility"],
                json.dumps(r["methodology"], ensure_ascii=False),
                r["kb_status"],
                r.get("digest_rel_path") or "",
                r.get("abstract") or "",
                r.get("thesis") or "",
                r.get("metrics_snippet") or "",
                json.dumps(r, ensure_ascii=False),
            ))
            rep_fts.append((
                r["doc_id"],
                segment_cjk(r["title"]),
                segment_cjk(r["institution"]),
                segment_cjk(r.get("abstract") or ""),
                segment_cjk(r.get("thesis") or ""),
                " ".join(r["strategy_tracks"]),
                " ".join(r["economic_l1"] + r["economic_l2"]),
            ))
        conn.executemany(
            f"INSERT INTO reports VALUES ({','.join('?' * 29)})",
            rep_rows,
        )
        conn.executemany(
            "INSERT INTO reports_fts VALUES (?,?,?,?,?,?,?)",
            rep_fts,
        )

        # Aliases
        conn.executemany(
            "INSERT OR REPLACE INTO doc_aliases VALUES (?,?,?)",
            aliases,
        )

        # Factors + FTS
        fac_rows = []
        fac_fts = []
        for f in factors:
            fac_rows.append((
                f["factor_id"],
                f["doc_id"],
                f["source_collection"],
                f["title_zh"],
                json.dumps(f["primary_assets"], ensure_ascii=False),
                json.dumps(f["applicable_assets"], ensure_ascii=False),
                f["economic_l1"],
                f["economic_l2"],
                json.dumps(f["data_tiers"], ensure_ascii=False),
                f["input_freq"],
                f["holding_horizon"],
                int(f["direction"]),
                1 if f.get("is_executable_dsl") else 0,
                f.get("expression") or "",
                f.get("formula_desc") or "",
                f.get("economic_rationale") or "",
                json.dumps(f["methodology"], ensure_ascii=False),
                f["empirical_status"],
                1 if f.get("superseded_by_curated") else 0,
                f.get("institution") or "",
                f.get("year") or "",
                f.get("report_title") or "",
                json.dumps(f, ensure_ascii=False),
            ))
            fac_fts.append((
                f["factor_id"],
                segment_cjk(f["title_zh"]),
                segment_cjk(f.get("expression") or ""),
                segment_cjk(f.get("formula_desc") or ""),
                segment_cjk(f.get("economic_rationale") or ""),
                f"{f['economic_l1']} {f['economic_l2']}",
                segment_cjk(f.get("report_title") or ""),
            ))
        conn.executemany(
            f"INSERT INTO factors VALUES ({','.join('?' * 23)})",
            fac_rows,
        )
        conn.executemany(
            "INSERT INTO factors_fts VALUES (?,?,?,?,?,?,?)",
            fac_fts,
        )

        # Archetypes
        conn.executemany(
            "INSERT INTO archetypes VALUES (?,?,?,?,?,?)",
            [
                (
                    a["archetype_id"],
                    a.get("strategy_track") or "",
                    a.get("research_domain") or "",
                    json.dumps(a.get("primary_assets") or [], ensure_ascii=False),
                    int(a.get("report_count") or 0),
                    json.dumps(a, ensure_ascii=False),
                )
                for a in archetypes
            ],
        )

        # Syntheses
        conn.executemany(
            "INSERT INTO syntheses VALUES (?,?,?,?)",
            [(s["synthesis_id"], s["title"], s["rel_path"], s["bytes"]) for s in syntheses],
        )

        # Asset Dossiers + CJK FTS5
        dossier_rows = []
        dossier_fts_rows = []
        dossier_fp_lines: list[str] = []
        for d in asset_dossiers:
            body_md = str(d.get("_body_md") or "")
            payload = {k: v for k, v in d.items() if not k.startswith("_")}
            mdc = list(payload.get("mandatory_data_contract") or [])
            checklist = list(payload.get("design_checklist") or [])
            traps = list(payload.get("historical_traps") or [])
            n_live = sum(1 for x in mdc if x.get("local_status") == "live")
            n_partial = sum(1 for x in mdc if x.get("local_status") == "partial")
            n_miss_crit = sum(1 for x in mdc if x.get("local_status") == "missing_critical")
            n_blockers = sum(1 for x in checklist if x.get("severity") == "blocker")
            dossier_rows.append((
                str(payload["dossier_id"]),
                str(payload["asset_id"]),
                str(payload["title_zh"]),
                str(payload["title_en"]),
                str(payload["status"]),
                str(payload["version"]),
                str(payload["last_verified_date"]),
                str(payload["market_region"]),
                json.dumps(payload.get("exchanges") or [], ensure_ascii=False),
                json.dumps(payload.get("instruments") or [], ensure_ascii=False),
                json.dumps(payload.get("target_desks") or [], ensure_ascii=False),
                json.dumps(payload.get("sub_sectors") or [], ensure_ascii=False),
                str(payload["summary"]),
                str(payload["dossier_rel_path"]),
                len(traps),
                len(mdc),
                n_live,
                n_partial,
                n_miss_crit,
                len(checklist),
                n_blockers,
                json.dumps(payload, ensure_ascii=False),
            ))
            traps_blob = " ".join(
                f"{t.get('title', '')} {t.get('mechanism', '')} {t.get('prevention_rule', '')}"
                for t in traps
            )
            chk_blob = " ".join(
                f"{c.get('check_id', '')} {c.get('category', '')} {c.get('question', '')}"
                for c in checklist
            )
            dossier_fts_rows.append((
                str(payload["dossier_id"]),
                str(payload["asset_id"]),
                segment_cjk(f"{payload['title_zh']} {payload['title_en']}"),
                segment_cjk(" ".join(list(payload.get("instruments") or []) + list(payload.get("sub_sectors") or []))),
                segment_cjk(str(payload["summary"])),
                segment_cjk(traps_blob),
                segment_cjk(chk_blob),
                segment_cjk(body_md),
            ))
            dossier_fp_lines.append(
                json.dumps(
                    [
                        str(payload["dossier_id"]),
                        str(payload["asset_id"]),
                        str(payload["version"]),
                        str(payload["last_verified_date"]),
                        hashlib.sha256(
                            json.dumps(payload, ensure_ascii=False, sort_keys=True).encode("utf-8")
                        ).hexdigest()[:16],
                        hashlib.sha256(body_md.encode("utf-8")).hexdigest()[:16],
                    ],
                    ensure_ascii=False,
                )
            )
        if dossier_rows:
            conn.executemany(
                f"INSERT INTO asset_dossiers VALUES ({','.join('?' * 22)})",
                dossier_rows,
            )
            conn.executemany(
                "INSERT INTO asset_dossiers_fts VALUES (?,?,?,?,?,?,?,?)",
                dossier_fts_rows,
            )

        # Per-desk empirical status (isolated across trading desks)
        desk_overrides = _load_desk_overrides()
        desk_rows = _build_factor_desk_rows(factors, desk_overrides)
        conn.executemany(
            "INSERT OR REPLACE INTO factor_desk_status VALUES (?,?,?,?,?,?)",
            desk_rows,
        )

        # Deterministic content fingerprints (identical across migrate_to_v2.py & --rebuild-sqlite)
        reports_fp = _sha256_lines([
            json.dumps(
                [
                    r["doc_id"],
                    r["curation_tier"],
                    r.get("report_date") or "",
                    r["kb_status"],
                    r["title"],
                ],
                ensure_ascii=False,
            )
            for r in reports
        ])
        factors_fp = _sha256_lines([
            json.dumps(
                [
                    f["factor_id"],
                    f["doc_id"],
                    f["source_collection"],
                    f["empirical_status"],
                    1 if f.get("superseded_by_curated") else 0,
                    1 if f.get("is_executable_dsl") else 0,
                    f.get("expression") or "",
                ],
                ensure_ascii=False,
            )
            for f in factors
        ])
        desk_fp = _sha256_lines([
            json.dumps([r[0], r[1], r[2]], ensure_ascii=False)
            for r in desk_rows
        ])
        arch_fp = _sha256_lines([
            json.dumps(
                [
                    a["archetype_id"],
                    int(a.get("report_count") or 0),
                    a.get("strategy_track") or "",
                ],
                ensure_ascii=False,
            )
            for a in archetypes
        ])
        dossiers_fp = _sha256_lines(dossier_fp_lines)
        rev_seed = (
            f"{reports_fp}|{factors_fp}|{desk_fp}|{arch_fp}|{dossiers_fp}"
            if dossier_fp_lines
            else f"{reports_fp}|{factors_fp}|{desk_fp}|{arch_fp}"
        )
        catalog_rev = f"kb2-{hashlib.sha256(rev_seed.encode('utf-8')).hexdigest()[:12]}"
        digests_count = sum(1 for r in reports if r.get("curation_tier") == "tier1_chart_verified")
        active_factors_count = sum(1 for f in factors if not f.get("superseded_by_curated"))
        git_commit = _get_git_commit()

        # Meta
        now = dt.datetime.now(dt.timezone(dt.timedelta(hours=8))).isoformat()
        meta = [
            ("schema_version", SCHEMA_VERSION),
            ("api_version", API_VERSION),
            ("catalog_revision", catalog_rev),
            ("reports_fingerprint", reports_fp),
            ("factors_fingerprint", factors_fp),
            ("desk_status_fingerprint", desk_fp),
            ("archetypes_fingerprint", arch_fp),
            ("dossiers_fingerprint", dossiers_fp),
            ("git_commit", git_commit),
            ("built_at", now),
            ("reports_count", str(len(reports))),
            ("digests_count", str(digests_count)),
            ("factors_count", str(len(factors))),
            ("active_factors_count", str(active_factors_count)),
            ("desk_status_count", str(len(desk_rows))),
            ("aliases_count", str(len(aliases))),
            ("archetypes_count", str(len(archetypes))),
            ("syntheses_count", str(len(syntheses))),
            ("dossiers_count", str(len(asset_dossiers))),
        ]
        conn.executemany("INSERT INTO meta VALUES (?,?)", meta)
        conn.commit()

        check = conn.execute("PRAGMA integrity_check").fetchone()[0]
        if check != "ok":
            raise RuntimeError(f"SQLite integrity_check failed: {check}")
    finally:
        conn.close()

    os.replace(tmp_path, db_path)


def run_migration() -> None:
    print(f"[migrate_to_v2] Starting Research_KB v{SCHEMA_VERSION} unification...")

    # Load Ashare_LFT read-only sources
    cat_rows: dict[str, dict[str, Any]] = {}
    with gzip.open(ASHARE_REP_DIR / "catalog_quant_2015_2026.jsonl.gz", "rt", encoding="utf-8") as fh:
        for ln in fh:
            if ln.strip():
                r = json.loads(ln)
                cat_rows[str(r["report_id"])] = r
    print(f"  Loaded catalog_quant_2015_2026: {len(cat_rows)} rows")

    mined_rows: dict[str, dict[str, Any]] = {}
    with gzip.open(ASHARE_DOC_DIR / "mined_strategy_cards.jsonl.gz", "rt", encoding="utf-8") as fh:
        for ln in fh:
            if ln.strip():
                r = json.loads(ln)
                mined_rows[str(r["report_id"])] = r
    print(f"  Loaded mined_strategy_cards: {len(mined_rows)} rows")

    bf_rows: list[dict[str, Any]] = [
        json.loads(ln)
        for ln in (ASHARE_REP_DIR / "extracted_broker_factors.jsonl").read_text(encoding="utf-8").splitlines()
        if ln.strip()
    ]
    bf_report_ids = {str(r["report_id"]) for r in bf_rows}
    print(f"  Loaded extracted_broker_factors: {len(bf_rows)} cards ({len(bf_report_ids)} unique report_ids)")

    cal_rows: list[dict[str, Any]] = []
    with gzip.open(ASHARE_REP_DIR / "catalog_factor_calendar_915.jsonl.gz", "rt", encoding="utf-8") as fh:
        for ln in fh:
            if ln.strip():
                cal_rows.append(json.loads(ln))
    print(f"  Loaded catalog_factor_calendar_915: {len(cal_rows)} rows")

    # Map canonical wx doc_id -> list of overlapping legacy report_ids
    wx_to_rids: dict[str, list[str]] = collections.defaultdict(list)
    for rid, wx_id in KNOWN_OVERLAPS.items():
        wx_to_rids[wx_id].append(rid)

    # 1. Upgrade Tier-1 digests in-place (preserving exact Markdown body!)
    curated_reports: list[dict[str, Any]] = []
    curated_by_id: dict[str, dict[str, Any]] = {}
    effective_overlaps: dict[str, str] = dict(KNOWN_OVERLAPS)
    for md_path in sorted(DIGESTS_DIR.rglob("*.md")):
        fm, body = parse_markdown_frontmatter(md_path)
        doc_id = str(fm["doc_id"])
        v2_fm = build_v2_frontmatter_for_curated(fm, wx_to_rids.get(doc_id, []), mined_rows)
        # Dynamic overlap discovery from curated external_report_ids
        for ext_rid in (v2_fm.get("external_report_ids") or []):
            erid = str(ext_rid).strip()
            if erid and erid not in effective_overlaps and (erid in cat_rows or erid in mined_rows):
                effective_overlaps[erid] = doc_id
        # Re-serialize YAML cleanly and preserve body verbatim
        yaml_str = yaml.safe_dump(v2_fm, allow_unicode=True, sort_keys=False, width=1000)
        new_text = f"---\n{yaml_str}---\n{body}"
        if new_text != md_path.read_text(encoding="utf-8"):
            md_path.write_text(new_text, encoding="utf-8")
        curated_reports.append(v2_fm)
        curated_by_id[doc_id] = v2_fm
    print(f"  Upgraded Tier-1 digests in-place: {len(curated_reports)} files (overlaps={len(effective_overlaps)})")

    # 2. Import & classify historical broker reports (minus overlaps)
    all_hist_rids = sorted(set(cat_rows.keys()) | set(mined_rows.keys()))
    historical_reports: list[dict[str, Any]] = []
    aliases: list[tuple[str, str, str]] = []
    # Register curated self, overlap, and external academic/paper aliases
    for rid, wx_id in effective_overlaps.items():
        aliases.append((rid, wx_id, "legacy_report_id_overlap"))
        aliases.append((f"rpt_{rid}", wx_id, "legacy_rpt_prefix_overlap"))
    for cr in curated_reports:
        for ext_rid in (cr.get("external_report_ids") or []):
            erid = str(ext_rid).strip()
            if erid and erid not in effective_overlaps:
                aliases.append((erid, cr["doc_id"], "external_identifier"))
        if cr.get("canonical_key"):
            aliases.append((cr["canonical_key"], cr["doc_id"], "canonical_key"))

    empty_before = 0
    recovered_after = 0
    for rid in all_hist_rids:
        if rid in effective_overlaps:
            continue
        cr = cat_rows.get(rid)
        mr = mined_rows.get(rid)
        raw_b = str((cr or {}).get("broker") or (mr or {}).get("broker") or "").strip()
        if not raw_b:
            empty_before += 1
        rec = classify_historical_report(cr, mr, has_extracted_factors=(rid in bf_report_ids))
        if not raw_b and rec["institution"] != "未知机构":
            recovered_after += 1
        historical_reports.append(rec)
        aliases.append((rid, rec["doc_id"], "legacy_report_id"))

    compendium_report = make_compendium_report()
    aliases.append(("factor_calendar_915", COMPENDIUM_DOC_ID, "legacy_compendium_id"))

    # Combine & sort reports deterministically
    tier_rank = {
        "tier1_chart_verified": 0,
        "tier2_structured_mined": 1,
        "tier3_catalog_abstract": 2,
    }
    unified_reports = curated_reports + [compendium_report] + historical_reports
    unified_reports.sort(
        key=lambda r: (
            str(r.get("year") or "0000"),
            str(r.get("report_date") or ""),
            -tier_rank.get(r["curation_tier"], 9),
            r["doc_id"],
        ),
        reverse=True,
    )
    print(
        f"  Unified reports: {len(unified_reports)} "
        f"(curated={len(curated_reports)}, compendium=1, historical={len(historical_reports)})"
    )
    print(f"  Broker recovery: empty_before={empty_before}, recovered={recovered_after}, remaining_unknown={sum(1 for r in historical_reports if r['institution'] == '未知机构')}")

    # Lookup map for factor enrichment
    reports_by_id = {r["doc_id"]: r for r in unified_reports}

    # 3. Unify all factor cards (3 collections)
    # 3A: Curated Tier-1 cards (idempotent read!)
    legacy_fc_path = CATALOG_DIR / "factors_cards.jsonl"
    curated_fc_path = CATALOG_DIR / "factors_curated.jsonl"
    src_curated_fc = legacy_fc_path if legacy_fc_path.exists() else curated_fc_path
    if not src_curated_fc.exists():
        raise FileNotFoundError(f"Neither {legacy_fc_path} nor {curated_fc_path} found!")

    curated_factors: list[dict[str, Any]] = []
    for ln in src_curated_fc.read_text(encoding="utf-8").splitlines():
        if not ln.strip():
            continue
        fc = json.loads(ln)
        if str(fc.get("schema_version") or "") == SCHEMA_VERSION:
            curated_factors.append(fc)
            continue
        doc_id = str(fc["doc_id"])
        rep = curated_by_id.get(doc_id) or {}
        expr = str(fc.get("expression") or "")
        fdesc = str(fc.get("formula_desc") or "")
        erat = str(fc.get("economic_rationale") or "")
        l1, l2 = map_factor_econ(
            str(fc.get("primary_category") or ""),
            str(fc.get("sub_category") or ""),
            f"{fc.get('title_zh') or ''} {expr} {fdesc} {erat}",
        )
        ac_v2 = V1_ASSET_TO_V2.get(str(fc.get("asset_class") or "equity"), "equity")
        primary_assets = ["equity", "futures_commodity"] if ac_v2 == "multi_asset" else [ac_v2]
        app_assets = dedup_preserve(
            primary_assets + [V1_ASSET_TO_V2.get(a, "multi_asset") for a in (fc.get("applicable_assets") or []) if V1_ASSET_TO_V2.get(a, "") in ASSETS]
        )
        dt_v2 = V1_DATA_TIER_TO_V2.get(str(fc.get("data_tier") or "daily_panel"), "price_daily_ohlcv")
        data_tiers = [dt_v2]
        if l2 == "analyst_revision_target" or l2 == "earnings_surprise_pead":
            data_tiers = dedup_preserve(data_tiers + ["analyst_consensus"])
        inst, _ = normalize_institution(raw_broker=str(fc.get("broker") or ""), channel=str(rep.get("source_channel") or ""))
        curated_factors.append({
            "schema_version": SCHEMA_VERSION,
            "factor_id": str(fc["factor_id"]),
            "doc_id": doc_id,
            "source_collection": "curated_digest",
            "title_zh": str(fc["title_zh"]),
            "primary_assets": primary_assets,
            "applicable_assets": app_assets,
            "economic_l1": l1,
            "economic_l2": l2,
            "data_tiers": data_tiers,
            "input_freq": infer_freq_from_data_tiers(data_tiers, rep.get("input_freq") or "daily"),
            "holding_horizon": horizon_days_to_bucket(fc.get("horizon_days")),
            "direction": parse_direction(fc.get("direction")),
            "is_executable_dsl": bool(fc.get("is_dsl")),
            "expression": expr,
            "formula_desc": fdesc,
            "economic_rationale": erat,
            "input_fields": list(fc.get("input_fields") or []),
            "horizon_days": fc.get("horizon_days"),
            "methodology": infer_methodology(f"{expr} {fdesc} {erat}", bool(fc.get("is_dsl"))),
            "empirical_status": "broker_reported",
            "superseded_by_curated": False,
            "institution": inst,
            "year": str(fc.get("year") or rep.get("year") or ""),
            "report_title": str(fc.get("report_title") or rep.get("title") or ""),
            "extraction_method": str(fc.get("extraction_method") or "manual_chart_verified"),
        })
    print(f"  Normalized curated_digest factor cards: {len(curated_factors)}")

    # 3B: Broker-extracted cards (drop superseded DSL duplicates already upgraded to Tier-1 curated_digest)
    broker_factors: list[dict[str, Any]] = []
    purged_superseded_dsl = 0
    for fc in bf_rows:
        rid = str(fc["report_id"])
        is_overlap = rid in effective_overlaps
        if is_overlap and bool(fc.get("is_dsl")):
            purged_superseded_dsl += 1
            continue
        doc_id = effective_overlaps[rid] if is_overlap else f"rpt_{rid}"
        rep = reports_by_id.get(doc_id)
        if rep is None:
            raise ValueError(f"Referential integrity error: missing report for broker factor {fc['factor_id']} -> {doc_id}")
        expr = str(fc.get("expression") or "")
        fdesc = str(fc.get("formula_desc") or "")
        erat = str(fc.get("economic_rationale") or "")
        l1, l2 = map_factor_econ(
            str(fc.get("primary_category") or ""),
            str(fc.get("sub_category") or ""),
            f"{fc.get('title_zh') or ''} {expr} {fdesc} {erat}",
        )
        ac_v2 = "futures_commodity" if fc.get("asset_class") == "futures" else "equity"
        dt_v2 = V1_DATA_TIER_TO_V2.get(str(fc.get("data_tier") or "daily_panel"), "price_daily_ohlcv")
        inst, _ = normalize_institution(raw_broker=str(fc.get("broker") or ""), title=str(fc.get("report_title") or ""))
        broker_factors.append({
            "schema_version": SCHEMA_VERSION,
            "factor_id": str(fc["factor_id"]),
            "doc_id": doc_id,
            "source_collection": "broker_extracted",
            "title_zh": str(fc["title_zh"]),
            "primary_assets": [ac_v2],
            "applicable_assets": [ac_v2],
            "economic_l1": l1,
            "economic_l2": l2,
            "data_tiers": [dt_v2],
            "input_freq": infer_freq_from_data_tiers([dt_v2]),
            "holding_horizon": horizon_days_to_bucket(fc.get("horizon_days")),
            "direction": parse_direction(fc.get("direction")),
            "is_executable_dsl": bool(fc.get("is_dsl")),
            "expression": expr,
            "formula_desc": fdesc,
            "economic_rationale": erat,
            "input_fields": list(fc.get("input_fields") or []),
            "horizon_days": fc.get("horizon_days"),
            "methodology": infer_methodology(f"{expr} {fdesc} {erat}", bool(fc.get("is_dsl"))),
            "empirical_status": "broker_reported",
            "superseded_by_curated": is_overlap,
            "institution": inst,
            "year": str(fc.get("year") or rep.get("year") or ""),
            "report_title": str(fc.get("report_title") or rep.get("title") or ""),
            "extraction_method": str(fc.get("extraction_method") or "curated_table"),
            "legacy_report_id": rid,
        })
    print(
        f"  Normalized broker_extracted factor cards: {len(broker_factors)} "
        f"(superseded={sum(1 for f in broker_factors if f['superseded_by_curated'])}, "
        f"purged_superseded_dsl={purged_superseded_dsl})"
    )

    # 3C: Factor Calendar 913 audited cards (skip 2 NON_FACTOR_DIVIDER)
    calendar_factors: list[dict[str, Any]] = []
    unmapped_cal_cats: set[str] = set()
    for row in cal_rows:
        ai_status = str(row.get("ai_status") or "")
        if ai_status == "NON_FACTOR_DIVIDER":
            continue
        cat_zh = str(row.get("category") or "").strip()
        if cat_zh not in CALENDAR_CATEGORY_MAP:
            unmapped_cal_cats.add(cat_zh)
            l1, l2 = ("ml_composite_meta", "multi_factor_combiner")
        else:
            l1, l2 = CALENDAR_CATEGORY_MAP[cat_zh]
        is_futures = cat_zh.startswith("期货-")
        primary_assets = ["futures_commodity"] if is_futures else ["equity"]
        data_req = str(row.get("data_req") or "")
        if is_futures:
            if "高频" in cat_zh:
                d_tiers = ["l2_orderbook_snapshot", "price_intraday_1m"]
            elif "持仓" in cat_zh or "期限结构" in cat_zh:
                d_tiers = ["futures_oi_term_seats"]
            elif "基本面" in cat_zh:
                d_tiers = ["futures_spot_inventory"]
            else:
                d_tiers = ["price_daily_ohlcv"]
        elif data_req == "NEEDS_L2":
            d_tiers = ["l2_orderbook_snapshot"]
        elif data_req == "NEEDS_MINUTE":
            d_tiers = ["price_intraday_1m"]
        elif data_req == "TRULY_EXTERNAL":
            d_tiers = ["alt_text_nlp_graph"]
        else:
            d_tiers = ["fundamental_pit" if l1 in ("fundamental_quality_growth", "valuation_carry_term", "expectations_events") else "price_daily_ohlcv"]

        proposed_expr = str(row.get("proposed_expr") or "").strip()
        formula_latex = str(row.get("formula_latex") or "").strip()
        is_dsl = bool(proposed_expr)
        emp_status = CALENDAR_AI_STATUS_MAP.get(ai_status, "untested")
        editions = list(row.get("editions") or [])
        yr = ""
        if editions:
            m = re.search(r"(20\d{2})", str(editions[-1]))
            if m:
                yr = m.group(1)

        calendar_factors.append({
            "schema_version": SCHEMA_VERSION,
            "factor_id": f"CAL_{int(row['audit_id']):04d}",
            "doc_id": COMPENDIUM_DOC_ID,
            "source_collection": "factor_calendar",
            "title_zh": str(row.get("title_zh") or row.get("key") or ""),
            "primary_assets": primary_assets,
            "applicable_assets": primary_assets,
            "economic_l1": l1,
            "economic_l2": l2,
            "data_tiers": d_tiers,
            "input_freq": infer_freq_from_data_tiers(d_tiers),
            "holding_horizon": "medium_swing",
            "direction": parse_direction(row.get("pdf_direction")),
            "is_executable_dsl": is_dsl,
            "expression": proposed_expr or formula_latex,
            "formula_latex": formula_latex,
            "proposed_expr": proposed_expr,
            "formula_desc": formula_latex or proposed_expr,
            "economic_rationale": str(row.get("finding_note") or ""),
            "methodology": infer_methodology(f"{cat_zh} {formula_latex} {proposed_expr}", is_dsl),
            "empirical_status": emp_status,
            "superseded_by_curated": False,
            "institution": "开源证券/市场公开发表汇总",
            "year": yr or "2026",
            "report_title": "因子日历（2023–2026）",
            "extraction_method": "calendar_audited",
            "empirical_metrics": {
                "legacy_ai_status": ai_status,
                "legacy_category": cat_zh,
                "audit_verdict": row.get("audit_verdict"),
                "data_req": data_req,
                "editions": editions,
                "library_defs": row.get("library_defs") or [],
                "empirical_19_23_lonly": row.get("empirical_19_23_lonly"),
                "empirical_20_26_orth34": row.get("empirical_20_26_orth34") or [],
            },
        })
    if unmapped_cal_cats:
        raise ValueError(f"Unmapped Factor Calendar categories: {sorted(unmapped_cal_cats)}")
    print(f"  Normalized factor_calendar cards: {len(calendar_factors)} (futures={sum(1 for f in calendar_factors if 'futures_commodity' in f['primary_assets'])}, unmapped=0)")

    unified_factors = curated_factors + broker_factors + calendar_factors
    fids = [f["factor_id"] for f in unified_factors]
    if len(fids) != len(set(fids)):
        dups = [k for k, v in collections.Counter(fids).items() if v > 1]
        raise ValueError(f"Duplicate factor_ids detected: {dups[:10]}")
    print(f"  Total unified factor cards: {len(unified_factors)}")

    # 4. Copy syntheses & empirical benchmark ledger
    SYNTHESES_DIR.mkdir(parents=True, exist_ok=True)
    for fname in SYNTHESIS_FILES:
        src = ASHARE_DOC_DIR / fname
        dst = SYNTHESES_DIR / fname
        if src.is_file():
            shutil.copy2(src, dst)
    syntheses_meta: list[dict[str, Any]] = []
    for p in sorted(SYNTHESES_DIR.glob("*.md")):
        first_line = p.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
        syntheses_meta.append({
            "synthesis_id": p.stem.lower(),
            "title": first_line,
            "rel_path": f"syntheses/{p.name}",
            "bytes": p.stat().st_size,
        })
    print(f"  Indexed syntheses: {len(syntheses_meta)} files")

    BENCHMARKS_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(
        ASHARE_REP_DIR / "calendar_107_conclusions.json",
        BENCHMARKS_DIR / "calendar_107_orth34_l2.json",
    )
    print("  Copied empirical benchmark ledger: calendar_107_orth34_l2.json")

    # Transform strategy_archetypes_catalog.json -> catalog/strategy_archetypes.json
    sa_raw = json.loads((ASHARE_DOC_DIR / "strategy_archetypes_catalog.json").read_text(encoding="utf-8"))
    track_counts = collections.Counter(tr for r in unified_reports for tr in r["strategy_tracks"])
    legacy_asset_map = {
        "equity_ashare": ["equity"],
        "equity_l2": ["equity"],
        "equity_alt_nlp": ["equity"],
        "engine_ml": ["multi_asset"],
        "cbond": ["convertible_bond"],
        "etf": ["etf_lof"],
        "futures_cta": ["futures_commodity"],
        "index_futures": ["futures_index"],
        "options": ["options_equity"],
        "rates": ["rates_bond", "futures_treasury"],
        "multi_asset": ["multi_asset"],
        "cross_market": ["equity"],
        "fof": ["fund_public_private"],
    }
    archetypes_v2: list[dict[str, Any]] = []
    for a in sa_raw.get("archetypes") or []:
        aid = str(a["archetype_id"])
        tr, dom = LEGACY_ARCHETYPE_TO_TRACK.get(aid, ("cs_multifactor", "alpha_factor"))
        archetypes_v2.append({
            "archetype_id": aid,
            "strategy_track": tr,
            "research_domain": dom,
            "name": a.get("name"),
            "subtrack": a.get("subtrack"),
            "primary_assets": legacy_asset_map.get(str(a.get("asset_class") or ""), ["equity"]),
            "horizon": a.get("horizon"),
            "short_required": bool(a.get("short_required")),
            "priority": a.get("priority"),
            "priority_score": a.get("priority_score"),
            "dormant_warnings": list(a.get("dormant_warnings") or []),
            "legacy_report_count": int(a.get("report_count") or 0),
            "report_count": int(track_counts.get(tr, 0)),
            "broker_count": int(a.get("broker_count") or 0),
            "latest_year": a.get("latest_year"),
            "top_anchors": list(a.get("top_anchors") or []),
        })
    (CATALOG_DIR / "strategy_archetypes.json").write_text(
        json.dumps(
            {
                "schema_version": SCHEMA_VERSION,
                "dormant_guardrails": sa_raw.get("dormant_guardrails") or {},
                "archetypes": archetypes_v2,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"  Wrote strategy_archetypes.json: {len(archetypes_v2)} archetypes")

    # 5. Write JSONL / JSONL.GZ exports
    write_jsonl(CATALOG_DIR / "reports_curated.jsonl", curated_reports)
    write_jsonl_gz(CATALOG_DIR / "reports_unified.jsonl.gz", unified_reports)
    write_jsonl(CATALOG_DIR / "factors_curated.jsonl", curated_factors)
    write_jsonl_gz(CATALOG_DIR / "factors_unified.jsonl.gz", unified_factors)
    print("  Wrote reports_curated.jsonl, reports_unified.jsonl.gz, factors_curated.jsonl, factors_unified.jsonl.gz")

    # 6. Build atomic SQLite FTS5 database
    asset_dossiers = _load_asset_dossiers()
    print(f"  Loaded asset_dossiers: {len(asset_dossiers)} dossiers")
    db_path = CATALOG_DIR / "kb.sqlite"
    build_sqlite(
        unified_reports,
        aliases,
        unified_factors,
        archetypes_v2,
        syntheses_meta,
        db_path,
        asset_dossiers=asset_dossiers,
    )
    print(f"  Built SQLite FTS5 index: {db_path} ({db_path.stat().st_size / 1e6:.1f} MB)")

    # 7. Clean obsolete v1 catalog files
    for old_name in ("reports_index.jsonl", "factors_cards.jsonl"):
        old_p = CATALOG_DIR / old_name
        if old_p.exists():
            old_p.unlink()
            print(f"  Removed legacy v1 catalog file: {old_name}")

    print("[migrate_to_v2] DONE!")


def rebuild_sqlite_from_catalog() -> None:
    """Rebuild catalog/kb.sqlite purely from tracked repo-local catalog files (no Ashare_LFT needed)."""
    print(f"[migrate_to_v2] Rebuilding kb.sqlite from repo-local Research_KB v{SCHEMA_VERSION} catalogs...")

    reports: list[dict[str, Any]] = []
    with gzip.open(CATALOG_DIR / "reports_unified.jsonl.gz", "rt", encoding="utf-8") as fh:
        for ln in fh:
            if ln.strip():
                reports.append(json.loads(ln))
    print(f"  Loaded reports_unified.jsonl.gz: {len(reports)} rows")

    factors: list[dict[str, Any]] = []
    with gzip.open(CATALOG_DIR / "factors_unified.jsonl.gz", "rt", encoding="utf-8") as fh:
        for ln in fh:
            if ln.strip():
                factors.append(json.loads(ln))
    print(f"  Loaded factors_unified.jsonl.gz: {len(factors)} rows")

    # Reconstruct aliases deterministically from reports metadata
    aliases: list[tuple[str, str, str]] = []
    for r in reports:
        did = str(r["doc_id"])
        for ext_id in (r.get("external_report_ids") or []):
            eid = str(ext_id).strip()
            if not eid:
                continue
            if did == COMPENDIUM_DOC_ID:
                aliases.append((eid, did, "legacy_compendium_id"))
            elif did == f"rpt_{eid}":
                aliases.append((eid, did, "legacy_report_id"))
            elif eid.isdigit():
                aliases.append((eid, did, "legacy_report_id_overlap"))
                aliases.append((f"rpt_{eid}", did, "legacy_rpt_prefix_overlap"))
            else:
                aliases.append((eid, did, "external_identifier"))
        ck = str(r.get("canonical_key") or "").strip()
        if ck and r.get("curation_tier") == "tier1_chart_verified":
            aliases.append((ck, did, "canonical_key"))
    print(f"  Reconstructed aliases: {len(aliases)}")

    sa_doc = json.loads((CATALOG_DIR / "strategy_archetypes.json").read_text(encoding="utf-8"))
    archetypes = list(sa_doc.get("archetypes") or [])
    print(f"  Loaded strategy_archetypes.json: {len(archetypes)} archetypes")

    syntheses_meta: list[dict[str, Any]] = []
    for p in sorted(SYNTHESES_DIR.glob("*.md")):
        first_line = p.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
        syntheses_meta.append({
            "synthesis_id": p.stem.lower(),
            "title": first_line,
            "rel_path": f"syntheses/{p.name}",
            "bytes": p.stat().st_size,
        })
    print(f"  Loaded syntheses: {len(syntheses_meta)} files")

    asset_dossiers = _load_asset_dossiers()
    print(f"  Loaded asset_dossiers: {len(asset_dossiers)} dossiers")

    db_path = CATALOG_DIR / "kb.sqlite"
    build_sqlite(
        reports,
        aliases,
        factors,
        archetypes,
        syntheses_meta,
        db_path,
        asset_dossiers=asset_dossiers,
    )
    print(f"  Built SQLite FTS5 index: {db_path} ({db_path.stat().st_size / 1e6:.1f} MB)")
    print("[migrate_to_v2] REBUILD DONE!")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--rebuild-sqlite",
        action="store_true",
        help="Rebuild catalog/kb.sqlite purely from tracked repo-local catalog files (standalone, no Ashare_LFT required)",
    )
    args = parser.parse_args()
    if args.rebuild_sqlite:
        rebuild_sqlite_from_catalog()
    else:
        run_migration()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
