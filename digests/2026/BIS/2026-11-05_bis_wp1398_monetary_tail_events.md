---
schema_version: '2.0'
doc_id: bis_wp1398_monetary_tail_events
title: 'When the unthinkable happens: perceptions of monetary policy in tail events'
source_type: academic_paper
institution: BIS
institution_type: independent_research
source_channel: BIS Working Papers
series: BIS Working Papers No 1398
authors:
- Christiane Baumeister
- Fiorella De Fiore
- Jasmine Xiao
report_date: '2026-11-05'
year: '2026'
publish_date: '2026-11-05'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- rates_bond
- futures_commodity
- multi_asset
applicable_assets:
- rates_bond
- futures_treasury
- futures_commodity
- equity
- multi_asset
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: adapt_needed
  futures_treasury: direct
  etf_lof: adapt_needed
  convertible_bond: not_applicable
  options: adapt_needed
research_domain: timing_regime
strategy_tracks:
- macro_cycle_clock
- treasury_rates_curve
- cta_fundamental_inventory
economic_l1:
- macro_cross_asset
- volatility_higher_moments
- expectations_events
economic_l2:
- growth_inflation_credit
- liquidity_rates_fx
- skewness_kurtosis_jump
- analyst_revision_target
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- rates_macro_indicators
- futures_spot_inventory
- analyst_consensus
reproducibility: needs_feature_eng
methodology:
- closed_form_formula
- statistical_econometric
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- BIS:WP1398
source_url: https://www.bis.org/publications/working-paper-1398-when-unthinkable-happens-perceptions-monetary-policy-tail-events
digest_rel_path: digests/2026/BIS/2026-11-05_bis_wp1398_monetary_tail_events.md
abstract: 论文研究罕见极端负向供给冲击（“尾事件”，如 2020Q2 原油供给扰动）如何通过公众对货币政策反应函数的误判，内生放大并延长通胀与产出波动。在纳入石油（强互补性，劳动-石油替代弹性 ζ=0.10、消费端替代弹性 ψ=0.02）与 Rotemberg 调价成本（φ_p=350）的新凯恩斯一般均衡模型中，私人部门同时面临“双重非观测学习”：既不知石油供给冲击实现值 v_t 与其非正态分布 g（采用扩展窗非参数核密度 KDE 实时更新），也不知时变泰勒规则通胀反应系数 φ_{π,t}（ρ_φ=0.89, σ_ξ=0.16）与政策冲击 ε_t，只能基于可观测宏观结果 (Y_t, Π_{q,t}, R_t) 通过非线性贝叶斯滤波联合推断。定量反事实表明，即便真实 φ_{π,t}≡1.5 保持不变，4σ 尾事件后公众仍将部分通胀飙升误归因于央行趋鸽，导致感知反应系数 φ̂_{π,t} 由 1.50 骤降至约 0.28（3 年后仅修复至 ~1.24），推升预期通胀峰达 +2.25 pp、实际通胀呈驼峰式滞后走高（t=1 达 +2.20 pp）并在产出急跌 -2.67% 后诱发约 +0.42% 的“产出过冲”；相比之下，同幅度折算的 1σ 小冲击与三类单维/全信息反事实均几乎不产生通胀持久性与产出过冲。基于 1985M1–2019M12 美国月度数据的非线性代理变量 VARX 实证（不含 2020 样本，对比 1σ 与 6σ 冲击且归一化至 +10% 实际油价冲击）验证了核心传导方向：大冲击显著引发感知 φ̂_π 下滑（约 -0.21，1σ 误差带）、Blue Chip 通胀预期持久上升（~+0.32 pp）、PCE 通胀持续高企（~+0.80 pp）与产出缺口正向扩张（~+0.78 pp）。
---

# When the unthinkable happens: perceptions of monetary policy in tail events

## 1. 元数据与来源说明

- **标题**：When the unthinkable happens: perceptions of monetary policy in tail events
- **作者**：Christiane Baumeister（University of Notre Dame, NBER & CEPR）、Fiorella De Fiore（Bank for International Settlements & CEPR）、Jasmine Xiao（University of Amsterdam）
- **机构归属**：`BIS`（`independent_research`）
- **报告编号与日期**：`BIS Working Papers No 1398`；封面落款 `November 2026`，第 3 页内文落款 **`November 5, 2026`**（BIS 官网发布提示日期 `2026-11-24`），全文共 57 页
- **来源链接**：<https://www.bis.org/publications/working-paper-1398-when-unthinkable-happens-perceptions-monetary-policy-tail-events>
- **核验方式**：通读正文 Sections 1–6 及附录 A–C 关键算法步骤，并用 `fitz` 高清渲染核验 Page 27（Figure 4）、Page 31（Figure 5）与 Page 35（Figure 6）的精确脉冲响应峰值与误差带宽度。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 含石油互补性的新凯恩斯模型与时变泰勒规则（Sec. 2.1–2.2, Eq. 1–43）

