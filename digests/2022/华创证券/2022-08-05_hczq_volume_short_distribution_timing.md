---
schema_version: '2.0'
doc_id: gh_qp_hczq_vol_dist_timing02
title: 特征分布建模择时系列之二：物极必反，巧妙做空，特征成交量，模型终完备
source_type: broker_pdf
institution: 华创证券
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: 特征分布建模择时系列
authors:
- 王小川
report_date: '2022-08-05'
year: '2022'
publish_date: '2022-08-05'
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
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- technical_morphology
- crowding_sentiment_timing
economic_l1:
- liquidity_microstructure
- reversal_mean_reversion
economic_l2:
- turnover_amihud_illiq
- extreme_return_reversal
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- time_series_signal
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/Hugo2046/QuantsPlaybook/tree/master/C-%E6%8B%A9%E6%97%B6%E7%B1%BB/%E7%89%B9%E5%BE%81%E5%88%86%E5%B8%83%E5%BB%BA%E6%A8%A1%E6%8B%A9%E6%97%B6%E7%B3%BB%E5%88%97%E4%B9%8B%E4%BA%8C
digest_rel_path: digests/2022/华创证券/2022-08-05_hczq_volume_short_distribution_timing.md
abstract: 华创证券延续特征分布建模方法剖析量能指标 VolRatio = AMA5/AMA100 对万得全 A 未来 5 日收益的期望分布，发现显著的右偏 V 型（√ 型）四区域结构：放量上涨区（>1.15 做多）、高位震荡区（[1, 1.15] 缓冲）、缩量下跌区（[1.15^-α, 1) 做空）与极致地量反弹区（<1.15^-α 做多）。选用非极值参数 threshold=1.15、α=3（下阈值约 0.6575）、单边万三/双边万六成本，万得全 A 年化 28.19%、最大回撤 40.54%、夏普 1.018、胜率 55.1%、盈亏比 1.5；沪深 300 年化 30.93%、夏普 1.104、回撤 40.52%。审计发现 PDF 未显式定义 AMA 且未报告精确回测起止日；QuantsPlaybook 以 HMA 替代 AMA 复现后，参数敏感性呈单调递减且 2020-2022 样本外明显失效，同时存在佣金含印花税（14bp vs 6bp）、重复 close+target 下单、trade_long 语义反转及指标格式化 bug。
---

# 特征分布建模择时系列之二：物极必反，巧妙做空，特征成交量，模型终完备

## 1. 元数据与来源说明

| 字段 | 内容 |
| --- | --- |
| 报告标题 | 特征分布建模择时系列之二：物极必反，巧妙做空，特征成交量，模型终完备 |
| 机构 / 类型 | 华创证券研究所 / 金融工程专题报告（注：文件名标签误作“宏观研究”，PDF 页眉及正文均属**金融工程组**） |
| 署名作者 | 王小川（S0360517100001） |
| 报告日期 | `2022-08-05` |
| 库内重叠核验 | `kb.sqlite` 无重叠记录（`external_report_ids: []`） |
| 核验源文件路径 | `track_b/QuantsPlaybook/C-择时类/特征分布建模择时系列之二/20220805_华创证券_宏观研究_特征分布建模择时系列之二：物极必反，巧妙做空，特征成交量，模型终完备.pdf`（15 页） |
| 同目录代码审计 | `特征分布建模择时系列之二.ipynb`、`scr/calc_func.py`、`scr/bt_func.py`、`data/data.csv`、`data/sw_level1.csv` |

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 量能指标与四区域特征分布

1. **量能比值指标**：
   $$\text{VolRatio}_t = \frac{\operatorname{AMA}_5(\text{Volume})_t}{\operatorname{AMA}_{100}(\text{Volume})_t}$$
   > 前期《成交量的奥秘：另类价量共振指标的择时》（V1）中还乘以价能项 $\text{BMA}_t / \text{BMA}_{t-3}$；本文认为价能项量纲微弱，直接聚焦量能比值。**重要缺漏：本报告 PDF 未写出 `AMA` 的具体数学定义与窗口参数 $L$**（仅提及“低滞后的一类均线”）。
2. **右偏 V 型（√ 型）期望收益分布（PDF p. 7 图 2）**：对万得全 A 指数绘制 `VolRatio` 与**未来 5 个交易日收益**的期望分布，划分为四个区域：
   - **放量上涨区（$\text{VolRatio}_t > \theta$）**：供不应求、动量强劲 $\Rightarrow$ **做多**（$\theta = 1.15$）；
   - **高位震荡区（$1 \le \text{VolRatio}_t \le \theta$）**：放量后余波脉冲、跟进乏力、性价比较低 $\Rightarrow$ 缓冲维持（无新开仓信号）；
   - **缩量下跌区（$\theta^{-\alpha} \le \text{VolRatio}_t < 1$）**：买盘稀少、负期望收益 $\Rightarrow$ **做空**；
   - **极致地量反弹区（$\text{VolRatio}_t < \theta^{-\alpha}$）**：筹码抛售殆尽、波动冰点、物极必反 $\Rightarrow$ **做多**。

