---
schema_version: '2.0'
doc_id: gh_qp_cvix_options_vol
title: 市场波动风险度量：VIX 与 SKEW 指数构建与应用（含 C-VIX 中国版编制手册对照）
source_type: broker_pdf
institution: 东北证券
institution_type: sellside_broker
source_channel: github_quantsplaybook
series: 金融工程研究报告
authors:
- 王琦
- 孙凯歌
report_date: '2018-07-07'
year: '2018'
publish_date: '2018-07-07'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- options_equity
applicable_assets:
- options_equity
- options_commodity
- equity
- futures_index
- etf_lof
migration_matrix:
  cn_equity: direct
  futures_commodity: adapt_needed
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: native
research_domain: derivatives_arb
strategy_tracks:
- options_vrp_covered
- options_iv_skew_arb
- crowding_sentiment_timing
economic_l1:
- volatility_higher_moments
- behavioral_crowding
economic_l2:
- implied_vol_vrp_skew
- crowding_bubble_risk
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- options_iv_greeks
- price_daily_ohlcv
- rates_macro_indicators
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
- time_series_signal
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook/tree/master/C-%E6%8B%A9%E6%97%B6%E7%B1%BB/C-VIX%E4%B8%AD%E5%9B%BD%E7%89%88VIX%E7%BC%96%E5%88%B6%E6%89%8B%E5%86%8C
digest_rel_path: digests/2018/东北证券/2018-07-07_gh_qp_cvix_options_vol_vix_skew.md
abstract: QuantsPlaybook「C-VIX中国版VIX编制手册」模块严格依据东北证券《市场波动风险度量：VIX 与 SKEW 指数构建与应用》（2018-07-07）复现上证 50ETF 期权无模型隐含波动率指数（VIX）与偏度指数（SKEW），并同步收录浙商证券《C-VIX——中国版 VIX 编制手册》（2020-03-17）及 CBOE 白皮书作对照。实证显示 VIX 复现序列与停更前中国波指 iVX 高度贴合（最大偏离不超过 2.7）；VIX 与上证 50 滞后 1 日/1 周/1 月收益相关性分别为 -4.4%/-8.3%/-30.3%，而 SKEW 偏离度 S'=|SKEW-100| 对日度收益 Granger 因果极显著（lag=1, F=19.389, p<0.001）。基于 VIX 滚动 60 日 (85%, 20%) 分位上下轨的择时策略在沪深 300 录得年化 3.80%、夏普 32.45%、最大回撤 -28.10%（同期基准 -1.99%、回撤 -46.70%）。
---

# 市场波动风险度量：VIX 与 SKEW 指数构建与应用（含 C-VIX 中国版编制手册对照）

## 1. 元数据与来源说明

- **核心算法来源报告**：《市场波动风险度量：VIX 与 SKEW 指数构建与应用》
  - **机构与类型**：东北证券（`sellside_broker`）
  - **作者**：王琦（S0550518060003）、孙凯歌（S0550117100006）
  - **发布日期**：`2018-07-07`
  - **代码内显式引用**：`VIX.ipynb` Cell 1 注明 `本篇算法来源：《20180707_东北证券_金融工程_市场波动风险度量：vix与skew指数构建与应用》`
- **同目录交叉参考报告**：
  - 浙商证券《衍生品系列（一）：C-VIX——中国版 VIX 编制手册》（`2020-03-17`，包赞 S1230518090006 / 王小青，PDF CreationDate `2020-03-17`）——目录名由来
  - 国信证券（`2014-03-31`）GSVX 编制、东海证券（`2019-12-10`）VIX/SKEW 预测、CBOE `VIX_Methodology.pdf` & `vixwhite.pdf`
