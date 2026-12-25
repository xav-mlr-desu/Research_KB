---
schema_version: '2.0'
doc_id: twosigma_2019_forecasting_factor_returns
title: Forecasting Factor Returns
source_type: academic_paper
institution: Two_Sigma
institution_type: buy_side_quant
source_channel: Two Sigma Thematic Research
series: Two Sigma Factor Lens Series
authors:
- Geoff Duncombe
- Mike Nigro
- Bradley Kay
report_date: '2019-05-14'
year: '2019'
publish_date: '2019-05-14'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- equity
- rates_bond
- credit_bond
- futures_commodity
applicable_assets:
- multi_asset
- equity
- rates_bond
- credit_bond
- futures_commodity
- futures_index
- futures_treasury
- etf_lof
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: asset_allocation_fof
strategy_tracks:
- allweather_risk_parity
- cta_term_structure_carry
- cs_multifactor
- treasury_rates_curve
economic_l1:
- macro_cross_asset
- valuation_carry_term
- ml_composite_meta
economic_l2:
- style_risk_beta
- growth_inflation_credit
- liquidity_rates_fx
- futures_roll_basis_carry
- multi_factor_combiner
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- price_daily_ohlcv
- rates_macro_indicators
- futures_spot_inventory
reproducibility: ready_formula
methodology:
- statistical_econometric
- closed_form_formula
- convex_portfolio_opt
kb_status: tier1_verified
external_report_ids:
- TWOSIGMA:2019_FORECASTING_FACTORS
source_url: https://www.twosigma.com/articles/thematic-research-forecasting-factor-returns/
digest_rel_path: digests/2019/Two_Sigma/2019-05-14_twosigma_2019_forecasting_factor_returns.md
abstract: 报告基于 Two Sigma Factor Lens 框架，利用跨越逾百年的长历史代理序列（如 1870–2015 利率、1900–2015 全球股市、1970–2018 商品期货及 1983/1990–2018 信用债），构建一套将“流动性优先分层正交化（hierarchical orthogonalization）+ 20 年半衰期指数加权 + 截面均值 50% 收缩”结合的长期因子风险溢价预测方法。研究发现：仅依赖 1970 年后“利率大山”下行顺风期会导致主权债夏普看似高于股票（10 国样本），拉长至 1900 年后（21 国及含中俄归零损失的 DMS 全球指数）股市超额夏普（0.31）显著高于债券（0.12，t≈2.0）；商品异质性极强，需拆分为六大板块检验，通过高功效的“期货总回报减现货涨幅”面板回归（24 个 S&P GSCI 合约，1970–2018），仅能源（年化 2.0%，t=3.54）、工业金属（4.8%，t=5.87）与流动性受限的活畜（3.1%，t=3.00）显著；新兴市场在剥离发达市场股/债/信用/商品暴露后残差正交因子夏普近零或为负（Combined EM 等权 -0.12、指数加权 -0.24），证实“有风险无正交溢价”。最终识别出 5 个具备长期正溢价与高容量的正交大类因子（预期夏普截至 2018-12-31）：Equity 0.35、Interest Rates 0.25、Energy 0.23、Credit 0.21、Industrial Metals 0.19，其余（其他商品、EM、外汇、本土股票）均设为 0.00。Appendix A 面板回归验证：向截面均值收缩（而非向常数收缩）在 3 年与 5 年预测期上具有统计显著性（20 年半衰期下 Driscoll-Kraay t=2.92 与 3.09，β₁=0.50 与 0.43）。
---

# Forecasting Factor Returns

## 1. 元数据与来源说明

- **标题**：Forecasting Factor Returns
- **作者**：Geoff Duncombe（Chief Investment Officer, Two Sigma Advisers）、Mike Nigro（Head of Client Solutions Research）、Bradley Kay（Head of Thematic Research）
- **机构归属**：`Two_Sigma`（`buy_side_quant`）
- **日期核验**：PDF 元数据 `creationDate` 为 `2019-05-08`，官网文章发布日期 **2019-05-14**，全文数据截止日期为 **2018-12-31**（共 30 页）。
- **来源链接**：<https://www.twosigma.com/articles/thematic-research-forecasting-factor-returns/>
- **核验方式**：全文 30 页提取文本逐节精读，并对存在矢量图或缺失公式的关键页面进行高清渲染核验：Page 10（Exhibit 4 信用残差相关热力图）、Page 11（Exhibit 5 正交信用累计收益与 Exhibit 6 表格）、Page 16（Exhibit 11 新兴市场方差分解图）、Page 21（Appendix A 回归方程）、Page 22（Exhibit 15 面板回归完整数值表）。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 分层正交化（Hierarchical Orthogonalization）五步法（Sec. I & VIII）

