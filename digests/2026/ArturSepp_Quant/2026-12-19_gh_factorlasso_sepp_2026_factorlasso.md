---
schema_version: '2.0'
doc_id: gh_factorlasso_sepp_2026
title: 'factorlasso: Sparse Multi-Output Regression with Cluster-Grouped Sign Constraints in Python'
source_type: academic_paper
institution: ArturSepp_Quant
institution_type: independent_research
source_channel: GitHub / Software Paper (submitted to JSS)
series: GitHub Technical Library v1.4.2
authors:
- Artur Sepp
- Mika Kastenholz
report_date: '2026-12-19'
year: '2026'
publish_date: '2026-12-19'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- equity
- credit_bond
- rates_bond
- futures_commodity
applicable_assets:
- multi_asset
- equity
- etf_lof
- credit_bond
- rates_bond
- futures_commodity
- futures_index
- futures_treasury
migration_matrix:
  cn_equity: native
  futures_commodity: native
  futures_index: native
  futures_treasury: native
  etf_lof: native
  convertible_bond: direct
  options: adapt_needed
research_domain: portfolio_risk
strategy_tracks:
- cs_multifactor
- allweather_risk_parity
- fixed_income_plus
- graph_network_spillover
economic_l1:
- ml_composite_meta
economic_l2:
- multi_factor_combiner
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- rates_macro_indicators
reproducibility: ready_formula
methodology:
- convex_portfolio_opt
- statistical_econometric
- closed_form_formula
kb_status: tier1_verified
external_report_ids:
- JSS-submitted-2026
- SSRN:6785958
source_url: https://github.com/ArturSepp/factorlasso
digest_rel_path: digests/2026/ArturSepp_Quant/2026-12-19_gh_factorlasso_sepp_2026_factorlasso.md
abstract: factorlasso (v1.4.2) 是 Artur Sepp 与 Mika Kastenholz 开源的纯 Python/CVXPY 稀疏多输出因子模型估计与风险协方差装配库，专门解决金融短样本、因子高度共线性及未知资产聚类结构下的载荷估计失稳问题。核心方法涵盖：（1）逐元素符号约束与门控聚类池化符号筛选（auto_sign_constraints，支持单因子/多因子 WLS + 日期聚类 HC1 与 |t|<0.75 噪音门控）；（2）先验中心化正则化（惩罚 ‖β - β₀‖ 而非 ‖β‖）；（3）两类聚类组惩罚几何（HCGL 行 L_{2,1} 与 FCGL 聚类×因子块 L_{2,1}）及稀疏组 LASSO 混合；（4）Cooperative LASSO 软符号一致性（正负分裂）与 UniLasso 两阶段非负组合；（5）Gerber 统计量 EWMA 递归推广用于稳健聚类；（6）基于 Schott 球形检验与 Marchenko-Pastur 边缘的残差对角性正则选择（LassoModelDiagonalityCV）及 Σ_y = B Σ_F B' + w D 协方差装配。
---

# factorlasso: Sparse Multi-Output Regression with Cluster-Grouped Sign Constraints in Python

## 1. 元数据与来源说明

- **项目/论文标题**：*factorlasso: Sparse Multi-Output Regression with Cluster-Grouped Sign Constraints in Python*（配套方法论文：*Gated Cluster-Pooled Sign Constraints for Multi-Output Sparse Regression*）
- **作者**：Artur Sepp（ORCID: `0000-0002-7038-1748`）, Mika Kastenholz
- **机构归属**：`ArturSepp_Quant`（`independent_research`）
- **版本与日期**：v1.4.2，发布日期 **2026-12-19**（首次提交 2026-03-22，MIT 协议）
- **来源链接**：
  - GitHub 仓库：<https://github.com/ArturSepp/factorlasso>
  - 相关已发表/工作论文：
    - Sepp, Ossa & Kastenholz (2026), *JPM* 52(4): 86–120（ROSAA 风险模型底层）
    - Sepp, Hansen & Kastenholz (2026), *SSRN 6785958*（MATF 资本市场假设底层）
