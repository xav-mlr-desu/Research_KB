---
schema_version: '2.0'
doc_id: gh_qp_hczq_vol_price_resonance_timing
title: 成交量的奥秘：另类价量共振指标的择时
source_type: broker_pdf
institution: 华创证券
institution_type: sellside_broker
source_channel: github_quantsplaybook
series: 金融工程专题报告
authors:
- 陈杰
- 王小川
report_date: '2019-02-21'
year: '2019'
publish_date: '2019-02-21'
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
- convertible_bond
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
- cta_trend_momentum
- technical_morphology
economic_l1:
- momentum_trend
- liquidity_microstructure
economic_l2:
- ts_momentum
- turnover_amihud_illiq
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- closed_form_formula
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- '3657034'
source_url: https://github.com/hugo2046/QuantsPlaybook/tree/master/C-%E6%8B%A9%E6%97%B6%E7%B1%BB/%E6%88%90%E4%BA%A4%E9%87%8F%E7%9A%84%E5%A5%A5%E7%A7%98_%E5%8F%A6%E7%B1%BB%E4%BB%B7%E9%87%8F%E5%85%B1%E6%8C%AF%E6%8C%87%E6%A0%87%E7%9A%84%E6%8B%A9%E6%97%B6
digest_rel_path: digests/2019/华创证券/2019-02-22_hczq_volume_price_resonance_timing.md
abstract: 华创证券另类价量共振短周期择时报告（PDF 首页实核日期为 2019-02-21，文件名误标 2019-02-22；与库内 rpt_3657034 为同一报告）。构建“价能 × 量能”乘积指标：价能 = BMA_t/BMA_{t-3}（L=50），量能 = AMA_5/AMA_100，并引入 MA5/MA90 多空市场划分双阈值（多头 1.125、空头 1.275）。2004-01-02 至 2019-01-25 回测 18 个宽基指数平均年化 14.61%、夏普 0.861、回撤 18.96%，中信一级行业牛熊分界（≥16 行业看多）做多万得全 A 年化 17.65%、夏普 1.184。审计发现 PDF 刻意隐去 AMA/BMA 公式，QuantsPlaybook 代码以 Hull 均线（HMA）替代；另查出 performance.py 夏普/IR 未年化、tear.py 基准列名大小写不匹配与胜率公式缺陷。
---

# 成交量的奥秘：另类价量共振指标的择时

## 1. 元数据与来源说明

- **报告标题**：成交量的奥秘：另类价量共振指标的择时
- **发布机构 / 类型**：华创证券研究所（`sellside_broker`）
- **作者**：陈杰（S0360517110002）、王小川（S0360517100001）
- **报告日期**：**2019-02-21**（PDF 第 1 页明确核验；源文件名与目标归档文件名中的 `2019-02-22` 为次日收录日期误差）
- **库内重叠**：对应 `kb.sqlite` 中既有条目 **`rpt_3657034`**（`2019-02-21`，华创证券，`tier2_structured_mined`），已写入 `external_report_ids: ["3657034"]`
- **本地源路径**：`raw_sources/github/track_b/QuantsPlaybook/C-择时类/成交量的奥秘_另类价量共振指标的择时/`
  - PDF：`参考/2019-02-22_华创证券_金融工程_成交量的奥秘：另类价量共振指标的择时.pdf`（20 页）
  - 配套代码：`另类价量共振指标择时.ipynb`、`app.py`、`README.md`、`scr/{create_signal,bt_strategy,backtest_engine,performance,tear,timeseries,utils,load_excel_data,plotly_chart,vectorbt_style_plotting}.py`
- **核验方式**：`pdftotext` 全文提取 + 全部核心 `.py` 与 Notebook 逐行审计。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 成交量指标对比与价量共振构建（PDF 第 4–13 页）

PDF 首先检验传统成交量择时指标（以 5 日上穿 20 日均线做多，否则平仓），进而引入灵敏度更高的“新型移动平均线 `AMA`”（5 日上穿 100 日做多）。在此基础上定义**价量共振指标**：

$$\text{PriceMom}_t = \frac{\text{BMA}_t(L)}{\text{BMA}_{t-N}(L)}, \qquad \text{VolMom}_t = \frac{\text{AMA}_5(V_t)}{\text{AMA}_{\text{Long}}(V_t)}$$

$$\text{VPR}_t = \text{PriceMom}_t \times \text{VolMom}_t$$

