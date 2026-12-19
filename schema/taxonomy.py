"""9-axis MECE Institutional Quant Research Taxonomy (v2.0) for Research_KB.

Designed from first principles for cross-asset research unification across:
- Curated WeChat / Broker PDF digests (Tier-1 chart-verified)
- Historical 2015-2026 broker research archive & mined strategy cards (Tier-2 / Tier-3)
- Broker-extracted factor cards & Factor Calendar 2023-2026 audited cards
- Cross-asset empirical benchmark ledgers & thematic panorama syntheses

Zero legacy compatibility shims — downstream projects (`Ashare_LFT`, `Futures`, etc.)
align cleanly to this schema.
"""

from __future__ import annotations

import re
from typing import Any

SCHEMA_VERSION = "2.0"

# ---------------------------------------------------------------------------
# Axis 1: Identity & Provenance
# ---------------------------------------------------------------------------
SOURCE_TYPES: tuple[str, ...] = (
    "wechat_mp",
    "broker_pdf",
    "broker_archive",
    "factor_calendar",
    "academic_paper",
    "internal_synthesis",
)

INSTITUTION_TYPES: tuple[str, ...] = (
    "sellside_broker",
    "futures_institute",
    "buy_side_quant",
    "academic",
    "independent_research",
    "unknown",
)

# Canonical sellside brokers (>=50)
KNOWN_BROKERS: tuple[str, ...] = (
    "国泰海通",
    "中信证券",
    "中信建投",
    "国泰君安",
    "海通证券",
    "华泰证券",
    "广发证券",
    "招商证券",
    "申万宏源",
    "兴业证券",
    "中金公司",
    "国信证券",
    "光大证券",
    "东方证券",
    "长江证券",
    "国投证券",
    "安信证券",
    "方正证券",
    "天风证券",
    "开源证券",
    "国盛证券",
    "东吴证券",
    "中泰证券",
    "华创证券",
    "信达证券",
    "民生证券",
    "华安证券",
    "浙商证券",
    "东北证券",
    "西南证券",
    "平安证券",
    "银河证券",
    "国海证券",
    "财通证券",
    "华西证券",
    "德邦证券",
    "渤海证券",
    "山西证券",
    "华福证券",
    "西部证券",
    "国金证券",
    "国联民生",
    "国联证券",
    "国元证券",
    "东兴证券",
    "东莞证券",
    "财信证券",
    "中银证券",
    "中邮证券",
    "长城证券",
    "华鑫证券",
    "太平洋证券",
    "首创证券",
    "川财证券",
    "华金证券",
    "红塔证券",
    "南京证券",
    "湘财证券",
    "江海证券",
    "华宝证券",
    "财达证券",
    "联储证券",
    "世纪证券",
    "中原证券",
    "大同证券",
    "万和证券",
    "爱建证券",
    "恒泰证券",
    "第一创业",
    "国开证券",
    "瑞银证券",
    "高盛",
    "摩根士丹利",
    "摩根大通",
    "野村东方",
    "中航证券",
    "东海证券",
)

# Canonical futures institutes (>=25)
KNOWN_FUTURES_INSTITUTES: tuple[str, ...] = (
    "华泰期货",
    "东证期货",
    "国泰君安期货",
    "中信期货",
    "永安期货",
    "南华期货",
    "广发期货",
    "宝城期货",
    "银河期货",
    "申银万国期货",
    "方正中期期货",
    "五矿期货",
    "光大期货",
    "海通期货",
    "兴证期货",
    "建信期货",
    "新湖期货",
    "瑞达期货",
    "国投安信期货",
    "国投期货",
    "一德期货",
    "弘业期货",
    "中粮期货",
    "混沌天成期货",
    "紫金天风期货",
    "东吴期货",
    "浙商期货",
    "徽商期货",
    "招商期货",
    "中衍期货",
    "格林大华期货",
    "迈科期货",
    "鲁证期货",
    "中银国际期货",
    "国信期货",
    "中信建投期货",
    "大地期货",
    "华安期货",
    "长安期货",
    "正信期货",
    "倍特期货",
    "国元期货",
    "创元期货",
    "宏源期货",
    "冠通期货",
)

