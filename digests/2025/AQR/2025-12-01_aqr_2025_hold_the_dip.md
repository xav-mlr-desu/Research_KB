---
schema_version: '2.0'
doc_id: aqr_2025_hold_the_dip
title: Hold the Dip
source_type: academic_paper
institution: AQR
institution_type: buy_side_quant
source_channel: AQR Alternative Thinking
series: Alternative Thinking 2025 Issue 4
authors:
- Jeff Cao
- Nathan Chong
- Dan Villalon
report_date: '2025-12-01'
year: '2025'
publish_date: '2025-12-01'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
- futures_index
- futures_commodity
applicable_assets:
- equity
- futures_index
- futures_commodity
- futures_treasury
- etf_lof
- multi_asset
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: native
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: not_applicable
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- cta_trend_momentum
- technical_morphology
- allweather_risk_parity
economic_l1:
- reversal_mean_reversion
- momentum_trend
economic_l2:
- extreme_return_reversal
- ts_momentum
input_freq: daily
holding_horizon: multi_horizon
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- statistical_econometric
- time_series_signal
- event_study
kb_status: tier1_verified
external_report_ids:
- AQR:AT_2025_HOLD_THE_DIP
source_url: https://www.aqr.com/Insights/Research/Alternative-Thinking/Hold-the-Dip
digest_rel_path: digests/2025/AQR/2025-12-01_aqr_2025_hold_the_dip.md
abstract: 论文（AQR《Alternative Thinking》2025 Issue 4）系统检验流行交易策略“逢低买入（Buy the Dip, BTD）”在长周期是否优于买入持有与趋势跟踪。作者在 S&P 500 上构造 196 种 BTD 参数组合（4 种跌幅 -5%/-10%/-15%/-20% × 7 种下跌窗口 1W–1Y × 7 种持有期 1M–5Y，其余时间持现），测试 1965–2025 年（价格收益）与 1989–2025 年（全收益）发现：毛收益下 BTD 平均夏普比被动美股低 -0.04（降幅约 16%，超 60% 参数跑输），1989–2025 更低 -0.27（降幅 -47%）；相对美股平均年化 Alpha 仅 0.5%，196 个组合中仅 16 个（8%）跨过未校正的 |t|>1.96，经成对相关性 0.41 校正后的显著性阈值 3.52 则无一达标。机理上，BTD 实为“动量周期上的价值投资者”，剔除平均 Beta（0.41）后与 SG Trend 的平均相关性为 -0.14。在 2000–2025 年四次 >20% 熊市中，BTD 平均累计亏损 -18.4%，而 SG Trend（费后）平均盈利 +28.6%（仅 2020 年 2–3 月极短急跌微亏 -2.4%），全样本夏普高出 +0.20、年化 Alpha 4.7%（t=1.8） vs BTD 平均 0.3%（t=0.3）。附录验证 Mag7（2012–2025）同样跑输被动持有。最后量化了将 Global 60/40 抽出 20% 改配纯趋势、Total Return Trend（0.65×Trend+0.50×Eq-0.25%）与 Portable Alpha Trend（0.65×Trend+1.00×Eq-0.50%）三种方案，夏普均自 0.45 升至 0.49–0.53。
---

# Hold the Dip

## 1. 元数据与来源说明

- **标题**：Hold the Dip（AQR Alternative Thinking 2025 Issue 4）
- **作者**：Jeff Cao、Nathan Chong、Dan Villalon（Portfolio Solutions Group；致谢 Cliff Asness、Jordan Brooks、Will Dempsey、Roberto Giuffrida、Antti Ilmanen、Thom Maloney、Mehul Sachdev）
- **机构归属**：`AQR`（`buy_side_quant`）
- **出版日期与版本核验**：PDF 首页标注 **AQR Alternative Thinking 2025 Issue 4**（无月/日印刷）；PDF 元数据 `creationDate: 2026-01-09`（可能系定稿重排上传日期），与任务分配 `date_hint: 2025-12-01`（2025 Q4）对齐，故取 `report_date: 2025-12-01`、`year: 2025`。共 22 页（正文 15 页，附录 1 页，参考文献与披露 6 页）。
- **外部编号**：`AQR:AT_2025_HOLD_THE_DIP`（PDF 尾页 `Request ID: 399800`）
- **来源链接**：<https://www.aqr.com/Insights/Research/Alternative-Thinking/Hold-the-Dip>
- **核验方式**：全文 22 页提取文本完整通读，视觉渲染核验 Page 6（Exhibit 3）、Page 9（Exhibit 5）、Page 13（Exhibit 8 核对）与 Page 16（Exhibit A1 核对）。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 196 参数 BTD 规则网格（Part 1, Exhibit 2, pp. 4–5）