石油同时进入外生供给 $S_t = \bar{S}\exp(v_t)$（$v_t \stackrel{\text{iid}}{\sim} g$，允许厚尾非正态）、家庭消费 CES 篮子（权重 $\chi = 0.02$，替代弹性 $\psi = 0.02$）与企业生产函数（劳动权重 $\alpha = 0.97$，替代弹性 $\zeta = 0.10$），基准校准参数见 Table 1（季频）：$\beta=0.987$，$\sigma=5.00$，$\varphi=1.00$，$\eta=\kappa=6.00$，Rotemberg 调价成本 $\phi_p=350$（对应平坦菲利普斯曲线斜率 $\kappa_{mc}=(\eta-1)/\phi_p \simeq 0.014$）。央行遵循反应系数时变的泰勒规则（对核心通胀 $\Pi_{q,t}$ 与产出缺口反应，其中 $R^*=\beta^{-1}, \Pi_q^*=1.00$）：

$$R_t = R^*\left(\frac{\Pi_{q,t}}{\Pi_q^*}\right)^{\phi_{\pi,t}}\left(\frac{Y_t}{Y_t^n}\right)^{\phi_y}\exp(\epsilon_t), \qquad \epsilon_t \sim \mathcal{N}(0,\sigma_\epsilon^2) \tag{36–37}$$

$$\phi_{\pi,t} = (1 - \rho_\phi)\bar{\phi}_\pi + \rho_\phi\phi_{\pi,t-1} + \xi_t, \qquad \xi_t \sim \mathcal{N}(0,\sigma_\xi^2) \tag{38}$$

校准参数（源自 Bauer, Pflueger & Sunderam, 2024b）：$\bar{\phi}_\pi = 1.50$，$\phi_y = 0.50$，$\rho_\phi = 0.89$，$\sigma_\xi = 0.16$，$\sigma_\epsilon = 0.003$，历史石油供给冲击缩放系数 $\lambda = 0.016$（参考 Baumeister & Hamilton, 2019）。

### 2.2 双重隐状态非线性贝叶斯滤波与 KDE 实时更新（Sec. 2.3 & 3.2, Eq. 44–52）

私人部门无法观测潜变量向量 $\theta_t = (v_t, \phi_{\pi,t}, \epsilon_t)$，仅在期末观测宏观变量 $Z_t = (\log Y_t, \log \Pi_{q,t}, \log R_t)'$。在预期效用（anticipated utility, Kreps 1998）框架下，对每个候选对 $(\phi_\pi, v)$，先计算对应的自然产出 $Y_t^n(v)$ 并反解唯一合理化观测利率的政策冲击：

$$\hat{\epsilon}_t(\phi_\pi, v) = \log\!\left(\frac{R_t}{R^*}\right) - \phi_\pi \log\!\left(\frac{\Pi_{q,t}}{\Pi_q^*}\right) - \phi_y \log\!\left(\frac{Y_t}{Y_t^n(v)}\right) \tag{52}$$

后验权重按非线性贝叶斯滤波更新：

$$\mu_{t|t}(\phi_\pi, v) \propto \mu_{t|t-1}^{\phi_\pi}(\phi_\pi)\,\hat{g}_{t-1}(v)\,f_\epsilon(\hat{\epsilon}_t(\phi_\pi, v))\,K_t(\phi_\pi, v)$$

其中 $K_t(\phi_\pi, v)$ 为模型隐含通胀/产出与观测值偏差的高斯似然核；$\hat{g}_{t-1}$ 为基于历史推断冲击 $\{\hat{v}_s\}_{s<t}$ 的**扩展窗非参数核密度估计（KDE）**（仿 Kozlowski et al., 2020，但输入是**推断值 $\hat{v}_t$** 而非真实 $v_t$）。由于政策不确定性导致 $\hat{v}_t$ 较真实 $v_t$ 衰减，**感知左尾持续薄于真实左尾**——“不可想象的冲击”发生后依然被低估。

### 2.3 实证非线性 Proxy-SVAR / VARX 与分布不对称指标（Sec. 5.1–5.2）

采用 Debortoli, Forni, Gambetti & Sala (2023) 的有限阶非线性 VARX（滞后阶数 $p = q = 12$）：

$$y_t = c + B(L)y_{t-1} + \alpha(L)u_t^{s,\text{oil}} + \beta(L)f(u_t^{s,\text{oil}}) + \varepsilon_t, \qquad f(u_t^{s,\text{oil}}) = (u_t^{s,\text{oil}})^2$$

