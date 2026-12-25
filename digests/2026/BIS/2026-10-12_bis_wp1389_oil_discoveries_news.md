---
schema_version: '2.0'
doc_id: bis_wp1389_oil_discoveries_news
title: 'News shocks and inflation: theory and evidence from large oil discoveries'
source_type: academic_paper
institution: BIS
institution_type: independent_research
source_channel: BIS Working Papers
series: BIS Working Papers No 1389
authors:
- Bohou Cai
- Liugang Sheng
- Hongyan Zhao
report_date: '2026-10-12'
year: '2026'
publish_date: '2026-10-12'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- fx_crypto
- rates_bond
- futures_commodity
applicable_assets:
- fx_crypto
- rates_bond
- futures_treasury
- futures_commodity
- multi_asset
migration_matrix:
  cn_equity: not_applicable
  futures_commodity: adapt_needed
  futures_index: not_applicable
  futures_treasury: adapt_needed
  etf_lof: not_applicable
  convertible_bond: not_applicable
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- macro_cycle_clock
- treasury_rates_curve
- cta_fundamental_inventory
economic_l1:
- macro_cross_asset
- expectations_events
economic_l2:
- growth_inflation_credit
- liquidity_rates_fx
- corporate_action_event
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- rates_macro_indicators
- futures_spot_inventory
- corporate_events_pit
reproducibility: needs_alt_or_external_data
methodology:
- statistical_econometric
- closed_form_formula
- event_study
kb_status: tier1_verified
external_report_ids:
- BIS:WP1389
source_url: https://www.bis.org/publications/working-paper-1389-news-shocks-and-inflation-theory-and-evidence-from-large-oil-discoveries
digest_rel_path: digests/2026/BIS/2026-10-12_bis_wp1389_oil_discoveries_news.md
abstract: 论文（BIS Working Papers No 1389，2026年10月12日）利用Rystad全球1,309起大型常规油气发现（储量≥100 MMboe，剔除实际投产滞后<5年的336起快速开发油田，1980–2019年覆盖79国、剔除5个极端资源小国后基准74国）作为可观测的“未来产出消息冲击（news shock）”，结合面板局部投影（Jordà 2005）与三部门新凯恩斯小型开放经济DSGE模型，揭示开放经济中正向未来财富消息冲击显著推升通胀的核心机制。对于NPV等于GDP 5%的中位规模油田发现，在尚未正式开采的前4年（h=0–4，纯粹预期效应）核心CPI即累计上升+0.57%（10年累计+1.13%，约一半发生在投产前），而PPI与贸易品价格无显著反应；通胀完全由非贸易品驱动（4年+0.29%、10年+0.49%，约60%发生在开采前）。同期消费（h=4 +0.80%）、投资（h=4 +0.37%）、进口（h=3峰值）提前扩张，经常账户先恶化（h=1 -0.13 pp GDP）后随出口起量转为顺差（h=7约+0.4 pp）；双边实际汇率持续升值（4年约0.51%、10年约0.77%，三分之二发生在开采前）。按Ilzetzki et al. (2019) 划分汇率制度后，通胀效应集中于僵化汇率制（60国，CCPI与非贸易品90%置信带显著为正），在浮动汇率制（22国）下被名义升值吸收而不显著。理论模型（Lemma 1、Proposition 2–3）证明了“国内需求通胀渠道”与“汇率升值通缩渠道”的博弈，汇率响应系数ϕe决定主导力量。
---

# News shocks and inflation: theory and evidence from large oil discoveries

## 1. 元数据与来源说明

