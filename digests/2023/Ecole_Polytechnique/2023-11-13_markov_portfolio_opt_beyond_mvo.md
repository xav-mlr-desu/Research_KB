---
schema_version: '2.0'
doc_id: paper_markov_2023_beyond_mvo
title: Portfolio Optimization Rules beyond the Mean-Variance Approach
source_type: academic_paper
institution: Ecole_Polytechnique
institution_type: academic
source_channel: CTA-Quant-Papers
series: arXiv:2305.08530v2 [q-fin.PM]
authors:
- Maxime Markov
- Vladimir Markov
report_date: '2023-11-13'
year: '2023'
publish_date: '2023-11-13'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- equity
applicable_assets:
- equity
- etf_lof
- futures_commodity
- futures_index
- futures_treasury
- multi_asset
migration_matrix:
  cn_equity: direct
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: adapt_needed
research_domain: portfolio_risk
strategy_tracks:
- allweather_risk_parity
- cs_multifactor
- index_enhancement
economic_l1:
- volatility_higher_moments
- ml_composite_meta
economic_l2:
- skewness_kurtosis_jump
- multi_factor_combiner
input_freq: daily
holding_horizon: multi_horizon
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- convex_portfolio_opt
- statistical_econometric
- graph_network
kb_status: tier1_verified
external_report_ids: []
source_url: https://arxiv.org/abs/2305.08530
digest_rel_path: digests/2023/Ecole_Polytechnique/2023-11-13_markov_portfolio_opt_beyond_mvo.md
abstract: 超越高斯假设下的经典均值-方差（MVO）框架，系统推导出五类解析与凸优化资产配置规则：（1）对 38 个全球股指（含上证综指 SHCOMP 与沪深 300 SHSZ300，2002–2022）拟合非对称拉普拉斯分布（ALD），提取跨周期标度律（μ_T~T^0.78, σ_T~T^0.46）及 μ/σ 对 κ-1 的线性关系（R²=0.85–0.92）；（2）在 CARA 效用下导出单/多资产 ALD 最优配置，揭示小信噪比偏度扣除项与高信噪比权重饱和上界；（3）对期望收益不确定性 μ~N(μ0, Σ0) 做贝叶斯边缘化，自然导出无超参协方差收缩；（4）提出最坏情形凸优化 Minimax（MM）组合，通过 ||w||_∞ 惩罚在等权与最小方差间平滑插值，构成风险平价（RP）的凸替代方案；（5）用 GSPME 施加条件独立图块约束稀疏精度矩阵，并在长期对数正态 CRRA 效用下解析漂移分散度与波动拖累权衡。
---

# Portfolio Optimization Rules beyond the Mean-Variance Approach

## 1. 元数据与来源说明

| 字段 | 核实值 |
|---|---|
| 原文标题 | Portfolio Optimization Rules beyond the Mean-Variance Approach |
| 作者 | Maxime Markov\*、Vladimir Markov |
| 机构 | `Ecole_Polytechnique`（\*通讯作者邮箱 `markov@theory.polytechnique.fr`，PDF 首页未印制具体院系全称，依邮箱域名推断归类） |
| 报告日期 | `2023-11-13`（`arXiv:2305.08530v2 [q-fin.PM] 13 Nov 2023`；封面正文印制 `November 14, 2023`） |
| 文档来源 | `raw_sources/github/track_a/CTA-Quant-Papers/93_Portfolio_Optimization_Beyond_MeanVar_Markov2023.pdf`（25 页） |
| 校验方式 | 全文 `pdftotext` 提取 + 首页（p.1）、ALD 关键推导（p.7–8）及 Appendix D 回归图（p.25）视觉核验 |

## 2. 核心逻辑、精确公式与实现口径

### 2.1 实证分布与标度律：ALD 拟合 38 个全球股指（2002–2022）

使用 PyMC3 MCMC 对 38 个股指（含美国、欧洲、亚太、日本、BRIC 及 S&P 500 11 个 GICS 一级行业）日/周/月收益率拟合非对称拉普拉斯分布 $\mathrm{ALD}(\mu, \sigma, \kappa)$（Eq. 3，p.3）：
$$p(x, \mu, \sigma, \kappa) = \frac{\sqrt{2}}{\sigma}\frac{\kappa}{1+\kappa^2}\exp\left(-\sqrt{2}\frac{(x-\mu)s}{\sigma}s_\kappa\right)$$
其中 $s = \mathrm{sgn}(x-\mu)$（原文记为 $s=\mathrm{sgn}(x-\theta)$），$\kappa=1$ 为对称，$\kappa>1$ 表示左偏（负收益厚尾）。

