---
schema_version: '2.0'
doc_id: pdf_ctsec_spark10_robust_beta_2020
title: 如何对 Beta 因子进行稳健估计？——“星火”多因子专题报告（十）
source_type: broker_pdf
institution: 财通证券
institution_type: sellside_broker
source_channel: Quant-Report
series: “星火”多因子专题报告
authors:
- 陶勤英
- 张宇
report_date: '2020-02-18'
year: '2020'
publish_date: '2020-02-18'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- futures_index
- futures_commodity
- etf_lof
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: direct
  options: not_applicable
research_domain: portfolio_risk
strategy_tracks:
- cs_multifactor
- index_enhancement
- index_futures_basis_arb
economic_l1:
- macro_cross_asset
- volatility_higher_moments
economic_l2:
- style_risk_beta
- realized_vol_idiosyncratic
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hanzixuan/Quant-Report
digest_rel_path: digests/2020/财通证券/2020-02-18_ctsec_spark10_robust_beta_est.md
abstract: 财通证券“星火”系列第 10 篇从回望周期（21/63/126/252 日）、时间加权方式（等权 OLS vs 半衰指数加权 EWMA）与贝叶斯压缩先验（Vasicek 1973：市场均值/行业均值/市值分组均值）三维度，系统实证检验 A 股个股 Beta 因子的稳健估计方法（Wind 全 A，2009-12-31 至 2020-01-23，月频预测下月真实 Beta，[-3,3] 截断），并引入 RMSE、MAE 与 Menchero(2016) 特质方差相对误差评估体系。核心实证结论：(1) 6–12 个月回望显著优于 1–3 个月（252d RMSE 0.497 vs 21d 0.622）；(2) EWMA 指数加权一致降低预测误差并提升排序预测力（252d 半衰期 6m RMSE 降至 0.485、RankIC 升至 0.365）；(3) 叠加 Vasicek 贝叶斯压缩后误差进一步骤降，其中“过去 1 年日收益 + EWMA 加权 + 所属行业均值先验压缩”表现最优（RMSE 0.477、MAE 0.362、RankIC 0.371）。审计指出表 3 中 EWMA126 行 RankIC 存在复制错贴笔误。
---

# 如何对 Beta 因子进行稳健估计？——“星火”多因子专题报告（十）

## 1. 元数据与来源说明

- **报告标题**：如何对 Beta 因子进行稳健估计？——“星火”多因子专题报告（十）
- **作者与机构**：陶勤英（S0160517100002）、张宇（S0160519120001），财通证券研究所
- **发布日期**：`2020-02-18`
- **本地路径**：`raw_sources/github/track_b/Quant-Report/10-如何对Beta因子进行稳健估计？.pdf`（15 页）
- **核验口径**：通读全部 15 页公式推导与表 1–表 3。

---

## 2. 三种 Beta 估计模型与误差评价指标

1. **等权 CAPM Beta（OLS）**：$\beta_{i,t}^{\text{HIST}} = \frac{\operatorname{cov}(r_{i,t}, r_{M,t})}{\sigma_{M,t}^2}$；
2. **指数加权 EWMA Beta（WLS）**：权重 $\lambda^k,\ \lambda = 0.5^{1/\tau}$（$\tau$ 为半衰期），解析解 $[\alpha_i, \beta_i^{\text{EWMA}}]^\top = (X^\top W X)^{-1}X^\top W Y$。工程细节：须逐股剔除停牌日后重新归一化权重；
3. **Vasicek (1973) 贝叶斯压缩 Beta（Shrinkage Beta）**：
   $$\beta_{i,t}^{\text{Shrink}} = \lambda \cdot \beta_{i,t}^{\text{Hist}} + (1 - \lambda)\cdot b_{i,t}, \qquad \lambda = \frac{s_{b_{i,t}}^2}{\sigma_{\beta_{i,t}^{\text{Hist}}}^2 + s_{b_{i,t}}^2}$$
   其中 $\sigma_{\beta_{i,t}^{\text{Hist}}}^2$ 为历史 WLS 回归系数估计方差，$b_{i,t}$ 与 $s_{b_{i,t}}^2$ 分别为三类截面先验的均值与方差：**全市场均值先验**、**所属行业均值先验**、**所属市值分组市值加权均值先验**。当个股历史回归噪声越大，自动向先验压缩越深；