在每个交易日 $t$，对标的（S&P 500 或单只 Mag7 个股）定义参数三元组 $(D, L, H)$：
- **跌幅深度 $D$**：$\{-5\%, -10\%, -15\%, -20\%\}$（稳健性检验亦测试了波动率缩放阈值 $\{-1.0, -1.5, -2.0, -2.5, -3.0\}\sigma_L$，结论一致）；
- **下跌窗口 $L$**：$\{\text{1W, 2W, 3W, 1M, 3M, 6M, 1Y}\}$；
- **持有期 $H$**：$\{\text{1M, 2M, 3M, 6M, 1Y, 3Y, 5Y}\}$。

信号与头寸规则：若过去窗口 $L$ 的累计跌幅达到 $D$（$P_t / P_{t-L} - 1 \le D$），则全仓买入并持有 $H$（期间遇新信号不叠加加倍，脚注 8 指出“加倍补仓”结果介于 5% 与 10% 组合之间）；否则持有现金（ICE BofA 3M T-Bill Index）。共 $4 \times 7 \times 7 = 196$ 个组合；在 2000–2025 样本中，因未发生“1 周内跌 20%”，剔除 7 个无交易信号组合后剩 **189** 个有效组合。

### 2.2 超额收益与 Beta 调整 Alpha 回归（pp. 6–9）

为剥离 BTD 的静态多头 Beta 暴露（189 个组合 2000–2025 平均 Beta 为 **0.41**），定义纯择时超额收益回归：

$$r_{i,t}^{\mathrm{BTD}} - r_{f,t} = \alpha_i + \beta_i (r_{m,t} - r_{f,t}) + \varepsilon_{i,t}$$

同时计算经全样本 Beta 剥离后的纯择时组件 $r_{i,t}^{\mathrm{timing}} = (r_{i,t}^{\mathrm{BTD}} - r_{f,t}) - \hat{\beta}_i(r_{m,t} - r_{f,t})$，与零长期 Beta 的 SG Trend Index 计算相关系数。针对 196 个非独立策略的多重检验，作者依据成对平均相关系数 **0.41** 计算出调整后显著性阈值：**$|t| > 3.52$**（Footnote 15）。

### 2.3 三种“Alpha + Beta”趋势叠加组合（Part 3, pp. 13–14）

以 Global 60/40（60% MSCI World + 40% Bloomberg Global Aggregate）为起点，按比例抽资 **20%** 配置至以下五种方案之一：
- 纯趋势：`SG Trend Index`（费后）
- **Total Return Trend**：`0.65 × SG Trend Index + 0.50 × Equity Markets − 0.25%/yr`（股票融资成本代理）
- **Portable Alpha Trend**：`0.65 × SG Trend Index + 1.00 × Equity Markets − 0.50%/yr`（股票融资成本代理）

## 3. 实证数据口径、关键指标与审计警示

### 3.1 BTD vs 被动美股与 SG Trend 核心指标（原文精确数值）

| 对比维度 | 样本区间 | 精确结果 | 统计/补充说明 |
|---|---|---:|---|
| BTD 196 组合平均 ΔSharpe（vs S&P 500 价格收益） | Jan 1965 – Sep 2025 | **-0.04（≈ -16%）** | **>60%** 组合跑输；Exhibit 3 视觉显示被动线约 **0.20–0.21** |
| BTD 196 组合平均 ΔTotal Return（vs 被动） | Jan 1965 – Sep 2025 | **-1.1% p.a.** | Footnote 10：P75 仍落后 0.6%，P25 落后 1.7% |
| BTD 196 组合平均 ΔSharpe（vs S&P 500 **全收益含股息**） | Oct 1989 – Sep 2025 | **-0.27（-47%）** | 毛收益口径 |
| BTD 196 组合平均年化 Alpha（vs 被动） | Jan 1965 – Sep 2025 | **+0.5%** | 偏度 -0.12，超额峰度 -0.54；仅 **16/196（8%）** 过 `|t|>1.96`；**0/196** 过调整阈值 `3.52`；等权组合 `t = 1.1` |
| 5 年长窗口 BTD（“价值周期上的价值投资”） | Jan 1965 – Sep 2025 | SR **0.21**, Alpha **0.8%** | Footnote 18：`t = 1.0`（仍不显著） |
| 189 个 beta 调整 BTD vs SG Trend 平均相关系数 | Jan 2000 – Sep 2025 | **-0.14** | Exhibit 5 绝大多数参数组合均为负相关 |
| SG Trend 净超额收益 / 对美股 Alpha | Jan 2000 – Sep 2025 | **4.0% / 4.7%** | `t = 1.8`；同期 BTD 平均 Alpha **0.3%**（`t = 0.3`）；SG Trend 净夏普 **0.30**，比 BTD 均值高 **+0.20** |

### 3.2 S&P 500 最差四次熊市（>-20%）累计收益（Exhibit 7, p. 12，原文精确数值）

