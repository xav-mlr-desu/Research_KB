---
schema_version: '2.0'
doc_id: gh_qp_dwzq_pure_ivol
title: 寻找特质波动率中的纯真信息——剔除跨期截面相关性的纯真波动率因子
source_type: broker_pdf
institution: 东吴证券
institution_type: sellside_broker
source_channel: github_quantsplaybook
series: “波动率选股因子”系列研究（一）
authors:
- 高子剑
- 沈芷琦
report_date: '2020-05-28'
year: '2020'
publish_date: '2020-05-28'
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
  futures_commodity: adapt_needed
  futures_index: adapt_needed
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- index_enhancement
economic_l1:
- volatility_higher_moments
economic_l2:
- realized_vol_idiosyncratic
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- fundamental_pit
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2020/东吴证券/2020-05-28_gh_qp_dwzq_pure_ivol_decorr.md
abstract: 东吴证券针对波动率聚集导致的特质波动率（ID_Vol）跨期截面相关性与历史信息重复利用问题，提出将当期截面 ID_Vol 对过去 N=6 期滞后因子值做多期横截面多元回归取残差，构建纯真波动率因子 ID_Vol_deCorr。2005.01–2020.04 全 A 样本下，相邻两期截面相关系数由 0.38 降至 0.007；月度 IC 均值 -0.055、RankIC -0.077、年化 ICIR -2.16（传统因子 -1.78）；5 分组多空年化收益 18.89%、信息比率 2.17（传统 1.48）、月度胜率 78.26%、最大回撤 8.29%（传统 14.49%）。与换手率相关系数由 0.51 降至 0.41，正交换手后信息比率仍达 1.24（传统 0.61）。同时核验记录了 QuantsPlaybook 复现 Notebook 中将截面正交误写为时序回归的严重前视 Bug。
---

# 寻找特质波动率中的纯真信息——剔除跨期截面相关性的纯真波动率因子

## 1. 元数据与来源说明

