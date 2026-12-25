---
schema_version: '2.0'
doc_id: duke_harvey_2026_regimes
title: Regimes
source_type: academic_paper
institution: Duke_Harvey
institution_type: academic
source_channel: The Journal of Portfolio Management
series: JPM Vol. 52 No. 4
authors:
- Amara Mulliner
- Campbell R. Harvey
- Chao Xia
- Ed Fang
- Otto Van Hemert
report_date: '2026-02-01'
year: '2026'
publish_date: '2026-02-01'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
- multi_asset
applicable_assets:
- equity
- etf_lof
- futures_index
- futures_commodity
- futures_treasury
- multi_asset
migration_matrix:
  cn_equity: direct
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: adapt_needed
research_domain: timing_regime
strategy_tracks:
- macro_cycle_clock
- cs_multifactor
- allweather_risk_parity
- cta_trend_momentum
economic_l1:
- macro_cross_asset
- behavioral_crowding
economic_l2:
- growth_inflation_credit
- liquidity_rates_fx
- style_risk_beta
- crowding_bubble_risk
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- rates_macro_indicators
- futures_spot_inventory
reproducibility: ready_formula
methodology:
- closed_form_formula
- time_series_signal
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- DUKE:HARVEY_P176_REGIMES
source_url: https://people.duke.edu/~charvey/new_research.htm
digest_rel_path: digests/2026/Duke_Harvey/2026-02-01_duke_harvey_2026_regimes.md
abstract: 论文（发表于 The Journal of Portfolio Management 2026 年 2 月号，Vol. 52 No. 4）提出一套实时、无参数（nonparametric）的宏观金融状态（Regime）识别与因子择时方法。方法选取七个低相关的金融市场状态变量（标普500对数价格、10Y-3M美债利差、WTI原油、铜期货、3M美债收益率、VIX/已实现波动率、3年滚动股债相关性），对每个变量做 12 个月差分后除以过去 10 年滚动 12 个月差分标准差并截尾于 ±3，逐月计算历史月份与当期的欧氏距离 d_{Ti}（Global Score，屏蔽最近 36 个月以防加载短期动量），从而实时定位“最相似历史期”与“最不相似历史期（Anti-Regimes）”。此外，对历史距离序列取指数加权移动平均 C_T = ewma(d_t) 可实时捕捉状态切换与“前所未见的新环境”（如 1982–83、1990、2007–09、2020、2022–23 峰值）。实证检验 6 个 Fama-French 多空因子（MKT, SMB, HML, RMW, CMA, MOM，1985–2024）：Q1（20% 最相似）等权组合夏普 0.95（LO 相关性 0.76），Q5（20% 最不相似）仅 0.17（相关性 0.48）；做多 Q1 做空 Q5 的多空差值组合夏普达 0.82（与 LO 基准相关性骤降至 0.37，Alpha 显著性 3 个标准差，80% 年份正收益，盈利年均 +13.3% / 亏损年均 -5.1%，最大回撤 <30%，且在 LO 回撤 ~50% 期间仅回撤 10%）。附录 A2 核验揭示个体分化显著：盈利 RMW（SR=0.42）、规模 SMB（0.35）、市场 MKT（0.34）、动量 MOM（0.34）、价值 HML（0.31）均有效，唯独投资 CMA 失效（SR=-0.19）。
---

# Regimes

## 1. 元数据与来源说明

- **标题**：Regimes
- **作者**：Amara Mulliner（Man AHL, London）、Campbell R. Harvey（Duke University & NBER）、Chao Xia（Man Numeric, Boston）、Ed Fang（Man Numeric, Boston）、Otto Van Hemert（Independent Researcher, Netherlands）
- **机构归属**：`Duke_Harvey`（`academic`，核心合作方 Man AHL / Man Numeric）
- **期刊与日期核验**：***The Journal of Portfolio Management***，Vol. 52, No. 4，印刷日期 **`February 2026`**（按规范取 `2026-02-01`），PDF 元数据 `creationDate` 为 `2026-01-20`（作者主页下载水印日期 May 26, 2026；共 20 页，对应期刊 pp. 6–25）。
- **来源链接**：<https://people.duke.edu/~charvey/new_research.htm>（DOI 路径：`https://pm-research.com/content/iijpormgmt/52/4`）
- **核验方式**：全文 20 页提取文本逐段通读，并高清渲染视觉核验 Page 6（Eq. 1）、Page 8（Exhibit 4 & 5 相关矩阵）、Page 17（Exhibit A1 六大单因子分位数夏普与净值）、Page 18（Exhibit A2 六大单因子 Q1−Q5 多空夏普与相关性）。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 七个经济状态变量与 Z-Score 预处理（Exhibit 2 & Sec. Economic State Variables）

