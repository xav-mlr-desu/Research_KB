---
schema_version: '2.0'
doc_id: bis_wp1404_dollar_funding_term
title: The term structure of dollar funding
source_type: academic_paper
institution: BIS
institution_type: independent_research
source_channel: BIS Working Papers
series: BIS Working Papers No 1404
authors:
- Cara Bordier
- Angelo Ranaldo
- Andreas Schrimpf
report_date: '2026-12-02'
year: '2026'
publish_date: '2026-12-02'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- fx_crypto
- rates_bond
applicable_assets:
- fx_crypto
- rates_bond
- futures_treasury
- multi_asset
migration_matrix:
  cn_equity: not_applicable
  futures_commodity: not_applicable
  futures_index: adapt_needed
  futures_treasury: direct
  etf_lof: adapt_needed
  convertible_bond: not_applicable
  options: adapt_needed
research_domain: derivatives_arb
strategy_tracks:
- treasury_rates_curve
- cta_term_structure_carry
- macro_cycle_clock
economic_l1:
- valuation_carry_term
- macro_cross_asset
- liquidity_microstructure
economic_l2:
- rates_yield_curve_carry
- futures_roll_basis_carry
- liquidity_rates_fx
- spread_impact_exec
input_freq: daily
holding_horizon: multi_horizon
data_tiers:
- rates_macro_indicators
- holdings_flow_inst
reproducibility: needs_alt_or_external_data
methodology:
- closed_form_formula
- statistical_econometric
- event_study
- pricing_arbitrage
kb_status: tier1_verified
external_report_ids:
- BIS:WP1404
source_url: https://www.bis.org/publications/working-paper-1404-term-structure-dollar-funding
digest_rel_path: digests/2026/BIS/2026-12-02_bis_wp1404_dollar_funding_term.md
abstract: 论文利用 BIS/CLS 每日外汇掉期（FX swap）未平仓头寸与分交易对手成交数据（2012–2022），结合四大主要货币对（EUR/USD、GBP/USD、USD/JPY、USD/CHF）OIS 与远期汇率（2015–2024），首次系统刻画并理论解释抛补利率平价（CIP）偏差的期限结构。实证上确立四项典型事实：（1）FX 掉期市场按期限高度分段（≤7 天以银行间流动性管理为主，≥3M 集中基金与保险的对冲需求）；（2）美元合成融资溢价随期限递增（2017 年 8 月–2024 年均值：1W -16.7 bps、1M -18.6 bps、3M -28.6 bps、1Y -30.2 bps，长端近乎短端两倍）；（3）美国 G-SIB 做市商在表外系统性进行“借短贷长”期限错配（净长端借出美元约 2800 亿美元、净短端借入约 1150 亿美元，匹配口径 CIP carry trade 头寸均值约 1200 亿美元）；（4）短端融资紧张（如季末、2020 年 3 月疫情流动性冲击）下期限结构会压平甚至倒挂（TGCR-IORB 异常利差前 1.5% 尾部日均值由 -25 bps 跃升至 +37 bps）。理论模型扩展 Greenwood et al. (2023) 构建双期限首选栖息地均衡框架，证明 CIP 期限结构等于展期风险价格乘以做市商 CIP carry 头寸；短端流动性摩擦（κ_S）与长端资产负债表约束（κ_B）决定斜率方向与倒挂条件，而银行风险承受能力（τ_B）仅影响斜率量级不影响方向。面板回归（Table 1）与月末基金再平衡工具变量检验（Table 2，第一阶段 Wald=36.6，第二阶段 θ=0.312*）证实：月末基金对 3M 美元借入每增加 1 美元，T+2 结算日做市商即在 1–3 天短端掉期增加约 0.23 美元合成借入。
---

# The term structure of dollar funding

## 1. 元数据与来源说明

