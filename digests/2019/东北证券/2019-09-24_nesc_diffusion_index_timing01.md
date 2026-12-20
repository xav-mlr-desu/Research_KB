---
schema_version: '2.0'
doc_id: gh_qp_nesc_diffusion_timing01
title: 扩散指标择时研究之一：基本用法
source_type: broker_pdf
institution: 东北证券
institution_type: sellside_broker
source_channel: github_quantsplaybook
series: 扩散指标择时研究之一
authors:
- 肖承志
report_date: '2019-09-24'
year: '2019'
publish_date: '2019-09-24'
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
- convertible_bond
migration_matrix:
  cn_equity: native
  futures_commodity: adapt_needed
  futures_index: native
  futures_treasury: not_applicable
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- crowding_sentiment_timing
- technical_morphology
- cta_trend_momentum
economic_l1:
- momentum_trend
- behavioral_crowding
economic_l2:
- ts_momentum
- breakout_technical
input_freq: daily
holding_horizon: long_term
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- time_series_signal
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- '3930103'
source_url: https://github.com/hugo2046/QuantsPlaybook/tree/master/C-%E6%8B%A9%E6%97%B6%E7%B1%BB/%E6%89%A9%E6%95%A3%E6%8C%87%E6%A0%87
digest_rel_path: digests/2019/东北证券/2019-09-24_nesc_diffusion_index_timing01.md
abstract: 东北证券市场广度扩散指标择时系列第一篇。基于沪深 300 成分股多头占比（等权与流通市值加权），对比 MA、ROC、KDJ 金死叉、KDJ-D 上下限与 RSI 五类原始广度构建方式，以及二次 MA 与二次 EWMA 平滑方法，按快线/慢线交叉对沪深 300 择时（2005-06-30 至 2019-08-09，零费用）。结果显示流通市值加权普遍优于等权、MA 平滑优于 EWMA，KDJ 交叉扩散（N=270, N1=240, N2=115）样本内纯多累计净值 20.00、多空 115.92，ROC 扩散（N=100, N1=80, N2=35）样本外参数最稳健。审计 QuantsPlaybook 扩散指标.ipynb 查出严重的期末成分股幸存者偏差以及多处复制粘贴错误（ROC 误调 MA、打印错位、RSI 误调 KDJ、死参数等）。
---

# 扩散指标择时研究之一：基本用法

## 1. 元数据与来源说明

- **报告标题**：扩散指标择时研究之一：基本用法
- **发布机构 / 类型**：东北证券股份有限公司（`sellside_broker`）
- **作者**：肖承志（S0550518090001）
- **报告日期**：2019-09-24（PDF 首页核验）
- **库内重叠**：对应 `kb.sqlite` 中既有条目 **`rpt_3930103`**（`2019-09-24`，东北证券，`tier2_structured_mined`），已写入 `external_report_ids: ["3930103"]`
- **本地源路径**：`raw_sources/github/track_b/QuantsPlaybook/C-择时类/扩散指标/`
  - PDF：`择时-20190924-东北证券-金融工程研究报告：扩散指标择时研究之一，基本用法.pdf`（32 页）
  - 配套代码：`py/扩散指标.ipynb`（81 个单元）
- **核验方式**：`pdftotext` 全文提取 + 第 20–21、26 页（KDJ/RSI 公式）渲染核验 + Notebook 全文 81 个单元逐行审计。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 广度扩散指标统一定义（PDF 第 5–26 页）

对沪深 300 指数成分股 $i \in \mathcal{U}_t$，每日依据特定技术指标判定多头指示变量 $I_{i,t} \in \{0, 1\}$，加权汇总得到原始扩散指标 $D_t$（等权或流通市值加权 $w_{i,t}$）：

$$D_t = \sum_{i \in \mathcal{U}_t} w_{i,t} I_{i,t}, \qquad \text{Fast}_t = \text{MA}_{N_1}(D_t), \qquad \text{Slow}_t = \text{MA}_{N_2}(\text{Fast}_t)$$

当**快线上穿慢线**时看多买入，**快线下穿慢线**时卖出（空仓或反手做空）。五类个股多空判定规则如下：

1. **MA 扩散**：$C_{i,t} > \text{MA}_N(C_{i,t}) \Rightarrow I_{i,t}=1$（寻参范围 $N \in [60,240)$）。
2. **ROC 扩散**：$\text{ROC}_{N} = (C_{i,t} - C_{i,t-N})/C_{i,t-N} > 0 \Rightarrow I_{i,t}=1$（$N \in [60,250)$）。
3. **KDJ 交叉扩散**（PDF 第 20–21 页渲染核验）：
   $$\text{RSV}_n = \frac{C_n - L_n}{H_n - L_n}\times 100,\quad K_t = \frac{2}{3}K_{t-1}+\frac{1}{3}\text{RSV}_t,\quad D_t = \frac{2}{3}D_{t-1}+\frac{1}{3}K_t$$
   （初值 $K_0=D_0=50$）；$K$ 上穿 $D$ 进入多头状态，下穿进入空头状态（$N \in [150,330)$）。