- **核验方式**：直接源码审阅——通读 `README.md`, `CITATION.cff`, `CHANGELOG.md`, `src/factorlasso/linear_model/README.md`, `src/factorlasso/priors/README.md` 及核心实现 `.py` 文件（`_solvers/lasso.py`, `_solvers/group_lasso.py`, `_solvers/cooperative.py`, `_solvers/unilasso.py`, `priors/_signs.py`, `priors/_conditional_signs.py`, `cluster/_dependence.py`, `diagnostics/_residuals.py`, `model_selection/_diagonality.py`, `covariance/_factor_covar.py`）。*说明：本来源为方法与软件仓库，无独立历史实盘夏普数字报告，严格标注“未报告”，仅记录已验证数学公式与算法参数。*

## 2. 核心逻辑、精确公式与实现口径

### 2.1 多输出稀疏因子模型与 8 种估计模式（`linear_model/_solvers/`）

针对 $N$ 个资产在 $M$ 个公共因子上的载荷矩阵 $\beta \in \mathbb{R}^{N\times M}$（$Y = X\beta^\top + \varepsilon$），所有凸优化问题通过 CVXPY（默认 `CLARABEL` 求解器）显式建模。观测权重 $W$ 支持均匀权重或按原日历网格衰减的 EWMA 权重 $w_t \propto (1 - 2/(\mathrm{span}+1))^{T-t}$（缺失行不压缩时间间距）。

1. **LASSO（先验中心化 + 逐元素符号约束，`_solvers/lasso.py`）**：
   $$\min_{\beta} \frac{1}{T}\|W \odot (X\beta^\top - Y)\|_F^2 + \lambda \sum_{i,j} \omega_{ij} |\beta_{ij} - \beta_{0,ij}|$$
   受限于 `factors_beta_loading_signs` $\in \{+1, -1, 0, \mathrm{NaN}\}^{N\times M}$（非负、非正、强制零、自由）与可选上下界约束。`penalty_weights` $\omega_{ij}$ 支持 Zou (2006) 自适应权重。
2. **HCGL / FCGL 稀疏组 LASSO（`_solvers/group_lasso.py`）**：
   - **HCGL（`block_mode="row"`，按资产行聚合）**：
     $$\min_{\beta} \mathcal{L}_{\mathrm{fit}}(\beta) + (1-\alpha)\lambda \sum_g w_g \sum_{i \in g} r_i \|\beta_{i,:} - \beta_{0,i,:}\|_2 + \alpha\lambda \|\beta - \beta_0\|_1$$
   - **FCGL（`block_mode="cluster_factor"`，按“聚类 × 因子”块耦合）**：
     $$\min_{\beta} \mathcal{L}_{\mathrm{fit}}(\beta) + (1-\alpha)\lambda \sum_g w_g \sum_{j=1}^M c_{g,j} \|\beta_{g,j} - \beta_{0,g,j}\|_2 + \alpha\lambda \|\beta - \beta_0\|_1$$
   - **组权重约定**：默认 `"normalized"` 为 $w_g = \sqrt{|g|/G}$；经典 `"yuan_lin"` 为 $w_g = \sqrt{|g|}$。两者仅差常数因子 $\sqrt{G}$。$\alpha \in [0, 1]$（`l1_weight`，典型值 `[0.05, 0.20]`）控制组内元素稀疏度。
3. **Cooperative Group LASSO（软符号一致性，`_solvers/cooperative.py`）**：
   采用正负部凸分裂 $\beta - \beta_0 = P - N\ (P, N \ge 0)$，按 Chiquet et al. (2012) 在“聚类 × 因子”块上分别惩罚正部和负部的 $L_2$ 范数：
   $$\min_{P,N \ge 0} \mathcal{L}_{\mathrm{fit}}(\beta_0 + P - N) + (1-\alpha)\lambda \sum_g w_g \sum_{j=1}^M c_{g,j} \left(\|P_{g,j}\|_2 + \|N_{g,j}\|_2\right) + \alpha\lambda \sum (P+N)$$
   块内同号时仅支付 $\|\beta_{g,j}\|_2$，异号混合时惩罚严格更大，从而**柔性鼓励符号一致**但允许强数据推翻。