# Alias map: channel names, abbreviations, historical names -> (canonical_name, institution_type)
INSTITUTION_ALIASES: dict[str, tuple[str, str]] = {
    "建榕量化研究": ("开源证券", "sellside_broker"),
    "开源证券金融工程": ("开源证券", "sellside_broker"),
    "开源金工": ("开源证券", "sellside_broker"),
    "华泰证券金融工程": ("华泰证券", "sellside_broker"),
    "华泰金工": ("华泰证券", "sellside_broker"),
    "华泰研究": ("华泰证券", "sellside_broker"),
    "华泰联合": ("华泰证券", "sellside_broker"),
    "申万宏源金工": ("申万宏源", "sellside_broker"),
    "申万宏源研究": ("申万宏源", "sellside_broker"),
    "申银万国": ("申万宏源", "sellside_broker"),
    "申万研究": ("申万宏源", "sellside_broker"),
    "招商定量任瞳团队": ("招商证券", "sellside_broker"),
    "招商量化": ("招商证券", "sellside_broker"),
    "海通量化团队": ("海通证券", "sellside_broker"),
    "海通金工": ("海通证券", "sellside_broker"),
    "兴业证券定量研究": ("兴业证券", "sellside_broker"),
    "兴证定量": ("兴业证券", "sellside_broker"),
    "东吴证券金融工程": ("东吴证券", "sellside_broker"),
    "东吴金工": ("东吴证券", "sellside_broker"),
    "中国银河": ("银河证券", "sellside_broker"),
    "中国银河证券": ("银河证券", "sellside_broker"),
    "中银国际": ("中银证券", "sellside_broker"),
    "中银国际证券": ("中银证券", "sellside_broker"),
    "中金": ("中金公司", "sellside_broker"),
    "中国国际金融": ("中金公司", "sellside_broker"),
    "国泰君安证券": ("国泰君安", "sellside_broker"),
    "国泰海通证券": ("国泰海通", "sellside_broker"),
    "国联民生证券": ("国联民生", "sellside_broker"),
    "安信": ("安信证券", "sellside_broker"),
    "国投安信": ("国投证券", "sellside_broker"),
    "财富证券": ("财信证券", "sellside_broker"),
    "新时代证券": ("诚通证券", "sellside_broker"),
    "华泰期货研究院": ("华泰期货", "futures_institute"),
    "东证衍生品研究院": ("东证期货", "futures_institute"),
    "东证期货衍生品研究院": ("东证期货", "futures_institute"),
    "上海东证期货": ("东证期货", "futures_institute"),
    "国泰君安期货金融工程": ("国泰君安期货", "futures_institute"),
    "申万期货": ("申银万国期货", "futures_institute"),
    "申银万国期货研究所": ("申银万国期货", "futures_institute"),
    "方正中期": ("方正中期期货", "futures_institute"),
    "混沌天成": ("混沌天成期货", "futures_institute"),
    "混沌天成研究院": ("混沌天成期货", "futures_institute"),
    "紫金天风": ("紫金天风期货", "futures_institute"),
    "国投安信期货研究院": ("国投安信期货", "futures_institute"),
    "中粮期货研究院": ("中粮期货", "futures_institute"),
    "永安期货研究院": ("永安期货", "futures_institute"),
    "南华期货研究所": ("南华期货", "futures_institute"),
    "中信期货研究所": ("中信期货", "futures_institute"),
    "广发期货发展研究中心": ("广发期货", "futures_institute"),
    "主动型量化": ("主动型量化", "independent_research"),
    "量化方程式": ("量化方程式", "independent_research"),
    "开源证券/市场公开发表汇总": ("开源证券/市场公开发表汇总", "sellside_broker"),
    "Quant_KB": ("Research_KB", "independent_research"),
}

