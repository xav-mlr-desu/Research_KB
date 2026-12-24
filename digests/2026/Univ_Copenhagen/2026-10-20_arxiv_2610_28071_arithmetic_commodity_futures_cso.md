---
schema_version: '2.0'
doc_id: arxiv_2610_28071
title: Arithmetic Models for Commodity Futures, Vanilla, and Calendar Spread Options
source_type: academic_paper
institution: Univ_Copenhagen
institution_type: academic
source_channel: arXiv q-fin.PR
series: arXiv Preprint
authors:
- Malthe Rauh Johansen
- Nina Lange
- David Skovmand
report_date: '2026-10-20'
year: '2026'
publish_date: '2026-10-20'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- futures_commodity
- options_commodity
applicable_assets:
- futures_commodity
- options_commodity
- futures_index
- futures_treasury
migration_matrix:
  cn_equity: not_applicable
  futures_commodity: native
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: not_applicable
  convertible_bond: not_applicable
  options: native
research_domain: derivatives_arb
strategy_tracks:
- cta_term_structure_carry
- options_iv_skew_arb
- options_vrp_covered
economic_l1:
- valuation_carry_term
- volatility_higher_moments
economic_l2:
- futures_roll_basis_carry
- implied_vol_vrp_skew
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
- futures_oi_term_seats
- options_iv_greeks
reproducibility: ready_formula
methodology:
- closed_form_formula
- pricing_arbitrage
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- arXiv:2610.28071
source_url: https://arxiv.org/abs/2610.28071
digest_rel_path: digests/2026/Univ_Copenhagen/2026-10-20_arxiv_2610_28071_arithmetic_commodity_futures_cso.md
abstract: 论文构建了一套用于商品期货、香草期权与跨期价差期权（Calendar Spread Options, CSO）的算术型（Arithmetic / Bachelier）多因子随机波动率可分离 HJM 期限结构模型。相较传统几何型（Geometric）HJM 模型，该算术框架在驼峰形波动率载荷下将马尔可夫状态变量从 k+5n（或完整 6n）降至 k+2n（或 3n），自然允许负期货价格（适配 2020-04 WTI 负油价与 Bachelier 近似对称微笑），并对香草、篮子、CSO、跨品种价差（Crack/Crush/Spark）、亚式均价（APO）及连续交割期期权均给出统一的一维数值积分半闭式解。作者基于 2013-01-02 至 2024-02-29（2,810 个交易日）NYMEX WTI 原油 342,637 条结算价（36,530 期货 + 235,277 香草期权 + 70,830 一月期 CSO），采用无迹卡尔曼滤波（UKF）结合约束拟极大似然联合估计。实证表明：需要 3 个随机波动率因子捕捉波动率期限结构的水平与斜率（V3 对冲 3 个 ATM 期权可消除 97% 日度组合方差，平均绝对日 PnL 降至 2.93 美分/桶）；仅用期货与香草期权估计的 V3 因高估相邻合约去相关性（M2 高估 1.2 倍至 M6 高估 1.8 倍）而系统性高估 CSO（M1–M6 整体平均误差 +0.244 $/bbl/年，MAE 37.6%）；纳入 CSO 后（VC3），瞬时因子 v1 重组为曲线去相关性专用因子（与 2M 隐含去相关性秩相关从 0.13 跃升至 0.92），CSO 相对 MAE 降至 14.5%，期货整体 RMSE 从 0.46% 降至 0.38%。同口径二因子对比下，算术模型显著优于几何模型（Bachelier MAE 0.90 vs 1.04，DM t=2.58；Black MAE 1.40 vs 1.70，DM t=2.71；期货 RMSE $0.58 vs $0.68）。
---

# Arithmetic Models for Commodity Futures, Vanilla, and Calendar Spread Options

## 1. 元数据与来源说明

- **标题**：Arithmetic Models for Commodity Futures, Vanilla, and Calendar Spread Options
- **作者**：Malthe Rauh Johansen、Nina Lange、David Skovmand（Department of Mathematical Sciences, University of Copenhagen, Denmark）
- **机构归属**：`Univ_Copenhagen`（`academic`）
- **版本与日期**：`arXiv:2610.28071v1 [q-fin.PR]`，arXiv 提交日期 **2026-10-20**（首页落款 October 21, 2026，全文 69 页；致谢 DFI、EURO 2024、CEMA 2025 与 QMF 2025）
- **来源链接**：<https://arxiv.org/abs/2610.28071>
- **核验方式**：全文关键章节精读并对照 PDF 原页核验 Table 5 参数估计表、Eq. (1)–(30)、UKF 状态空间实现及全部实证表格 Tables 1–13。原文披露在编码、语言与思路探索中使用了 Claude Opus 5.5 / Claude Fable 5.1。