- **标题**：The term structure of dollar funding
- **作者**：Cara Bordier（University of St. Gallen, University of Basel & SFI）、Angelo Ranaldo（University of Basel & SFI）、Andreas Schrimpf（Bank for International Settlements & CEPR）
- **机构归属**：`BIS`（`independent_research`）
- **报告编号与日期**：`BIS Working Papers No 1404`；封面落款 `December 2026`，第 3 页内文落款 **`This version: December 2, 2026`**（BIS 官网发布提示日期 `2026-12-04`），全文共 89 页
- **来源链接**：<https://www.bis.org/publications/working-paper-1404-term-structure-dollar-funding>
- **核验方式**：通读正文 Sections 1–5、核心附录 C.1/C.4 与 D.1–D.8（Table A1/A2/A6/A7），并用 `fitz` 高分辨率渲染核验 Page 5（Figure 1）、Page 44（Figure 6）与 Page 73（Figure A1）上的精确柱状标注与曲线读数。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 年化 CIP 偏差与跨货币标准化口径（Sec. 2.2.2 Eq. 1–2; Appendix C.1 Eq. 57）

以风险近乎为零的 OIS 利率 $i_{t,t+h}$ 代理基准利率，所有货币对统一折算为“每单位货币 $k$ 对应的美元标价”（即 `USD/JPY`、`USD/CHF` 取倒数）。定义通过 FX 掉期合成借入美元相对于直接货币市场借入美元的溢价（负值表示合成借入美元更贵）：

$$\mathrm{CIP}_{t,t+h}^{k/\$} = \underbrace{i_{t,t+h}^{\$}}_{\text{直接美元融资}} - \underbrace{\left[i_{t,t+h}^{k} + \left(f_{t,t+h}^{k/\$} - s_{t}^{k/\$}\right)\right]}_{\text{FX掉期合成美元融资}} \tag{2}$$

实证计算按 365 天年化并以基点（bps）表示（Appendix C.1 Eq. 57）：

$$\mathrm{CIP}_{t,t+h}^{k/\$} = \frac{365}{h}\left[\ln\!\left(1 + i_{t,t+h}^{\$}\frac{h}{y^{\$}}\right) - \ln\!\left(1 + i_{t,t+h}^{k}\frac{h}{y^{k}}\right) - \left(\ln F_{t,t+h}^{k/\$} - \ln S_{t}^{k/\$}\right)\right]\times 10000 \tag{57}$$

其中计息天数惯例 $y^{\$}, y^{\text{EUR}}, y^{\text{CHF}} = 360$，$y^{\text{GBP}}, y^{\text{JPY}} = 365$；远期点在反转前对 `USD/JPY` 除以 100，对其余货币对除以 10000。

### 2.2 双期限首选栖息地均衡模型与 CIP Carry Trade（Sec. 3.2.4–3.5, Eq. 11–17）

模型扩展 Greenwood et al. (2023) 为离散两期（短端 1 期、长端 2 期），市场存在三类关键摩擦参数：短端套利者流动性约束 $\kappa_S$、全球做市商银行资产负债表约束 $\kappa_B$（惩罚表内无风险 CIP 套利 $d_B^x$）、以及银行风险承受能力 $\tau_B$（惩罚表外展期风险头寸 $d_B^{\text{carry}}$）。做市商银行的 CIP carry trade（借入 2 期掉期贷出美元 + 滚动 1 期掉期借入美元）两期预期收益与最优化目标为：

$$E_t[r_{t+1}^{\text{carry}}] = -x_t^{\text{CIP}(2)} + x_t^{\text{CIP}(1)} + E_t[x_{t+1}^{\text{CIP}(1)}] \tag{11}$$

$$\max_{d_B^x,\,d_B^{\text{carry}}}\; -x_t^{\text{CIP}(2)} d_B^x - \frac{\kappa_B}{2}(d_B^x)^2 + E_t[r_{t+1}^{\text{carry}}] d_B^{\text{carry}} - \frac{1}{2\tau_B}\mathrm{Var}_t(r_{t+1}^{\text{carry}})(d_B^{\text{carry}})^2 \tag{12}$$

令短/长端外生债券净供给失衡为 $\Delta s_t^i = s_t^i - s_t^{i*}$ 与 $\Delta s_t^y = s_t^y - s_t^{y*}$，闭式均衡解揭示两期限偏差各自受“本期限失衡 + 经 carry trade 传导的跨期限溢出”驱动：

$$x_t^{\text{CIP}(1)} = -\frac{\kappa_S}{2}\Delta s_t^i + \frac{\gamma_S}{E}(\Delta s_t^i + E_t[\Delta s_{t+1}^i]) - \frac{\beta}{E}\Delta s_t^y \tag{13}$$

$$x_t^{\text{CIP}(2)} = -\frac{\beta}{E}(\Delta s_t^i + E_t[\Delta s_{t+1}^i]) - \frac{\gamma_L}{E}\Delta s_t^y \tag{14}$$