# Email / web domains for recovering missing broker attribution
DOMAIN_TO_INSTITUTION: dict[str, tuple[str, str]] = {
    "csc.com.cn": ("中信建投", "sellside_broker"),
    "citics.com": ("中信证券", "sellside_broker"),
    "gtja.com": ("国泰君安", "sellside_broker"),
    "gtht.com": ("国泰海通", "sellside_broker"),
    "htsc.com.cn": ("华泰证券", "sellside_broker"),
    "htsc.com": ("华泰证券", "sellside_broker"),
    "gf.com.cn": ("广发证券", "sellside_broker"),
    "htsec.com": ("海通证券", "sellside_broker"),
    "cmschina.com": ("招商证券", "sellside_broker"),
    "swsresearch.com": ("申万宏源", "sellside_broker"),
    "swhysc.com": ("申万宏源", "sellside_broker"),
    "xyzq.com.cn": ("兴业证券", "sellside_broker"),
    "cicc.com": ("中金公司", "sellside_broker"),
    "cicc.com.cn": ("中金公司", "sellside_broker"),
    "guosen.com.cn": ("国信证券", "sellside_broker"),
    "ebscn.com": ("光大证券", "sellside_broker"),
    "orientsec.com.cn": ("东方证券", "sellside_broker"),
    "cjsc.com": ("长江证券", "sellside_broker"),
    "cjsc.com.cn": ("长江证券", "sellside_broker"),
    "essence.com.cn": ("安信证券", "sellside_broker"),
    "sdicessence.com": ("国投证券", "sellside_broker"),
    "foundersc.com": ("方正证券", "sellside_broker"),
    "tfzq.com": ("天风证券", "sellside_broker"),
    "kysec.cn": ("开源证券", "sellside_broker"),
    "gszq.com": ("国盛证券", "sellside_broker"),
    "dwzq.com.cn": ("东吴证券", "sellside_broker"),
    "zts.com.cn": ("中泰证券", "sellside_broker"),
    "hcyjs.com": ("华创证券", "sellside_broker"),
    "hczq.com": ("华创证券", "sellside_broker"),
    "cindasc.com": ("信达证券", "sellside_broker"),
    "mszq.com": ("民生证券", "sellside_broker"),
    "hazq.com": ("华安证券", "sellside_broker"),
    "stocke.com.cn": ("浙商证券", "sellside_broker"),
    "nesc.cn": ("东北证券", "sellside_broker"),
    "swsc.com.cn": ("西南证券", "sellside_broker"),
    "pingan.com": ("平安证券", "sellside_broker"),
    "chinastock.com.cn": ("银河证券", "sellside_broker"),
    "ghzq.com.cn": ("国海证券", "sellside_broker"),
    "ctsec.com": ("财通证券", "sellside_broker"),
    "hx168.com.cn": ("华西证券", "sellside_broker"),
    "tebon.com.cn": ("德邦证券", "sellside_broker"),
    "bhzq.com": ("渤海证券", "sellside_broker"),
    "sxzq.com": ("山西证券", "sellside_broker"),
    "hfzq.com.cn": ("华福证券", "sellside_broker"),
    "west95582.com": ("西部证券", "sellside_broker"),
    "gjzq.com.cn": ("国金证券", "sellside_broker"),
    "glsc.com.cn": ("国联证券", "sellside_broker"),
    "gyzq.com.cn": ("国元证券", "sellside_broker"),
    "dxzq.net": ("东兴证券", "sellside_broker"),
    "bocichina.com": ("中银证券", "sellside_broker"),
    "cnpsec.com": ("中邮证券", "sellside_broker"),
    "cgws.com": ("长城证券", "sellside_broker"),
    "cfsc.com.cn": ("华鑫证券", "sellside_broker"),
    "tpyzq.com": ("太平洋证券", "sellside_broker"),
    "sczq.com.cn": ("首创证券", "sellside_broker"),
    "bcqhgs.com": ("宝城期货", "futures_institute"),
    "htfc.com": ("华泰期货", "futures_institute"),
    "orientfutures.com": ("东证期货", "futures_institute"),
    "gtjaf.com": ("国泰君安期货", "futures_institute"),
    "citicsf.com": ("中信期货", "futures_institute"),
    "yafco.com": ("永安期货", "futures_institute"),
    "nanhua.net": ("南华期货", "futures_institute"),
    "gffutures.com.cn": ("广发期货", "futures_institute"),
    "yhqh.com.cn": ("银河期货", "futures_institute"),
    "sywgqh.com": ("申银万国期货", "futures_institute"),
    "founderfu.com": ("方正中期期货", "futures_institute"),
    "wkjyqh.com": ("五矿期货", "futures_institute"),
    "ebfcn.com": ("光大期货", "futures_institute"),
    "htfutures.com": ("海通期货", "futures_institute"),
    "xzfutures.com": ("兴证期货", "futures_institute"),
    "xinhu.cn": ("新湖期货", "futures_institute"),
    "rdqh.com": ("瑞达期货", "futures_institute"),
    "firstfutures.com": ("一德期货", "futures_institute"),
    "zlqh.com": ("中粮期货", "futures_institute"),
    "chaosqh.com": ("混沌天成期货", "futures_institute"),
}

_PAREN_SUFFIX_RE = re.compile(r"[（(][^）)]*[）)]?.*$")
_CORP_SUFFIX_RE = re.compile(
    r"(?:股份有限公司|有限公司|集团|证券研究报告|经济与金融研究院|金融工程|"
    r"量化研究|衍生品研究院|发展研究中心|研发中心|研究中心|研究院|研究所|研究部|团队)+$"
)
_KNOWN_FUTURES_SORTED = sorted(KNOWN_FUTURES_INSTITUTES, key=len, reverse=True)
_KNOWN_BROKERS_SORTED = sorted(KNOWN_BROKERS, key=len, reverse=True)
_FUTURES_PREFIX_RE = re.compile(
    r"([\u4e00-\u9fff]{2,6}期货)(?:研究所|研究院|衍生品|研究|投资|宏观|策略|金融)?"
)


