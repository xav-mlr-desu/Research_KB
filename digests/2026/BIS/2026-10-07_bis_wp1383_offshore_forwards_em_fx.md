---
schema_version: '2.0'
doc_id: bis_wp1383_offshore_forwards_em_fx
title: Offshore forwards and exchange rate transmission in emerging markets
source_type: academic_paper
institution: BIS
institution_type: independent_research
source_channel: BIS Working Papers
series: BIS Working Papers No 1383
authors:
- Gerardo Ferrara
- Andreas Schrimpf
- Ganesh Viswanath-Natraj
- Zijie Wang
report_date: '2026-10-07'
year: '2026'
publish_date: '2026-10-07'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cross_border
primary_assets:
- fx_crypto
applicable_assets:
- fx_crypto
- rates_bond
- futures_index
- futures_commodity
- multi_asset
migration_matrix:
  cn_equity: not_applicable
  futures_commodity: adapt_needed
  futures_index: adapt_needed
  futures_treasury: adapt_needed
  etf_lof: not_applicable
  convertible_bond: not_applicable
  options: not_applicable
research_domain: microstructure_execution
strategy_tracks:
- hft_market_making_lob
- hk_cross_border
- macro_cycle_clock
economic_l1:
- liquidity_microstructure
- order_flow_positioning
- macro_cross_asset
- valuation_carry_term
economic_l2:
- order_flow_ofi_trade
- spread_impact_exec
- liquidity_rates_fx
- futures_roll_basis_carry
input_freq: intraday_multi_min
holding_horizon: multi_horizon
data_tiers:
- l3_tick_order_trade
- price_intraday_1m
- rates_macro_indicators
reproducibility: needs_alt_or_external_data
methodology:
- statistical_econometric
- closed_form_formula
- time_series_signal
- event_study
kb_status: tier1_verified
external_report_ids:
- BIS:WP1383
source_url: https://www.bis.org/publications/working-paper-1383-offshore-forwards-and-exchange-rate-transmission-emerging-markets
digest_rel_path: digests/2026/BIS/2026-10-07_bis_wp1383_offshore_forwards_em_fx.md
abstract: 国际清算银行（BIS）工作论文 No. 1383 首次利用全球中央清算无本金交割远期（NDF）绝对龙头 LCH ForexClear（占 2024 年 CCP 清算量约 98.1%）2013–2025 年逐笔成交全集，研究 10 个新兴市场货币（含 USD/CNY、KRW、INR、TWD、IDR、MYR、PHP、BRL、CLP、COP）离岸 NDF 签名订单流（OIB）向在岸即期、在岸远期与离岸—在岸远期利差（FLOOP）的传导机制。研究建立五主体资本管制分段均衡模型（离岸投资者、离岸做市商、套利者、在岸做市商、在岸即期交易者），揭示离岸需求压力通过做市商即期对冲传导至国内汇率，而中介资产负债表成本决定离岸—在岸基差。核心实证显示：全样本每 $10 亿做多美元/做空新兴市场货币的 NDF 净买入订单流导致在岸即期贬值约 10.73 bp（控制全球风险后 10.06 bp）、离岸 NDF 贬值约 18.46 bp（控制后 18.06 bp）；USD/CNY 在岸即期敏感度为 15.53 bp/$1bn。做市商约束越紧价格冲击越大（纽约一级交易商总外汇仓位由 +1 SD 降至 -1 SD 时，即期冲击自 7.08 bp 跃升至 17.77 bp；NDF 净总比 NGR 由 -1 SD 升至 +1 SD 时，即期冲击自 7.28 bp 升至 16.01 bp）。5 分钟 VECM 与 Hasbrouck 信息份额表明，离岸 NDF 贡献实质性永久价格发现（IDR ~69%、PHP ~54%、KRW ~51%，而深在岸市场 CNY ~18%、INR ~34%、TWD ~27%、CLP ~1%）。四个政策案例（2015 人民币 8·11 汇改、2016 马来西亚禁 NDF、2020 印度开放与 2026 年 4 月印度限制）清晰分离了“需求压力通道”与“中介成本通道”。
---

# Offshore forwards and exchange rate transmission in emerging markets

## 1. 元数据与来源说明

