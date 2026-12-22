---
schema_version: '2.0'
doc_id: arxiv_1912_04492
title: 151 Trading Strategies（《151 种交易策略》全资产系统化数学公式百科全书）
source_type: academic_paper
institution: Quantigic_Solutions
institution_type: buy_side_quant
source_channel: arXiv:1912.04492v1 [q-fin.GN]
series: Reference Monograph (Spanish Edition, 398pp)
authors:
- Zura Kakushadze
- Juan Andrés Serur
report_date: '2019-11-14'
year: '2019'
publish_date: '2019-11-14'
content_genre: factor_compendium
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- futures_commodity
- equity
- options_equity
applicable_assets:
- multi_asset
- equity
- etf_lof
- convertible_bond
- rates_bond
- credit_bond
- futures_commodity
- futures_index
- futures_treasury
- options_equity
- options_commodity
- fx_crypto
migration_matrix:
  cn_equity: direct
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: direct
  options: direct
research_domain: market_survey
strategy_tracks:
- cta_term_structure_carry
- cta_trend_momentum
- cs_multifactor
- options_vrp_covered
- options_iv_skew_arb
- cbond_clause_pricing
- treasury_rates_curve
- hft_market_making_lob
- allweather_risk_parity
economic_l1:
- valuation_carry_term
- momentum_trend
- reversal_mean_reversion
- volatility_higher_moments
- liquidity_microstructure
economic_l2:
- futures_roll_basis_carry
- ts_momentum
- short_term_reversal
- implied_vol_vrp_skew
- spread_impact_exec
input_freq: daily
holding_horizon: multi_horizon
data_tiers:
- price_daily_ohlcv
- futures_oi_term_seats
- options_iv_greeks
- cbond_terms_quotes
- rates_macro_indicators
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
- pricing_arbitrage
- convex_portfolio_opt
kb_status: tier1_verified
external_report_ids: []
source_url: https://arxiv.org/abs/1912.04492
digest_rel_path: digests/2019/Quantigic_Solutions/2019-11-14_kakushadze_151_trading_strategies.md
abstract: 本书为 WorldQuant 前董事总经理 Zura Kakushadze 与 Juan Andrés Serur 编撰的全资产量化交易策略数学百科全书（398 页西班牙语完整版，arXiv:1912.04492v1，原文英文版 2018-08-17），以 550+ 精确数学公式系统梳理横跨 19 大资产类别（期权 56 种、股票 20 种、ETF 8 种、固定收益 14 种、指数 5 种、波动率 6 种、外汇 6 种、大宗商品 6 种、期货 6 种、结构化产品、可转债、税收套利、能源/天气、困境债、房地产、现金、加密货币、全球宏观）的 151+ 经典交易策略，并附 R 语言样本外回测代码与近 2,000 篇文献索引。全书刻意不含历史回测绩效（收益/夏普均未报告），专为实务量化研究提供标准化的策略数学定义与多资产跨品种原型配方。
---

# 151 Trading Strategies（《151 种交易策略》全资产系统化数学公式百科全书）

## 1. 元数据与来源说明

