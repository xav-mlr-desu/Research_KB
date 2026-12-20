---
schema_version: '2.0'
doc_id: paper_ahmadi_2017_evar_portfolio
title: Portfolio Optimization with Entropic Value-at-Risk
source_type: academic_paper
institution: Amirkabir_University_of_Technology
institution_type: academic
source_channel: Academic Manuscript (PDF)
series: Working Paper
authors:
- Amir Ahmadi-Javid
- Malihe Fallah-Tafti
report_date: '2017-08-18'
year: '2017'
publish_date: '2017-08-18'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- futures_commodity
- futures_index
- futures_treasury
- multi_asset
- fx_crypto
migration_matrix:
  cn_equity: direct
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: direct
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
- realized_vol_idiosyncratic
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- convex_portfolio_opt
- closed_form_formula
kb_status: tier1_verified
external_report_ids: []
source_url: ''
digest_rel_path: digests/2017/Amirkabir_University_of_Technology/2017-08-18_ahmadi_javid_evar_portfolio_opt.md
abstract: 论文将熵在险价值（EVaR，满足一致性且在连续分布等宽广子域上严格单调、全域强单调的 VaR/CVaR 上界）引入大规模样本驱动组合优化，利用 Log-Sum-Exp 透视变换构建出变量数与约束数完全独立于样本量 $N$ 的可微凸规划，并设计含闭式梯度与 Hessian 的原始-对偶内点算法 EVaR-PD。对比显示 EVaR-PD 在 $n=50, N=50000$ 上较 GAMS 通用求解器快 19 倍以上；当 $n=100, N=750000$ 时耗时 417 秒（CVaR-DLP 内存溢出 OM，CVaR-IIP 耗时 486 秒）。在 20 只 S&P 500 成分股（1984–2015 月度收益，$N=15478$）实证中，EVaR 组合与 CVaR 组合的 $L_1$ 权重距离达 0.20–0.53，EVaR 在多数置信水平下实现更高的期望收益。
---

# 基于熵在险价值（EVaR）的大规模可微凸组合优化

## 1. 元数据与来源说明

| 字段 | 核验内容 |
| :--- | :--- |
| 论文标题 | Portfolio Optimization with Entropic Value-at-Risk |
| 作者 | Amir Ahmadi-Javid, Malihe Fallah-Tafti |
| 机构 | Department of Industrial Engineering, Amirkabir University of Technology, Tehran, Iran |
| 标识符 | 手稿无印刷 arXiv 号 / 期刊卷期；PDF 元数据 `CreationDate: 2017-08-18`（参考文献已引用 2017 年发表文献及标为 `to appear` 的 Delbaen 2018） |
| 核验日期 | 2017-08-18（以 PDF 创建日期为准，并在本文明确标注无封面发表日期） |
| 原文链接 | 无（本地工作稿 PDF 未印刷 URL / DOI） |
| 本地源文件 | `raw_sources/github/track_a/CTA-Quant-Papers/61_Entropic_VaR_Portfolio_Optimization_Ahmadi2017.pdf`（共 30 页） |
| 核验方式 | `pdftotext` 提取 + 第 1、5、9、10、11、15、16、17、18、19、20、21、22、24、25、26、27 页图像逐一复核公式（因 Word 导出 PDF 丢数学字体）与 Tables 1–7 全部数值 |

## 2. 核心逻辑、精确公式与实现口径

### 2.1 EVaR 定义、正态闭式与单调性优势（Section 2）

对损失随机变量 $X \in \mathbf{L}_M$（所有 $\theta > 0$ 下矩母函数 $M_X(\theta) = \mathbb{E}[e^{\theta X}] < \infty$）及风险水平 $\alpha \in (0, 1]$，**熵在险价值（EVaR）**定义为 Chernoff 不等式导出的紧上界：
$$\operatorname{EVaR}_{1-\alpha}(X) := \inf_{\theta > 0}\left\{\theta^{-1}\ln\!\left(\frac{M_X(\theta)}{\alpha}\right)\right\}$$
满足一致性公理（平移不变、次可加、单调、正齐次）且恒满足 $\operatorname{VaR}_{1-\alpha}(X) \le \operatorname{CVaR}_{1-\alpha}(X) \le \operatorname{EVaR}_{1-\alpha}(X)$。