def _match_canonical(text: str) -> tuple[str, str] | None:
    s = text.strip()
    if not s:
        return None
    if s in INSTITUTION_ALIASES:
        return INSTITUTION_ALIASES[s]
    # Check futures institutes FIRST (so "华泰期货" isn't shadowed by "华泰证券")
    for f_name in _KNOWN_FUTURES_SORTED:
        if f_name in s:
            return (f_name, "futures_institute")
    for alias, target in sorted(INSTITUTION_ALIASES.items(), key=lambda kv: -len(kv[0])):
        if alias in s:
            return target
    for b_name in _KNOWN_BROKERS_SORTED:
        if b_name in s:
            return (b_name, "sellside_broker")
        short = b_name.replace("证券", "").replace("公司", "")
        if len(short) >= 2 and s == short:
            return (b_name, "sellside_broker")
    return None


def normalize_institution(
    raw_broker: str = "",
    title: str = "",
    abstract: str = "",
    channel: str = "",
) -> tuple[str, str]:
    """Resolve (canonical_institution, institution_type) with aggressive suffix cleanup & recovery."""
    # 1. Exact/alias check on channel and raw_broker
    for candidate in (channel, raw_broker):
        if not candidate:
            continue
        hit = _match_canonical(candidate)
        if hit is not None:
            return hit
        cleaned = _PAREN_SUFFIX_RE.sub("", candidate).strip()
        cleaned = re.sub(r"[\s·•/,，;；]+$", "", cleaned)
        cleaned = _CORP_SUFFIX_RE.sub("", cleaned).strip()
        if cleaned:
            hit = _match_canonical(cleaned)
            if hit is not None:
                return hit
            # Handle generic "<name>期货" or "<name>证券"
            if cleaned.endswith("期货") and len(cleaned) <= 8:
                return (cleaned, "futures_institute")
            if cleaned.endswith("证券") and len(cleaned) <= 8:
                return (cleaned, "sellside_broker")
            if 2 <= len(cleaned) <= 10 and not any(k in cleaned for k in ("研究", "报告", "专题", "点评", "金工", "量化")):
                if "期货" in raw_broker:
                    return (cleaned, "futures_institute")
                if "证券" in raw_broker:
                    return (cleaned, "sellside_broker")
                if "大学" in raw_broker or "学院" in raw_broker:
                    return (cleaned, "academic")
                return (cleaned, "independent_research")

    # 2. Recover from title + abstract + web/email domains when raw_broker is missing/unmatched
    blob = f"{title or ''} {abstract or ''}"
    blob_lower = blob.lower()
    for dom, target in DOMAIN_TO_INSTITUTION.items():
        if dom in blob_lower:
            return target
    # Check explicit futures names in title/abstract
    for f_name in _KNOWN_FUTURES_SORTED:
        if f_name in blob:
            return (f_name, "futures_institute")
    m_fut = _FUTURES_PREFIX_RE.search(title or "")
    if m_fut and len(m_fut.group(1)) >= 4:
        return (m_fut.group(1), "futures_institute")
    # Check explicit broker names in title or first 280 chars of abstract
    head = f"{title or ''} {(abstract or '')[:280]}"
    for b_name in _KNOWN_BROKERS_SORTED:
        if b_name in head:
            return (b_name, "sellside_broker")
    for alias, target in sorted(INSTITUTION_ALIASES.items(), key=lambda kv: -len(kv[0])):
        if len(alias) >= 4 and alias in head:
            return target

    # Last-resort clean raw_broker string if non-empty
    if raw_broker and raw_broker.strip():
        cleaned = _PAREN_SUFFIX_RE.sub("", raw_broker).strip()
        cleaned = _CORP_SUFFIX_RE.sub("", cleaned).strip()
        if cleaned and len(cleaned) <= 16:
            return (cleaned, "unknown")

    return ("未知机构", "unknown")


# ---------------------------------------------------------------------------
# Axis 2: Content Genre & Curation Depth
# ---------------------------------------------------------------------------
CONTENT_GENRES: tuple[str, ...] = (
    "deep_research",
    "factor_compendium",
    "overseas_digest",
    "periodic_monitor",
    "product_roadshow",
    "macro_outlook",
    "tool_news_note",
)

CURATION_TIERS: tuple[str, ...] = (
    "tier1_chart_verified",
    "tier2_structured_mined",
    "tier3_catalog_abstract",
)

