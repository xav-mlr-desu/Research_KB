---
schema_version: '2.0'
doc_id: pdf_htsec_hf75_lob_recon
title: 选股因子系列研究（七十五）——限价订单簿（LOB）的还原和应用
source_type: broker_pdf
institution: 海通证券
institution_type: sellside_broker
source_channel: Quant-Report
series: 选股因子系列研究（七十五）
authors:
- 冯佳睿
- 余浩淼
report_date: '2021-12-27'
year: '2021'
publish_date: '2021-12-27'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
- etf_lof
applicable_assets:
- equity
- etf_lof
- futures_commodity
- futures_index
- futures_treasury
- convertible_bond
migration_matrix:
  cn_equity: native
  futures_commodity: approx_500ms
  futures_index: approx_500ms
  futures_treasury: approx_500ms
  etf_lof: native
  convertible_bond: adapt_needed
  options: unassessed
research_domain: microstructure_execution
strategy_tracks:
- hft_market_making_lob
- optimal_execution_tca
- cs_multifactor
economic_l1:
- liquidity_microstructure
economic_l2:
- lob_imbalance_depth
- order_flow_ofi_trade
- spread_impact_exec
input_freq: tick_l3
holding_horizon: multi_horizon
data_tiers:
- l3_tick_order_trade
- l2_orderbook_snapshot
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
- cross_sectional_sorting
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- '4707633'
source_url: https://github.com/QuantNi/Quant-Report
digest_rel_path: digests/2021/海通证券/2021-12-27_htsec_hf75_lob_recon.md
abstract: 随上交所 2021 年 5 月上线逐笔委托行情，沪深两市完整还原 0.01s 级限价订单簿（LOB）成为可能。报告系统梳理沪深 Level-2 接口差异、LOB 还原流程与三大应用：（1）队列级模拟撮合与简单 TWAP（0.5s 延迟），揭示限价单 TWAP 在大单/低流动性下因分钟末强制市价成交堆积（比例 44%~96%）反而劣于市价单；（2）构造 4 个买一/卖一 LOB 衍生指标（SheetDiff、OrderDiff、MatchDiff、CancelDiff）线性预测下 3 秒买卖限价成交概率差（京东方 A / 证券 ETF 准确率 63%~66%、F-score 68%~71%），改进 TWAP 在京东方 A 和证券 ETF 上全面优于简单市价/限价 TWAP，日均降本 0.3~1.4bp（平安/创业板 50ETF 因市价单比例上升未必改善）；（3）将“开盘后买入意愿”精确分解为净挂单、净撤单、净成交与被动净买入 4 个 LOB 子因子（深交所 2016.01~2021.09），验证 LOB 复原口径（IC 0.034、ICIR 4.006）与 3s 快照口径（IC 0.034、ICIR 3.988）一致，其中被动净买入 IC -0.027（与净撤单相关 0.873）、净成交 IC -0.022、净挂单 IC 0.014、净撤单 IC 0.009；正交 IC 加权仅微幅提至 ICIR 4.023（多空 1.31%），指出高频海量 LOB 特征亟需深度学习做非线性融合。
---

# 选股因子系列研究（七十五）——限价订单簿（LOB）的还原和应用

## 1. 元数据与原件/代码溯源

| 字段 | 内容 |
| --- | --- |
| 报告标题 | 选股因子系列研究（七十五）——限价订单簿（LOB）的还原和应用 |
| 机构 / 类型 | 海通证券 / `sellside_broker` |
| 作者 | 冯佳睿（S0850512080006）、余浩淼（S0850516050004） |
| 发布日期 | 2021-12-27（共 24 页） |
| `kb.sqlite` 重叠核查 | 对应 `rpt_4707633`（`external_report_ids: ["4707633"]`，原库含 2 张 rough 抽取卡） |
| 样本区间 | TWAP 模拟与 LOB 预测：2021-06 ~ 2021-08（京东方 A、中国平安、证券 ETF、创业板 50ETF）；买入意愿分解：深交所 2016-01 ~ 2021-09 |
| 原始 PDF 路径 | `raw_sources/github/track_b/Quant-Report/量价_level2级别研报/海通证券/20211227-海通证券-选股因子系列研究（七十五）：限价订单簿（LOB）的还原和应用.pdf` |
| 官方规范引用 | 《上海证券交易所 LDDS 系统 Level-2 行情接口说明书》、《深圳证券交易所 STEP 行情数据接口规范》 |
| 核验状态 | `tier1_chart_verified`（已渲染并核对第 11、12、17、18 页全部矢量/图片公式与表格） |

