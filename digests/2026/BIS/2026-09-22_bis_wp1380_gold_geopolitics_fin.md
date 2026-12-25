---
schema_version: '2.0'
doc_id: bis_wp1380_gold_geopolitics_fin
title: 'Chasing El Dorado: gold under shifting geopolitical and financial conditions'
source_type: academic_paper
institution: BIS
institution_type: independent_research
source_channel: BIS Working Papers
series: BIS Working Papers No 1380
authors:
- Rafael Guerra
- Gabriel Zelpo
report_date: '2026-09-22'
year: '2026'
publish_date: '2026-09-22'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- futures_commodity
- multi_asset
applicable_assets:
- futures_commodity
- etf_lof
- fx_crypto
- multi_asset
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: adapt_needed
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: not_applicable
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- macro_cycle_clock
- cta_trend_momentum
- allweather_risk_parity
economic_l1:
- macro_cross_asset
- momentum_trend
economic_l2:
- liquidity_rates_fx
- growth_inflation_credit
- ts_momentum
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- rates_macro_indicators
- alt_text_nlp_graph
reproducibility: needs_feature_eng
methodology:
- statistical_econometric
- time_series_signal
- event_study
kb_status: tier1_verified
external_report_ids:
- BIS:WP1380
source_url: https://www.bis.org/publications/working-paper-1380-chasing-el-dorado-gold-under-shifting-geopolitical-and-financial-condition
digest_rel_path: digests/2026/BIS/2026-09-22_bis_wp1380_gold_geopolitics_fin.md
abstract: 论文（BIS Working Papers No 1380，2026年9月22日）使用1990年1月–2026年3月月度数据与状态依赖局部投影（Jordà 2005），系统剖析地缘政治风险（GPR，Caldara & Iacoviello 2022）对现货黄金收益（USD/盎司）的动态与非线性安全港效应。针对2024–26年金价飙升逾130%（月均回报2.6%、SD 4.2%，远高于1990–2023年均0.5%）而传统上“高地缘风险伴随金融条件收紧”历史规律发生解耦的现象，研究首先将GPR总指数、威胁（Threats）与已实现事件（Acts/Events）对VIX回归取标准化残差以剥离纯金融避险（flight-to-quality），再条件化于滞后一期的地缘升温状态与高盛美国金融条件指数（GS US FCI）。线性基准下，1标准差GPR威胁在当月（h=0）推升金价+0.45%（表1汇总≈0.5%），而GPR事件在滞后4个月（h=4）累计峰值达+0.60%（解释既有文献仅看同期而误判事件无效）。进入状态依赖后，松金融条件与地缘升温显著放大金价响应，两者叠加的Regime 4（宽松FCI + 上行GPR）产生最大且最快效应：威胁在h=0跳升约+1.3%，事件在h=0即升+0.7%并在h=3峰值达约+1.2%（表1）。机制拆解表明，传导主要经由“信用与流动性风险渠道”（低GS FCI信用利差或低BBB利差状态下，威胁+0.6%–0.7%、事件h=4峰值+0.9%，高利差状态下不显著），而非静态利率水平衡量的“机会成本渠道”（高短端/长端利率水平下响应反而更强，达+1.4%）；但若改按美联储降息周期划分，降息期内威胁+0.6%、事件h=4 +0.8%，加息期不显著。结论对央行购金、3个月金价动量、Du et al. (2026) 美债便利收益率及美国财政政策不确定性均保持稳健。
---

# Chasing El Dorado: gold under shifting geopolitical and financial conditions

## 1. 元数据与来源说明

- **标题**：Chasing El Dorado: gold under shifting geopolitical and financial conditions
- **作者**：Rafael Guerra（BIS）、Gabriel Zelpo（BIS & Central Bank of Chile）
- **机构归属**：`BIS`（`independent_research`）
- **系列与日期**：*BIS Working Papers* No 1380，封面印刷 `October 2026`，正文第 1 页（PDF p.3）落款 **`22 September 2026`**（共 44 页；BIS 官网发布线索为 `2026-10-06`）
- **来源链接**：<https://www.bis.org/publications/working-paper-1380-chasing-el-dorado-gold-under-shifting-geopolitical-and-financial-condition>
- **核验方式**：全文 44 页提取文本通读（正文中个别数学控制字符引发二进制检测），并使用 `fitz` 渲染视觉核验 PDF 第 11、18、19 页（Eq. 4–7 及 Figures 6–7），确认 `FCI_{t-1} ≥ \overline{FCI}` 等均值横线记号。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 正交化地缘政治风险冲击（剥离 VIX 金融风险，Sec. 3.1 Eq. 1）

