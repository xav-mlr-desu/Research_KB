---
schema_version: '2.0'
doc_id: rafi_arnott_2026_trifecta_indexing
title: 'Trifecta: A Fundamental Revolution in Indexing'
source_type: academic_paper
institution: Research_Affiliates
institution_type: buy_side_quant
source_channel: Research Affiliates Articles
series: Research Affiliates Publications
authors:
- Rob Arnott
- Chris Brightman
report_date: '2026-01-01'
year: '2026'
publish_date: '2026-01-01'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- futures_index
migration_matrix:
  cn_equity: direct
  futures_commodity: not_applicable
  futures_index: adapt_needed
  futures_treasury: not_applicable
  etf_lof: direct
  convertible_bond: not_applicable
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- smart_beta_dividend
- index_enhancement
- quant_fundamental
- cs_multifactor
economic_l1:
- fundamental_quality_growth
- valuation_carry_term
economic_l2:
- growth_acceleration
- equity_valuation_ep_bp
- dividend_yield
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- price_daily_ohlcv
- fundamental_pit
reproducibility: needs_feature_eng
methodology:
- cross_sectional_sorting
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- RAFI:ARNOTT_2026_TRIFECTA
source_url: https://www.rafi.com/research/publications/articles/1106-trifecta-a-fundamental-revolution-in-indexing
digest_rel_path: digests/2026/Research_Affiliates/2026-01-01_rafi_arnott_2026_trifecta_indexing.md
abstract: Rob Arnott 与 Chris Brightman 系统总结 Research Affiliates 过去二十年非价格指数化范式，并将其统一拓展至价值、核心与成长三大细分领域，提出“Trifecta”基本面指数矩阵：（1）RAFI（价值：基本面选股+基本面加权，指标为销售额、现金流、股息与账面价值）；（2）RACWI（核心：基本面选股+市值加权，剔除传统市值指数调样“追涨杀跌”损耗）；（3）RAFIG（成长：按销售额、盈利能力与研发支出的历史真实百分比增速选股，再按真实增长的美元绝对规模加权，彻底剥离估值倍数与预期炒作）。基于 1998-04 至 2025-12（Compustat/CRSP/FactSet，上市后含实盘）跨美国、发达非美、新兴市场与全球四大区域的回测，三者全部显著跑赢传统市值基准：美国市场 RAFI/RACWI/RAFIG 年化超额分别达 +2.5%（IR 1.00）、+0.7%（IR 0.47，2021-09 上市后实盘相对 Russell 1000 达 +167bps/年）与 +4.7%（IR 0.67，夏普 0.62 vs 0.42）；新兴市场 RAFI 超额高达 +4.6%（IR 1.02）。CAPM 与 Carhart 四因子归因（Table A-1/A-2，1998-04 至 2025-09）证实 12 组策略-区域组合中 11 组四因子 Alpha 统计显著为正（如 RAFIG 全球 Alpha +6.5%，t=3.96），且 RAFIG 相对传统成长指数呈现明显“反动量”特征（WML 载荷 -0.06 至 -0.29），印证传统成长指数隐含高强度追高动量。
---

# Trifecta: A Fundamental Revolution in Indexing

## 1. 元数据与来源说明

- **标题**：Trifecta: A Fundamental Revolution in Indexing
- **作者**：Rob Arnott（Partner, Chair, Research Affiliates）、Chris Brightman, CFA（Partner, Senior Advisor, Research Affiliates）
- **机构归属**：`Research_Affiliates`（`buy_side_quant`）
- **出版与日期**：PDF 封面印刷 **January 2026**（页脚 `Generated on 01/11/26`–`01/12/26`，PDF 元数据 `creationDate: 2026-01-12`，共 17 页）
- **来源链接**：<https://www.rafi.com/research/publications/articles/1106-trifecta-a-fundamental-revolution-in-indexing>
- **核验方式**：全文 17 页提取文本逐字通读，并高清渲染视觉核验 **Page 3（Table 1）、Page 4（Table 2 & Fig. 1）、Page 6（Table 3 & Fig. 2）、Page 8（Table 4 & Fig. 3）、Page 12（Table A-1）、Page 13（Table A-2）**——所有核心表格与图像在文本提取中均丢失，以下数字 100% 取自视觉核验。