- **报告标题**：“波动率选股因子”系列研究（一）：寻找特质波动率中的纯真信息——剔除跨期截面相关性的纯真波动率因子
- **作者与执业编号**：高子剑（S0600518010001）、沈芷琦
- **机构与类型**：东吴证券（`sellside_broker`）
- **发布日期**：`2020-05-28`
- **源代码仓与路径**：[QuantsPlaybook](https://github.com/hugo2046/QuantsPlaybook) → `B-因子构建类/剔除跨期截面相关性的纯真波动率因子/`
- **核验依据**：
  - 原始研报 PDF：`20200528-东吴证券-“波动率选股因子”系列研究（一）：寻找特质波动率中的纯真信息，剔除跨期截面相关性的纯真波动率因子.pdf`（15 页，`pdftotext` 全文提取并核对表 1–8 与公式）
  - 复现 Notebook：`py/波动率选股因子_特质波动率.ipynb`（47 个 cells，聚宽 `jqdata` 环境，区间 `2014-01-01` 至 `2020-10-30`，另扩展了简化版 `CH3_ID_Vol`）
- **学术参考文献**：Ang, Hodrick, Xing & Zhang (2006) *The Cross-Section of Volatility and Expected Returns*; Cont (2005) *Volatility Clustering in Financial Markets*.

## 2. 核心逻辑、精确公式与实现口径

### 2.1 传统特质波动率因子（`ID_Vol`）

每月末，对剔除 ST、停牌及上市不足 60 个交易日后的全部 A 股，回溯过去 20 个交易日做 Fama-French 三因子时序回归（PDF 第 4 页）：

$$r_{i,t} = \alpha_{i,t} + \beta_{i,t}\,\mathrm{MKT}_t + \eta_{i,t}\,\mathrm{SMB}_t + \lambda_{i,t}\,\mathrm{HML}_t + \varepsilon_{i,t}, \quad t=1,\dots,20$$

- $\mathrm{MKT}_t$：万得全 A 指数日收益率；
- $\mathrm{SMB}_t$：流通市值最小 1/3 与最大 1/3 组合（流通市值加权）日收益之差；
- $\mathrm{HML}_t$：PB 最低 1/3 与最高 1/3 组合（流通市值加权）日收益之差；
- 传统特质波动率：$\mathrm{ID\_Vol}_{i,m} = \mathrm{std}(\{\varepsilon_{i,t}\}_{t=1}^{20})$。

实测显示 `ID_Vol` 与 20 日市值中性化换手率 `Turn20` 平均月度相关系数达 **0.51**；正交化换手率后的残差 `ID_Vol_deTurn20`（$ID\_Vol_i = a + b\cdot Turn20_i + \xi_i$）选股效果急剧衰减。

### 2.2 核心创新：多期横截面去自相关（`ID_Vol_deCorr`）

受**波动率聚集**影响，`ID_Vol` 具有强跨期持续性（滞后 1 阶平均时序自相关 **0.33**，平均跨期截面相关 **0.38**；滞后 7 阶时序相关才降至 0.03，截面相关仍为 0.16）。每月选股若直接使用原始 `ID_Vol`，实际上反复利用了 $t-2, t-3, \dots$ 的过往信息。

东吴提出固定月度截面 $t$，将当期 `ID_Vol` 对过去 $N$ 期（基准 $N=6$）滞后因子值做**横截面多元线性回归**并取残差（PDF 第 9 页）：

$$\mathrm{ID\_Vol}_{i,t} = \nu + \theta_1\,\mathrm{ID\_Vol}_{i,t-1} + \theta_2\,\mathrm{ID\_Vol}_{i,t-2} + \cdots + \theta_N\,\mathrm{ID\_Vol}_{i,t-N} + \mu_{i,t}$$

$$\mathrm{ID\_Vol\_deCorr}_{i,t} = \mu_{i,t}$$

经该处理后（$N=6$），相邻两期平均时序自相关由 0.33 降至 **0.044**，平均跨期截面相关系数由 0.38 降至 **0.007**。本质上这是提取**特质波动率的新息/突发跳变（volatility innovation/shock）**：创新低波买入、突发高波卖出。

### 2.3 原研报核验实证绩效（`2005/01/01–2020/04/30`，PDF 表 2, 4, 5, 6, 7, 8）

#### （1）核心对比（全 A，5 分组，PDF 表 2 & 表 4）

| 因子 | IC 均值 | 年化 ICIR | 年化收益 | 年化波动 | 信息比率 | 月度胜率 | 最大回撤 | 与 Turn20 相关性 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 传统 `ID_Vol`（N=0） | -0.059 | -1.78 | 17.93% | 12.13% | 1.48 | 70.65% | 14.49% | 0.51 |
| `Turn20`（参考基准） | -0.071 | -1.99 | 23.89% | 13.72% | 1.74 | 69.57% | 12.70% | 1.00 |
| 纯真 `ID_Vol_deCorr`（N=6） | **-0.055**（RankIC -0.077） | **-2.16**（RankICIR -3.00） | **18.89%** | **8.70%** | **2.17** | **78.26%** | **8.29%** | **0.41** |
| `ID_Vol_deTurn20` | -0.030 | -1.05 | 6.08% | 9.95% | 0.61 | 59.78% | 17.70% | — |
| `ID_Vol_deCorr_deTurn20` | **-0.032** | **-1.47** | **9.25%** | **7.46%** | **1.24** | **67.93%** | **7.56%** | — |

#### （2）滞后阶数 $N$ 敏感性（PDF 表 5，未正交换手）

| 滞后阶数 $N$ | IC 均值 | 年化 ICIR | 年化收益 | 年化波动 | 信息比率 | 月度胜率 | 最大回撤 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0 | -0.0586 | -1.78 | 17.93% | 12.13% | 1.48 | 70.65% | 14.49% |
| 1 | -0.0538 | -2.02 | 17.48% | 9.77% | 1.79 | 76.63% | 9.97% |
| 3 | -0.0542 | -2.11 | 18.07% | 8.81% | 2.05 | 77.72% | 9.43% |
| **6** | **-0.0554** | **-2.16** | **18.89%** | **8.70%** | **2.17** | **78.26%** | **8.29%** |
| 12 | -0.0537 | -2.10 | 17.10% | 8.36% | 2.05 | 76.63% | 7.39% |
| 18 | -0.0550 | -2.17 | 18.96% | 8.80% | 2.15 | 76.63% | 7.13% |
| 24 | -0.0553 | -2.24 | 17.87% | 8.64% | 2.07 | 76.63% | 7.36% |

- **多空超额分解**（表 7）：改进主要来自**多头端大幅强化**——多头超额年化收益由 `5.41%` 升至 `6.80%`、IR 由 `0.87` 翻倍至 `1.61`、回撤由 `10.55%` 减半至 `5.01%`；空头超额 IR 由 `1.88` 升至 `2.22`。
- **换手代价**（第 5.3 节）：去自相关必然提高换手率——多头月度换仓率由 `57.39%` 升至 `80.32%`（`+22.93%`），空头由 `60.91%` 升至 `75.99%`（`+15.08%`）。
- **分域检验**（表 8，N=6）：沪深 300 多空 IR `0.33 → 0.61`（回撤 `27.72% → 19.79%`）；中证 500 IR `1.31 → 1.65`（回撤 `26.60% → 15.20%`）。2013 与 2020 前 4 月传统因子多空为负（`-1.64%`, `-3.43%`），纯真因子均为正（`+2.84%`, `+3.76%`）。

### 2.4 QuantsPlaybook 复现结果与严重代码 Bug 审计

复现 Notebook（`2014-01-01` 至 `2020-10-30`，使用简化 10 分组总市值/BM FF3）得到月度 IC 均值：`ID_Vol = -0.112`（Risk-Adj IC `-0.864`）、`ID_Vol_deCorr = -0.095`（Risk-Adj IC **`-0.922`**）、`CH3_ID_Vol = -0.109`（Risk-Adj IC `-0.777`）。**审计发现以下严重缺陷**：

1. **严重前视与维度错误（Cell 15 `get_idvol_deturn20`）**：代码中 `for code in stocks: sm.OLS(factor.loc[:, x], sm.add_constant(turn20.loc[:, x]))` 沿**时间轴按单只股票全样本**（2014–2020）做回归，而非每月固定 `t` 在截面上对个股正交！既引入严重全样本未来信息泄漏，也违背研报定义。
2. **相关性计算轴向错误（Cell 24 & 33）**：`id_vol.corrwith(id_vol.shift(-i))` 默认 `axis=0`（按列算时序相关），并非截面相关（应使用 `axis=1`）。
3. **硬编码滞后阶数与缺失值填充偏差（Cell 27 `get_id_vol_deCorr`）**：`x = factor.iloc[:6].T.fillna(0)` 将参数 `N` 忽略、硬编码为 6，且将新股缺失历史波动率填 `0`（严重扭曲回归斜率）。
4. **CH3 口径简化 & 上市天数口径差异**：`CH3_ID_Vol` 使用单期 `pe_ratio` 与 `market_cap` 底部 30% 剔除（未按 Liu-Stambaugh-Yuan 2019 使用 trailing 12m EP 断点）；`del_iponday` 计算的是自然日而非交易日。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)
- **适用评级**：`native`（原生适用）。更关键的是，东吴的**“多期横截面 AR(N) 去自相关提纯算子” $\mathrm{deCorr}(F, N)$** 是通用因子工程工具，可直接推广至换手率、振幅、特质偏度、流动性、估值等所有强持续性因子！对 `ID_Vol_deCorr` 实盘需重点核算月度换仓率 +23% 的冲击成本，建议叠加交易惩罚/缓冲带或配合周频/半月频平滑使用。多头超额 IR 翻倍（0.87→1.61）使其特别适合只做多的公募/私募指数增强组合。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)
- **可直接用于分钟/日频 CTA**：去自相关算子 $\mathrm{deCorr}(F, N)$ 可直接应用于多品种横截面波动率、已实现偏度、Amihud 非流动性、展期 Carry 等慢变量；但由于期货品种数通常仅 30–60 个（远小于 A 股 3000+），多元截面回归 $N=6$ 易过拟合，**应收缩滞后阶数至 $N=1\text{–}2$ 或改用 Ridge 正则化 / 时序 AR(1) 新息**。
- **跨期因子构造需适配 (`adapt_needed`)**：期货无 `SMB`/`HML` 基本面三因子，构造特质波动率需改为对**商品等权市场因子 + 板块因子（黑色/有色/能化/农产）+ 期限斜率因子**回归取残差标准差。在 `futures_index`（仅 IH/IF/IC/IM 4 个品种）和 `futures_treasury` 上截面样本过小，无法做截面回归，必须改用**个券时序 GARCH/HAR 残差（波动率突发度）**。
- **可用 500ms 五档快照近似替代 L3**：不需要 L3 数据；若在分钟/日内频率构造微观波动率新息，可基于 500ms 快照计算的 1s/5s 已实现波动率做滚动 AR(1) 残差。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市/执行 (`hft_maker`)
- **状态变量映射**：`ID_Vol_deCorr` 的高频同构即**已实现波动率新息（Vol Shock / Volatility Surprise）** $\Delta \sigma_t = \sigma_t - \hat{E}_{t-1}[\sigma_t]$，用于区分“高波动但可预期”与“突发波动率跃升”。当 $\Delta \sigma_t$ 正向急剧放大时，预示新信息冲击到达与逆向选择风险激增。
- **延迟/撤单/库存控制**：在 Avellaneda-Stoikov 做市模型中，相比原始历史波动率 $\sigma_t$，将正波动率新息输入风险厌恶或价差扩宽项（$\gamma (\sigma_t + \lambda \max(0, \Delta \sigma_t))$），可在突发跳波初期更快拉宽报价价差、触发撤单重挂并收紧库存偏斜上限。

### 3.4 可直接落地的候选因子/信号表达式清单
1. `ID_Vol_FF3 = ts_std(ts_resid(ret_1d, [1, MKT, SMB, HML], 20), 20)`（方向 `-1`，传统特质波动率）
2. `ID_Vol_deCorr = cs_resid(ID_Vol_FF3[t], [1, ID_Vol_FF3[t-1], ..., ID_Vol_FF3[t-6]])`（方向 `-1`，核心纯真波动率，IR `2.17`）
3. `ID_Vol_deCorr_deTurn = cs_resid(ID_Vol_deCorr, [1, Turn20])`（方向 `-1`，双正交纯特质波动率新息，IR `1.24`）
4. `CH3_ID_Vol_deCorr = cs_resid(CH3_ID_Vol[t], [1, CH3_ID_Vol[t-1..t-6]])`（方向 `-1`，剔除壳价值后 70% 股票池）