其中 $u_t^{s,\text{oil}}$ 为将 Baumeister & Hamilton (2019) 石油供给冲击作工具变量投影于六变量基准 VAR(12) 残差所得的无噪声冲击（Forni et al., 2025）。针对幅度为 $u_M$ 的冲击（小冲击 $S=1\sigma$、大冲击 $L=6\sigma$），广义脉冲响应为：

$$\mathrm{GIRF}(h, u_t^{s,\text{oil}} = u_M) = \alpha(L)u_M + \beta(L)u_M^2$$

另在 3 年滚动窗口内定义石油供给冲击分布尾部不对称指标（Footnote 15，取 $\tau=0.05$）：

$$\mathrm{asy}_{\tau,t} = \big(Q_t(1-\tau) - Q_t(0.5)\big) - \big(Q_t(0.5) - Q_t(\tau)\big)$$

## 3. 实证数据口径、关键指标与审计警示

### 3.1 理论模型脉冲响应对比（Figure 4 & Figure 5，高清视觉近似读数）

设定 $t=0$ 发生一次性 **4σ 负向供给冲击**（模拟 2020Q2），随后 $v_t=0$ 且真实 $\phi_{\pi,t}\equiv 1.50, \epsilon_t\equiv 0$：

| 变量（单位） | 基准双重学习（t=0 / 峰值 / 远期） | 单维学习 / 全信息反事实 | 1σ 小冲击等幅折算（Fig. 5） |
|---|---|---|---|
| 感知反应系数 $\hat{\phi}_{\pi,t}$ | **1.50 → ~0.28** ($t=0$)；`~0.64` ($t=2$)、`~0.84` ($t=4$)、`~1.24` ($t=12$) | 恒定于 **1.50** | 几乎不动（~1.49 → ~1.40） |
| 预期通胀 $E_t\Pi_{t+1}$（年化 pp） | $t=1$ 峰达 **~+2.25 pp**；$t=3$ 约 `+0.78 pp`；$t=6$ 约 `+0.25 pp` | ~0 pp | ~0 pp |
| 实际通胀 $\Pi_t$（年化 pp） | $t=0$ `+1.33 pp` → $t=1$ **峰达 ~+2.20 pp**（驼峰）；$t=4$ 约 `+0.47 pp` | 仅 $t=0$ 脉冲，随后归 0 | $t=0$ 约 `+0.55 pp`，$t=1$ 归 0 |
| 产出 $Y_t$（%） | $t=0$ **−2.67%** → **$t=1$ 过冲至 ~+0.42%**、$t=2$ `+0.15%` | 急跌后直接归 0，无过冲 | 约 −1.0% 后直接归 0，无过冲 |
| 名义利率 $R_t$（年化 pp） | $t=0$ **~+5.4 pp**、$t=1$ `~+4.1 pp`，持续 ~8 季 | 仅 $t=0$ 脉冲，随后归 0 | 峰值仅 ~+2.9 pp，次季归 0 |
| 劳动供给 $N_t$ / 实际工资 $w_t$ | $N_t$：−0.57% → $t=1$ **+0.40%**（负财富效应）；$w_t$：−2.0% 后长期略低 | 无劳动过冲 | $N_t$ 无明显过冲 |
| 产出缺口 $\log(Y_t/Y_t^n)$（pp） | $t=0$ **~+1.69 pp**，$t=1$ `~+0.42 pp` | `Learn φ` 仅当期 +1.84 pp | $t=0$ ~+1.1 pp，次季归 0 |

**关键机制拆解**：单独关闭任一学习维度（红线 `Learn φ` 已知 $g$，或绿线 `Learn g` 已知 $\phi_\pi$）均会令感知系数锚定 1.50、通胀预期与产出过冲近乎消失；唯独**双重未知**叠加产生剧烈的非线性信念反馈闭环。

### 3.2 美国月度非线性 VARX 实证（Figure 6，1985M1–2019M12，高清视觉近似读数）

样本刻意**截止于 2019 年 12 月**（排除 2020 疫情），但仍涵盖 1990 年 8 月海湾战争（8σ 事件）以及 1989、1999、2002、2019 年 OPEC 减产/罢工（3–5σ 事件）。数据涵盖 EFFR/Lombardi-Zhu 影子利率、CBO 产出缺口（Chow-Lin 插值）、PCE 同比、Blue Chip CPI 预期、Pflueger 网站 BPS 感知 $\hat{\phi}_\pi$、3 年滚动石油冲击均值与不对称度、WTI 实际油价增速。将 **1σ（小冲击）** 与 **6σ（大冲击）** 均归一化为当期实际油价上涨 **+10%**：

