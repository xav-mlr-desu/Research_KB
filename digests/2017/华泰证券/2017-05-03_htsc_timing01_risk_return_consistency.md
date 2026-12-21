---
schema_version: '2.0'
doc_id: pdf_htsc_timing01_risk_ret_consist
title: 华泰风险收益一致性择时模型——华泰金工择时系列研究
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券研究所
series: 华泰金工择时系列
authors:
- 林晓明
- 刘志成
report_date: '2017-05-03'
year: '2017'
publish_date: '2017-05-03'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- futures_index
- futures_commodity
migration_matrix:
  cn_equity: native
  futures_commodity: adapt_needed
  futures_index: direct
  futures_treasury: not_applicable
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- crowding_sentiment_timing
- technical_morphology
economic_l1:
- macro_cross_asset
- momentum_trend
economic_l2:
- style_risk_beta
- ts_momentum
input_freq: weekly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- statistical_econometric
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- '3728542'
source_url: local://raw_sources/github/track_b/huatai-finengi-report/【华泰金工】择时1：华泰风险收益一致性择时模型20170503.pdf
digest_rel_path: digests/2017/华泰证券/2017-05-03_htsc_timing01_risk_return_consistency.md
abstract: 华泰金工择时系列首篇提出逆用 CAPM 的“风险收益一致性”大盘择时模型：计算 29 个中信一级行业相对万得全 A 的滚动 98 周 Beta（使用上周 Beta β_{t-1} 规避当周收益内生干扰），求当周行业收益率与滞后 Beta 的截面 Spearman 秩相关系数并取 4 周滑动平均 ρ̄_s；当 ρ̄_s ≥ 0.128 连续两次触发看多，≤ -0.128 连续两次触发看空（反向则计数清零）。2006.12.22-2017.04.21 共 530 周内发出 26 次信号（完成 25 笔交易），胜率 72%、平均盈利 21.25%、平均亏损 -3.58%、盈亏比 15.27；万得全 A 多空年化 31.20%（波动 29.66%、MDD -37.33%、夏普 1.0518），样本内（07-12）夏普 0.9806、样本外（13-17）夏普 1.1349。纯多头年化 22.21%（夏普 1.0142、MDD -40.33%）；叠加 20 日均线共振后，纯多年化升至 24.12%、波动骤降至 16.72%、MDD 收敛至 -22.98%、夏普跃升至 1.4425。
---

# 华泰风险收益一致性择时模型——华泰金工择时系列研究

## 1. 元数据与来源说明

- **报告标题**：华泰风险收益一致性择时模型——华泰金工择时系列研究（Page 1 核验）
- **作者**：林晓明（SAC: S0570516010001）、刘志成（联系人）
- **机构**：华泰证券（华泰证券研究所）
- **发布日期**：2017-05-03（20 页）
- **本地 PDF**：`raw_sources/github/track_b/huatai-finengi-report/【华泰金工】择时1：华泰风险收益一致性择时模型20170503.pdf`
- **库内重叠映射**：`external_report_ids: ["3728542"]`（对应 `kb.sqlite` 中 `rpt_3728542`）。
- **校验方式**：`pdftotext -layout` 全文提取 + `read_file` 图像核验 Page 1。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 CAPM 逆向推理与指标定义（p.3, p.9-10）

根据 CAPM：$E(R_p) = R_f + \beta_p(R_m - R_f)$。当行业截面 Beta 结构相对稳定时，市场上涨阶段高 Beta 行业涨幅更大（收益与 Beta 正相关），市场下跌阶段高 Beta 行业跌幅更大（收益与 Beta 负相关）。**逆用该结构关系即可观测大盘多空状态**。

1. **基础数据**：万得全 A（市场基准）与 **29 个中信一级行业指数**的**周频收益率**；全样本 `2005-01-04` 至 `2017-04-21`（扣除滚动 Beta 计算窗口后，实际信号统计区间 `2006-12-22` 至 `2017-04-21`，共 `530` 周）。其中样本内 `2005-01-04` 至 `2012-12-31`，样本外 `2013-01-01` 至 `2017-04-21`。
2. **截面 Spearman 秩相关系数**（采用滞后一期 Beta $\beta_{t-1}$ 防止当周异常值污染当周 Beta，假设周内 Beta 静态不变）：
   $$\rho_{s,t} = 1 - \frac{6 \sum_{i=1}^{n} d_i^2}{n(n^2 - 1)}, \qquad d_i = \text{rank}(\beta_{t-1, i}) - \text{rank}(r_{t, i}), \quad n = 29$$
3. **4 周滑动平均滤波**：
   $$\bar{\rho}_{s,t} = \frac{1}{4}\sum_{k=0}^{3} \rho_{s, t-k}$$

### 2.2 信号生成与均线共振规则（p.10, p.17-18）

- **样本内网格优化**（Beta 窗口 `96~104` 周，阈值 `0.100~0.300` 步长 `0.001`，优化目标为样本内夏普比率）：最优区间集中在阈值 `0.125~0.150`，全局最高点为 **Beta 窗口 `98` 周、阈值 $\theta = 0.128$**（图表 34/39 显示样本内与全样本参数热力形状一致）。
- **连续两次同向确认规则**：
  - 若 $\bar{\rho}_{s,t} \ge 0.128$，记一次看多；若 $\bar{\rho}_{s,t} \le -0.128$，记一次看空；
  - 连续观测到**两次**同向信号时，正式发出多/空切换指令（中间若介于 $(-0.128, 0.128)$ 则维持计数；若出现反向信号则清空原计数，从反向 1 次重新计数）。
  - *示例*：`2007-02-02` 与 `2007-02-09` 连续两次 $\ge 0.128$ → 看多；`2008-01-11` 一次看空被后续四次看多清零，直至 `2008-03-14` 与 `2008-03-28` 连续两次 $\le -0.128$ → 看空。