Two Sigma 不采用宏观变量回归或 PCA 主成分，而是直接从**可交易大类资产**出发，按流动性由高到低设定层级顺序（最底层为 `Interest Rates` 与 `Equity`），逐步剥离低流动性资产对高流动性因子的时变 Beta 暴露，得到正交残差因子（orthogonal factor），用于长期风险溢价估计：

1. **最大可得历史回溯**：利用长历史学术数据集跨越“利率大山”等单边宏观周期；
2. **同类资产合并**：如将美国与欧洲 IG/HY 公司债合成为单一 `Credit` 因子（避免同一底层风险在不同资产上产生套利/重复检验）；
3. **流动性层级残差化**：新资产收益对更流动因子（如股、债）做指数加权（20 年半衰期）滚动回归，提取残差收益检验是否具备正交溢价；
4. **显著性与基本面双重筛选**：仅保留统计/经济显著且有理论支撑的正溢价因子（`Other Commodities`、`EM`、`Foreign Currency`、`Local Equity` 预期溢价强制设为 `0.00`）；
5. **联合预测与收缩估计（四步数值流程）**：
   - 计算各宽基资产代理的货币对冲历史夏普比率，默认采用 **半衰期 20 年** 的指数加权均值与波动率；
   - **利率特例折价（Haircut）**：因 1980 年后收益率自高位持续降至 0–3% 不可复制，主权债改用 1870/1900 年以来**等权长期均值**（`0.20`），并对信用债及商品等短历史资产中嵌入的股/债暴露按长期预期夏普进行调整；
   - **截面 50% 收缩**：对所有被认定具有正溢价的资产类别夏普，向截面均值收缩 50%：
     $$\widehat{\mathrm{SR}}_i^{\mathrm{shrunk}} = 0.5 \cdot \mathrm{SR}_i^{\mathrm{hist}} + 0.5 \cdot \overline{\mathrm{SR}}^{\mathrm{hist}} \tag{Step 3}$$
   - **残差化反推正交因子预期夏普**：对收缩后的资产类别夏普剔除其嵌入的 `Equity` 与 `Interest Rates` 预期溢价贡献，得到最终正交因子预期夏普。

### 2.2 长期夏普预测与截面收缩检验面板回归（Appendix A, PDF Page 21）

在 1925 年起的全球股票、全球主权债、美国公司债三大资产上（自 1940 年 12 月起滚动估计，保证至少 15 年初始窗口），分别检验两种预测设定（$fsr_{i,t}$ 为未来 3 年或 5 年等权实现夏普，$psr_{i,t}$ 为过去半衰期 $H\in\{5,10,20,30,50\}$ 年指数加权夏普，$\overline{psr}_t$ 为 $t$ 时刻三类资产截面均值）：

- **模型 1（向全局常数收缩 / Shrink to Constant SR）**：
  $$fsr_{i,t} = \beta_0 + \beta_1 \cdot psr_{i,t} + \varepsilon \tag{A.1}$$
- **模型 2（向时变截面均值收缩 / Shrink to XS Avg SR）**：
  $$fsr_{i,t} = \beta_0 + \beta_1 \cdot \bigl(psr_{i,t} - \overline{psr}_t\bigr) + \varepsilon \tag{A.2}$$

标准误采用 **Driscoll-Kraay (1998)** 稳健标准误（3 年期滞后 36 个月，5 年期滞后 60 个月）。

### 2.3 商品期货存储理论检验（Sec. V & Appendix B）

为规避期货总收益中高波动的现货价格噪声，依据存储理论（Theory of Storage）：

$$R_{i,t}^{\mathrm{fut}} - \Delta S_{i,t}^{\mathrm{spot}} \approx \text{Convenience Yield}_{i,t} - \text{Storage Cost}_{i,t} \tag{Sec. V}$$

在 24 个 S&P GSCI 单品种期货（1970-01 至 2018-12，按 2019 年 BCOM 与 S&P GSCI 目标权重均值加权）上运行同时控制月度时间固定效应（约束和为 0）与板块固定效应的面板回归，显著提高检验功效。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 核心预测结果汇总（Exhibit 1 & Exhibit 14，截至 2018-12-31，原文精确表值）