- **标题**：Offshore forwards and exchange rate transmission in emerging markets
- **作者**：Gerardo Ferrara（Bank of England）、Andreas Schrimpf（BIS & CEPR）、Ganesh Viswanath-Natraj（Warwick Business School）、Zijie Wang（Warwick Business School）
- **机构归属**：`BIS`（`independent_research`）
- **系列与日期**：**BIS Working Papers No 1383**，PDF 第 3 页印制 `This version: 7th October 2026`（封面 `October 2026`，正文 45 页 + 在线附录 26 页，共 74 页）
- **来源链接**：<https://www.bis.org/publications/working-paper-1383-offshore-forwards-and-exchange-rate-transmission-emerging-markets>
- **核验方式**：全文 74 页提取文本（先清洗 9 个 NUL 及 1–3 控制字符）逐节通读，并用视觉图像渲染核验 Page 40（Figure 9: Hasbrouck 信息份额区间图），提取各货币精确中点与上下界近似值。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 NDF 结算、签名订单流（OIB）与离岸—在岸远期利差（FLOOP）（Sec. 3）

所有汇率统一报价为 **新兴市场货币 / 1 美元**（上升 = 新兴市场贬值；正 OIB = 做多美元/做空新兴市场压力）。名义本金 $N$ 美元、约定远期价 $F$、到期定盘价 $S_T$ 的做多美元 NDF 现金结算额为：

$$\text{Settlement}_T^\$ = N \frac{S_T - F}{S_T} \tag{1}$$

使用 Lee & Ready (1991) 算法（基准比对注册时间戳前 **1 秒**的 LSEG Tick History 买卖中价，中价成交采用 tick rule）逐笔签名，在 5 分钟或日频窗口 $t$ 汇总美元计价签名订单流不平衡：

$$\mathrm{OIB}_{i,t} = \sum_{k \in K(i,t)} \bigl(\mathbf{1}[T_k = B] - \mathbf{1}[T_k = S]\bigr) \cdot V_k \tag{2}$$

定义年化 1 个月远期升水 $\rho_{i,t,t+n} = \frac{360}{n} \ln(F_{i,t,t+n}/S_{i,t})$（单位：bp），则离岸—在岸远期违约利差（`FLOOP`，0.1% 缩尾）为：

$$\mathrm{FLOOP}_{i,t} \equiv \rho_{i,t,t+n}^{\mathrm{off}} - \rho_{i,t,t+n}^{\mathrm{on}} \tag{3–4}$$

### 2.2 资本管制分段五主体均衡模型（Sec. 4, Eq. 5–26; Appendix B）

设即期价 $S_0$，在岸远期满足 CIP：$F^{\mathrm{on}} = S_0(1+\rho)$（$1+\rho \equiv (1+i_{\mathrm{EM}})/(1+i_{\mathrm{USD}})$），离岸—在岸价差 $\Delta \equiv F^{\mathrm{off}} - F^{\mathrm{on}}$。五主体最优化导出：
- **离岸投资者**（均值-方差风险厌恶 $\gamma_S$，预期 $\mu \equiv \mathbb{E}^{\mathrm{off}}[S_1]$）：$x_S = \frac{\mu - F^{\mathrm{off}}}{\gamma_S \sigma^2}$。
- **离岸做市商**（吸收剩余库存 $I_D = x_S - x_A$ 并在岸即期 1:1 对冲 $h = I_D$，凸 haircut 边际成本 $\Lambda_D \equiv \kappa_D G_D'(W_D)$）：线性定价 $F^{\mathrm{off}} = F^{\mathrm{on}} + \Lambda_D I_D$。
- **套利者**（空 NDF、多在岸远期赚取 $\Delta$，边际成本 $\Gamma_A \equiv \kappa G'(W)$）：套利供给 $x_A = \Delta / \Gamma_A$。
- **在岸做市商**（承接套利者空头并 1:1 即期对冲 $h_{\mathrm{on}} = x_A$）。
- **国内即期交易者**（深度 $\eta \equiv (1+\rho)/(\lambda \sigma^2)$，国内公允值 $\bar{S} \equiv \mathbb{E}^{\mathrm{dom}}[S_1]/(1+\rho)$）：$-n = \eta(S_0 - \bar{S})$。

联立出清得到有效中介成本 $\Lambda$、套利分担占比 $a$ 与条件价格冲击：

