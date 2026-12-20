---
schema_version: '2.0'
doc_id: pdf_htsc_risk_budget_measure
title: 风险预算模型如何度量风险更有效？——改进风险度量方式稳定提升风险模型表现的方法
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券金融工程研究
series: 华泰金工资产配置深度研究
authors:
- 林晓明
- 黄晓彬
- 张泽
- 韩晳
report_date: '2019-11-08'
year: '2019'
publish_date: '2019-11-08'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- multi_asset
- equity
- rates_bond
- futures_commodity
applicable_assets:
- multi_asset
- equity
- etf_lof
- rates_bond
- futures_commodity
- futures_index
- futures_treasury
- fund_public_private
migration_matrix:
  cn_equity: direct
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: native
  convertible_bond: direct
  options: adapt_needed
research_domain: portfolio_risk
strategy_tracks:
- allweather_risk_parity
- fof_fund_selection
- fixed_income_plus
economic_l1:
- volatility_higher_moments
- ml_composite_meta
economic_l2:
- realized_vol_idiosyncratic
- multi_factor_combiner
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- rates_macro_indicators
reproducibility: ready_formula
methodology:
- convex_portfolio_opt
- closed_form_formula
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- '3974363'
source_url: https://github.com/industry-report/huatai-finengi-report
digest_rel_path: digests/2019/华泰证券/2019-11-08_htsc_risk_budget_measure.md
abstract: 本文系统对比方差系、VaR 系与回撤系风险度量，并将普通协方差风险预算模型（五类资产：沪深 300、标普 500、日经 225、CRB 综合现货、中债新综合，2002-01~2019-08 月频，40 个月训练窗，CCD 加速求解）分别替换为 EWMA 协方差（半衰期 25 月）、普通下半方差、EWMA 下半方差（半衰期 23 月）及正态方差-协方差 VaR（置信度 90%/95%/99%）。在等风险预算（1:1:1:1:1）下，相较基准（年化收益 4.597%、波动 2.843%、回撤 4.509%、夏普 1.6170、Calmar 1.0194）：EWMA 下半方差收益最高（4.694%，夏普 1.7085，Calmar 1.2150）；VaR(0.90) 风控最优（收益 4.510%、波动 2.362%、回撤骤降至 2.096%、夏普 1.9095、Calmar 2.1516）。在保守（1:1:1:1:1）、稳健（4:4:4:4:1）、激进（10:10:10:10:1）预算及 12 组滚动 100 个月子区间中，VaR 均保持最低回撤与最高平均夏普（1.7828 vs 基准 1.5029）；本文附录完整给出欧拉分解与 VaR 版 CCD 闭式迭代根。
---

# 风险预算模型如何度量风险更有效？

## 1. 元数据与来源说明

- **报告标题**：风险预算模型如何度量风险更有效？——改进风险度量方式稳定提升风险模型表现的方法
- **作者**：林晓明（S0570516010001）、黄晓彬（S0570516070001）、张泽、韩晳
- **机构**：华泰证券研究所（金工研究/深度研究）
- **报告日期**：2019-11-08（外部报告编号：`3974363`）
- **原始 PDF**：`track_b/huatai-finengi-report/【华泰金工】风险预算模型如何度量风险更有效？.pdf`（共 22 页）
- **来源仓库**：`https://github.com/industry-report/huatai-finengi-report`
- **核验方式**：全文 `pdftotext -layout` 提取 + 第 20–21 页 CCD 与 VaR-CCD 推导 `page_image` 视觉核验（涵盖图表 1–28 全部表格及附录风险度量定义）。
- **核心参考文献**：Markowitz (1952, 1959)；Roncalli (2013)；Spinu (2013)；Richard & Roncalli (2013)；Feng & Palomar (2015)；Artzner et al. (1998)；Rockafellar & Uryasev (1999)；Ahmadi-Javid (2011)。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 风险预算凸等价形式与训练窗口选型（第 3–5 页）