- **原始标题**：*151 Estrategias de Trading*（英文原著：*151 Trading Strategies*, 2018-08-17；西班牙语完整版 2019-05-30，ISBN 978-1071261873）。
- **作者与机构**：Zura Kakushadze（Quantigic® Solutions LLC / Free University of Tbilisi，前 WorldQuant 董事总经理）、Juan Andrés Serur（Universidad del CEMA）。
- **发表/上传日期**：`2019-11-14`（`arXiv:1912.04492v1 [q-fin.GN]`）。
- **来源链接**：[arXiv:1912.04492](https://arxiv.org/abs/1912.04492) / 原始 PDF：`raw_sources/github/track_a/CTA-Quant-Papers/14_151_Trading_Strategies_Kakushadze2019.pdf`（398 页）。
- **核验口径**：按章节结构精准提取全书目录（19 大类策略谱系）并重点精读校验 **大宗商品（Ch.9）**、**期货（Ch.10）**、**股票统计套利/做市/Alpha 合成（Ch.3）**、**波动率（Ch.7）** 与 **可转债（Ch.12）** 核心数学公式，避免在 150+ 页文献表与术语表上浪费 token。全书声明刻意不包含任何历史回测（收益/夏普均`未报告`）。

---

## 2. 全资产策略谱系与核心精确公式提炼

### 2.1 19 大类资产策略全景覆盖（Chapters 2–20）

| 章节 | 资产类别 | 核心策略群（代表数量与覆盖方向） |
| :---: | :--- | :--- |
| Ch.2 | 期权（Options） | 56 种完整到期收益/盈亏平衡点/最大盈亏闭式公式：备兑、保护、牛熊价差、合成远期、Risk Reversal、日历/对角、Straddle/Strangle/Guts、Strap/Strip、Ratio/Butterfly/Iron Condor/Box/Collar/Seagull |
| Ch.3 | 股票（Equities） | 价格/盈利动量、价值、低波、隐含波动率、残差动量、配对交易、单组/多组/回归加权均值回归、均线/通道、并购套利、KNN、**美元中性优化统计套利**、**做市**、**Alpha Combo 合成** |
| Ch.4 | ETFs | 行业动量轮动（含均线滤波/双动量）、Alpha 轮动、$R^2$ 轮动、均值回归、杠杆 ETF（LETF）做空衰减、多资产趋势跟踪 |
| Ch.5 | 固定收益（Fixed Income） | Bullet/Barbell/Ladder、久期免疫、四类蝶式套利（久期美元中性/50-50/回归/期限加权）、信用低风险/价值/Carry、骑乘收益率曲线、陡平交易、CDS 基差套利、互换利差 |
| Ch.6–7 | 指数与波动率 | 期现 Cash & Carry、**指数成分股离散度交易（Dispersion）**、波动率目标化、VIX 期货基差、双 ETN 波动率 Carry、**VRP 及 Gamma 对冲**、偏度交易、方差互换 |
| Ch.8 | 外汇（FX） | HP 滤波均线、汇率 Carry / High-Minus-Low / Dollar Carry、动量+Carry 组合、三角套利 |
| **Ch.9** | **大宗商品（Commodities）** | **展期收益（Roll Yield）、对冲压力（Hedging Pressure）、商品分散化、5 年现货价值（Value）、偏度溢价（Skewness Premia）、OU 随机过程期限结构估值模型** |
| **Ch.10** | **期货（Futures）** | **最优交叉对冲、利率期货转换因子/修正久期对冲、日历价差、截面反转（含 1/σ 与 1/σ² 降波加权）、市场活跃度反转、趋势跟踪** |
| Ch.11–20 | 结构化/转债/其他 | CDO 分层 Carry 与曲线、MBS、**可转债套利与 OAS 价差**、通胀互换/TIPS/天气/电力 Spark 价差、困境债、地产、回购、加密货币 ANN/朴素贝叶斯、全球宏观动量/经济数据事件 |

### 2.2 期货与大宗商品核心策略公式核验（Chapters 9–10，Eqs. 454–471）

1. **商品展期收益（Roll Yield, Eq. 454）**：
   $$\varphi = \frac{P_1}{P_2}$$
   其中 $P_1$ 为近月合约价、$P_2$ 为次近月合约价（$\varphi>1$ 为贴水 Backwardation，$\varphi<1$ 为升水 Contango）；零成本多空组合做多高 $\varphi$ 品种、做空低 $\varphi$ 品种。
2. **CFTC 对冲压力双分选（Hedging Pressure, Sec. 9.2）**：
   分别计算套保商与投机商的多头占比 $HP = \frac{N_{\text{long}}}{N_{\text{long}} + N_{\text{short}}} \in [0,1]$。先按投机商 $HP$ 二分，**做多**「投机商高 $HP$ 半区 $\cap$ 套保商最低五分位 $HP$」，**做空**「投机商低 $HP$ 半区 $\cap$ 套保商最高五分位 $HP$」（典型形成/持有期 6 个月）。
3. **商品长期价值（Commodity Value, Eq. 455）**：
   $$v = \frac{P_5}{P_0}$$
   其中 $P_5$ 为 5 年前现货价（或 4.5–5.5 年前均值），$P_0$ 为当前现货价；月度调仓做多最高三分位、做空最低三分位。
4. **商品历史偏度溢价（Skewness Premia, Eqs. 456–458）**：
   $$S_i = \frac{1}{\sigma_i^3 T}\sum_{s=1}^T \left(R_{is} - \bar{R}_i\right)^3$$
   利用商品收益偏度与未来收益的经验负相关，**做多最低偏度（最负偏）五分位、做空最高偏度（最正偏）五分位**。
5. **单因子 OU 期限结构估值套利（Eqs. 459–462）**：
   对对数现货价 $X(t)=\ln S(t)$ 设风险中性 Ornstein-Uhlenbeck 过程 $dX(t) = \kappa[a - X(t)]dt + \sigma dW(t)$，导出理论期货曲线：
   $$\ln F(t, T) = e^{-\kappa(T-t)}X(t) + a\left(1 - e^{-\kappa(T-t)}\right) + \frac{\sigma^2}{4\kappa}\left(1 - e^{-2\kappa(T-t)}\right)$$
   经非线性最小二乘拟合 $(\kappa, a, \sigma)$ 后，比较市价与模型价做多低估合约、做空高估合约（作者特别警示：务必检验样本外预测力而非仅看样本内拟合）。
6. **国债期货对冲比率（Eqs. 467–468）**：
   可交割券采用转换因子模型 $h_C = C\frac{M_B}{M_F}$；一般债券采用修正美元久期比 $h_D = \beta \frac{D_B}{D_F}$。
7. **期货周频截面美元中性反转（Eqs. 469–471）**：
   $$w_i = -\gamma(R_i - R_m), \qquad R_m = \frac{1}{N}\sum_{i=1}^N R_i, \qquad \sum_{i=1}^N |w_i| = 1$$
   为防止高波品种主导风险，权重除以 $\sigma_i$ 或 $\sigma_i^2$ 后再归一化，周度调仓。

---

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：Ch.3（股票多因子/残差动量/回归加权反转/美元中性优化/Alpha Combo）、Ch.4（行业 ETF 动量/双动量/$R^2$ 轮动）与 Ch.12（可转债套利）可直接作为策略原型词典与标准公式校验基准。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - *可直接用于分钟/日频 CTA*：**Ch.9–10 全部 6 大商品与期货因子/策略公式均可在国内 50+ 活跃商品期货与国债期货池直接落地测试**：尤其是 `Roll Yield (P1/P2)`、`Commodity Value (P5/P0)`、`负偏度溢价 (-Skew)`、`OU 期限结构残差`、`波动率加权周频截面反转` 与 `国债久期/转换因子对冲`（CFTC 对冲压力在国内可用交易所前 20 会员/产业席位净持仓近似替代）。
  - *可用 500ms 五档快照近似替代 L3*：无微观盘口依赖（Ch.3.19 做市概述仅作概念参考）。
  - *依赖逐笔委托无法直接复现*：无。
- **高频做市/执行（`hft_maker`）**：Ch.3.19 做市与 Ch.6.4 ETF 日内套利仅提供框架定义，深度实现仍以 `arxiv_1105_3115` 等微观结构专著为准。
- **可直接落地的候选因子/策略公式清单**：
  1. `comm_roll_yield = P_front / P_second`（贴水/升水展期截面因子）；
  2. `comm_value_5y = mean(P_{t-5.5y:t-4.5y}) / P_t`（大宗商品 5 年长期价值因子）；
  3. `comm_neg_skew = -skew(ret, T)`（商品收益偏度溢价反向因子）；
  4. `comm_ou_term_mispricing = ln_F_OU_model(t, T) - ln(F_mkt(t, T))`（OU 期限结构估值偏差）；
  5. `futures_cs_rev_invvol = -((R_i - mean(R)) / sigma_i)`（波动率抑制美元中性期货周频反转）；
  6. `treasury_dv01_hedge = beta * (D_bond / D_fut)`（国债期货美元久期对冲比）。