4. **误差度量**：RMSE、MAE、与下月真实 Beta 的横截面 RankIC，以及 **Menchero (2016) 特质方差差评估**：$\hat\delta_{A,t}^2 - \hat\delta_{B,t}^2 = \frac{1}{T}\sum_t \frac{\hat\sigma_{A,t}^2 - \hat\sigma_{B,t}^2}{\hat\sigma_{M,t}^2}$（无需直接观测真实 Beta）。

---

## 3. 核心实证结果（Wind 全 A，`2009-12-31 ~ 2020-01-23`，预测未来 1 个月真实 Beta）

剔除上市 `<100` 天、停牌、ST/PT、涨跌停股，极值截断于 `[-3, 3]`，基准为自由流通市值加权全市场收益（未来 3 个月真实 Beta 结论一致）：

| 估计模型（预测下 1 个月真实 Beta） | 均值 | 自由流通加权均值 | 截面 Std | **RMSE** | **MAE** | **RankIC** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `CAPM Beta21`（等权 1 月） | `1.180` | `1.052` | `0.488` | `0.622` | `0.470` | `0.287` |
| `CAPM Beta63`（等权 3 月） | `1.193` | `1.062` | `0.347` | `0.520` | `0.394` | `0.346` |
| `CAPM Beta126`（等权 6 月） | `1.192` | `1.064` | `0.295` | `0.501` | `0.380` | `0.355` |
| `CAPM Beta252`（等权 1 年） | `1.191` | `1.065` | `0.252` | `0.497` | `0.378` | `0.336` |
| `CAPM BetaEWMA126`（6m / HL 3m） | `1.194` | `1.064` | `0.300` | `0.496` | `0.375` | `0.370` |
| `CAPM BetaEWMA252`（1Y / HL 6m） | `1.190` | `1.064` | `0.252` | `0.485` | `0.368` | `0.365` |
| `ShrinkageBetaEWMA252_MarketPrior` | `1.183` | `1.069` | `0.210` | `0.477` | `0.363` | `0.366` |
| **`ShrinkageBetaEWMA252_IndustryPrior`（最优）** | `1.185` | `1.069` | `0.213` | **`0.477`** | **`0.362`** | **`0.371`** |
| `ShrinkageBetaEWMA252_SizePrior` | `1.184` | `1.059` | `0.211` | `0.477` | `0.363` | `0.367` |

- **PDF 内部勘误**：表 3 前 4 行（`EWMA126` 及其三类压缩版本）的 `RankIC` 列错印为 `0.355 / 0.336 / 0.370 / 0.365`（明显错复制自表 2 的 `CAPM126/CAPM252/EWMA126/EWMA252` 数值，与表 2 自身 `EWMA126 = 0.370` 直接矛盾）；`EWMA252` 组数据自洽。

---

## 4. 工程落地与跨资产迁移

- **A 股风控与对冲 (`cn_equity`: `native` / `futures_index`: `direct`)**：实盘市场中性策略（Alpha 股指期货对冲）与 Barra 风险模型中，直接采用 **“252 日 EWMA（半衰期 126 日，停牌剔除重归一）+ Vasicek 行业均值先验贝叶斯压缩”** 作为标准 Beta 估计器，可显著压低新股/异常波动股的对冲比率噪声与月度再平衡换手；
- **商品期货 / 可转债 (`futures_commodity` / `convertible_bond`: `direct`)**：对冲板块 Beta 或计算可转债相对正股/大盘动态 Beta 时，直接套用 Vasicek 板块先验压缩公式，避免小样本极端跳空污染对冲比。