### 2.2 参数设计与交易规则
为避免直接拍脑袋设定下阈值（如 `0.65`），采用与上阈值幂次耦合的极端参数 $\alpha$：
- $\theta = 1.15$（沿用 V1 阈值）
- $\alpha = 3.0 \implies$ 地量下阈值 $\theta^{-\alpha} = 1.15^{-3} \approx \mathbf{0.6575}$
  > PDF 明确说明：虽然极端参数遍历中 $\alpha=2.3$（年化 `14.93%` / 夏普 `0.636`）最高，但为防过拟合特意选取非极值的正常整数参数 $\alpha=3.0$（缩量+地量腿年化 `7.27%` / 夏普 `0.294`）。
- 交易成本假设：单边万三 / 双边万六（`0.06%`）。（PDF **未报告**确切的回测起始/结束日期，但由“总交易次数 / 年均交易次数”反推万得全 A 跨度约 `632/36 ≈ 17.5 年`，即约 2005–2022。）

### 2.3 报告实证结果核验

#### 缩量下跌+地量反弹腿极端参数遍历（万得全 A，PDF 图表 3 节选）
| $\alpha$ | 下阈值 $1.15^{-\alpha}$ | 年化收益(%) | 最大回撤(%) | 年均交易次数 | 夏普 | 胜率 | 盈亏比 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1.5 | 0.8109 | 4.89 | 58.80 | 37.1 | 0.182 | 52.60% | 1.14 |
| 2.0 | 0.7561 | 7.48 | 42.84 | 33.5 | 0.303 | 52.30% | 1.25 |
| **2.3（峰值）** | 0.7250 | **14.93** | 41.23 | 29.5 | **0.636** | **54.30%** | **1.43** |
| **3.0（采用）** | 0.6575 | 7.27 | 50.70 | 24.4 | 0.294 | 52.20% | 1.31 |
| 3.5 | 0.6132 | 5.18 | 51.98 | 21.3 | 0.195 | 52.00% | 1.23 |

#### 完整四区域特征成交量模型跨宽基表现（$\theta=1.15, \alpha=3$，PDF 图表 7 & 9）
| 指数 | 年化收益(%) | 最大回撤(%) | 总交易次数 | 年均交易次数 | 夏普 | 胜率 | 盈亏比 | 月胜率 | 周胜率 | 多/空平均周期 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **万得全 A** | **28.19** | 40.54 | 632 | 36.0 | **1.018** | 55.10% | 1.50 | 59.45% | 56.96% | 未报告 |
| 上证综指 | 25.79 | **32.83** | 646 | 36.8 | 1.019 | **56.20%** | 1.43 | **62.21%** | 56.09% | 5.4 / 5.7 日 |
| 上证 380 | 30.13 | 39.89 | 584 | 35.3 | 1.031 | 55.30% | 1.40 | 60.49% | **56.18%** | 5.9 / 5.7 日 |
| **沪深 300** | **30.93** | 40.52 | 693 | 41.8 | **1.104** | 54.50% | 1.52 | 60.49% | 55.03% | 5.0 / 4.8 日 |
| 中证 1000 | 25.84 | 42.70 | 582 | 35.1 | 0.847 | 52.40% | **1.58** | 60.49% | 55.38% | 5.3 / 5.9 日 |
| 中证 500 | 23.04 | 45.56 | 595 | 35.9 | 0.785 | 53.80% | 1.31 | 60.00% | 55.03% | 5.6 / 5.6 日 |
| 中证 800 | 25.81 | 46.92 | 628 | 37.9 | 0.949 | 55.10% | 1.42 | 59.02% | 54.75% | 5.1 / 5.5 日 |
| 深证成指 | 21.90 | 38.95 | 612 | 34.9 | 0.789 | 52.90% | 1.48 | 53.00% | 54.62% | 5.2 / 6.0 日 |
| **深证 100R** | **32.44** | 37.93 | 752 | 42.9 | **1.105** | 54.00% | 1.57 | 57.60% | 54.73% | 4.7 / 4.9 日 |
| 深证综指 | 24.92 | 38.86 | 609 | 34.8 | 0.896 | 53.00% | 1.51 | 59.91% | 54.40% | 5.2 / 6.1 日 |

> **关键风险提示**：尽管年化极高，**几乎所有指数的最大回撤仍高达 `32.8%~46.9%`（且集中在 2007 上半年牛市反手做空阶段）**，显示该短期量能指标在强趋势牛市缩量休整期极易被轧空。

### 2.4 QuantsPlaybook 源码逐行审计（发现严重 OOS 失效与实现缺陷）