# ---------------------------------------------------------------------------
# Axis 3: Asset Universe & Geography (pure instruments, zero strategy names)
# ---------------------------------------------------------------------------
MARKET_REGIONS: tuple[str, ...] = (
    "cn_onshore",
    "hk_connect",
    "us_global",
    "cross_border",
    "crypto_global",
)

ASSETS: tuple[str, ...] = (
    "equity",
    "etf_lof",
    "convertible_bond",
    "rates_bond",
    "credit_bond",
    "futures_commodity",
    "futures_index",
    "futures_treasury",
    "options_equity",
    "options_commodity",
    "fund_public_private",
    "fx_crypto",
    "multi_asset",
)

MIGRATION_DESKS: tuple[str, ...] = (
    "cn_equity",
    "futures_commodity",
    "futures_index",
    "futures_treasury",
    "etf_lof",
    "convertible_bond",
    "options",
)

MIGRATION_VERDICTS: tuple[str, ...] = (
    "native",
    "direct",
    "approx_500ms",
    "adapt_needed",
    "blocked_l3",
    "not_applicable",
    "unassessed",
)

# ---------------------------------------------------------------------------
# Axis 4: Research Domain & Strategy Tracks
# ---------------------------------------------------------------------------
RESEARCH_DOMAINS: tuple[str, ...] = (
    "alpha_factor",
    "timing_regime",
    "sector_style_rotation",
    "asset_allocation_fof",
    "derivatives_arb",
    "event_driven",
    "microstructure_execution",
    "portfolio_risk",
    "ai_ml_infrastructure",
    "market_survey",
)

STRATEGY_TRACKS: tuple[str, ...] = (
    "cs_multifactor",
    "index_enhancement",
    "smart_beta_dividend",
    "microcap_style",
    "limit_up_intraday",
    "quant_fundamental",
    "industry_rotation",
    "macro_cycle_clock",
    "crowding_sentiment_timing",
    "technical_morphology",
    "signal_processing_timing",
    "earnings_pead_analyst",
    "corporate_events",
    "broker_gold_stocks",
    "institutional_survey",
    "dragon_tiger_seats",
    "nlp_filings_sentiment",
    "graph_network_spillover",
    "cta_trend_momentum",
    "cta_term_structure_carry",
    "cta_fundamental_inventory",
    "cta_seat_oi_flow",
    "index_futures_basis_arb",
    "treasury_rates_curve",
    "etf_rotation_t0",
    "etf_pcf_arb",
    "cbond_multifactor_doublelow",
    "cbond_clause_pricing",
    "options_vrp_covered",
    "options_iv_skew_arb",
    "allweather_risk_parity",
    "fof_fund_selection",
    "fixed_income_plus",
    "hk_cross_border",
    "hft_market_making_lob",
    "optimal_execution_tca",
    "dl_rl_gp_mining",
)

