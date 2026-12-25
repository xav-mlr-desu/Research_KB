---
schema_version: '2.0'
doc_id: gh_pfhedge_pfnet
title: 'PFHedge: Deep Hedging in PyTorch — Architecture, Losses, Stochastic Processes & Code Audit (v0.23.0)'
source_type: academic_paper
institution: PFN_Research
institution_type: buy_side_quant
source_channel: GitHub Open Source
series: Engineering Code Audit
authors:
- Shota Imaki
- Masanori Hirano
report_date: '2026-12-12'
year: '2026'
publish_date: '2026-12-12'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- options_equity
- options_commodity
- equity
applicable_assets:
- options_equity
- options_commodity
- equity
- futures_index
- futures_commodity
- multi_asset
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: adapt_needed
  futures_index: adapt_needed
  futures_treasury: adapt_needed
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: direct
research_domain: derivatives_arb
strategy_tracks:
- options_vrp_covered
- options_iv_skew_arb
- dl_rl_gp_mining
economic_l1:
- volatility_higher_moments
- ml_composite_meta
economic_l2:
- implied_vol_vrp_skew
- skewness_kurtosis_jump
- dl_sequence_embedding
input_freq: daily
holding_horizon: multi_horizon
data_tiers:
- price_daily_ohlcv
- options_iv_greeks
reproducibility: needs_feature_eng
methodology:
- closed_form_formula
- deep_learning
- pricing_arbitrage
kb_status: tier1_verified
external_report_ids:
- GH:pfnet-research/pfhedge
source_url: https://github.com/pfnet-research/pfhedge
digest_rel_path: digests/2026/PFN_Research/2026-12-12_gh_pfhedge_pfnet.md
abstract: Preferred Networks Research 开源 PyTorch 深度对冲框架 pfnet-research/pfhedge（v0.23.0，commit 0f5f265，2026-12-12）源码审计。框架围绕 Hedger（模型/特征/风险测度三要素）、状态依赖递归前向循环与无差异效用定价构建，内置 BlackScholes、WhalleyWilmott（渐近最优无交易带宽）、NoTransactionBandNet（Imaki et al. 2021）及 SVIVariance 模块。损失函数覆盖 EntropicRiskMeasure、EntropicLoss、IsoelasticLoss、ExpectedShortfall、QuadraticCVaR 与通用 OCE。随机过程涵盖 Brownian、Heston（Andersen QE-M）、RoughBergomi（McCrickerd–Pakkanen hybrid/conv1d）、MertonJump、KouJump、CIR、Vasicek 与 LocalVolatility；衍生品覆盖 European、Lookback、EuropeanBinary、AmericanBinary、EuropeanForwardStartOption 与 VarianceSwap（注：不含标准美式看涨/看跌期权）。审计发现三处具体代码/文档瑕疵：(1) rough_bergomi.py 的 _gamma 核用 n_steps-1 归一化而非 1/dt，仅当 T=1 年时与 dW1 协方差尺度严格自洽；(2) heston.py 文档默认 sigma=2.0 而代码为 0.2，且未含 Andersen 鞅修正项 K0*；(3) pl() 明确不支持 deduct_final_cost=True。
---

# PFHedge: PyTorch 深度对冲框架源码审计（v0.23.0）

## 1. 元数据与来源说明

- **仓库**：`pfnet-research/pfhedge`（<https://github.com/pfnet-research/pfhedge>）
- **版本与提交**：`pyproject.toml` 版本 `0.23.0`，`commit=0f5f26526aa318af45dff21c3860f1635fea767b`（日期 **2026-12-12**）
- **作者**：Shota Imaki、Masanori Hirano（Preferred Networks, Inc.）
- **机构归属**：`PFN_Research`（`buy_side_quant` / 工业界 AI 研究院）
- **核验范围**：逐行审读 `pfhedge/nn/modules/hedger.py`、`loss.py`、`ww.py`、`svi.py`、`pfhedge/nn/functional.py`、`examples/example_no_transaction_band.py`、`pfhedge/stochastic/rough_bergomi.py`、`heston.py`、`merton_jump.py`、`pfhedge/instruments/derivative/variance_swap.py`、`cliquet.py`。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 `Hedger` 架构与对冲损益定义（`hedger.py` & `functional.py::pl`）

