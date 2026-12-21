---
schema_version: '2.0'
doc_id: gh_qp_guosen_asym_vol_diff_timing
title: 市场波动率研究：基于相对强弱下单向波动差值应用
source_type: broker_pdf
institution: 国信证券
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: 金融工程专题报告（市场波动率研究）
authors:
- 黄志文
- 吴子昱
report_date: '2015-10-22'
year: '2015'
publish_date: '2015-10-22'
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
- futures_treasury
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
- technical_morphology
- crowding_sentiment_timing
economic_l1:
- volatility_higher_moments
- momentum_trend
economic_l2:
- range_amplitude
- realized_vol_idiosyncratic
- ts_momentum
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- closed_form_formula
- time_series_signal
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/Hugo2046/QuantsPlaybook/tree/master/C-%E6%8B%A9%E6%97%B6%E7%B1%BB/%E5%9F%BA%E4%BA%8E%E7%9B%B8%E5%AF%B9%E5%BC%BA%E5%BC%B1%E4%B8%8B%E5%8D%95%E5%90%91%E6%B3%A2%E5%8A%A8%E5%B7%AE%E5%80%BC%E5%BA%94%E7%94%A8
digest_rel_path: digests/2015/国信证券/2015-10-22_guosen_asymmetric_vol_diff_timing.md
abstract: 国信证券基于 A 股做空受限导致的波动率不对称特征，以开盘价为基准将日内振幅拆分为上行波动率 (H-O)/O 与下行波动率 (O-L)/O，定义振幅剪刀差（单向波动差）并发现其向后 1 日相关系数达 0.21，显著优于无方向总波动率与收益率标准差剪刀差。固定 60 日均线择时在沪深 300（2006-01 至 2015-09）正文报告策略净值 7.42（基准 3.35，净值比 2.22，240 次交易），但超额收益集中于 2008 年；牛市与震荡市敏感性分析显示强势期宜用长窗、震荡调整期宜用短窗。引入欧奈尔式相对强弱指标 RPS 动态调整均线窗口后，沪深 300（2006-04 至 2015-10）策略净值达 21.51（基准 3.07，387 次交易，年胜率 80%，平均年绝对收益 44.78%/超额 19.29%），并在深成指、上证指数、中小板指、中证 500、创业板指均显著跑赢基准。核验发现 PDF 存在正文与图表数值不匹配（图 5 净值 ~14 vs 正文 7.42；中小板净值比误抄为 4.73）及 RPS 公式错写“涨跌幅”问题，且 QuantsPlaybook 复现 notebook 存在严重代码错误（RPS 代替波动率计算剪刀差、双 shift(-1)、amplitude_std 覆写、p=0.5 误画为 0.05）。
---

# 市场波动率研究：基于相对强弱下单向波动差值应用

## 1. 元数据与来源说明

| 字段 | 内容 |
| --- | --- |
| 报告标题 | 市场波动率研究：基于相对强弱下单向波动差值应用 |
| 机构 / 类型 | 国信证券（金融工程专题报告 · 数量化投资） |
| 署名作者 | 黄志文（S0980510120059）、吴子昱（S0980514050002） |
| 报告日期 | `2015-10-22`（PDF 共 15 页） |
| 相关系列 | 《国信相对强弱方法在大小盘风格轮动中的应用》（2010-03-21）、《国信相对强弱指标 GSRS 在资产配置中的应用》（2010-05-06） |
| 库内重叠核验 | `kb.sqlite` 无本报告精确重叠（`external_report_ids: []`）；库内存在同系列后续报告 `rpt_1984201`（2017 年，单向波动差值择时之五：幅度过滤）与 `rpt_3517905`（2018-12-10，单向波动差值择时之六：成交额过滤），均属后续改进篇 |
| 核验源文件路径 | `track_b/QuantsPlaybook/C-择时类/基于相对强弱下单向波动差值应用/20151022-国信证券-市场波动率研究：基于相对强弱下单向波动差值应用.pdf` |
| 同目录代码审计 | `py/基于相对强弱下单向波动差值应用.ipynb`（47 个 cell，无额外 `.py` 文件） |

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 不对称波动率分解与 Granger/相关性检验