## 2. 核心逻辑与精确数学公式

### 2.1 沪深逐笔行情差异与 LOB 还原要点
- **更新与推送**：深交所每 0.01s 实时推送；上交所将过去 3s 逐笔与快照打包推送。二者均靠**逐笔统一序号**排序同 0.01s 内的挂/撤/成交事件。
- **三处核心结构差异**：
  1. 撤单字段：深交所存于**逐笔成交**（标记“成交/撤单”）；上交所存于**逐笔委托**（“删除委托订单”）。
  2. 市价单定价：深交所对手方最优/本方最优市价单在委托表中价格记为 `0` 或 `-1`，需用前序 LOB 状态还原真实价格。
  3. 完整成交订单：深交所所有成交单号均可溯回委托表；上交所若某单**立即全部成交**，委托表无记录。
- **相比 3s 快照的三大优势**：更新粒度 $<0.01\text{s}$；消除交易所按证券代码顺序生成 3s 快照带来的固定相位延迟；完整覆盖涨跌停间数百档全队列订单明细（不局限于买一/卖一前 50 笔）。

### 2.2 执行侧：买一/卖一 LOB 衍生指标（第 12 页原图逐字核验）
定义目标变量“**限价买卖委托成交概率**”（滞后 3s）：3s 内成交量最大的限价买单委托量 / 全部限价买单委托量，减去卖方对应比值。以此为二分类符号信号指导限价/市价切换。

4 个先导 LOB 特征（`TotVol` 虽原文下标写作 $B_1$，实际汇总买一与卖一两侧挂/撤/成总和）：

$$\text{SheetDiff}_{t_j} = \frac{V_{B_1, t_j} - V_{A_1, t_j}}{V_{B_1, t_j} + V_{A_1, t_j}}$$

$$\text{TotVol}_{B_1, t_{j-1,j}} = \text{OrderVol}_{B_1, t_{j-1,j}} + \text{OrderVol}_{A_1, t_{j-1,j}} + \text{CancelVol}_{B_1, t_{j-1,j}} + \text{CancelVol}_{A_1, t_{j-1,j}} + \text{MatchVol}_{B_1, t_{j-1,j}} + \text{MatchVol}_{A_1, t_{j-1,j}}$$

$$\text{MatchDiff}_{t_{j-1,j}} = \frac{\text{MatchVol}_{B_1, t_{j-1,j}} - \text{MatchVol}_{A_1, t_{j-1,j}}}{\text{TotVol}_{B_1, t_{j-1,j}}}$$

$$\text{OrderDiff}_{t_{j-1,j}} = \frac{\text{OrderVol}_{B_1, t_{j-1,j}} - \text{OrderVol}_{A_1, t_{j-1,j}}}{\text{TotVol}_{B_1, t_{j-1,j}}}$$

$$\text{CancelDiff}_{t_{j-1,j}} = \frac{\text{CancelVol}_{B_1, t_{j-1,j}} - \text{CancelVol}_{A_1, t_{j-1,j}}}{\text{TotVol}_{B_1, t_{j-1,j}}}$$

**交易决策规则**：每个交易日用前一日数据重拟合上述 4 特征对滞后 3s 买卖成交概率的线性回归，每 3s 初代入预测值 $\hat{p}$：买入时 $\hat{p}>0$ 下本方最优限价单、否则市价单；卖出时 $\hat{p}<0$ 下限价单、否则市价单；下单延迟假设 **0.5s**，分钟末未成交部分强制市价清仓。