**核心实证标度律与回归（p.4–5、Appendix D p.25）**：
- 时间标度律（$T$ 为交易日数）：
  $$\mu_T \sim T^{0.78}, \quad \sigma_T \sim T^{0.46}$$
- 位置-尺度比 $\mu/\sigma$ 与偏度 $(\kappa - 1)$ 的跨品种线性关系（以 Appendix D 图 3 图例精确值为准；正文 p.4 取了四舍五入值）：
  - 日频：$\mu/\sigma = 2.78(\kappa - 1) + 0.05$，$R^2 = 0.87$
  - 周频：$\mu/\sigma = 2.86(\kappa - 1) + 0.10$，$R^2 = 0.92$
  - 月频：$\mu/\sigma = 2.75(\kappa - 1) + 0.27$，$R^2 = 0.85$
- 中国市场指数样本参数（Table 1，p.5，单位 %）：
  - **SHCOMP（上证综指）**：日 $\mu=0.08, \sigma=0.73, \kappa=1.03$；周 $0.15, 1.67, 1.01$；月 $0.31, 3.48, 0.98$；
  - **SHSZ300（沪深 300）**：日 $0.11, 0.81, 1.03$；周 $0.40, 1.85, 1.04$；月 $0.57, 3.77, 0.98$；
  - 对比 **SPX**：日 $0.10, 0.57, 1.04$；周 $0.41, 1.19, 1.08$；月 $1.48, 2.17, 1.13$（美股月频左偏显著高于 A 股）。

### 2.2 CARA 效用下的单/多资产 ALD 最优配置（Section 4–5）

利用特征函数 $\phi(t;\mu,\sigma,\mu_a) = \frac{\exp(i\mu t)}{1 + \frac{\sigma^2 t^2}{2} - i\mu_a t}$（其中 $\mu_a = \frac{\sigma}{\sqrt{2}}(\frac{1}{\kappa}-\kappa)$），令 $t=ia$ 得到单资产无风险利率 $r_0=0$ 时的最优权重解析解（Eq. 12–14，p.7）：
$$w_{\text{ALD}}^* = \arg\max_w \left[w\mu + \frac{1}{a}\log\left(1 - \frac{a^2}{2}w^2\sigma^2 + a w \mu_a\right)\right], \quad \text{s.t. } \frac{a^2 w^2 \sigma^2}{2} - a w \mu_a < 1$$
精确正解为：
$$w_{\text{ALD}}^* = \frac{\sqrt{2(\kappa^2+1)^2\mu^2 + 4\kappa^2\sigma^2} - \sqrt{2}(\kappa^2-1)\mu - 2\kappa\sigma}{2a\kappa\mu\sigma}$$
两个关键渐近极限：
1. **小信噪比极限（$\mu/\sigma \to 0, \kappa \to 1$，Eq. 16）**：
   $$w_{\text{ALD}}^* \approx -\frac{\sqrt{2}(\kappa - 1)}{a\sigma} + \frac{\mu}{a\sigma^2}$$
   **纯多头入场门槛**：只有当 $\mu > \sqrt{2}(\kappa-1)\sigma$ 时才配置风险资产（对 SPX 月频 $\kappa_M=1.13$，要求 $\mu_M > 0.18\sigma_M$）。取 SPX 日频参数，偏度项 $-\frac{\kappa^2-1}{\sqrt{2}\kappa} = -0.06$，与 Markowitz 项 $0.17$ 同量级不可忽略！
2. **高信噪比饱和极限（$\mu/\sigma \to \infty$，Eq. 18）**：
   $$w_{\text{ALD}}^* = \frac{\sqrt{2}}{a\sigma\kappa} + O\!\left(\frac{1}{\mu}\right)$$
   权重不再随信号强度线性无限放大，而是被厚尾风险自然封顶。

**多资产对称 ALD（$\mu_a = 0$，Eq. 36–37，p.10）**：
$$w^* = g_{\text{LD}}(q) \cdot \frac{1}{a}\Sigma^{-1}\mu, \quad g_{\text{LD}}(q) = 1 - \frac{a^2}{2}d, \quad d = \frac{2(1 + q - \sqrt{1+2q})}{a^2 q}, \quad q = \mu^\top \Sigma^{-1}\mu$$
多资产情形等价于对标准 Markowitz 权重施加一个随组合信噪比 $q$ 单调递减的全局降杠杆缩放系数 $g_{\text{LD}}(q)$。

