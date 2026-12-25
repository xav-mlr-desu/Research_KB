---
schema_version: '2.0'
doc_id: gh_svi_vol_surface_python_2026
title: 'Open-Source SVI / Heston Volatility Surface Repositories Audit: Static Arbitrage, COS Pricing & Higher-Order Greeks'
source_type: academic_paper
institution: OpenSource_VolSurface
institution_type: independent_research
source_channel: GitHub Open Source
series: Engineering Code Audit
authors:
- XanderRobbins (Alexander Robbins)
- FlashAlpha-lab (tomaszdobrowolski1)
report_date: '2026-12-22'
year: '2026'
publish_date: '2026-12-22'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- options_equity
- options_commodity
applicable_assets:
- options_equity
- options_commodity
- futures_index
- futures_commodity
migration_matrix:
  cn_equity: not_applicable
  futures_commodity: adapt_needed
  futures_index: adapt_needed
  futures_treasury: not_applicable
  etf_lof: not_applicable
  convertible_bond: adapt_needed
  options: adapt_needed
research_domain: derivatives_arb
strategy_tracks:
- options_iv_skew_arb
- options_vrp_covered
economic_l1:
- volatility_higher_moments
economic_l2:
- implied_vol_vrp_skew
- realized_vol_idiosyncratic
input_freq: daily
holding_horizon: multi_horizon
data_tiers:
- options_iv_greeks
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- closed_form_formula
- pricing_arbitrage
kb_status: tier1_verified
external_report_ids:
- GH:XanderRobbins/Arbitrage-Free-Volatility-Surface
- GH:FlashAlpha-lab/volatility-surface-python
source_url: https://github.com/XanderRobbins/Arbitrage-Free-Volatility-Surface
digest_rel_path: digests/2026/OpenSource_VolSurface/2026-12-22_gh_svi_vol_surface_python_2026.md
abstract: 对两个开源波动率曲面仓库 XanderRobbins/Arbitrage-Free-Volatility-Surface（commit 56919ae，2026-05-14，纯本地实现）与 FlashAlpha-lab/volatility-surface-python（commit 6c210aa，2026-12-22，商业 SDK 封装 + 理论文档）的逐行源码与数学公式审计。两仓库覆盖 SVI/SSVI 参数化、Heston COS 定价、蝶式/日历静态无套利检验、Vanna/Charm/Volga/Speed 高阶 Greeks、方差互换复制及 OHLCV 已实现波动率估计量。审计并通过数值验证捕获 6 项重大 Bug 与数学错误：(1) Arbitrage-Free 的 heston.py COS 定价在近 BS 参数下输出 57.38（真值 10.45，误差 5.5x），因 payoff 系数公式错误、双重 2/(b-a) 缩放及双重计入 log(S)；(2) arbitrage.py 蝶式检查硬编码 C1-2C2+C3，在无套利平直 BS 曲面非等距行权价 (90,95,105) 上误报 -1.2808 违例；(3) svi.py 定义了约束函数却未传入优化器，且 surface.py 将最小方差误作 ATM 方差 w(0)；(4) FlashAlpha 文档将 Lee 动量界误写为 4/T（应为无量纲 2）且误称 w''(k)>=0 足以排除蝶式套利（给出反例 min w''=+0.00025 而 min g=-1.3722）；(5) 方差互换公式遗漏 e^{rT} 与离散修正项 -(F/K0-1)^2/T；(6) Yang-Zhang 公式根号内多除以 n。
---

# 开源波动率曲面仓库联合审计：SVI / SSVI / Heston / 静态无套利与高阶 Greeks

## 1. 元数据与来源说明

本摘要合并审计两个 2026 年更新的开源波动率曲面仓库，二者定位迥异但内容互补：

| 仓库 | Commit 与日期 | 定位与可执行性 | 核心模块 |
|---|---|---|---|
| `XanderRobbins/Arbitrage-Free-Volatility-Surface` | `56919ae` (**2026-05-14**) | 纯本地 Python/SciPy 实现（含 synthetic data 与 pytest） | `vol_surface/{svi,arbitrage,heston,iv_solver,surface}.py` |
| `FlashAlpha-lab/volatility-surface-python` | `6c210aa` (**2026-12-22**) | **商业付费 API 封装示例**（所有 `examples/*.py` 均调用远程 `fa.adv_volatility(SYMBOL)`，无本地校准实现）+ 4 篇 `theory/*.md` | `examples/{svi_calibration_example,arbitrage_detection_butterfly_calendar,greeks_surface_vanna_charm,variance_swap_pricing}.py` + `theory/*.md` |

- **机构归属**：`OpenSource_VolSurface`（`independent_research`）
- **主来源链接**：<https://github.com/XanderRobbins/Arbitrage-Free-Volatility-Surface>

## 2. 核心数学框架、精确公式与实现口径

### 2.1 Raw SVI 与 SSVI 参数化

令对数远期在值度 $k = \log(K / F)$（$F = S e^{rT}$），总隐含方差 $w(k, T) = \sigma_{\mathrm{IV}}^2(k, T) \cdot T$：

