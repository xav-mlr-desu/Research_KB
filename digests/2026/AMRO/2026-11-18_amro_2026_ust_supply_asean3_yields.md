---
schema_version: '2.0'
doc_id: amro_2026_ust_supply_asean3_yields
title: Spillovers from U.S. Treasury Supply Shocks to ASEAN+3 Government Bond Yields
source_type: academic_paper
institution: AMRO
institution_type: independent_research
source_channel: AMRO Analytical Note
series: Analytical Note
authors:
- Rui (Aruhan) Shi
- Fan (Dora) Xia
report_date: '2026-11-18'
year: '2026'
publish_date: '2026-11-18'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cross_border
primary_assets:
- rates_bond
- futures_treasury
applicable_assets:
- rates_bond
- futures_treasury
- credit_bond
- fx_crypto
- multi_asset
migration_matrix:
  cn_equity: not_applicable
  futures_commodity: not_applicable
  futures_index: adapt_needed
  futures_treasury: direct
  etf_lof: adapt_needed
  convertible_bond: not_applicable
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- treasury_rates_curve
- macro_cycle_clock
economic_l1:
- macro_cross_asset
- valuation_carry_term
economic_l2:
- liquidity_rates_fx
- rates_yield_curve_carry
- growth_inflation_credit
input_freq: event_irregular
holding_horizon: short_swing
data_tiers:
- rates_macro_indicators
- holdings_flow_inst
reproducibility: needs_feature_eng
methodology:
- event_study
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- AMRO:2026_UST_SUPPLY_SPILLOVERS
source_url: https://www.amro-asia.org/spillovers-from-u.s.-treasury-supply-shocks-to-asean3-government-bond-yields
digest_rel_path: digests/2026/AMRO/2026-11-18_amro_2026_ust_supply_asean3_yields.md
abstract: 东盟与中日韩宏观经济研究办公室（AMRO）分析报告采用局部投影法（Local Projections）研究美国国债供给冲击（以剔除 GDP/PCE/CPI 及 FOMC 撞期日后的美国财政部季度再融资公告日 10Y 美债收盘到收盘收益率变动作为代理变量）向 7 个 ASEAN+3 经济体（中国、印尼、日本、韩国、马来西亚、新加坡、泰国）2Y 与 10Y 本币国债收益率的跨境溢出。实证发现：(1) 溢出高度集中于长端（10Y），短端（2Y）在所有预测期均统计不显著（散点回归斜率 10Y 为 0.03、1% 显著；2Y 为 0.00）；(2) 10Y 收益率在公告后第 2–3 个交易日达到峰值传导约 28%（美债每上行 10 bp，区域 10Y 上行约 2.8 bp），随后衰减并在第 3 日后失去统计显著性；(3) 相比之下，FOMC 货币政策冲击同时推升短长两端且更强更持久（第 5 日 2Y 传导约 2.6 bp、10Y 约 4.6 bp / 10 bp 美债变动）；(4) 机制异质性显示，外资持有本币国债占比较高及政府总债务/GDP 较高的经济体对美债供给冲击反应更强、更持久，印证了“全球久期期限溢价重定价 + 主权财政可持续性风险重定价”双通道。
---

# Spillovers from U.S. Treasury Supply Shocks to ASEAN+3 Government Bond Yields

## 1. 元数据与来源说明

- **标题**：Spillovers from U.S. Treasury Supply Shocks to ASEAN+3 Government Bond Yields
- **作者**：Rui (Aruhan) Shi、Fan (Dora) Xia（AMRO Financial Surveillance Group）；审阅 Runchana Pongsaparn，签发 Abdurohman
- **机构归属**：`AMRO`（`independent_research`）
- **系列与日期**：AMRO **Analytical Note**，PDF 首页印制日期 **November 18, 2026**（共 11 页；PDF `creationDate` 为 `2026-11-17`）
- **来源链接**：<https://www.amro-asia.org/spillovers-from-u.s.-treasury-supply-shocks-to-asean3-government-bond-yields>
- **核验方式**：全文 11 页提取文本逐节通读，并用视觉图像渲染核验 Pages 2–7（Figures 1–11），提取了散点图向量内嵌的精确 OLS 回归方程与局部投影脉冲响应曲线特征。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 美债供给冲击与货币政策冲击识别（Sec. II, III & Annex I）

为克服跨时区交易窗口错配（美国财政部公告与 FOMC 决议发生在亚洲市场收盘后），论文按以下事件日代理变量构造外部冲击：
- **财政供给冲击（Treasury Refunding Shocks）**：取美国财政部季度再融资公告日（Quarterly Refunding Announcement dates）当日 10Y 美债收益率日度变化（`close(t-1) → close(t)`，单位：bp）。剔除与美国 GDP、PCE、CPI 发布日或 FOMC 决议日重合的事件（数据来源：ALFRED 实时版本日历）。
  - 原始事件 112 次 → 剔除 44 次 → 保留 **68 次**（`1997-07-30` 至 `2025-02-05`）；受亚洲开盘报价起始限制，散点图有效样本为 **38 次**（`2007-05` 至 `2025-02`）。
