---
schema_version: '2.0'
doc_id: gh_qp_zts_icu_ma_timing
title: “均线”才是绝对收益利器？——“ICU 均线”下的择时策略（含 QuantsPlaybook 复现审计）
source_type: broker_pdf
institution: 中泰证券
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: 金融工程绝对收益择时专题
authors:
- 包赞
report_date: '2023-04-12'
year: '2023'
publish_date: '2023-04-12'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
- futures_index
applicable_assets:
- equity
- futures_index
- futures_commodity
- futures_treasury
- etf_lof
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- signal_processing_timing
- technical_morphology
- cta_trend_momentum
economic_l1:
- momentum_trend
economic_l2:
- breakout_technical
- ts_momentum
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- signal_processing
- time_series_signal
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2023/中泰证券/2023-04-12_zts_icu_ma_timing.md
abstract: 中泰证券引入生物统计学重症监护在线信号提取技术（Davies-Fried-Gather 2004；Siegel 1982 重复中位数稳健回归 Repeated Median），构造抗离群值干扰的“ICU 均线”——在窗口内以双重中位数斜率 b_RM 与截距 m_RM 输出窗口末端在线水平估计，替代易受极端突变拉偏的传统算术均线。研报在沪深 300 上以收盘价上穿/下穿 5 日 ICU 均线做纯多择时（2005-01 至 2023-04，T 日收盘信号当日收盘成交，未披露扣费），报告年化收益 13.98%、夏普 1.64、胜率 59.48%、最大回撤 14.04%（2014–2023 年化 13.15%、夏普 1.69、最大回撤 8.15%）。但 QuantsPlaybook 复现与逐行代码审计揭示：加入真实费率（万3佣金+千1印花税+万1滑点）后 N=5 彻底失效，网格寻优退化为长周期 N=120（年化 10.30%）；且代码存在 OTO 恒为零、相关系数寻参函数当期同日收益前视泄漏、异常静默赋 0 触发假买点、docstring 与 set_coc(True) 矛盾等 6 项缺陷。
---

# “均线”才是绝对收益利器？——“ICU 均线”下的择时策略（含 QuantsPlaybook 复现审计）

## 1. 元数据与来源说明

- **报告标题**：“均线”才是绝对收益利器？——“ICU 均线”下的择时策略
- **作者与机构**：包赞（S0740522070001），中泰证券研究所（金融工程报告）
- **发布日期**：`2023-04-12`
- **来源仓库**：`hugo2046/QuantsPlaybook`（`commit: 3906182`）
- **本地路径**：
  - PDF：`raw_sources/github/track_b/QuantsPlaybook/C-择时类/ICU均线/参考/20230412_中泰证券_“均线”才是绝对收益利器-ICU均线下的择时策略.pdf`（13 页）
  - 代码：`ICU_MA.ipynb`（23 cells）及 `src/{icu_ma,bt_icu_ind,bt_strategy,backtest}.py`
- **核验口径**：`pdftotext -layout` 通读全部 13 页 PDF，并逐行审计全部 4 个 Python 模块与 23 个 Notebook Cells 及实跑输出。

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 ICU 均线数学定义：重复中位数稳健回归（Repeated Median, Siegel 1982）

传统算术均线（SMA）或 OLS 线性趋势在面对单日极端跳空/反弹离群值时极易被拉偏，产生滞后或误判。中泰证券引用 Davies, Fried & Gather (2004) 重症监护（ICU）生命体征在线稳健滤波框架，对比 LMS、LTS、Deepest Regression 与 **Repeated Median（RM）** 后选定延迟表现最佳、崩坏点高达 50% 的 RM 回归：

对长度为 $n = 2m+1$（以窗口中心为原点 $i = -m,\dots,m$，或等价移至 $i=0,\dots,N-1$）的价格序列 $y_i = \mu + \beta i + e_i$：

$$\tilde{\beta}_{\text{RM}} = \operatorname{med}_i\!\left(\operatorname{med}_{j \ne i} \frac{y_i - y_j}{i - j}\right), \qquad \tilde{\mu}_{\text{RM}} = \operatorname{med}_i\!\left(y_i - \tilde{\beta}_{\text{RM}}\, i\right)$$

为消除双边滤波的未来函数并提取窗口最新末端（右边界）的在线信号水平，取在线估计（Online Estimate）：
$$\text{ICUMvg}_t = \tilde{\mu}_{\text{online}} = \tilde{\mu}_{\text{RM}} + \tilde{\beta}_{\text{RM}}\, m \quad \text{（等价于 } 0\dots N-1 \text{ 坐标下的 } \text{intercept} + \text{slope}\cdot(N-1)\text{）}$$

### 2.2 择时规则与研报实证结果（表 1–2，沪深 300 指数）

- **信号与交易规则（Section 4.1）**：使用过去 **5 个交易日**收盘价滚动计算 5 日 ICU 均线；每日临近收盘计算信号，**当日收盘上穿买入、下穿卖出平仓**（纯多/空仓切换，**未披露交易手续费与滑点**）：
  $$\text{Buy}_t \text{ if } P_t > \text{ICUMvg}_t \land P_{t-1} < \text{ICUMvg}_{t-1}; \qquad \text{Sell}_t \text{ if } P_t < \text{ICUMvg}_t \land P_{t-1} > \text{ICUMvg}_{t-1}$$
- **研报绩效汇总（表 1）**：

| 回测区间 | 累计收益 | 年化收益 | 年化夏普 | 胜率 | 年化波动 | 最大回撤 | 最长回撤天数 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `2005-01-04 ~ 2023-04-06` | `900.96%` | `13.98%` | `1.64` | `59.48%` | `8.53%` | `14.04%` | `1,210` |
| `2014-01-04 ~ 2023-04-06` | `201.92%` | `13.15%` | `1.69` | `57.03%` | `7.77%` | `8.15%` | `484` |