- **标题**：News shocks and inflation: theory and evidence from large oil discoveries
- **作者**：Bohou Cai（CUHK）、Liugang Sheng（CUHK）、Hongyan Zhao（BIS）
- **机构归属**：`BIS`（`independent_research`）
- **系列与日期**：*BIS Working Papers* No 1389，封面印刷 `October 2026`，正文第 1 页（PDF p.3）落款 **`October 12, 2026`**（共 113 页；BIS 官网发布线索为 `2026-10-23`）
- **来源链接**：<https://www.bis.org/publications/working-paper-1389-news-shocks-and-inflation-theory-and-evidence-from-large-oil-discoveries>
- **核验方式**：通读正文核心章节（Sections 1–6）、主表 Tables 1–4 及 Online Appendix Table A.1；用 `fitz` 渲染视觉核验 PDF 第 72、74、76 页（Figures 7、9、11，严格标注视觉读数为图面近似）。
- **频率备注**：实证面板为**年度频率（1980–2019）**；由于 `taxonomy.py` 无 `annual` 枚举，YAML `input_freq` 归入最接近的 `monthly_quarterly`，实际频率以正文为准。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 可观测消息冲击构造：大型油气发现 NPV/GDP（Sec. 2.2 Eq. 2）

取 Rystad 常规油气田（**剔除页岩油/油砂等非常规资源**，储量门槛 **≥100 MMboe**，仅保留初始发现不含后续评估增储），并利用数据库记录的“实际投产年份”**剔除投产滞后严格小于 5 年的 336 起快投产发现（占 20.4%）**，确保前 4 年（$h=0,\dots,4$）为纯净预期阶段。样本中位实际投产滞后为 **7 年**（IQR 3–13 年）。

$$\mathrm{Disc}_{i,t} \equiv \mathrm{NPV}_{i,t} = \frac{\sum_{d\in\mathcal{D}_t}\sum_{j=5}^{\bar{J}_d} \frac{q^d_{i,t+j}\cdot p^{\mathrm{oil}}_t}{(1+r_i)^j}}{\mathrm{GDP}_{i,t}} \times 100 \tag{2}$$

其中 $q^d_{i,t+j}$ 为按标准开发滞后、平台期、指数衰减外推的预期产量曲线（**不用事后真实产量以避免内生性**）；$r_i = 5\% + \text{国别风险溢价}$；剔除 5 个极端资源飞地小国（$\mathrm{NPV} > 10\times\mathrm{GDP}$：赤道几内亚、圭亚那、莫桑比克、东帝汶、土库曼斯坦），基准保留 74 个发现国。

### 2.2 面板与双边局部投影（Sec. 2.1 Eq. 1; Sec. 2.4 Eq. 3–5）

- **国家面板局部投影（年度 $h=0,\dots,10$）**：
  $$y_{i,t+h} - y_{i,t-1} = \beta_h \mathrm{Disc}_{i,t} + \sum_{j=1}^5 \delta_j^h \mathrm{Disc}_{i,t-j} + \sum_{k=1}^5 \zeta_k^h \Delta y_{i,t-k} + \alpha_i^h + \gamma_t^h + \epsilon_{i,t+h} \tag{1}$$
  对数变量均乘以 100（$\beta_h$ 即 NPV=1% GDP 冲击对应的累计百分比变化）；使用 Driscoll–Kraay (1998) 标准误。
- **双边实际汇率（Dyadic RER，避免多边 REER 贸易权重混淆）**：
  $$\mathrm{RER}_{ij,t} = \frac{P^{\mathrm{USD}}_{j,t}}{P^{\mathrm{USD}}_{i,t}}, \qquad \mathrm{Disc}^{\mathrm{rel}}_{ij,t} = \log\!\left(\frac{1+n_{i,t}}{1+n_{j,t}}\right), \quad n_{i,t} \equiv \frac{\mathrm{NPV}_{i,t}}{100} \tag{3–4}$$
  $$\log\mathrm{RER}_{ij,t+h} - \log\mathrm{RER}_{ij,t-1} = \theta_h \mathrm{Disc}^{\mathrm{rel}}_{ij,t} + \sum_{m=1}^5 \delta_m^h \mathrm{Disc}^{\mathrm{rel}}_{ij,t-m} + \sum_{k=1}^5 \zeta_k^h \Delta\log\mathrm{RER}_{ij,t-k} + \alpha_{ij}^h + \gamma_t^h + \epsilon_{ij,t+h} \tag{5}$$
  其中 $\theta_h < 0$ 表示本币 $i$ 相对 $j$ **实际升值**。