$$\Delta = \Lambda x_S, \qquad x_A = a x_S, \qquad \Lambda \equiv \frac{\Lambda_D \Gamma_A}{\Lambda_D + \Gamma_A}, \qquad a \equiv \frac{\Lambda_D}{\Lambda_D + \Gamma_A} \in (0, 1) \tag{16}$$

$$S_0 = \bar{S} + \frac{x_S}{\eta}, \qquad x_S^* = \frac{\mu - (1+\rho)\bar{S}}{\gamma_S \sigma^2 + \phi}, \qquad \phi \equiv \frac{1+\rho}{\eta} + \Lambda \tag{18–20}$$

$$\frac{\partial S_0}{\partial x_S} = \frac{1}{\eta}, \qquad \frac{\partial F^{\mathrm{on}}}{\partial x_S} = \frac{1+\rho}{\eta}, \qquad \frac{\partial \Delta}{\partial x_S} = \Lambda, \qquad \frac{\partial F^{\mathrm{off}}}{\partial x_S} = \frac{1+\rho}{\eta} + \Lambda = \phi \tag{25}$$

- **两大核心理论预测**：
  - **Prediction 1（需求压力通道）**：离岸贬值预期 $\mu$ 上升同时推升 $F^{\mathrm{off}*}, S_0^*, \Delta^*$，且 NDF 反应始终强于在岸远期（额外包含库存溢价 $\Lambda$）。
  - **Prediction 2（中介约束通道）**：有效成本 $\Lambda$ 上升会**在给定需求下扩宽价差 $\Delta^*$**（Eq. 26），但在均衡中抑制执行流 $x_S^*$ 并削弱对在岸即期的传导。
- **Appendix B 部分对冲扩展**：若离岸做市商仅能将比例 $\theta \in [0, 1]$ 在岸对冲，则仅 $\theta + (1-\theta)a$ 比例流向在岸即期，条件即期冲击修正为 $\frac{\partial S_0}{\partial x_S} = \frac{\theta + (1-\theta)a}{\eta}$。

### 2.3 计量模型：面板回归、5 分钟 VECM 与日频 SVAR（Sec. 5.2）

