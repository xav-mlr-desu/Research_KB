---
schema_version: '2.0'
doc_id: bis_wp1406_fx_tariff_liberation
title: 'When a tariff announcement is not a trade shock: evidence from FX trading around the “Liberation Day”'
source_type: academic_paper
institution: BIS
institution_type: independent_research
source_channel: BIS Working Papers
series: BIS Working Papers No 1406
authors:
- Juliana Robbert
- Vladyslav Sushko
- Frank Westermann
report_date: '2026-12-10'
year: '2026'
publish_date: '2026-12-10'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cross_border
primary_assets:
- fx_crypto
applicable_assets:
- fx_crypto
- futures_index
- multi_asset
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: adapt_needed
  futures_index: adapt_needed
  futures_treasury: adapt_needed
  etf_lof: adapt_needed
  convertible_bond: not_applicable
  options: adapt_needed
research_domain: event_driven
strategy_tracks:
- macro_cycle_clock
- hk_cross_border
- optimal_execution_tca
economic_l1:
- liquidity_microstructure
- macro_cross_asset
- order_flow_positioning
economic_l2:
- turnover_amihud_illiq
- liquidity_rates_fx
- order_flow_ofi_trade
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
- rates_macro_indicators
- holdings_flow_inst
reproducibility: needs_alt_or_external_data
methodology:
- event_study
- statistical_econometric
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- BIS:WP1406
source_url: https://www.bis.org/publications/working-paper-1406-when-tariff-announcement-not-trade-shock-evidence-fx-trading-around-liberation-day
digest_rel_path: digests/2026/BIS/2026-12-10_bis_wp1406_fx_tariff_liberation.md
abstract: 2025 年 4 月 2 日美国“解放日”关税公告恰逢 BIS 三年一度外汇市场调查月份，当月全球 FX 日均成交量创历史新高 $9.6T（较趋势反事实预测高出 $1.5T，其中约 80% 的意外增量来自即期交易 spot）。论文利用 CLS 日频即期成交数据（17 个美元对 + 23 个非美元对，覆盖 18 种货币，含银行间与非银对手方拆分），采用事件研究法与双向固定效应动态双重差分（Dynamic DiD），并在剥离 66 日趋势均值与 AR(6)+星期效应后的“意外成交残差”上重复检验。实证得出五大反直觉结论：（1）即期成交量确实在 4 月 2 日次日显著飙升（对数增量峰值约 +0.7–0.8），但高度短暂（总成交 6–10 个交易日回归正常）；（2）受关税冲击货币、高对美贸易敞口货币及“高贸易敞口×受关税”组合与对照组间不存在显著差异；（3）美元对与非美元对反应无显著差异，且美国银行针对受冲击货币的买美元与卖美元方向对称；（4）成交飙升几乎完全由银行间（interbank）“烫手山芋”式风险分担驱动，而非进出口企业等非银客户（注：该组存在显著平行趋势偏离，需审慎解读）；（5）意外成交残差仅持续 3 个交易日即在 4 月 9 日“90 天暂停”公告前消退。辅以 2001–2025 年 BIS 三年调查跨国回归（Table A1/A2）显示制裁显著推高美元即期份额（调整后 R² 自 7% 跳升至 29%–35%），而关税不显著或极弱。研究判定 4 月 2 日公告在 FX 微观交易行为上并非“贸易冲击”，更符合全球不确定性/金融波动率冲击。
---

# When a tariff announcement is not a trade shock: evidence from FX trading around the “Liberation Day”

## 1. 元数据与来源说明