### 2.3 三部门新凯恩斯小型开放经济模型核心命题（Sec. 4.4–4.6, Eq. 62–73）

经济含石油（全额出口）、非贸易品（$N$，价格调整成本 $\phi_N=10$）、本国贸易品（$H$，$\phi_T=5$）三部门，广义泰勒规则含**汇率变动平滑项 $\phi_e$**（区分僵化 vs 浮动制）：

$$\frac{1+i_t}{1+\bar{i}} = \left(\frac{1+i_{t-1}}{1+\bar{i}}\right)^{\rho_i}\left[\left(\frac{\Pi_{C,t}}{\bar{\Pi}_C}\right)^{\phi_\pi}\left(\frac{Y_t}{\bar{Y}}\right)^{\phi_y}\left(\frac{E_t}{E_{t-1}}\right)^{\phi_e}\right]^{1-\rho_i} \tag{62}$$

结合债务弹性风险溢价 UIP（Eq. 63–65）对数线性化得核心结果：

1. **Lemma 1（前瞻性名义汇率，Eq. 66）**：令 $\Gamma \equiv 1 + \chi_B\bar{b} + (1-\rho_i)\phi_e$，
   $$\hat{E}_t = \frac{1}{\Gamma}\Big\{\mathbb{E}_t[\hat{E}_{t+1}] + \hat{i}_t^w - \rho_i\hat{i}_{t-1} - (1-\rho_i)(\phi_\pi\pi_{C,t}+\phi_y\hat{Y}_t) + (1-\rho_i)\phi_e\hat{E}_{t-1} + \chi_B\bar{b}(\hat{P}_{C,t}+\hat{Y}_t-\hat{B}_t^*)\Big\} \tag{66}$$
   $\phi_e$ 越大（汇率越僵化），$\Gamma$ 越大，汇率对未来消息的权重 $1/\Gamma$ 越小且更锚定上期值 $\hat{E}_{t-1}$。

2. **Proposition 2（实际汇率分解，Eq. 68）**：假设 $\hat{P}_{F,t}^*=0$，
   $$\hat{e}_t = -s_C \hat{p}^{N/T}_t - s_H \hat{p}^{H/F}_t \tag{68}$$
   （内部相对价格渠道 + 贸易品相对国外价格渠道）。

3. **Proposition 3（CPI 通胀分解，Eq. 72–73）**：假设 $\pi_{F,t}^*=0$，
   $$\pi_{C,t} = s_C\pi_{N,t} + (1-s_C)\big[s_H\pi_{H,t} + (1-s_H)\Delta\epsilon_t\big] \tag{72}$$
   $$= s_C(\beta\mathbb{E}_t\pi_{N,t+1} + \kappa_N\widehat{MC}_{N,t}) + (1-s_C)\Big[s_H(\beta\mathbb{E}_t\pi_{H,t+1}+\kappa_H\widehat{MC}_{H,t}) + (1-s_H)\Delta\epsilon_t\Big] \tag{73}$$
   **核心权衡**：需求扩张推高 $\widehat{MC}_{N,t}, \widehat{MC}_{H,t}$ 及通胀预期（通胀力）；名义升值 $\Delta\epsilon_t < 0$ 压低进口价（通缩力）。由于 PPI 对应 $\pi_{T,t}$ 不含非贸易品，两股力量相抵使 PPI 反应平淡；CPI 含 $s_C$（校准 $\omega_C=0.70$）权重非贸易品，在 $\phi_e$ 较大时升值受阻且利率被迫宽松，通胀效应被大幅放大。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 样本分布与基准脉冲响应（Table 1 & Online Appendix Table A.1）

