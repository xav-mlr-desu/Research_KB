---
schema_version: '2.0'
doc_id: gh_qp_str_salience
title: 凸显理论因子全景：STR、STV/STT2 与“草木皆兵”惊恐因子（广发/招商/方正 & Cosemans-Frehen 2021）
source_type: broker_pdf
institution: 广发证券
institution_type: sellside_broker
source_channel: github_quantsplaybook
series: 行为金融研究系列之七 / 青出于蓝系列之四 / 多因子选股系列研究之八
authors:
- 张钰东
- 安宁宁
- 罗军
- 任瞳
- 麦元勋
- 李世杰
- 曹春晓
- Mathijs Cosemans
- Rik Frehen
report_date: '2023-03-23'
year: '2023'
publish_date: '2023-03-23'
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
- convertible_bond
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: adapt_needed
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: direct
  options: unassessed
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- quant_fundamental
- index_enhancement
economic_l1:
- behavioral_crowding
- reversal_mean_reversion
economic_l2:
- disposition_cgo_salience
- herding_attention_noise
- extreme_return_reversal
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- price_intraday_1m
- order_flow_tiered
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
- statistical_econometric
- tree_boosting
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2023/广发证券_招商证券_方正证券/2023-03-23_gh_qp_str_salience_salience_theory_str_stv.md
abstract: 综合核验 QuantsPlaybook 凸显理论文件夹内 3 篇头部券商深度（广发 2023-03-23 价量 STV/STT2、招商 2022-12-14 STR、方正 2022-12-13“草木皆兵”惊恐因子）与奠基文献 Cosemans & Frehen (2021, JFE)。精准记录各版本公式差异、券商实证 IC/年化收益，并揭露复现代码 core.py 中将时序排序误写为截面排序等关键 Bug。
---

# 凸显理论因子全景：STR、STV/STT2 与“草木皆兵”惊恐因子（广发/招商/方正 & Cosemans-Frehen 2021）

## 1. 元数据与来源说明

本目录汇总了行为金融**凸显理论（Salience Theory, BGS 2012; Cosemans & Frehen 2021）**在 A 股落地的 3 篇代表性卖方金工报告及 2 篇海外学术原文：

1. **广发证券**（2023-03-23，30 页）：《凸显理论之 A 股“价”“量”应用——行为金融研究系列之七》，张钰东（S0260522070006）、安宁宁（S0260512020003）、罗军（S0260511010004）
2. **招商证券**（2022-12-14，21 页）：《行为金融新视角——“凸显性收益”因子 STR（“青出于蓝”系列研究之四）》，任瞳（S1090519080004）、麦元勋（S1090519090003）、研究助理李世杰
3. **方正证券**（2022-12-13，18 页）：《显著效应、极端收益扭曲决策权重和“草木皆兵”因子——多因子选股系列研究之八》，曹春晓（S1220522030005）
   > **文件名勘误**：文件夹内文件名为 `20221213_方大证券_...pdf`，经核验 PDF 封面确为**方正证券**研究所。
4. **学术原文**：Mathijs Cosemans & Rik Frehen (2021), *Salience theory and stock prices: Empirical evidence*, **Journal of Financial Economics**（24 页，2020-04-13 录用）；附带 `SalientStocksFMA2017.pdf`。
- **开源复现仓库**：`https://github.com/hugo2046/QuantsPlaybook`（路径：`B-因子构建类/凸显理论STR因子/`）
- **核验代码**：`凸显度因子.ipynb`、`scr/core.py`、`scr/qlib_workflow.py`

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 经典 STR（Cosemans & Frehen 2021 / 招商证券 2022）

核心思想：投资者在横向对比中过度关注相对市场平均最“凸显”的收益状态（涨势凸显→高估→未来低收益；跌势凸显→低估→未来高收益）。

1. **凸显性函数**（$\theta=0.1$，满足排序性、敏感性递减与反射性）：
   $$\sigma(r_{i,s}, \bar{r}_s) = \frac{|r_{i,s} - \bar{r}_s|}{|r_{i,s}| + |\bar{r}_s| + \theta}$$