1. **【严重样本外失效】`特征分布建模择时系列之二.ipynb` Cell 17 & 26–28**：
   - 因 PDF 未给出 `AMA` 定义，代码改用 **`HMA(volume, fast) / HMA(volume, slow)`** 替代；
   - 在样本内（2004–2019）用 `skopt.gp_minimize` 寻参严重过拟合（Wind 全 A 选到边界 `a=3.5, fast=5, slow=78`；CSI 300 竟选到 `fast=146, slow=290`！）；
   - **参数遍历与 PDF 完全相反**：固定 `(5, 100)` 时随 `a` 从 `1.5→3.5` **单调递减**（而非 PDF 在 `2.3` 达到峰值）；
   - **Cell 27 作者直言样本外 `2020-01-01 ~ 2022-07-31` “样本外拉跨....”**。
2. **【逻辑/命名/订单缺陷】`scr/bt_func.py`**：
   - 行 42 默认 `slow_window=45`（非 PDF 的 `100`）；
   - 行 66：`self.trade_long = not self.params.trade_long`（语义反转，`trade_long=False` 反而代表**开启做空**）；
   - 行 84–96：反手时在同一根 bar 同时调用 `self.close()` 和 `self.order_target_percent(±0.95)`，存在重复下单风险；
   - 行 67–76：高位震荡区 `[1, 1.15]` 在 `next()` 中**保持上一持仓不变**（等价于迟滞带）；
   - 行 249–250：`StockCommission(commission=0.0002, stamp_duty=0.001)` 加滑点单边 `1bp`，**双边总成本达 `16bp`（vs PDF `6bp`）**，对年均 36~42 次交易形成显著额外拖累；
   - 行 303 & 374：夏普/索提诺/Calmar 被错误格式化为 `{:.2%}`，`calc_profit_coss` 实为总盈亏比而非均值盈亏比。
3. **【PDF 拼写】**：正文将 `threshold` 多次误写为 `threadold`，并缺失 `AMA` 公式与样本起止日披露。

---

## 3. 多资产迁移与落地评估

### A 股低频/中频（`Ashare_LFT`）
- **定位**：将成交量单调趋势因子升维为**四区域非对称量能状态机**，核心增量贡献在于**极致地量反弹信号（`VolRatio < θ^(-α)`）**与**放量做多**的结合。
- **落地注意**：报告回撤普遍达 `33%~47%`（2007 牛市缩量被轧空），且 QuantsPlaybook 用 HMA 复现的 2020–2022 样本外失效。**切忌直接裸用做空腿**，实盘建议：① 先对照还原 V1 原文低滞后均线（如 AMA/LLT/KAMA）并按滚动窗口自适应更新分位阈值（替代静态 `1.15`）；② 在 A 股中仅用放量+地量多头，或外加趋势保护过滤（如牛市大均线之上屏蔽缩量做空）。

### 商品期货 / 股指期货 / 国债期货（`Futures`）
- **可直接用于分钟/日频 CTA**：**是（结构契合，但需重估阈值）**。股指与商品期货均具有完整 OHLCV 与低成本双向交易能力（约 0.2~0.5bp，远低于报告双边 6bp），平均持仓 5~6 日属典型短波段 CTA。不过**静态 `θ=1.15` 与 `α=3.0` 不能硬套所有商品**，必须先在各品种（如黑色、油脂、贵金属、股指 IF/IC/IM）的滚动样本内绘制 5 日期望收益特征分布，检验是否同样呈现 √ 型（尤其注意期货换月前后成交量跳变须用加权连续主力合约或持仓量归一化！）。国债期货建议结合持仓量变化替代单一成交量（`adapt_needed`）。
- **可用 500ms 五档快照近似替代 L3**：不需要 L3，日频或 30m/60m bar 成交量即可计算。
- **依赖逐笔委托无法直接复现**：无此依赖。

### 高频做市/执行（`hft_maker`）
- **状态变量映射**：不直接做毫秒级 α，但“放量启动 / 高位震荡 / 缩量阴跌 / 地量冰点”四象限量能比可映射至日内相对成交量（RVOL）状态机：地量冰点期流动性枯竭、冲击成本高但反转弹性大，适合保守小单挂盘；放量突破期警惕单边动量冲击，主动调宽报价价差。
- **延迟/撤单/库存控制**：日频换手约 36 次/年（平均持仓 5 日），迁移至日内高频时必须引入迟滞带 `[1.0, θ]` 抑制边界反复穿越导致的撤单与手续费损耗。

### 可直接落地的候选因子/信号表达式清单
1. `KB_gh_qp_hczq_vol_dist_timing02_01_VOL_ENERGY_RATIO`：量能特征比值指标 `AMA(volume,5)/AMA(volume,100)`（代码用 HMA 替代）。
2. `KB_gh_qp_hczq_vol_dist_timing02_02_FOUR_ZONE_VOL_TIMING`：右偏 √ 型四区域成交量多空择时策略（$\theta=1.15, \alpha=3$）。
3. `KB_gh_qp_hczq_vol_dist_timing02_03_LOW_VOL_REVERSAL_TAIL`：极致地量尾端反转做多信号（`VolRatio < θ^(-α)`）。
