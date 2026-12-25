---
schema_version: '2.0'
doc_id: gpif_2026_term_spread_erp
title: An examination of the predictive power of the term spread for the equity risk premium
source_type: academic_paper
institution: GPIF
institution_type: buy_side_quant
source_channel: GPIF Working Paper
series: GPIF Working Paper
authors:
- Amane Saito
- Satoshi Takase
report_date: '2026-03-30'
year: '2026'
publish_date: '2026-03-30'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
- rates_bond
- futures_index
- futures_treasury
applicable_assets:
- equity
- etf_lof
- rates_bond
- futures_index
- futures_treasury
- multi_asset
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: not_applicable
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- macro_cycle_clock
- treasury_rates_curve
- signal_processing_timing
economic_l1:
- valuation_carry_term
- macro_cross_asset
economic_l2:
- rates_yield_curve_carry
- liquidity_rates_fx
- growth_inflation_credit
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- rates_macro_indicators
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- signal_processing
- statistical_econometric
- time_series_signal
- convex_portfolio_opt
kb_status: tier1_verified
external_report_ids:
- GPIF:WP_20260330_TERM_SPREAD
source_url: https://www.gpif.go.jp/en/investment/research/working-paper.html
digest_rel_path: digests/2026/GPIF/2026-03-30_gpif_2026_term_spread_erp.md
abstract: 论文从“可复现性（Reproducibility）”与“可重复验证性（Replicability）”科学标准出发，基于 1979-12 至 2025-10（N=551 月）美、欧、日三国数据，复现并跨区域/跨时期扩展 Faria & Verona (2020) 的小波多分辨率分解（MODWT MRA）期限利差（TMS = 10Y/9Y − 2Y）预测股票风险溢价（ERP）框架。研究确认原方法在美国可复现，但在全样本下美国预测力主要集中在长期周期分量 TMS_LF（OOS R² 从 h=1 的 0.38% 升至 h=24 的 15.21%，年化 CER 增益 2.38%–2.86%），欧洲由原始 TMS 与中期分量 TMS_MT 主导（h=24 R²_os 达 13.67% / 15.83%），日本整体偏弱。然而，按 QE 启动节点（美 2008-11、欧 2010-05、日 2001-03）切分并结合 Chow 检验、贝叶斯 TVP 回归与 TVP-VAR（GDP/CPI/TMS）后发现：QE 后美欧 TMS 对 ERP 的预测力大幅衰减甚至坍塌（欧洲 h=24 R²_os 跌至 -98.39%），日本则在 QE 前后均高度不稳定（Σ11=0.685, Σ22=0.607 显著大于美欧），明确否证了期限利差预测 ERP 的跨区域与跨时期普适性。
---

# An examination of the predictive power of the term spread for the equity risk premium

## 1. 元数据与来源说明

- **标题**：An examination of the predictive power of the term spread for the equity risk premium
- **作者**：Amane Saito、Satoshi Takase（日本政府养老投资基金 GPIF 员工工作论文，不代表官方观点）
- **机构归属**：`GPIF`（Government Pension Investment Fund，`buy_side_quant`）
- **版本与日期**：GPIF Working Paper，首页印刷日期 **March 30, 2026**（`2026-03-30`，共 30 页；PDF 元数据创建时间 `2026-03-19`，修改 `2026-03-23`）
- **来源链接**：<https://www.gpif.go.jp/en/investment/research/working-paper.html>
- **外部编号**：`GPIF:WP_20260330_TERM_SPREAD`
- **核验方式**：全文 30 页提取文本逐节通读，并用视觉图像核验 Page 7（Table 1）、Page 10（Table 2）、Page 14（Table 4），成功捕获多处原文印刷错误与单侧检验显著性细节。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 数据定义与 MODWT MRA 小波三频分解（Sec. 3.1, pp.6–8）

- **期限利差（TMS）**：美（FRED）、欧（德债 Bundesbank）采用 `10Y − 2Y` 国债收益率；日本（财务省 MOF）因长历史序列可得性采用 `9Y − 2Y` 国债收益率。
- **历史股票风险溢价（ERP）**：月度股指对数收益（美 S&P 500、欧 DAX、日 TOPIX）减去换算至月度的 `2Y` 国债收益率。样本期：**1979-12 至 2025-10（N = 551 个月）**。
- **MODWT MRA 小波分解**（沿用 Faria & Verona 2020）：将 $TMS_t$ 精确正交拆解为三段频率分量：
  $$TMS_t = TMS_{HF,t} + TMS_{MT,t} + TMS_{LF,t}$$
  - **$TMS_{HF}$（高频/短期）**：周期 **2–16 个月**（投机、资金流、短期事件反应）；
  - **$TMS_{MT}$（中频/中期）**：周期 **16–128 个月**（宏观商业周期、财政与货币政策周期）；
  - **$TMS_{LF}$（低频/长期）**：周期 **> 128 个月**（潜在增速、自然利率、长期通胀趋势）。
  *(注：样本内分析对全序列一次性做 MODWT MRA；样本外分析在每一预测时点仅用截至当期的历史数据因果重算分解！)*