LEGACY_ARCHETYPE_TO_TRACK: dict[str, tuple[str, str]] = {
    # archetype_id -> (strategy_track, research_domain)
    "D01_IND_MULTIDIM_ROTATION": ("industry_rotation", "sector_style_rotation"),
    "D01_SMARTBETA_DIVIDEND_TECH_THEME": ("smart_beta_dividend", "alpha_factor"),
    "D01_STYLE_MICROCAP_ROTATION": ("microcap_style", "sector_style_rotation"),
    "D01_AI_RL_DL_EXEC_ENGINE": ("dl_rl_gp_mining", "ai_ml_infrastructure"),
    "D01_BEHAVIOR_VOLMANAGED_CALENDAR": ("cs_multifactor", "alpha_factor"),
    "D01_TECH_BREAKOUT_MORPHOLOGY": ("technical_morphology", "timing_regime"),
    "D01_TIMING_DRAGON_TIGER_FLOW": ("dragon_tiger_seats", "timing_regime"),
    "D01_TIMING_VMD_SIGNAL_PROCESS": ("signal_processing_timing", "timing_regime"),
    "D01_FUND_MASTER_MOAT_DISTRESSED": ("quant_fundamental", "alpha_factor"),
    "D01_NETWORK_SPILLOVER_SIMILARITY": ("graph_network_spillover", "alpha_factor"),
    "D01_TRAD_ALPHA_FACTORS": ("cs_multifactor", "alpha_factor"),
    "D01_TIMING_MARGIN_CSFC": ("crowding_sentiment_timing", "timing_regime"),
    "D01_TIMING_CORR_NET_SPECTRUM": ("crowding_sentiment_timing", "timing_regime"),
    "D01_AI_NLPTEXT_IR_FILINGS": ("nlp_filings_sentiment", "ai_ml_infrastructure"),
    "D02_EV_PREDISCLOSURE_CALENDAR": ("earnings_pead_analyst", "event_driven"),
    "D02_EV_SPO_MA_INCENTIVE_SUBNEW": ("corporate_events", "event_driven"),
    "D02_EV_ANALYST_SURPRISE": ("earnings_pead_analyst", "event_driven"),
    "D03_CBOND_TIERED_FACTOR": ("cbond_multifactor_doublelow", "alpha_factor"),
    "D03_CBOND_CLAUSE_PRICING_REGIME": ("cbond_clause_pricing", "derivatives_arb"),
    "D04_ETF_BOND_ARB_PCF": ("etf_pcf_arb", "derivatives_arb"),
    "D04_ETF_ROTATION_INTRADAY": ("etf_rotation_t0", "sector_style_rotation"),
    "D05_CTA_INVENTORY_FUNDAMENTAL": ("cta_fundamental_inventory", "alpha_factor"),
    "D05_CTA_SEAT_MICRO_TREND": ("cta_seat_oi_flow", "alpha_factor"),
    "D06_IDX_FUT_BASIS_SENTIMENT": ("index_futures_basis_arb", "derivatives_arb"),
    "D07_OPT_SURFACE_SYNTH_SKEW": ("options_iv_skew_arb", "derivatives_arb"),
    "D07_OPT_VRP_COVERED": ("options_vrp_covered", "derivatives_arb"),
    "D08_RATES_TIMING_CURVE": ("treasury_rates_curve", "timing_regime"),
    "D09_MACRO_COMMODITY_EQUITY_GOLD": ("macro_cycle_clock", "asset_allocation_fof"),
    "D09_MACRO_ALLWEATHER_CLOCK": ("allweather_risk_parity", "asset_allocation_fof"),
    "D10_HK_STANDALONE_CROSS": ("hk_cross_border", "sector_style_rotation"),
    "D11_L3_MBO_INTRADAY_ALPHA": ("limit_up_intraday", "microstructure_execution"),
    "D12_FUND_HOLDING_CROWDING_EQUITY": ("fof_fund_selection", "sector_style_rotation"),
    "D12_FOF_FIXED_INCOME_PLUS": ("fixed_income_plus", "asset_allocation_fof"),
}

# ---------------------------------------------------------------------------
# Axis 5: Unified Cross-Asset Economic Factor Taxonomy (12 L1 -> 53 L2)
# ---------------------------------------------------------------------------
ECONOMIC_L1: tuple[str, ...] = (
    "momentum_trend",
    "reversal_mean_reversion",
    "volatility_higher_moments",
    "liquidity_microstructure",
    "order_flow_positioning",
    "valuation_carry_term",
    "fundamental_quality_growth",
    "expectations_events",
    "behavioral_crowding",
    "network_graph_alt",
    "macro_cross_asset",
    "ml_composite_meta",
)

ECONOMIC_L2_BY_L1: dict[str, tuple[str, ...]] = {
    "momentum_trend": (
        "ts_momentum",
        "cs_momentum",
        "amplitude_vol_cut_momentum",
        "breakout_technical",
        "lead_lag_spillover",
    ),
    "reversal_mean_reversion": (
        "short_term_reversal",
        "intraday_overnight_reversal",
        "extreme_return_reversal",
        "w_cut_reversal",
        "gap_reversion",
    ),
    "volatility_higher_moments": (
        "realized_vol_idiosyncratic",
        "skewness_kurtosis_jump",
        "range_amplitude",
        "implied_vol_vrp_skew",
    ),
    "liquidity_microstructure": (
        "turnover_amihud_illiq",
        "lob_imbalance_depth",
        "order_flow_ofi_trade",
        "smart_money_cutting",
        "spread_impact_exec",
    ),
    "order_flow_positioning": (
        "order_size_flow",
        "northbound_foreign_flow",
        "margin_lending_flow",
        "futures_oi_seat_holdings",
        "fund_institution_holdings",
    ),
    "valuation_carry_term": (
        "equity_valuation_ep_bp",
        "futures_roll_basis_carry",
        "rates_yield_curve_carry",
        "cbond_premium_parity",
        "dividend_yield",
    ),
    "fundamental_quality_growth": (
        "profitability_quality",
        "growth_acceleration",
        "investment_leverage_solvency",
        "commodity_inventory_profit",
    ),
    "expectations_events": (
        "analyst_revision_target",
        "earnings_surprise_pead",
        "corporate_action_event",
        "survey_goldstock_attention",
    ),
    "behavioral_crowding": (
        "disposition_cgo_salience",
        "herding_attention_noise",
        "crowding_bubble_risk",
        "calendar_seasonality",
    ),
    "network_graph_alt": (
        "holding_flow_network",
        "supply_chain_industry_graph",
        "nlp_text_sentiment",
        "similarity_pattern",
    ),
    "macro_cross_asset": (
        "growth_inflation_credit",
        "liquidity_rates_fx",
        "commodity_equity_linkage",
        "style_risk_beta",
    ),
    "ml_composite_meta": (
        "dl_sequence_embedding",
        "gp_symbolic_alpha",
        "rl_dynamic_weighting",
        "multi_factor_combiner",
    ),
}