A 股做空机制相对欠缺，无方向波动率（日收益率标准差或全天振幅）无法稳定预测未来收益（图 1、图 2）。报告以开盘价为基准（或涨跌日为界），将波动率拆解为**上行波动率**与**下行波动率**，定义二者之差为**波动率剪刀差（单向波动差）**：

1. **振幅剪刀差（报告优选）**：
   $$\text{Vol}^{\text{up}}_t = \frac{H_t - O_t}{O_t}, \qquad \text{Vol}^{\text{down}}_t = \frac{O_t - L_t}{O_t}$$
   $$D^{\text{amp}}_t = \text{Vol}^{\text{up}}_t - \text{Vol}^{\text{down}}_t = \frac{H_t + L_t - 2 O_t}{O_t}$$
   > 几何意义：正比于 K 线中价 $(H_t + L_t)/2$ 相对开盘价 $O_t$ 的偏离度（上影+阳实体 vs 下影+阴实体），捕捉盘中以开盘价为锚的多空博弈方向不对称性。

2. **收益率标准差剪刀差（对比项）**：
   $$D^{\text{std}}_t = \sigma_t \cdot \mathbb{I}(r_t > 0) - \sigma_t \cdot \mathbb{I}(r_t < 0)$$
   （PDF 未明确披露 $\sigma_t$ 与平滑均值窗口天数。）

在沪深 300（2006-01 至 2015-09）上，振幅剪刀差向后 1 日预测相关系数达 **0.21**（图 3，前 10 个滞后日相关系数均在 0.15–0.21 之间），显著高于标准差剪刀差（图 4，滞后 9 日附近峰值 ~0.135）与无方向总波动率。

> **前视/同日相关性警示**：报告图 3“向后推一天”相关系数高达 0.21（A 股日频指数上极少见）且未披露 Granger 检验代码与收益率对齐口径（若误将当日 $D^{\text{amp}}_t$ 与包含盘中涨跌的当日收益 $r_t = C_t/C_{t-1}-1$ 计算相关，会产生极高机械正相关；此外 QuantsPlaybook 复现 notebook 在 Cell 4 亦发现无法复现报告相关系数图）。

### 2.2 固定窗口单向波动差择时（基础版）

- **信号规则**：前一日（$t-1$）振幅剪刀差的 $N$ 日移动平均 $\overline{D}^{\text{amp}}_{N,t-1} = \frac{1}{N}\sum_{k=0}^{N-1} D^{\text{amp}}_{t-1-k}$ 为正时持有/做多，否则空仓/看空；基础版取 $N = 60$。
- **样本期实证（沪深 300，2006-01 至 2015-09）**：正文称基准净值 $1 \to 3.35$，策略净值 $7.42$，净值比 $2.22$，交易 240 次；超额收益分布极不均匀，主要来自 2008 年。
- **敏感性分析（图 8–13）**：牛市/强势阶段对短窗（$N=10$）不敏感、长窗（$N=60$）更优；震荡/调整阶段短窗（$N=10$）反应更敏捷。

### 2.3 相对强弱 RPS 指标与自适应窗口择时

- **PDF 原文 RPS 公式（存在笔误）**：
  $$\text{RPS}_{1,t} = \frac{\text{当前涨跌幅} - \min_{250}(\text{涨幅})}{\max_{250}(\text{涨幅}) - \min_{250}(\text{涨幅})}, \qquad \text{RPS}_t = \operatorname{MA}_{10}(\text{RPS}_{1,t})$$
  实际含义（结合图 14 与复现验证）应为**收盘价在过去 250 日极差中的位置**（即威廉/随机指标 %K 的 10 日平滑）：
  $$\text{RPS}_{1,t} = \frac{C_t - \min_{0 \le k < 250} C_{t-k}}{\max_{0 \le k < 250} C_{t-k} - \min_{0 \le k < 250} C_{t-k}}, \qquad \text{RPS}_t = \operatorname{MA}_{10}(\text{RPS}_{1,t})$$
