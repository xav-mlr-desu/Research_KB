---
schema_version: '2.0'
doc_id: pdf_htsc_sentiment_timing_2021
title: A 股择时之情绪面指标测试
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券研究所
series: 华泰金工量化择时系列
authors:
- 林晓明
- 李聪
- 韩晳
- 王佳星
report_date: '2021-02-04'
year: '2021'
publish_date: '2021-02-04'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
- futures_index
- options_equity
applicable_assets:
- equity
- futures_index
- options_equity
- futures_commodity
- etf_lof
migration_matrix:
  cn_equity: native
  futures_commodity: adapt_needed
  futures_index: native
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: native
research_domain: timing_regime
strategy_tracks:
- crowding_sentiment_timing
- index_futures_basis_arb
- options_iv_skew_arb
economic_l1:
- behavioral_crowding
- valuation_carry_term
- order_flow_positioning
economic_l2:
- crowding_bubble_risk
- futures_roll_basis_carry
- margin_lending_flow
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
- holdings_flow_inst
- futures_oi_term_seats
- options_iv_greeks
reproducibility: ready_formula
methodology:
- time_series_signal
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- '4583076'
source_url: local://raw_sources/github/track_b/huatai-finengi-report/【华泰金工】A股择时之情绪面指标测试.pdf
digest_rel_path: digests/2021/华泰证券/2021-02-04_htsc_sentiment_timing_21ind.md
abstract: 华泰量化择时专题（林晓明/李聪/韩晳/王佳星，2021-02-04）构建覆盖“量价数据类”（全市场换手率/成交量 + 个股/行业涨跌/涨跌停/1M–3Y 新高新低成交额占比差，13 个）与“后市预期类”（两融 4 项 + IC/IF 当月年化基差率 + 50ETF 期权持仓量/成交量 PCR，8 个）共 21 个情绪面指标，在统一预处理+多策略择时+PBO 过拟合检验框架下与“上证指数自身最优择时”逐一对比（以增量夏普为唯一试金石）。核心实证发现：(1) 跨期衍生品与杠杆预期类领先择时最强：IC00 年化基差率 Aberration（2016.09–2020.12）年化 9.61%/波 4.97%/夏普 1.93/MDD 仅 2.60%/PBO 10.0%（同期上证自身最优夏普 0.54、买入持有 0.16）；IF00 基差率夏普 1.56/MDD 7.30%/PBO 20.0%；50ETF 持仓量 PCR YOY（2016.07–2020.12）年化 13.75%/夏普 1.09/PBO 21.4%（成交量 PCR 倒数夏普 0.84）；融资买入额一阶差分 Aberration 夏普 1.08/MDD 9.43%（胜上证 0.85，但 PBO 55.7% 偏高；融资余额与融券类均因失效或逻辑矛盾被淘汰）；(2) 量价类以同步“温度计”为主：全市场换手/成交量相对上证自身夏普提升不足 0.1；细分广度中仅个股涨跌成交额占比差（240d CMO，2005–2020 年化 18.11%/SR 1.12 vs 上证 0.93）与行业 1M 新高新低成交额占比差（180d DMA，2010–2020 年化 11.35%/SR 0.77/PBO 4.29% vs 上证 0.45）具备温和增量。【三项审计捕获】(1) 图表 17 将 IC 与 IF 年化基差率的 Wind 代码完全写反且错印为 000300.SH / 000500.SH；(2) 图表 37 IC00 净值图横轴错标为 2011–2015（实为 2016.09–2020.12）；(3) 文中采用简单随机打乱计算 PBO 忽略时序路径依赖，且“多策略网格优中选优”本身存在轻微事后选择偏差。
---

# A 股择时之情绪面指标测试

## 1. 二维 21 情绪指标体系与“最优对最优”增量评估协议
- **维度一：量价数据类（13 个）** — 刻画当下参与意愿（同步“温度计”）：
  - 交易热度（2 个）：万得全 A 换手率、成交量；
  - 个股广度（6 个）：全 A `上涨-下跌`、`涨停-跌停`、`创 1M/6M/12M/36M 新高-新低` 成交额占比差；
  - 行业广度（5 个）：中信一级行业 `上涨-下跌` 与 `创 1M/6M/12M/36M 新高-新低` 成交额占比差。
- **维度二：后市预期类（8 个）** — 跨期衍生品与杠杆资金隐含观点（先行择时器）：
  - 两融（4 个）：融资余额、融券余额、融资买入额、融券卖出额；
  - 股指期货（2 个）：`IC00` 与 `IF00` 当月合约年化基差率；
  - 股票期权（2 个）：上证 `50ETF` 期权持仓量 PCR（`oiratio`）与成交量 PCR 倒数（`1/volumeratio`）。
- **基准严苛度**：每个指标均须战胜**完全相同区间内基于上证指数自身价格构造的最优择时策略**，并同步考察过拟合概率 `PBO` 与经济学逻辑自洽性。