4. **KDJ-D 上下限扩散**：$D_t > 70$ 为多头状态，$D_t < 30$ 为空头状态（状态机维持）。
5. **RSI 上下限扩散**（PDF 第 26 页）：$\text{RSI}_n > 70$ 为多头状态，$\text{RSI}_n < 30$ 为空头状态。（注：PDF 第 26 页公式分母误印为“收盘涨幅均值 − 收盘跌幅均值”，实为涨幅均值 + 跌幅绝对值均值。）

平滑方式对比：除二次 SMA 外，亦测试二次 EWMA（$A_1 \in [0.005, 0.025)$，$A_2 \in [0.005, A_1)$）。

### 2.2 回测口径与 PDF 笔误警示

- **数据区间**：PDF 写 2005-06-30 至 2019-08-09，但所有结果表回测起点实际为 **2006-12-11**（PDF 第 6/8/11/13/16/27 页均误印为 `2016-12-11`，由图 7 最大回撤区间 `2007/6/19–2007/10/16` 实证核实）。
- **成交与费用**：当日信号按**当日收盘价**成交，**未报告**交易费用与滑点；三参数 $(N, N_1, N_2)$ 通过全样本顺序均值网格寻优得出，存在样本内过拟合风险。
- **PDF 其他笔误**：第 8 页正文写“最优参数为 `N=180, N1=160, N2=40`”，与同页图 8（`N=160, N1=80, N2=40`）矛盾；图 58 有两处日期错印（`2013/2/10`、`2017/10/25`）。

### 2.3 PDF 实证结果总览（沪深 300，2006-12-11 至 2019-08-09，零费用）

| 方法（加权，最优参数 $N/N_1/N_2$） | 模式 | 交易次数 | 胜率 | 年化收益 | 年化波动 | 夏普 | 最大回撤 | 盈亏比 | 累计净值 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| MA（流通市值，160/80/60，图 7） | 纯多 / 多空 | 11 / 22 | 72.73% / 72.73% | 18.99% / 27.86% | 17.56% / 27.75% | 1.08 / 1.00 | 25.26% / 46.62% | 6.95 / 5.01 | 9.16 / 22.87 |
| MA（等权，图 12） | 纯多 / 多空 | 11 / 23 | 72.73% / 65.22% | 19.61% / 28.87% | 16.82% / 27.74% | 1.17 / 1.04 | 21.71% / 42.41% | 8.13 / 5.97 | 9.78 / 25.28 |
| **ROC（流通市值，100/80/35，图 20）** | **纯多 / 多空** | **12 / 25** | **83.33% / 80.00%** | **20.59% / 31.32%** | **17.55% / 27.73%** | **1.17 / 1.13** | **20.40% / 45.71%** | **12.38 / 4.39** | **10.85 / 32.14** |
| ROC（等权，100/80/30，图 25） | 纯多 / 多空 | 12 / 25 | 83.33% / 72.00% | 17.43% / 24.37% | 17.22% / 27.76% | 1.01 / 0.88 | 31.66% / 41.54% | 4.79 / 3.19 | 7.73 / 16.08 |
| MA-EWMA（市值，110/0.022/0.017，图 33） | 纯多 / 多空 | 14 / 27 | 64.29% / 55.56% | 16.68% / 23.01% | 17.73% / 27.76% | 0.94 / 0.83 | 32.70% / 37.44% | 5.23 / 3.89 | 7.13 / 13.98 |
| **KDJ 交叉（市值，270/240/115，图 44）** | **纯多 / 多空** | **18 / 35** | **61.11% / 65.71%** | **26.52% / 45.24%** | **18.81% / 27.68%** | **1.41 / 1.63** | **25.26% / 25.26%** | **11.80 / 8.92** | **20.00 / 115.92** |
| KDJ 上下限（市值，160/90/60，图 49） | 纯多 / 多空 | 10 / 20 | 70.00% / 70.00% | 20.55% / 31.37% | 17.82% / 27.73% | 1.15 / 1.13 | 31.58% / 43.07% | 8.95 / 5.98 | 10.81 / 32.29 |
| RSI 上下限（市值，130/100/65，图 53） | 纯多 / 多空 | 11 / 21 | 72.73% / 61.90% | 14.19% / 17.60% | 17.20% / 27.78% | 0.82 / 0.63 | 33.24% / 58.19% | 2.84 / 2.59 | 5.42 / 7.88 |

**样本外参数敏感性（PDF 第 28–30 页，扩张窗口）**：MA 指标最优参数在 2011–2019 年间跳变（$N$ 在 160→110 间摇摆，全样本又跳回 160）；**ROC 指标高度稳健**，除首期 2005–2011（170/140/110）外，2013 后收敛至 `N=100, N1=80~90, N2=20~35`，2016 年后样本外买卖点与全样本完全一致。KDJ 交叉未做样本外检验。

### 2.4 QuantsPlaybook `扩散指标.ipynb` 逐行审计（发现 8 处严重缺陷）