### 2.2 样本内与样本外预测回归及经济价值评估（Sec. 3.2–3.3, Eqs. 3-1 至 3-6）

- **月均化 $h$ 期累计 ERP**：$r_{t:t+h} = \frac{1}{h}(r_{t+1} + \cdots + r_{t+h})$，预测步长 $h \in \{1, 3, 6, 12, 24\}$ 月。
- **样本内回归（Eq. 3-1）**：使用 HAR 稳健 t 统计量与 wild bootstrap 单侧检验（$H_0: \beta=0$ vs $H_A: \beta>0$）：
  $$r_{t:t+h} = \alpha + \beta x_t + \varepsilon_{t:t+h}, \qquad x_t \in \{TMS, TMS_{HF}, TMS_{MT}, TMS_{LF}\}$$
- **递归扩张窗口样本外预测（Eq. 3-2）**：初始估计期 1979-12 至 1989-12，OOS 评估期 **1990-01 至 2025-10（N = 430 月）**：
  $$\hat{r}_{t:t+h} = \hat{\alpha}_t + \hat{\beta}_t x_t$$
- **Campbell-Thompson 样本外 $R^2_{OS}$（Eq. 3-3）**：
  $$R^2_{OS} = 100\left(1 - \frac{\sum_{t=t_0}^{T-h}(r_{t:t+h}-\hat{r}_{t:t+h})^2}{\sum_{t=t_0}^{T-h}(r_{t:t+h}-\bar{r}_t)^2}\right)$$
- **均值-方差投资者确定性等价收益增益（CER gains, Eqs. 3-4 至 3-6）**：设相对风险厌恶系数 $\gamma=3$，用 10 年滚动股票方差估计 $\hat{\sigma}^2_{t+h}$，股票仓位限制 $w_t \in [-0.5, 1.5]$：
  $$w_t = \frac{1}{\gamma}\frac{\hat{R}_{t+h}}{\hat{\sigma}^2_{t+h}}, \qquad CER = \overline{R_P} - 0.5\gamma\sigma_{R_P}^2, \qquad CER\text{ gains} = CER_{\text{PRED}} - CER_{\text{HM}}$$

### 2.3 结构性突变检验：Chow Test、TVP 回归与 TVP-VAR（Sec. 4.2 & Appendices A–B）

1. **Chow 检验（Appendix A, Eqs. A-1/A-2）**：检验 QE 前后 $TMS$ 水平 $y_t$ 与波动代理 $y_t^2$ 的均值 $\mu, \mu'$、AR(1) 系数 $\phi, \phi'$ 及残差平方 $u_t^2$ 是否发生结构突变。
2. **贝叶斯 TVP 回归（Sec. 4.2, Eqs. 4-1/4-2，Nakajima 2011）**：固定 $h=12$，常数项固定，令 $z_t = (TMS_{MT,t}, TMS_{LF,t})'$：
   $$y_t = x_t'\beta + z_t'\alpha_t + \varepsilon_t, \quad \varepsilon_t \sim N(0,\sigma^2); \qquad \alpha_{t+1} = \alpha_t + u_t, \quad u_t \sim N(0, \Sigma)$$
   采用 MCMC 抽样 **20,000 次**（注：原文假设观察误差方差 $\sigma$ 为常数以节省算力）。
3. **三变量 TVP-VAR 随机波动率模型（Appendix B, Eqs. B-1 至 B-6）**：季度数据 1979:Q4–2025:Q3（**N = 184 季**），内生向量 $y_t = (GDP_t, CPI_t, TMS_t)'$，Cholesky 分解 $\Omega_t = A_t^{-1}\Sigma_t\Sigma_t'A_t^{-1\prime}$，状态参数 $(\beta_t, a_t, h_t)$ 均服从随机游走，采用 block sampler 抽样计算时变脉冲响应函数 $IRF_t(h) = C_{t,h} A_t^{-1}\Sigma_t$（观察 1Y/2Y/3Y 响应）。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 描述性统计（Table 1, p.7，**原文表格精确值**）

