---
schema_version: '2.0'
doc_id: arxiv_2302_08002
title: Deep Learning Enhanced Realized GARCH
source_type: academic_paper
institution: USyd_UNSW
institution_type: academic
source_channel: CTA-Quant-Papers
series: arXiv:2302.08002v2 [econ.EM]
authors:
- Chen Liu
- Chao Wang
- Minh-Ngoc Tran
- Robert Kohn
report_date: '2023-10-17'
year: '2023'
publish_date: '2023-10-17'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- options_equity
- futures_index
applicable_assets:
- equity
- futures_index
- futures_commodity
- options_equity
- options_commodity
- etf_lof
migration_matrix:
  cn_equity: direct
  futures_commodity: direct
  futures_index: native
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: native
research_domain: ai_ml_infrastructure
strategy_tracks:
- dl_rl_gp_mining
- options_vrp_covered
- cta_trend_momentum
economic_l1:
- volatility_higher_moments
- ml_composite_meta
economic_l2:
- realized_vol_idiosyncratic
- implied_vol_vrp_skew
- dl_sequence_embedding
input_freq: intraday_multi_min
holding_horizon: short_swing
data_tiers:
- price_intraday_1m
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- deep_learning
- statistical_econometric
- time_series_signal
- pricing_arbitrage
kb_status: tier1_verified
external_report_ids: []
source_url: https://arxiv.org/abs/2302.08002
digest_rel_path: digests/2023/USyd_UNSW/2023-10-17_arxiv_2302_08002_dl_realized_garch.md
abstract: 提出将 LSTM 门控循环网络嵌入 Realized GARCH（RealGARCH）框架的 DeepRGARCH 模型，联合建模日收益率与 5 分钟已实现方差（RV5），保留杠杆效应与波动率聚集的计量可解释性，同时捕捉非线性与长记忆动态。采用似然退火与数据退火序贯蒙特卡洛（SMC）进行贝叶斯推断和样本外滚动预测。在 Oxford-Man 31 个全球股指（含上证综指 SSEC，2004–2022）上，DeepRGARCH 在 28/31 指数上获得最高边际似然（平均对 GARCH/RECH/RealGARCH 贝叶斯因子约 e^58/e^30/e^14），并在波动率 MSE/MAD、1%/5% VaR 与 ES、PPS 以及一日平值跨式期权模拟交易（平均夏普 0.8–1.2，SSEC 场景 1 夏普 4.6）全面领先基准模型。
---

# Deep Learning Enhanced Realized GARCH

## 1. 元数据与来源说明

| 字段 | 核实值 |
|---|---|
| 原文标题 | Deep Learning Enhanced Realized GARCH |
| 作者 | Chen Liu\*、Chao Wang\*、Minh-Ngoc Tran\*、Robert Kohn† |
| 机构 | \*Discipline of Business Analytics, The University of Sydney Business School；†School of Economics, UNSW Business School |
| 报告日期 | `2023-10-17`（`arXiv:2302.08002v2 [econ.EM] 17 Oct 2023`） |
| 开源代码 | `https://github.com/VBayesLab/DeepRGARCH` |
| 文档来源 | `raw_sources/github/track_a/CTA-Quant-Papers/71_Deep_Learning_Realized_GARCH_Liu2023.pdf`（46 页） |
| 校验方式 | 全文 `pdftotext` 提取 + 首页、核心方程组（p.8–9）、Table 1–6 及附录 SSEC 逐表核验 |

## 2. 核心逻辑、精确公式与实现口径

### 2.1 模型结构：DeepRGARCH($p, q$) 与 DeepRGARCH(1,1)

基于 5 分钟高频对数收益率计算日度已实现方差（RV5）：
$$\mathrm{rv}_t := \sum_{j=1}^{n} r_{t_j}^2, \quad r_{t_j} = \log P(t_j) - \log P(t_{j-1})$$
因高频日内测度忽略隔夜波动与开盘初期噪声，采用 Hansen & Lunde (2005) 全局缩放系数：
$$\tilde{\sigma}_t^2 = \hat{c} \cdot \mathrm{rv}_t, \quad \hat{c} = \frac{\sum_{i=1}^T y_i^2}{\sum_{i=1}^T \mathrm{rv}_i}$$
其中去均值收盘到收盘百分比对数收益率为：
$$y_t = 100 \left(\log\frac{P_t}{P_{t-1}} - \frac{1}{T}\sum_{i=1}^T \log\frac{P_i}{P_{i-1}}\right)$$