### 2.3 Alpha 侧：“开盘后买入意愿”的 LOB 四因子精确分解（第 17–18 页原图核验）
对于任意 3s 窗口 $[j,\, j+3]$（聚焦 9:30–10:00），定义委买/委卖增量价格集合：

$$\text{Set}_{\text{bid}} = \begin{cases} [B_{1,t},\, B_{1,t+3}], & B_{1,t+3} > B_{1,t} \\ \{B_{1,t}\}, & B_{1,t+3} \le B_{1,t} \end{cases}, \qquad \text{Set}_{\text{ask}} = \begin{cases} [A_{1,t+3},\, A_{1,t}], & A_{1,t+3} < A_{1,t} \\ \{A_{1,t}\}, & A_{1,t+3} \ge A_{1,t} \end{cases}$$

汇总集合内的挂单、撤单、成交金额并做买卖差：

$$\text{NetSetOrderAmt}_{j,j+3} = \sum_{B_i \in \text{Set}_{\text{bid}}} \text{OrderAmt}_{B_i} - \sum_{A_i \in \text{Set}_{\text{ask}}} \text{OrderAmt}_{A_i}$$

$$\text{NetSetCancelAmt}_{j,j+3} = \sum_{B_i \in \text{Set}_{\text{bid}}} \text{CancelAmt}_{B_i} - \sum_{A_i \in \text{Set}_{\text{ask}}} \text{CancelAmt}_{A_i}$$

$$\text{NetSetMatchAmt}_{j,j+3} = \sum_{B_i \in \text{Set}_{\text{bid}}} \text{MatchAmt}_{B_i} - \sum_{A_i \in \text{Set}_{\text{ask}}} \text{MatchAmt}_{A_i}$$

再定义全档位被动净买入金额（等于净主卖，即净主买的相反数）：

$$\text{NetMatchAmt}_{j,j+3} = \sum \text{MatchAmt}_{B_i} - \sum \text{MatchAmt}_{A_i}$$

于是 **净委买增额** 与 **买入意愿** 精确恒等分解为 4 项：

$$\text{NetIncAmt}_{j,j+3} = \text{NetSetOrderAmt}_{j,j+3} - \text{NetSetCancelAmt}_{j,j+3} - \text{NetSetMatchAmt}_{j,j+3}$$

$$\text{BidIntentionAmt}_{j,j+3} = \text{NetIncAmt}_{j,j+3} - \text{NetMatchAmt}_{j,j+3} = \text{NetSetOrderAmt}_{j,j+3} - \text{NetSetCancelAmt}_{j,j+3} - \text{NetSetMatchAmt}_{j,j+3} - \text{NetMatchAmt}_{j,j+3}$$

四项各自除以同期总成交金额，即得 4 个高频细分因子。

## 3. 实证指标与图表核验

### 3.1 LOB 衍生指标对买卖成交概率的 IC 与回归精度（表 4 & 表 5，2021.06~2021.08）

| 标的 | 时段 | `SheetDiff` IC (T) | `OrderDiff` IC (T) | `MatchDiff` IC (T) | `CancelDiff` IC (T) | $R^2$ | 准确率 | F-score |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 京东方 A | 9:30-10:00 | -0.381 (-33.15) | 0.228 (26.06) | -0.026 (-2.30) | -0.013 (-2.07) | 0.068 | 64.0% | 67.7% |
| 京东方 A | 10:00-10:30 | -0.437 (-33.78) | 0.235 (31.24) | -0.008 (-0.73) | -0.020 (-3.11) | 0.137 | 66.1% | 70.7% |
| 中国平安 | 9:30-10:00 | -0.124 (-18.48) | 0.048 (10.08) | -0.123 (-14.74) | -0.021 (-4.34) | 0.020 | 55.5% | 59.2% |
| 中国平安 | 10:00-10:30 | -0.164 (-27.55) | 0.058 (13.86) | -0.092 (-11.21) | -0.016 (-4.00) | 0.031 | 56.7% | 60.4% |
| 证券 ETF | 9:30-10:00 | -0.291 (-35.52) | 0.116 (21.22) | -0.023 (-2.21) | 0.056 (10.59) | 0.049 | 63.1% | 69.2% |
| 证券 ETF | 10:00-10:30 | -0.300 (-39.36) | 0.113 (26.96) | -0.005 (-0.62) | 0.054 (12.23) | 0.050 | 63.2% | 70.6% |
| 创业板 50ETF | 9:30-10:00 | -0.113 (-16.93) | 0.055 (11.52) | -0.050 (-7.69) | 0.012 (2.31) | -0.027 | 54.5% | 62.0% |
| 创业板 50ETF | 10:00-10:30 | -0.137 (-21.15) | 0.052 (12.42) | -0.024 (-5.12) | 0.001 (0.38) | -0.038 | 54.8% | 63.7% |