2. **凸显决策权重**（对单只股票过去一个月 $S\approx 20$ 个交易日的 $\sigma_{i,s}$ **按时序降序排名** $k_{i,s}\in\{1,\dots,S\}$，1 为最凸显；默认 $\delta=0.7$，客观概率 $\pi_s=1/S$）：
   $$\omega_{i,s} = \frac{\delta^{k_{i,s}}}{\sum_{s'=1}^S \delta^{k_{i,s'}}\,\pi_{s'}}$$
3. **凸显性收益因子 STR**（负向因子：STR 越高未来收益越低）：
   $$\text{STR}_{i,t} = \text{cov}(\omega_{i,s}, r_{i,s}) = \frac{1}{S}\sum_{s=1}^S \omega_{i,s} r_{i,s} - \bar{r}_i$$

> **代码级 Bug 预警（必须修正）**：经核验 `scr/core.py` 中 `calc_weight()` 函数：
> ```python
> rank: pd.DataFrame = sigma.rank(axis=1, ascending=False)
> ```
> 该写法在宽表（行=日期、列=股票）上执行了 **`axis=1` 截面排名**，违背了 Cosemans & Frehen (2021) Eq.(3) 按单只股票过去 $S$ 天做 **时序排名**（`axis=0` rolling rank）的原始数学定义！此外，`凸显度因子.ipynb` 中 `STR = w.rolling(20).cov(pct_chg)` 实际上计算的是截面排名的权重与收益的滚动协方差。正式落地时务必改为单股票 20 日窗口内时序排序。

### 2.2 广发证券 2023：“价”“量”双视角改造（STT / STT2 / STV）

针对 A 股涨跌停截尾与高换手散户特征，“量”往往比“价”更准确反映投资者注意力：

1. **成交视角凸显因子 STT 与 STT2**（$v_{i,s}$ 为换手率，$\bar{v}_s$ 为当日截面均值）：
   $$\sigma(v_{i,s}, \bar{v}_s) = \frac{|v_{i,s} - \bar{v}_s|}{|v_{i,s}| + |\bar{v}_s| + \theta}$$
   $$\text{STT}_{i,t} = \text{cov}(\tilde{\omega}^v_{i,s}, r_{i,s}), \qquad \text{STT2}_{i,t} = \text{cov}(\tilde{\omega}^v_{i,s}, v_{i,s})$$
   其中 STT2 全部环节以换手率代理，反映异常放量状态的凸显程度（负向因子）。

2. **涨跌停截尾换手凸显因子 STV**（参考何家璇等 2022）：
   $$\sigma(\text{turnover}_{i,s}, r_{i,s}) = \begin{cases} |r_{i,s}| \times 1000, & |r_{i,s}| \ge X \\ \text{turnover}_{i,s}, & |r_{i,s}| < X \end{cases}, \qquad \text{STV}_{i,t} = \text{cov}(\omega_{i,s}, r_{i,s})$$
   > *代码注记*：广发 PDF 与 Markdown 公式均写为 `× 1000`，而 `凸显度因子.ipynb` Cell 22 `get_stv_feature()` 写为 `If(Abs($close/Ref($close,1)-1)>=0.1, abs_ret*100, $turnover_rate)`（阈值取 `0.1`，系数为 `100`）；由于 A 股日换手率小数制下一般 $<1$，`×100` 同样满足优先排在最前，但若以百分数制存换手率（如 15.0），则必须放大至 `×1000` 以上。

### 2.3 方正证券 2022：“原始惊恐”与“草木皆兵”因子

将凸显度（惊恐度）直接作为收益加权系数，构建均值与波动率复合反转因子：
- **惊恐度**：$\sigma_{i,d} = \frac{|r_{i,d} - r_{m,d}|}{|r_{i,d}| + |r_{m,d}| + 0.1}$（$r_{m,d}$ 取中证全指，Notebook 复现取沪深 300）。
- **加权决策分**：$S_{i,d} = \sigma_{i,d} \cdot r_{i,d}$
- **原始惊恐合成**（过去 20 日等权合成，负向因子）：
  $$\text{PanicAvg}_{i,t} = \text{MA}_{20}(S_i), \quad \text{PanicStd}_{i,t} = \text{STD}_{20}(S_i), \quad \text{Panic}_{i,t} = \frac{1}{2}(\text{PanicAvg}_{i,t} + \text{PanicStd}_{i,t})$$
- **方正三类进阶权重改进（合成“草木皆兵”因子）**：
  1. **波动率加剧**：额外乘以当日 1 分钟收益率标准差；
  2. **个人投资者交易占比**：额外乘以 Wind 定义单笔成交 $<4$ 万元买卖金额均值占总成交额比（依赖逐笔/分档成交数据）；
  3. **注意力衰减**：以 $\max(\sigma_{i,d} - \frac{\sigma_{i,d-1}+\sigma_{i,d-2}}{2},\, \text{NaN})$ 替换原始惊恐度（保留至少 5 条有效观测）。

### 2.4 各券商与复现结果对比（原文核验）

| 来源 / 因子 | 股票池与样本区间 | 均值 IC / RankIC | ICIR / t 值 | 胜率 | 多空/多头年化收益 | 最大回撤 / IR |
|---|---|---:|---:|---:|---:|---:|
| **招商 STR**（表 4） | 全 A（2007/02–2022/11，月频） | IC `-0.065` | ICIR `-0.678` / t `-9.348` | IC 胜率 `76.32%` | 多头 `17.14%`（超额 `12.05%`） | 未报告 |
| **招商 STR**（表 5/摘要） | 沪深 300 / 中证 500 | IC `-0.048` / `-0.051` | t `-4.67` / `-6.69` | 未报告 | 多头 `10.84%` / `10.61%`（超额 `7.7%` / `3.59%`） | 未报告 |
| **广发 STT2**（摘要） | 全市场剔科创等（2010–2023/02，月频） | IC `-8.1%` | ICIR `-1.14` | IC 胜率 `86.7%` | 年化 `33.0%`（胜率 `79.7%`） | IR `3.43` |
| **广发 STV**（摘要） | 全市场剔科创等（2010–2023/02，月频） | IC `-7.3%` | ICIR `-1.18` | IC 胜率 `91.1%` | 年化 `22.8%`（胜率 `77.2%`） | IR `2.42` |
| **广发 STT2+STV 等权**（摘要） | 全市场剔科创等（2010–2023/02，月频） | IC `-9.6%` | ICIR `-1.37` | IC 胜率 `92.4%` | 年化 `36.2%`（胜率 `81.0%`） | IR `3.36` |
| **方正“草木皆兵”**（月频） | 全 A | RankIC `-8.90%` | RankICIR `-4.54` / t `-13.12` | 月度胜率 `85.71%` | 年化 `32.50%`（波动 `8.29%`） | IR `3.92` / MDD `4.05%` |
| **方正“草木皆兵”**（3.7 周频） | 全 A | 未报告 | 未报告 | 未报告 | 多头 `39.81%` / 多空 `58.79%` | 未报告 |
| **方正“草木皆兵”**（宽基，图表 18） | 沪深300 / 中证500 / 中证1000 | RankIC `-3.86%` / `-5.67%` / `-7.75%` | RankICIR `-1.63` / `-2.55` / `-3.92` | 68.64% / 68.64% / 75.26% | 超额 `7.42%` / `9.74%` / `10.15%` | IR `1.39` / `1.61` / `2.83` |
| **Notebook GBDT 复合**（STR+STV+PanicAvg+PanicStd） | 测试集 2020/01–2023/02 | IC `0.0148` / RankIC `0.0465` | ICIR `0.118` / RankICIR `0.381` | 未报告 | 扣费超额年化 `7.44%`（无费 `17.41%`） | 扣费 IR `0.489` / MDD `-49.7%` |

*(注：Notebook GBDT 测试使用 `core.py` 存在截面 rank bug 的 `STR`/`STV` 且为日频调仓，扣费后大幅衰减。)*

---

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)
- **最高优先级落地因子**：**广发 STT2 + STV 等权合成** 与 **方正“草木皆兵”（纯量价版：波动率加剧 + 注意力衰减）** 在 A 股全市场及中证 500/1000 中均具备极高的 RankIC 与月度胜率，且与传统 Barra 因子正交度高（主要与残差波动率、流动性存在中等相关，实盘建议行业+市值+20日反转中性化）。
- **换手控制**：周频收益显著高于月频，但双边换手成本敏感；在指数增强中适合通过周度微调仓或与中长周期基本面因子复合降低换手。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)
- **可直接用于分钟/日频 CTA**：**截面 STR / STT2 / PanicAvg 可直接迁移至商品期货截面多空（~30-50 品种）！**
  - **STR**：用品种日收益 $r_{i,s}$ 对比商品指数等权平均 $\bar{r}_s$，计算 20 日凸显权重与收益协方差；极端暴涨凸显的品种容易在后续 1~2 周面临投机过热回调（做空），暴跌凸显的品种面临恐慌修复（做多）。注意需先对各品种收益率做波动率归一化（除以 $\sigma_{i,60}$），避免天然高波动品种（如纯碱/原油）长期霸榜。
  - **STT2**：用日换手替代指标（`volume / open_interest` 或 `volume / MA60(volume)`）构造纯成交量凸显因子，捕捉商品资金情绪拥挤与短期见顶。
  - **STV 适配**：将 10% 涨跌停阈值替换为对应品种当日涨跌停板幅度（`limit_ratio * 0.9`）。