由欧拉配置原则 $R(x) = \sum_{i=1}^n RC_i = \sum_{i=1}^n x_i \frac{\partial R(x)}{\partial x_i}$，传统非线性最小二乘 $\min \sum_i (RC_i - b_i R(x))^2$（SQP/IPM 求解）对初值敏感且慢。改用 Roncalli (2013) 凸等价规划：
$$y = \arg\min_y R(y) \qquad \text{s.t.}\quad \sum_{i=1}^n b_i \ln y_i \ge c,\quad y \ge 0,\quad x_i = \frac{y_i}{\sum_j y_j}$$
- **求解效率对比（图表 5，Feng & Palomar 2015，两资产 5 年）**：`SQP 11.68s`、`IPM 4.82s`、`NN 0.23s`、**`CCD 0.07s`**。
- **窗宽选择（图表 3–4）**：以沪深 300 与中债新综合财富指数（2002-01 起）对比历史估计与未来 12 个月实际相关系数误差，固定窗口与固定起点首个误差低谷均在 **40 个月**。

### 2.2 四类风险度量与精确 CCD 迭代公式（第 9–14、20–21 页，已视觉核验）

1. **普通协方差与标准 CCD**：$\Sigma_{kl} = \frac{1}{h-1}\sum_{s=t-h+1}^t (r_{k,s}-\bar r_k)(r_{l,s}-\bar r_l)$。第 $i$ 个坐标最优正实根与增量更新公式（避免重复矩阵乘法）：
   $$y_i^* = \frac{-(\Sigma y)_i + y_i\sigma_i^2 + \sqrt{\big((\Sigma y)_i - y_i\sigma_i^2\big)^2 + 4\sigma_i^2 b_i \sigma(y)}}{2\sigma_i^2}$$
   $$\Sigma y^* = \Sigma y - \Sigma_{\cdot i} y_i + \Sigma_{\cdot i} y_i^*, \qquad \sigma(y^*) = \sqrt{\sigma(y)^2 - 2y_i\Sigma_{i\cdot}y + y_i^2\sigma_i^2 + 2y_i^*\Sigma_{i\cdot}y^* - y_i^{*2}\sigma_i^2}$$

2. **EWMA 协方差（半衰期 $\tau$，第 9 页）**：
   $$\Sigma^{\text{ewma}}_{kl,t} = \frac{\sum_{s=t-h+1}^t \lambda^{t-s}(r_{k,s}-\bar r_k)(r_{l,s}-\bar r_l)}{\sum_{s=t-h+1}^t \lambda^{t-s}}, \qquad \lambda = 0.5^{1/\tau}$$
   注：原文测试过 Newey-West 自相关修正，但会导致部分风险预算无解，故弃用。

3. **下半协方差与 EWMA 下半协方差（第 11–12 页）**：仅对组合收益低于均值 $(r_{p,s} < \bar r_p)$ 的样本点计入：
   $$\bar\Sigma_{ij} = \frac{\sum_{s=t-h+1}^t \lambda^{t-s}(r_{i,s}-\bar r_i)(r_{j,s}-\bar r_j)\,\mathbf{1}(r_{p,s}<\bar r_p)}{\sum_{s=t-h+1}^t \lambda^{t-s}}$$
   风险贡献近似为 $RC_i = \frac{x_i (\bar\Sigma x)_i}{R(x)}$（忽略指示函数偏导 $\partial \mathbf{1}/\partial x_i = 0$）；每次 CCD 外层更新需先按新权重重算 $\bar\Sigma$。

4. **方差-协方差 VaR 与 VaR-CCD 解析更新（第 13–14、21 页，已视觉核验）**：
   $$\mathrm{VaR}_\alpha = -\mu^T w + Z_\alpha \sqrt{w^T \Sigma w}, \qquad RC_i = w_i \frac{\partial \mathrm{VaR}_\alpha}{\partial w_i} = -\mu_i w_i + Z_\alpha \frac{w_i(\Sigma w)_i}{\sqrt{w^T\Sigma w}}$$
   令 $a = Z_\alpha \sigma_i^2,\ b = Z_\alpha \sum_{j\ne i} w_j \rho_{ij}\sigma_i\sigma_j - \mu_i \sqrt{w^T\Sigma w},\ c = -b_i \sqrt{w^T\Sigma w}$，正实根为：
   $$w_i^* = \frac{-b + \sqrt{b^2 - 4ac}}{2a}$$