为分离**纯地缘安全港效应（safe-haven）**与**一般金融避险（flight-to-quality）**，分别对总指数 GPR、地缘威胁 GPRT（战争/军事/核/恐怖威胁）、已实现事件 GPRA（战争爆发/升级/恐袭）对 VIX 回归并标准化残差（$k \in \{G, T, A\}$）：

$$\mathrm{GPR}^k_t = \alpha + \beta\,\mathrm{VIX}_t + \hat{\varepsilon}^k_t, \qquad \mathrm{GPR}^{k,\perp F}_t = \hat{\varepsilon}^k_t \quad (\text{standardized}) \tag{1}$$

### 2.2 线性与状态依赖局部投影（Sec. 3.2–3.3 Eq. 2–8）

月度黄金现货对数收益定义为 $y_t = \mathrm{returns}_t = 100 \Delta\log P^{\mathrm{gold}}_t$（USD/盎司），样本 `1990m1–2026m3`。

- **线性基准局部投影（Eq. 2）**：
  $$\sum_{s=0}^H y_{t+s} = \alpha_H + \beta_H \mathrm{GPR}^{k,\perp F}_t + \sum_{i=1}^p \gamma_{H,i} y_{t-i} + \Gamma_H' X_t + \varepsilon_{t+H} \tag{2}$$
  控制向量 $X_t$ 包含：名义广义美元指数对数、10 年期美债收益率、美国工业生产对数、油价对数、VIX 指数，以及在回归某一子指数（T 或 A）时控制另一子指数；滞后阶数 $p$ 由 AIC 选定；使用带宽至少为 $H$ 的 Newey–West（HAC）标准误。

- **两状态交互局部投影（Eq. 3–4）**：滞后一期状态变量 $D_t = \mathbf{1}\{S_{t-1} = \text{High state}\}$：
  - **地缘升级状态** $D_t^G = \mathbf{1}\{\Delta\mathrm{GPR}_{t-1} \ge 0\}$；
  - **金融条件收紧状态** $D_t^F = \mathbf{1}\{\mathrm{FCI}_{t-1} \ge \overline{\mathrm{FCI}}\}$（GS US FCI 高于样本均值即偏紧，低则宽松）。
  $$\sum_{s=0}^H y_{t+s} = \alpha_H + \beta_H \mathrm{GPR}^{k,\perp F}_t + \delta_h D_t + \theta_H(\mathrm{GPR}^{k,\perp F}_t \times D_t) + \sum_{i=1}^p \gamma_{H,i} y_{t-i} + \Gamma_H' X_t + \varepsilon_{t+H} \tag{3}$$

- **四象限联合状态（Eq. 5–8）**：
  $$R_t^1 = D_t^F D_t^G\;(\text{紧 FCI, 升 GPR}), \quad R_t^2 = D_t^F(1-D_t^G)\;(\text{紧 FCI, 降 GPR})$$
  $$R_t^3 = (1-D_t^F)(1-D_t^G)\;(\text{松 FCI, 降 GPR}), \quad R_t^4 = (1-D_t^F)D_t^G\;(\text{松 FCI, 升 GPR})$$
  对每个象限 $j\in\{1,2,3,4\}$ 单独估计局部投影（避免完全饱和共线性），累计脉冲响应 $\mathrm{CIRF}^j(H) = \beta_H^j + \theta_H^j$，检验核心假设 $\beta_H^4 + \theta_H^4 > \max_{q\in\{1,2,3\}}(\beta_H^q + \theta_H^q)$。

### 2.3 两大传导机制阈值检验（Sec. 6）

在 Eq. (3) 中分别将状态变量 $S_{t-1}$ 替换为：
1. **信用与流动性风险渠道（$CR_t$）**：GS US FCI 信用利差子项（稳健性检验用 **US BBB 企业债利差**），高于均值视为“高信用/流动性约束状态”；
2. **机会成本渠道（$OC_t$）**：GS US FCI 短端利率子项（稳健性检验用长端利率子项），高于均值视为“高持有机会成本状态”；补充检验按**美联储政策利率变动符号**区分加息（$\Delta i > 0$）vs 降息周期。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 2024–26 市场背景与解耦特征（Sec. 1）