- **股指/国债期货**：截面标的极少（仅 3~4 个品种），不适合做截面 STR，但可在**时序维度**用滚动过去 20 日“惊恐收益/惊恐波动”识别短期恐慌超跌反转点（`adapt_needed`）。
- **可用 500ms 五档快照近似替代 L3**：除方正“个人投资者交易占比（单笔 $<4$ 万）”外，其余 STR/STT2/STV/波动率加剧/注意力衰减均**不依赖 L3**；若想在期货上近似替代散户交易占比，可用 **1m 级别小单成交均值或低成交额高笔数占比（若有成交笔数快照）** 粗略代理，或用 500ms 快照合成的 1m 实现波动率替代分钟波动率。
- **依赖逐笔委托无法直接复现**：方正“草木皆兵”中仅 **个人投资者交易占比子项** 依赖 Wind 资金流/L3 逐笔成交单笔金额切分（$<4$ 万元），其余全部子项均可用 OHLCV + 1m Bar 完整复现。

### 3.3 高频做市/执行 (`hft_maker`)
- **微结构注意力/拥挤映射**：在单品种高频流上，把日频收益替换为 **最近 $S=20\sim 60$ 根 1s/5s bar 收益率**，市场基准替换为 **同板块主力合约或长期均值 0**，实时计算 **“惊恐度加权收益”** $\text{Panic}_{t} = \text{mean}(\sigma \cdot r)$：
  - 当近期出现极少数大幅跳跃棒（高 $\sigma$ 且 $r \ll 0$），市场处于恐慌性市价抛售阶段 → 短期均值回归概率上升，但逆向选择风险极高；做市商应 **先放宽 bid 报价价差**、等待 $\text{PanicStd}$ 回落后逐步承接低位买单；
  - 执行算法（大单拆单 TWAP/VWAP）可利用 **STT2 异常放量凸显** 判断知情交易者入场窗口，主动降低成交参与率以避免市场冲击。

