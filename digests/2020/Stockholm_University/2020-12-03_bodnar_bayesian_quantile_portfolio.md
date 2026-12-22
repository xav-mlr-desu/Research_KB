---
schema_version: '2.0'
doc_id: paper_bodnar_2020_bayesian_quantile_port
title: Bayesian Quantile-Based Portfolio Selection（基于贝叶斯分位数风险度量的投资组合选择）
source_type: academic_paper
institution: Stockholm_University
institution_type: academic
source_channel: arXiv:2012.01819v1 [q-fin.PM]
series: arXiv Preprint
authors:
- Taras Bodnar
- Mathias Lindholm
- Vilhelm Niklasson
- Erik Thorsén
report_date: '2020-12-03'
year: '2020'
publish_date: '2020-12-03'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
- multi_asset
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
economic_l1:
- volatility_higher_moments
- ml_composite_meta
economic_l2:
- skewness_kurtosis_jump
- multi_factor_combiner
input_freq: weekly
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
- convex_portfolio_opt
kb_status: tier1_verified
external_report_ids: []
source_url: https://arxiv.org/abs/2012.01819
digest_rel_path: digests/2020/Stockholm_University/2020-12-03_bodnar_bayesian_quantile_portfolio.md
abstract: 论文在无限可交换且多元中心球对称收益假设下，利用 Jeffreys 无信息先验与共轭先验导出未来组合收益的精确有限样本后验预测 t 分布，从而将 VaR、CVaR 及一般一致性风险度量完全表达为可观测历史数据的闭式凸函数。据此求解全局最小分位数风险组合（GMQ/GMVaR/GMCVaR）解析权重、存在性充要条件及均值-分位数双曲线有效前沿。蒙特卡洛模拟与 S&P 500 221 只股票周度实证（2010–2020）表明：在高维（k/n=0.7）情形下，Jeffreys 先验方法将样本外 VaR 违约率相对传统插件法降低 45%（α=0.95）至 55%（α=0.99），且组合存在率远高于传统方法。
---

# Bayesian Quantile-Based Portfolio Selection（基于贝叶斯分位数风险度量的投资组合选择）

## 1. 元数据与来源说明