### 2.3 期望收益不确定性边缘化与无超参收缩（Section 4.3 & 5）

假设真实预期收益 $\mu \sim \mathcal{N}(\mu_0, \Sigma_0)$（$\Sigma_0$ 为预测误差方差对角阵），对其积分边缘化后：
- **高斯情形（Eq. 40，p.11）**：
  $$w^* = \frac{1}{a}(\Sigma + \Sigma_0)^{-1}\mu_0$$
  预测误差方差 $\Sigma_0$ 天然充当 Ledoit-Wolf 式正则化（收缩项），无需人为估计收缩常数！
- **多资产对称 ALD 情形（Eq. 44，p.12）**：
  $$w^* = \frac{(1 - \frac{a^2}{2}d)\mu_0}{a\left(\Sigma + (1 - \frac{a^2}{2}d)\Sigma_0\right)}, \quad d = w^\top \Sigma w$$

### 2.4 最坏情形凸优化：Minimax (MM) 组合（Section 6）

对带杠杆或防爆仓场景，求解 $\max_w \min_{\mu \in \mathcal{D}} \mathbb{E}[U]$。当 $\mu = \mu_0 + Y$（$Y_i \sim \mathcal{N}(0,\sigma_{i0})$ 独立），最坏预期收益下界为 $\mu_0^\top w + \min Y \cdot \max_i w_i$（等方差大 $N$ 时 $\langle Y_{\min}\rangle \approx -\tilde{\sigma}_0\sqrt{2\log N}$）。当忽略 $\mu_0^\top w$ 项时，高斯返回下退化为极其简洁的**凸优化 Minimax 组合（Eq. 52，p.14）**：
$$w^* = \arg\min_w \left[\max_i w_i + \frac{b}{2} w^\top \Sigma w\right], \quad \text{s.t. } \sum_{i=1}^N w_i = 1,\; w_i \ge 0,\; b > 0$$
- **核心优势**：非凸的风险平价（RP）需要 SQP 等非线性求解器且无法融入预期收益；MM 组合目标函数是**严格凸问题**（引入辅助标量 $r \ge w_i$ 即成标准 QP），可用 `CVXPY` 瞬间求全局唯一最优解，并可通过 $\ell_\infty$ 惩罚系数 $b$（推荐启发式定标：令权重熵 $S_{b^*} = \frac{1}{2}(S_{\text{eq}} + S_{\text{mv}})$，Eq. 53）在等权 $1/N$ 与全局最小方差 GMVP 之间平滑插值。

### 2.5 图结构稀疏精度矩阵（GSPME）与长期 CRRA 效用（Section 7–8）

1. **条件独立图约束与波动-相关分离（p.15–17，Appendix C p.23–24）**：
   先依据行业/资产类别构造邻接矩阵 $A$（如 XOM/CVX 能源块与 PFE/MRK 医药块），采用 `GraphSPME`（Le & Zhong 2021 + Touloumis 2015 Stein 收缩）直接估计稀疏正半定精度矩阵 $\Theta_{\text{model}}$，再求逆得去伪相关后的协方差 $\Sigma_{\text{model}} = \Theta_{\text{model}}^{-1}$；同时推荐波动-相关分离 $\Sigma = \Lambda R \Lambda$（可用期权 IV 填充对角阵 $\Lambda$）。
   - 2022 年 4 股示例（Appendix C）：原始跨行业相关性为 `0.19–0.23`，偏相关性已降至 `-0.03~0.09`，GSPME 施加块约束后跨行业相关与偏相关精准归零。
2. **长期对数正态 CRRA 效用（Section 8，p.17–19）**：
   假设股票遵循带随机漂移 $\mu_i \sim \mathcal{N}(\mu_d, \sigma_d^2)$ 的 GBM，长期收益呈对数正态分布 $\mu_m = \mu_d T - \frac{1}{2}\sigma^2 T,\; \sigma_m^2 = \sigma^2 T + \sigma_d^2 T^2$：
   - 风险中性 ($\gamma=0$) 最大化均值 $\exp(\mu_d T + \frac{1}{2}\sigma_d^2 T^2)$：**最大化漂移分散度 $\sigma_d$（押注长尾大赢家复利）**；
   - 对数效用 ($\gamma=1$，凯利准则) 最大化中位数 $\exp(\mu_d T - \frac{1}{2}\sigma^2 T)$：**最小化波动率拖累 $\sigma^2 T$**。
   - 计入参数不确定性（$\mu \sim \mathcal{N}(\mu_0, \sigma_0^2),\; \sigma^2 \sim \Gamma(\alpha/2, 2s^2/\alpha)$）时，$g=1-\gamma$（Eq. 66）：
     $$\max \; \mu_0 + \frac{g}{2}\sigma_0^2 - \frac{\alpha}{2g}\log\left(1 - \frac{g^2 s^2}{\alpha}\right)$$