### 3.2 改进 TWAP 相对简单市价/限价 TWAP 成本节省（表 6，2021.06~2021.08）
- **京东方 A（全面占优）**：1000 万 / 9:30-10:00 买相对市价 +1.6bp（胜率 87.32%）、相对限价 +0.8bp（71.83%）；1 亿 / 10:00-10:30 买相对市价 +0.8bp、相对限价 **+1.4bp（胜率 91.55%）**、卖相对限价 **+1.3bp（90.14%）**。
- **证券 ETF（几乎全面占优）**：200 万 / 9:30-10:00 买相对市价 +0.6bp、相对限价 +0.4bp（卖相对限价 -0.2bp）；2000 万 / 10:00-10:30 买相对限价 +0.8bp（78.87%）。
- **中国平安与创业板 50ETF（效果偏弱）**：如平安 1 亿 / 10:00-10:30 相对市价买/卖均 -1.1bp（仅相对限价买 +0.2bp）；主因分钟内切市价单的成本增加超过了分钟末强制成交减少节省的成本。

### 3.3 买入意愿四因子分解实证（表 7–10，深交所 2016.01~2021.09）

| 因子 | IC | IC-IR | IC 胜率 | 多空月均 | 多头月均 | 空头月均 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 开盘后净挂单占比 | 0.014 | 1.728 | 69.8% | 0.50% | 0.38% | -0.12% |
| 开盘后净撤单占比 | 0.009 | 1.392 | 66.7% | 0.32% | 0.54% | 0.23% |
| 开盘后净成交占比 | -0.022 | -2.452 | 19.0% | 1.37%* | 0.49% | -0.33% |
| 开盘后被动净买入占比 | -0.027 | -2.942 | 19.0% | 1.38%* | 0.59% | -0.34% |
| **复合因子（正交+IC 加权）** | **0.034** | **4.023** | **90.5%** | **1.31%** | **0.79%** | **-0.51%** |
| 开盘后买入意愿占比（LOB） | 0.034 | 4.006 | 88.9% | 1.25% | 0.79% | -0.46% |
| 开盘后买入意愿占比（快照） | 0.034 | 3.988 | 88.9% | 1.19% | 0.75% | -0.44% |

- **相关性矩阵（表 9）**：`净撤单占比` 与 `被动净买入占比` 高达 **0.873**；`净挂单占比` 与 `净成交占比` 相关 **0.415**；`净撤单` 与 `净挂单` 0.279。
- **原表数值异常标注（`*`）**：表 8 中 `净成交占比` 多空 1.37% ≠ 0.49% - (-0.33%) = 0.82%，`被动净买入占比` 多空 1.38% ≠ 0.59% - (-0.34%) = 0.93%（原文表格疑似未同步更新或口径不一致，引用时需留意）。

## 4. 跨资产与商品/股指/国债期货及 HFT 迁移评估

### 4.1 A 股低频/中频（`Ashare_LFT`）
- **直接价值（`native`）**：（1）在回测执行模拟中构建 0.5s 延迟的队列级撮合评估滑点与容量；（2）将“买入意愿”拆解为 4 项 LOB 子特征后，已确认线性正交 IC 加权边际收益有限（4.006→4.023），正确路径是直接将多档 LOB 静态+动态张量输入深度学习模型（对应本系列后续七十七/七十九篇）。