ECONOMIC_L2: tuple[str, ...] = tuple(
    sub for subs in ECONOMIC_L2_BY_L1.values() for sub in subs
)

L2_TO_L1: dict[str, str] = {
    sub: l1 for l1, subs in ECONOMIC_L2_BY_L1.items() for sub in subs
}

ECONOMIC_L1_ZH: dict[str, str] = {
    "momentum_trend": "动量与趋势",
    "reversal_mean_reversion": "反转与均值回归",
    "volatility_higher_moments": "波动率与高阶矩",
    "liquidity_microstructure": "流动性与微观结构",
    "order_flow_positioning": "资金流与持仓席位",
    "valuation_carry_term": "估值与期限展期Carry",
    "fundamental_quality_growth": "基本面质量与成长",
    "expectations_events": "预期修正与事件驱动",
    "behavioral_crowding": "行为金融与拥挤度",
    "network_graph_alt": "关联网络与另类文本",
    "macro_cross_asset": "宏观与跨资产映射",
    "ml_composite_meta": "AI/ML与多因子合成",
}

ECONOMIC_L2_ZH: dict[str, str] = {
    "ts_momentum": "时序动量",
    "cs_momentum": "截面动量",
    "amplitude_vol_cut_momentum": "振幅/波动切割动量",
    "breakout_technical": "技术突破与形态",
    "lead_lag_spillover": "领先滞后与动量溢出",
    "short_term_reversal": "短期截面反转",
    "intraday_overnight_reversal": "日内/隔夜反转",
    "extreme_return_reversal": "极端收益反转",
    "w_cut_reversal": "W式切割/理想反转",
    "gap_reversion": "缺口回补与均值回归",
    "realized_vol_idiosyncratic": "已实现/特质波动率",
    "skewness_kurtosis_jump": "偏度/峰度/跳跃",
    "range_amplitude": "振幅与极差",
    "implied_vol_vrp_skew": "隐含波动率/VRP/偏度",
    "turnover_amihud_illiq": "换手率与Amihud非流动性",
    "lob_imbalance_depth": "盘口失衡与深度",
    "order_flow_ofi_trade": "OFI与主动成交流",
    "smart_money_cutting": "聪明钱切割",
    "spread_impact_exec": "价差冲击与执行成本",
    "order_size_flow": "大小单分级资金流",
    "northbound_foreign_flow": "北向与外资流",
    "margin_lending_flow": "两融与杠杆资金",
    "futures_oi_seat_holdings": "期货持仓与席位",
    "fund_institution_holdings": "公募/机构持仓",
    "equity_valuation_ep_bp": "股票估值(EP/BP/EV)",
    "futures_roll_basis_carry": "期货基差/展期/Carry",
    "rates_yield_curve_carry": "利率曲线与利差Carry",
    "cbond_premium_parity": "转债溢价与平价",
    "dividend_yield": "股息率与股东回报",
    "profitability_quality": "盈利能力与质量",
    "growth_acceleration": "成长与加速度",
    "investment_leverage_solvency": "投资/杠杆/偿债",
    "commodity_inventory_profit": "商品库存/仓单/利润",
    "analyst_revision_target": "分析师预期修正与目标价",
    "earnings_surprise_pead": "业绩超预期与PEAD",
    "corporate_action_event": "公司行动事件",
    "survey_goldstock_attention": "机构调研与金股",
    "disposition_cgo_salience": "处置效应/CGO/凸显理论",
    "herding_attention_noise": "羊群效应与注意力",
    "crowding_bubble_risk": "拥挤度与泡沫风险",
    "calendar_seasonality": "日历与季节性",
    "holding_flow_network": "持仓/资金关联网络",
    "supply_chain_industry_graph": "产业链与图谱网络",
    "nlp_text_sentiment": "NLP文本情绪与招聘",
    "similarity_pattern": "历史相似形态",
    "growth_inflation_credit": "增长/通胀/信用周期",
    "liquidity_rates_fx": "流动性/利率/汇率",
    "commodity_equity_linkage": "商品-权益跨资产联动",
    "style_risk_beta": "风格因子与宏观Beta",
    "dl_sequence_embedding": "深度学习时序表示",
    "gp_symbolic_alpha": "遗传编程/符号挖因子",
    "rl_dynamic_weighting": "强化学习动态加权",
    "multi_factor_combiner": "多因子合成与择时",
}

