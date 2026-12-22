---
schema_version: '2.0'
doc_id: paper_msci_cne5_descriptor_details_2013
title: Barra China Equity Model (CNE5) Descriptor Details（MSCI 官方 CNE5 十大风格因子与 21 个描述子权威公式规范）
source_type: academic_paper
institution: MSCI
institution_type: independent_research
source_channel: Quant-Report
series: MSCI Barra Model Insight
authors:
- MSCI Portfolio Management Analytics
report_date: '2013-09-01'
year: '2013'
publish_date: '2013-09-01'
content_genre: factor_compendium
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- futures_index
migration_matrix:
  cn_equity: native
  futures_commodity: adapt_needed
  futures_index: direct
  futures_treasury: not_applicable
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: portfolio_risk
strategy_tracks:
- cs_multifactor
- index_enhancement
economic_l1:
- macro_cross_asset
- valuation_carry_term
- volatility_higher_moments
- liquidity_microstructure
economic_l2:
- style_risk_beta
- equity_valuation_ep_bp
- realized_vol_idiosyncratic
- turnover_amihud_illiq
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- fundamental_pit
- analyst_consensus
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hanzixuan/Quant-Report
digest_rel_path: digests/2013/MSCI/2013-09-01_msci_barra_cne5_descriptors.md
abstract: MSCI 官方发布的 Barra 中国权益模型 CNE5 描述子规范文档（2013 年 9 月），给出 A 股业界最通用的十大风格因子及其底层 21 个描述子的精确数学公式、半衰期指数加权参数、正交化规则与合成权重：Beta（252 日/半衰期 63 日）、Momentum（RSTR 504 日滞后 21 日/半衰期 126 日）、Size（ln 总市值）、Earnings Yield（0.68 EPIBS + 0.11 ETOP + 0.21 CETOP）、Residual Volatility（0.74 DASTD + 0.16 CMRA + 0.10 HSIGMA，且对 Beta 正交）、Growth（0.47 SGRO + 0.24 EGRO + 0.18 EGIBS + 0.11 EGIBS_s）、Book-to-Price（1.00 BTOP）、Leverage（0.38 MLEV + 0.35 DTOA + 0.27 BLEV）、Liquidity（0.35 STOM + 0.35 STOQ + 0.30 STOA）及 Non-linear Size（Size 立方对 Size 回归加权正交）。作为全库风险模型与因子中性化基准规范，本文档仅定义公式不含回测绩效。
---

# Barra China Equity Model (CNE5) Descriptor Details（MSCI 官方 CNE5 十大风格因子与 21 个描述子权威公式规范）

## 1. 元数据与来源说明

- **文档标题**：*Barra China Equity Model (CNE5) Descriptor Details*（MSCI Model Insight）
- **发布机构与日期**：MSCI Portfolio Management Analytics，`2013-09`
- **来源路径**：`raw_sources/github/track_b/Quant-Report/风控_Barra研报/Barra China Equity Model (CNE5).pdf`（5 页官方原件）
- **核验口径**：通读全部 5 页原件，逐一核对全部 10 大风格因子、21 个底层描述子权重、回看窗口与半衰期参数（官方规范文档，无实证回测绩效，相关指标标 `未报告`）。

---

## 2. CNE5 十大风格因子与 21 个描述子精确公式全表