- **感知通胀反应系数（Panel f）**：大冲击在第 3 个月降至谷底约 **`−0.21`**（1 sd 误差带约 `[−0.30, −0.10]`），第 6 个月后回到 0 附近；小冲击几乎平坦（最低约 `−0.07`）。
- **Blue Chip 通胀预期（Panel e）**：大冲击第 7 个月峰值约 **`+0.32 pp`**（小冲击峰值约 `+0.10 pp`）。
- **PCE 通胀（Panel c）**：大冲击持续走高，第 6 个月峰达 **`+0.80 pp`**（小冲击约 `+0.35 pp` 且快速衰减）。
- **产出缺口（Panel b）**：大冲击自第 2 个月起持续扩张，第 6–12 个月达 **`+0.78 pp`**（小冲击近似为 0）。
- **联邦基金/影子利率（Panel d）**：大冲击缓慢升至 **`+1.0 pp`**（7–12 个月，小冲击接近 0）。
- **分布均值（Panel g）与不对称度（Panel h）**：大冲击后 3 年滚动均值持续左移至约 `−0.13`；但值得注意**不对称度先于第 1 个月冲高至 `+0.33`，随后才急跌至第 9 个月的 `−0.54`**（详见审计警示）。

### 3.3 审计警示与原文局限

1. **误差带仅为 1 个标准差（~68% CI）**：Figure 6 阴影带为 bootstrap **1 sd** 区间而非 95% 置信带；按 1.96 sd 估计，核心检验 Panel (f) 感知反应系数 $\hat{\phi}_\pi$ 的统计显著性仅属边缘水平（且 6 个月后即回归 0），不能夸大为强显著的长期结构断裂。
2. **平方非线性函数的对称性假设与 Panel (h) 异象**：VARX 设定 $f(u) = u^2$ 强制假设正、负大冲击产生相同方向的非线性放大（且实证仅检验负向供给冲击放大）；同时 Panel (h) 不对称度在大冲击第 1 个月出现反向正跳（`+0.33`）再大幅转负，文内未对此瞬态反号给出解释。
3. **代理变量口径差异**：理论模型中通胀反应系数为**结构参数 $\phi_{\pi,t}$**，而实证用的是 **Blue Chip 调查反推的短期感知反应系数**（Bauer et al., 2024b）；且模型按季频校准、实证为月频 VARX，GDP 与潜在产出均经插值处理。
4. **参数敏感性与样本外验证**：模型依赖极低的石油互补替代弹性（$\zeta=0.10, \psi=0.02$）与极平的菲利普斯曲线（$\kappa_{mc}=0.014$）；2020–2024 真实样本未纳入 VARX 估计，严格意义上仍待后续样本外拟合评估。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Futures（国债期货 / 大宗商品 CTA）** | `direct` | 冲击尾部不对称指标 $\mathrm{asy}_{0.05,t}$ 与二次非线性冲击项 $u^2$ 仅需滚动历史收益/供给冲击序列即可构造；国内国债/利率宏观模型可替代使用“一致预期问卷反推的货币政策隐含反应斜率”或利率互换-通胀预期 beta 作为 $\hat{\phi}_{\pi,t}$ 代理。 | **（1）商品供应链尾事件择时**：面对原油、能化、有色或农产品 `≥3σ` 极端供给断供，**切忌用线性弹性外推通胀持续性与利率反应**——市场在尾事件后往往系统性低估央行紧缩决心并拉长通胀预期交易窗口；**（2）国债期货久期管理**：跟踪 `asy_{0.05,t}`（3 年滚动窗口尾部左偏）叠加隐含政策反应系数下滑，作为预防“滞胀误判引发长端利率二次冲高”的宏观风控闸门；**（3）区分小冲击与尾事件**：日常 `1σ` 油价波动按均值回归处理，唯有突破历史分布尾部的“不可想象”事件才激活非线性放大模块。 |
| **Ashare_LFT（宏观周期与风格轮动）** | `adapt_needed` | 需外接月频/季频宏观一致预期、CPI/PPI 与全球原油/大宗供给冲击指数；低频风格择时可用。 | 在全球重大供给冲击期（如地缘能源危机），根据“感知鹰派度低估 → 实际产出缺口短期过冲 + 通胀预期粘性抬升”机制，战术性超配通胀敏感/上游资源与低久期红利板块，谨慎应对长久期高估值成长股的估值压缩。 |
| **hft_maker（高频做市）** | `not_applicable` | 论文属季/月频宏观一般均衡与预期学习模型，不适用于盘口微观结构。 | 无直接落地价值。 |