| 因子 | 类别 | 加权历史资产夏普 | 截面收缩后资产夏普 | 最终正交因子预期夏普 | 说明 |
|---|---|---:|---:|---:|---|
| **Equity** | Core Macro | 0.40 | 0.35 | **0.35** | 20Y 半衰期 EWMA |
| **Interest Rates** | Core Macro | 0.20* | 0.25 | **0.25** | *特例：取自 1870/1900 等权长史 |
| **Credit** | Core Macro | 0.56† | 0.46 | **0.21** | †已按股/债长期预期夏普折价调整 |
| **Energy** | Core Macro | 0.17† | 0.24 | **0.23** | 含 WTI/Brent/天然气/柴油/汽油/取暖油 |
| **Industrial Metals** | Core Macro | 0.28† | 0.29 | **0.19** | 含铜/铝/锌/镍/铅/锡 |
| Other Commodities | Core Macro | — | — | **0.00** | 贵金属/谷物/软商品无显著正交溢价；活畜流动性不足 |
| Emerging Markets | Secondary Macro | — | — | **0.00** | 剥离发达市场因子后正交夏普 ≤0 |
| Foreign Currency | Secondary Macro | — | — | **0.00** | 全球净零敞口（不含 Carry/动量风格） |
| Local Equity | Secondary Macro | — | — | **0.00** | 本土偏好净零收益 |
| Local Inflation | Secondary Macro | — | — | **---** | 通胀挂钩债历史过短，未估计 |

*注：长史利率 `0.20` 综合自 Jordà et al. (2018) 16 国 1870–2015 本币债 `1.53% / 8.38% = 0.18` 与 DMS (2014) 21 国 1900–2015 假定债-票相关性 0.5、跨国相关性 0.5 及 Piketty-Zucman GDP 加权所得 `0.21`。*

### 3.2 各资产板块实证数据（Exhibits 6, 9, 10, 13，原文精确表值）

1. **全球股债长史对比（Sec. III, DMS 2016 含中俄归零损失）**：1900–2015 全球股票年化算术超额收益 `5.5%`、波动率 `17.5%`，夏普 **`0.31`**；全球债券夏普仅 **`0.12`**（近似零相关下 $t\approx 2.0$）。反观 1970–2018 的 10 个发达国家，债券平均夏普反超股票（Exhibit 3 上图）。
2. **正交信用因子（Exhibit 6）**：
   - Broad Credit（欧美 IG+HY）：等权夏普 `0.13`，20Y 指数加权 `0.11`；
   - Long History Credit（1999 前仅美国）：等权夏普 **`0.23`**，20Y 指数加权 **`0.17`**（与 Asvanunt & Richardson 2017 回溯至 1936–2014 的 `t=2.17` / 年化夏普 `≈0.24` 吻合）。
3. **商品期货六大板块正交夏普（Exhibit 9）与期货减现货面板回归（Exhibit 10，1970–2018）**：

| 板块 | 正交夏普(等权) | 正交夏普(20Y EWMA) | 年化期货减现货 | t 统计量 | 观测数 $N$ |
|---|---:|---:|---:|---:|---:|
| **Energy** | 0.15 | 0.05 | **2.0%** | **3.54** | 1,962 |
| **Industrial Metals** | 0.15 | 0.15 | **4.8%** | **5.87** | 1,771 |
| Precious Metals | 0.09 | 0.08 | 0.8% | 0.95 | 1,042 |
| Grains | 0.05 | 0.01 | 0.0% | -0.02 | 2,051 |
| Softs | 0.07 | -0.04 | 0.1% | 0.08 | 1,928 |
| **Livestock** | 0.12 | -0.02 | **3.1%** | **3.00** | 1,306 |

*注：活畜虽有显著统计溢价，但作者以其容量/流动性过低为由剔除出可投资核心溢价。*

4. **新兴市场风险分解与正交表现（Exhibit 11 视觉近似 + Exhibit 13 精确表值）**：
   - *Exhibit 11 方差分解（图中柱高视觉近似读数，非原文表格精确值）*：EM Credit（利率 ~7%、股票 ~23%、信用 ~14%、商品 ~3%、残差 EM ~53%）；EM Currency（股票 ~29%、信用 ~5%、商品 ~13%、残差 EM ~53%）；EM Equity（股票 ~69%、信用 ~1%、商品 ~7%、残差 EM ~23%）。
   - Exhibit 13 精确表值：Combined EM 等权夏普 **`-0.12`**、EWMA **`-0.24`**；EM Credit `0.00 / 0.00`；EM Currency `0.00 / -0.07`；EM Equity `0.10 / 0.05`。

### 3.3 长期预测面板回归精确表（Exhibit 15，渲染核验自 PDF Page 22）

