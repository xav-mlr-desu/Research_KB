---
schema_version: '2.0'
doc_id: gh_qp_dfzq_buy_sell_pressure
title: 基于量价关系度量股票的买卖压力（因子选股系列研究之六十）
source_type: broker_pdf
institution: 东方证券
institution_type: sellside_broker
source_channel: github_quantsplaybook
series: 因子选股系列研究之六十
authors:
- 朱剑涛
- 王星星
report_date: '2019-10-29'
year: '2019'
publish_date: '2019-10-29'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- convertible_bond
- futures_commodity
- futures_index
- futures_treasury
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: direct
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- index_enhancement
economic_l1:
- liquidity_microstructure
- behavioral_crowding
economic_l2:
- smart_money_cutting
- order_flow_ofi_trade
- disposition_cgo_salience
input_freq: intraday_multi_min
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- price_intraday_1m
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2019/东方证券/2019-10-29_gh_qp_dfzq_buy_sell_pressure_apb.md
abstract: 东方证券基于中长期耐心资金（A类投资者）逢低买入、逢高卖出的自适应微观行为，提出均价偏差指标 APB（等权均价与成交量加权均价之比的对数）以度量股票买卖压力。在月度（APB_1m）、5日滚动（APB_5d）和日内5分钟（APB_1d）三个时间尺度下，2010.06–2019.09 中证全指行业市值中性化后 RankIC 均值分别达 7.34%、9.07%、7.87%（IC_IR 3.92、4.59、4.87），多空月均收益 1.76%、2.26%、2.31%，且在大盘沪深300与小盘中证1000中均稳健有效。日内 APB_1d 与日频 APB 相关性低、正交残差仍具强 Alpha（IC 5.01%、IC_IR 4.77）。同时核验记录了 QuantsPlaybook 复现脚本中的多处口径偏差与统计函数 Bug。
---

# 基于量价关系度量股票的买卖压力（因子选股系列研究之六十）

## 1. 元数据与来源说明