`Hedger(model, inputs, criterion=EntropicRiskMeasure())` 将对冲分解为**输入特征列表**、**可微 PyTorch 模型 `(N, F) -> (N, H)`** 与 **凸/单调风险测度 `HedgeLoss`**。若 `inputs.is_state_dependent()`（如含 `prev_hedge`），则通过 `save_prev_output` forward hook 逐步滚动 `t = 0..T-2`（末步保持不变 `outputs.append(outputs[-1])`）；否则一次性并行前向计算以加速 GPU 训练。

对 $H$ 个对冲工具、$T$ 个时间步、比例交易费率 $c^{(h)}$，卖方对冲组合到期损益为：

$$\mathrm{PL}(Z, \delta, S) = -Z + \sum_{h=1}^{H}\sum_{t=1}^{T}\Big[\delta_{t-1}^{(h)}(S_t^{(h)} - S_{t-1}^{(h)}) - c^{(h)}|\delta_t^{(h)} - \delta_{t-1}^{(h)}|S_t^{(h)}\Big]$$

其中 `deduct_first_cost=True` 时额外扣减首期建仓成本 $c^{(h)}|\delta_0^{(h)}|S_0^{(h)}$；**`deduct_final_cost=True` 尚未支持**（触发 `assert not deduct_final_cost, "not supported"`）。无差异卖方定价 `hedger.price()` 通过 `-criterion.cash(portfolio, target=payoff)` 计算（默认二分搜索 `bisect`，解析形式已重载）。

### 2.2 基准对冲模型与 `NoTransactionBandNet`

1. **`WhalleyWilmott`（`ww.py` & `functional.py::ww_width`）**：小成本渐近最优无交易带宽策略（Davis–Panas–Zariphopoulou 1993 / Whalley–Wilmott 1997）：
   $$w = \left(\frac{3 c \Gamma^2 S}{2 a}\right)^{1/3}, \qquad \delta_t = \mathrm{clamp}\!\big(\delta_{t-1},\; \Delta_{\mathrm{BS}} - w,\; \Delta_{\mathrm{BS}} + w\big)$$
   源码明确警告：当 $\Gamma \to 0$ 时，$\Gamma^{2/3}$ 的反向传播导数发散，会产生 `NaN` 梯度。

2. **`NoTransactionBandNet`（`examples/example_no_transaction_band.py`，Imaki et al. 2021）**：
   保留解析 $\Delta_{\mathrm{BS}}$ 作为锚点，仅用 4 层 `MLP(32, ReLU)` 输出非对称双侧带宽增量 `(w_lo, w_hi)`：
   $$\delta_{\min} = \Delta_{\mathrm{BS}} - \mathrm{LeakyReLU}(w_{\mathrm{lo}}), \qquad \delta_{\max} = \Delta_{\mathrm{BS}} + \mathrm{LeakyReLU}(w_{\mathrm{hi}}), \qquad \delta_t = \mathrm{Clamp}(\delta_{t-1},\, \delta_{\min},\, \delta_{\max})$$
   相比端到端裸 MLP，大幅压缩假设空间并保证零交易成本/大价差下的结构一致性。

3. **`SVIVariance`（`svi.py` & `functional.py::svi_variance`）**：
   $$w(k) = a + b\Big[\rho(k - m) + \sqrt{(k - m)^2 + \sigma^2}\Big], \qquad k = \log(K/S)$$

### 2.3 风险测度损失函数族（`loss.py` & `functional.py`）