| # | 风格因子 | 权重合成公式 | 底层描述子精确数学定义与关键参数 |
| :-: | :--- | :--- | :--- |
| 1 | **Beta** | `1.00 · BETA` | 时序加权 OLS 回归 $r_t - r_{ft} = \alpha + \beta R_t + e_t$（$R_t$ 为估计池市值加权超额收益），窗口 **`T = 252`** 交易日，指数衰减半衰期 **`HL = 63`** 交易日 |
| 2 | **Momentum** | `1.00 · RSTR` | $\text{RSTR} = \sum_{t=L}^{T+L} w_t [\ln(1+r_t)-\ln(1+r_{ft})]$，窗口 **`T = 504`** 交易日，滞后 **`L = 21`** 交易日（剔除近 1 月反转），半衰期 **`HL = 126`** 交易日 |
| 3 | **Size** | `1.00 · LNCAP` | 公司总市值的自然对数 $\ln(\text{Total Market Cap})$ |
| 4 | **Earnings Yield** | `0.68 · EPIBS + 0.11 · ETOP + 0.21 · CETOP` | `EPIBS`：分析师一致预测 EP；`ETOP`：TTM 净利润 / 当前总市值（上财年年报 + 当期中报 − 去年同期中报）；`CETOP`：TTM 现金盈利 / 当前股价 |
| 5 | **Residual Volatility** | `0.74 · DASTD + 0.16 · CMRA + 0.10 · HSIGMA`（**对 Beta 正交**） | `DASTD`：过去 `252` 日超额日收益指数加权波动率（**`HL = 42`** 日）；`CMRA`：过去 12 个月（每月 21 交易日）累计超额对数收益极差 $Z_{\max} - Z_{\min}$，$Z(T)=\sum_{\tau=1}^{T}[\ln(1+r_\tau)-\ln(1+r_{f\tau})]$；`HSIGMA`：Beta 回归残差 $e_t$ 的 `252` 日波动率（**`HL = 63`** 日）。合成后**对 Beta 正交化**降低共线性 |
| 6 | **Growth** | `0.47 · SGRO + 0.24 · EGRO + 0.18 · EGIBS + 0.11 · EGIBS_s` | `SGRO` / `EGRO`：过去 5 个财年每股营收 / 每股盈利对时间序列回归斜率除以 5 年均值；`EGIBS`：分析师长期预期盈利增速；`EGIBS_s`：分析师短期预期盈利增速 |
| 7 | **Book-to-Price** | `1.00 · BTOP` | 最近报告期普通股账面净资产 / 当前总市值 |
| 8 | **Leverage** | `0.38 · MLEV + 0.35 · DTOA + 0.27 · BLEV` | `MLEV` $= \frac{ME + PE + LD}{ME}$；`DTOA` $= \frac{TD}{TA}$（长期负债+流动负债 / 总资产）；`BLEV` $= \frac{BE + PE + LD}{BE}$（$ME$ 市值、$BE$ 净资产、$PE$ 优先股、$LD$ 长期负债） |
| 9 | **Liquidity** | `0.35 · STOM + 0.35 · STOQ + 0.30 · STOA` | `STOM` $= \ln\!\left(\sum_{t=1}^{21} \frac{V_t}{S_t}\right)$；`STOQ` $= \ln\!\left(\frac{1}{3}\sum_{\tau=1}^{3} \exp(\text{STOM}_\tau)\right)$；`STOA` $= \ln\!\left(\frac{1}{12}\sum_{\tau=1}^{12} \exp(\text{STOM}_\tau)\right)$ |
| 10 | **Non-linear Size** | `1.00 · NLSIZE` | 将标准化后的 `Size` 暴露取立方（$\text{Size}^3$），在回归加权口径下**对 `Size` 正交化**，最后缩尾并标准化 |

---

## 3. 工程复现关键细节与 A 股落地说明

- **必须严守的三项官方细节**（社区代码常错漏）：
  1. **指数衰减半衰期差异**：`BETA` 与 `HSIGMA` 用 `HL = 63` 日，而 `DASTD` 用更敏锐的 **`HL = 42`** 日，`RSTR` 用 `T = 504, L = 21, HL = 126` 日；
  2. **显式二次正交化**：`Residual Volatility` 必须对 `Beta` 正交，`NLSIZE` 必须对 `Size` 做**回归加权正交**（通常以 $\sqrt{\text{MarketCap}}$ 为 WLS 权重，而非等权 OLS）；
  3. **多期换手率对数聚合顺序**：`STOQ` 与 `STOA` 是先取月换手之和的均值再取对数（$\ln(\frac{1}{T}\sum \exp(\text{STOM}_\tau))$），等价于 $\ln(\text{平均月换手率})$，而非直接对各月 `STOM` 求算术平均。
- **后续 CNE6 演进定位**：CNE5 仅有 10 大风格、未细分短期反转/中盘股/股息率/盈利质量/投资质量且采用 GICS 行业分类，在 A 股多因子风控实践中需结合 `西南证券 CNE6 解读`（16 一级/20 二级/46 描述子）与 `中银证券 CNE5 思考（下）`（改用中信一级行业与策略特定估计池）完成本土化改造。
- **跨资产迁移**：`Ashare_LFT` 股票风控/归因原生标准（`native`）；`Futures` 股指期货（IH/IF/IC/IM）跨品种风格对冲可直接映射 `Size/NLSIZE/Beta/Momentum/Liquidity` 暴露差异（`direct`）。