- **1,309 起大型发现分布（Table 1）**：1980s **387**、1990s **274**、2000s **317**、2010s **331**；地区上非洲由 41 翻倍至 81、南美由 19 增逾三倍至 60。剔除 5 个极端小国后，中位发现 NPV = **5% GDP**（$\ln\mathrm{NPV}=1.61$，IQR = 18.49% GDP）。
- **Table A.1 精确累计响应系数（NPV = 1% GDP 冲击；正文将以下系数 ×5 换算为 5% GDP 中位发现）**：

| Horizon $h$（年） | Core CPI (%) | PPI (%) | Nontradable (%) | Tradable (%) | GDP (%) | Consumption (%) | Investment (%) | Exports (%) | Imports (%) | CA/GDP (pp) | Bilateral RER ($\theta_h$) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **0** | 0.020 | -0.013 | 0.009 | 0.011 | 0.002 | 0.017 | -0.001 | 0.009 | 0.030 | -0.013 | -0.006 |
| **1** | 0.047 | -0.007 | 0.015 | -0.025 | 0.012 | 0.064 | 0.040 | 0.037 | 0.042 | **-0.026** | -0.040 |
| **3** | 0.083 | -0.028 | 0.048 | -0.008 | 0.023 | 0.146 | 0.063 | 0.003 | **0.051** | -0.009 | -0.080 |
| **4（投产前末）** | **0.113** | -0.066 | **0.057** | -0.021 | **0.027** | **0.160** | **0.073** | 0.113 | 0.036 | 0.043 | **-0.105** |
| **7** | 0.156 | 0.010 | 0.067 | 0.025 | 0.058 | 0.141 | 0.063 | 0.155 | 0.024 | **0.082** | -0.165 |
| **8** | 0.145 | 0.065 | 0.090 | 0.116 | **0.061** | 0.134 | 0.044 | **0.167** | 0.042 | 0.062 | -0.151 |
| **10** | **0.226** | -0.111 | **0.099** | 0.083 | 0.052 | 0.054 | 0.050 | 0.126 | 0.019 | 0.025 | **-0.157** |
| 国家/国家对数 | 85 | 87 | 96 | 96 | 101 | 96 | 99 | 98 | 96 | 96 | 5,270 pairs |

> **正文换算为中位规模（5% GDP）精确数值**：Core CPI $h=4$ **+0.57%**、$h=10$ **+1.13%**；非贸易品 $h=4$ **+0.29%**、$h=10$ **+0.49%**；消费 $h=4$ **+0.80%**、投资 $h=4$ **+0.37%**、GDP $h=4$ **+0.14%** / $h=8$ **+0.31%**；出口 $h=8$ **+0.84%**；CA/GDP $h=1$ **-0.13 pp**、$h=7$ **约 +0.4 pp**；双边 RER 升值幅度为 $\theta_h \times \ln(1.05)$：$h=4$ **0.51%**、$h=10$ **0.77%**（约 2/3 发生在开采前）。

### 3.2 汇率制度分组与模型模拟对比（Figures 7 & 11 视觉近似读数）

- **实证按 Ilzetzki et al. (2019) 固定主导制度分组（Figure 7，PDF p.72，视觉近似读数；1% GDP 冲击）**：
  - **僵化汇率制（60 国，Codes 1–2）**：CCPI 在 $h=4$ 约 **+0.09%**、$h=5$ **+0.11%**、$h=10$ **+0.20%**（90% CI 自 $h=4$ 起严格高于零）；非贸易品 $h=5$ 峰值约 **+0.075%**（90% CI 全程显著高于零）。
  - **浮动汇率制（22 国，Codes 3–4）**：CCPI 点估计约 +0.18%–+0.22%（$h=10$ ~+0.6%），但 **90% 置信带极宽（-0.3% 至 +0.7%）全程跨零**；非贸易品点估计约 **-0.2% 至 -0.7%** 且 90% CI 跨零。