---

## 2. 核心数学框架、精确公式与实现口径

### 2.1 算术型可分离 HJM 动力学与低维马尔可夫实现（Section 2.1, Eq. 1–8）

相较传统几何型模型 $dF/F = \tilde{\sigma}\cdot dW^{\mathbb{Q}}$，算术框架去除价格水平比例项，在风险中性测度 $\mathbb{Q}$ 下直接建模期货价格绝对变动：

$$dF(t,T) = \sigma(t,T)\cdot dW^{\mathbb{Q}}(t), \qquad \sigma(t,T) = H(t)\varphi(T-t) \tag{1–2}$$

其中 $H(t) = D_v(v(t)) \triangleq \operatorname{Diag}(\sqrt{v_1(t)},\dots,\sqrt{v_n(t)})$，$n$ 维多因子 Heston 型随机波动率过程满足：

$$dv(t) = \Gamma(v(t)-\theta^{\mathbb{Q}})\,dt + \operatorname{Diag}(\sigma_v)D_v(v(t))\,dZ^{\mathbb{Q}}(t) \tag{3}$$

要求 $\vartheta \triangleq -\Gamma\theta^{\mathbb{Q}} \ge 0$、$\Gamma$ 非对角元素非负且特征值严格为负（保证平稳分布存在），布朗运动仅在同下标处存在杠杆相关 $d\langle W_i^{\mathbb{Q}}(t), Z_j^{\mathbb{Q}}(t)\rangle = \rho_i \delta_{ij}\,dt$。取一阶指数多项式（驼峰型 Samuelson 波动率载荷）：

$$\varphi_i(\tau) = (\beta_{0,i}+\beta_{1,i}\tau)e^{-\kappa_i \tau}, \qquad \kappa_i > 0 \tag{4}$$

由此得到即时波动率 $\sigma_F(t,T) = \sqrt{\sum_{i=1}^n v_i(t)\varphi_i^2(T-t)}$ 与**随机**瞬时跨期相关系数（当 $n \ge 2$ 时）：

$$\varrho_F(t,T_1,T_2) = \frac{\sum_{i=1}^n v_i(t)\varphi_i(T_1-t)\varphi_i(T_2-t)}{\sigma_F(t,T_1)\sigma_F(t,T_2)}$$

**Proposition 1（有限维马尔可夫实现）**：整条期货曲线可由 $2n$ 个曲线状态变量 $(x(t), z(t))$ 精确重构：

$$F(t,T) = F(0,T) + \varphi(T-t)\cdot x(t) + \varphi_z(T-t)\cdot z(t), \qquad \varphi_z(\tau) \triangleq e^{-K\tau}\beta_1 \tag{7}$$

$$dx(t) = -Kx(t)\,dt + D_v(v(t))\,dW^{\mathbb{Q}}(t), \qquad dz(t) = (x(t)-Kz(t))\,dt \tag{8}$$

因此完整仿射系统 $(x,z,v)$ 仅含 **$3n$** 个状态变量（对照 Chiarella et al. 2013 同构几何模型的 **$6n$** 个状态变量；一般情形 $k+2n$ vs $k+5n$，见 Table 1）。当 $|\rho_i|<1$ 时波动率风险无法被期货完全对冲，呈现未张成随机波动率（USV）。

### 2.2 统一篮子/跨期价差/APO/交割期期权半闭式定价（Section 2.2 & 2.5, Eq. 9–26）

对于任意线性期货篮子 $Y(t) \triangleq \sum_{j=1}^L w_j F(t,T_j)$（含单合约香草 $w=[1]$、跨期价差 $\mathrm{CS}(t,T_1,\Delta)=F(t,T_1)-F(t,T_1+\Delta)$、跨品种裂解/压榨/点火价差 $F_A-F_B$、连续交割期期货 $F(t,T,N)$、以及亚式均价期权 APO 的 running average $A(t)$），其动力学**严格保持**算术结构 $dY(t) = \varphi_Y^\top(T-t)D_v(v(t))dW^{\mathbb{Q}}(t)$，其中：
- **香草期权**：$\varphi_Y(\tau) = \varphi(\Delta T + \tau)$，$\Delta T = T_1 - T$；
- **跨期价差期权（CSO）**：$\varphi_Y(\tau) = \varphi(\Delta T_1 + \tau) - \varphi(\Delta T_2 + \tau)$；
- **跨品种价差期权**：$\varphi_Y(T-t) = \varphi_A(T_1-t) - \varphi_B(T_2-t)$；
- **APO**：$\varphi_{\mathrm{APO}}(\tau) = \sum_{m: T-t_m < \tau} w_m \varphi(\Delta T_m + \tau)$（分段连续）。