- **单独 RPS 择时测试（图 15）**：前一日 $\text{RPS}_{t-1}$ 上穿 $80\%$ 买入，下穿 $80\%$ 卖出（借鉴欧奈尔 CANSLIM）。
- **RPS 自适应单向波动差策略（第 6 页）**：
  1. 计算指数 $\text{RPS}_t$；
  2. 计算振幅剪刀差 $D^{\text{amp}}_t$；
  3. 计算 $D^{\text{amp}}_t$ 的移动均值，**窗口天数 $N_t = f(\text{RPS}_t)$ 随 RPS 增大而递增**（**注**：本 PDF 未披露具体映射函数 $f(\cdot)$ 与交易成本费率参数，仅注明“考虑交易成本”）；
  4. 观察前一日 $\overline{D}^{\text{amp}}_{N_{t-1}, t-1} > 0$ 则持仓/买入，否则空仓/卖出。

### 2.4 报告披露的跨指数实证结果（PDF 第 7–10 页）

| 标的指数 | 样本区间 | 策略净值 | 基准净值 | 报告净值比 | 校验净值比 | 交易次数 | 年超额胜率 | 年绝对胜率 | 年均绝对 / 超额 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 沪深 300（基础 60 日） | 2006-01 至 2015-09 | 7.42† | 3.35 | 2.22† | 2.21 | 240 | 未报告 | 未报告 | 未报告 |
| 沪深 300（RPS 改进） | 2006-04 至 2015-10 | 21.51 | 3.07 | ~7.01（图 17） | 7.01 | 387 | 80% | 未单列 | 44.78% / 19.29% |
| 深证成指 | 2006-04 至 2015-10 | 23.90 | 2.91 | 8.19 | 8.21 | 346 | 80% | 80% | 未报告 |
| 上证指数 | 2006-04 至 2015-10 | 16.37 | 2.41 | 6.80 | 6.79 | 384 | 70% | 70% | 未报告 |
| 中小板指 | 2006-05 至 2015-10 | 15.69 | 3.97 | **4.73‡** | **3.95** | 350 | 70% | 90% | 未报告 |
| 中证 500 | 2007-04 至 2015-10 | 8.98 | 1.90 | 4.73 | 4.73 | 300 | 77.8% | 66.7% | 未报告 |
| 创业板指 | 2010-09 至 2015-10 | 7.44 | 2.35 | 3.16 | 3.17 | 152 | 83.3% | 100% | 未报告 |

> **PDF 自身数据勘误**：
> - `†` 第 3 页正文写策略净值 7.42、净值比 2.22，但同页**图 5 显示策略净值终点约 14（峰值 ~16）、图 6 净值比终点约 4.8**，疑似正文未随图表同步更新。
> - `‡` 第 9 页中小板指正文写净值比 4.73，但 $15.69 / 3.97 = 3.95$（图 25 纵轴终点确在 ~3.95），`4.73` 系误抄第 10 页中证 500 数值；且正文“06 年到 15 年超额收益分别为。”后遗漏具体数字。
> - 沪深 300（RPS 改进）年均交易约 40 次（2011 年约 77 次峰值，图 18），报告未披露最大回撤与夏普比率具体数值。

### 2.5 同目录代码审计（`基于相对强弱下单向波动差值应用.ipynb`）

逐 cell 审计发现 **7 处缺陷/差异**：

| 位置 | 问题类型 | 具体缺陷描述 |
| --- | --- | --- |
| Cell 2 | 变量覆写 Bug | `amplitude_std = amplitude_mean.loc[begin_date:watch_date]` 将标准差覆写为平滑均值，导致 Cell 6 `show_corrocef` 实际检验的是 `amplitude_mean` 而非标准差 |
| Cell 3 | 绘图阈值错误 | `plt.axhline(0.5, ..., label='p值0.05显著水平')` 将 Granger $p=0.05$ 显著性参考线错画在 $y=0.5$ |
| Cell 19 | 对齐隐患 | `np.where(ret.loc[begin_date:watch_date] > 0, ret_std, 0)` 未用 `.reindex()` 显式对齐索引，且仅依赖两者起止日期恰好等长；漏写 `ret == 0` 情况 |
| Cell 27 | 超额收益错位 + 标题错贴 | `strategy_ret` 使用 `ret.shift(-1)`（$t+1$ 日收益），但 `excess_ret = strategy_ret - ret.loc[...]` 减去了当日 $t$ 收益（错位 1 日）；且图表标题错贴为“相对强弱RPS值与指数历史趋势” |
| Cell 37 | **严重双 `shift(-1)`** | `slice_ser` 在 Cell 26 已为 `ret.shift(-1)`，Cell 37 再次 `slice_ser.shift(-1)`，使 RPS>80% 信号被错配至 **$t+2$ 日**收益（非次日 $t+1$） |
| Cell 41–43 | **完全偏离 PDF 的实现** | `Sensitivity_analysis` 用 `up = np.where(ret > 0, rps, 0); down = np.where(ret <= 0, rps, 0)` **以 RPS 数值替代上下行振幅**，完全丢失单向波动差含义；且用同一固定 `period` 同时平滑 RPS 与差值（未实现动态窗口映射），并做全样本 `1..60` 网格搜索取 `13`（过拟合） |
| Cell 46 | 无代码 / 跨报告引用 | Markdown 列出的“RPS 分级靠档表”（0-20%:20, 20-40%:40, 40-60%:60, 60-80%:80, 80-100%:100）**不存在于本 PDF 中**（疑引自后续系列报告），且未给出对应实现代码 |

