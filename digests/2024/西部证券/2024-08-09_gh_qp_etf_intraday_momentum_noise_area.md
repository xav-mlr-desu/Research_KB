---
schema_version: '2.0'
doc_id: gh_qp_etf_intraday_momentum
title: 另类 ETF 交易策略：日内动量（指数化配置系列研究 1）
source_type: broker_pdf
institution: 西部证券
institution_type: sellside_broker
source_channel: github_quantsplaybook
series: 指数化配置系列研究（1）
authors:
- 冯佳睿
- 陈曼莲
report_date: '2024-08-09'
year: '2024'
publish_date: '2024-08-09'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- etf_lof
applicable_assets:
- etf_lof
- futures_index
- futures_commodity
- futures_treasury
- equity
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: native
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- etf_rotation_t0
- cta_trend_momentum
- technical_morphology
economic_l1:
- momentum_trend
- volatility_higher_moments
economic_l2:
- breakout_technical
- ts_momentum
- range_amplitude
- realized_vol_idiosyncratic
input_freq: intraday_1m
holding_horizon: intraday
data_tiers:
- price_intraday_1m
- etf_iopv_pcf_fund_nav
reproducibility: ready_formula
methodology:
- closed_form_formula
- time_series_signal
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2024/西部证券/2024-08-09_gh_qp_etf_intraday_momentum_noise_area.md
abstract: 西部证券借鉴 Zarattini et al. (2024) 粘性供需失衡理论，以过去 14 日同时刻开盘至当前位移均值叠加隔夜跳空构造动态噪声区域 NoiseArea，在 10:29/11:29/13:59 三整点判断突破并结合 VWAP/同向边界止损与目标波动率（2%、上限 4 倍）杠杆缩放，形成日内动量策略。2013–2024 中证 500 指数初始策略年化 26.8%、夏普 2.11；叠加 VWAP 止损（改进1）夏普升至 2.63、回撤由 11.5% 降至 5.5%；叠加波动率杠杆（改进2）年化 42.3%、夏普 2.98、Calmar 4.63。在 50% 底仓 ETF 上增强年化达 2.7%（50ETF）/4.2%（300ETF）/7.7%（500ETF）/11.9%（1000ETF，IR 2.50）。在股指期货 IH/IF/IC/IM 上（含高平今费率）年化仅 5.3%–14.4%、夏普 0.27–0.81。同时审计了复现代码 SignalMaker.py 的严重前视 Bug 与 strategy.py 多处工程错误。
---

# 另类 ETF 交易策略：日内动量（指数化配置系列研究 1）

## 1. 元数据与来源说明