**DeepRGARCH(1,1) 完整方程组（Equation 7a–7f，p.9）**：
$$\begin{aligned}
y_t &= \sigma_t \epsilon_t, \quad \epsilon_t \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0, 1) \\
\sigma_t^2 &= g(\omega_t) + \gamma \, \mathrm{rv}_{t-1} + \beta \, \sigma_{t-1}^2 \\
\mathrm{rv}_t &= \xi + \varphi \, \sigma_t^2 + \tau(\epsilon_t) + u_t, \quad u_t \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0, \sigma_u^2) \\
\omega_t &= \beta_0 + \beta_1 h_t \\
h_t &= \mathrm{LSTM}(x_t) \\
x_t &= \left(\omega_{t-1}, y_{t-1}, \sigma_{t-1}^2, \mathrm{rv}_{t-1}\right)
\end{aligned}$$
其中：
- 杠杆函数 $\tau(\epsilon) = \tau_1 \epsilon + \tau_2(\epsilon^2 - 1)$；
- 非负激活函数 $g(\omega_t) := \max\{\omega_t, 0\}$（ReLU），保证条件方差 $\sigma_t^2 > 0$；
- 参数量极其紧凑：单隐状态 LSTM 版本共 **7 个 GARCH 参数** $(\beta, \gamma, \xi, \varphi, \tau_1, \tau_2, \sigma_u)$ + **26 个 LSTM 参数**（$\beta_0, \beta_1$ 及 LSTM 内部 24 个权重/偏置），有效缓解小样本过拟合。

### 2.2 贝叶斯联合似然与 SMC 序贯推断

联合对数似然（Equation 8，p.9；注：原文第二项求和下限排版印刷为 $t-1$，实指 $t=1$）：
$$\ell(\mathbf{y}, \mathbf{rv}\mid\theta) = -\frac{1}{2}\sum_{t=1}^{T}\left[\log(2\pi) + \log\sigma_t^2 + \frac{y_t^2}{\sigma_t^2}\right] - \frac{1}{2}\sum_{t=1}^{T}\left[\log(2\pi) + \log\sigma_u^2 + \frac{u_t^2}{\sigma_u^2}\right]$$
其中 $u_t = \mathrm{rv}_t - \xi - \varphi\sigma_t^2 - \tau_1 y_t/\sigma_t - \tau_2(y_t^2/\sigma_t^2 - 1)$。LSTM 参数先验取 $\mathcal{N}(0, 0.1)$。
- **样本内估计**：似然退火 SMC（$\pi_k(\theta) \propto p(\theta)p(\mathbf{y},\mathbf{rv}\mid\theta)^{\gamma_k}$），依据 ESS（$\mathrm{ESS} = 1/\sum_{j=1}^M (W_t^j)^2$）自适应调整温度序列 $\gamma_k$；
- **样本外滚动预测**：数据退火 SMC（$\pi_t(\theta) \propto p(\theta)p(\mathbf{y}_{1:T+t}, \mathbf{rv}_{1:T+t}\mid\theta)$），每到来一个新交易日在线更新后验粒子权重。

### 2.3 尾部风险损失与期权定价模拟公式

- **VaR 分位数损失（Eq. 17）**：$\mathrm{Qloss} := \sum_{y_t \in \mathcal{D}_{\text{test}}} (\alpha - \mathbb{I}(y_t < Q_t^\alpha))(y_t - Q_t^\alpha)$；
- **VaR-ES 联合非对称拉普拉斯损失（AL JointLoss，Eq. 18）**：
  $$\mathrm{JointLoss} := \frac{1}{T_{\text{test}}}\sum_{\mathcal{D}_{\text{test}}}\left[-\log\left(\frac{\alpha - 1}{\mathrm{ES}_t^\alpha}\right) - \frac{(y_t - Q_t^\alpha)(\alpha - \mathbb{I}(y_t \le Q_t^\alpha))}{\alpha\,\mathrm{ES}_t^\alpha}\right]$$
