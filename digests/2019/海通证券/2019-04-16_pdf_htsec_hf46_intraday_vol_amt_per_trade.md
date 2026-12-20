---
schema_version: '2.0'
doc_id: pdf_htsec_hf46_intraday_vol
title: 选股因子系列研究（四十六）——日内分时成交中的玄机
source_type: broker_pdf
institution: 海通证券
institution_type: sellside_broker
source_channel: Quant-Report
series: 选股因子系列研究（四十六）
authors:
- 冯佳睿
- 姚石
report_date: '2019-04-16'
year: '2019'
publish_date: '2019-04-16'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- futures_commodity
- futures_index
- futures_treasury
migration_matrix:
  cn_equity: native
  futures_commodity: approx_500ms
  futures_index: approx_500ms
  futures_treasury: approx_500ms
  etf_lof: direct
  convertible_bond: adapt_needed
  options: unassessed
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- index_enhancement
economic_l1:
- order_flow_positioning
- reversal_mean_reversion
- liquidity_microstructure
economic_l2:
- order_size_flow
- short_term_reversal
- smart_money_cutting
input_freq: intraday_1m
holding_horizon: medium_swing
data_tiers:
- price_intraday_1m
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- '3709178'
source_url: https://github.com/QuantNi/Quant-Report
digest_rel_path: digests/2019/海通证券/2019-04-16_pdf_htsec_hf46_intraday_vol_amt_per_trade.md
abstract: 引入 1 分钟级“成交笔数”（TrdNum）构建两类日内分时成交选股因子：平均单笔成交金额类（平均单笔成交金额、流入/流出占比及流入流出之比）与基于每分钟平均单笔成交金额排序筛选前 N% K 线的大单资金流向类（大单资金净流入率、大单驱动涨幅）。在 2010.01–2019.03 全 A 回测中，平均单笔流出金额占比（正交后 IC/rIC 均值 3.2%/3.2%、IC-IR 4.13、rIC-IR 3.82、月度多空 1.09%、FM 月均溢价 0.31%、t=11.97）与大单驱动涨幅 N=30%（正交后 IC/rIC -3.18%/-3.14%、ICIR -3.65、rICIR -3.56、月度多空 -1.08%、FM -0.30%、t=-10.93）表现突出且均呈显著反转特征。将二者加入 9 因子基准模型后，rank IC 由 13.21% 提至 13.64%，rank IC-IR 由 4.08 提至 4.26，多头 Top100 年化收益由 33.10% 提至 34.93%。
---

# 选股因子系列研究（四十六）——日内分时成交中的玄机

## 1. 元数据与来源说明