- **报告标题**：另类 ETF 交易策略：日内动量——指数化配置系列研究（1）
- **作者与执业编号**：冯佳睿（S0800524040008）、陈曼莲
- **机构与类型**：西部证券（`sellside_broker`）
- **发布日期**：`2024-08-09`
- **源代码仓与路径**：[QuantsPlaybook](https://github.com/hugo2046/QuantsPlaybook) → `C-择时类/另类ETF交易策略：日内动量/`
- **核验依据**：
  - 原始研报 PDF：`参考/20240809-西部证券-指数化配置系列研究（1）：另类ETF交易策略，日内动量.pdf`（28 页，已通过 `page_image` 逐页核对公式第 5–6 页、表 1/3/5/7–9/19/23–26/31）
  - 复现代码：`src/SignalMaker.py`、`src/strategy.py`、`src/bt_template.py` 及 `etf_mom_strategy.ipynb`（53 cells，实盘 1 分钟 parquet 数据，回测四只宽基 ETF：`510050.SH`, `510300.SH`, `510500.SH`, `159845.SZ`）
- **学术来源**：Zarattini C., Aziz A., Barbon A. (2024) *Beat the Market: An Effective Intraday Momentum Strategy for S&P500 ETF (SPY)*.

## 2. 核心逻辑、精确公式与实现口径

### 2.1 动态噪声区域（NoiseArea，PDF 第 5–6 页）

受处置效应、注意力有限与交易摩擦导致的粘性供需失衡（sticky demand/supply imbalances）影响，市场在突破常规日内波动范围后会延续趋势。对交易日 $t$ 的任意分钟时点 `hh:mm`：

1. **过去 14 日同时刻开盘位移绝对值及其均值**（**严格取 $i=1,\dots,14$，不含当日 $t$**）：
   $$\mathrm{move}_{t-i,\,9:30\sim hh:mm} = \left|\frac{\mathrm{close}_{t-i,\,hh:mm}}{\mathrm{open}_{t-i,\,9:30}} - 1\right|, \qquad \sigma_{t,\,hh:mm} = \frac{1}{14}\sum_{i=1}^{14} \mathrm{move}_{t-i,\,9:30\sim hh:mm}$$

2. **融入隔夜跳空缺口的上下边界**：
   $$\mathrm{UpperBound}_{t,\,hh:mm} = \max\big(\mathrm{open}_{t,\,9:30},\,\mathrm{close}_{t-1,\,15:00}\big)\cdot\big(1 + \sigma_{t,\,hh:mm}\big)$$
   $$\mathrm{LowerBound}_{t,\,hh:mm} = \min\big(\mathrm{open}_{t,\,9:30},\,\mathrm{close}_{t-1,\,15:00}\big)\cdot\big(1 - \sigma_{t,\,hh:mm}\big)$$

### 2.2 交易规则与三代演进

- **初始策略（`NoiseRangeStrategy`）**：仅在 **3 个整点时点（`10:29`、`11:29`、`13:59`）**判断 1m 收盘价是否突破上下边界，若突破则以**下一分钟开盘价**开多/开空（反手平仓）；平仓监控每分钟实时执行（多头跌破下界、空头突破上界立即平仓，否则尾盘 `15:00` 收盘平仓，绝不过夜）。
- **改进策略 1（`NoiseRangeVWAPStrategy`：同向边界 + VWAP 严格止损）**：
  $$\mathrm{StopLoss}^{\text{long}}_{t,\,hh:mm} = \max\!\big(\mathrm{UpperBound}_{t,\,hh:mm},\,\mathrm{VWAP}_{t,\,hh:mm}\big)$$
  $$\mathrm{StopLoss}^{\text{short}}_{t,\,hh:mm} = \min\!\big(\mathrm{LowerBound}_{t,\,hh:mm},\,\mathrm{VWAP}_{t,\,hh:mm}\big)$$
  呈典型“低胜率、高盈亏比”截断亏损特征（中证 500 指数夏普 2.11→2.63，最大回撤腰斩）。
- **改进策略 2（目标波动率动态杠杆）**：
  $$\mathrm{lev}_t = \min\!\left(\mathrm{lev}_{\max},\,\frac{\sigma_{\text{target}}}{\sigma_{\text{index},t}}\right)$$
  参数设定：目标日波动率 $\sigma_{\text{target}} = 2\%$，杠杆上限 $\mathrm{lev}_{\max} = 4$，$\sigma_{\text{index},t}$ 为指数过去 14 日波动率（中证 500 实测平均杠杆 `1.87` 倍）。
- **A 股 ETF 无融券落地方案（`50%` 底仓增强，PDF 第 3.3 节）**：初始持有 50% ETF 底仓；发出做多信号则动用剩余 50% 现金买入至 100%，发出做空信号则卖出已有 50% 底仓至 0%，尾盘/止损恢复至 50% 底仓。因 A 股 T+1 限制，**每日仅执行首个信号**，单边交易成本设为万一。

### 2.3 原研报核验实证绩效（PDF 表 1/3/5/7–9/19/23–26/31）

#### （1）四大宽基指数日内动量（成本单边万一，`2013.01.25–2024.07.31`，中证1000 自 `2014.11.07`）

| 标的 | 策略版本 | 累计收益 | 年化收益 | 年化波动 | 夏普比率 | Calmar | 最大回撤 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 上证50 | 初始 / 改进1 / 改进2 | 96.3 / 131.5 / 266.2% | 6.3 / 7.9 / 12.4% | 11.0 / 7.9 / 13.0% | 0.43 / 0.80 / 0.84 | 0.25 / 0.71 / 0.41 | -24.7 / -11.1 / -30.3% |
| 沪深300 | 初始 / 改进1 / 改进2 | 197.3 / 249.0 / 630.3% | 10.3 / 11.9 / 19.6% | 10.5 / 7.8 / 12.7% | 0.84 / 1.34 / 1.43 | 0.52 / 1.37 / 0.80 | -20.0 / -8.7 / -24.4% |
| 中证500 | 初始 / 改进1 / 改进2 | 1291.6 / 987.0 / **4921.2%** | 26.8 / 24.0 / **42.3%** | 12.0 / 8.6 / 13.7% | 2.11 / 2.63 / **2.98** | 2.32 / 4.38 / **4.63** | -11.5 / **-5.5** / -9.1% |
| 中证1000 | 初始 / 改进1 / 改进2 | 1567.0 / 1225.8 / **4690.0%** | 34.9 / 31.7 / **50.9%** | 12.5 / 9.3 / 14.0% | 2.66 / 3.24 / **3.53** | 3.06 / 4.86 / **7.29** | -11.4 / **-6.5** / -7.0% |

#### （2）50% 底仓 ETF 增强效果（PDF 表 19，单边万一，`2013.01.25–2024.07.31`）

| ETF 标的 | 增强策略年化 | 50%持有年化 | **年化超额** | 跟踪误差 | **超额 IR** | **超额 Calmar** | 超额最大回撤 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 上证 50ETF | 5.5% | 2.7% | **+2.7%** | 3.6% | 0.33 | 0.54 | -5.0% |
| 沪深 300ETF | 7.2% | 2.9% | **+4.2%** | 3.8% | 0.72 | 0.82 | -5.1% |
| 中证 500ETF | 11.2% | 3.3% | **+7.7%** | 4.4% | 1.42 | 1.24 | -6.2% |
| 中证 1000ETF | 10.4% | -1.4% | **+11.9%** | 4.2% | **2.50** | **4.26** | **-2.8%** |

> 注：原文第 1 页摘要将“沪深 300 ETF”误印作“沪深 500 ETF”，表 19 核验无误。

#### （3）股指期货实测（PDF 表 23–26 & 31，单边万 1.5：开仓万 0.23 + 平今万 2.3）

| 品种（区间） | 改进2 年化 | 改进2 波动 | 改进2 夏普 | 改进2 回撤 | 改进1/2 胜率 | 改进2 盈亏比 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| IH（`2015.01–2024.07`） | 5.3% | 14.1% | 0.27 | -23.7% | 32.1% | 2.85 |
| IF（`2013.01–2024.07`） | 6.9% | 14.3% | 0.38 | -36.2% | 32.3% | 2.84 |
| IC（`2015.01–2024.07`） | 10.9% | 15.5% | 0.61 | -23.7% | 35.5% | 2.55 |
| IM（`2022.07–2024.07`） | 14.4% | 16.0% | 0.81 | -10.3% | 34.1% | 2.83 |

- **显著逊色于现货 ETF 的四大原因（PDF 第 22–23 页）**：① 期现分钟级波动结构存在差异；② 股指期货对新信息反应通常**领先于现货**，用现货指数信号指导期货存在滞后；③ 期货长期处于**贴水状态**，压缩多头收益空间；④ **平今仓手续费高达万 2.3**，直接侵蚀带杠杆改进策略 2 约 **9%–10%/年** 的收益！

### 2.4 QuantsPlaybook 复现结果与严重代码 Bug 审计

复现 Notebook 使用指数生成信号、在 4 只 ETF 上直接回测（但允许裸做空！），所得 `NoiseRangeStrategy` / `NoiseRangeVWAPStrategy` / `BasePositionStrategt` 年化与夏普如下：`510300.SH` 为 `17.09% (SR 1.21)` / `11.93% (SR 1.20)` / `8.48% (SR 0.70)`；`510500.SH` 为 `28.45% (SR 1.57)` / `23.28% (SR 1.81)` / `14.59% (SR 0.99)`；`510050.SH` 为 `16.55% (SR 1.22)` / `7.71% (SR 0.83)` / `6.90% (SR 0.58)`；`159845.SZ` 为 `16.68% (SR 1.32)` / `15.12% (SR 1.74)` / `3.60% (SR 0.36)`。**代码审计发现 6 处严重缺陷**：

1. **严重前视偏差（`src/SignalMaker.py` 第 95 行 `calculate_sigma`）**：`ser.rolling(window=window).mean()` **未做 `.shift(1)`**，把**当日 `t` 自身的涨跌幅**包含进了当日噪声边界 $\sigma$！必须改为 `.shift(1).rolling(window).mean()`。
2. **底仓再平衡用错价格（`src/strategy.py` 第 367 行）**：`BaseStrategy.rebalance` 用 `getpositionbyname(symbol).price`（历史持仓成本均价！）而非当日收盘价 `close[0]` 计算持仓市值。
3. **类名拼写与逻辑缺失（`src/strategy.py` 第 581 行）**：`BasePositionStrategt` 将 `handle_stop_loss` 覆写为空 `pass`，完全丢掉了 PDF 第 3.3 节所要求的 VWAP 止损（改进策略 1）。
4. **费用口径错误（`src/bt_template.py` 第 10 行）**：A 股 ETF **免征印花税**，但 `COMMISSION` 错误设置 `stamp_duty=0.0001` 且把 `commission` 设为 `0.00015`；同时 `update_params` 原地修改全局字典造成跨回测污染。
5. **多标的并发 Bug（`src/strategy.py`）**：`self.order` 单变量在多标的中相互取消；`BasePositionStopLossStrategy` 卖单漏传 `data=symbol`；`Portfolio.update_position` 对首次建仓赋未用属性 `_amount`/`_price`，且同日多次买入覆盖 `_today_amount`。
6. **无融券成本裸做空**：Notebook 中 `NoiseRangeStrategy` 与 `NoiseRangeVWAPStrategy` 对 ETF 直接裸卖空（无券息与融券不可得约束），导致回测收益虚高。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)
- **适用评级**：`native`（ETF 核心底仓增强） / `adapt_needed`（个股）。**强烈建议先修复 `SignalMaker.py` 的 `.shift(1)` 前视 Bug 后重跑核验。** 在宽基 ETF（尤其是中证 500/1000 等高波动弹性品种）上，50% 底仓 T+0 增强是规避 A 股融券高成本的实用落地形态（实盘可配合跨市场申赎或指数期货日内对冲）；个股层面需谨慎，因涨跌停板与冲击成本较高。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)
- **可直接用于分钟/日频 CTA (`direct`)**：
  - **股指期货（IH/IF/IC/IM）实盘关键结论**：直接复制现货信号+高频平今在股指期货上表现平平（夏普 0.27–0.81），**两大可执行的降本改进方案**：① **用“隔夜锁仓/次日平昨”规避平今仓万 2.3 重税**（平昨仅万 0.23，费率骤降 90%！若需控制隔夜风险，可用远月/次月对冲或收盘前锁仓、次日开盘双平）；② **直接使用股指期货自身分钟行情（而非滞后现货指数）生成噪声边界**，或结合期现基差过滤逆势突破。
  - **商品期货（强烈推荐迁移）**：多数商品主力合约**平今仓费率极低或免费**（且波动率与趋势粘性均高于 IH/IF，类似高弹性的中证 500/1000！），`NoiseArea + VWAP 止损 + 目标波动率杠杆` 可**零障碍直接移植至螺纹、热卷、铁矿、沪铜、黄金、原油、PTA、豆粕、玻璃等高流动性商品日内 CTA**！迁移要点：① 明确区分**白盘时段与夜盘时段**各自独立的 `open` 与 14 日 `move` 曲线（绝不可把 21:00 夜盘与 09:00 白盘混算）；② 高频整点检查节点随交易时长调整为 30m/60m；③ 可叠加**ADX/效率系数 ER 或日频趋势方向过滤**提升 32%–35% 的基础胜率。
  - **国债期货（`adapt_needed`）**：TS/TF/T/TL 日内波动率极低、手续费相对波动占比高，且多受宏观数据/央行公开市场操作脉冲驱动，需将回看窗口延长至 20–30 日并大幅降低换手频率。