- **正态分布 $X \sim \mathcal{N}(\mu, \sigma^2)$ 闭式对比**（第 5 页）：
  $$\operatorname{VaR}_{1-\alpha}(X) = \mu + z_\alpha \sigma, \qquad \operatorname{CVaR}_{1-\alpha}(X) = \mu + \frac{\phi(z_\alpha)}{\alpha}\sigma, \qquad \operatorname{EVaR}_{1-\alpha}(X) = \mu + \sqrt{-2\ln\alpha}\,\sigma$$
  其中 $\phi(\cdot)$ 与 $z_\alpha$ 为标准正态密度及上 $\alpha$ 分位数。
- **强/严格单调性（Theorem 1 & Remarks 2–4）**：CVaR 仅关注超过 VaR 的尾部损失，对尾部以内的损失劣变不敏感；而 **EVaR 在定义域内全域强单调，并在所有连续分布（及取本质上确界概率 $< \alpha$ 的分布）上严格单调**，能同时惩罚尾部内外所有损失恶化。

### 2.2 样本无关规模的可微凸规划（Section 3.2）

给定 $N$ 组风险因子样本 $\mathbf{a}^j$（概率 $p_j$，通常为 $N^{-1}$）及可微凸损失函数 $G(\mathbf{w}, \mathbf{a}^j)$（线性组合为 $-\mathbf{R}^T\mathbf{w}$），将变量 $\theta$ 替换为 $t^{-1}$ ($t > 0$) 完成透视凸化（Eq. 3-7 & Theorem 3）：
$$\min_{\mathbf{w} \ge \mathbf{0},\, t > 0}\; t\ln\!\left(\sum_{j=1}^N p_j e^{t^{-1} G(\mathbf{w}, \mathbf{a}^j)}\right) - t\ln\alpha \quad \text{s.t.}\quad \mathbf{w}^T\mathbf{1} = 1,\;\; \mathbf{w} \in D$$
- **核心计算优势（对比 CVaR-LP）**：Rockafellar-Uryasev 的 CVaR 线性规划（Eq. 3-3）需引入 $N$ 个辅助变量 $z_j$ 和 $2N$ 个约束，随样本量 $N$ 线性爆炸；而 **EVaR 规划的变量数（仅 $n+1$ 个，多一个标量 $t$）与约束数完全独立于样本量 $N$**，且目标函数处处光滑可微！

### 2.3 原始-对偶内点求解器 EVaR-PD 闭式梯度与 Hessian（Section 4.2）