- **源代码仓与路径**：[QuantsPlaybook](https://github.com/hugo2046/QuantsPlaybook) → `C-择时类/C-VIX中国版VIX编制手册/`
- **核验依据**：`scr/calc_func.py`（核心 VIX/SKEW 计算函数）、`scr/bt_func.py`（分位上下轨回测）、`VIX.ipynb`（2015-02-09 至 2022-05-27 实跑输出）、东北证券 PDF 表 7–9。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 无模型方差互换与 30 日 VIX 编制（`scr/calc_func.py`）

过滤剩余期限 $<7$ 天（`filter_num=7, YEARS=365`）的合约，选取近月（$T_1$）与次近月（$T_2$）两组期权链，并用插值 Shibor 匹配无风险利率 $R_1, R_2$。

1. **远期价格 $F$ 与基准行权价 $K_0$**：在认购/认沽价差绝对值 $|C(K)-P(K)|$ 最小的行权价 $K^*$ 处计算：
   $$F = K^* + e^{RT}\bigl(C(K^*) - P(K^*)\bigr)$$
   取严格小于 $F$ 且 $|C-P|$ 最小的行权价作为 $K_0$；虚值期权中间价 $Q(K_i)$ 在 $K_i < K_0$ 取 Put、$K_i > K_0$ 取 Call、$K_i = K_0$ 取 $(C+P)/2$。
2. **行权价间隔 $\Delta K_i$**：端点取单侧差，内部点取两侧半距：
   $$\Delta K_i = \begin{cases} K_1 - K_0, & i=0 \\ \frac{1}{2}(K_{i+1} - K_{i-1}), & 0<i<n \\ K_n - K_{n-1}, & i=n \end{cases}$$
3. **无模型方差 $\sigma^2$（`calc_sigma`）**：
   $$\sigma^2 = \frac{2}{T}\sum_i \frac{\Delta K_i}{K_i^2} e^{RT} Q(K_i) - \frac{1}{T}\left(\frac{F}{K_0} - 1\right)^2$$
4. **30 天插值年化 VIX（`calc_weight` / `calc_vix`）**：
   $$w = \frac{T_2 - 30/365}{T_2 - T_1}, \qquad \mathrm{VIX} = \sqrt{\left[T_1 \sigma_1^2 w + T_2 \sigma_2^2 (1-w)\right]\cdot\frac{365}{30}}$$
   *实现注记*：`calc_vix` 返回小数口径（如 `0.25` 对应报告 `25` 点），乘以 `100` 即为常规 VIX 点数；另 `_get_sigma` 直接使用收盘价 `close` 并 `dropna()`，未执行 CBOE 连续两个零买价截断规则。

### 2.2 无模型偏度指数 SKEW（`calc_epsilons` / `calc_p_values` / `calc_s` / `calc_skew`）

对近月与次近月分别计算修正项 $\epsilon_1, \epsilon_2, \epsilon_3$ 与风险中性对数收益一至三阶矩 $P_1, P_2, P_3$：

$$\epsilon_1 = -1 - \ln\!\left(\frac{F}{K_0}\right) + \frac{F}{K_0}, \quad \epsilon_2 = 2\ln\!\left(\frac{K_0}{F}\right)\!\left(\frac{F}{K_0}-1\right) + \frac{1}{2}\left[\ln\!\left(\frac{K_0}{F}\right)\right]^2$$

$$\epsilon_3 = 3\left[\ln\!\left(\frac{K_0}{F}\right)\right]^2\!\left(\frac{\ln(K_0/F)}{3} - 1 + \frac{F}{K_0}\right)$$

$$P_1 = -e^{RT}\sum_i \frac{Q(K_i)\Delta K_i}{K_i^2} + \epsilon_1, \quad P_2 = e^{RT}\sum_i \frac{2Q(K_i)\Delta K_i}{K_i^2}\!\left(1 - \ln\frac{K_i}{F}\right) + \epsilon_2$$

$$P_3 = e^{RT}\sum_i \frac{3Q(K_i)\Delta K_i}{K_i^2}\!\left(2\ln\frac{K_i}{F} - \left(\ln\frac{K_i}{F}\right)^2\right) + \epsilon_3$$

$$S = \frac{P_3 - 3P_1 P_2 + 2P_1^3}{(P_2 - P_1^2)^{3/2}}, \qquad \mathrm{SKEW} = 100 - 10\bigl[w S_{\text{near}} + (1-w) S_{\text{next}}\bigr]$$

东北证券实证还构建 SKEW 相对 100 的绝对偏离度指标：$S' = |\mathrm{SKEW} - 100|$。

### 2.3 VIX 滚动分位数上下轨择时规则（`VIX.ipynb` & `scr/bt_func.py`）

- 构造滚动窗口 $W$ 的上轨 $UB_t = \mathrm{Percentile}_{85}(\mathrm{VIX}_{t-W+1:t})$、下轨 $LB_t = \mathrm{Percentile}_{20}(\mathrm{VIX}_{t-W+1:t})$；
- 开仓：$\mathrm{VIX}$ 下穿下轨 $LB$（`CrossOver(lb, signal)`）买入做多；平仓：$\mathrm{VIX}$ 上穿上轨 $UB$（`CrossOver(signal, ub)`）平仓空仓；次日开盘成交、百分比滑点 `0.0001`。
- *文档与代码差异提示*：`VIX.ipynb` Markdown Cell 18 写明「滚动 240 日的 85%/20% 百分位数」，但 Cell 19 与 Cell 21 实际调用参数为 `create_quantile_bound(vix, 60, (85, 20))`（窗口为 **60 日**）。

### 2.4 已核验实证结果

**表 A：东北证券研报核心统计（2015-02-09 ~ 2018-07-02，表 7 & 表 9）**

- **与上证 iVX 贴合度**：2016-11 至 2018-02-14 最大偏离不超过 `2.7`（峰值出现在 `2017-11-28`，主因 50ETF 11 月分红除息影响）。
- **与上证 50 滞后收益相关系数（表 7）**：

| 指标 | 日度收益 | 周度收益 | 月度收益 |
| --- | ---: | ---: | ---: |
| VIX | -4.4% | -8.3% | -30.3% |
| S' = \|SKEW - 100\| | -24.0% | +6.6% | -14.7% |

- **ADF 平稳性与 Granger 因果检验（表 8–9）**：VIX 原始序列非平稳（$p=0.417$），一阶差分平稳（$p<0.001$）；$S'$ 与上证 50 日收益均平稳。$\Delta \mathrm{VIX}$ 对上证 50 收益率滞后 1–5 阶 Granger 检验仅滞后 1 阶边缘显著（$F=2.6197, p=0.1059$）；而 **$S'$ 对上证 50 收益率滞后 1–5 阶全部在 1% 水平极显著**（lag=1: $F=19.389, p<0.001$；lag=5: $F=5.743, p<0.001$）。

**表 B：QuantsPlaybook Notebook 回测（2015-02-09 ~ 2022-05-27，滚动 60 日 85%/20% 分位上下轨，Cell 22–23 & 28–29）**

| 标的 | 年化收益 | 累计收益 | 波动率 | 夏普(原文%口径) | 最大回撤 | 索提诺 | Calmar | 交易次数 / 胜率 / 盈亏比 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 上证 50 策略 | 1.40% | 9.93% | 15.00% | 16.79% (0.17) | -29.23% | 22.85% | 4.78% | 16 / 56.25% / 1.1 |
| 上证 50 基准 | -1.85% | -11.95% | 22.88% | 3.34% (0.03) | -44.70% | 4.54% | -4.14% | — |
| 沪深 300 策略 | 3.80% | 28.94% | 14.96% | 32.45% (0.32) | -28.10% | 43.60% | 13.51% | 16 / 50.00% / 1.5 |
| 沪深 300 基准 | -1.99% | -12.81% | 23.23% | 3.05% (0.03) | -46.70% | 4.06% | -4.26% | — |

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：
  - C-VIX 与 C-SKEW 虽构建于 50ETF/300ETF/500ETF 期权链，但可作为全市场宏观隐含波动率与尾部恐慌状态因子，驱动宽基指数择时、风格切换（高 VIX 防御低波红利 vs 低 VIX 进攻成长）及组合风控降仓。实盘应补充分红除息调整与 300/500/创业板多期限波动率指数矩阵。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：可将完全相同的无模型方差公式迁移至沪深 300/中证 1000 股指期权（IO/MO）及流动性充沛的商品期权（铜、黄金、豆粕、白糖、PTA 等），构建品种级 IV 恐慌指标与 VRP（IV - RV）择时信号；无期权品种的普通商品/国债期货无法原生计算，仅可借用宏观股指 VIX 作跨资产避险过滤器。
  - **可用 500ms 五档快照近似替代 L3**：强烈建议实盘采用期权五档盘口中间价 `(bid1+ask1)/2` 替代日收盘价 `close`，彻底规避深度虚值合约尾盘成交稀疏或脏价导致的 SKEW 跳变（同时引入 CBOE 双零买价截断规则）。
  - **依赖逐笔委托无法直接复现**：无。
- **高频做市/执行 (`hft_maker`)**：
  - 在期权做市与股指期货/ETF 套利中，实时合成的 1m/5s 级别 `C-VIX`、`C-SKEW` 及近次月期限结构斜率（`sigma_near - sigma_next`）是核心风险状态变量：当 `S'` 或 `VIX` 阶跃抬升时，做市商应立即收紧 Gamma/Vega 库存限额、调宽双边报价价差并加速撤单重挂，防范尾部跳跃风险（如 2015 股灾、2016 熔断、2024 波动放大期）。
- **可直接落地的候选因子/信号表达式清单**：
  1. `C_VIX = 100 * sqrt((T1*sigma1^2*w + T2*sigma2^2*(1-w)) * (365/30))`
  2. `C_SKEW = 100 - 10 * (w * S_near + (1-w) * S_next)`
  3. `SKEW_Dev_100 = abs(C_SKEW - 100)`
  4. `VIX_Quantile_Timing = hold_state(enter: VIX crosses below pct20(VIX, 60), exit: VIX crosses above pct85(VIX, 60))`