## 2. 核心择时实证对比表（多头择时上证指数，不含做空）

| 指标类别 | 指标名称 | 最优策略配置 | 回测区间 | 年化收益 | 年化波动 | 夏普比率 | 最大回撤 | PBO | 同区间上证自身最优 SR / B&H SR | 实证评级 |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---|
| **期货预期** | **`IC00` 年化基差率** | `raw_ma1_Aberration` | `2016.09–2020.12` | **`9.61%`** | **`4.97%`** | **`1.93`** | **`2.60%`** | **`10.00%`** | `0.54` / `0.16` | **强先行短线择时（冠军）** |
| **期货预期** | **`IF00` 年化基差率** | `raw_ma1_Aberration` | `2016.09–2020.12` | **`9.11%`** | `5.83%` | **`1.56`** | **`7.30%`** | **`20.00%`** | `0.54` / `0.16` | **强先行短线择时** |
| **期权预期** | **`50ETF` 持仓量 PCR** | `raw_ma20_YOY` | `2016.07–2020.12` | **`13.75%`** | `12.62%` | **`1.09`** | `14.30%` | **`21.43%`** | `0.62` / `0.20` | **有效择时**（逻辑待深挖） |
| **期权预期** | **`50ETF` 成交量 PCR 倒数** | `diff_ma60_连续涨跌天数` | `2016.07–2020.12` | `8.36%` | `9.95%` | **`0.84`** | `13.27%` | `31.43%` | `0.62` / `0.20` | **有效择时**（逻辑清晰） |
| **两融预期** | **融资买入额** | `diff_ma1_Aberration` | `2011.08–2020.12` | `7.02%` | `6.47%` | **`1.08`** | **`9.43%`** | `55.71%` | `0.85` / `0.15` | 温和有效（PBO 偏高） |
| 两融预期 | 融资余额 / 融券卖出额 | `分位数反转` / `Aberration` | `2011/2014–2020.12` | `2.48%` / `16.04%` | `15.65%` / `10.05%` | `0.16` / `1.60` | `38.28%` / `8.20%` | `70.0%` / `61.4%` | `0.85` / `1.04` | **淘汰**（失效 / 政策扭曲高 PBO） |
| **个股广度** | **上涨下跌成交额占比差** | `raw_ma240_CMO` | `2005.04–2020.12` | **`18.11%`** | `16.10%` | **`1.12`** | `23.15%` | `27.14%` | `0.93` / `0.29` | 优质“温度计”+温和择时 |
| **行业广度** | **1M 新高新低成交额占比差** | `raw_ma180_DMA` | `2010.04–2020.12` | **`11.35%`** | `14.68%` | **`0.77`** | `30.86%` | **`4.29%`** | `0.45` / `0.04` | 低过拟合情绪广度 |
| 交易热度 | 成交量 / 换手率 | `diff_ma60_Aberration` | `2001.06–2020.12` | `10.38%` / `9.97%` | `12.04%` / `12.16%` | `0.86` / `0.82` | `31.76%` / `32.43%` | `14.3%` / `38.6%` | `0.80` / `0.10` | 仅同步观测（增量 `<0.1`） |

## 3. 重大审计捕获
1. **【图表 17 代码张冠李戴】**：汇总表把 `IC 年化基差率` 标成 `000300.SH`（沪深 300！），把 `IF 年化基差率` 标成 `000500.SH`（根本不是中证 500 代码 `000905.SH`，且 IF 与 IC 完全写反！）。
2. **【图表 37 坐标轴严重错标】**：`IC00 Aberration` 净值曲线图横轴日期竟印为 `2011年8月–2015年8月`，而 IC 合约 2015-04-16 才上市且表 38 统计区间明明为 `2016-09-07 至 2020-12-31`（系直接套用旧图 X 轴未改）。
3. **【PBO 路径依赖简化 + 网格择优偏差】**：作者在风险提示中诚实承认，PBO 计算对时序做了简单随机打乱，破坏了择时信号的持仓自相关结构；且每个指标从多种预处理×多策略网格中取“样本内最优”，实际交易前须做严格滚动 OOS 参数验证（尤其是 `IC00/IF00` 仅覆盖 4.3 年短样本且空仓时间极长）。

## 4. 跨资产 / 期货 / 期权迁移评估
- **股指期货 & 股票期权（`native`）**：**“跨期衍生品基差率突破（`Aberration` 捕捉期现贴水急剧收敛/升水放大）+ 期权 `PCR` 动量”** 对 `IF/IH/IC/IM` 短波段多头择时及 Beta 仓位管理具备极强低回撤特性（`IC00` MDD 仅 `2.60%`、年均交易 ~20 次）；且在**商品期货（`adapt_needed`）**上可构造同类指标——**主力基差率 / 近远月跨期价差突破 + 商品期权持仓/成交量 PCR**，作为跨期情绪先行过滤器叠加在趋势 CTA 之上。