在线性损失 $G(\mathbf{w}, \mathbf{R}) = -\mathbf{R}^T\mathbf{w}$ 下，记收益样本矩阵 $\mathbf{R}^S = [\mathbf{a}^{1T}; \dots; \mathbf{a}^{NT}] \in \mathbb{R}^{N\times n}$，定义 $\operatorname{lse}(\mathbf{v}) = \ln(\sum_j e^{v_j})$ 及：
$$\mathbf{y} = -\frac{\mathbf{R}^S\mathbf{w}}{t} + \ln\mathbf{p}, \qquad \mathbf{y}' = \left(\frac{\mathbf{R}^S\mathbf{w}}{t}\right) \odot e^{\mathbf{y}}, \qquad \mathbf{y}'' = \left(\frac{\mathbf{R}^S\mathbf{w}}{t}\right) \odot \mathbf{y}'$$
则紧凑目标函数（Eq. 4-8）$f_0(\mathbf{w}, t) = t\operatorname{lse}(\mathbf{y}) - t\ln\alpha$ 拥有极简闭式梯度与分块 Hessian（Eq. 4-10，第 16–17 页）：
$$\nabla f_0(\mathbf{w}, t) = \begin{bmatrix} -\dfrac{(\mathbf{R}^S)^T e^{\mathbf{y}}}{\operatorname{sum}(e^{\mathbf{y}})} \\ \operatorname{lse}(\mathbf{y}) + \dfrac{\operatorname{sum}(\mathbf{y}')}{\operatorname{sum}(e^{\mathbf{y}})} - \ln\alpha \end{bmatrix}$$
$$(\nabla^2 f_0)_1 = \frac{1}{t}\left[\frac{(\mathbf{R}^S)^T\operatorname{diag}(e^{\mathbf{y}})\mathbf{R}^S}{\operatorname{sum}(e^{\mathbf{y}})} - \frac{((e^{\mathbf{y}})^T\mathbf{R}^S)^T((e^{\mathbf{y}})^T\mathbf{R}^S)}{\operatorname{sum}(e^{\mathbf{y}})^2}\right]$$
$$(\nabla^2 f_0)_2^T = (\nabla^2 f_0)_3 = -\frac{\mathbf{y}'^T \mathbf{R}^S}{\operatorname{sum}(e^{\mathbf{y}})} + \frac{(e^{\mathbf{y}})^T\mathbf{R}^S\operatorname{sum}(\mathbf{y}')}{\operatorname{sum}(e^{\mathbf{y}})^2}$$
$$(\nabla^2 f_0)_4 = \frac{1}{t}\left[\frac{\operatorname{sum}(\mathbf{y}'')}{\operatorname{sum}(e^{\mathbf{y}})} - \left(\frac{\operatorname{sum}(\mathbf{y}')}{\operatorname{sum}(e^{\mathbf{y}})}\right)^2\right]$$
*(实操数值稳定提示：实现时 $\operatorname{lse}(\mathbf{y})$ 与 softmax 权重 $q_j = e^{y_j - y_{\max}} / \sum_k e^{y_k - y_{\max}}$ 需做 log-sum-exp 平移防上溢；且注意第 17 页添加收益下界 $-\mathbf{r}^T\mathbf{w} + r_{\min} \le 0$ 时原文笔误将梯度 $\nabla f_i$ 写成 $[\mathbf{r}; 0]$，正确应为 $[-\mathbf{r}; 0]$。)*

### 2.4 核验计算效率与 S&P 500 实证结果（Section 5，Tables 1–7）

硬件环境：C++ / CPLEX 9.0，Intel Core i5 2.53GHz，4GB RAM，所有时间为 10 次随机算例平均耗时（单位：**秒**），置信水平 $1-\alpha = 0.95$，EVaR-PD 参数 $\mu = 5, \epsilon_{\text{feas}} = \epsilon = 10^{-6}, t^0 = 1$。

1. **对比通用 NLP 求解器（$n=50, N=50000$，正态分布）**：EVaR-PD **11s** vs IPOPT **199s**（快 **18–19 倍**）、PATHNLP **221s**、CONOPT **381s**。
2. **大规模可扩展性（Tables 1–6，`Cov` 列综合均值，t 分布 d.f. $\nu=5$ / 正态）**：

| 维度 $(n, N)$ | 分布 | EVaR-PD (s) | CVaR-IIP (s) | IIP 最优性间隙 | CVaR-DLP (s) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| $(50, 50000)$ | 正态 | 11 | 14 | $1.0\times 10^{-6}$ | 21 |
| $(100, 750000)$ | 正态 | **417** | 486 | $1.0\times 10^{-6}$ | **OM**（内存溢出） |
| $(100, 750000)$ | $t(\nu=5)$ | **468** | 482 | $1.0\times 10^{-4}$ | **OM** |
| $(10, 1000000)$ | 正态 | **43** | 65 | 0.0385 | 1057 |
| $(10, 1000000)$ | $t(\nu=5)$ | **42** | 64 | 0 | 744 |
| $(1000, 50000)$ | $t(\nu=5)$ | 3567 | 394 | **0.2765**（精度恶化） | **OM** |

*结论*：当 $N/n$ 极大（大样本场景模拟、高频或长历史）时，EVaR-PD 显著领先且精度严格达到 $10^{-6}$；当标的数 $n$ 极大（如 $n=1000$）时，EVaR-PD 每次迭代需解 $(n+1)\times(n+1)$ 稠密 Hessian 牛顿方程，耗时呈 $O(n^3)$ 增长（可考虑拟牛顿 L-BFGS 替代）。

3. **S&P 500 实证案例对比（Table 7，20 只成分股 1984-09 至 2015-02 滚动月度收益，$N = 15478$）**：
   下表报告 **EVaR 最优组合指标 / CVaR 最优组合指标之比** 及权重 $L_1$ 距离 $\|\mathbf{w}_{\text{EVaR}} - \mathbf{w}_{\text{CVaR}}\|_1$：

| 置信水平 $1-\alpha$ | Mean 比 | SD 比 | VaR 0.99 比 | VaR 0.95 比 | VaR 0.90 比 | VaR 0.85 比 | VaR 0.80 比 | 权重 $L_1$ 距离 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0.99 | 1.04 | 1.01 | 1.01 | 1.00 | 0.99 | 0.99 | 1.02 | 0.20 |
| 0.95 | 1.09 | 1.04 | 1.08 | 1.02 | 0.99 | 1.01 | 1.04 | 0.34 |
| 0.90 | 1.15 | 1.05 | 1.08 | 1.04 | 1.03 | 1.03 | 1.04 | 0.28 |
| 0.85 | 1.40 | 1.15 | 1.20 | 1.09 | 1.06 | 1.09 | 1.13 | 0.53 |
| 0.80 | 1.29 | 1.05 | 1.08 | 1.06 | 1.05 | 1.08 | 1.06 | 0.33 |

### 2.5 关键审阅警示（Caveats）

1. **Table 7 的 VaR 比值符号歧义**：正文称 EVaR 在多数置信水平下“有更好的 Mean 和 VaR 值，但 SD 较差”。若 VaR 定义为正值损失，则 `比值 > 1` 意味着 EVaR 损失**更大**；故正文语境显然将 VaR 视作负损失/收益或存在解释笔误（与 SD 比值全部 `1.01–1.15` 一致）。**引用时应明确指出该指标方向歧义，仅确认权重差异显著（0.20–0.53）且均值更高（+4% ~ +40%）。**
2. **极厚尾分布下矩母函数发散**：EVaR 要求 $\mathbb{E}[e^{\theta X}] < \infty$，对真实厚尾（如帕累托幂律、自由度较低的 $t$ 分布）**总体矩母函数不存在**；仅在有限样本经验分布（支撑集有界）上始终有定义，但单次极端暴跌样本会在指数权重 $e^{-R_j^T w / t}$ 下主导整个组合决策（比 CVaR 更保守敏感）。
3. **无样本外滚窗回测**：未报告交易成本、换手率、样本外 Sharpe 或回撤曲线。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)

- **极其适合的场景**：利用现代 GPU/PyTorch/JAX（自动微分或上述闭式梯度），**EVaR 优化在任意样本量下只需 $n+1$ 个变量**，非常契合 A 股行业轮动（$n \approx 30$）、公募/ETF 组合（$n \le 100$）的 **大样本自助法（Block Bootstrap）/ 情景模拟风险平价与尾部风控组合优化**。实盘中可与 L2 权重正则项叠加，并设定最小允许温度 $t \ge t_{\min}$ 以抑制单日极端跌停样本的过度主导。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)

- **可直接用于分钟/日频 CTA**：
  - **最适配应用**：对 20–100 个期货品种或 CTA 子策略的日频/分钟频收益矩阵（哪怕 $N = 10^5$ 根分钟 K 线），直接求解 EVaR 最小化风险预算组合。因为 EVaR 是指数倾斜（Exponential Tilting）加权，会自动聚焦于历史上最惨烈的跨品种同步暴跌日（如流动性踩踏/强平潮），提升多品种 CTA 极端左尾抗冲击能力。
- **可用 500ms 五档快照近似替代 L3**：无 L3 依赖；分钟或日频收益矩阵即可驱动。
- **依赖逐笔委托无法直接复现**：无此依赖。

### 3.3 高频做市/执行 (`hft_maker`)

- **状态变量与控制映射**：
  - EVaR 与指数效用函数（CARA / Entropic Risk）在数学上同构（$t^{-1}$ 即为最优内生风险厌恶系数 $\gamma$）。在高频做市/跨品种库存管理中，可用于根据大样本历史秒级冲击收益分布实时计算组合级风险限额，或为 Avellaneda-Stoikov / Deep Hedging 提供平滑可微的尾部风险惩罚项（无需排序分位数即可直接反向传播梯度！）。

### 3.4 可直接落地的候选因子/信号表达式清单

1. **经验分布 EVaR 光滑可微目标函数（Log-Sum-Exp 稳定版）**：
   `z = -(R @ w) / t + log(p); z_max = max(z); evar = t * (z_max + log(sum(exp(z - z_max))) - log(alpha))`
2. **闭式梯度（供 scipy/L-BFGS 或手写内点法调用）**：
   `q = softmax(z); grad_w = -(R.T @ q); grad_t = logsumexp(z) + dot(q, (R @ w) / t) - log(alpha)`
3. **正态基准下的 EVaR / CVaR / VaR 快速风险标尺**：
   `evar_norm = mu + sqrt(-2 * log(alpha)) * sigma`（对比 `cvar_norm = mu + norm.pdf(z_alpha)/alpha * sigma`，在 $\alpha=0.05$ 时系数分别约为 `2.448` vs `2.063` vs `1.645`）。