- **报告标题**：基于量价关系度量股票的买卖压力（因子选股系列研究之六十）
- **作者与执业编号**：朱剑涛（S0860515060001）、王星星（S0860517100001）
- **机构与类型**：东方证券（`sellside_broker`）
- **发布日期**：`2019-10-29`
- **源代码仓与路径**：[QuantsPlaybook](https://github.com/hugo2046/QuantsPlaybook) → `B-因子构建类/基于量价关系度量股票的买卖压力/`
- **核验依据**：
  - 原始研报 PDF：`20191029-东方证券- 因子选股系列研究六十：基于量价关系度量股票的买卖压力.pdf`（共 14 页；已通过 `pdftotext` 全文提取，并以 `page_image` 核对第 4 页公式与第 6–7 页汇总表图 3–6）
  - 复现代码：`py/CalFunc.py` 与 `py/基于量价关系度量股票的买卖压力.ipynb`（21 个 cells，聚宽 `jqdata` 环境，区间 `2014-01-01` 至 `2020-04-01`）
- **注记**：原 PDF 第 8 页图表编号存在排版笔误——图 7 与图 8 标题均写作“因子 APB-5d 时间序列表现”，其中之一实为 APB-1m；本文仅采信已图像核对的图 3 汇总表数值。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 理论机制：两类投资者与自适应“逢低买、逢高卖”

报告将市场参与者分为两类：
- **A 类投资者**（机构/中长期资金）：事先已确定买卖方向、等待交易时机、买卖盘持续性强，对后续股价影响大；其理性执行必然体现为买入时低位放量、卖出时高位放量。
- **B 类投资者**（噪音/短线投机者）：无事先方向判断、即时成交、稳定性差，对后续收益影响小。

报告进一步指出，A 类投资者无需事后预知局部高低点：从左侧看高位卖出自身会带来下行压力、低位买入自身会托升股价，因而形成**自适应的量价位置分布**。

### 2.2 核心公式：均价偏差（Average Price Bias, APB）

股票 $i$ 在第 $m$ 个统计区间（含 $T$ 个交易日或分钟 bar）的均价偏差定义为区间内等权平均 VWAP 与成交量加权 VWAP 之比的对数（原文 PDF 第 4 页公式）：

$$\mathrm{APB}_{i,m} = \ln\left(\frac{\frac{1}{T}\sum_{t=1}^{T} \mathrm{vwap}_{i,m}^{t}}{\frac{1}{\sum_{t=1}^{T} \mathrm{volu}_{i,m}^{t}}\sum_{t=1}^{T} \mathrm{volu}_{i,m}^{t}\cdot \mathrm{vwap}_{i,m}^{t}}\right)$$

其中 $\mathrm{vwap}_{i,m}^{t}$ 和 $\mathrm{volu}_{i,m}^{t}$ 均为复权调整后的均价与成交量。
- **经济含义**：若低价位成交量大（买压主导），则成交量加权均价低于算术均价，$\mathrm{APB} > 0$；若高价位成交量大（卖压主导），则 $\mathrm{APB} < 0$。
- **A 股分布特征**（PDF 第 4 页，`20100630–20190930`）：月度 APB 均值 `-1.03%`、中位数 `-0.65%`，**86.3% 的样本取值小于 0**，反映 A 股普遍存在高位放量、低位缩量现象（可能与处置效应有关）。

### 2.3 三个时间尺度构建口径（PDF 第 5 页）

| 因子名 | 内部 APB 计算窗口 | 外部平滑聚合 | 原研报数据频率 |
| :--- | :--- | :--- | :--- |
| `APB_1m` | 过去 1 个月（约 20–22 个交易日）整体计算单次 APB | 无额外滚动均值 | 日频复权 `vwap`, `volume` |
| `APB_5d` | 过去 5 个交易日滚动计算 APB | 过去 1 个月求均值 | 日频复权 `vwap`, `volume` |
| `APB_1d` | 当日内 **5 分钟 K 线**计算 APB（等权均价 / 成交量加权均价） | 过去 1 个月求均值 | 日内 5 分钟 K 线 |

> 原研报说明：日内成交量呈 U 型“volume smile”，分子按 smile 加权更合理，但实测差异不大，故采用等权加权简化。

### 2.4 原研报核验实证绩效（`2010.06–2019.09`，PDF 图 3 & 图 14）

#### （1）全市场及宽基指数表现（PDF 第 6–7 页图 3，月度 10 分组）

| 因子 | 样本空间 | 原始 RankIC | 原始 IC_IR | 原始 t | 中性化 IC | 中性化 IC_IR | 中性化 t | 多空月收益 | 夏普率 | 月胜率 | 最大回撤 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `APB_1m` | 中证全指 | 7.22% | 2.66 | 8.10 | 7.34% | 3.92 | 11.91 | 1.76% | 2.49 | 77.48% | -8.99% |
| `APB_1m` | 沪深300 | 7.42% | 1.81 | 5.50 | 5.21% | 2.44 | 7.43 | 1.35% | 1.66 | 66.67% | -11.99% |
| `APB_1m` | 中证500 | 6.47% | 2.22 | 6.75 | 5.22% | 2.46 | 7.48 | 0.71% | 0.83 | 60.36% | -19.48% |
| `APB_1m` | 中证1000 | 7.56% | 3.08 | 9.36 | 7.14% | 3.64 | 11.08 | 1.58% | 2.01 | 75.68% | -14.22% |
| `APB_5d` | 中证全指 | 8.84% | 2.85 | 8.67 | 9.07% | 4.59 | 13.96 | 2.26% | 3.01 | 85.59% | -6.62% |
| `APB_5d` | 沪深300 | 8.28% | 1.88 | 5.73 | 6.50% | 2.99 | 9.08 | 1.59% | 1.87 | 64.86% | -15.06% |
| `APB_5d` | 中证500 | 8.03% | 2.46 | 7.47 | 7.37% | 3.25 | 9.88 | 1.39% | 1.55 | 72.07% | -15.37% |
| `APB_5d` | 中证1000 | 9.16% | 3.40 | 10.34 | 8.89% | 4.33 | 13.16 | 2.16% | 2.76 | 81.08% | -8.14% |
| `APB_1d` | 中证全指 | 8.17% | 3.67 | 11.15 | 7.87% | 4.87 | 14.82 | 2.31% | 3.48 | 87.39% | -10.28% |
| `APB_1d` | 沪深300 | 7.93% | 1.95 | 5.94 | 5.74% | 2.73 | 8.31 | 1.23% | 1.54 | 67.57% | -10.87% |
| `APB_1d` | 中证500 | 7.83% | 2.92 | 8.88 | 7.67% | 3.76 | 11.44 | 2.19% | 2.50 | 79.28% | -12.55% |
| `APB_1d` | 中证1000 | 8.23% | 3.41 | 10.36 | 7.86% | 4.17 | 12.67 | 2.39% | 3.07 | 84.68% | -11.23% |

- **多空分解特征**（图 4–6）：三者空头端（G0 年化 -12%、-16%、-20%）贡献明显强于多头端（G9 年化 6%、7%、5%–8%），与典型技术/情绪类 Alpha 一致。
- **剔除常见大类因子后的残差表现**（PDF 第 11 页图 14，中证全指行业市值中性化）：
  - `APB_1m`：IC `1.71%`，IC_IR `1.34`，t `4.08`，多空月收益 `0.48%`，夏普 `0.90`，胜率 `65.77%`，最大回撤 `-10.70%`
  - `APB_5d`：IC `2.40%`，IC_IR `1.85`，t `5.61`，多空月收益 `0.75%`，夏普 `1.41`，胜率 `69.37%`，最大回撤 `-8.32%`
  - `APB_1d`：IC `5.01%`，IC_IR `4.77`，t `14.51`，多空月收益 `1.65%`，夏普 `3.22`，胜率 `85.59%`，最大回撤 `-7.19%`
- **因子相关性**（PDF 图 10–11，Spearman）：`APB_1m` 与 `APB_5d` 因子值相关 `0.692`（IC 相关 `0.768`）；`APB_1d` 与 `APB_1m`/`APB_5d` 因子值相关仅 `0.213`/`0.372`（IC 相关 `0.228`/`0.466`），具备显著增量独立性。双变量分层显示，经 `APB_5d` 分层后 `APB_1m` 仅剩 `0.28%*`，而经 `APB_1m` 分层后 `APB_5d` 仍达 `1.24%***`。

### 2.5 QuantsPlaybook 复现结果与关键代码/前视 Bug 审计

复现 Notebook（`2014-01-02` 至 `2019-12-31`，日频 `alphalens` `periods=(1,)`、`quantiles=5`、无中性化、无手续费）原始输出 IC 为：`apb_1d` 均值 `0.0263`（日频 IC_IR `0.341`，胜率 `67.46%`），`apb_5d` 均值 `0.0264`（IC_IR `0.264`），`apb_30d` 均值 `0.0044`（IC_IR `0.063`）。**代码审计发现以下严重缺陷**：

1. **频率与 VWAP 口径严重偏离研报**：Notebook 将 `APB_1d` 的 5 分钟 K 线改为 **30 分钟 K 线**（Cell 5），且将 1 个月均值改为 **30 日滚动**；`CalFunc.py` 中的 `cal_vwap` 用 `np.average(df['close'], weights=df['volume'])` 在 5 日/30 日窗口上二次滚动平滑替代当日真实 `money / volume`，导致 `apb_30d` 严重滞后失真（多空夏普为负 `-1.97`）。
2. **`Get_Tvalue` 严重 Bug（Cell 16）**：返回 `res.tvalues[0]`（**截距项 `const` 的 t 值**），而非因子斜率 `res.tvalues[1]`，导致打印的 `|t|均值` 虚高至 `11.24–28.07`。
3. **`GetRisk` 年化收益计算错误（Cell 16）**：写作 `(f_cum.iloc[-1] - 1)**(250. / len(f_cum)) - 1`，先减 1 再乘方；当 Q1 累计收益为负时返回 `NaN`，累计收益为正时严重扭曲年化收益率与夏普。
4. **幸存者偏差 / 前视风险（Cell 4）**：`security_list = get_index_stocks('000002.XSHG') + get_index_stocks('399107.XSHE')` 未传入历史 `date` 参数，取的是拉取当日最新成分股。
5. **命名与安全隐患（`CalFunc.py`）**：`trade_day = df['paused'].sum()` 实际统计的是停牌天数而非交易天数；`rolling_apply` 使用 `as_strided(..., writeable=True)` 存在内存安全隐患；`Cal_APBN` 定义后未被调用，`load_factor` 中 `.rolling(30).mean()` 默认 `min_periods=30`，比文档声明的 `>=15` 天更严格。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)
- **适用评级**：`native`（原生适用）。建议修复 `CalFunc.py` 直接采用真实日度 `vwap = amount / volume`（复权口径），`APB_1d` 恢复 5 分钟 K 线（48 根/日）并在横截面做行业+对数市值中性化；优先将正交残差极强的 **`APB_1d`**（剔除风格后仍具 IC `5.01%`、IR `4.77`）纳入中证 500/1000 指增因子库。需注意 A 股做空受限，而因子空头贡献大于多头，多头指增实盘中应侧重用于**负向剔除高卖压股票**（回避 G0 组）。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)
- **可直接用于分钟/日频 CTA**：`APB_1d`（基于 1m/5m K 线，日内成交量加权均价 vs 等权均价）与 `APB_5d`（基于日频结算/成交均价与成交量）**均可零改造成本直接用于商品期货、股指期货、国债期货**的截面强弱排序或单品种时序择时。商品期货天然支持双向交易，恰好能完整捕获 APB 更强的空头端收益（G0 端高位放量派发后下跌）。迁移要点：① 使用连续复权主力合约价格（消除换月跳空）；② 夜盘品种需将夜盘+白盘视作完整交易日，或分开度量夜盘 APB 与日盘 APB；③ 期货日频 `amount / (volume * multiplier)` 可精确得到真实 VWAP，切忌如复现代码般用 `close` 近似。
- **可用 500ms 五档快照近似替代 L3**：本因子不依赖 L3 逐笔委托队列，完全不需要 500ms 快照；若在日内超短周期（如 15–30 分钟）构造高敏 `APB_micro`，可用 500ms 快照增量成交额/增量成交量精确计算分钟内真实 VWAP，进一步捕捉机构 TWAP/VWAP 拆单引发的低位承接/高位派发。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市/执行 (`hft_maker`)
- **状态变量映射**：滚动窗口 APB 可映射为微观**成交价偏态/存货压力指标** $\mathrm{APB}_{W} = \ln(\overline{P}_{W}^{\text{time}} / \mathrm{VWAP}_{W}^{\text{vol}})$。当 $\mathrm{APB}_W \ll 0$（近期成交量集中于窗口高位、价格开始回落）时，提示大单主动派发压力增大，应下调买一报价、收窄卖一挂单或提前削减多头库存；反之可适度上移报价。
- **延迟/撤单/库存控制**：在执行算法（TWAP/VWAP）中，APB 可作为事后 TCA 监控指标——机构买入执行若实现正 APB（均价低于算术均价），表明执行具备“逢低吸纳”正滑点优势；做市商需避免在高卖压（$\mathrm{APB}_W < 0$ 且伴随下跌动能）阶段被动接单成为 A 类卖方的流动性对手方。

### 3.4 可直接落地的候选因子/信号表达式清单
1. `APB_1m = log(ts_mean(vwap, 21) / (ts_sum(vwap * volume, 21) / ts_sum(volume, 21)))`（方向 `+1`，日频，月度买卖压）
2. `APB_5d = ts_mean(log(ts_mean(vwap, 5) / (ts_sum(vwap * volume, 5) / ts_sum(volume, 5))), 21)`（方向 `+1`，日频，5 日买卖压月均）
3. `APB_1d = ts_mean(log(intraday_mean(vwap_5m) / (intraday_sum(vwap_5m * vol_5m) / intraday_sum(vol_5m))), 21)`（方向 `+1`，5m 聚合日频，独立性最强）
4. `APB_1d_orth = cs_resid(APB_1d, [industry, log_mktcap, val, prof, growth, illiq, rev, lottery])`（方向 `+1`，剔除风格后的纯买压残差）
