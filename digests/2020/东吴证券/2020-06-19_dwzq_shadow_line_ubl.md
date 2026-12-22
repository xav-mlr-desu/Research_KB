---
schema_version: '2.0'
doc_id: gh_qp_dwzq_shadow_ubl_2020
title: 上下影线，蜡烛好还是威廉好？——“技术分析拥抱选股因子”系列研究（二）（含 QuantsPlaybook 复现审计）
source_type: broker_pdf
institution: 东吴证券
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: 技术分析拥抱选股因子系列研究
authors:
- 高子剑
- 沈芷琦
report_date: '2020-06-19'
year: '2020'
publish_date: '2020-06-19'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- futures_commodity
- futures_index
- etf_lof
- convertible_bond
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: direct
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- technical_morphology
- index_enhancement
economic_l1:
- volatility_higher_moments
- reversal_mean_reversion
economic_l2:
- range_amplitude
- intraday_overnight_reversal
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2020/东吴证券/2020-06-19_dwzq_shadow_line_ubl.md
abstract: 东吴证券“技术分析拥抱选股因子”系列第二篇，将传统蜡烛图上下影线（以 max/min(O,C) 为基准）与威廉指标上下影线（以 Close 为基准）转化为月频横截面选股因子，核心发现呈现鲜明互补：蜡烛图上影线标准差（蜡烛上_std，年化 ICIR -1.78、5 分组多空 IR 1.64）显著优于蜡烛下影线，而威廉下影线均值（威廉下_mean，年化 ICIR -1.73、多空 IR 1.43）恰好弥补蜡烛下影线短板。将二者分别市值中性化并标准化后等权合成为综合因子 UBL，在全 A 股（2009-01~2020-04）录得月均 IC -0.034、RankIC -0.055、年化 ICIR -2.47、RankICIR -2.76，5 分组多空年化 15.86%、IR 2.29、月胜率 73.53%、最大回撤 3.68%；经 Barra+申万行业中性化后的纯净 UBL 仍保年化 ICIR -2.75、多空年化 11.30%、IR 1.96、月胜率 77.94%。QuantsPlaybook 2013–2020 复现验证了纯净 UBL 方向稳健（月 IC -0.028, t=-4.46, 多空年化 8.98%, 夏普 1.32），但代码审计检出 7 项工程缺陷（含 benchmark 错位 1 个月、除零 inf 污染整月均值/标准差、首次收益丢弃及 fillna(0) 回归失真等）。
---

# 上下影线，蜡烛好还是威廉好？——“技术分析拥抱选股因子”系列研究（二）（含 QuantsPlaybook 复现审计）

## 1. 元数据与来源说明

- **报告标题**：上下影线，蜡烛好还是威廉好？——“技术分析拥抱选股因子”系列研究（二）
- **作者与机构**：高子剑（S0600518010001）、沈芷琦，东吴证券研究所
- **发布日期**：`2020-06-19`
- **来源仓库**：`hugo2046/QuantsPlaybook`
- **本地路径**：
  - PDF：`raw_sources/github/track_b/QuantsPlaybook/B-因子构建类/上下影线因子/参考/20200619-东吴证券-“技术分析拥抱选股因子”系列研究（二）：上下影线，蜡烛好还是威廉好？.pdf`（16 页）
  - 代码：`raw_sources/github/track_b/QuantsPlaybook/B-因子构建类/上下影线因子/py/上下引线因子.ipynb`（53 cells）
- **核验口径**：通读全部 16 页 PDF，并逐行审计 53 个 Notebook Cells 与全部 HTML 实跑表格输出。

---

## 2. 因子构造方法与精确数学公式

### 2.1 两套影线定义及日频标准化

1. **传统蜡烛图定义（以实体边界 $\max/\min(O, C)$ 为基准）**：
   $$U^{\text{candle}}_t = H_t - \max(O_t, C_t), \qquad L^{\text{candle}}_t = \min(O_t, C_t) - L_t$$