- **货币政策冲击（FOMC Shocks）**：取 FOMC 决议日（2023-12-13 前取自 Bauer & Swanson 2023，2024 起取自美联储官方日历）当日 10Y 美债收益率日度变化（`close(t-1) → close(t)`，单位：bp），同样剔除 GDP/PCE/CPI 撞期日（原始 361 次 → 剔除 50 次 → 保留 **311 次**，`1988-02-04` 至 `2023-12-13`）。
- **区域响应变量**：为剥离次日亚洲本地无关交易干扰，采用跨日开盘跳空窗口 `close(t) → open(t+h)`，其中 $h = 1, \dots, 10$ 交易日，$t$ 为事件日当日或之前最近的区域交易日。

### 2.2 国家固定效应面板局部投影模型（Annex II）

对每类冲击、期限（2Y / 10Y）与滞后阶 $h = 1, \dots, 10$，分别用 OLS 估计面板局部投影（标准误按事件日聚类，报告 90% 置信区间）：

$$\Delta y_{c, e, h} = \alpha_c + \beta_h \times \text{shock}_e + \varepsilon_{c, e, h}$$

- 其中 $\Delta y_{c, e, h}$ 为经济体 $c$ 在事件 $e$ 后第 $h$ 个交易日的本币国债收益率变动（bp）；$\alpha_c$ 为国家固定效应；$\text{shock}_e$ 为事件日 10Y 美债收益率变动（bp）。
- **子样本异质性标准化（Sec. II, Annex II）**：为防止高波动市场主导估计，先将各经济体收益变动除以其**全样本日度收盘收益率变动标准差**（跨 $h$ 固定），再按两项结构特征的中位数二分：
  1. **外资持有本币国债占比**（Arslanalp & Tsuda 2012/2014 口径，2006–2025 年末均值）；
  2. **政府总债务 / GDP**（IMF WEO 口径，全样本均值）。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 样本范围与背景特征（Figure 1 & Annex I）

- **样本经济体（7 个）**：中国（CN）、印尼（ID）、日本（JP）、韩国（KR）、马来西亚（MY）、新加坡（SG）、泰国（TH）；中国香港与菲律宾因数据质量问题剔除。
- **开盘报价可得性**：JP 与 SG 始于 2006–2007，其余经济体始于 2011 年中（整体 Bloomberg 数据范围 `2000-01-03` 至 `2026-09-17`）。
- **美债供需背景（Figure 1 视觉读数，至 2026Q1）**：公众持有联邦债务占 GDP 比率由 2000 年初约 **35%** 攀升至 2026Q1 接近 **100%**；同期美联储持仓占比由 2022 年高点约 **24%** 回落至约 **13%**，外国官方持仓占比自 2014 年高点约 **35%**（总堆叠柱 ~52%）持续降至约 **13%**（2026Q1 美联储+外国官方合计降至约 **26%**）。
- **典型案例（Sec. I）**：2026 年 8 月 19 日美国财政部宣布将长期名义美债流动性支持回购上限由单次 20 亿美元翻倍至至少 40 亿美元（9 月 9 日生效），长端收益率仅短暂下行后即反弹。

### 3.2 关键实证对比（原文正文精确表述 + 向量图内嵌回归式 + 曲线视觉读数）

**A. 散点图 pooled OLS 拟合（Figures 2–3, 38 次公告, 2007-05 至 2025-02, Tukey 1.5×IQR 去极值）**：
- **2Y 收益率（Fig. 2 图内精确式）**：`y = -0.12 + 0.00 x`（统计**不显著**）。
- **10Y 收益率（Fig. 3 图内精确式）**：`y = 0.02 + 0.03 x`（**1% 水平显著**，图注注记按公告日聚类仅供参考）。

**B. 局部投影脉冲响应对比（每 +10 bp 美债 10Y 冲击对应的区域收益率 bp 变化）**：

| 冲击类型 | 期限 | 峰值时点 | 峰值传导幅度（正文表述 / 图读数） | 持续性与显著性（90% CI） |
|---|---|---:|---:|---|
| **美债季度再融资供给冲击** | 2Y | — | 全期不显著（Fig. 4 视觉读数 $h=1\text{–}5$ 约 `0.00` 左右，$h=7\text{–}8$ 降至约 `-0.3 bp/bp`？注：单位见下方审计警示） | **所有 $h=1\text{–}10$ 均不显著** |
| **美债季度再融资供给冲击** | **10Y** | **第 2–3 交易日** | **约 +2.8 bp / +10 bp**（正文；Fig. 5 曲线读数 $h=1$ 约 +0.09，$h=2$ 约 +0.27，$h=3$ 约 +0.28 bp/1bp） | 第 1–3 日显著，**第 3 日后迅速回落且不再显著** |
| **FOMC 货币政策冲击** | **2Y** | **第 5 交易日** | **约 +2.6 bp / +10 bp**（正文；Fig. 10 曲线读数 $h=5$ 约 +0.26 bp/1bp） | $h=2\text{–}10$ 持续显著为正 |
| **FOMC 货币政策冲击** | **10Y** | **第 5 交易日** | **约 +4.6 bp / +10 bp**（正文；Fig. 11 曲线读数 $h=5\text{–}6$ 约 +0.46 bp/1bp） | $h=2\text{–}10$ 持续显著为正，且显著高于供给冲击 |