- **黄金体量与储备地位（脚注 1）**：地上黄金存量估值约 **30 万亿美元**（比肩美债体量）；2025 年末黄金占全球官方储备 **超 20%**，超越欧元成为第二大储备资产。
- **2024–26 收益异常（脚注 3 & 正文 p.2–3）**：1990–2023 年黄金月均回报 **0.5%**；2024 年起月均回报飙升至 **2.6%**（月度标准差 **4.2%**），2024 年 1 月至 2026 年 4 月高点累计涨超 **130%**。期间美联储累计降息 **175 bp**、美国 BBB 信用利差收窄近 **100 bp**、美元指数走弱约 **11.5%**，打破了历史“地缘风险升温→金融条件收紧”的常规相关性（Figure 1）。

### 3.2 主回归与四象限累计峰值响应汇总（Table 1 + Sec. 5.1–5.4 正文精确值）

1 标准差正交化 GPR 冲击对黄金累计收益率的响应（%）：

| 设定 / 状态 | GPR Events（已实现事件） | GPR Threats（地缘威胁） | 备注与置信度 |
|---|---:|---:|---|
| **线性基准（Linear）** | **≈0.6%**（正文 0.60%，$h=4$，99% CI） | **≈0.5%**（正文 0.45%，$h=0$，90% CI） | 威胁即时短促，事件滞后至 $h=4$ 达峰（纠正 Baur & Smales 2020 仅看同期误判） |
| **地缘升温态（Rising GPR）** | **≈0.8%**（$h=2$ 峰值） | **≈1.0%**（$h=0$，随后 $h=3$ 反转消退） | 降级态下威胁全程不显著，事件较弱且滞后至 $h=4$ |
| **宽松金融条件（Loose FCI）** | **≈1.0%**（$h=6$ 峰值） | **≈0.6%**（$h=0$） | 紧 FCI 下多数期限不显著，威胁在 $h=2$ 甚至转负 |
| **R1: 紧 FCI + 升 GPR** | **-0.8%**（$h=1$ 短暂负向，后不显著） | **+0.5%**（$h=0$ 短暂正向，后不显著） | 正文 Sec. 5.4 |
| **R2: 紧 FCI + 降 GPR** | 全程不显著 | **-0.6%**（$h=1,2$） | 正文 Sec. 5.4 |
| **R3: 松 FCI + 降 GPR** | **+1.0%**（$h=4$ 后正向） | 全程不显著 | 正文 Sec. 5.4 |
| **R4: 松 FCI + 升 GPR（核心）** | **≈1.2%**（$h=0$ 即 **+0.7%**，$h=3$ 峰值 **+1.2%**） | **≈1.3%**（$h=0$ 峰值） | **效应最强且最快**：事件不再滞后 4 个月，当月即大幅 repricing |

### 3.3 机制拆解：信用流动性风险 vs 机会成本（Sec. 6, Figures 9–13）

| 检验指标 | 低状态（Low / Easing） | 高状态（High / Tightening） | 结论 |
|---|---|---|---|
| **GS FCI 信用利差**（Fig. 9） | 威胁 $h=0$ **+0.7%**；事件 $h=4$ **+0.9%** | 均不显著 | **支持**信用/流动性约束渠道（资产负债表空间决定再平衡能力） |
| **US BBB 企业债利差**（Fig. 10） | 威胁 $h=0$ **+0.6%**；事件 $h=4$ **+0.9%** | 均不显著 | **稳健验证** |
| **GS FCI 短端利率水平**（Fig. 11） | 均不显著 | 威胁 $h=0$ **+0.6%**；事件 $h=4$ **+1.4%** | **反驳**静态利率水平机会成本假设（高利率期反而更强） |
| **GS FCI 长端利率水平**（Fig. 12） | 与短端一致 | 响应更强 | **反驳**静态利率水平机会成本假设 |
| **美联储升降息周期**（Fig. 13） | 降息期：威胁 $h=0$ **+0.6%**；事件 $h=4$ **+0.8%** | 加息期：均不显著 | **部分支持**货币周期维度（宽松预期而非低利率水平本身） |