4. **UniLasso（无聚类两阶段，`_solvers/unilasso.py`）**：
   遵循 Chatterjee, Hastie & Tibshirani (2025)：Stage 1 计算单变量斜率 $\hat{\beta}_j^{\mathrm{uni}} = (x_j^\top y)/(x_j^\top x_j)$ 并构造留一法（LOO）预验证拟合 $\hat{\eta}_{\cdot,j}$；Stage 2 求解：
   $$\min_{\theta \ge 0} \frac{1}{T_k}\|y_k - \hat{\eta}_k \theta\|_2^2 + \lambda\|\theta\|_1, \qquad \hat{\beta}_j = \hat{\theta}_j \hat{\beta}_j^{\mathrm{uni}}$$
5. **RIDGE**：无约束零中心 $\lambda\|\beta\|_F^2$ 稠密基线。

### 2.2 门控聚类池化符号筛选（`priors/_signs.py` & `_conditional_signs.py`）

- 设 `auto_sign_constraints=True`，在 Solver 消费的同源 EWMA 去均值数组上按聚类池化计算加权斜率 $\hat{\beta}$ 与统计量 $t = \hat{\beta} / \mathrm{SE}$：
  - **单因子模式（默认 `'single_factor_sign_guided'`）**：池化单变量 WLS；
  - **多因子模式（`'multi_factor_sign_guided'`）**：联合观测单元 WLS + 按日期单向聚类三明治方差（Date-score HC1，保留截面同期相关性，有效样本数按 Kish 有效日期计算）。
- **噪音地板门控（默认 `auto_sign_threshold_t = 0.75`）**：若 $|t| < 0.75$ 则强制置零（**注**：代码注释明确声明这是受 SIS 启发的正则筛选门槛，**并非**显著性检验）。
- **自适应权重**：`auto_sign_adaptive_weights=True` 时基于单因子斜率幅值生成 Zou (2006) $L_1$ / Wang & Leng (2008) 组权重。
- **经验先验**：`apply_ols_prior=True` 默认选取最高加权单变量 $R^2$ 因子作为先验中心 $\beta_0$。

### 2.3 稳健聚类相关性：EWMA 推广 Gerber 统计量（`cluster/_dependence.py`）

聚类仅允许**带符号**相关性度量（因聚类将 feeding 符号池化），支持 `PEARSON`, `SPEARMAN` 与 **Gerber 统计量**（Gerber et al. 2022，默认阈值 $c = 0.5\sigma$）。代码给出 Gerber 的精确 $O(1)$ 递推 EWMA 形式（$\lambda = 1 - 2/(\mathrm{span}+1)$）：

$$N_t = \lambda N_{t-1} + (1-\lambda) s_{i,t} s_{j,t}, \qquad D_t = \lambda D_{t-1} + (1-\lambda) \mathbb{I}[\text{not both-noise}]_t, \qquad g_t = \frac{N_t}{D_t}$$

距离变换支持 `ONE_MINUS_RHO`, `CHORD`, `ARCCOS`，配合 Ward 层次聚类切分（可选 `REMOVE_PC1` 移除第一主成分诊断共模干扰）。

### 2.4 残差对角性检验与协方差装配（`diagnostics/_residuals.py` & `model_selection/_diagonality.py` & `covariance/_factor_covar.py`）

- **Schott 球形检验统计量**：对 $p$ 个残差序列样本相关阵 $R$（拟合 $k$ 个载荷后自由度 $\nu = n - k - 1$）：
  $$S = \nu \sum_{i<j} r_{ij}^2 \sim \chi^2_{p(p-1)/2}, \qquad \lambda_{\mathrm{MP}} = \left(1 + \sqrt{p/\nu}\right)^2$$
- **对角性正则选择规则（`LassoModelDiagonalityCV`）**：不同于最大化 $R^2$，选取**通过检验的最稀疏惩罚**：
  $$\lambda^\star = \max \left\{ \lambda : \overline{S}_{\mathrm{fold}}(\lambda) \le \chi^2_{p(p-1)/2, 1-\alpha} \right\}$$
  若全网格均未通过，则 `missing_factors_` 提取超过 MP 边缘的特征向量，提示遗漏公共因子。