- **日频面板回归**：$r_{i,t}^m = \alpha_i + \beta \mathrm{OIB}_{i,t} + \gamma' X_t + \varepsilon_{i,t}$（$X_t = [\Delta \mathrm{VIX}, \Delta \mathrm{Dollar}]$，双向聚类标准误；单位：bp / $1bn）。
- **5 分钟三元 VECM**（`r=1` 协整秩，BIC 定滞后阶，Cholesky 顺序 $\mathrm{OIB} \succ p^{\mathrm{ndf}} \succ p^{\mathrm{spot}}$，60 分钟分块 bootstrap 500 次）：计算 Gonzalo-Granger 权重 $W_{i,\mathrm{ndf}}^{\mathrm{GG}} = \frac{\alpha_{i,\mathrm{spot}}}{\alpha_{i,\mathrm{spot}} - \alpha_{i,\mathrm{ndf}}}$ 与 Hasbrouck 信息份额区间 $IS_{i,j} = \frac{[\psi_i P_i]_j^2}{\psi_i \Sigma_{u,i}^p \psi_i'}$。
- **日频三元 SVAR**（$w_{i,t} = (\mathrm{OIB}_{i,t}, \mathrm{FLOOP}_{i,t}, r_{i,t}^{\mathrm{spot}})'$，$p=10$ 滞后，Cholesky 顺序 $\mathrm{OIB} \succ \mathrm{FLOOP} \succ r^{\mathrm{spot}}$，1,000 次 bootstrap）。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 LCH ForexClear 数据规模（Table 1 & Table C.4, 2013–2025 精确表值）

全样本合计日均清算约 **5,567 笔 / $30.44 bn**（2013–2018 约 **$11.4 bn/日** → 2019–2025 增至约 **$46.7 bn/日**）；8–90 天期限占比约 **70%**，>1 年不足 **2.5%**；所有交易对手均为银行。最活跃三大币种：INR（`$6.69 bn/日`、1,473 笔）、TWD（`$6.01 bn/日`、1,052 笔）、KRW（`$5.50 bn/日`、1,483 笔）；**USD/CNY** 日均 **98.0 笔 / `$1.65 bn`**（均值单笔 `$16.84 mn`、中位数 `$10.00 mn`，前 5 大清算会员占比 **45.9%**）。

### 3.2 全样本及分货币 OIB 价格冲击（Tables 2–3 & C.2, bp per $1bn OIB）

**A. 面板基准（Table 2, 双向聚类标准误）**：

| 被解释变量 | 仅 OIB + 币种 FE | OIB + $\Delta$VIX + Dollar + FE | $R^2$ | 样本量 $N$ |
|---|---:|---:|---:|---:|
| **$r^{\mathrm{spot}}$（在岸即期）** | **10.73\*\*** (4.42) | **10.06\*\*** (4.18) | 0.01 / 0.03 | 34,168 / 32,397 |
| **$r^{\mathrm{NDF}}$（离岸 NDF）** | **18.46\*** (9.94) | **18.06\*** (10.13) | 0.00 / 0.00 | 34,168 / 32,397 |
| **$r^{\mathrm{onshore}}$（在岸远期）** | **10.52\*\*** (4.38) | **9.91\*\*** (4.15) | 0.01 / 0.03 | 31,241 / 29,658 |

**B. 子样本对比（Table C.2, 无控制变量）**：即期冲击自 **2013–2018 的 18.52\*\*\*** 降至 **2019–2025 的 9.92\*\***（反映清算规模扩张与市场深度变化）；NDF 冲击保持接近（19.83\*\*\* vs 18.43\*）。

**C. 代表币种即期敏感度（Table 3 Panel A, 含控制变量, Newey-West 12 阶）**：
- `USD/CLP`: **72.22\*\*\***、`USD/COP`: **56.52\*\*\***、`USD/BRL`: **22.91\*\*\***、`USD/MYR`: 18.32（不显著）、**`USD/CNY`: 15.53\*\*\* (SE=2.02, $R^2$=0.05)**、`USD/PHP`: **13.83\*\*\***、`USD/KRW`: **11.20\*\*\***、`USD/INR`: **3.44\*\*\***、`USD/TWD`: 1.33（不显著）、`USD/IDR`: **-4.15\***（唯一负值；2013–2018 为 +20.33\*\*\*，2019–2025 转为 -6.25\*\*）。

### 3.3 做市商资产负债表状态依赖（Table 4 & Table D.1, 精确表值）

| 条件状态变量 | 低状态（-1 SD）$r^{\mathrm{spot}}$ | 均值状态 $r^{\mathrm{spot}}$ | 高状态（+1 SD）$r^{\mathrm{spot}}$ | $\Delta\mathrm{FLOOP}$ 显著性 |
|---|---:|---:|---:|---|
| VIX（全球风险） | 8.24\*\*\* | 8.74\*\*\* | 9.25\*\*\* | 全部不显著 |
| 纽约交易商总外汇仓位 | **17.77\*** (9.18) | **12.42\*\*** (5.37) | **7.08\*\*\*** (2.36) | 全部不显著 |
| LCH 做市商 NDF 净总比（NGR） | **7.28\*\*\*** (2.52) | **11.64\*\*\*** (4.29) | **16.01\*\*** (6.28) | 全部不显著 |
| 综合约束指数（11 项全量, Table D.1） | **6.48\*\*** | **8.75\*\*\*** | **11.01\*\*\*** | 全部不显著 |

注：11 项做市商约束指标含 4 项公开（交易账户 VaR、FFIEC 102 VaR 突破次数、He-Kelly-Manela 资本率取负、5Y 高级 CDS）+ 7 项 LCH（做市商库存、风险库存 IaR、容量利用率、NGR、21 日资本损益取负、跨季基差 Gap、季末缩表 window dressing 取负）。

### 3.4 价格发现与四大政策案例（Figure 9 & Sec. 5.1）

- **NDF Hasbrouck 信息份额（Figure 9 视觉近似读数，括号为 Cholesky 上下界；正文已确认 IDR ~69%、PHP ~54%、INR ~34%、TWD ~27%、KRW 近半）**：
  - NDF 主导/近半：IDR **~69%** `[49%, 88%]`、PHP **~54%** `[33%, 75%]`、KRW **~51%** `[14%, 88%]`、COP **~50%** `[10%, 90%]`、MYR **~48%** `[31%, 66%]`。
  - 在岸即期主导：INR **~34%** `[14%, 54%]`、TWD **~27%** `[17%, 37%]`、BRL **~21%** `[1%, 41%]`、**CNY ~18% `[15%, 22%]`**、CLP **~1%** `[0.5%, 2%]`。
- **日频 SVAR（Figures 10–11）**：`$1bn` OIB 冲击在**全部 10 个货币**上当期拉宽 `FLOOP`（**9 个显著**），峰值位于首周并在 2–3 周内逐渐均值回归；即期汇率响应则持续偏高至第 30 个交易日。
- **四次政策实验**：(1) **2015-08-11 人民币汇改**（中间价一夜调贬 ~1.9%）：`FLOOP` 数日内拉宽 **~190 bp**，即期贬值且累计 OIB 激增（需求压力通道）；(2) **2016-11-11 马来西亚 BNM 禁令**：限制后 `FLOOP` 急速压缩、总林吉特外汇成交在 2016–2019 跌 **48%**（需求抑制占主导）；(3) **2020-03-27 / 06-01 印度 RBI 开放**（经 GIFT City IFSC）：`FLOOP` 大幅收敛（中介成本下降）；(4) **2026-04-01 印度 RBI 限制**：`FLOOP` 由 Q1 均值 ~3 bp 在 3 月底跃至近 40 bp、公告后突破 **80 bp**（中介成本上升，成交未萎缩）。

### 3.5 审计警示与原文瑕疵

- **相关性而非严格因果**：日频回归为同期关联（`within R²` 仅 0.01–0.03），难以完全排除新闻驱动与反馈交易；LCH 时间戳为**清算注册时间**而非撮合成交时间（稳健性测试 5s/10s/30s 滞后下即期系数从 10.06 微降至 9.42 bp/$1bn，Table C.1）。
- **数据边界**：LCH 仅覆盖**银行间清算交易**（无对冲基金/实需端直接标签），且不包含双边未清算场外交易；2026 年 4 月印度案例无 LCH 订单流数据（样本止于 2025-12）。
- **Table 4 反直觉点**：NDF 系数在交易商总仓位升高时反而从 `-1.39` 升至 `+24.02`（但均不显著），且 `ΔFLOOP` 交互项全线不显著，表明状态依赖主要体现于即期响应（对应在岸深度 $\eta$ 或对冲通道 $\theta$ 变动）。
- **原文标题差异**：在线附录首页标题写 `Offshore Forwards and Price Discovery in Emerging Market Currencies`，与主文标题略有差异；`Table C.3` 中 COP 在岸远期 2013–2018 因不足 30 个观测值留空。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Futures（外汇/宏观跨资产、国债/股指对冲）** | `adapt_needed` | LCH 逐笔 NDF 数据为闭源清算所专有数据（`needs_alt_or_external_data`）；但 **`FLOOP`（CNH/CNY 1M 远期点差）与公开交易商约束代理（VIX、银行 CDS/PB、季末跨期基差）完全可由公开/Bloomberg/Wind 数据复现**。 | **将 `USD/CNH - USD/CNY` 远期基差（FLOOP）与季末跨季基差作为人民币贬值压力与跨境资金摩擦高频监控指标**：(1) 论文证实 USD/CNY 即期仍由在岸主导（NDF 信息份额仅 ~18%），但每 $1bn 离岸净购汇仍拉动即期 **15.53 bp**；(2) 当 `FLOOP` 急扩且叠加全球银行资产负债表收紧（低资本率/高 VIX/季末缩表窗口），需警惕汇率压力通过外资股债流出向 A 股权重指数（IF/IH）与长端国债（T/TL）溢出；(3) 留意 `FLOOP` 冲击具有 **2–3 周均值回归**特征，与即期持续性截然不同，切忌混淆外汇基差套利与即期趋势。 |
| **Ashare_LFT（A 股北向/汇率敏感因子）** | `adapt_needed` | 无直接 A 股选股信号，但可将 `FLOOP` 变化率与季末跨期基差作为宏观风险厌恶/汇率摩擦择时状态变量。 | 重点用于外资重仓蓝筹、航空/造纸/出口链等汇率敏感板块的宏观风险对冲与暴露过滤；参考 Appendix D 的“季末缩表（window dressing）”指标监控季末流动性冲击。 |
| **hft_maker（高频做市）** | `not_applicable` | 涉及场外 OTC 清算银行间 NDF，无国内交易所盘口直接映射。 | 仅可借鉴其 `Lee-Ready 滞后敏感性检验` 与 `Hasbrouck IS 区间` 方法论，用于评估境内股指/商品跨期或跨市场（如 A50 vs IF）领先滞后关系。 |