- **一日到期平值跨式期权定价模拟（Eq. 20–23，p.19–20）**：假设标的初始价 \$1、执行价 \$1、无风险利率 0，代理模型 $M$ 给出看涨期权报价 $P_{t,M} = 2\Phi(\frac{1}{2}\sigma_{t,M}) - 1$，两两以中间价 $P_t = (P_{t,M_1}+P_{t,M_2})/2$ 成交；买方/卖方采用 Delta 对冲比率 $\delta_{\text{straddle}} = 1 - 2\Phi(\frac{1}{2}\sigma_{t,M})$，买方日收益为 $|r_t| - 2P_t + r_t(1 - 2\Phi(\frac{1}{2}\sigma_{t,M}))$。

### 2.4 核验后的核心实证结果（31 个全球指数，2004–2022）

数据来自 Oxford-Man Realized Library，对半切分训练/测试（平均各 2,139 个交易日；测试集完整覆盖 2020 年新冠疫情冲击）。对比基准：`GARCH`、`RECH`（RNN+GARCH）、`RealGARCH`。

| 指标（31 指数均值 / 最优计数） | GARCH | RECH | RealGARCH | DeepRGARCH | 来源 |
|---|---:|---:|---:|---:|---|
| 边际对数似然 Mar.llik（均值） | -3411.9 | -3384.3 | -3368.4 | **-3354.0** | Table 1 (p.13) |
| 相对 GARCH 贝叶斯因子 BF（均值） | 1 | $e^{28}$ | $e^{44}$ | **$e^{58}$** | Table 1 (p.13) |
| RV5 波动率预测 MSE（均值） | 0.196 | 0.184 | 0.153 | **0.147** | Table 2 (p.15) |
| RK-Parzen MSE（均值） | 0.243 | 0.227 | 0.204 | **0.192** | Table 2 (p.15) |
| RV5 MAD（均值） | 0.289 | 0.278 | 0.248 | **0.241** | Table 3 (p.16) |
| 1% Qloss / JointLoss（均值） | 78.545 / 2.262 | 76.549 / 2.224 | 79.518 / 2.266 | **76.141 / 2.223** | Table 4 (p.18) |
| 5% Qloss / JointLoss（均值） | 260.099 / 1.859 | 253.029 / 1.825 | 258.329 / 1.853 | **248.735 / 1.812** | Table 4 (p.18) |
| PPS（负对数预测似然，均值） | 1.355 | 1.339 | 1.348 | **1.336** | Table 4 (p.18) |
| 期权模拟 Scenario 1 年化收益(¢)/Sharpe | -6.7 / -1.0 | 5.2 / 0.4 | -6.2 / -1.1 | **10.8 / 0.8** | Table 5 (p.21) |
| 期权模拟 Scenario 4（对决 RECH）收益/Sharpe | — | — | -13.2 / -1.6 | **19.1 / 1.2** | Table 5 (p.21) |
| MCS 75% 置信度入选次数（MSE / MAD / Opt） | 1 / 1 / 5 | 5 / 4 / 13 | 18 / 11 / 6 | **24 / 26 / 22** | Table 6 (p.23) |

**上证综指（SSEC）专项核验（附录 Table 7–12，p.29–46；训练 2004-01-02~2012-12-31 共 2,184 天，测试 2013-01-04~2021-12-31 共 2,185 天）**：
- 参数估计：`deeprgarch` 的 $\beta=0.282, \beta_0=0.614, \beta_1=5.107, \gamma=0.348$，`Mar.llik=-4045.6`（`BF=e^48` vs GARCH `-4094.0`，优于 RealGARCH `-4048.9`）；
- RV5 预测 MSE：DeepRGARCH **0.205** vs RealGARCH 0.220 vs GARCH 0.283（5 个已实现代理全部第一）；
- 1%/5% Qloss：DeepRGARCH **66.544 / 263.583** vs RealGARCH 88.955 / 306.895；
- 模拟期权交易：Scenario 1 年化收益 **68.4¢（Sharpe 4.6）**，Scenario 4 **149.6¢（Sharpe 7.4）**，显著优于 RealGARCH（-29.2¢ / -3.3，-60.7¢ / -7.7）。