---

## 3. 多资产迁移与落地评估

### 3.1 A 股低频 / 中频（`Ashare_LFT`）
- **迁移结论**：`native`（日频指数择时原生适用）。
- **落地要点**：
  - 个股截面直接应用效果不佳（PDF 明确提示），建议聚焦宽基指数/行业指数 ETF（HS300、ZZ500、ZZ1000、创业板）状态过滤或仓位择时；
  - 需补充完整交易成本（双边 10–30 bps + 冲击成本）和后续改进篇（`rpt_1984201`、`rpt_3517905`）中的**幅度/成交额过滤**以压降年均 ~40 次的震荡换手；
  - 建议采用分档 RPS 窗口映射（如 20/40/60/80/100）或在严格 walk-forward 下校准线性映射 $N_t = N_{\min} + \text{round}((N_{\max}-N_{\min}) \cdot \text{RPS}_t)$。

### 3.2 期货（商品 / 股指 / 国债）
- **可直接用于分钟 / 日频 CTA**：`direct`。仅需日线/分钟线 OHLC，无需逐笔委托即可计算 $D^{\text{amp}}_t = (H_t + L_t - 2 O_t)/O_t$ 及滚动 $\text{RPS}_t$；天然适配多空双向与 T+0 机制。
  - **差异化提示**：商品期货与股指期货**做空对称性优于 2015 年 A 股现货**，波动率剪刀差需重新检验正负方向及是否呈现趋势持续 vs 均值回归（国债期货日内振幅极小，PDF 提示“极低波动震荡市失效”，建议仅作辅助趋势过滤或放大至周频）。
- **可用 500ms 五档快照近似替代 L3**：本指标不依赖盘口 L3。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市 / 执行（`hft_maker`）
- **映射结论**：`not_applicable`（日频择时原貌不适用于微秒级报价）。但**状态变量思想可迁移**：在 1m/5m bar 尺度上，可将“以开盘价/TWAP 为锚的上下行极差差值” $(H_\Delta + L_\Delta - 2 O_\Delta)/O_\Delta$ 作为微观短期趋势/偏斜过滤器，叠加在库存偏置（inventory skew）之外，避免在单边强势期过早逆势挂单。

### 3.4 可直接落地的候选因子 / 信号表达式清单

```text
# 1. 日内振幅单向波动差（方向 +1，可日/分钟级计算）
amp_vol_diff = (high - open) / open - (open - low) / open
             = (high + low - 2 * open) / open

# 2. 固定窗单向波动差择时信号（T-1 信号 -> T 日收益）
sig_fixed60 = 1 if ts_mean(amp_vol_diff, 60).shift(1) > 0 else 0

# 3. 250 日 RPS 位置指标（修正 PDF“涨跌幅”笔误为收盘价）
rps_250_ma10 = ts_mean((close - ts_min(close, 250)) / (ts_max(close, 250) - ts_min(close, 250)), 10)

# 4. RPS 自适应窗口单向波动差信号（需走样外验证映射函数）
N_t = clip(round(N_min + (N_max - N_min) * rps_250_ma10), N_min, N_max)
sig_rps_vol_diff = 1 if rolling_mean_dynamic(amp_vol_diff, N_t).shift(1) > 0 else 0
```