| 熊市区间 | S&P 500 | BTD (Mean) | BTD (P75) | BTD (P25) | SG Trend（费后） |
|---|---:|---:|---:|---:|---:|
| Oct 10, 2007 – Mar 09, 2009 | -55.3% | -34.0% | -28.5% | -22.6% | **+31.7%** |
| Sep 02, 2000 – Oct 09, 2002 | -47.4% | -14.7% | +7.8% | +7.8% | **+51.4%** |
| Feb 20, 2020 – Mar 23, 2020 | -33.8% | -17.3% | -9.5% | -9.5% | -2.4% |
| Jan 04, 2022 – Oct 12, 2022 | -24.5% | -7.7% | +0.7% | +0.7% | **+33.9%** |
| **四次平均** | **-40.2%** | **-18.4%** | **-7.4%** | **-5.9%** | **+28.6%** |

### 3.3 组合层面“Alpha + Beta”效果（Exhibit 8, p. 13，Jan 2000 – Sep 2025，原文精确数值）

| 组合（抽出 20% 替代 Global 60/40） | Global 60/40 | +20% BTD | +20% SG Trend | +20% Total Return Trend | +20% Portable Alpha Trend |
|---|---:|---:|---:|---:|---:|
| Average Excess Return | 4.2% | 4.0% | 4.1% | 4.4% | **5.0%** |
| Volatility | 9.3% | 8.8% | **7.8%** | 9.0% | 10.4% |
| Sharpe Ratio | 0.45 | 0.46 | **0.53** | 0.49 | 0.50 |
| Equity Beta | 0.61 | 0.57 | **0.48** | 0.58 | 0.68 |
| Worst Drawdown | -33.6% | -32.8% | **-24.6%** | -31.1% | -35.9% |

### 3.4 审计警示与原文瑕疵

- **正文措辞笔误（已核验 p. 14 vs Exhibit 8）**：p. 14 bullet 3 称 Portable Alpha Trend "achieved higher returns (more than 20% per annum on average compared to the starting portfolio)"——实际 Exhibit 8 年化超额收益从 `4.2%` 升至 `5.0%`（相对提升 `(5.0-4.2)/4.2 = +19.0%`，并非“每年多赚 20% 以上”，且严格来说连相对 20% 也差 1 个百分点）。
- **Exhibit 7 分位数并列异常**：在 2000–02、2020、2022 三次熊市中，`BTD (75th Percentile)` 与 `BTD (25th Percentile)` 的累计收益**完全相同**（`7.8% / -9.5% / 0.7%`），可能系两分位对应的策略恰在该阶段同为空仓或持仓一致，原文未解释。
- **费用口径不对称但保守**：BTD 全部为**毛收益（零手续费/滑点）**，而 SG Trend 为**净收益（扣管理费/业绩提成与成本）**，因此趋势跟踪的真实优势比表观数字更大。
- **BTD 样本未覆盖高频统计套利**：作者明确排除日内/分钟级短周期均值回归（Footnote 5），结论仅适用于 1 周–1 年跌幅与 1 月–5 年持有期的择时场景；此外长期定投（DCA）等“等回调再投”的择时变体未做完整数值表（仅 Footnote 13 定性否定）。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Futures（股指/商品/国债期货）** | `native` | 仅需日频收盘/复权价格序列即可完整复现 196 参数 BTD 网格、多重检验校正及 Portable Alpha 叠加回测（**零额外数据障碍**）。 | **直接指导策略研发与风控**：(1) **禁止在 CTA 或股指日频/周频择时中盲目采用“跌 X% 抄底持仓 Y 月”的规则**——其本质与趋势跟踪负相关（-0.14），且在长熊市中是空波动率头寸；(2) 国内可重点检验 **IF/IC/IM 股指期货（含年化贴水 Alpha）+ 多品种商品趋势跟踪** 的 `Portable Alpha Trend`（类似 `0.65×Trend + 1.00×IdxFut`）架构，用保证金资本效率同时收获股指贴水 Beta 与趋势凸性。 |
| **Ashare_LFT（A 股/ETF）** | `adapt_needed` | 仅需日频 OHLCV；A 股散户占比更高、T+1 制度与涨跌停可能使短周期（1–5 天）超跌反转与美股存在差异。 | **务必做本土化参数分层检验**：AQR 论文否定的是周–年尺度的 BTD（1W–1Y 跌幅，1M–5Y 持有），对 A 股而言可在宽基 ETF（沪深 300/中证 1000）上复刻 196 网格验证“是否同样是动量周期上的价值错位”，同时严格区分 **A 股日频短反转（3–20 日截面选股）** 与 **单一指数时序抄底择时**，切忌混为一谈。 |
| **hft_maker（高频做市）** | `not_applicable` | 论文属中低频时序择时研究，明确排除了日内/高频统计套利场景。 | 不适用。 |