*(注：全文未报告实时计算耗时、多步（$h>1$）预测对比，以及期权交易手续费/买卖价差；另外误差分布仍采用正态 $\epsilon_t$，若改为 Student-t 可进一步提升厚尾拟合。原文结论 4.1 称在 28/31 指数上最优，且 Table 1 中 SPX 单项 RealGARCH `-3100.1` 略高于 DeepRGARCH `-3104.7`。)*

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频（`Ashare_LFT`）
- **迁移评级**：`direct`（直接适用）。上证综指 SSEC 已在论文样本外（2013–2021）得到强实证验证。A 股量化组合可直接利用 1m/5m 分钟 K 线合成个股或指数 $\mathrm{rv}_t$（沪深 300/中证 500/中证 1000），上线 DeepRGARCH(1,1) 输出次日条件波动率 $\hat{\sigma}_{t+1}$：
  - 用于风险模型波动率预测（替代传统 EWMA/GARCH(1,1)）；
  - 用于组合波动率目标制（Vol-Targeting）与极端尾部 VaR/ES 风险预算限额。

### 3.2 商品期货 / 股指期货 / 国债期货（`Futures`）
- **可直接用于分钟/日频 CTA**：**是（Native / Direct）**。国内股指期货（IF/IH/IC/IM）、商品期货与国债期货均具备完整 1m/5m 高频 K 线数据，可构造经隔夜缩放修正的 $\mathrm{rv}_t$：
  - 在 CTA 仓位管理中替代静态 ATR/GARCH 波动率归一化（$\text{pos}_t \propto \text{signal}_t / \hat{\sigma}_{t+1}$），显著提升黑天鹅与高波切换期间的回撤控制；
  - 对商品期货尤其需要注意夜盘与日盘集合竞价跳跃，建议按 Hansen-Lunde $\hat{c}$ 分品种动态滚动估计缩放因子（避免前视偏差，原文 $\hat{c}$ 在全样本估算，实盘须改为扩展窗口或滚动窗口估计）。
- **可用 500ms 五档快照近似替代 L3**：不需要逐笔委托；若追求更低噪声的 $\mathrm{rv}_t$，可直接使用 500ms 快照合成已实现核（RK）或双幂变差（BV）输入 LSTM $x_t$。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市/执行（`hft_maker`）
- **迁移评级**：`direct`（状态变量输入）。日内可将 5 分钟 RV 改为 5s/30s/1m 微观 RV 并用 SMC 在线数据退火更新参数，将预测 $\hat{\sigma}_{t+\Delta t}$ 直接作为 Avellaneda-Stoikov / GLFT 做市框架中的实时波动率状态变量，动态调整半价差（half-spread）与库存惩罚系数。

### 3.4 可直接落地的候选因子/信号表达式清单

1. **DeepRGARCH 条件波动率预测**（`KB_arxiv_2302_08002_01_DEEPRGARCH_VOL_FCST`）：完整 PyTorch/SMC 建模框架（见开源仓库 `VBayesLab/DeepRGARCH`），输出 $\hat{\sigma}_{t+1}^2$。
2. **Hansen-Lunde 隔夜缩放 5m 已实现方差**（`KB_arxiv_2302_08002_02_RV5_OVERNIGHT_SCALE`）：可执行公式 $\tilde{\sigma}_t^2 = \hat{c}_{t-1} \sum_j r_{t_j}^2$（实盘滚动估计 $\hat{c}_{t-1}$ 杜绝前视）。
3. **DeepRGARCH VaR/ES 尾部风险预算指标**（`KB_arxiv_2302_08002_03_TAIL_RISK_VAR_ES`）：基于 $\hat{\sigma}_{t+1}$ 输出 1%/5% 参数化 VaR/ES 及 AL JointLoss 校准监控。
4. **一日平值跨式期权定价偏离信号**（`KB_arxiv_2302_08002_04_ATM_STRADDLE_VOL_SIGNAL`）：基于模型预测波动率 $\hat{\sigma}_{t+1}$ 与市场隐含波动率（IV）之差构建买/卖跨式波动率套利信号并匹配 $\delta_{\text{straddle}} = 1 - 2\Phi(\frac{1}{2}\hat{\sigma}_{t+1})$。