### 2.3 重要核验注记与潜在陷阱（Quant Audit）

1. **VaR 降低置信度为何“大幅提升夏普”？（核心机制洞察）**：图表 21 显示置信度从 `0.99 → 0.95 → 0.90` 时回撤由 `3.103% → 2.490% → 2.096%`、夏普由 `1.7751 → 1.8433 → 1.9095`。**数学本质**：当 $\alpha$ 降小时 $Z_\alpha$ 从 `2.326` 骤降至 `1.282`，使得边际风险 $-\mu_i + Z_\alpha \frac{(\Sigma w)_i}{\sigma}$ 中的**负均值项 $-\mu_i$ 权重相对放大**！高夏普低波动的中国债券（中债新综合）边际 VaR 相对股指急剧萎缩，从而迫使模型配入更高比例的债券——即 **VaR 风险预算实为隐式融入了预期收益 $\mu_i$（带均值惩罚的 Tilted Risk Parity）**，并非纯风险度量优势。若用于无长期正趋势或预期收益噪声大的股票/商品池，引入 $-\mu_i$ 反而可能放大参数估计误差！
2. **下标排印不一致**：第 13 页写作 $\mathrm{VaR}_\alpha = -\mu^T w + Z_\alpha\sqrt{w^T\Sigma w}$，第 21 页下标翻转为 $\mathrm{VaR}_{1-\alpha}$，实证均使用正分位 $Z_{0.90}, Z_{0.95}, Z_{0.99}$。
3. **夏普比率口径**：全文按 `年化收益 / 年化波动`（$r_f = 0$）计算（验算：`4.597%/2.843% = 1.6170`，`4.510%/2.362% = 1.9094`）。若扣除 2%~3% 无风险利率，债券重仓组合的超额夏普会显著收缩。

## 3. 实证指标与图表核验

### 3.1 五资产等风险预算（1:1:1:1:1，2002-01~2019-08，40 月窗，图表 13/16/21/22）

| 风险度量模型 | 关键参数 | 年化收益 | 年化波动 | 最大回撤 | 夏普比率 | Calmar |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 普通协方差（基准） | 窗宽 `40` 月 | `4.597%` | `2.843%` | `4.509%` | `1.6170` | `1.0194` |
| EWMA 协方差 | $\tau = 25$ 月 | `4.571%` | `2.810%` | `3.769%` | `1.6268` | `1.2127` |
| 普通下半方差 | 窗宽 `40` 月 | `4.673%` | `2.759%` | `4.498%` | `1.6941` | `1.0390` |
| EWMA 下半方差 | $\tau = 23$ 月 | **`4.694%`** | `2.747%` | `3.863%` | `1.7085` | `1.2150` |
| VaR(0.99) | $\alpha=0.99$ | `4.555%` | `2.566%` | `3.103%` | `1.7751` | `1.4678` |
| VaR(0.95) | $\alpha=0.95$ | `4.533%` | `2.459%` | `2.490%` | `1.8433` | `1.8204` |
| **VaR(0.90)** | $\alpha=0.90$ | `4.510%` | **`2.362%`** | **`2.096%`** | **`1.9095`** | **`2.1516`** |

### 3.2 不同风险预算敏感性（图表 23–25，沪深300:标普500:日经225:CRB:中债）

| 预算档位 | 模型 | 年化收益 | 年化波动 | 最大回撤 | 夏普比率 | Calmar |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| 保守型 `1:1:1:1:1` | 普通协方差 / EWMA下半 / **VaR(0.9)** | 4.597% / 4.694% / 4.510% | 2.843% / 2.747% / **2.362%** | 4.509% / 3.863% / **2.096%** | 1.6170 / 1.7085 / **1.9095** | 1.0194 / 1.2150 / **2.1516** |
| 稳健型 `4:4:4:4:1` | 普通协方差 / EWMA下半 / **VaR(0.9)** | 4.914% / 4.961% / 4.667% | 3.765% / 3.453% / **2.574%** | 8.575% / 7.202% / **2.752%** | 1.3053 / 1.4367 / **1.8129** | 0.5731 / 0.6889 / **1.6959** |
| 激进型 `10:10:10:10:1` | 普通协方差 / EWMA下半 / **VaR(0.9)** | 5.138% / 5.107% / 4.732% | 4.353% / 3.878% / **2.657%** | 11.071% / 9.230% / **2.962%** | 1.1804 / 1.3168 / **1.7812** | 0.4641 / 0.5533 / **1.5977** |