**Proposition 2（一维傅里叶积分定价）**：在利率独立假设下，欧式看跌期权价格为：

$$P(t,T,K) = P(t,T)\left[\frac{K-Y(t)}{2} - \int_0^\infty \frac{\operatorname{Im}\left([K-\chi(\omega)]e^{-i\omega K + \psi(\omega)}\right)}{\pi\omega}\,d\omega\right] \tag{11}$$

其中 $\psi = A_\psi(\tau;\omega) + B_\psi(\tau;\omega)\cdot v(t) + i\omega Y(t)$、$\chi = A_\chi(\tau;\omega) + B_\chi(\tau;\omega)\cdot v(t) + Y(t)$，系数由 $2(n+1)$ 维复值 Riccati ODE 求解（Eq. 12a–12d）：

$$R_{\psi,i}[\tau, B_\psi;\omega] = \frac{\sigma_{v,i}^2}{2}B_{\psi,i}^2 + i\omega\rho_i\sigma_{v,i}\varphi_{Y,i}(\tau)B_{\psi,i} - \frac{\omega^2}{2}\varphi_{Y,i}^2(\tau)$$

$$R_{\chi,i}[\tau, B_\psi, B_\chi;\omega] = \sigma_{v,i}^2 B_{\psi,i}B_{\chi,i} + [i\omega B_{\chi,i} + B_{\psi,i}]\rho_i\sigma_{v,i}\varphi_{Y,i}(\tau) + i\omega\varphi_{Y,i}^2(\tau)$$

同时 Delta 与各因子 Vega（$\partial P/\partial v_i$）均可经一维积分半闭式求出（Remark 2）。

### 2.3 无模型矩（Carr–Madan 跨式张成）与隐含曲线去相关性

- **Proposition 3（模型中心矩）**：$\kappa_m(t,T) = A_m(\tau) + B_m(\tau)\cdot v(t)$（$m=2,3$），满足线性 ODE，$R_{2,i}=\varphi_{Y,i}^2$、$R_{3,i}=3\rho_i\sigma_{v,i}\varphi_{Y,i}B_{2,i}$。
- **无模型波动率 $M_2$ 与偏度 $M_3$**（基于 Eq. 16 Carr–Madan 张成公式，尾部用 $\pm 2\sigma_{\mathrm{ATM}}$ 外指数尾补全）：

$$M_2 \triangleq \sqrt{\frac{\kappa_2}{\tau}}, \qquad M_3 \triangleq \frac{\kappa_3}{\kappa_2^{3/2}}$$

- **一月期隐含曲线去相关性（Decorrelation）**：用一月期 ATM CSO 与首腿香草的 Bachelier 隐含波动率 $s_{\mathrm{CS}}, s_1$ 近似（假设 $s_2 \approx s_1$）：

$$1 - \rho = \frac{s_{\mathrm{CS}}^2}{2s_1^2}$$

论文证明该近似仅低于真实 $1-\tilde{\rho}$ 不超过 $(1-\tilde{\rho})/2$ 比例（典型交易日约 0.1% 相对误差）。对应模型瞬时去相关性为 $\frac{\sum_i (\varphi_i(\tau)-\varphi_i(\tau+1/12))^2 v_i}{\sum_i \varphi_i^2(\tau) v_i}$。

### 2.4 测度变换、可识别性与 UKF + 偏度强迫（Skew Forcing）

采用 Duffee (2002) 完全仿射市场价格风险 $\Gamma^{\mathbb{P}} = \Gamma + \operatorname{Diag}(\sigma_v)\operatorname{Diag}(\lambda_v)$，识别约束固定 $\theta_i^{\mathbb{Q}} = 1$、$\Gamma$ 上三角、按 $\kappa_i$ 降序排列、$\beta_{1,n}=0$（因此实际滤波状态维数为 $3n-1$），并估计常数远期基准 $F_0$。
由于无模型 PCA 显示：波动率期限结构 $M_2^2$ 日度变动 96% 由水平+斜率两维解释，但 $M_2^2$ 水平与斜率仅能解释偏度 $M_3$ 日度变动的 **10%** 与去相关性 $1-\rho$ 变动的 **17%**，主模型（V2, V3, VC3）在估计观测方程中加入**偏度强迫项** $y_l - \chi_V (u_l - \bar{u}) s_l$（$u_l$ 为 M1–M7 均值偏度，$s_l \in [-1,1]$ 为 Delta 桶坐标），防止波动率因子被强行扭曲去拟合偏度；**所有样本定价误差与对冲测试均剥离该强迫项**。状态滤波使用带 Gamma 下界重组（floor $\underline{v}=0.001$）的无迹卡尔曼滤波（UKF）。