- **原始标题**：*Bayesian Quantile-Based Portfolio Selection*
- **作者与机构**：Taras Bodnar、Mathias Lindholm、Vilhelm Niklasson、Erik Thorsén（Department of Mathematics, Stockholm University, SE-10691 Stockholm, Sweden）。
- **发表/上传日期**：2020-12-03（arXiv 印记 `arXiv:2012.01819v1 [q-fin.PM] 3 Dec 2020`；正文首页日期 December 4, 2020）。
- **来源链接**：[arXiv:2012.01819](https://arxiv.org/abs/2012.01819) / 原始 PDF：`raw_sources/github/track_a/CTA-Quant-Papers/60_Bayesian_Quantile_Portfolio_Bodnar2020.pdf`（31 页）。
- **校验口径**：通过 `pdftotext -layout` 完整提取 31 页并核对首页图像，精读 Theorems 2.1/3.1/4.1–4.3、全部模拟结果（Tables 1–2）与 S&P 500 实证结果（Table 3）。

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 后验预测分布（Theorem 2.1）

设 $k$ 维对数收益向量 $X_t$ 满足无限可交换与多元中心球对称（等价于给定 $(\mu, \Sigma)$ 后条件独立正态，但无条件具有非线性依赖与厚尾特征）。给定历史窗口 $x_{(t-1)} = (x_{t-n},\dots,x_{t-1})$ 及组合权重 $w$（$\mathbf{1}^\top w = 1$），未来组合收益的后验预测分布精确服从一元 $t$ 分布：

$$\hat{X}_{P,t} \sim t\!\left(d_{k,n},\ w^\top \bar{x}_{t-1},\ r_{k,n}\, w^\top S_{t-1} w\right) \quad \Longleftrightarrow \quad \hat{X}_{P,t} \overset{d}{=} w^\top \bar{x}_{t-1} + \tau \sqrt{r_{k,n}}\sqrt{w^\top S_{t-1} w},\quad \tau \sim t(d_{k,n})$$

两类先验对应的统一参数（式 2.4–2.8）：

1. **Jeffreys 无信息先验** $\pi_J(\mu,\Sigma) \propto |\Sigma|^{-(k+1)/2}$（要求 $n > k$）：

   $$d_{k,n,J} = n - k, \qquad r_{k,n,J} = \frac{n+1}{n(n-k)}, \qquad \bar{x}_{t-1,J} = \frac{1}{n}\sum_{i=t-n}^{t-1} x_i, \qquad S_{t-1,J} = \sum_{i=t-n}^{t-1}(x_i-\bar{x}_{t-1,J})(x_i-\bar{x}_{t-1,J})^\top$$

2. **共轭先验** $\mu|\Sigma \sim N_k(m_0, \Sigma/r_0),\ \Sigma \sim IW_k(d_0, S_0)$（要求 $n + d_0 - 2k > 0$）：

   $$d_{k,n,C} = n + d_0 - 2k, \qquad r_{k,n,C} = \frac{n+r_0+1}{(n+r_0)(n+d_0-2k)}, \qquad \bar{x}_{t-1,C} = \frac{n\bar{x}_{t-1,J}+r_0 m_0}{n+r_0}$$

   $$S_{t-1,C} = S_{t-1,J} + S_0 + nr_0 \frac{(m_0 - \bar{x}_{t-1,C})(m_0 - \bar{x}_{t-1,C})^\top}{n+r_0}$$

### 2.2 后验预测 VaR、CVaR 与一般一致性风险度量（Section 3）

在置信度 $\alpha \in (0.5, 1)$ 下，VaR 与 CVaR 统一写为关于 $w$ 的**严格凸函数**（Theorem 3.1）：

$$Q_{t-1}(w) = -w^\top \bar{x}_{t-1} + q_\alpha \sqrt{r_{k,n}}\sqrt{w^\top S_{t-1} w}$$

- **VaR 系数**：$q_\alpha = d_\alpha$，其中 $d_\alpha = -d_{1-\alpha}$ 为标准 $t(d_{k,n})$ 分布的 $\alpha$ 分位数。
- **CVaR 系数**：

  $$q_\alpha = k_\alpha = \frac{1}{1-\alpha}\frac{\Gamma\!\left(\frac{d_{k,n}+1}{2}\right)}{\Gamma\!\left(\frac{d_{k,n}}{2}\right)\sqrt{\pi d_{k,n}}}\frac{d_{k,n}}{d_{k,n}-1}\left(1+\frac{d_\alpha^2}{d_{k,n}}\right)^{-\frac{d_{k,n}-1}{2}}$$

- **推广至任意一致性风险度量**（式 3.5）：若 $\rho_{t-1}(\cdot)$ 满足相关性、平移不变性与正齐次性，则 $\rho_{t-1}(\hat{X}_{P,t}) = -w^\top \bar{x}_{t-1} + \rho_{t-1}(\tau)\sqrt{r_{k,n}}\sqrt{w^\top S_{t-1} w}$，优化结构完全等价于将 $q_\alpha$ 替换为 $\rho_{t-1}(\tau)$。

### 2.3 全局最小分位数组合（GMQ）存在条件与解析权重（Theorems 4.1–4.3）

定义：

$$w_{GMV,t-1} = \frac{S_{t-1}^{-1}\mathbf{1}}{\mathbf{1}^\top S_{t-1}^{-1}\mathbf{1}}, \quad R_{GMV,t-1} = \frac{\mathbf{1}^\top S_{t-1}^{-1}\bar{x}_{t-1}}{\mathbf{1}^\top S_{t-1}^{-1}\mathbf{1}}, \quad V_{GMV,t-1} = \frac{d_{k,n}r_{k,n}}{d_{k,n}-2}\frac{1}{\mathbf{1}^\top S_{t-1}^{-1}\mathbf{1}}$$

$$M_{t-1} = S_{t-1}^{-1} - \frac{S_{t-1}^{-1}\mathbf{1}\mathbf{1}^\top S_{t-1}^{-1}}{\mathbf{1}^\top S_{t-1}^{-1}\mathbf{1}}, \qquad s_{t-1} = \bar{x}_{t-1}^\top M_{t-1} \bar{x}_{t-1}$$

1. **存在性充要条件**（当 $d_{k,n} > 2$）：

   $$q_\alpha^2 > r_{k,n}^{-1} s_{t-1} \quad (\text{贝叶斯法，完全由可观测数据判定})$$

   对比传统插件法存在条件 $q_{P;\alpha}^2 > s$。当置信度 $\alpha$ 过低或维度比 $c = k/n$ 过高时，传统 GMVaR 极易不存在。

2. **GMQ 最优权重解析解**（Theorem 4.2）：

   $$w_{GMQ,t-1} = w_{GMV,t-1} + \frac{r_{k,n}^{-1}\sqrt{V_{GMV,t-1}}}{\sqrt{q_\alpha^2 - r_{k,n}^{-1}s_{t-1}}}\sqrt{\frac{d_{k,n}-2}{d_{k,n}}}\, M_{t-1}\bar{x}_{t-1}$$

   由于 $R_{GMQ,t-1} > R_{GMV,t-1}$，**最小方差组合（GMV）并不位于均值-VaR/CVaR 有效前沿上**。

3. **贝叶斯均值-分位数有效前沿**（Theorem 4.3，双曲线）：

   $$Q = q_\alpha \sqrt{\frac{(R - R_{GMV,t-1})^2}{r_{k,n}^{-1}s_{t-1}} + \frac{d_{k,n}-2}{d_{k,n}}V_{GMV,t-1}} - R$$

### 2.4 核心模拟与实证结果（Tables 1–3）

- **蒙特卡洛模拟**（10,000 次运行，$\mu_i \sim U(-0.003,0.005)$，相关系数 $\rho_{ij}=0.3$，共轭先验取经验贝叶斯 $d_0=r_0=n$）：
  - **存在率**：当 $\{n=200, k=140, \alpha=0.95\}$ 时，传统法有 **9,995/10,000** 次无解，而 Jeffreys 仅 **51** 次无解、共轭先验 2,694 次无解；$\{n=100, k=70, \alpha=0.95\}$ 时传统法 8,432 次无解，Jeffreys 仅 **16** 次无解。
  - **VaR 违约率**（理想值 $1-\alpha$）：当 $n=100, k=70, \alpha=0.99$ 时，Jeffreys 为 `0.1160`、共轭 `0.1909`、传统 `0.3300`（真实总体 `0.0110`）。
- **S&P 500 实证**（2010-01-01 至 2020-03-28，221 只成分股周度对数收益，每次随机抽取 $k$ 只构建 500 组投资组合并每周重平衡，共轭先验 $d_0=r_0=n$）：
  - **存在率**：贝叶斯组合在所有参数下 **100% 存在**；传统法在 $\{n=100,k=70,\alpha=0.95\}$ 下 500 组中有 **369 组**失效。
  - **样本外 VaR 相对违约率（Table 3 节选）**：

| $\alpha$ | $n$ | $k$ | Jeffreys | Conjugate | Conventional |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 0.95 | 100 | 10 | 0.0771 | 0.0828 | 0.0872 |
| 0.95 | 100 | 50 | 0.1617 | 0.2071 | 0.2698 |
| 0.95 | 100 | 70 | **0.2227** | 0.2900 | 0.4040 |
| 0.95 | 200 | 140 | **0.2294** | 0.2920 | 0.3966 |
| 0.99 | 100 | 50 | 0.0802 | 0.1137 | 0.1669 |
| 0.99 | 100 | 70 | **0.1283** | 0.1911 | 0.3057 |
| 0.99 | 200 | 140 | **0.1359** | 0.1948 | 0.3046 |

- **局限性**：当 $c = k/n$ 较高（如 $0.7$）时，尽管 Jeffreys 先验将违约率降低 45%–55%，仍大幅高于理论目标 $1-\alpha$（`0.2227` vs `0.05`）；此外理论推导假设无做空限制、忽略交易成本，且未处理 $k \ge n$ 情形（Jeffreys 要求 $n > k$）。原文指出股票池按 2020 年存续的 2010 年成分股筛选，未报告具体组合年化收益与夏普比。

---

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：
  - *直接适用*：对行业指数/风格因子/ETF 池（$k \ll n$，如 30 个申万一级行业、250 个交易日）可直接套用 Jeffreys 后验预测 VaR/CVaR 与 GMQ 闭式解；对于全市场个股（$k \ge n$），需采用**共轭先验**并配合收缩目标 $S_0$（如 Ledoit-Wolf 或因子协方差）以保证 $n+d_0-2k>0$。
  - *风控价值*：传统插件法会系统性高估均值-VaR 前沿并严重低估尾部风险（`k/n=0.7` 时 VaR 击穿率高达 30%–40%），将贝叶斯 $t$ 分布分位数替换正态 $z_\alpha$ 可直接改进组合风控阈值与仓位缩放器。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - *可直接用于分钟/日频 CTA*：**高度适配！** CTA 品种池通常 $k \in [10, 60]$，日频样本 $n \in [120, 500]$，满足 $n > k$ 且 $c=k/n$ 适中；无需 L3 数据，即可直接输出可解析求逆的 GMVaR/GMCVaR 权重及实时风险限额。
  - *可用 500ms 五档快照近似替代 L3*：无微观订单簿依赖。
  - *依赖逐笔委托无法直接复现*：无。
  - *注意*：原文 GMQ 权重允许空头且未设杠杆上限，实盘 CTA 中应追加波动率目标化或总名义杠杆约束。
- **高频做市/执行（`hft_maker`）**：
  - 可将多合约库存的短期收益风险（如 5–60 分钟）用 Jeffreys 后验预测 $t$ 分位数替代正态 VaR，防止小样本窗口下低估极端跳价风险。不涉及撮合微观结构。
- **可直接落地的候选因子/信号表达式清单**：
  1. `Jeffreys 后验预测 VaR`: $\text{VaR}_{\alpha,t-1} = -w^\top \bar{x}_{t-1} + d_\alpha \sqrt{\frac{n+1}{n(n-k)}\, w^\top S_{t-1,J} w}$
  2. `GMQ 解析权重`: $w_{GMQ,t-1} = w_{GMV,t-1} + \frac{r_{k,n}^{-1}\sqrt{V_{GMV,t-1}}}{\sqrt{q_\alpha^2 - r_{k,n}^{-1}s_{t-1}}}\sqrt{\frac{d_{k,n}-2}{d_{k,n}}}\, M_{t-1}\bar{x}_{t-1}$
  3. `GMQ 存在性指标`: $\Delta_{\text{exist}} = q_\alpha^2 - r_{k,n}^{-1} s_{t-1} > 0$
  4. `贝叶斯均值-分位数有效前沿`: $Q(R) = q_\alpha \sqrt{\frac{(R-R_{GMV,t-1})^2}{r_{k,n}^{-1}s_{t-1}} + \frac{d_{k,n}-2}{d_{k,n}}V_{GMV,t-1}} - R$