### 4.2 商品期货 / 股指期货 / 国债期货（`Futures`）
- **可用 500ms 五档快照近似替代 L3（`approx_500ms`）**：
  - `SheetDiff`（一档深度失衡）可在 500ms 快照上**零损精确计算**！
  - `MatchDiff`（一档买卖成交相对强弱）与 `NetMatchAmt` 可通过 500ms 相邻帧 `cum_volume`/`cum_turnover` 增量与买一/卖一价对比（Tick Rule / Quote Rule）高精度近似。
  - `OrderDiff` 与 `CancelDiff` 可用相邻快照盘口净挂单变化（Cont-Kukanov-Stoikov OFI）近似净（挂单-撤单）差，但**无法严格剥离同价位同时发生的挂单与撤单**。
- **依赖逐笔委托无法直接复现（`blocked_l3`）**：精确的买一/卖一排队位置撮合（MBO 队列 FIFO 优先级追踪）、完整订单撤单量 `CancelVol`、及涨跌停间全档位挂单深度重构在期货 500ms 五档快照上无法复现。

### 4.3 高频做市/执行（`hft_maker`）
- **直接对接状态变量与执行策略**：
  - `SheetDiff`（IC 高达 -0.437！）与 `OrderDiff`（IC +0.235）是极佳的**挂单成交概率实时门控特征**，直接嵌入 `hft_maker` 的 Maker/Taker 切换器与挂撤单决策；
  - 实证给出关键警示：**分标的个性化标定不可或缺**——对最小报价单位相对较粗、盘口厚实的高流动性品种（类似京东方 A、证券 ETF）改进效果极佳（降本 0.3~1.4bp）；而对跳价大、盘口薄、单笔波动大的标的，盲目切 Taker 会导致成本反噬，必须引入**预期滑点代价约束**而非单纯最大化成交率。

## 5. 衍生因子/模型卡片清单

已写入 `raw_sources/github/staging/wave_g8_a.jsonl`（共 9 张卡片）：

1. `KB_pdf_htsec_hf75_lob_recon_01_SHEET_DIFF_L1`：买一/卖一订单簿相对强弱 `SheetDiff`（dir -1 vs 买限价成交概率，京东方 A IC -0.437）
2. `KB_pdf_htsec_hf75_lob_recon_02_ORDER_DIFF_L1`：买一/卖一挂单相对强弱 `OrderDiff`（dir +1，京东方 A IC 0.235）
3. `KB_pdf_htsec_hf75_lob_recon_03_MATCH_DIFF_L1`：买一/卖一成交相对强弱 `MatchDiff`（dir -1，中国平安 IC -0.123）
4. `KB_pdf_htsec_hf75_lob_recon_04_CANCEL_DIFF_L1`：买一/卖一撤单相对强弱 `CancelDiff`（dir 0，符号随标的异质：证券 ETF +0.056，平安 -0.021）
5. `KB_pdf_htsec_hf75_lob_recon_05_OPEN30_NET_SET_ORDER_RATIO`：开盘后净挂单占比（dir +1，IC 0.014）
6. `KB_pdf_htsec_hf75_lob_recon_06_OPEN30_NET_SET_CANCEL_RATIO`：开盘后净撤单占比（dir +1，IC 0.009）
7. `KB_pdf_htsec_hf75_lob_recon_07_OPEN30_NET_SET_MATCH_RATIO`：开盘后净成交占比（dir -1，IC -0.022）
8. `KB_pdf_htsec_hf75_lob_recon_08_OPEN30_PASSIVE_NET_BUY_RATIO`：开盘后被动净买入占比（dir -1，IC -0.027）
9. `KB_pdf_htsec_hf75_lob_recon_09_OPEN30_BID_INTENTION_ORTH_COMP`：开盘后买入意愿四因子正交 IC 加权复合（dir +1，IC 0.034，ICIR 4.023）