- **因子协方差装配**：$\Sigma_y = B \Sigma_F B^\top + w D$；支持 `ORTHOGONAL`（纯对角）、`EMPIRICAL`（$D = S[(1-\rho)I + \rho R]S$）、`SHRINKAGE`（默认 `residual_shrinkage=0.5` 向对角收缩）、`EXPOSURE_CLUSTER` 与 `RESIDUAL_CLUSTER`。

### 2.5 实证指标说明

本来源为 Python 开源方法库（含 40 个合成/离线示例脚本），仓库内未提供真实市场回测的 Sharpe / IC / 年化收益表格（**未报告**；论文正稿据 `README.md` 与 `CITATION.cff` 说明仍为本地/私下维护的 JSS 投稿稿）。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)

- **可用性（`native`）**：**原生可直接接入！** A 股风险模型（如 Barra 风格归因 / 行业轮动暴露估计 / 基金持仓风格穿透净值回归 RBSA）正处于 `factorlasso` 的最佳痛点区间（因子高度共线性 + 样本短 + 未知聚类）。
  - 用 **HCGL/FCGL + `auto_sign_constraints=True`** 对公募基金/私募产品净值做多因子暴露回归，可直接防止同业共线风格（如成长 vs 创业板 / 价值 vs 红利）出现荒谬的“一多一空”对冲假载荷；
  - 用 **`LassoModelDiagonalityCV`** 检验剥离已知风格因子后的残差是否真为特质收益，或定位遗漏的风格/赛道因子（`missing_factor_components`）。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)

- **可直接用于分钟/日频 CTA**：**原生适用（`native`）**！
  - 可将全市场 50+ 商品期货收益对宏观因子（美元/美债/原油/铜/国内 PMI 替代代理）做 **FCGL 稀疏归因 + Cooperative LASSO**，替代脆弱的 OLS，构建稳定可解释的跨品种风险预算协方差阵 $\Sigma_y = B \Sigma_F B^\top + w D$（推荐 `residual_type="shrinkage", residual_shrinkage=0.5`）；
  - **EWMA Gerber 统计量**（`c = 0.5σ`）对商品期货的极端跳空脉冲与小幅震荡噪音天然免疫，非常适合做日频跨品种动态聚类与配对篮子筛选！
- **可用 500ms 五档快照近似替代 L3**：不需要 L3。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市/执行 (`hft_maker`)

- **算法映射**：高频场景下 CVXPY 求解速度较慢，不适于盘中逐笔求解，但可在**盘后/跨日**用 `factorlasso` 估计多品种关联 Beta 矩阵与残差相关结构（特别是 `EMPIRICAL` 混合残差协方差），为次日盘中做市库存跨品种对冲（Beta-neutral inventory hedging）提供稳定无共线性爆炸的对冲比例。

### 3.4 可直接落地的候选因子/信号表达式清单

1. **EWMA Gerber 稳健共动矩阵**：`N_t = lam * N_{t-1} + (1-lam) * s_{i,t}*s_{j,t}; D_t = lam * D_{t-1} + (1-lam) * I(not both noise); g_t = N_t / D_t`，阈值 `c = 0.5 * sigma`（`cluster/_dependence.py`）
2. **FCGL 聚类×因子块稀疏回归**：`min ||W*(X*B^T - Y)||_F^2/T + (1-alpha)*lam*sum_g sqrt(|g|/G)*sum_j ||B_{g,j} - B0_{g,j}||_2 + alpha*lam*||B - B0||_1`（`_solvers/group_lasso.py`）
3. **Schott-MP 残差对角性选参规则**：`S = (n-k-1) * sum_{i<j} r_ij^2; lambda* = max {lambda : mean_fold(S) <= chi2_crit}`（`model_selection/_diagonality.py`）
4. **门控聚类池化符号筛选**：`sign = sign(beta_wls) * I(|t_hc1_date| >= 0.75)`（`priors/_signs.py` & `_conditional_signs.py`）