> **关键披露缺失**：PDF 全文**未给出 `AMA` 与 `BMA` 的数学定义公式**。QuantsPlaybook 配套代码（`scr/create_signal.py`、`scr/bt_strategy.py`）使用 **Hull Moving Average（HMA）** 作为代理复现：
> $$\text{HMA}(x, w) = \text{WMA}\!\left(2\cdot\text{WMA}(x, \lfloor w/2\rfloor) - \text{WMA}(x, w),\ \lfloor\sqrt{w}\rfloor\right)$$
> 其中 `HMA(volume, 5)` 的 $\lfloor\sqrt{5}\rfloor = 2$，`HMA(close, 50)` 的 $\lfloor\sqrt{50}\rfloor = 7$。

### 2.2 完整交易规则与参数

1. **普通价量共振择时系统（PDF 二(一)，第 9、11 页）**：
   - 参数：$L=50$，`AMA_Long = 100`，$N=3$，$\text{Threshold} = 1.15$；
   - 规则：$\text{VPR}_t > 1.15$ 做多，否则空仓（纯多单向）。
2. **市场划分双阈值择时系统（PDF 二(二)，第 13、15 页）**：
   - 市场状态：$\text{SMA}_5(C_t) > \text{SMA}_{90}(C_t)$ 为**多头市场**，否则为**空头市场**；
   - 参数：$L=50$，`AMA_Long = 100`，$N=3$，多头阈值 $\text{Threshold}_1 = 1.125$，空头阈值 $\text{Threshold}_2 = 1.275$（提高空头端门槛以过滤下跌中放量长阴诱发的假抄底信号）；
   - 规则：当前处于多头市场且 $\text{VPR}_t > 1.125$ 做多（否则空仓）；处于空头市场且 $\text{VPR}_t > 1.275$ 做多（否则空仓）。
3. **行业广度牛熊分界系统（PDF p.11, p.13, p.15, p.17）**：
   - 在中信一级行业（29 个行业）上独立运行上述价量共振信号；当**看多行业数量 ≥ 16** 时做多万得全 A，否则空仓。
4. **交易成本假设**：PDF **未报告**交易成本、滑点与成交价口径（平均每年 11.6–12.5 次交易，平均多头持有约 6 个交易日）。QuantsPlaybook `backtest_engine.py` 则按次日开盘成交、仓位 95%、滑点 1bp、佣金 2bp、卖出印花税 10bp 回测。

### 2.3 PDF 实证结果汇总（2004-01-02 至 2019-01-25，零费用）

**各策略 18 个宽基指数平均值对比（PDF p.8, p.11, p.15）**

| 策略 | 年化收益 | 最大回撤 | 夏普比率 | 卡玛比率 | 胜率 | 盈亏比 | 年交易次数 | 多/空头周期(日) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| OBV SMA(5/20)（15 宽基） | 10.99% | 50.49% | 0.469 | 0.226 | 39.41% | 2.312 | 6.94 | 未报告 |
| 成交量 SMA(5/20)（15 宽基） | 9.06% | 45.86% | 0.410 | 0.215 | 48.48% | 1.449 | 11.91 | 未报告 |
| 成交量 AMA(5/100)（图表 5） | 13.98% | 33.73% | 0.666 | 0.422 | 52.18% | 1.594 | 15.10 | 未报告 |
| 普通价量共振（图表 7） | 13.71% | 20.34% | 0.761 | 0.743 | 56.35% | 1.828 | 12.52 | 6.06 / 14.72 |
| **市场划分价量共振（图表 13）** | **14.61%** | **18.96%** | **0.861** | **0.804** | **58.94%** | **1.846** | **11.56** | **5.97 / 16.60** |

**核心指数与行业组合表现（PDF 图表 7、10、12、13、16、18）**

| 标的 | 普通版年化 / 回撤 / 夏普 / 胜率 | 市场划分版年化 / 回撤 / 夏普 / 胜率 |
| --- | --- | --- |
| 沪深 300 | 18.40% / 15.76% / 1.100 / 61.0% | 16.00% / 19.15% / 0.998 / 61.6% |
| 中证 500 | 20.46% / 19.63% / 1.113 / 61.7% | 20.60% / 15.76% / 1.157 / 63.5% |
| 上证综指 | 11.50% / 15.86% / 0.709 / 56.6% | 12.79% / 15.05% / 0.832 / 64.8% |
| 中证 1000 | 18.92% / 17.90% / 1.005 / 57.8% | 16.26% / 22.07% / 0.880 / 53.8% |
| 万得全 A | 18.19% / 14.25% / 1.128 / 57.7% | 19.20% / 14.94% / 1.247 / 69.5% |
| 创业板指 | 1.66% / 31.29% / -0.018 / 44.6% | 8.45% / 20.39% / 0.431 / 52.2% |
| 中信一级等权行业 | 14.91% / 16.14% / 0.980 / 未报告 | 15.56% / 13.66% / 1.090 / 未报告 |
| **牛熊分界行业（万得全 A）** | **18.50% / 15.80% / 1.176 / 65.6%** | **17.65% / 13.63% / 1.184 / 69.0%** |