### 3.4 可直接落地的候选因子/信号表达式清单
1. `KB_gh_qp_str_salience_01_STR_RETURN`：`ts_cov(salience_weight(abs(ret - market_ret) / (abs(ret) + abs(market_ret) + 0.1), window=20, delta=0.7), ret, 20)`（方向 `-1`；务必对每只股票在 20 日窗口内做时序排名！）
2. `KB_gh_qp_str_salience_02_STT2_TURNOVER`：`ts_cov(salience_weight(abs(turnover - cs_mean(turnover)) / (abs(turnover) + abs(cs_mean(turnover)) + 0.1), window=20, delta=0.7), turnover, 20)`（方向 `-1`）
3. `KB_gh_qp_str_salience_03_STV_LIMIT_TURN`：`ts_cov(salience_weight(where(abs(ret) >= 0.1, abs(ret)*1000, turnover), window=20, delta=0.7), ret, 20)`（方向 `-1`）
4. `KB_gh_qp_str_salience_04_PANIC_COMP`：`0.5 * (ts_mean(abs(ret - market_ret) / (abs(ret) + abs(market_ret) + 0.1) * ret, 20) + ts_std(abs(ret - market_ret) / (abs(ret) + abs(market_ret) + 0.1) * ret, 20))`（方向 `-1`）