---

## 3. 实证数据口径、关键指标与审计警示

### 3.1 数据集口径（2013-01-02 至 2024-02-29，共 2,810 个交易日）

- **期货**：Refinitiv NYMEX WTI 日频结算价，M1–M7（距到期 >12 个交易日）+ Q1–Q3 + Y1–Y3（12 月合约），每日 13 条，共 **36,530** 条。
- **香草期权**：CME 美式期权日频结算价（按 Bachelier 模型去美式化），筛选 OI>100 且结算价>$0.10 并剔除静态套利违例，覆盖 M1–M7 与 Q1–Q3 共 10 个标的，9 个 Delta 桶（|Δ|∈0.1..0.5），共 **235,277** 条。样本均值 20D 风险逆转在 Bachelier 波动率下仅 **-0.05**（vs Black 波动率下 **-0.23**），印证价格水平分布近似对称。
- **跨期价差期权（CSO）**：CME 欧式现金结算一月期 CSO（无需去美式化），成交量/持仓量约占香草期权的 3%/8%（中位日成交不足 1%），筛选 OI>0 且结算价>$0.02，覆盖 M1–M6 五个 Delta 桶（0.1, 0.3, 0.5, 0.3, 0.1），共 **70,830** 条。

### 3.2 核心参数估计（Table 5，含偏度强迫，部分关键值）

| 参数 | V2 (f1 / f2) | V3 (f1 / f2 / f3) | VC3 (f1 / f2 / f3) |
|---|---|---|---|
| $\kappa_i$（衰减率） | 0.659 / 0.013 | 2.237 / 0.702 / 0.060 | 3.268 / 0.457 / 0.066 |
| $\beta_{0,i}$ | 18.931 / 6.759 | 16.476 / 11.814 / 5.946 | 7.944 / 15.369 / 6.243 |
| $\beta_{1,i}$ | 2.648 / — | 2.578 / 7.685 / — | 1.633 / 1.061 / — |
| $\sigma_{v,i}$ | 3.449 / 0.774 | 14.794 / 1.027 / 0.901 | 4.348 / 4.386 / 0.862 |
| $\rho_i$ | -0.128 / 0.286 | -0.071 / -0.274 / 0.268 | 0.319 / -0.150 / 0.272 |
| $\Gamma$ 非对角（溢出） | $\Gamma_{12}$=4.043 | $\Gamma_{12}$=3.800, $\Gamma_{13}$=0.351, $\Gamma_{23}$=1.931 | $\Gamma_{12}$=0, $\Gamma_{13}$=0, $\Gamma_{23}$=4.398 |
| $F_0$（远期水平） | 26.963 | 68.575 | 58.640 |
| $\log \mathcal{L}$ | 418,221.09 | 481,426.46 | 467,553.61（含 CSO） |

**核心结构发现**：在 V3 中，2020 COVID 冲击主要触发瞬时因子 $v_1$（数月消退），2022 俄乌冲击主要触发持久水平因子 $v_3$ 并通过 $\Gamma$ 溢出至 $v_1, v_2$；纳入 CSO 后（VC3），**$v_1$ 与 $v_2, v_3$ 溢出完全切断（$\Gamma_{12}=\Gamma_{13}=0$），专职承载曲线去相关性**，$v_2$ 转而承载近端香草波动率（日变动几乎与 V3 的 $v_1$ 重合）。

### 3.3 定价与对冲绩效汇总（Tables 6–12）

