---
schema_version: '2.0'
doc_id: gh_qp_zts_rounding_bottom_pattern
title: 识别“圆弧底”——技术分析算法、框架与实战之二
source_type: broker_pdf
institution: 中泰证券
institution_type: sellside_broker
source_channel: github_quantsplaybook
series: 技术分析算法、框架与实战
authors:
- 唐军
- 汤伟杰
report_date: '2021-12-31'
year: '2021'
publish_date: '2021-12-31'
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
- technical_morphology
- cta_trend_momentum
economic_l1:
- momentum_trend
- network_graph_alt
economic_l2:
- breakout_technical
- similarity_pattern
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- closed_form_formula
- signal_processing
- event_study
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook/tree/master/C-%E6%8B%A9%E6%97%B6%E7%B1%BB/%E6%8A%80%E6%9C%AF%E5%88%86%E6%9E%90%E7%AE%97%E6%B3%95%E6%A1%86%E6%9E%B6%E4%B8%8E%E5%AE%9E%E6%88%98%E4%BA%8C
digest_rel_path: digests/2021/中泰证券/2021-12-31_zts_rounding_bottom_pattern_strategy.md
abstract: 中泰证券《技术分析算法、框架与实战》系列第二篇。以高斯核回归（Nadaraya-Watson，h=0.1）平滑过去两年日收盘价并提取局部极值，结合半弦长 d>10、左右涨跌占比 >0.4、日收益率绝对值均值 <0.03 及归一化斜率 <0.03 刻画圆弧底，采用突破盘整区高点与 200 日均线的右侧开仓规则，并对比核回归极值卖点（胜率 40%~49%）与固定持有期（5/10/30/60 天）及市场行情分段表现。同时对 QuantsPlaybook 复现代码进行逐行审计，发现均值绝对值顺序错误、核回归方法/带宽/窗口偏离、EMA 替代 SMA、突破上界自相矛盾等关键实现缺陷。
---

# 识别“圆弧底”——技术分析算法、框架与实战之二

## 1. 元数据与来源说明

- **报告标题**：识别“圆弧底”——技术分析算法、框架与实战之二（量化投资策略报告）
- **发布机构 / 类型**：中泰证券研究所（`sellside_broker`）
- **作者**：唐军（S0740517030003）、汤伟杰（研究助理）
- **报告日期**：2021-12-31（PDF 首页核验）
- **系列前篇**：`gh_qp_zts_tech_pattern_framework`（2021-08-03，《破解“看图”之谜——技术分析算法、框架与实战》，头肩底形态识别）
- **本地源路径**：`raw_sources/github/track_b/QuantsPlaybook/C-择时类/技术分析算法框架与实战二/`
  - PDF：`20211231_中泰证券_技术分析算法、框架与实战之二：识别“圆弧底”.pdf`（10 页）
  - 配套代码：`识别圆弧底.ipynb`、`scr/pattern_detect.py`、`scr/utils.py`、`scr/plotting.py`
- **库内重叠检查**：SQLite `reports` 表中无同篇 `rpt_*` 重复记录。
- **核验方式**：`pdftotext` 全文提取 + 第 7–9 页（表 1、表 2、表 3、图 4）高分辨率渲染核验 + 同目录全部 `.py`/`.ipynb` 逐行审计。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 Nadaraya-Watson 高斯核回归平滑（PDF 2.1–2.2，第 3–4 页）

将股价序列写成非参数回归模型 $P_t = m(x_t) + \varepsilon_t$，通过局部加权最小二乘求解：

$$\min_{m(x)} \frac{1}{T}\sum_{t=1}^{T}\left[P_t - m(x)\right]^2 \omega_{t,h}(x), \qquad \hat{m}(x) = \frac{\sum_{t=1}^{T} K_h(x - X_t) P_t}{\sum_{t=1}^{T} K_h(x - X_t)}$$

采用高斯核函数与固定带宽 $h = 0.1$：

$$K_h(x) = \frac{1}{h\sqrt{2\pi}} \exp\left(-\frac{x^2}{2h^2}\right)$$

除局部极值点定位使用平滑曲线 $\hat{m}(x)$ 外，其余形态约束、突破买入价与止损均使用**原始实际价格**，降低模型对带宽 $h$ 优化的敏感性。

### 2.2 完整圆弧底识别与交易规则（PDF 3.3，第 6 页）

1. **回溯与极值配对**：取当日向前追溯 2 年的股价序列进行核回归，识别所有局部极值点；对每个局部极小值 $P_{\text{low}}$，寻找其前一个核回归局部极大值。
2. **盘整区高点与半弦长**：在前述局部极大值前后 20 个交易日邻域内取原始股价最大值作为盘整区高点 $P_{\text{high}}$，定义半弦长 $d = t_{\text{low}} - t_{\text{high}}$，要求 $d > 10$（天）。
3. **圆弧底形态三约束**（以 $P_{\text{low}}$ 前后各 $d$ 天内的股价序列为 $s$，收益率绝对值序列为 $r = |\Delta P / P|$）：
   - **单边趋势占比**：$s$ 在 $P_{\text{low}}$ 左侧下跌日占比 $> 0.4$，且右侧上涨日占比 $> 0.4$；
   - **低波平稳性**：$\overline{r} = \text{mean}(|r_t|) < 0.03$；
   - **长期缓弧斜率约束**：$(P_{\text{high}} / P_{\text{low}} - 1)/d < 0.03$ 且 $(P_{\text{buy}} / P_{\text{low}} - 1)/d < 0.03$。