- **标题**：When a tariff announcement is not a trade shock: evidence from FX trading around the “Liberation Day”
- **作者**：Juliana Robbert（Osnabrück University）、Vladyslav Sushko（Bank for International Settlements）、Frank Westermann（Osnabrück University and CESifo）
- **机构归属**：`BIS`（`independent_research`）
- **报告编号与日期**：`BIS Working Papers No 1406`；封面落款 `December 2026`，第 3 页内文落款 **`10 December 2026`**（BIS 官网发布提示日期 `2026-12-14`），全文共 41 页
- **来源链接**：<https://www.bis.org/publications/working-paper-1406-when-tariff-announcement-not-trade-shock-evidence-fx-trading-around-liberation-day>
- **核验方式**：全文 41 页提取文本逐节通读（含附录 Tables A1–A2、A6–A7），并用 `fitz` 渲染核验 Page 4（Figure 1）、Page 11（Figures 5–6）、Page 12（Figure 7）、Page 14（Figures 9–10）、Page 17（Figures 14–15）、Page 18（Figure 16）、Page 19（Figure 17）与 Page 20（Figures 18–19）。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 分组事件研究与双向固定效应动态 DiD（Sec. 2.2, Eq. 1–3）

记货币对 $i$ 在交易日 $t$ 的日度即期总成交额对数为 $Y_{it}$，基准日为公告前一日 **2025 年 4 月 1 日**（$k = -1$ 或 $\tau = -1$）。分组事件研究方程为：

$$Y_{it} = \sum_{k=-m,\,k\neq -1}^{n} \gamma_k D_{i,t-k} + \alpha_i + \varepsilon_{it} \tag{1}$$

其中 $\alpha_i$ 为货币对固定效应。为检验处理组（$D_i = 1$）与对照组（$D_i = 0$）响应差异，设定双向固定效应动态 DiD（标准误按货币对聚类）：

$$Y_{it} = \alpha_i + \delta_t + \sum_{\tau \neq -1} \beta_\tau (D_i \times \mathbf{1}\{t = \tau\}) + \varepsilon_{it} \tag{2}$$

由于所有样本共享同一事件日（2025-04-02）且对照组从未接受处理，不存在交错 DiD 的负权重偏误（Goodman-Bacon, 2021）。在平衡面板下，系数等价于两组相对基准日变化均值之差：

$$\hat{\beta}_\tau = (\bar{Y}_{T,\tau} - \bar{Y}_{T,-1}) - (\bar{Y}_{C,\tau} - \bar{Y}_{C,-1}) = \hat{\gamma}_\tau^T - \hat{\gamma}_\tau^C \tag{3}$$

处理/控制组划分（Table 1）覆盖 8 个维度：美元对 vs 非美元对、关税 vs 无关税（仅 CAD、MXN 无对等关税）、额外国别关税（11%–50%）vs 其余、高（$\ge 0.11$）vs 低（$\le 0.10$）对美商品贸易敞口、高贸易敞口×关税 vs 其余、美资银行买美元 vs 卖美元、高组合投资敞口（IMF CPIS），以及银行间 vs 非银客户。

### 2.2 “意外”成交量残差剥离（Sec. 2.3, Eq. 4）

参照 Chaboud & LeBaron (2001) 与 Fischer & Ranaldo (2011)，先剔除节假日与 IMM 交割日，用过去 **66 个交易日**均值 $\bar{V}_{it}$ 去趋势，再对 6 阶滞后项与星期固定效应回归提取序列不相关残差 $\hat{u}_{it}$：

$$\tilde{v}_{it} = \ln\!\left(V_{it} / \bar{V}_{it}\right), \qquad \tilde{v}_{it} = c + \sum_{j=1}^{6}\phi_j \tilde{v}_{i,t-j} + \mathrm{DoW}_t + u_{it} \tag{4}$$

随后将 $Y_{it}$ 替换为 $\hat{u}_{it}$ 重估 Eq. (1)–(2)。

### 2.3 BIS 三年调查美元即期份额回归与等效关税定义（Appendix A.4, Eq. A1–A2; Table A2）

$$W_{i,2025} = \alpha + \zeta\,\mathrm{Controls}_{i,2025} + \varepsilon_i, \qquad W_{i,t} = \alpha + \zeta\,\mathrm{Controls}_{i,t} + \varepsilon_{i,t} \tag{A1–A2}$$