**C. 子样本传导异质性（Figures 6–9，单位：本国日波动率 SD / 1 bp 冲击，视觉近似读数）**：
- **外资持仓分组（Figs. 6–7）**：低外资组峰值约 **+0.05 SD**（$h=2$），第 3 日即转弱、第 4 日转负；高外资组峰值更高约 **+0.075 SD**（$h=3$），第 4 日仍维持 **+0.07 SD**，且 90% 置信区间显著期更长。
- **公共债务分组（Figs. 8–9）**：低债务组峰值仅约 **+0.04 SD**（$h=2$），$h=2$ 后即失显并迅速衰减；高债务组峰值达约 **+0.078 SD**（$h=3$），$h=1\text{–}4$ 显著为正，印证财政脆弱性放大主权风险溢价重定价。相反，正文指出 FOMC 冲击在高/低债务组间并无系统性集中差异（未附表）。
- **主权 CDS 分组（脚注 9）**：高 CDS 组在部分期限上 2Y 反应略大，但 10Y 差异总体不显著且对分组样本期敏感。

### 3.3 审计警示与原文瑕疵

- **日频代理噪音**：未使用财政部公告前后 30 分钟高频窗口（因缺乏该数据），日频 `close-to-close` 变动可能混入同日其他非 GDP/PCE/CPI/FOMC 新闻噪音；同时正文未报告中国单独的国别回归系数（仅给出 7 国池化结果与散点图）。
- **图注/单位细节差异**：(1) Figures 2–3 y 轴写 `(basis point)`，x 轴为 bp 冲击，但图内 10Y 斜率 `0.03` 与 Fig. 5 峰值 `~0.28 bp/1bp` 之间差约 10 倍——**高度疑因 Fig. 2–3 未去极值/开盘跨日窗口差异，或图中斜率受 `y` 轴尺度（`-1.5` 至 `+1.5` 极窄范围，实际更像 `%` 或单日低波经济体缩放/截断极值）影响**，使用前切勿直接混用 Fig. 3 斜率 `0.03` 与 Fig. 5 峰值 `0.28`！原文亦未提供任何数值回归表供交叉核对；(2) 正文脚注 1 写数据截至 `September 3, 2026`，而 Annex I 写 `2026-09-17`；(3) Annex I 提及 FOMC `311 retained` 截止 `2023-12-13`，未更新 2024–2026 年新增 FOMC 事件的保留总数。
- **小样本风险**：尽管剔除了撞期日，有效财政再融资事件仍仅 38–68 次，90% 置信带在 $h \ge 4$ 迅速发散，外推至单一市场（如中国国债）时须重新做国别回归验证。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Futures（国债期货 TL / T / TF / TS）** | `direct` | 需美债 10Y 日频收益率、美国财政部季度再融资日历与 FOMC 日历（均公开免费）、以及国内国债期货开盘/收盘价；**可零成本复现事件窗口策略框架**。 | **重点用于长端国债期货（T / TL）与陡峭化曲线交易（2s10s）的事件择时**：(1) 中国虽属“低外资参与、相对低中央政府显性债务”分组，但仍处样本内，建议单独检验 2011–2026 中国 10Y 国债及 T/TL 期货对“美债季度再融资公告日”的 $h=1\text{–}3$ 日短窗口反应与冲高回落均值回归；(2) **区分两类冲击**：FOMC 冲击需同时防范 TS/TF/T 全曲线联动且持仓周期更长（~5 日），而财政供给冲击仅重点盯防长端（T/TL）及 `10Y-2Y` 期限利差陡峭化，且通常第 3 日后动能衰竭，适合反手均值回归而非趋势追空；(3) 注意结合国内资金面与央行操作对冲因素，不宜机械照搬 7 国池化 28% 传导系数。 |
| **Futures（股指期货 IF / IC / IM）** | `adapt_needed` | 可将“美债供给冲击 vs FOMC 冲击”作为长端无风险折现率事件特征因子引入。 | 长端美债供给冲击主要抬升期限溢价而非政策利率路径，若触发国内长端利率短线跳升，可观测对高久期成长板块（创业板/IC/IM）的短期折现率压制，验证 1–3 日脉冲是否显著。 |
| **Ashare_LFT（A 股/固收+ ETF）** | `adapt_needed` | 公开宏观事件日历即可构造事件哑变量与冲击强度因子。 | 可作为“固收+”与国债 ETF（如十年国债/30 年国债 ETF）资产配置的外部久期风险预警指标；同时关注报告提示的新兴风险来源——**AI 基础设施大规模发债对全球久期供给的挤出效应**（Lu & Xia, 2026）。 |