全部采用**月频金融变量**（消除宏观数据公布滞后与修订误差），其中波动率与股债相关性先在日频上计算再映射至月末（自 1963 年起全集齐备）：

1. **Market**：S&P 500 指数价格水平（`log(price)`）；
2. **Yield Curve**：美国 10 年期国债收益率 − 3 个月国库券收益率（`%`）；
3. **Oil**：WTI 原油价格（`US$/barrel`）；
4. **Copper**：铜期货复权价格；
5. **Monetary Policy**：美国 3 个月国库券收益率（`%`，代理通胀与货币政策）；
6. **Volatility**：CBOE VIX（1990 年前以已实现波动率回溯补齐）；
7. **Stock–Bond Correlation**：滚动 3 年（日频）美股-美债收益相关性。

**标准化变换（非严格减均值 Z-Score，原文明确说明）**：对每个原始序列 $S_{t,\nu}$，先取 12 个月差分 $\Delta_{12} S_{t,\nu} = S_{t,\nu} - S_{t-12,\nu}$，再除以其过去 10 年（120 个月）滚动标准差，最后在 `±3` 处 winsorize 截尾：

$$x_{t,\nu} = \mathrm{clip}\!\left(\frac{\Delta_{12} S_{t,\nu}}{\mathrm{std}_{120}\!\bigl(\Delta_{12} S_{t,\nu}\bigr)},\,-3,\,3\right) \tag{Transform}$$

### 2.2 欧氏距离相似度评分（Global Score, Eq. 1, PDF Page 6）

在任意当期月末 $T$，对每个历史月份 $i < T - 36$（**强制屏蔽最近 36 个月**以防信号退化为短期动量策略！），计算 $V=7$ 个变换变量的欧氏距离：

$$d_{Ti} = \sqrt{\sum_{\nu=1}^{V} \bigl(x_{i\nu} - x_{T\nu}\bigr)^2} \tag{1}$$

- $d_{Ti}$ **越小** → 历史月份 $i$ 与当期 $T$ 越**相似**（Regime）；
- $d_{Ti}$ **越大** → 历史月份 $i$ 与当期 $T$ 越**不相似**（**Anti-Regime**）。

### 2.3 新状态与状态切换加速率指标（EWMA Global Score, Eq. 2–3, PDF Pages 12–13）

为实时监测“是否正在快速脱离近期环境（regime shift）”或“进入前所未有的新环境（new regime）”，在 $T$ 时刻对历史距离序列 $\{d_{T,t}\}_{t=0}^{T}$ 取指数加权移动平均 $C_T = \mathrm{ewma}\{d_{T,t}\}$（近期权重最高，远期最低）。回看期 $n$（月）对应衰减系数与半衰期：

$$\beta = 1 - \frac{1}{n}, \qquad t_{1/2} = \frac{-\ln(2)}{\ln(\beta)} \tag{2–3}$$

对应参数表（Exhibit 9 Panel A 精确值）：`n=12`（1 年）→ 半衰期 `8` 个月；`n=24`（2 年）→ `16` 个月；`n=36`（3 年）→ `25` 个月；`n=48`（4 年）→ `33` 个月。

### 2.4 无参数因子择时交易规则（Sec. Is the Regime Model Useful for Prediction?）

对于任一待择时资产/因子 $f$，在当期月末 $T$：
1. 将未屏蔽的历史月份 $\{i\}$ 按 $d_{Ti}$ 升序分为 $Q$ 个分位组（基准实验 $Q=5$，各占 20% 历史月份）；
2. 计算分位组 $q$ 内所有历史月份**紧随其后的下一个月收益**均值 $\bar{r}_{f,T}^{(q)} = \mathrm{mean}_{i\in q}(r_{f,i+1})$；
3. 生成方向信号 $s_{f,T}^{(q)} = \mathrm{sign}\!\bigl(\bar{r}_{f,T}^{(q)}\bigr) \in \{+1, -1\}$（正做多、负做空）；
4. **Anti-Regime 多空差值组合（Q1 − Q5）**：做多“按最相似组（Q1）预测方向交易”的组合，同时做空“按最不相似组（Q5）预测方向交易”的组合（并目标化至 15% 年化波动率展示年度收益）。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 七个状态变量的描述统计与相关性（Exhibits 4 & 5，渲染核验自 PDF Page 8）