### 3.4 四项稳健性与审计警示（Sec. 7）

1. **全球央行净购金（WGC 月频，Fig. 15）**：GPR 威胁冲击 5 个月后央行净购金上升（预防性增持）；但**已实现事件冲击后 5–6 个月央行反而净卖出黄金**（变现流动性应急），证明央行购金并非基线金价上涨的唯一驱动。
2. **黄金 3 个月动量**（$m_{t-1}=100(\log P_{t-1}-\log P_{t-4})$）：控制后结论不变。
3. **美债便利收益率（Du, Keerati & Schreger 2026，5Y G10）**：便利收益率自 2011 年近 1% 一路降至 2019 年后转负。加入控制后，**线性 GPR 效应减弱并失去显著性，但论文核心的非线性状态依赖效应依然显著**！
4. **美国财政政策不确定性（Hong, Ke & Nguyen 2024）**：控制后基本不变。

**审计警示**：
- **原文符号与潜在问题**：(i) 回归 Eq. (1) 为全样本 in-sample 残差化，实盘构建信号必须改为滚动/扩展窗口正交化以避免前视偏差；(ii) $\overline{\mathrm{FCI}}$ 同样为全样本均值，实盘需用滞后滚动均值/分位数；(iii) Eq. (2) 中 `X_t` 含同期宏观控制变量（作者脚注 7 称滞后 1 期亦稳健），但对交易策略须全部严格滞后一期；(iv) 原文未披露各象限样本月数占比（`R4` 在 2024–26 集中出现，需警惕小样本自由度及外推风险）；(v) 正文多处文字有轻微拼写笔误（如 `scalation`、`Intutively`、`Moskowitz, Ooi, and Pederse`），且 Figure 8a/8b 右上标注 `238.9%` 与正文 `130%`（图 2 写 `138.9%`）存在不一致，**明显为图面排版标注瑕疵，引用区间涨幅应以正文“Jan 2024–Apr 2026 超 130%”及原始行情核验为准**。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Futures（黄金 AU / 白银 AG / 宏观 CTA）** | `direct` | 月频/周频 Caldara-Iacoviello GPR（开源免费）、VIX、GS US FCI / US BBB 信用利差 / 美元指数 / 美债收益率 / Fed 利率周期（FRED/Bloomberg/Wind 可得），**无需 L3/盘口**。 | **一级贵金属择时框架**：(1) **摒弃单一“避险必涨金”静态假设**，上线 `Regime 4` 门控信号：仅在**低信用利差/宽松 FCI 或美联储降息周期**内放大 GPR 威胁与事件的多头权重；在**高 BBB 利差/紧信用（如 2020-03 流动性危机）**环境下严格禁用“地缘事件追多黄金”，防范保证金追缴引发的抛售回撤；(2) 利用 `GPR Threats`（$h=0$ 快变量，适宜短波段）与 `GPR Acts`（常态滞后 4 个月、R4 下 0–3 个月持续走强，适宜中线波段）的久期差异优化黄金 AU 持仓窗口；(3) 实盘必须将 VIX 残差化与 FCI 均值阈值改为因果滚动窗口。 |
| **ETF / LOF（黄金 ETF / 跨境商品 ETF）** | `direct` | 同上（日/月频宏观 + GPR 公开数据）。 | 直接适用于国内黄金 ETF（518880 等）中频宏观仓位调节与风险预算；需叠加人民币汇率（USD/CNH）折算影响（美元走弱+地缘升温共振期内盘涨幅会弱于外盘）。 |
| **Ashare_LFT（A 股黄金/军工/资源板块）** | `adapt_needed` | 同上，叠加以黄金股、有色金属、国防军工行业指数月收益做本地重标定。 | 检验 `R4`（宽松金融条件 + GPR 升温）对 A 股黄金开采与军工板块相对收益的非线性放大效应；注意 A 股高风险偏好周期与美债/美元 FCI 并非完全同步，需补充国内信用利差（AA-国开）对照测试。 |
| **hft_maker（高频做市）** | `not_applicable` | 月度宏观安全港状态研究。 | 不适用于日内做市；仅在重大地缘突发新闻窗口防范黄金期货波动率跳升。 |