| 类名 | 数学公式（令 $X = \mathrm{PL} - Z$） | `cash(X)` 实现 |
|---|---|---|
| `EntropicRiskMeasure(a)` | $\frac{1}{a}\log\mathbb{E}[\exp(-a X)]$（数值稳定 `logsumexp`） | $-\text{loss}(X)$ |
| `EntropicLoss(a)` | $-\mathbb{E}[-\exp(-a X)] = \mathbb{E}[\exp(-a X)]$ | $-\frac{1}{a}\log(\text{loss}(X))$ |
| `IsoelasticLoss(a)` | $-\mathbb{E}[X^{1-a}]$（$0<a<1$）或 $-\mathbb{E}[\ln X]$（$a=1$） | 基类二分搜索 |
| `ExpectedShortfall(p)` | $-\text{mean}(\text{bottom } \lceil pN \rceil \text{ of } X)$（CVaR） | $-\text{loss}(X)$ |
| `QuadraticCVaR(lam)` | $\inf_\omega\big\{\omega + \lambda\,\mathbb{E}[\max(0, -X - \omega)^2]\big\}$（$\lambda\ge 1$，Buehler 2019） | $-\text{loss}(X)$ |
| `OCE(utility)` | $\inf_{w\in\mathbb{R}}\big\{w - \mathbb{E}[u(X + w)]\big\}$（`w` 为可训练 `nn.Parameter`） | 基类二分搜索 |

（注：`QuadraticCVaR` 文档字符串写作 $L_2$ 范数 $\|\min\{0, X+\omega\}\|_2$，而 `functional.py::quadratic_cvar` 实际实现为均方 `.square().mean()` 配合二分法求解一阶条件 $\mathbb{E}[\max(0, -\omega - X)] = \frac{1}{2\lambda}$，严格对应目标函数 $\omega + \lambda\mathbb{E}[\max(0, -\omega - X)^2]$。）

### 2.4 随机过程与衍生品矩阵

- **随机过程（`pfhedge/stochastic/`）**：
  - `BrownianStock`（GBM）
  - `HestonStock`（`generate_heston`）：$dS = S\sqrt{V}dW_1,\; dV = \kappa(\theta - V)dt + \sigma\sqrt{V}dW_2$，用 Andersen (2007) CIR + 中心离散 $\gamma_1=\gamma_2=0.5$。
  - `RoughBergomiStock`（`generate_rough_bergomi`）：$V(t)=\xi\exp(\eta Y^\alpha(t) - \frac{\eta^2}{2}t^{2\alpha+1})$，以 `conv1d` 卷积实现 McCrickerd–Pakkanen (2018) TBSS 混合方案。
  - `MertonJumpStock`（`generate_merton_jump`）：默认 `jump_per_year=68.2`、`jump_mean=0.0`、`jump_std=0.02`（引 Gugole 2016），含精确跳补偿漂移 $-\lambda(e^{\mu_J+\sigma_J^2/2}-1)$。
  - 其余：`KouJump`、`CIR`、`Vasicek`、`LocalVolatility`。