4. **右侧突破开仓**：若满足形态约束，在 $s$ 的右半部分寻找首个满足 $P_t > P_{\text{high}}$ 且突破 200 日均线的交易日作为买入点 $P_{\text{buy}}$，并要求突破幅度落在对称容差带内（$p = 0.3$）：
   $$(1 - p)(P_{\text{high}} - P_{\text{low}}) < P_{\text{buy}} - P_{\text{low}} < (1 + p)(P_{\text{high}} - P_{\text{low}})$$
5. **平仓与止损**：
   - 极值卖点版：开仓后核回归曲线在 $P_{\text{low}}$ 之后出现局部极大值时卖出记为 $P_{\text{sell}}$（PDF 第 6 页正文误印为“图 4 中 $P_{\text{buy}}$ 点”，实际对应图 2 中 $P_{\text{sell}}$）；
   - 固定持有期版：控制最大持有时间分别为 5、10、30、60 个交易日；
   - 止损线：下跌幅度超过 10% 触发止损卖出。
6. **交易成本/成交价假设**：PDF 全文**未报告**手续费、滑点、涨跌停/停牌处理、仓位上限及开盘/收盘成交口径。

### 2.3 经渲染核验的实证结果（PDF 第 7–9 页，2000 年以来 Wind 数据）

> 注：PDF 第 7 页正文误印为“中证 500、沪深 300、中证 500 成分股”，表 1/2/3 实际样本为**上证 50、沪深 300、中证 500 成分股及 28 个申万一级行业指数**。

**表 1：核回归极值卖点 + 10% 止损回测总览（PDF p.7）**

| 标的池 | 半弦长均值(天) | 众数(天) | 形态出现次数 | 月份覆盖率 | 个股/指数覆盖率 | 平均收益率 | 胜率 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 上证 50 | 73 | 29 | 361 | 45.00% | 65.78% | 11.40% | 40.34% |
| 沪深 300 | 76 | 31 | 1950 | 67.31% | 72.23% | 11.63% | 43.95% |
| 中证 500 | 73 | 37 | 2757 | 60.38% | 72.27% | 5.37% | 40.25% |
| 申万一级行业 | 67 | 27 | 240 | 34.23% | 100.00% | 9.99% | 49.17% |

作者指出，核回归曲线存在明显滞后性，确认极大值时价格已明显回落，因此极值卖点胜率偏低（40.25%–49.17%），核回归不适合作为卖点工具。

**表 2：不同固定持有期回测结果（PDF p.8，平均收益 / 胜率 / 平均超额收益）**

| 标的池 | 5 天 | 10 天 | 30 天 | 60 天 |
| --- | --- | --- | --- | --- |
| 上证 50 | 1.24% / 54.57% / +0.27% | 2.48% / 54.85% / +0.77% | 5.92% / 50.97% / +2.08% | 7.93% / 43.21% / +2.86% |
| 沪深 300 | 1.48% / 52.56% / +0.70% | 2.51% / 52.97% / +1.17% | 5.79% / 51.48% / +2.54% | 9.36% / 47.59% / +4.08% |
| 中证 500 | 1.19% / 50.92% / +0.93% | 1.93% / 51.83% / +1.66% | 3.82% / 48.02% / +2.57% | 6.90% / 41.06% / +4.34% |
| 申万一级行业 | 1.15% / 62.50% / +0.53% | 1.72% / 61.25% / +0.93% | 4.33% / 62.09% / +2.07% | 5.85% / 55.00% / +2.72% |

另据 PDF 第 9 页，半弦长 $d$ 与收益率相关系数分布在 $(-0.1, 0.1)$，形态尺寸大小对后续收益率无显著预测力。

**表 3：上证指数上涨/下跌/震荡三行情分段（PDF p.9，超额收益率：上涨 / 下跌 / 震荡）**

| 标的池 | 5 天 | 10 天 | 30 天 | 60 天 |
| --- | --- | --- | --- | --- |
| 上证 50 | -0.24% / +2.05% / +1.50% | -0.25% / +2.91% / +2.01% | +0.85% / +2.19% / +1.08% | +0.83% / +1.23% / -0.09% |
| 沪深 300 | +0.83% / +0.59% / +0.61% | +1.34% / +0.97% / +0.10% | +2.13% / +0.84% / +0.93% | +2.81% / 0.00% / +1.62% |
| 中证 500 | +0.89% / +0.07% / +1.00% | +1.62% / +0.39% / +1.14% | +1.93% / +0.78% / +1.25% | +3.12% / +1.78% / +1.29% |
| 申万一级行业 | +1.11% / +0.86% / -0.17% | +1.67% / +1.42% / -0.15% | +3.31% / +0.79% / -1.06% | +2.91% / +3.44% / +0.33% |