| 状态变量 | 1M 自相关 | 3M 自相关 | 12M 自相关 | 3Y 自相关 | 月均值 | 标准差 |
|---|---:|---:|---:|---:|---:|---:|
| Market | 0.92 | 0.76 | -0.08 | 0.04 | 0.49 | 0.89 |
| Yield Curve | 0.91 | 0.73 | -0.13 | -0.17 | -0.07 | 0.98 |
| Oil | 0.90 | 0.71 | 0.03 | 0.09 | 0.24 | 0.97 |
| Copper | 0.93 | 0.78 | 0.01 | 0.00 | 0.15 | 0.94 |
| Monetary Policy | 0.95 | 0.82 | 0.14 | -0.26 | 0.13 | 0.98 |
| Volatility | 0.54 | 0.26 | -0.31 | -0.07 | 0.05 | 0.97 |
| Stock–Bond | 0.93 | 0.76 | 0.07 | -0.32 | -0.10 | 0.98 |

*注（Exhibit 5 相关矩阵核验勘误）：正文声称“两个商品（原油与铜）之间的 0.33 是最高正相关之一”，实际矩阵中最高正相关为 **Copper ↔ Monetary Policy = `0.37`**（其次才是 Copper ↔ Oil = `0.33`）；最大负相关为 Yield Curve ↔ Monetary Policy = `-0.67`（定义导致的机械负相关），其次 Monetary Policy ↔ Stock–Bond = `-0.36` 与 Volatility ↔ Market = `-0.25`，其余绝对值多在 0.00–0.19 之间，独立性良好。*

### 3.2 历史危机案例识别与状态切换峰值

- **2009 年 1 月（GFC，Exh. 6）**：15% 最相似月份精准锁定全部历史衰退期，含 1980 年代初双底衰退。
- **2020 年 2/4 月（COVID-19，Exh. 7）**：无明显历史聚簇（百年独有冲击）。
- **2022 年 8 月通胀飙升（Exh. 8）**：高度锁定 **1977–1980 伊朗革命通胀期**（并加载 1966–1970 布雷顿森林解体末期、1972–1974 OPEC 石油禁运、1987–1990 里根繁荣期），提前反驳美联储“暂时性通胀”叙事。
- **EWMA 状态切换峰值（Exh. 9 Panel B）**：`Oct. 82 / May 83`、`Jul. 90 / Dec. 90`、`Jul. 07 / Oct. 08 / Jan. 09`、`Feb. 20 / May 20`、`Oct. 22 / May 23`。

### 3.3 六大因子择时表现（Exhibit 10 & Exhibit 12，1985–2024，原文精确值）

- **组合汇总（Exhibit 10，等权 6 个 Fama-French 因子：MKT, SMB, HML, RMW, CMA, MOM）**：

| 组合 | 夏普比率 (SR) | 与静态多头 (LO) 相关性 |
|---|---:|---:|
| **Quintile 1（20% 最相似）** | **0.95** | 0.76 |
| Quintile 2 | 0.80 | 0.79 |
| Quintile 3 | 0.78 | 0.78 |
| Quintile 4 | 0.85 | 0.73 |
| **Quintile 5（20% 最不相似 / Anti-Regime）** | **0.17** | 0.48 |
| Static Long-Only (LO) | 1.00 | 1.00 |
| **1st − 5th（相似减不相似多空）** | **0.82** | **0.37** |

- **1st − 5th 风险收益特征（正文精确值，15% 目标波动率）**：Alpha 显著性 **3 个标准差**；**80%** 年份正收益；盈利年份均值 **`+13.3%`**，亏损年份均值 **`-5.1%`**（显著正偏）；历史最大回撤 **`<30%`**，在 LO 因子组合暴跌约 **50%** 的两次回撤期中，1st−5th 仅回撤约 **10%**（Exhibit 11）。
- **分位数敏感性（Exhibit 12，1st−Q 组 SR）**：2 分位 `0.66`、3 分位 `0.62`、4 分位 `0.74`、**5 分位 `0.82`**、10 分位 `0.69`、20 分位 `0.46`（分桶过细导致样本稀疏退化）。
- **Z-score 回看窗口稳健性（Exhibit 13）**：1 年、3 年、5 年（注：主文为 10 年）累计收益轨迹高度接近，对参数不敏感。