其中 $W_{i,t}$ 为管辖区 $i$ 的美元交易占其总即期交易份额；**De facto tariff** 按美方公式定义为 `−0.5 × (exports − imports) / imports`（亦隐含非关税壁垒），**De jure tariff** 为 WTO 最惠国法定税率。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 数据集与宏观背景

- **BIS 三年调查宏观跳变（正文与 Figure 1）**：2025 年 4 月全球 FX 日均成交量创纪录达 **$9.6T**（剔除双重计算），高于趋势反事实预测（约 $8.0T）约 **$1.5T**；其中即期（spot）成交量跳升至约 **$3.0T**（反事实约 $1.8T，图中近似读数），贡献了总意外成交增量的约 **80%**。
- **CLS 日频面板（2025 年 3–4 月）**：覆盖 17 个美元对与 23 个非美元对（共 18 种货币，占合格货币全球成交约 30%–40%；银行间覆盖接近完全，但**非银客户仅覆盖约 10%**，Footnote 4）。

### 3.2 核心事件研究与动态 DiD 发现（图文精确读数区分）

- **USD vs 非 USD 货币对（Figure 6 图中近似读数，相对 4 月 1 日）**：
  - 美元对 $\gamma_k$：4/03 跳升至约 `+0.56`，4/04 约 `+0.57`，4/07 见顶约 **`+0.73`**，4/08 约 `+0.44`，4/09 约 `+0.58`，4/10 约 `+0.46`，4/11 约 `+0.39`，4/14–4/15 回落至约 `+0.15`，**10 个交易日后**归零（4/16）。
  - 非美元对 $\gamma_k$：4/03 约 `+0.50`，4/04 见顶约 **`+0.81`**，4/07 约 `+0.71`，4/08 约 `+0.45`，4/09 约 `+0.53`，4/10 约 `+0.47`，4/11 约 `+0.38`，**7 个交易日后**归零（4/14）。
  - 动态 DiD（Figure 7）：全窗口几乎均在 95% 置信带内跨零，无显著不对称性。
- **关税与贸易敞口（Figures 9–10）**：高贸易敞口×受关税组与对照组在 4/03–4/11 同步上升（峰值均约 `+0.7–0.8`，图中近似值），动态 DiD 全期跨零不显著。单独对比国别附加关税（11%–50%）或高/低贸易敞口结论相同（Appendix A.1–A.2）。`USD/HKD` 虽面临与中国内地相同的 34% 关税，公告当日仅微升，后期放量系宽美元/美债利率波动触发联系汇率套利（Footnote 6）。
- **买美元 vs 卖美元方向（Figures 11–13）**：美资银行对高敞口×关税货币的买美元与卖美元对称放量，动态 DiD 全期不显著。
- **意外成交残差 $\hat{u}_{it}$（Figures 17–22，图中近似读数）**：仅在公告后 **3 个交易日（4/03、4/04、4/07）**显著为正（`+0.45` 至 `+0.55`），于 **4 月 8 日骤降至接近 0（约 `+0.02`–`+0.06`）**——早于 **4 月 9 日“90 天暂停”公告**（当日仅小幅回弹约 `+0.25`）。动态 DiD 仅 USD vs 非 USD 在 4 月 4 日出现单日显著负偏（约 `-0.29`，Figure 19）。

### 3.3 BIS 三年调查跨国与面板回归（Tables A1 & A2，精确值）