*(局限性提示：全文是极高质量的理论推导与分布拟合论文，未报告任何样本外投资组合回测夏普率、换手率、最大回撤或交易成本指标。)*

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频（`Ashare_LFT`）
- **迁移评级**：`direct`（全面直接可用）。
  - **Minimax 组合（Eq. 52）**：可直接替换传统 RP/GMVP 作为 `CVXPY` 凸优化器，结合熵定标（$S_{b^*} = \frac{1}{2}(S_{\text{eq}}+S_{\text{mv}})$）与行业中性/单票上限约束构建稳健底仓；
  - **GSPME 稀疏精度矩阵**：利用申万一级/二级行业划分邻接矩阵 $A$，消除 A 股大截面（$N \gg T$）的伪相关与奇异求逆病态性；
  - **边缘化收缩（Eq. 40）**：多因子 IC/IR 预测得分若带有横截面或时序预测方差 $\Sigma_0$，直接叠加到 $\Sigma$ 上即可获得有贝叶斯依据的权重缩减。

### 3.2 商品期货 / 股指期货 / 国债期货（`Futures`）
- **可直接用于分钟/日频 CTA**：**是（Direct）**。
  - **ALD 饱和仓位规则（Eq. 14 / Eq. 18 / Eq. 36）**：期货带高杠杆且收益普遍厚尾左/右偏，高信噪比 CTA 信号（如突破/基差极端偏离）套用线性 Markowitz/凯利仓位容易在黑天鹅尾部爆仓；使用 $g_{\text{LD}}(q)$ 或 $w_{\text{ALD}}^* \le \frac{\sqrt{2}}{a\sigma\kappa}$ 可自动实现**信号饱和封顶**与偏度风险扣减；
  - **GSPME 板块分块**：将股指（IF/IH/IC/IM）、国债（TS/TF/T/TL）、黑色、有色、能化、农产品设为独立/半独立图块，配合 $\Sigma = \Lambda R \Lambda$（$\Lambda$ 取期权 IV 或前文 DeepRGARCH 波动率预测），显著提升多品种 CTA 资金配置稳定性；
  - **Minimax 凸优化**：直接作为商品期货多策略资金分配的凸风险平价替代方案。
- **可用 500ms 五档快照近似替代 L3**：不适用（本框架作用于组合优化与仓位缩放层）。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市/执行（`hft_maker`）
- **迁移评级**：`adapt_needed`。日内极端信号（如短期订单流强失衡 OFI）的收益率同样具尖峰厚尾特征，可将单资产 ALD 饱和权重规则（Eq. 18）映射为单品种最大方向性净持仓（skew/inventory cap）的闭式封顶公式，避免强噪声信号导致过度持仓暴露于跳跃风险。

### 3.4 可直接落地的候选因子/信号表达式清单

1. **ALD 偏度修正与高信噪比饱和最优仓位**（`KB_paper_markov_2023_beyond_mvo_01_ALD_CARA_WEIGHT`）：单资产 Eq. 14 与多资产 $g_{\text{LD}}(q)$（Eq. 36–37）。
2. **预期收益不确定性边缘化收缩权重**（`KB_paper_markov_2023_beyond_mvo_02_MARGINAL_MU_SHRINK`）：$w^* = a^{-1}(\Sigma + \Sigma_0)^{-1}\mu_0$（Eq. 40）及 ALD 版（Eq. 44）。
3. **凸优化 Minimax (MM) 风险平价替代组合**（`KB_paper_markov_2023_beyond_mvo_03_MINIMAX_CONVEX_RP`）：$\min_w [\max_i w_i + \frac{b}{2} w^\top\Sigma w]$ + 熵定标规则（Eq. 52–53）。
4. **GSPME 条件独立块稀疏精度矩阵与波动-相关分离**（`KB_paper_markov_2023_beyond_mvo_04_GSPME_PRECISION_BLOCK`）：基于邻接阵 $A$ 估计 $\Theta_{\text{model}}$ 与 $\Sigma = \Lambda R \Lambda$（Eq. 56）。
5. **长期对数正态 CRRA 效用配置规则**（`KB_paper_markov_2023_beyond_mvo_05_CRRA_LOGNORM_DRIFT`）：参数不确定性边缘化后目标函数（Eq. 66）。