| # | Cell / 函数 | 缺陷类型 | 具体描述与影响 |
| --- | --- | --- | --- |
| 1 | 全部 5 个 `Creat*Singal` | **严重幸存者偏差** | `get_index_stocks(index_symbol, date=end_date)` 使用 **2020-04-30 期末成分股** 回测 2007–2020，完全忽略指数定期调样与退市股。 |
| 2 | Cell 28 (`roc_mktcap_long`) | **函数误调 bug** | 流通市值加权 ROC 信号误调 `CreatMaSingal(...)` 而非 `CreatROCSingal(...)`，导致 Cell 40–43 网格寻参和单多头回测实际测试的是 **MA(100)**（Cell 43 净值 `11.6621`/胜率 `91.67%` 与 Cell 46 `12.4674`/`61.54%` 冲突）。 |
| 3 | Cell 34 | **打印对象错位** | 索引写 `'100_90_30'` 却打印上一个对象 `ma.GetRisk()`（32 笔、净值 `36.7717`）。 |
| 4 | Cell 64, 65（RSI 章节） | **严重复制粘贴错误** | Cell 64 打印 `kdj.GetRisk()`；Cell 65 `Singal()` 误调 `CreatKDJSingal`（而非 `CreatRSISingal`），且循环内误调旧对象 `roc.GetRisk()`！ |
| 5 | Cell 75, 77, 79（突破新高章节） | 参数/标签错位 | 网格最优 `230_220_15`，Cell 75 误标 `'130_110_65'`，Cell 77 误传 `N=220`（而非 `230`），Cell 79 图表标题误标 `'RSI扩散指标'`。 |
| 6 | `GetGridRiskReport` | **死参数** | 函数签名接收 `N1S, N2S`，函数体内硬编码 `range(20, N, 10)` 与 `range(10, j, 5)`，且硬编码 `cal_func=talib.MA`（Cell 51 传入 `80, 40` 被完全忽略）。 |
| 7 | `cal_kd` & `TradeCount` & `_GetMaxDrawdown` | 算法/统计缺陷 | ① `talib.STOCH` 默认使用 SMA，而非 PDF 的 $\alpha=1/3$ EWMA；② `weight_method='avg'` 返回绝对家数 `.sum(axis=1)` 而非占比 `.mean(axis=1)`；③ `TradeCount` 在 `'ls'` 模式下用合成多空收益评估单腿胜率；④ `_GetMaxDrawdown` 在 `i=0` 时 `argmax(arr[:0])` 抛异常；⑤ `_GetFlag` 对 `'short'` 使用 `fast_ma > slow_ma -> -1`，虽配合 `CreatMaSingal('short')`（空头占比）数学对称，但对 RSI（>70 vs <30）与突破新高并不互补。 |
| 8 | 成交口径 | 相对规范 | Notebook 使用 `next_ret = pct_chg.shift(-1)`（$t$ 日信号赚取 $t+1$ 日收益），比 PDF 同日收盘成交更无前瞻偏差。 |

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：
  - 原生适用（`native`），是宽基/ETF 长周期牛熊状态机与仓位中枢的经典工具（年均仅 1–2 次切换，换手极低、冲击成本极小）。**强烈建议实盘优先选用 ROC 扩散（`100/80/35`）**而非全样本极值拟合的 KDJ 交叉扩散（`270/240/115`），并务必改用**历史时点 PIT 成分股**计算以消除幸存者偏差。注意 2010–2013 等窄幅震荡期易反复滞后打脸，建议仅作宏观仓位底仓/降仓开关，搭配短周期策略对冲。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - **可直接用于分钟/日频 CTA**：股指期货（IF/IH/IC/IM）为原生目标资产（`native`），可直接以对应指数成分股（沪深 300/中证 500/中证 1000）的扩散指标做股指期货多空择时；商品期货（`adapt_needed`）需重构“板块广度”——例如计算**板块内所有活跃品种（或南华商品指数成分）处于 MA/ROC 上方的比例**（如黑色、能化、农产品板块扩散指标），用于板块轮动与市场风险偏好 regime 过滤。国债期货无权益广度成分概念，标记为 `not_applicable`（若需替代，可改为不同期限收益率/信用债涨跌广度）。
  - **可用 500ms 五档快照近似替代 L3**：不适用（低频截面广度聚合指标）。
  - **依赖逐笔委托无法直接复现**：不适用。
- **高频做市 / 执行（`hft_maker`）**：
  - 不适用（`not_applicable`）。日频广度扩散不可直接用于高频做市，但其“全市场参与度”思想在日内可执行层面对应**同板块/全市场成分股同步上涨占比（tick breadth）**，用于判断股指期货做市时面临的是系统性 Beta 扫单还是个股独立波动。
- **可直接落地的候选因子/信号表达式清单**：
  1. `diff_roc_cap = cs_sum(w_ffmc * (close / shift(close, 100) - 1 > 0))`（必须用 PIT 指数成分股权重 `w_ffmc`）
  2. `diff_roc_signal = sma(diff_roc_cap, 80) > sma(sma(diff_roc_cap, 80), 35)`（双线金死叉长周期择时）
  3. `diff_ma_cap = cs_sum(w_ffmc * (close > sma(close, 160)))`；`diff_ma_signal = sma(diff_ma_cap, 80) > sma(sma(diff_ma_cap, 80), 60)`