其中分母 $E > 0$，方差协方差项 $\Omega = \sigma_{i,i^*}^2 - \sigma_i^2\sigma_{i^*}^2 \le 0$、$V = 2\sigma_{i,i^*} - \sigma_i^2 - \sigma_{i^*}^2 \le 0$，系数：

$$\beta = -8\kappa_B\kappa_S\tau_B\Omega \ge 0,\quad \gamma_L = -2\kappa_B\kappa_S\Omega(\kappa_S\sigma_{s^i}^2 + 8\tau_B) \ge 0,\quad \gamma_S = -2\kappa_S^2\tau_B(4\Omega + \kappa_B\tau_L V) \ge 0$$

**三大核心命题（Propositions 1–3）**：

1. **Proposition 1（期限结构 = 展期风险价格 × carry 头寸）**：
   $$x_t^{\text{CIP}(2)} - \left(x_t^{\text{CIP}(1)} + E_t[x_{t+1}^{\text{CIP}(1)}]\right) = -\underbrace{\frac{\kappa_S^2 \sigma_{s^i}^2}{4\tau_B}}_{\text{展期风险价格}} \cdot \underbrace{d_B^{\text{carry}}}_{\text{CIP carry头寸}} \tag{16}$$
2. **Proposition 2（非平坦条件）**：只要存在市场分段与风险厌恶中介，除非 (i) $\tau_B \to \infty$、(ii) $\kappa_S = 0$，或 (iii) 满足附录 Eq. (56) 的零测度刀锋抵消条件，CIP 期限结构必非平坦。
3. **Proposition 3（斜率方向与倒挂条件）**：长端偏差更负（正常上翘溢价结构）当且仅当：
   $$\kappa_S(4\Omega + \kappa_B\tau_L V)(\Delta s_t^i + E_t[\Delta s_{t+1}^i]) - 4\kappa_B\Omega\Delta s_t^y > 0 \tag{17}$$
   **关键推论**：$\tau_B$ 不出现在 Eq. (17) 中，故风险承受能力仅决定斜率**幅度**而非**方向**；当短端流动性约束 $\kappa_S \to \infty$ 时，Eq. (13) 第一项线性发散而长端 Eq. (14) 收敛于有限极限，银行被迫放弃 carry trade，两期限脱钩并引发**期限结构倒挂**。

### 2.3 实证代理变量与异常短端压力指标（Sec. 4.1, 4.3, 4.5, Appendix C.4）

- **短端摩擦（$\kappa_S$）**：隔夜三方回购利率减准备金余额利率 `TGCR − IORB`（早期拼接 indicative TGCR 与 IOER）；尾部压力哑变量 `stress_short` = 滞后 1 日利差超过样本 85 分位（`-2.0 bps`，Table A2）。
- **异常短端压力（Sec. 4.5 倒挂事件研究）**：`Abnormal_Spread_t = (TGCR_t - IORB_t) - median_{20d}(TGCR - IORB)`，取 2015–2024 年前 2.5%（65 天）与前 1.5%（38 天）作为极端压力日。
- **长端摩擦（$\kappa_B$）**：3M `FRA − OIS` 利差（85 分位阈值 `32.6 bps`，Table A2）。
- **US G-SIB CIP Carry Trade 头寸（Appendix C.4）**：先跨 4 货币对汇总净未平仓头寸（正值=合成借入美元），当长端净贷出美元且短端净借入美元时取两期限绝对值的较小者（`min(|L|, |S|)`）；反向则取负；同向则记为 0。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 四大典型事实与精确数值汇总（Figure 1 / A1 视觉精确读数 + Table A1）

- **全货币平均 CIP 期限结构（Figure 1，Aug 2017–2024，剔除跨季末的 1W/1M 合约，精确柱值）**：
  - `1W`：**-16.7 bps** ｜ `1M`：**-18.6 bps** ｜ `3M`：**-28.6 bps** ｜ `1Y`：**-30.2 bps**（1Y 约为 1W 的 1.81 倍）