2. **威廉指标定义（Larry Williams 1973，以收盘价 $C_t$ 为基准）**：
   $$U^{\text{will}}_t = H_t - C_t, \qquad L^{\text{will}}_t = C_t - L_t$$
   - **经济学直觉**：当低开低走或跳空高开回落时，收盘价更能反映尾盘多空决胜结果（例如 2020-01-23 上证指数呈现长蜡烛下影线，但 $H-C \gg C-L$ 威廉指向强卖压，次日大跌 7.72%）。
3. **消除股价量纲的 5 日移动均值标准化**：
   对任意原始影线 $S_t \in \{U^{\text{candle}}_t, L^{\text{candle}}_t, U^{\text{will}}_t, L^{\text{will}}_t\}$：
   $$\widetilde{S}_t = \frac{S_t}{\frac{1}{5}\sum_{k=1}^{5} S_{t-k}}$$
   （注：若过去 5 日分母为 0 须做平滑保护或置缺失，防止一字涨跌停触发除零无穷大。）
4. **月频聚合与 UBL 综合因子**：
   - 每月末回溯过去 **20 个交易日**，分别计算 $\widetilde{S}_t$ 的均值（`*_mean`）与标准差（`*_std`），共得 8 个基础候选因子；
   - 取蜡烛系最优的 **`蜡烛上_std`**（卖压波动率，越低越好）与威廉系最优的 **`威廉下_mean`**（买气均值，越低越好——注：高下影线买气实证在 A 股表现为反转/多空激烈博弈负收益），分别做**市值中性化**与**横截面 Z-Score 标准化**后等权相加：
     $$\text{UBL}_i = \operatorname{ZScore}\!\left(\operatorname{Desize}(\text{蜡烛上\_std}_i)\right) + \operatorname{ZScore}\!\left(\operatorname{Desize}(\text{威廉下\_mean}_i)\right)$$
   - 方向：**负向因子（做多最小组 G1，做空最大组 G5）**。

---

## 3. 研报实证绩效 vs QuantsPlaybook 复现对比

### 3.1 东吴证券原研报绩效（全 A 股，`2009-01-01 ~ 2020-04-30`，月频 5 分组）

| 因子 | 月均 IC | 月均 RankIC | 年化 ICIR | 年化 RankICIR | 多空年化收益 | 多空 IR | 月胜率 | 最大回撤 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `蜡烛上_std` | `未报告` | `未报告` | `-1.78` | `未报告` | `8.04%` | `1.64` | `68.38%` | `未报告` |
| `威廉下_mean` | `未报告` | `未报告` | `-1.73` | `未报告` | `12.04%` | `1.43` | `68.38%` | `未报告` |
| **综合因子 `UBL`** | **`-0.034`** | **`-0.055`** | **`-2.47`** | **`-2.76`** | **`15.86%`** | **`2.29`** | **`73.53%`** | **`3.68%`** |
| **纯净 `UBL`（Barra+SW1 中性）** | **`-0.026`** | **`-0.036`** | **`-2.75`** | `未报告` | **`11.30%`** | **`1.96`** | **`77.94%`** | **`4.75%`** |
| 沪深 300 成分股（UBL） | `未报告` | `未报告` | `未报告` | `未报告` | `7.79%` | `0.76` | `未报告` | `未报告` |
| 中证 500 成分股（UBL） | `未报告` | `未报告` | `未报告` | `未报告` | `11.51%` | `1.41` | `未报告` | `未报告` |

### 3.2 QuantsPlaybook 复现绩效（全 A 股，`2013-01 ~ 2020-12`，96 个月，聚宽数据）