| 地区 | ERP 月均值 (Std) | TMS 年化均值 (Std) | TMS Min / Max | $TMS_{HF}$ Std | $TMS_{MT}$ Std | $TMS_{LF}$ 均值 (Std) |
|---|---:|---:|---:|---:|---:|---:|
| 美国 (US) | 0.41% (3.65%) | 0.89% (0.92%) | -2.14% / 2.84% | 0.20% | 0.54% | 0.89% (0.54%) |
| 欧洲 (DE/DAX) | 0.40% (4.88%) | 0.90% (0.90%) | -2.27% / 2.87% | 0.17% | 0.54% | 0.90% (0.47%) |
| 日本 (JP/TOPIX) | 0.19% (4.49%) | 0.69% (0.60%) | -1.72% / 2.50% | 0.12% | 0.30% | 0.69% (0.42%) |

### 3.2 全样本 OOS 预测力与 QE 前后子样本坍塌对比（Tables 3–6, pp.13–15，**原文表格精确值**）

| 地区 / 时期 | 最优代表分量 | $R^2_{OS}$ (h=1 / 3 / 6 / 12 / 24) | 年化 CER 增益 (h=1 / 3 / 6 / 12 / 24) |
|---|---|---|---|
| **US 全样本** (1990–2025) | `TMS_LF` | **0.38\*\* / 1.46\*\*\* / 3.02\*\*\* / 7.2\*\*\* / 15.21\*\*\*** | **2.67 / 2.62 / 2.38 / 2.86 / 2.56** |
| **US Pre-QE** (1979-12–2008-10) | `TMS_LF` | **0.77\*\* / 2.81\*\*\* / 5.34\*\*\* / 11.55\*\*\* / 20.01\*\*\*** | **3.46 / 3.53 / 3.13 / 3.57 / 3.28** |
| **US Post-QE** (2008-11–2025-10\*) | `TMS_LF` | -1.34 / -2.82 / -5.21 / -7.24 / **6.46\*** | -1.77 / -1.41 / -3.13 / -7.47 / **-25.11** |
| **Europe 全样本** | `TMS` | **0.54\*\* / 2.06\*\*\* / 4.37\*\*\* / 7.79\*\*\* / 13.67\*\*\*** | 1.27 / 1.52 / 1.56 / 1.14 / 0.90 |
| **Europe 全样本** | `TMS_MT` | 0.17 / 1.1\*\*\* / 2.75\*\*\* / 5.59\*\*\* / **15.83\*\*\*** | 0.74 / 1.13 / 1.17 / 1.06 / 1.09 |
| **Europe Pre-QE** (1979-12–2010-04) | `TMS_MT` | **0.83\*\* / 2.63\*\* / 5.55\*\*\* / 10.74\*\*\* / 27.52\*\*\*** | 2.20 / 2.26 / 2.22 / 2.06 / 2.40 |
| **Europe Post-QE** (2010-05–2025-10) | `TMS` / `TMS_LF` | TMS: -2.24 至 **-98.39**; LF: -8.77 至 **-95.45** | TMS: -4.91 至 **-20.21**; LF: -21.79 至 **-47.32** |
| **Japan 全样本** | `TMS_MT` / `TMS_LF` | MT: -0.57 至 **1.86\*\*\***; LF: -0.46 至 **4.72\*\*\*** | MT: -1.27 至 0.58; LF: -0.84 至 0.47 |
| **Japan Pre-QE** (1979-12–2001-02) | `TMS_MT` | -1.31 / -0.85 / 0.54 / 1.82 / 2.91（全不显著） | -2.96 / -0.74 / 0.61 / 1.31 / 2.12 |
| **Japan Post-QE** (2001-03–2025-10) | `TMS` / `TMS_LF` | 仅 h=24 显著：TMS **8.09\*\*\***, LF **7.58\*\*\*** | 仅 h=24 为正：0.93 / 0.81 |

*(注：\*p<0.10, \*\*p<0.05, \*\*\*p<0.01。Table 2 样本内全样本回归中，美国仅 `TMS` h=24 与 `TMS_HF` h=1 显著，原 Faria & Verona (2020) 1973–2017 的 `TMS_LF` 全步长显著已消失；脚注 6 确认若切回 1973–2017 则可成功复现。)*

### 3.3 结构性断点与 TVP 参数不稳定性（Table 7 & Table A-1, pp.17, 24）