- **衍生品 Payoff（`pfhedge/instruments/derivative/`）**：
  - `EuropeanOption`：$(S_T - K)^+$ / $(K - S_T)^+$
  - `LookbackOption`：$(\max_t S_t - K)^+$ / $(K - \min_t S_t)^+$
  - `EuropeanBinaryOption`：$\mathbb{I}(S_T \ge K)$ / $\mathbb{I}(S_T \le K)$
  - `AmericanBinaryOption`：$\mathbb{I}(\max_t S_t \ge K)$ / $\mathbb{I}(\min_t S_t \le K)$（**注意：仓库仅有美式二元触碰期权，不含标准可提前行权的美式香草期权**）
  - `EuropeanForwardStartOption`（`cliquet.py`）：$(S_T / S_{T'} - K)^+$
  - `VarianceSwap`：$\hat{\sigma}^2 - K$，其中 $\hat{\sigma}^2 = \frac{1}{(T-1)\,dt}\sum_{i=1}^{T-1}\ln(S_{i+1}/S_i)^2$（假定零均值）。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 工具包性质说明

`pfhedge` 为纯 PyTorch 蒙特卡洛研究框架，仓库本身**不包含实盘期权链回测收益基准表**（仅在 docstring 与 `examples/` 中提供固定随机种子的数值单元测试示例）。因此本摘要不虚构任何样本外夏普或成本节约百分比；对应卡片标注 `empirical_status: "untested"`。

### 3.2 源码级审计发现（关键 Bug / 差异清单）

1. **`rough_bergomi.py` 时间尺度缩放隐患（重要）**：
   - 文档公式笔误写为 $\sqrt{1\alpha + 1}$（代码正确实现为 `torch.sqrt(2 * alpha_tensor + 1)`）。
   - 更关键的是 `_gamma` 离散核：
     `_gamma = (discrete_TBSS_fn(arange(2, n_steps), alpha) / (n_steps - 1)) ** alpha`
     此处用 `n_steps - 1` 归一化（相当于隐含总期限 $T = 1$ 年），而同一函数中的 `_dW1_covariance_matrix` 与 `_Y1` 使用的是物理步长 `dt`（例如默认 `dt = 1/250, n_steps = 21` 即 $T = 20/250 = 0.08$ 年）。两者仅当 `(n_steps - 1) * dt == 1.0` 时严格匹配，短期期权下 `_Y2` 卷积权重与 `_Y1` 存在 $(1/T)^\alpha$ 的尺度失配！在实盘研究中使用前必须修正归一化因子。
2. **`heston.py` 文档与实现差异**：
   - 文档字符串写 `sigma (float, default=2.0)`，函数签名实际默认 `sigma: float = 0.2`。
   - 对数价格递推 `k0 = -rho * kappa * theta * dt / sigma` 未包含 Andersen (2007) QE-M 的**鞅修正项 $K_0^*$**，在大步长或高 vol-of-vol 下模拟资产折现期望 $\mathbb{E}[S_T]$ 会略偏离 $S_0$。
3. **`pl()` 不支持平仓成本与市场冲击**：`deduct_final_cost=True` 直接断言失败；未建模滑点、买卖价差与流动性冲击。
4. **`SVIVariance` 无套利约束**：`pfhedge.nn.SVIVariance` 仅提供前向公式，不含 Gatheral–Jacquier 蝶式/日历无套利约束投影。
5. **Python/依赖兼容性**：`pyproject.toml` 声明 `torch >=1.9.0,<3.0.0`，`topp()` 注释提示低版本 PyTorch 返回类型兼容性。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **options（股指/ETF/商品期权）** | `direct` | 需标的路径（历史重采样或校准后的 Heston/Jump/rBergomi 模拟）+ 实际手续费/价差；可直接利用 `Hedger` + `NoTransactionBandNet` + `EntropicRiskMeasure`/`ExpectedShortfall` 离线训练。 | **优先落地场景**：用于 50ETF/300ETF/中证1000 股指期权及商品期权做市商的 **Delta-Vega 动态对冲带宽优化**，替代固定周期再平衡；**务必先修复 `rough_bergomi.py` 核缩放因子**，并在回测中加入实际 bid-ask spread、交易所滑点及离散 lot 舍入。 |
| **Futures（股指/商品/国债期货）** | `adapt_needed` | 若将期货用于合成期权复制（如 VRP / Covered Call 替代 / 阶梯止盈策略），可复用 `NoTransactionBandNet` 的带宽控制思想降低无谓调仓换手。 | 把 `WhalleyWilmott` 三次方根带宽思想迁移至高换手趋势/反转仓位调仓死区（`trade buffer = c^(1/3)` 类非对称缓冲），可显著减少震荡市手续费磨损。 |
| **Ashare_LFT（A 股低频 / 可转债）** | `adapt_needed` | 可转债内嵌下修/强赎/回售期权条款，具备期权 Delta 对冲需求；但受限于融券成本与 T+1，难以直接连续对冲。 | 可借鉴 `pfhedge` 的 `EntropicRiskMeasure` / `QuadraticCVaR` 可微风险目标函数直接训练组合权重网络或可转债动态对冲/仓位缩放模型。 |