| 指标 / 预测期 | 模型 | HL=5Y | HL=10Y | **HL=20Y** | HL=30Y | HL=50Y |
|---|---|---:|---:|---:|---:|---:|
| **$R^2$ (3Y Forward)** | Shrink to Constant SR | 0.003 | 0.004 | 0.003 | 0.003 | 0.003 |
| **$R^2$ (3Y Forward)** | **Shrink to XS Avg SR** | 0.015 | 0.016 | **0.014** | 0.013 | 0.012 |
| **$R^2$ (5Y Forward)** | Shrink to Constant SR | 0.005 | 0.004 | 0.002 | 0.001 | 0.001 |
| **$R^2$ (5Y Forward)** | **Shrink to XS Avg SR** | 0.025 | 0.024 | **0.019** | 0.017 | 0.015 |
| **t-stat (3Y Forward)** | Shrink to Constant SR | 0.73 | 0.95 | 1.02 | 1.03 | 1.04 |
| **t-stat (3Y Forward)** | **Shrink to XS Avg SR** | 1.89 | 2.57 | **2.92** | 2.93 | 2.86 |
| **t-stat (5Y Forward)** | Shrink to Constant SR | 0.81 | 0.78 | 0.56 | 0.45 | 0.36 |
| **t-stat (5Y Forward)** | **Shrink to XS Avg SR** | 2.50 | 3.15 | **3.09** | 2.92 | 2.74 |
| **$\hat{\beta}_1$ (3Y Forward)** | Shrink to Constant SR | 0.12 | 0.19 | 0.22 | 0.22 | 0.22 |
| **$\hat{\beta}_1$ (3Y Forward)** | **Shrink to XS Avg SR** | 0.35 | 0.45 | **0.50** | 0.51 | 0.51 |
| **$\hat{\beta}_1$ (5Y Forward)** | Shrink to Constant SR | 0.12 | 0.15 | 0.12 | 0.10 | 0.08 |
| **$\hat{\beta}_1$ (5Y Forward)** | **Shrink to XS Avg SR** | 0.33 | 0.41 | **0.43** | 0.42 | 0.41 |

### 3.4 审计警示与原文瑕疵

- **数据截止时效警告**：本文预期夏普锚定于 **2018-12-31** 低利率通缩环境（认为美欧利率难再下行 10pct）；2022–2026 全球利率中枢重塑后，Interest Rates 的“特例折价”前提需重新审视。
- **统计功效与样本边界**：`R²` 仅 1.4%–2.5%，说明 3–5 年期预测噪音极高；Exhibit 15 面板回归仅涵盖 3 类资产（全球股、全球债、美信用债），外推至商品期货存在样本假设跳跃。
- **排版/引用小瑕疵**：Exhibit 1（PDF Page 3）文本层存在 `adfja`、`ada` 隐藏乱码占位符（视觉无影响，疑为排版模板遗留）；Bibliography 中 `Guvenen (2009)` 拼作 `Guvanen`；全文不含交易成本与风格因子（Carry/Momentum/Value）溢价估计。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Futures（商品 / 股指 / 国债期货）** | `direct` | 商品“期货总回报减现货涨幅”面板检验仅需连续复权主力总回报指数与对应现货价格指数（**Domestic 期货 + 生意社/SMM/隆众现货或近月交割价替代**）；国债期货与股指期货配置直接可用日/月度收益序列计算 20Y 半衰期 EWMA 与 50% 截面收缩夏普。 | **直接支撑多资产/CTA 长期风险预算**：(1) 将商品池按板块分解（能化、有色/黑色工业品、贵金属、谷物油脂、软商品），验证国内各板块 `R_fut - ΔS_spot`（便利收益减仓储成本）是否同样集中在能化与工业金属；(2) 用分层正交化剥离铜/原油/国债期货中的股债 Beta 后再评估独立策略容量；(3) 警惕国内债券长期牛市同样存在“利率大山”样本偏差，切勿直接外推近 10 年国债夏普。 |
| **Ashare_LFT（A 股低频/多因子 & ETF FOF）** | `adapt_needed` | 跨资产 FOF / 固收+ 配置仅需宽基指数、国债指数、信用债指数（如中债企业债/高收益代理）、能源与有色 ETF 的日/月频净值，**零数据障碍**。 | 对国内“固收+”和 ETF 全天候组合极具指导意义：用 `0.5 * SR_i + 0.5 * mean(SR)` 收缩估计替代历史原始夏普作为优化器先验，可大幅抑制对过去十年单边走牛资产（如长久期利率债/红利/黄金）的过拟合；同时用分层正交化核查信用债 ETF、可转债与本土行业基金是否真的贡献了独立于沪深300与国债之外的正交收益。 |
| **hft_maker（高频做市）** | `not_applicable` | 本报告聚焦 3–5 年至数十年维度的大类资产长期风险溢价，与微秒/秒级做市无直接关系。 | 仅作宏观风险背景参考，不进入高频交易链路。 |