- **Chow 检验（Table A-1，F 统计量）**：均值 $\mu$ 在美（**11.93\*\*\***）与日（**4.76\*\***）显著断点；残差方差 $u_t^2$ 在美（3.83\*）、欧（**14.27\*\*\***）、日（**28.37\*\*\***）全显著；波动代理均值 $\mu'$ 在三国极显著（美 **18.30\*\*\***、欧 **23.74\*\*\***、日 **57.78\*\*\***）。
- **TVP 回归时变参数方差后验均值 [95% 置信区间]（Table 7, h=12）**：
  - **US**：$\Sigma_{11}$ (`TMS_MT`) = `0.196` [0.121, 0.29]、$\Sigma_{22}$ (`TMS_LF`) = `0.239` [0.189, 0.297]、$\sigma$ = `0.196` [0.161, 0.232]；
  - **Europe**：$\Sigma_{11}$ = `0.108` [0.063, 0.165]、**$\Sigma_{22}$ = `0.351`** [0.296, 0.414]（显著高于 $\Sigma_{11}$ 与 $\sigma=0.136$）；
  - **Japan**：**$\Sigma_{11}$ = `0.685`** [0.435, 1.021]、**$\Sigma_{22}$ = `0.607`** [0.477, 0.76]（显著高于美欧及自身 $\sigma=0.283$）。
- **TVP-VAR 机制演化（Appendix B Figs. B-1~B-3）**：美欧正向 GDP/CPI 冲击通常压缩 TMS（加息预期推升短端），但 2010s 宽松期该压缩响应明显钝化；**日本在 2020 年后出现独特反转**——GDP/CPI 正冲击反而令 TMS 扩大（长端增长与通胀预期重估主导短端）。

### 3.4 审计警示与原文印刷错误（视觉核验捕获）

1. **Table 4 行标题印刷错误（p.14）**：美国 Post-QE 子样本误印为 `"from November 2008 to October 2015"`，结合正文与 Tables 5/6，实际区间应为 **October 2025**。
2. **Table 1 中位数列严重错位（p.7）**：美国 `TMS` 50% 分位印作 `0.00`、`TMS_MT` 印作 `0.87`、`TMS_LF` 印作 `0.00`——明显与三者均值（0.89 / 0.01 / 0.89）不符，系排版错位/拷贝错误。
3. **日本 Chow 检验断点不一致**：正文与 Table 6 以 **March 2001**（QE）切分，但 Table A-1（p.24）标作 **February 1999**（ZIRP 零利率政策）。
4. **单侧检验与正文小误**：(a) Table 2 为 $H_A: \beta>0$ 单侧检验，故日本 `TMS_LF` 虽然 t=-2.03~-2.12 却无显著星号；(b) p.12 正文误写 *"CER gains are larger for TMS_MT at TMS_MT than for h=24"*；(c) 参考文献 [8] 将 Dreber & Johannesson (2025) 误印为 `(2005)`；(d) Post-QE 子样本 OOS 初始训练窗仅 **13 个月**（美 2007-10~2008-10、日 2000-02~2001-02），导致欧洲/美国 Post-QE 初期参数估计方差爆炸（解释了 `-98.39` 的极端负 $R^2_{OS}$ 与 `-25.11` / `-47.32` 的灾难性 CER 损失！）。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Futures（国债 / 股指期货）** | `direct` | 仅需中债 `10Y-2Y` 收益率曲线（或国债期货 implied yield 差）与沪深 300/中证 500 月度收益；MODWT MRA 可用 `pywavelets` / `statsmodels` 实现，**关键是 OOS 必须用因果单边扩张窗口**，严禁全样本滤波泄漏未来。 | **核心方法论警示大于直接信号**：(1) 本研究给期货/权益宏观择时敲响警钟——固定系数的“期限利差→股票超额收益”模型在央行干预/QE/利率结构切换时会彻底失效甚至反噬；(2) 若用于国内股指（IF/IC/IH）或国债期货（T/TL）配置，建议拆分为**中周期 $TMS_{MT}$（16–128 月）**配合 **TVP 滚动/贝叶斯衰减权重**监控信号有效性，并设立 **OOS 样本窗最短 5–10 年**及仓位熔断，避免短训练窗爆炸。 |
| **Ashare_LFT（A 股低频 / ETF 大类配置）** | `adapt_needed` | 仅需月频中债 10Y/2Y、宽基指数与货币基金基准；中国样本始于 ~2002 年（约 280+ 月），对 `>128` 月的 $TMS_{LF}$ 仅覆盖约 2 个完整长周期，统计功效严重不足。 | 切忌直接照搬美股 Pre-QE 的 `TMS_LF` 结论！国内更适合检验 **`TMS_MT`（或更短的 12–60 月带通周期）与货币政策周期（MLF/LPR/降准周期）的联合状态条件预测力**，同时用 Chow/CUSUM 实时监测系数漂移。 |
| **hft_maker（高频做市）** | `not_applicable` | 月频利率曲线宏观择时与高频做市无关。 | 不适用。 |