- **报告标题**：选股因子系列研究（四十六）——日内分时成交中的玄机
- **作者**：冯佳睿（S0850512080006）、姚石（S0850517120002）
- **发布机构**：海通证券研究所（金融工程研究团队）
- **发布日期**：2019-04-16
- **外部报告编号**：`3709178`
- **原始来源**：[Quant-Report GitHub](https://github.com/QuantNi/Quant-Report) / 本地归档 `20190416-选股因子系列研究（四十六）：日内分时成交中的玄机-海通证券.pdf`（共 21 页）
- **前置相关报告**：《高频量价因子在股票与期货中的表现》
- **核验方式**：全文 `pdftotext -layout` 提取，并对第 6 页（平均单笔成交金额类公式）、第 12 页（大单资金流向类公式）、第 15–16 页（表 9–11 及图 31–34）通过 PDF 页面图像逐项核验。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 回测参数与数据预处理（第 1 节，第 6 页）

- **回测区间**：`2010.01–2019.03`
- **样本空间**：剔除 ST、停牌、涨跌停、上市不满 6 个月、距退市不足 1 个月的股票
- **成交价格**：次日开盘后半小时 VWAP；**交易成本**：双边千分之三（`0.3%`）
- **数据清洗**：剔除集合竞价期间的成交信息；若某交易日价格不波动时间超过 `25%`，则剔除该交易日
- **正交口径**：横截面回归剔除行业、市值、非线性市值、反转、换手、特异度、流动性、估值、盈利、成长等因子
- **滚动窗口**：所有因子均取**过去 20 日**日度指标均值作为当期因子值

### 2.2 平均单笔成交金额类因子（第 2.1 节，第 6 页）

对每个交易日提取股票 $i$ 的 1 分钟频率收益率序列 $r_{ij}$、成交金额序列 $Amt_{ij}$ 与成交笔数序列 $TrdNum_{ij}$（共 $N$ 根分钟 K 线）：

$$\text{AmtPerTrd}_{i} = \frac{\sum_{j=1}^{N} Amt_{ij}}{\sum_{j=1}^{N} TrdNum_{ij}}$$

$$\text{AmtPerTrd\_inFlow}_{i} = \frac{\sum_{j=1}^{N} Amt_{ij} \cdot I_{r_{ij}>0}}{\sum_{j=1}^{N} TrdNum_{ij} \cdot I_{r_{ij}>0}}, \qquad \text{AmtPerTrd\_outFlow}_{i} = \frac{\sum_{j=1}^{N} Amt_{ij} \cdot I_{r_{ij}<0}}{\sum_{j=1}^{N} TrdNum_{ij} \cdot I_{r_{ij}<0}}$$

因单笔成交金额与市值强正相关，报告进一步按当日全天平均单笔成交金额标准化：

$$\text{ApT\_inFlow\_ratio}_{i} = \frac{\text{AmtPerTrd\_inFlow}_{i}}{\text{AmtPerTrd}_{i}}, \qquad \text{ApT\_outFlow\_ratio}_{i} = \frac{\text{AmtPerTrd\_outFlow}_{i}}{\text{AmtPerTrd}_{i}}$$

$$\text{ApT\_netInFlow\_ratio}_{i} = \frac{\text{ApT\_inFlow\_ratio}_{i}}{\text{ApT\_outFlow\_ratio}_{i}}$$

> 经济机制与盘口案例（第 2.6 节，图 1–2、图 21–22）：大单集中放量出现显著**反转特征**，一方面反映短时急跌/急涨的风险补偿（与高频偏度逻辑一致），另一方面报告以 2019-01-31 股票 A/B 逐笔与十档挂单为例发现大单主动成交前数分钟对手盘挂单总量提前大幅跳升（如股票 A 十档委卖从 11 万股跳升至 30 万股以上），疑似主力提前潜伏“对倒”诱多/诱空。

### 2.3 大单资金流向类因子（第 3.1 节，第 12 页）

按每分钟平均单笔成交金额 $AmtPerTrd_{ij} = Amt_{ij} / TrdNum_{ij}$ 从高到低排序，取前 $N$（`N=10%、20%、30%`）的分钟 K 线序号集合记为 $IdxSet$（动态相对阈值，区别于 Wind 静态 100 万元超大单标准）：

$$\text{Amt\_netInFlow\_bigOrder}_{i} = \sum_{j=1}^{N} Amt_{ij} \cdot I_{\{r_{ij}>0,\, j \in IdxSet\}} - \sum_{j=1}^{N} Amt_{ij} \cdot I_{\{r_{ij}<0,\, j \in IdxSet\}}$$

$$\text{Amt\_netInFlow\_bigOrder\_ratio}_{i} = \frac{\text{Amt\_netInFlow\_bigOrder}_{i}}{\sum_{j=1}^{N} Amt_{ij}}$$

$$\text{Mom\_bigOrder}_{i} = \prod_{j=1}^{N} \left(1 + r_{ij} \cdot I_{\{j \in IdxSet\}}\right)$$

> 注：原文第 12 页 `Mom_bigOrder` 写作 `prod(1 + r_{ij} * I_{j \in IdxSet})`（未减 1；减 1 为常数平移，不改变截面排序与回归结果）。

### 2.4 实证结果汇总（2010.01–2019.03）

**表 A：平均单笔成交金额类因子（第 2.2–2.5 节正文与表 2–3）**

| 因子 | 正交状态 | IC 均值 | IC-IR | rank IC | rank IC-IR | 多空月均收益差 | 正/负向占比 | FM 溢价（t 值） |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 平均单笔成交金额 `AmtPerTrd` | 原始 | -1.6% | 未报告 | 未报告 | 未报告 | 0.29% | 未报告 | 未报告 |
| 平均单笔成交金额 `AmtPerTrd` | 正交 | 2.7% | 1.25 | 3.8% | 1.75 | 1.08% | 66% / 71% | 未报告 |
| 平均单笔流出金额占比 `ApT_outFlow_ratio` | 原始 | 5.8% | 2.76 | 7.4% | 3.08 | 1.65% | 79% / 80% | 未报告 |
| 平均单笔流出金额占比 `ApT_outFlow_ratio` | 正交 | **3.2%** | **4.13** | **3.2%** | **3.82** | **1.09%** | 90% / 87% | **0.31% (11.97)** |
| 平均单笔流入金额占比 `ApT_inFlow_ratio` | 正交 | -2.1% | -2.43 | -1.5% | -1.70 | 0.86%* | 78% / 65% (负) | 未报告 |
| 平均单笔流入流出之比 `ApT_netInFlow_ratio` | 原始 | 未报告 | 未报告 | -3.1% | -2.51 | -1.17% | 78% (负) | 未报告 |
| 平均单笔流入流出之比 `ApT_netInFlow_ratio` | 正交 | 未报告 | 未报告 | -2.4% | -2.98 | -1.05% | 81% (负) | 未报告 |

> \* 原文第 10 页正文写“因子 IC 和 rank IC 均值分别为 -2.1% 和 -1.5%……多空组合月均收益差为 0.86%”，符号约定与其余负 IC 因子不同（可能为低组减高组口径）。表 2 双重分组中，`ApT_outFlow_ratio` 控制 9 个常见因子后首尾月均收益差为 `1.02%–1.37%`（t 值 `4.18–8.21`）。

**表 B：大单资金流向类因子参数敏感性（表 8 原始 / 表 9 正交，表 4–7 FM）**

| 因子（参数） | 原始 IC / ICIR | 原始 rIC / rICIR | 原始多空月均 | 正交 IC / ICIR | 正交 rIC / rICIR | 正交多空月均 | FM 溢价（t 值） |
|---|---:|---:|---:|---:|---:|---:|---:|
| 大单资金净流入率（N=10%） | -4.15% / -3.33 | -4.06% / -2.94 | -1.31% | -2.81% / -3.42 | -2.25% / -2.70 | -0.99% | 未报告 |
| 大单资金净流入率（N=20%） | -5.04% / -2.88 | -5.59% / -2.77 | -1.31%† | -2.61% / -3.05 | -2.19% / -2.39 | -0.97% | -0.26% (-8.98) |
| 大单资金净流入率（N=30%） | -4.99% / -2.25 | -5.78% / -2.27 | -1.52% | -1.95% / -2.19 | -1.59% / -1.63 | -0.73% | 未报告 |
| 大单驱动涨幅（N=10%） | -5.46% / -3.40 | -5.88% / -3.67 | -1.85% | -3.35% / -3.73 | -2.96% / -3.47 | -1.22% | 未报告 |
| 大单驱动涨幅（N=20%） | -6.68% / -3.81 | -7.59% / -4.45 | -2.04% | -3.61% / -4.17 | -3.41% / -3.97 | -1.19% | 未报告 |
| 大单驱动涨幅（N=30%） | -6.98% / -3.43 | -8.22% / -4.12 | -2.23% | **-3.18% / -3.65** | **-3.14% / -3.56** | **-1.08%** | **-0.30% (-10.93)** |

> † **原文印刷差异**：第 12 页正文报告大单资金净流入率（N=20%）原始多空月均收益差为 `-1.56%`，而第 14 页表 8 印刷为 `-1.31%`（与 N=10% 行完全一致，疑为表 8 排印笔误）。双重分组（表 4/表 6）中 `N=20%` 净流入率首尾差 `-0.82% ~ -1.13%`（t 值 `-5.39 ~ -6.21`），`N=30%` 驱动涨幅首尾差 `-1.16% ~ -1.66%`（t 值 `-6.39 ~ -9.68`）。

**增量贡献（表 10 联合回归 & 表 11 多因子模型，过去 24 个月 IC 加权）**
- 联合 Fama-Macbeth 回归（表 10 方程 4）：同时放入三者后，**大单资金净流入率不再显著**（系数 `0.03%`, `t=0.58`），而**平均单笔流出金额占比**（`0.22%`, `t=4.17`）与**大单驱动涨幅（N=30%）**（`-0.21%`, `t=-6.27`）仍高度显著。
- 多因子合成提升（表 11）：基准 9 因子 `IC 10.51% / IR 3.59 / rank IC 13.21% / rank IC-IR 4.08 / Top100 年化 33.10% (IR 1.01)`；加入二者（改进模型 3）后提升至 `IC 11.05% / IR 3.82 / 胜率 88.37% / rank IC 13.64% / rank IC-IR 4.26 / 胜率 90.70% / Top100 年化 34.93% (IR 1.07)`。

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：原生适配（`native`）。仅需带 `TrdNum`（成交笔数）的 1 分钟 K 线即可每日批量计算，20 日滚动均值换手率适中，且与市值/估值/反转/换手等常规因子正交后仍具高 t 值（`t=4.17 / -6.27`）。实盘需注意：因子呈**反转**特性（大单急拉后次月跑输），在成长抱团/趋势突破行情中可能面临阶段性回撤；同时应保留“剔除价格不波动 >25% 的交易日”和剔除集合竞价的清洗规则。
- **商品期货 / 股指期货 / 国债期货（`Futures` 三档可用性评估）**：
  - **可直接用于分钟/日频 CTA**：**否（缺字段）**——标准期货 1 分钟 OHLCV 不含真实成交笔数 `TrdNum`，无法直接计算 `AmtPerTrd`；仅若改用分钟成交额/持仓变化率排序（退化版“放量分钟驱动涨幅”），可作为替代特征。
  - **可用 500ms 五档快照近似替代 L3**：**是（`approx_500ms`）**——国内四大期货交易所 500ms 快照含累计 `Turnover` 与 `Volume`，但不含真实逐笔成交笔数。实操中可将每分钟内 `ΔVolume > 0` 的活跃快照条数（`N_active_ticks`）或 `ΔTurnover` 切片均值作为 `AmtPerTrd` 的代理变量，计算代理版 `ApT_outFlow_ratio` 与 `Mom_bigOrder`，用于股指/黑色系/贵金属等高流动性品种的日内反转过滤或日频截面多空。需警惕低流动性合约 500ms 切片稀疏导致的噪声放大。
  - **依赖逐笔委托无法直接复现**：原始定义本身不依赖逐笔委托 ID（仅需分钟级成交额+成交笔数），但精确还原单笔委托规模（如正文表 1 所示）则依赖逐笔成交序号，期货市场无法获取。
- **高频做市/执行（`hft_maker`）**：报告第 2.6 节揭示了极具价值的微结构状态信息——**大单扫货前数分钟盘口十档挂单总量往往已显著异常跳升**。做市端可将“滚动窗口单笔成交均值跳升 + 对手盘挂单厚度先验膨胀”组合作为**逆向选择 / 毒流（toxic flow）预警指标**：当出现放量急涨且买一/卖一挂单异常堆积时，提前拉宽报价或偏置库存（inventory skew），避免在疑似诱多/对倒行情中被动成交。执行端（VWAP/TWAP 拆单）应避免在 `AmtPerTrd` 异常偏高的分钟扎堆下单以防触发市场反转或跟随散户情绪追高。
- **可直接落地的候选因子/信号表达式清单**：
  1. `APT_OUTFLOW_RATIO_20D` = `mean((sum(amt * (ret < 0)) / sum(trd_num * (ret < 0))) / (sum(amt) / sum(trd_num)), 20)`（方向 `+1`）
  2. `MOM_BIG_ORDER_TOP30_20D` = `mean(prod(1 + ret * is_top_pct(amt / trd_num, 0.30)), 20)`（方向 `-1`）
  3. `BIG_NET_INFLOW_TOP20_20D` = `mean((sum(amt * (ret > 0) * top20_apt) - sum(amt * (ret < 0) * top20_apt)) / sum(amt), 20)`（方向 `-1`）
  4. `APT_NET_INFLOW_RATIO_20D` = `mean((sum(amt * (ret > 0)) / sum(trd_num * (ret > 0))) / (sum(amt * (ret < 0)) / sum(trd_num * (ret < 0))), 20)`（方向 `-1`）