（注：表 3 绝对收益率亦呈现上涨 > 震荡 > 下跌特征；该行情分段引自中泰 FOF 报告的事后区间划分，实盘不可直接套用。）

### 2.4 QuantsPlaybook 配套代码逐行审计（发现 7 处缺陷）

| # | 文件与行号 | 缺陷类型 | 具体描述与影响 |
| --- | --- | --- | --- |
| 1 | `scr/pattern_detect.py` L111–112, L249–250 | 公式错误 | PDF 要求 $\text{mean}(\|r_t\|) < 0.03$；代码写成 `np.abs(s_left.mean())` / `np.abs(s_right.mean())`（先平均再取绝对值），正负波动相互抵消，彻底丧失低波过滤功能。 |
| 2 | `scr/utils.py` L25–29 | 算法/参数偏离 | PDF 2.1 为 Nadaraya-Watson (`reg_type="lc"`) 高斯核、$h=0.1$；代码使用局部线性回归 `reg_type="ll"`、未归一化整数下标 `X = np.arange(len(price))` 及默认 `bw=1.5`。 |
| 3 | `scr/pattern_detect.py` L209 | 指标偏离 | PDF 要求突破 200 日简单均线（SMA）；代码调用 `talib.EMA(close_ser, 200)`。 |
| 4 | `scr/pattern_detect.py` L258 | 逻辑自相矛盾 | `cond_x1` 强行要求 `p_current <= p_max`，而 PDF 步骤 4 要求右侧突破点**大于** $P_{\text{high}}$，导致真正突破盘整高点的买点被拦截。 |
| 5 | `scr/pattern_detect.py` L198, L287 | 返回值/条件 bug | 样本不足时返回标量 `False`（而非 `(False, False)`）；返回 `(cond_pattern, cond_e & cond_f)` 未与 `cond_pattern` 取交集，Notebook Cell 7 中 `000006.SZ` 即出现 `是否圆弧底=False, 是否符合买入点=True`。 |
| 6 | `识别圆弧底.ipynb` Cell 1–4；`scr/pattern_detect.py` L80, L229 | 窗口/邻域偏离 | PDF 仅回溯 2 年且在极大值前后 20 天取 $P_{\text{high}}$；Notebook 传入 2014–2023 全长 9 年序列，代码在 `[previous_max_idx:local_min_idx]` 全区间取最大值。 |
| 7 | `scr/pattern_detect.py` L22–26, L281 | 边界异常/日志错标 | `_find_previous_max_idx` 在 `len(max_v)<2` 时抛 `IndexError`；日志打印 `"30%~130%"`，实际公式为 `(1-0.3)~(1+0.3)` 即 **70%~130%**。 |

注：`scr/plotting.py` 仅负责 `mplfinance` K 线网格可视化，不含信号或交易逻辑。

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：
  - 原生适用（`native`）。建议将形态条件改为滚动因果切片（固定过去 504 交易日、仅用 $t$ 日及以前数据）并修复 $\text{mean}(|r_t|)$ 与 $P_{\text{buy}} > P_{\text{high}}$；由于核回归卖点滞后严重，实盘应**丢弃核回归卖点**，改用固定持有期（30–60 日）、ATR 移动止盈或硬止损（-10%）。作为事件触发式趋势因子，可与量价/基本面截面多因子叠加，注意 200 日均线过滤器在熊市末期会延后入场。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - **可直接用于分钟/日频 CTA**：股指期货（IF/IH/IC/IM）与趋势性强的商品期货（有色、贵金属、黑色、能化）均可直接迁移圆弧底突破规则（`direct`），将 2 年日线窗口改为 60–120 根日 K 或 30m/60m bar 并按合约波动率缩放 `threshold_r`（如改为 $1.5 \times \text{median}(|r|)$ 或 ATR/Close）；国债期货因波动小、趋势长，需调低 `threshold_r` 与斜率阈值（`adapt_needed`）。
  - **可用 500ms 五档快照近似替代 L3**：不适用（本策略无需盘口/逐笔数据）。
  - **依赖逐笔委托无法直接复现**：不适用。
- **高频做市 / 执行（`hft_maker`）**：
  - 不适用（`not_applicable`）。日频/中频波段形态无法直接映射至秒级做市状态变量、撤单队列或库存控制；但“核回归极值滞后不宜做退出信号”这一结论在微观结构中同样成立，退出/减仓应使用实时订单流或跟踪回撤而非双边平滑极值。
- **可直接落地的候选因子/信号表达式清单**：
  1. `rb_smooth = nw_gauss_kernel(close[-504:], bw=0.1)`（需在归一化坐标 $x \in [0,1]$ 上按日滚动拟合，禁止全样本平滑）
  2. `rb_slope_left = (p_high / p_low - 1) / d_left`, `rb_vol_abs = mean(abs(ret[t_max:t_low]))`
  3. `rb_signal = (d_left > 10) & (s_left_down > 0.4) & (s_right_up > 0.4) & (rb_vol_abs < 0.03) & (rb_slope_left < 0.03) & (close > p_high) & (close > sma(close, 200))`