- **均线辅助共振策略（p.17-18）**：计算万得全 A 当周收盘价与 **20 日均线**之差（正=均线看多，负=均线看空）；仅当均线信号与风险收益一致性信号**同向**时持有对应多/空头寸，否则清仓空仓。

### 2.3 回测业绩汇总（万得全 A，报告未报告交易成本假设）（p.11-19）

- **交易级统计（图表 31，2006.12.22–2017.04.21，26 次反转信号，完成 25 笔交易）**：
  - 平均约每 `20` 周反转一次；全样本胜率 **`72%`**（18 盈 7 亏，样本内胜率 `76.92%`）；
  - 单次平均盈利 **`21.25%`**、平均亏损 **`-3.58%`**；最大单笔盈利 **`136.42%`**（`2014-07-11` 做多至 `2015-06-26`）、最大单笔亏损 **`-7.41%`**（`2014-01-10` 做空至 `2014-07-11`）；
  - **盈亏比 `15.27`**（注：该指标应为总盈利金额/总亏损金额的 Profit Factor 口径，因 $21.25/3.58 \approx 5.94$，而 $(18\times 21.25)/(7\times 3.58) \approx 15.26$，恰好完全吻合！）。

- **组合绩效汇总（图表 46）**：

| 策略名称 | 年化收益 | 年化波动 | 最大回撤 | 夏普比率 |
| --- | ---: | ---: | ---: | ---: |
| 风险收益一致性择时 — **多空全样本** | **`31.20%`** | `29.66%` | `-37.33%` | `1.0518` |
| 风险收益一致性择时 — 多空样本内（07–12） | `30.01%` | `30.60%` | `-37.33%` | `0.9806` |
| 风险收益一致性择时 — 多空样本外（13–17） | **`32.22%`** | `28.39%` | `-35.26%` | **`1.1349`** |
| 风险收益一致性择时 — 纯多头 | `22.21%` | `21.90%` | `-40.33%` | `1.0142` |
| **风险收益一致性 + 20 日均线（纯多）** | **`24.12%`** | **`16.72%`** | **`-22.98%`** | **`1.4425`** |
| 风险收益一致性 + 20 日均线（多空） | `30.58%` | `24.38%` | `-44.14%` | `1.2543` |

### 2.4 核心风险与局限性（p.4, p.13, p.19）

- **风格剧变导致 Beta 跃迁滞后**：最大回撤集中于 `2015` 年中急速下跌与 `2009-03` 风格切换期。`2015` 年 5-6 月 TMT 行业 Beta 急剧跃升而银行/非银 Beta 快速下滑，98 周长窗口滚动 Beta 滞后失真导致信号钝化。
- **参数敏感与未扣费用**：Spearman 阈值精确至千分位（`0.128`），虽然图表 34/39 显示 `0.125~0.150` 较稳健，但原文未扣除交易成本/滑点（多空反转平均每 20 周 1 次影响不大，但叠合 MA20 后换手率将显著提高），且样本仅截至 `2017-04`，需在 2018-2026 年的抱团/微盘风格切换环境中做长样本样本外复核。
- **基准未并列披露**：图表 46 未给出同期万得全 A 买入持有指标。

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：
  - **原生可用（`native`）**：零另类数据依赖，仅用全市场与行业周频收盘价，非常适合作为宽基指数择时、指增仓位管理或行业轮动中的“市场状态闸门”。实盘建议改用指数加权/缩短窗口（如 52 周）与行业 Beta 滞后对照测试，并重点检验 `2017-2026` 样本外稳健性。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - **可直接用于分钟/日频 CTA**：
    - **股指期货（`direct`）**：信号直接作用于全市场 Beta 风险溢价方向，可直接映射至 IF/IH/IC/IM 方向性择时（纯多或结合 MA20 共振），尤其适合作为多空对冲的 Beta 暴露开关。
    - **商品期货（`adapt_needed`）**：将 29 个行业替换为流动性良好的商品品种池，将万得全 A 替换为商品等权/南华综合指数，检验“高 Beta 领涨 vs 低 Beta 抗跌”结构是否能逆向识别商品整体风险偏好（Risk-on/Risk-off）状态。
    - **国债期货（`not_applicable`）**：利率品缺乏截面多行业 Beta 结构，不适用。
  - **可用 500ms 五档快照近似替代 L3**：不适用。
  - **依赖逐笔委托无法直接复现**：无。
- **高频做市/执行（`hft_maker`）**：
  - **间接迁移**：周频 Beta 相关性仅能作宏观 Risk-On / Risk-Off 开关；但**“横截面 Beta vs 同期收益的秩相关系数”思想**可降至日内分钟级（例如用一篮子指数成分股过去数日的 Beta 与最近 5 分钟收益求截面 Spearman 秩相关），作为股指期货/ETF 做市时的**瞬时方向流（beta-led market drift）状态变量**，用于辅助盘口偏斜定价。
- **可直接落地的候选因子/信号表达式清单**：
  1. `beta_lag1(i, t) = rolling_beta(ret_i, ret_mkt, window=98w).shift(1)`
  2. `rrc_rho_4w(t) = ts_mean(cs_spearman(beta_lag1(t), ret_ind(t)), 4)`
  3. `rrc_signal(t) = dual_confirm_state(rrc_rho_4w(t), upper=0.128, lower=-0.128)`（连续 2 次越界翻转，反向清零）
  4. `rrc_ma20_long(t) = (rrc_signal(t) == 1) & (close_mkt(t) > ts_mean(close_mkt, 20))`