- **DSGE 模型基准校准（Table 4）**：$\beta=0.943, \sigma=1, \gamma=1, \chi=5.78, \delta=0.10, \omega_C=\omega_I=0.70, \omega_H=0.60, \xi=0.44, \eta=\eta^*=1.50, \phi_N=10, \phi_T=5, \psi_h=1.4, \rho_i=0.84, \phi_\pi=1.50, \phi_y=0.125, \phi_e^{\text{base}}=2.4$。
- **模型汇率制度灵敏度（Figure 11，PDF p.76，视觉近似读数；1% GDP 冲击）**：
  - 浮动（$\phi_e=0.5$）：CPI $h=0$ **+0.025%**、$h=1$ 峰值 **+0.035%**、$h=4$ 回零、$h=10$ **-0.11%**；
  - 僵化（$\phi_e=3/4/5$）：$h=0$ **+0.12%–0.14%**、$h=3$–$4$ 峰值 **+0.21% / +0.23% / +0.25%**、$h=10$ 仍高企于 **+0.16% / +0.19% / +0.22%**。
- **模型预期滞后灵敏度（Figure 9，PDF p.74，视觉近似读数；$\phi_e=2.4$）**：$j=5/7/10/13$ 年峰值分别约 **+0.185% / +0.168% / +0.142% / +0.118%**。

### 3.3 稳健性与审计警示

- **10 项稳健性全部通过（Appendix B.1–B.10）**：仅限发生过发现的国家、4/6 年投产滞后门槛、前 3 年均油价估值 NPV、7 年预期滞后 NPV、广义可贸易/非贸易品分类（含农林/建筑）、改用年通胀率、控制勘探资本开支与“资本账户开放度×美国货币政策冲击”、BIC 选滞后、Mei et al. (2026) Split-Panel Jackknife（SPJ）Nickell 偏差修正。
- **审计警示**：(1) **事后过滤偏差**：剔除实际投产 <5 年的 336 起发现使用了 ex-post 信息（虽 4/6 年门槛稳健，但实盘中无法预知未来是否被监管拖延）；(2) **Rystad 商业数据库依赖**及年度低频样本限制，**不构成可高频复现的量化交易信号**；(3) 固定国家汇率制分组牺牲了制度变迁信息（为避免货币危机内生性，但浮动组仅 22 国导致置信带较宽）。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Futures（外汇/汇率驱动、能源与利率）** | `adapt_needed` | Rystad 油田发现数据属商业另类数据库（可关注重大主权级新油气发现/能源 CAPEX 公告事件代替），配合双边 RER、核心 CPI/PPI 与汇率制度分类（Ilzetzki et al.）。 | 核心启示为**资源国/能源出口国宏观叙事交易框架**：(1) 在**僵化/盯住汇率制的资源国**（如中东海湾或部分管理浮动国），重大未开采资源/产能预期冲击将在**投产前数年即推升核心通胀与服务价、带来经常账户阶段性恶化**；(2) 在**自由浮动汇率制资源国**（如澳元、加元、挪威克朗、巴西雷亚尔），正向未来资源财富消息首要通过**名义汇率即时升值**定价，CPI 通胀冲击极弱；(3) 可将该“需求通道 vs 汇率通道”分解思维推广至**中国/新兴市场重大产业政策或基础设施投资预期冲击**（news shock）对汇率与国债收益率曲线的长周期影响分析。 |
| **Ashare_LFT（A 股）** | `not_applicable` | 年度跨国宏观资源发现模型，无 A 股截面映射。 | 仅作宏观研究背景参考，无直接选股或低频策略迁移价值。 |
| **hft_maker（高频做市）** | `not_applicable` | 年度宏观 DSGE 与局部投影，无高频信号。 | 不适用。 |