| 复现因子 | 月均 IC | 月度 ICIR（非年化） | $t$-stat | 多空年化 (G1−G5) | 多空年化波动 | 多空夏普 | 多空最大回撤 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Upper_shadow_std` | `-0.0349` | `-0.6567` | `-6.4342` | `9.98%` | `5.15%` | `1.90` | `-2.98%` |
| `Williams_lower_shadow_mean` | `-0.0487` | `-0.6286` | `-6.1589` | `11.18%` | `8.64%` | `1.29` | `-12.04%` |
| 综合 `UBL` | `-0.0439` | `-0.4774` | `-4.6772` | `9.33%` | `10.63%` | `0.90` | `-16.70%` |
| **纯净 `resid_ubl`**（10 风格+SW1） | **`-0.0280`** | **`-0.4550`** | **`-4.4580`** | **`8.98%`** | **`6.77%`** | **`1.32`** | **`-7.57%`** |

- **复现关键发现**：(1) UBL 与市值相关 `-27.89%`、非线性市值 `+18.91%`、盈利 `-14.12%`、杠杆 `-11.83%`、BP `-10.62%`、残差波动 `+9.00%`；(2) 在 2013–2020 区间内，多头端出现轻微非单调（纯净 UBL G2 年化 `14.59%` 略高于 G1 `13.28%`，G5 为 `4.82%`），且 2020 年单年出现明显回撤，提示主要 Alpha 源自空头端避雷高影线高博弈股，与纯净中性化后的低波动稳健多空（夏普从 `0.90` 升至 `1.32`，回撤从 `-16.70%` 缩至 `-7.57%`）形成鲜明对比。

---

## 4. QuantsPlaybook 逐行代码审计（7 项缺陷）

1. **除零 `inf` 污染整月聚合（Cell 14 & Cell 17）**：`upperShadow / upperShadow.rolling(5).mean().shift(1)` 在连板一字股上分母为 `0` 产出 `inf`，而 `prepare_data` 在 `calcDailyFactor` 先对 20 日做 `.mean()/.std()`，直到 Cell 17 才调用 `.replace(np.inf, np.nan)`——这意味着 20 天里只要有 1 天出现 `inf`，整只股票当月因子全部报废！应先将日频 `inf` 截断/置 `NaN` 再做月度聚合。
2. **基准收益率错位 1 个月（Cell 14 `add_benchmark`）**：`G1..G5` 索引日期为月末 `tradeDate` 但数值是**下月前瞻收益 `next_ret`**，而基准用 `benchmark['close'].pct_change().fillna(0)` 计算的是**上月到本月的滞后收益**，导致每期 `benchmark` 与组合错位整整 1 个月，直接污染所有 `IR` 与 `Alpha`！
3. **首月收益遭静默丢弃（Cells 19/27/35/50）**：先将收益率复利为 `ublCum`，再把 `ublCum.pct_change()` 传给 `Strategy_performance`，白白把 `2013-01-31` 首月收益置为 `NaN` 丢弃。
4. **`information_ratio` 漏乘年化系数 $\sqrt{12}$ 且格式化错误**：Cell 11 `information_ratio` 直接返回单月 `mean/std`，并和夏普比率一起套用 `.format('{:.2%}')`（导致夏普 `1.32` 错印为 `132.05%`）。
5. **回归缺失值暴力填 0 且无显式截距（Cell 46–48）**：`data_all = data_all.fillna(0)` 将缺失的 Barra 风格与行业哑变量全部填 0（作者注释亦承认“不太严谨”），对无行业归属股票导致无截距回归。
6. **风格因子数量文档与代码不符**：Cell 43 Markdown 写“11 个风格”，Cell 39 实际只取了 10 个聚宽风格因子；且 `get_desize` 用原始 `market_cap` 而非 `ln(market_cap)` 中性化。
7. **2020 年单年失效未做费率检验**：全篇零手续费零滑点回测，未检验换手率及实盘冲击成本。

---

## 5. 跨资产迁移评估

- **A 股选股 (`cn_equity`: `native`)**：极低计算门槛的纯日频 OHLC 量价残差因子，与传统换手/反转/残差波动存在低到中度相关，**纯净 UBL** 可直接作为 `Ashare_LFT` 候选池补充特征（务必先在日频层面修复 `0/0` 与除零保护，并采用 `ln(market_cap)` + 行业中性化）。
- **商品/股指期货 (`futures_commodity` / `futures_index`: `direct`)**：期货日 K 线同样存在极端上/下影线反映的日内插针止损与多空博弈强度；建议在截面品种池上检验 20 日标准化上/下影线均值与标准差（警惕连续合约换月跳空对 `O/C` 影响，威廉口径因仅用 `H/L/C` 对跳空天然更免疫！）。
- **可转债 / ETF (`convertible_bond` / `etf_lof`: `direct`)**：可转债日内 T+0 爆炒常伴随极长上影线与剧烈卖压波动，**`蜡烛上_std` + `威廉下_mean`** 避雷高炒作转债具备极强直觉适配性。