- **分货币对柱值（Appendix Figure A1，Aug 2017–2024，精确柱值，bps）**：
  - `EUR`：1W `-10.3` / 1M `-12.3` / 3M `-22.4` / 1Y `-23.8`
  - `GBP`：1W `-7.5` / 1M `-9.4` / 3M `-14.7` / 1Y `-12.7`
  - `JPY`：1W `-26.5` / 1M `-29.4` / 3M `-43.3` / 1Y `-50`
  - `CHF`：1W `-22.9` / 1M `-23.9` / 3M `-33.7` / 1Y `-34`
- **Table A1 期限斜率检验（Aug 2017–2024，Newey-West 21 lags，精确值，bps）**：

| 货币 | 期限差 | 全样本均值 (t-stat) | 剔除跨季末短端样本均值 (t-stat) |
|---|---|---:|---:|
| EUR | 3M−ON | −14.50*** (−10.77) | −15.23*** (−11.50) |
| EUR | 3M−1W | −7.14*** (−4.59) | −11.96*** (−9.72) |
| EUR | 1Y−1W | −8.64*** (−5.10) | −13.39*** (−12.55) |
| GBP | 3M−ON | −10.52*** (−9.39) | −10.99*** (−10.21) |
| GBP | 1Y−1W | −2.00 (−1.40) | −5.35*** (−5.98) |
| CHF | 1Y−1W | −4.83** (−2.37) | −10.82*** (−9.01) |
| JPY | 1Y−1W | −15.40*** (−6.32) | −23.43*** (−18.42) |

- **头寸与表外规模（SF3, CLS 2012–2022，正文精确值）**：非银在长端（>7天）净借入约 **USD 700B**（欧元区约 340B、英国约 360B，美国非银净贷出约 80B）；美国 G-SIB 做市商在长端净贷出约 **USD 280B**、短端净借入约 **USD 115B**；匹配口径 CIP carry trade 头寸均值约 **USD 120B**（Figure 6 显示 2018 年初峰值接近 ~USD 295B）。全球表外 FX 掉期/远期隐含美元支付义务：非美非银约 **$26T**、非美银行超 **$35T**（Borio et al., 2022）。
- **监管盲区（Footnote 7）**：依据 Basel SA-CCR，FX 掉期初始重置成本接近零，仅按名义本金 4% 的 PFE add-on 乘以 1.4 系数计入杠杆率与资本指标（短期限进一步折减），导致表外期限错配几乎绕开表内监管。

### 3.2 面板回归与月末 IV 检验（Table 1 & Table 2，精确值）

**Table 1（2015.11–2022.06，N=5,914，Driscoll-Kraay 10 lags）**：

| 自变量 | (1) CIP short (1–3D) | (2) CIP long (36–95D) | (3) CIP spread (L−S) |
|---|---:|---:|---:|
| `stress_short` (TGCR-IORB > P85) | −29.117*** (9.611) | −11.432*** (2.761) | +17.685** (8.810) |
| `stress_long` (FRA-OIS > P85) | −7.007 (4.887) | −25.515*** (2.651) | −18.508*** (3.969) |
| `flow_short` | +0.502 (0.718) | +1.048*** (0.403) | +0.546 (0.636) |
| `flow_short × stress_short` | −8.715* (4.477) | −0.402 (0.828) | +8.313* (4.383) |
| `flow_long × stress_short` | −5.291 (3.644) | −1.794** (0.739) | +3.497 (3.353) |
| Quarter-end dummy | −206.107*** (45.187) | −1.103 (3.638) | +205.004*** (42.705) |
| Month-end dummy | −16.838*** (4.597) | −0.088 (1.582) | +16.750*** (4.394) |
| $R^2$ | 0.211 | 0.589 | 0.201 |

**Table 2（月末再平衡 IV，2015.04–2019.12，剔除季末，N=1,182，HC3 稳健标准误）**：