- **可用 500ms 五档快照近似替代 L3**：不需要 L3 数据；在商品/股指期货日内突破瞬间，可用 500ms 五档快照计算的**盘口失衡（OFI / Bid-Ask Depth）与主动成交流**作为“真突破 vs 假突破”二次过滤器，大幅削减在噪声边界附近反复扫损的亏损交易（策略天然仅 32%–35% 胜率，过滤掉 20% 假突破即显著抬升夏普）。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市/执行 (`hft_maker`)
- **状态变量映射**：`NoiseArea` 实质是**分时段（time-of-day seasonalized）的相对开盘价波动率锥（Intraday Volatility Cone）**，精准刻画了 U 型波动率日内季节性。
- **延迟/撤单/库存控制**：做市商在开盘至尾盘不同时段动态评估价格是否位于 `[LowerBound, UpperBound]` 内——处于噪声区内时价格偏均值回归，可收窄价差、提高双边挂单填充率；一旦 1m/整点放量突破边界并站稳 VWAP 之外，进入“粘性单边失衡态”，应立即**向突破方向撤销逆向报价、扩大库存偏斜并转为顺势追单/减少做空承接**。

### 3.4 可直接落地的候选因子/信号表达式清单
1. `NOISE_AREA_BOUNDS: UB = max(open_0930, prev_close)* (1 + ts_mean_tod(|close/open_0930 - 1|.shift(1), 14)); LB = min(open_0930, prev_close)*(1 - sigma_tod)`（方向 `0`，修正 `.shift(1)` 后无前视）
2. `INTRADAY_BREAKOUT_HOURLY = where(time in [10:29, 11:29, 13:59], where(close > UB, 1, where(close < LB, -1, 0)), hold)`（方向 `+1`，基础整点突破信号）
3. `VWAP_STOP_BOUND: long_exit = (close <= max(UB, intraday_vwap)); short_exit = (close >= min(LB, intraday_vwap))`（方向 `+1`，改进策略 1 截断亏损）
4. `VOL_TARGET_LEVERAGE = min(4.0, 0.02 / ts_std(ret_1d, 14).shift(1))`（方向 `0`，动态目标日波动率杠杆）
5. `BASE50_ETF_T0 = 0.5 + 0.5 * first_daily_signal(INTRADAY_BREAKOUT_HOURLY, VWAP_STOP_BOUND)`（方向 `+1`，免融券 A 股 ETF T+0 增强）