- **研报自身核心疑点**：(1) 5 日短均线交叉换手极高，研报**只字未提双边手续费/印花税/冲击滑点**；(2) `T` 日收盘价直接决定信号且以 `T` 日收盘价成交（实际盘中临近收盘的预估收盘价与真实收盘价存在滑点偏差）；(3) 未报告交易次数与年均换手率。

### 2.3 QuantsPlaybook 代码逐行审计（发现 6 项缺陷 + 关键复现反证）

`src/icu_ma.py` 使用 `scipy.stats.siegelslopes(price_ser, np.arange(n), method='hierarchical')` 并返回 `intercept + slope * (n - 1)`，核心公式与 Siegel (1982) 在线端估计一致。**但回测与寻参代码暴露 6 项重要缺陷与实证反证**：

1. **核心复现反证——研报 `N=5` 在真实费率下彻底溃败**：
   - 在 `ICU_MA.ipynb` 即使零费率向量化遍历 `N ∈ [5, 200]`（Cell 7–8，`ctc_ret` 为次日收益），Top 10 累计收益最高为 `N=10`（`258.55%`）与 `N=115/120`（`172.60%/170.81%`），**`N=5` 根本未进入前 10**；
   - 接入 Backtrader 并计入真实股票费率（佣金万 3 + 卖出印花税千 1 + 滑点万 1，`set_coc(True)`）后，EvolutionStrategy 寻优最佳参数变为 **`N=120`**（年化仅 **`10.30%`**），彻底否定了短周期 `N=5` 在高费用股票端的高夏普神话！
2. **致命前视泄漏（Cell 19 `search_single_ma_para` 与 `search_double_ma_para`）**：
   ```python
   log_ret = np.log(close_ser / close_ser.shift(1))  # 当日 t 收益 r_t！
   flag = np.tanh(close_ser - signal)                 # 含当日 t 收盘价！
   return np.corrcoef(flag.iloc[N:], log_ret.iloc[N:])[0, 1]
   ```
   将含当日收盘价 `close[t]` 的信号与**当日同步收益率 `log(close[t]/close[t-1])`** 求相关系数（漏掉 `.shift(-1)`！），导致 `N=15, M=20` 的寻优目标被严重的同日前视相关性污染！
3. **`OTO` 表达式恒为零（Cell 2）**：`OTO = "Ref($open,-1)/Ref($open,-1)-1"` 分子分母完全相同，输出全 0 序列（幸好后续未参与回测）。
4. **异常静默返回 `0` 制造伪买点（`bt_icu_ind.py` L33–L35）**：`except Exception: self.lines.icu[0] = 0`，一旦 `siegelslopes` 遇异常（如停牌/NaN），ICU 均线瞬间跌为 0，立刻触发 `close > 0` 假金叉买入！
5. **文档与成交机制矛盾（`backtest.py` L70 vs `bt_strategy.py` L16/L44）**：`backtest.py` 强制开启 `cerebro.broker.set_coc(True)`（T 日收盘成交），而 `bt_strategy.py` docstring 与注释声称“T+1 日开盘买入/以下一日开盘价卖出”；且 `CrossOverStrategy` 注释误留“10日均线上穿5日均线”。
6. **返回类型错误（`backtest.py` L116）**：`runstrat(..., method="sharpe")` 返回 Backtrader `OrderedDict` 而非标量 `float`，直接传入优化器会崩溃。

---

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：
  - *去噪算子价值 > 单一 N=5 策略*：在股票现货端（含印花税千 1/单边万 5+ 冲击），`N=5` 短线 ICU 均线必被换手磨损击穿；应将 **Siegel 重复中位数在线滤波器（`siegelslopes`）** 作为更通用的**抗离群值趋势提取算子**，用于中长周期宽基/行业 ETF 择时（无印花税，如 `N ∈ [20, 120]`），或在多因子技术趋势特征中替代普通 SMA/OLS 斜率。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - *可直接用于分钟/日频 CTA*：**远比 A 股现货更适合落地！** 期货手续费仅约万 0.2–万 1（无千 1 印花税），且品种极易出现单日逼空/异常插针毛刺，Repeated Median 50% 崩坏点能有效抵抗假突破毛刺；建议在股指期货（IF/IC/IM）和趋势型商品（能化/黑色/有色）日线及 60 分钟线上，以严格 **`T` 日收盘出信号、`T+1` 开盘/VWAP 成交** 且计入真实滑点的方式测试 `N ∈ {5, 10, 20, 40, 60}` 及其双 ICU 均线（快慢线）与斜率 `b_RM` 动量因子！
  - *可用 500ms 五档快照近似替代 L3*：无需 L3；高频 K 线上也可用于过滤插针噪声。
  - *依赖逐笔委托无法直接复现*：无。
- **高频做市/执行（`hft_maker`）**：Siegel Repeated Median 复杂度为 $O(N^2)$（对 $N=5\text{–}15$ 极快），可用于秒级/分钟级中价去毛刺公允价估计。
- **可直接落地的候选因子/信号表达式清单**：
  1. `icu_ma_online(close, N) = siegel_intercept(close[-N:]) + siegel_slope(close[-N:]) * (N - 1)`（抗离群值在线趋势线）；
  2. `icu_slope_norm(close, N) = siegel_slope(close[-N:]) / (std(diff(close), N) + eps)`（稳健趋势斜率信噪比因子）；
  3. `icu_cross_sig_t1 = sign(close[t] - icu_ma_online(close, N)[t])`（严格按 `t+1` 开盘成交、配滞回死区与波动率缩放的 CTA 趋势信号）。