## 2. 核心方法论框架与三大 Alpha 来源

### 2.1 Research Affiliates “Trifecta” 统一构建矩阵

传统市值加权（CW）指数依赖市场有效假说；一旦价格存在均值回归误差，将**选股（Selection）**或**加权（Weighting）**与股价脱钩即可系统性捕获非价格 Alpha：

| 策略家族 | 赛道定位 | 选股锚点（Selection） | 加权锚点（Weighting） | 核心基本面输入 | 实盘发布日期（End Note 3, 9, Table 3/4） |
|---|---|---|---|---|---|
| **RAFI** | 价值（Value） | 基本面经济规模（完全忽略股价与市值） | 基本面经济规模 | 销售额（Sales）、现金流（Cash Flow）、股息（Dividends）、账面价值（Book Value） | FTSE-RAFI 2005-11/12（US/Dev），EM 2007-03，All World 2007-12；Russell RAFI 2011-02；RAFI 自有 2017-01 |
| **RACWI** | 核心（Core） | 基本面经济规模（与传统 CW 约 5%–10% 成分差异） | 流通市值（Market Cap / Float） | 同 RAFI 经济规模度量（避免调样时追高纳入/杀跌剔除） | **2021-09-17**（RACWI Global） |
| **RAFIG** | 成长（Growth） | **历史真实百分比增速**（彻底剔除 PE 等估值倍数与预期增速） | **真实业务扩张的美元绝对规模**（兼顾体量 × 增速） | 销售额增速、盈利能力（Profitability）增长、研发支出（R&D）增长 | **2025-07-17** |

### 2.2 三类 Alpha 分解机制（Sec. "Where Does the Alpha Come From?"）

1. **动态价值倾斜 Alpha（Dynamic Value Tilt Alpha，仅 RAFI）**：价值与成长估值差越大时 RAFI 价值倾斜越深，反之越浅（2007 年较温和，2025 年显著深于传统 CW 价值指数），在估值均值回归时提供额外弹性。
2. **再平衡 Alpha（Rebalancing Alpha，RAFI & RAFIG）**：定期将组合回调至基本面锚点，对基本面未证实的暴涨股减仓、对未证实的暴跌股加仓（contra-trading pricing noise）。
3. **选股 Alpha（Selection Alpha，RAFI / RACWI / RAFIG 共有）**：规避传统市值指数“价格暴涨→纳入、价格崩盘→剔除”的调样负 Alpha，要求基本面验证价格变动（可能晚进下一个 Nvidia，但系统性避开 Lucid 式自由落体）。

## 3. 实证数据口径、关键指标与审计警示

> **口径提示**：数据来源 Compustat、CRSP 与 FactSet；上市前为模拟回测（simulated），上市后衔接实盘指数（含股息再投资），**不含交易成本与管理费**。

### 3.1 美国市场 Trifecta 总览（Table 1 视觉核验精确值，Apr 1998–Dec 2025）

| 策略 / 基准 | 年化收益 | 年化波动率 | 夏普比率 | 超额收益 | 跟踪误差 | 信息比率 (IR) |
|---|---:|---:|---:|---:|---:|---:|
| **RAFI US** | **10.1%** | 15.4% | **0.52** | **+2.5%** | 2.4% | **1.00** |
| Russell 1000 Value | 7.6% | 15.4% | 0.36 | — | — | — |
| **RACWI US** | **9.5%** | 15.1% | **0.49** | **+0.7%** | 1.5% | **0.47** |
| Russell 1000 | 8.8% | 15.6% | 0.43 | — | — | — |
| **RAFI Growth US** | **14.2%** | 19.6% | **0.62** | **+4.7%** | 7.1% | **0.67** |
| Russell 1000 Growth | 9.5% | 17.7% | 0.42 | — | — | — |

### 3.2 分区域回测与实盘汇总（Table 2–4 视觉核验精确值，Apr 1998–Dec 2025）