- **Raw SVI**（两仓库一致）：
  $$w(k) = a + b\Big[\rho(k - m) + \sqrt{(k - m)^2 + \sigma^2}\Big]$$
  - 最小方差位于 $k^* = m - \frac{\rho\sigma}{\sqrt{1-\rho^2}}$，值 $w_{\min} = a + b\sigma\sqrt{1-\rho^2} \ge 0$。
  - **正确 ATM 总方差**：$w(0) = a + b(-\rho m + \sqrt{m^2 + \sigma^2})$。
- **SSVI**（Gatheral–Jacquier 2014，仅见于 `FlashAlpha theory/svi_parameterization.md`）：
  $$w(k, T) = \frac{\theta_T}{2}\left(1 + \rho\varphi(\theta_T)k + \sqrt{(\varphi(\theta_T)k + \rho)^2 + 1 - \rho^2}\right)$$
  其中 $\theta_T = w(0, T)$。

### 2.2 静态无套利充要条件（蝶式 & 日历）

1. **蝶式无套利（风险中性密度非负，Breeden–Litzenberger / Roper 2010）**：
   - 离散非等距行权价 $K_1 < K_2 < K_3$ 正确不等式：
     $$C(K_2) \le \frac{K_3 - K_2}{K_3 - K_1} C(K_1) + \frac{K_2 - K_1}{K_3 - K_1} C(K_3)$$
   - 光滑总方差曲面正确充要条件（Durrleman 函数）：
     $$g(k) = \left(1 - \frac{k w'(k)}{2 w(k)}\right)^2 - \frac{w'(k)^2}{4}\left(\frac{1}{w(k)} + \frac{1}{4}\right) + \frac{w''(k)}{2} \ge 0 \quad \forall k$$
   - **Lee (2004) 翼部渐近斜率界**：$\limsup_{|k|\to\infty} w(k)/|k| \le 2 \implies b(1 + |\rho|) \le 2$（无量纲常数，不含 $1/T$）。
2. **日历无套利**：在**固定对数远期在值度 $k$**（而非固定行权价 $K$）下满足：
   $$\frac{\partial w(k, T)}{\partial T} \ge 0 \iff w(k, T_1) \le w(k, T_2) \quad (T_1 < T_2)$$

### 2.3 高阶 Greeks、方差互换复制与已实现波动率

- **二/三阶 Greeks**（`greeks_surface_vanna_charm.py` 定义口径）：
  $$\mathrm{Vanna} = \frac{\partial \Delta}{\partial \sigma} = \frac{\partial \mathcal{V}}{\partial S}, \quad \mathrm{Charm} = \frac{\partial \Delta}{\partial T} = \frac{\partial \Theta}{\partial S}, \quad \mathrm{Volga} = \frac{\partial \mathcal{V}}{\partial \sigma}, \quad \mathrm{Speed} = \frac{\partial \Gamma}{\partial S}$$
- **方差互换静态复制与 VIX 正确公式**（Carr–Madan 1998 / CBOE）：
  $$K_{\mathrm{var}} = \frac{2 e^{rT}}{T}\sum_i \frac{\Delta K_i}{K_i^2} Q(K_i) - \frac{1}{T}\left(\frac{F}{K_0} - 1\right)^2, \qquad \mathrm{ConvexityAdj} = \sqrt{K_{\mathrm{var}}} - \sigma_{\mathrm{ATM}}$$
- **OHLCV 波动率估计量效率对比**（`theory/realized_volatility_estimators.md`）：Close-to-Close (`1x`)、Parkinson (`~5x`)、Garman-Klass (`~7-8x`)、Yang-Zhang (`~14x`，正确年化公式应为 $\sqrt{252\,[\sigma_o^2 + k\sigma_c^2 + (1-k)\sigma_{rs}^2]}$，其中 $k = \frac{0.34}{1.34 + (n+1)/(n-1)}$)。

## 3. 实证数据口径、关键指标与审计警示

两仓库均**不含真实市场实证绩效基准表**（`Arbitrage-Free` 含合成数据脚本；`FlashAlpha` 为云端 API 示例）。本摘要对 `Arbitrage-Free-Volatility-Surface` 执行了本地 Python 数值验证，确证以下 **6 项重大缺陷（严禁未修复直接上生产）**：

| # | 所属仓库 / 文件 | 缺陷类型 | 源码事实与本地数值复现验证 |
|---|---|---|---|
| **1** | `Arbitrage-Free` `vol_surface/heston.py` | **COS 定价致命 Bug（误差 5.5x）** | `_call_payoff_coefficient` 的 $k=0$ 与 $k>0$ 积分式错误、在 line 146 与 line 192 **双重乘以 `2/(b-a)`**，且特征函数已含 $+iu\ln S$ 却又在 `chi_k` 传入 $x=\ln S$（双重计入 $\ln S$）。**实测复现**（近 BS 参数 `S=100, K=100, T=1, r=0.05, κ=2, θ=0.04, ξ=0.01, ρ=-0.5, v0=0.04, N=128`）：`price_call_cos` 输出 **`57.380984`**，Black-Scholes 真值为 **`10.450584`**！另 line 235 若缺 `option_type` 列会因 `"call".values` 崩溃。 |
| **2** | `Arbitrage-Free` `vol_surface/arbitrage.py` | **非等距蝶式检查致命 Bug** | docstring 写了正确的非等距凸性公式，但源码 line 68 硬编码 `butterfly_price = C1 - 2*C2 + C3`。**实测复现**：对完全无套利的平直 BS 曲面（`S=100, T=0.25, r=0.05, IV=0.20`）和非等距行权价 `(90, 95, 105)`，误报违例 **`butterfly_price = -1.280750`**！日历套利亦按固定 `K` 而非固定 $k=\log(K/F)$ 校验。 |
| **3** | `Arbitrage-Free` `vol_surface/svi.py` & `surface.py` | **约束失效 + ATM 混淆 + Vega 定义错误** | (a) `fit_svi_slice` 定义了 `constraint_b/sigma/rho` 却**从未传入优化器**，也未约束 $w_{\min}\ge 0$ 与 $g(k)\ge 0$；边界 `a >= 0` 过度限制；Lee 界误写为 `<= 4`（过松 2 倍）。(b) `surface.py::term_structure` line 646 用 $w_{\min} = a + b\sigma\sqrt{1-\rho^2}$ 冒充 $w(0)$。(c) `greek_surface(greek='vega')` 实际计算 $\partial C/\partial v_0$（对方差求导）而非 $\partial C/\partial \sqrt{v_0}$。 |
| **4** | `Arbitrage-Free` `vol_surface/iv_solver.py` | **初值函数名不副实** | `_jaeckel_initial_guess` 计算了 `beta` 却从未引用，实际只是 Corrado–Miller/Manaster–Koehler 与 Brenner–Subrahmanyam 分段初值，并非 Jäckel (2015) 有理逼近。 |
| **5** | `FlashAlpha` `theory/svi_parameterization.md` & `volatility_surface_arbitrage.md` | **数学定理错误（已反例证伪）** | (a) 误将 Lee 界写成 `b*(1+|rho|) < 4/T`（多余 `1/T`，且应为 $\le 2$）；(b) 误称 `w''(k) >= 0` 是“充分（非必要）”条件。**反例验证**：Raw SVI `(a=0.005, b=0.8, ρ=-0.5, m=0, σ=0.05)` 在 `k∈[-2,2]` 上 $\min w = 0.03965 > 0$ 且 $\min w'' = +0.000250 > 0$，但 **$\min g(k) = -1.372201$**（`k = -0.1141`，严重蝶式套利！）。 |
| **6** | `FlashAlpha` `theory/variance_swaps.md` & `realized_volatility_estimators.md` | **定价/估计量公式遗漏因子** | (a) 方差互换离散复制式遗漏贴现乘子 $e^{rT}$ 与 ATM 离散修正项 $-\frac{1}{T}(F/K_0 - 1)^2$；(b) Yang-Zhang 公式根号内多除以 `n`（将年化波动率缩水 $\sqrt{n}$ 倍）。 |

此外，`FlashAlpha-lab/volatility-surface-python` 所有示例脚本均强依赖收费 API 端点，无离线可用校准算法，评估时应明确区分“文档概念”与“开源可复现代码”。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **options（股指/ETF/商品期权）** | `adapt_needed` | 需全行权价-到期日期权链（买一卖一报价、无风险利率/远期价、股息率）。 | **可借鉴设计框架，严禁直接复用 Bug 代码**：(1) 构建内部 SSVI/Raw SVI 校准器时必须把 **Durrleman `g(k) >= 0`、日历 `dw/dT >= 0`（固定 $k$）、Lee 界 `b(1+|ρ|) <= 2`** 写入惩罚项或硬约束；(2) 非等距行权价蝶式检验必须采用带权重凸性公式；(3) 方差互换与 VRP 监控须补齐 $e^{rT}$ 与 $-(F/K_0-1)^2/T$ 修正项；(4) 高阶 Greeks（Vanna/Charm）建议按校准后曲面用中心有限差分或 `autogreek` 计算。 |
| **Futures（股指/商品期货）** | `adapt_needed` | 可直接利用修正后的 **Yang-Zhang / Garman-Klass OHLC 已实现波动率估计量**（去掉多余 `/n`）构建期货品种波动率调节因子与 VRP 代理。 | 股指/商品期权隐含的 Vanna/Charm 敞口与 variance swap 凸性溢价（`fair_vol - ATM_IV`）可作为对应主力期货的跨品种拥挤度与尾部风险预警指标。 |
| **convertible_bond（可转债）** | `adapt_needed` | 转债隐含波动率常按单一正股 IV 估算，可引入 SVI 偏度修正（负 $\rho$ 对应下跌保护价值）。 | 仅作为概念借鉴（高价/低价转债隐含波动率微笑形态分析），不直接迁移代码。 |
| **Ashare_LFT（A 股低频）** | `not_applicable` | — | 无直接应用场景（除非结合期权链提取股票层面 VRP/Skew 因子，见 `options` 台）。 |