| 解释变量 | 2025 截面 (N=33, Table A1) | 2001–2025 面板 (N=303, Table A2) |
|---|---:|---:|
| Bilateral trade（基准列 1） | +0.367** (0.123) [Adj. $R^2$=0.069] | +0.335*** (0.035) [Adj. $R^2$=0.102] |
| Financial sanctions（列 2） | **+0.160** (0.044)** [Adj. $R^2$=**0.350**] | **+0.107*** (0.018)** [Adj. $R^2$=0.166] |
| Trade sanctions（列 3） | **+0.144** (0.045)** [Adj. $R^2$=**0.292**] | **+0.065*** (0.017)** [Adj. $R^2$=0.127] |
| Reciprocal / De facto tariff（列 4） | −0.078 (0.199) [Adj. $R^2$=0.041] | −0.020+ (0.011) [Adj. $R^2$=0.112] |
| De jure MFN tariff（列 5） | +1.373* (0.587) [N=29, Adj. $R^2$=0.139] | +1.195*** (0.211) [N=298, Adj. $R^2$=0.182] |

### 3.4 审计警示与原文瑕疵

1. **银行间 vs 客户 DiD 严重违背平行趋势（Figure 16 高清核验）**：虽然正文指出除 4 月 8 日外公告后 $\hat{\beta}_\tau$ 全部显著为正（+0.4 至 +0.8），但**视觉核验显示公告前平行趋势严重失效**——3/17、3/19、3/20、3/24、3/28 均为显著大幅正值（最高约 +0.82），而 **3/31 月末非银组突升（+0.65，Figure 15 右）导致 3/31 的 DiD 系数骤跌至约 -0.52**。再加之 CLS 仅覆盖约 10% 非银成交（样本小且噪声大），该对比仅可作定性辅助证据（Footnote 12 亦作提示），不可解读为精确因果效应量。
2. **缺少价差与波动率联合分析及少量笔误**：全文仅检验**成交量**未纳入汇率收益/隐含波动率/买卖价差；且对照组“无对等关税”仅 2 个货币（CAD、MXN）样本过小（Footnote 9）；Footnote 6 存在明显年份笔误（"13 August 20205"）。
3. **结论外推边界**：非贸易冲击结论严格限于**即期 FX 成交量横截面反应**，并不否定关税公告在权益、通胀预期或长期贸易重组中的实体效应（对照 Pinter et al., 2025）。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Ashare_LFT / Futures（事件驱动宏观交易）** | `adapt_needed` | **AR(6) + DoW 去趋势异常成交量残差 $\hat{u}_{it}$** 仅需日频成交额/量即可在任意期货合约、ETF 或股票池直接计算，无数据门槛；但对手方结构（银行间 vs 客户）需外部清算数据。 | **交易规则启示**：(1) **区分“意外量”与“持续高量”**——重大宏观/政策突变后，总成交量虽维持高位 6–10 天，但真正由新信息驱动的**意外成交残差 $\hat{u}_{it}$ 仅持续约 3 个交易日**；切忌在事件发生 T+4 之后追逐放量叙事；(2) **检验“横截面分化”真伪**——用简洁的动态 DiD 检查受关税/政策点名标的与无敞口对照标的的成交与波动是否真正分化；若全市场无差别放量且无方向偏斜，大概率属于全球不确定性冲击而非基本面结构性重定价（适合反向收割过度交易/波动率均值回归）。 |
| **hft_maker（做市与执行）** | `adapt_needed` | `Unexpected Turnover Residual`（Eq. 4）可作为日度市场冲击预警特征；若需日内“烫手山芋”风险分担监控，需结合盘口成交笔数与瞬时换手率。 | 重大政策冲击首 3 个交易日呈现典型的做市商间高强度风险再分配（而非长期单边客户流），做市策略宜动态抬升前 3 日的波动率风险厌恶溢价，第 4 日起即可依据残差回落逐步恢复正常挂单深度。 |
| **跨资产宏观 / 外汇** | `adapt_needed` | Table A1/A2 揭示：长期看推升美元即期份额的结构性力量是**制裁（金融/贸易制裁）而非关税**，可纳入中长期主权风险与人民币国际化监控面板。 | 结合姐妹篇 WP1404：对冲资金流与做市商风险分担主导短期 FX 波动，分析汇率异动时应优先检查资金面/制裁与不确定性指标，而非机械映射双边贸易税率。 |