- 第一阶段 `Month-end → Fund flow 3M`：**1.576*** (0.261)**，Wald 统计量 **36.554**（1 std ≈ USD 6.4B，月末基金净美元借入激增约 **USD 10B**）。
- 简约式 `Month-end → Bank flow SN (t+2)`：**0.491** (0.238)**（约增借 **USD 2.3B**）。
- 第二阶段 `Fund flow 3M (fitted) → Bank flow SN (t+2)`：**0.312* (0.162)**（换算为美元口径：基金月末长端每借入 1 美元，T+2 结算日做市商短端掉期即借入约 **0.23 美元**；Table A6 用 Newey-West 10 lags 得 p<0.05 显著性；Table A7 改用 sell-side flow 得 0.189，p=0.13）。
- 动态 IV（Figure 7）：仅在 `k = +2`（T+2 结算日）显著为正，`k = 0,1,3,4,5` 均不显著。
- **极端短端压力倒挂（Figure 8，2015–2024）**：常规日 3M−ON 均值约 **-25 bps**；前 2.5% 压力日跳升至 **+17 bps**（不显著），前 1.5% 压力日跳升至 **+37 bps**（10% 水平显著），约一周内均值回归。
- **存量相关性（Figure 6，Sep 2012–Jun 2022）**：月均 carry trade 头寸与 3M−ON 斜率相关 **-0.28**（5% 显著），高 CVIX 四分位升至 **-0.40**（其余三分位 -0.07 至 0.18）；但 2020–2024 期间平均斜率收窄至仅 **-2 bps**（vs 2015–2019 的 **-13 bps**，89% 交易日为负，Footnote 29）。

### 3.3 审计警示与原文局限

1. **1M→3M 跳变混杂季末效应**：Figure 1 与 Figure A1 剔除了跨季末的 `1W` 和 `1M` 合约，但 `3M` 与 `1Y` 必然跨越季末且全部保留；因此 1M（-18.6 bps）至 3M（-28.6 bps）的 10 bps 悬崖中混杂了季末粉饰溢价（Table A1 也印证跨季末效应高达 4.8–8.0 bps）。
2. **连续压力指标显著性减弱**：附录 D.5（正文第 84 页）坦言，将 `TGCR-IORB` 从 85 分位哑变量改为连续变量后，自身期限交互项丧失统计显著性，表明短端摩擦呈**尾部区制切换（regime switch）**而非线性作用。
3. **IV 样本窗与显著性边界**：Table 2 仅覆盖 2015–2019（避开 2020–2024 斜率压平期），且第二阶段 HC3 仅在 10% 水平显著（p≈0.055），排他性限制本身不可检验；USD/JPY 上 US G-SIB 在 73% 交易日两个期限均借入美元（carry 头寸为 0，单币种相关 +0.06）。
4. **局部均衡与 CLS 覆盖边界**：模型外生给定现货汇率与债券需求，未计入双边非 CLS 掉期（如区域性银行与养老金直做）；但非美非银 4 国全部为长端净借入（合计约 750B），方向结论稳健。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Futures（国债期货 / 股指 / 商品）** | `direct`（国债期货）/ `adapt_needed`（股指） | 价格端指标（CIP 偏差、3M−ON/1Y−1W 斜率、`Abnormal TGCR-IORB`）均基于公开 OIS、FX 远期点与美联储回购利率，**可直接构建宏观流动性和利率择时特征**；CLS 头寸与分对手流量属专有机构数据，外部不可实时获取。 | **（1）国债期货/美债宏观因子**：将 `Abnormal TGCR-IORB` 前 2.5% 尾部脉冲与 `CIP 3M−ON` 倒挂用作全球美元流动性危机预警信号（比单一 3M CIP 更能区分短端挤兑 vs 长端资本约束）；**（2）股指/商品外盘共振**：警惕季末与年末窗口（Table 1 季末效应达 -206 bps！）做市商缩表引发的跨资产流动性冲击；**（3）跨期基差类比**：国内期货/国债跨期展期（carry trade）同样受“短端保证金/资金成本跳升 → 期限结构倒挂 → 被迫平仓踩踏”的同构机理支配。 |
| **Ashare_LFT（A 股低频/宏观择时）** | `adapt_needed` | 可接入日频 `USD/CNH` 掉期隐含利率与 Shibor/DR007 利差构建在岸/离岸人民币合成美元融资压力曲线，或直接追踪 G4 平均 `CIP 3M−ON` 斜率作为外资风险偏好宏观开关。 | 无需复刻 CLS 流量回归；重点监测 `CIP 3M−ON` 由负转正（倒挂）阶段对 A 股外资重仓权重与高 Beta 板块的尾部回撤风险，以及月末 T+2 结算日的全球美元需求潮汐。 |
| **hft_maker（高频做市）** | `not_applicable` | 论文研究频率为日度至月度 OTC 掉期结算与宏观资金面，不含盘口微结构信号。 | 仅作为宏观风控约束参考：在 `TGCR-IORB` 异常跃升或季末/年末窗口调高跨市场美元对冲成本假设。 |