### 3.4 附录个体因子表现（Exhibits A1 & A2，渲染核验自 PDF Pages 17–18，精确图例值）

| 因子 | A1: Q1 SR (corr) | A1: Q5 SR (corr) | A1: LO SR | **A2: 1st−5th SR (corr)** | A2: LO SR |
|---|---:|---:|---:|---:|---:|
| **Market (excess)** | 0.43 (0.34) | -0.09 (0.07) | 0.54 | **0.34 (0.23)** | 0.55 |
| **Size (SMB)** | 0.22 (-0.01) | -0.26 (0.06) | 0.01 | **0.35 (-0.04)** | 0.02 |
| **Value (HML)** | 0.43 (0.38) | 0.23 (0.35) | 0.26 | **0.31 (0.03)** | 0.24 |
| **Profitability (RMW)** | 0.45 (0.19) | 0.01 (0.21) | 0.57 | **0.42 (-0.01)** | 0.58 |
| **Investment (CMA)** | 0.31 (0.30) | **0.47 (0.33)** | 0.42 | **-0.19 (-0.04)** | 0.40 |
| **Momentum (MOM)** | 0.40 (0.40) | 0.12 (0.24) | 0.40 | **0.34 (0.23)** | 0.40 |

*注：A1/A2 x 轴均从 1980 年开始，而图注写 `1985–2024`（且 A1 与 A2 的 LO SR 有 0.01–0.02 的微差），系排版或样品截断差异；同时在 A1 中 **Q4（次不相似组）整体 SR 达 0.85 高于 Q2/Q3**，说明单调性并非严格线性的，收益优势高度集中于 Q5（Anti-Regime）极值端。*

### 3.5 审计警示

- **变量选择的隐性前视偏差**：作者坦承挑选这 7 个状态变量（尤以滚动股债相关性为新）难以完全免除事后知觉。
- **单因子分化与成本缺失**：**Investment (CMA) 完全失效（Q1−Q5 SR = -0.19）**，Q1 相对 Q5 的收益差高度依赖“做空 Anti-Regime”；且回测未计入交易成本、融券成本及月度翻转信号在多空因子上的换手拖累。
- **为何有效（未展开的机理）**：论文未深入解释为何“最不相似历史期的反向表现”具有强正交预测力（可能来自均值回复/极端宏状态镜像对称），实盘应用前需在样本外与跨市场做对称性检验。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Futures（商品 / 股指 / 国债期货）** | `direct` | 全部 7 个状态变量（或本土化替代：沪深300对数价、10Y-3M 国债利差、SC/WTI 原油、沪铜、SHIBOR/3M国债收益率、期权IV/已实现波动率、股债3年滚动相关性）**全部为月频公开市场行情，无数据障碍**，可直接复现 Eq. (1)–(3)。 | **极具实战价值**：(1) 用 `C_T = ewma(d_t)`（8/16/25/33 月半衰期）作为 CTA / 宏观多资产策略的**“宏观状态突变雷达”**，当距离陡升时主动降杠杆或缩短动量回看期；(2) 对股指、国债、黑色/有色/能化板块收益运行 Q1−Q5 历史相似度择时，检验 Anti-Regime 镜像效应在中国宏观周期（信贷脉冲/PPI-CPI剪刀差）下是否同样成立；(3) 建议同时对比等权欧氏距离与 Mahalanobis 距离（防 Yield Curve 与 3M 收益率 `-0.67` 机械共线性重复计权）。 |
| **Ashare_LFT（A 股多因子 / 风格轮动 / ETF）** | `direct` | 仅需上述 7 维本土化金融变量与风格因子（市值、PB、ROE/毛利率、投资、动量、红利）月度净值序列，**零数据障碍**。 | 可直接构建“低相关宏观状态风格择时器”叠加在多因子基准上：重点测试对高波动风格因子（小盘、价值、动量、盈利）的月度多空/动态 tilt，注意剔除类似 CMA 那样无效的因子，并严格屏蔽最近 36 个月防过拟合。 |
| **hft_maker（高频做市）** | `adapt_needed` | 月频宏观状态识别不直接用于秒级报价，但其**无参数欧氏距离相似度 + 近期屏蔽 + Anti-Regime**思想可迁移至日内分钟级微观状态分类（波动率、价差、深度、OFI、成交量）。 | 可在离线研究框架中测试“微观盘口状态相似度”用于动态调节库存惩罚参数与撤单阈值。 |