主要失效模式（PDF 第 17 页）：在持续放量下跌行情（如 2016-02-23 至 2016-02-29）中，量能项过大仍可能顶高乘积突破阈值而发出错误做多信号。

### 2.4 QuantsPlaybook 配套代码逐行审计（发现 6 处问题）

| # | 文件与行号 | 缺陷类型 | 具体描述与影响 |
| --- | --- | --- | --- |
| 1 | `scr/create_signal.py` L20–36, L59–64；`scr/bt_strategy.py` L18–23 | 代理替代 | PDF 未披露 AMA/BMA 公式，代码均用 **HMA** 替代；回测收益与原报告数字不可直接等同，须视为独立策略重新样本外检验。 |
| 2 | `scr/performance.py` L61 | 统计错误 | `information_ratio` 返回 `mean(active_return) / std(active_return)`，**遗漏 $\times \sqrt{252}$ 年化因子**。 |
| 3 | `scr/tear.py` L166–170 | 列名错配/格式错误 | `returns.columns = ["Strategy", "Benchmark"]`，而 `strategy_performance` 默认查找小写 `'benchmark'`，导致 IR/Alpha/Beta/超额收益被静默跳过；同时将全部行按 `"{:.2%}"` 格式化，把夏普/索提诺/卡玛误显示为百分比。 |
| 4 | `scr/tear.py` L122 | 统计错误 | `"胜率(%)"` 列直接填 `round(won / total, 4)`：既未乘 100，分母又混入未平仓笔数 `total`（应为 `closed`）。 |
| 5 | `scr/backtest_engine.py` L43–48, L85, L188 | 异常/口径问题 | ① 若回测全程零成交，`stop()` 访问未初始化的 `self.current_trade` 报 `AttributeError`；② 单笔 `pnl%` 以期末总权益 `brokervalue` 为分母；③ 指数回测误加载 `stamp_duty=0.001`（印花税），且行业 Excel 已改为 31 个申万 2021 一级行业而非 PDF 的 29 个中信行业。 |
| 6 | 信号时序审计 | 无前瞻偏差 | `bt_strategy.py` 与 Notebook Cell 16（`flag_ser.unstack(level=0).shift(1) * benchmark`）均严格执行 $t$ 日收盘信号、$t+1$ 日开盘/收盘收益，**未发现前瞻偏差**。 |

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：
  - 原生适用（`native`）宽基指数、行业 ETF 择时与行业广度择时。实盘需注意两项改进：① 针对“放量长阴误抄底”，建议叠加 `price_mom > 1.0`（强制价能为正，仅允许量价齐升开仓）；② 行业牛熊分界阈值应按申万 31 行业等比例修正为 $\ge 17$（原 16/29 ≈ 55%）。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - **可直接用于分钟/日频 CTA**：股指期货与商品期货主力合约均可直接迁移（`direct`），建议将 `volume` 替换为剔除换月跳变的**指数加权连续成交量**或**成交额**，避免移仓期虚高量能；国债期货（`adapt_needed`）需按波动幅度重新标定 `Threshold1/2`（原 1.125/1.275 偏向高波权益）。短周期（约 6 日持有）在商品突破启动初期具备较高敏捷性，可与中长趋势因子互补。
  - **可用 500ms 五档快照近似替代 L3**：本策略属日线/分钟线级别，可直接用分钟 bar 成交量聚合实现，无需快照或 L3。
  - **依赖逐笔委托无法直接复现**：不适用。
- **高频做市 / 执行（`hft_maker`）**：
  - 不适用（`not_applicable`）。若抽象至微观结构执行层，“价格短期动量 × 相对成交量脉冲”对应成交活跃度突增的动量 regime 过滤（避免在放量突破期间静态双边挂单遭受逆向选择）。
- **可直接落地的候选因子/信号表达式清单**：
  1. `vpr_hma = (hma(close, 50) / shift(hma(close, 50), 3)) * (hma(volume, 5) / hma(volume, 100))`
  2. `vpr_long_signal = where(sma(close, 5) > sma(close, 90), vpr_hma > 1.125, vpr_hma > 1.275)`（建议叠加 `& (hma(close, 50) > shift(hma(close, 50), 3))` 规避放量暴跌假信号）
  3. `ind_vpr_breadth = cs_mean(vpr_long_signal)`（宽基择时版：大于 0.55 做多）