### 3.3 12 组滚动 100 个月子区间均值（2002-01 起每隔 10 月，图表 26–28）

| 指标均值 | 普通协方差 | EWMA 协方差 | 普通下半方差 | EWMA 下半方差 | **VaR(0.90)** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| 年化收益率均值 | `4.301%` | `4.291%` | `4.366%` | **`4.392%`** | `4.336%` |
| 夏普比率均值 | `1.5029` | `1.5094` | `1.5701` | `1.5782` | **`1.7828`** |
| 最大回撤均值 | `3.377%` | `3.315%` | `3.087%` | `3.096%` | **`1.907%`** |

## 4. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：
  - **直接可用**：CCD + EWMA 下半协方差可直接用于 **FOF / 多策略组合 / 宽基+债券“固收+”/ 行业 ETF 风险预算配权**，速度比 SQP 快两个数量级且无初值依赖。若使用 `VaR-CCD`，务必先检验各子资产历史 $\mu_i$ 的样本外持续性，防止高估趋势资产并挤出分散化。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：本报告原生包含 `CRB 综合现货` 与 `中债新综合`，完全可**直接迁移**至期货多品种 CTA 资金分配层（将 40 个月改写为日频 `252~500` 日滚动窗、半衰期 $\tau=60\sim 120$ 日），优先推荐 **EWMA 下半协方差**（纯下行波动控制，不依赖高噪声均值 $\mu_i$）。对“股指+商品+国债”跨品种全天候期货组合，可进一步结合 `CVaR/ES` 或给 $\mu_i$ 做收缩估计（shrinkage）再接入 `VaR-CCD`。
  - **可用 500ms 五档快照近似替代 L3**：无需 L3。
  - **依赖逐笔委托无法直接复现**：无 L3 依赖（不适用）。
- **高频做市/执行 (`hft_maker`)**：
  - 在多合约做市盘后/盘中实时风险分配中，**EWMA 下半协方差（毫秒/秒级短半衰期）**可更快识别突发单边下跌风险相关性上升，结合 CCD 增量更新可在微秒级重算多品种风险预算上限与库存限额。
- **可直接落地的候选因子/信号表达式清单**：
  - `ewma_semicov_rb(R, halflife=23, b=target_budget)`（纯风险驱动，优先用于多策略/商品 CTA 组合）
  - `var_ccd_rb(R, alpha=0.90, b=target_budget)`（适用于含稳健债券腿的“固收+”/全天候配置）
  - `downside_semi_vol = sqrt(ts_mean(min(ret - ts_mean(ret, W), 0)^2, W))`（单资产下行波动率风险预算分母）

## 5. 衍生因子/模型卡片清单

已写入 [wave_g8_b.jsonl](file:///home/xav/project/Research_KB/raw_sources/github/staging/wave_g8_b.jsonl)（共 4 张）：

1. `KB_pdf_htsc_risk_budget_measure_01_RB_EWMA_COV` — EWMA 协方差风险预算模型（半衰期 25 月，CCD 求解）
2. `KB_pdf_htsc_risk_budget_measure_02_RB_SEMIVAR_EWMA` — EWMA 下半协方差风险预算模型（半衰期 23 月）
3. `KB_pdf_htsc_risk_budget_measure_03_RB_VAR_CCD` — 方差-协方差 VaR 风险预算模型（解析 CCD 迭代，90%/95%/99%）
4. `KB_pdf_htsc_risk_budget_measure_04_RB_CCD_BASE` — 标准协方差风险预算模型（Roncalli 2013 对数障碍凸等价 + CCD 增量更新）