# ---------------------------------------------------------------------------
# Axis 6: Temporal Frequency
# ---------------------------------------------------------------------------
INPUT_FREQS: tuple[str, ...] = (
    "tick_l3",
    "snapshot_500ms",
    "snapshot_3s",
    "intraday_1m",
    "intraday_multi_min",
    "daily",
    "weekly",
    "monthly_quarterly",
    "event_irregular",
    "unspecified",
)

HOLDING_HORIZONS: tuple[str, ...] = (
    "ultra_hft_sec",
    "intraday",
    "short_swing",
    "medium_swing",
    "long_term",
    "multi_horizon",
    "unspecified",
)

# ---------------------------------------------------------------------------
# Axis 7: Data Requirements & Reproducibility
# ---------------------------------------------------------------------------
DATA_TIERS: tuple[str, ...] = (
    "price_daily_ohlcv",
    "price_intraday_1m",
    "l2_orderbook_snapshot",
    "l3_tick_order_trade",
    "order_flow_tiered",
    "fundamental_pit",
    "analyst_consensus",
    "holdings_flow_inst",
    "corporate_events_pit",
    "futures_oi_term_seats",
    "futures_spot_inventory",
    "rates_macro_indicators",
    "cbond_terms_quotes",
    "options_iv_greeks",
    "etf_iopv_pcf_fund_nav",
    "alt_text_nlp_graph",
)

REPRODUCIBILITY: tuple[str, ...] = (
    "ready_formula",
    "needs_feature_eng",
    "needs_alt_or_external_data",
    "conceptual_only",
    "unassessed",
)

# ---------------------------------------------------------------------------
# Axis 8: Methodology
# ---------------------------------------------------------------------------
METHODOLOGIES: tuple[str, ...] = (
    "closed_form_formula",
    "statistical_econometric",
    "cross_sectional_sorting",
    "time_series_signal",
    "signal_processing",
    "graph_network",
    "tree_boosting",
    "deep_learning",
    "reinforcement_learning",
    "symbolic_gp_agent",
    "nlp_llm",
    "convex_portfolio_opt",
    "pricing_arbitrage",
    "event_study",
)

# ---------------------------------------------------------------------------
# Axis 9: Empirical Validation & Lifecycle
# ---------------------------------------------------------------------------
KB_STATUS: tuple[str, ...] = (
    "tier1_verified",
    "tier2_mined",
    "tier3_indexed",
    "needs_fulltext",
)

FACTOR_SOURCE_COLLECTIONS: tuple[str, ...] = (
    "curated_digest",
    "broker_extracted",
    "factor_calendar",
)

EMPIRICAL_STATUS: tuple[str, ...] = (
    "untested",
    "broker_reported",
    "local_oos_verified_strong",
    "local_oos_verified_weak",
    "local_redundant",
    "local_falsified",
    "impl_bug_flagged",
    "blocked_data",
)

REQUIRED_REPORT_FIELDS: tuple[str, ...] = (
    "schema_version",
    "doc_id",
    "title",
    "source_type",
    "institution",
    "institution_type",
    "report_date",
    "year",
    "content_genre",
    "curation_tier",
    "is_overseas_translation",
    "market_region",
    "primary_assets",
    "applicable_assets",
    "migration_matrix",
    "research_domain",
    "strategy_tracks",
    "economic_l1",
    "economic_l2",
    "input_freq",
    "holding_horizon",
    "data_tiers",
    "reproducibility",
    "methodology",
    "kb_status",
    "abstract",
)

REQUIRED_FACTOR_FIELDS: tuple[str, ...] = (
    "schema_version",
    "factor_id",
    "doc_id",
    "source_collection",
    "title_zh",
    "primary_assets",
    "applicable_assets",
    "economic_l1",
    "economic_l2",
    "data_tiers",
    "input_freq",
    "holding_horizon",
    "direction",
    "is_executable_dsl",
    "expression",
    "formula_desc",
    "economic_rationale",
    "methodology",
    "empirical_status",
    "superseded_by_curated",
    "institution",
    "year",
    "report_title",
    "extraction_method",
)