| 家族 | 区域（基准） | 策略收益 / 波动 / 夏普 | 基准收益 / 波动 / 夏普 | 年化超额 | 跟踪误差 | IR |
|---|---|---|---|---:|---:|---:|
| **RAFI** | US（R1000V） | 10.1% / 15.4% / 0.52 | 7.6% / 15.4% / 0.36 | +2.5% | 2.4% | **1.00** |
| **RAFI** | Dev ex-US（MSCI W ex-US V） | 8.3% / 16.6% / 0.37 | 6.6% / 17.3% / 0.26 | +1.6% | 2.5% | **0.66** |
| **RAFI** | EM（MSCI EM V） | 11.8% / 23.3% / 0.42 | 7.2% / 21.6% / 0.24 | **+4.6%** | 4.5% | **1.02** |
| **RAFI** | Global（MSCI ACWI V） | 9.3% / 15.7% / 0.46 | 6.7% / 15.8% / 0.29 | +2.6% | 2.4% | **1.10** |
| **RACWI** | US（R1000） | 9.5% / 15.1% / 0.49 | 8.8% / 15.6% / 0.43 | +0.7% | 1.5% | **0.47** |
| **RACWI** | Dev ex-US（MSCI W ex-US） | 6.7% / 16.1% / 0.28 | 6.0% / 16.4% / 0.24 | +0.7% | 1.2% | **0.57** |
| **RACWI** | EM（MSCI EM） | 8.4% / 21.5% / 0.29 | 7.1% / 21.6% / 0.23 | +1.2% | 2.5% | **0.49** |
| **RACWI** | Global（MSCI ACWI） | 8.3% / 15.4% / 0.40 | 7.5% / 15.6% / 0.34 | +0.8% | 1.0% | **0.78** |
| **RAFIG** | US（R1000G） | 14.2% / 19.6% / 0.62 | 9.5% / 17.7% / 0.42 | **+4.7%** | 7.1% | **0.67** |
| **RAFIG** | Dev ex-US（MSCI W ex-US G） | 8.0% / 18.6% / 0.32 | 5.1% / 16.5% / 0.18 | +2.9% | 7.3% | **0.39** |
| **RAFIG** | EM（MSCI EM G） | 10.0% / 25.9% / 0.31 | 6.9% / 22.2% / 0.22 | +3.1% | 9.9% | **0.31** |
| **RAFIG** | Global（MSCI ACWI G） | 12.2% / 20.3% / 0.50 | 7.9% / 16.6% / 0.35 | +4.3% | 8.8% | **0.48** |

- **RACWI 实盘亮点（正文 p.7）**：自 2021-09 上市以来，RACWI US 相对 Russell 1000 实盘年化超额约 **+167 bps**（相对 S&P 500 约为其一半）。
- **累计相对财富（Fig. 1–3）**：RAFI EM 累计相对财富超基准 **3 倍**（Fig. 1 终值约 *~3.05×*），RAFI US/Global 约 *~1.8×*；RACWI US/Dev ex-US 约 *~1.2×*、EM 约 *~1.36×*；RAFIG US 约 *~3.2×*、Global 约 *~2.9×*、Dev ex-US 与 EM 约 *~2.1–2.2×*（均为图中视觉近似）。

### 3.3 因子归因检验（Table A-1 & Table A-2 视觉核验精确值，Apr 1998–Sep 2025）

> 注：End Note 19 说明，回归中“市场因子”采用对应区域**可投资基准超额收益**（而非 FF 市场组合），故 RAFI 相对 R1000V 的 HML 载荷接近 0 反映的是“相对基准中性”。