| 评估维度 | V2 | V3 | VC3 | V3-U（无强迫） | 算术 vs 几何（2因子无强迫） |
|---|---|---|---|---|---|
| 期货 RMSE（All, %） | 1.19 | 0.46 | **0.38** | 0.54 | $0.58 vs $0.68 /bbl |
| 期货 M1 RMSE（%） | 3.12 | 1.09 | **0.80** | 1.44 | 未报告 |
| 香草 MAE（All, Bachelier $/bbl/yr） | 0.85 | 0.79 | 0.86 | **0.59** | **0.90** vs 1.04 (DM $t$=2.58) |
| 香草 ATM MAE（$/bbl/yr） | 0.39 | **0.30** | 0.39 | 0.34 | **0.48** vs 0.57 |
| 香草 Black MAE（All, %pt） | 未报告 | 未报告 | 未报告 | 未报告 | **1.40** vs 1.70 (DM $t$=2.71) |
| 香草对冲效能（$k=n$ ATM 期权） | 0.95 (MAD 0.96) | **0.97** (MAD 0.96) | 0.96 (MAD 0.96) | 0.83 (失效) | 0.96 vs 0.96 (差 n.s.) |
| 香草对冲日均 |PnL|（cents/bbl） | 3.26 | **2.93** | 3.21 | 5.27 | **3.55** vs 3.68 ($t$=2.94) |
| CSO MAE（$/bbl/yr, 70,654 条） | 未报告 | 0.529 (均值 +0.244) | **0.293** (均值 -0.207) | 未报告 | 几何无半闭式解 |
| CSO 相对 MAE（%） | 未报告 | 37.6% | **14.5%** | 未报告 | — |
| 2M 隐含去相关性秩相关 | 未报告 | 0.13 | **0.92** | 未报告 | — |
| CSO 对冲日均 |PnL|（$k=2$, cents） | 未报告 | 0.95 | **0.89** ($t$=-3.83) | 未报告 | — |

### 3.4 审计警示与局限

1. **偏度耦合局限**：常数杠杆相关 $\rho_i$ 无法捕捉 2020 负偏与 2022 正偏的范式反转；强制让波动率因子拟合偏度（V3-U）虽降低微笑静态误差（MAE 0.59），却使 ATM 期限结构过陡，且加入第 3 个 ATM 对冲期权后**对冲效能从 0.97 崩塌至 0.83**（$v_1, v_2$ 出现异号杠杆相关导致 ATM 退化）。
2. **CSO 流动性与单日对冲噪声**：CSO 结算价噪声较大且前 1% 极端日贡献 64% 未对冲方差；1 日期权对冲 MAD 效能未能超越纯价差期货对冲（0.51–0.55），需拉长至 10 日窗口才能观察到 VC3 相对 V3 的稳定优势。
3. **无季节性与跳跃**：原油季节性与跳跃较弱，若迁移至天然气、农产品或电力期货，需扩展 Andersen (2010) 季节性载荷与跳跃驱动。
4. **利率独立性与美式期权去美式化**：忽略随机利率仅对短中端（M1–Q3）合理；样本外双半切分测试（2013–2018 vs 2018–2024）显示香草定价与对冲稳健，但**期货曲线拟合误差在样本外显著放大**。
5. **非零交易成本/未计滑点**：对冲回测未计买卖价差与冲击成本，且 CSO 日频真实可成交深度远弱于结算价。

---

## 4. 跨交易台迁移与落地评估

- **`Futures`（商品期货/期权台，`native`）**：
  - **日频/分钟 CTA（可直接用于曲线/展期/波动率信号）**：全部基于**日频结算价与期权隐含波动率**，无 L3 逐笔依赖。两大可直接落地的信号：①无模型 Bachelier 隐含一月期去相关性 $1-\rho = s_{\mathrm{CS}}^2/(2s_1^2)$，可作跨期月差交易拥挤度/仓储紧张度指标（论文实证其与曲线绝对斜率秩相关 **0.56**）；②利用 VC3 滤波分离出“水平波动率因子 $v_3$”、“近端瞬时波动率 $v_2$”与“曲线去相关性因子 $v_1$”，用于商品展期/跨期套利仓位风控。国内商品期货（SC 原油、PTA、豆粕、铁矿石等）若有挂牌期权则可复现 $M_2, M_3$；若无 CSO 挂牌，则只能退化至 V3（**注意会系统性高估远端月差波动率 1.2–1.8 倍**）。
  - **500ms 五档快照近似**：对国内活跃商品期权做日内曲面校准时，可用 500ms 中间价替代结算价运行 UKF 在线滤波，利用算术模型 $3n-1$ 维低计算开销优势快速更新希腊字母与月差风险。
  - **L3 逐笔依赖**：无。
- **`hft_maker`（期权/跨期做市台）**：算术框架天然适合负价差与跨期/裂解/均价期权统一报价引擎与联合 Vega 对冲；但必须增加**独立随机杠杆因子**以解决 2020/2022 型偏度符号切换，不可直接用 V3-U 口径对冲。
- **`Ashare_LFT`（A 股低频量化台，`not_applicable`）**：资产结构不同，但“以跨期价差衍生物剥离曲线相关性因子 + 避免用同一组波动率因子强行解释正交的偏度/相关性变动”的因子解耦思想可借鉴于波动率/股指期货基差建模。