| 策略 | 区域 | CAPM Alpha (t-stat) | Beta | 四因子年化 Alpha (t-stat) | SMB | HML | WML | R² |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **RAFI** | US | 2.3% (5.02) | 0.99 | **2.5% (5.48)** | 0.03 | -0.03 | -0.03 | 0.98 |
| **RAFI** | Dev ex-US | 1.7% (3.85) | 0.95 | **1.4% (3.09)** | 0.09 | 0.00 | 0.03 | 0.98 |
| **RAFI** | EM | 4.1% (5.00) | 1.06 | **4.8% (5.18)** | 0.01 | -0.03 | -0.04 | 0.97 |
| **RAFI** | Global | 2.5% (5.56) | 0.98 | **2.4% (5.33)** | 0.09 | 0.04 | 0.01 | 0.98 |
| **RACWI** | US | 0.8% (3.21) | 0.96 | **0.8% (3.69)** | -0.06 | 0.04 | 0.00 | 1.00 |
| **RACWI** | Dev ex-US | 0.7% (3.15) | 0.98 | **0.5% (2.54)** | 0.00 | 0.06 | -0.01 | 1.00 |
| **RACWI** | EM | 1.2% (2.52) | 0.99 | **0.6% (1.20)** | 0.07 | 0.07 | 0.00 | 0.99 |
| **RACWI** | Global | 0.8% (4.32) | 0.98 | **0.6% (4.26)** | -0.01 | 0.06 | 0.00 | 1.00 |
| **RAFIG** | US | 4.3% (3.18) | 1.03 | **4.8% (3.57)** | 0.20 | -0.01 | **-0.06** | 0.89 |
| **RAFIG** | Dev ex-US | 2.9% (2.10) | 1.04 | **4.3% (2.91)** | -0.08 | 0.00 | **-0.14** | 0.86 |
| **RAFIG** | EM | 3.1% (1.67) | 1.08 | **7.8% (3.84)** | 0.08 | -0.18 | **-0.29** | 0.87 |
| **RAFIG** | Global | 3.8% (2.32) | 1.10 | **6.5% (3.96)** | 0.19 | -0.32 | **-0.16** | 0.84 |

### 3.4 审计警示与原文瑕疵

1. **原文印刷错误（已核验）**：
   - Page 8 **Table 4** 表头第一列误印为 `RACWI Family`（实际内容全部为 `RAFI Growth`）；
   - Page 4 正文写 `RAFI US` 信息比率 `1.01`（Table 1/2 中均印为 `1.00`）；
   - End Note 6 写“九个区域策略（all nine regional strategies）中有八个四因子 Alpha 显著”（仅排除 Global 汇总行），但 Table A-2 实际展示 12 行且 `RACWI EM` t=1.20 不显著，其余 11 行全部 t>2.54 显著。
2. **公式细节未披露**：本文未公开四因子基本面规模复合权重、RAFIG 百分比增速与美元增速的精确合成公式、平滑回看年数及调仓周期（细节分散在引用专利与 Arnott et al. 2025 *"Fundamental Growth"* SSRN 工作论文中）。
3. **回测与成本边界**：**RAFIG 实盘仅自 2025-07-17 起步（不足半年）**，RACWI 实盘仅约 4 年；全表未扣除交易成本与管理费，RAFIG 高达 7.1%–9.9% 的跟踪误差亦意味着较高的换手与容量检验需求。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Ashare_LFT（A 股权益 / 指数增强 / Smart Beta）** | `direct` | 仅需 A 股 PIT 财务报表（营收、经营现金流、分红、净资产、归母利润、研发费用）与自由流通市值（`fundamental_pit`、`price_daily_ohlcv`）。 | **新兴市场效应在 A 股极具验证价值**（原文 EM 市场 RAFI 超额高达 +4.6%、RACWI +1.2%）：（1）**RACWI 思路改造宽基选股池**：在中证 300/500/800 池外，以“经济规模分位”替代纯市值进出缓冲，规避 A 股题材炒作飙升股被指数高点纳入（如历史上创业板/新能源高位纳入效应）；（2）**RAFIG 复现真实成长因子**：构造剔除估值倍数的“**营收/盈利/研发 百分比增速 × 美元/人民币绝对增量**”双维复合因子，特别检验其在 A 股是否呈负向 WML 载荷（低拥挤成长 Alpha）。 |
| **ETF / LOF（Smart Beta 产品筛选）** | `direct` | 可对照国内基本面 50/120、国证价值/成长及全指红利等指数编制规则。 | 在挑选 A 股“成长 ETF”时警惕传统成长指数本质为“高 PE 动量组合”；优先关注按真实营收/利润/研发扩张加权的编制方案。 |
| **Futures（股指期货 IF/IH/IC/IM）** | `adapt_needed` | 需自建基于 A 股 Trifecta 组合的多空基差或风格对冲组合。 | 可将 RAFIG vs 传统成长指数的价差作为成长板块拥挤度代理，不直接用于期货单边高频交易。 |
| **hft_maker（高频做市）** | `not_applicable` | — | 本文为低频基本面指数编制研究，不适用于高频做市。 |
