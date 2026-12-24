---
schema_version: '2.0'
doc_id: arxiv_2509_13923
title: Holdout cross-validation for large non-Gaussian covariance matrix estimation using Weingarten calculus
source_type: academic_paper
institution: CFM_Paris
institution_type: buy_side_quant
source_channel: arXiv q-fin.ST
series: arXiv Preprint
authors:
- Lamia Lamrani
- Benoît Collins
- Jean-Philippe Bouchaud
report_date: '2025-09-17'
year: '2025'
publish_date: '2025-09-17'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- equity
applicable_assets:
- equity
- futures_commodity
- futures_index
- futures_treasury
- etf_lof
- multi_asset
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: adapt_needed
research_domain: portfolio_risk
strategy_tracks:
- cs_multifactor
- index_enhancement
- allweather_risk_parity
economic_l1:
- volatility_higher_moments
- ml_composite_meta
economic_l2:
- realized_vol_idiosyncratic
- skewness_kurtosis_jump
- multi_factor_combiner
input_freq: daily
holding_horizon: multi_horizon
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
- convex_portfolio_opt
kb_status: tier1_verified
external_report_ids:
- arXiv:2509.13923
source_url: https://arxiv.org/abs/2509.13923
digest_rel_path: digests/2025/CFM_Paris/2025-09-17_arxiv_2509_13923_holdout_cv_nongaussian_cov_weingarten.md
abstract: 论文采用正交群 Weingarten 微积分（Wick 定理在紧群上的推广），将大维协方差矩阵估计中 Holdout 交叉验证（NERCOME 风格单次切分：训练集特征向量 + 测试集对角方差）的期望 Frobenius 误差从高斯数据推广至一般旋转不变乘性噪声模型，覆盖不满足 Ledoit-Péché 12 阶矩与 Lam 20 阶矩条件的厚尾分布（如 Student-t ν=5）。核心闭式结果表明，噪声非高斯性完全凝聚于单一标量四阶范数矩因子 γ = E[Tr((ξξ^T)^2)] / (n(n+2)) ≥ 1：高维极限下期望误差为 [(k/t)(3γ-1)-1] E[τ(Diag(V_in^T Σ V_in)^2)] + E[τ(Σ^2)]（其中 k = t/t_out 为总样本/测试集比）。在白逆 Wishart 总体协方差先验下，作者分别以线性收缩和 Ledoit-Wolf 二次收缩逼近 Oracle 特征值，导出最优切分比 k_opt 渐近正比于 √n，并证明 γ 越大（高斯范数 γ=3、Laplace 范数 γ=6、Student-t ν=5 γ=9），误差曲线在 k_opt 附近越陡峭、离散度越大，切分比选择越关键。n∈[100,1000] 的 20,000 次蒙特卡洛仿真验证了闭式误差精度，并显示二次收缩在存在 6/8 阶矩时能显著消除线性收缩在 k_opt 附近的负偏差。
---

# Holdout cross-validation for large non-Gaussian covariance matrix estimation using Weingarten calculus

## 1. 元数据与来源说明

- **标题**：Holdout cross-validation for large non-Gaussian covariance matrix estimation using Weingarten calculus
- **作者**：Lamia Lamrani（Université Paris-Saclay, CentraleSupélec）、Benoît Collins（Kyoto University）、Jean-Philippe Bouchaud（Ecole Polytechnique / **Capital Fund Management (CFM), Paris** / Académie des Sciences）
- **机构归属**：`CFM_Paris`（`buy_side_quant`）
- **版本与日期**：`arXiv:2509.13923v1 [q-fin.ST]`，arXiv 提交日期 **2025-09-17**（页眉落款 September 18, 2025，全文 24 页）
- **来源链接**：<https://arxiv.org/abs/2509.13923>
- **核验方式**：全文 24 页逐式阅读，并视觉核对原 PDF p.11–16（Eq. 64–99 与 Figs. 1–4），发现并标注原预印本 Eq. (91)–(93) 的球面四阶矩排版笔误（不影响全文核心定理与极限 $\gamma$ 取值）。

---

## 2. 核心数学框架、精确公式与实现口径

### 2.1 旋转不变乘性噪声与 Holdout 估计器（Section 2.1）

设 $n$ 维随机观测 $x_1,\dots,x_t$ 为 i.i.d. 向量，样本协方差矩阵为：

$$E = \frac{1}{t}\sqrt{\Sigma}\,XX^\top\sqrt{\Sigma}, \qquad \mathbb{E}[\xi\xi^\top] = \mathbf{1}_n, \qquad \mathbb{E}[\|\xi\|^4] < \infty \tag{1–2}$$

其中噪声向量 $\xi \in \mathbb{R}^n$ 服从旋转不变分布，可分解为 $\xi = s u$（$u$ 均匀分布于单位球面 $\mathbb{S}^{n-1}$，$s$ 为独立标量范数且 $\mathbb{E}[s^2]=n$）。归一化 Frobenius 损失定义为 $\|\Xi - \Sigma\|_F^2 = \tau((\Xi-\Sigma)^2)$，其中 $\tau(\cdot) = \frac{1}{n}\operatorname{Tr}(\cdot)$。

将样本按测试集长度 $t_{\mathrm{out}}$ 单次切分为 $(I_{\mathrm{in}}, I_{\mathrm{out}})$，定义切分比 $k \triangleq t / t_{\mathrm{out}} \in (1, t)$，$t_{\mathrm{in}} = t - t_{\mathrm{out}}$，$q = n/t$。**Holdout 协方差估计器（NERCOME 单折版）**保留训练集特征向量 $V_{\mathrm{in}}$，用测试集重估特征值：

$$\Xi^H(V_{\mathrm{in}}, E_{\mathrm{out}}) := V_{\mathrm{in}}\operatorname{Diag}(V_{\mathrm{in}}^\top E_{\mathrm{out}} V_{\mathrm{in}})V_{\mathrm{in}}^\top \tag{17}$$

### 2.2 正交群 Weingarten 微积分与一般非高斯期望误差（Section 2.2 & 3.1）

对于对称且旋转不变的 $n\times n$ 矩阵 $A$，Weingarten 公式将局部元素联合矩映射为全局迹矩（Theorem 3）。对于四阶配对划分 $\mathcal{M}_4 = \{(12)(34), (13)(24), (14)(23)\}$，Gram 矩阵逆（正交 Weingarten 矩阵）为：

$$W^O = \begin{pmatrix}\alpha & \beta & \beta \\ \beta & \alpha & \beta \\ \beta & \beta & \alpha\end{pmatrix}, \qquad \alpha = \frac{n+1}{n(n-1)(n+2)}, \qquad \beta = -\frac{1}{n(n-1)(n+2)} \tag{32–34}$$

由此推出 $\mathbb{E}[(E_{\mathrm{out}})_{jk}(E_{\mathrm{out}})_{lm}] = \frac{t_{\mathrm{out}}-1}{t_{\mathrm{out}}}\Sigma_{jk}\Sigma_{lm} + \frac{\gamma}{t_{\mathrm{out}}}[\Sigma_{jk}\Sigma_{lm}+\Sigma_{jl}\Sigma_{km}+\Sigma_{jm}\Sigma_{kl}]$，其中**非高斯四阶矩汇总因子**定义为：

$$\gamma \triangleq \frac{\mathbb{E}[\operatorname{Tr}((\xi\xi^\top)^2)]}{n(n+2)} \ge \frac{n}{n+2} \to 1 \quad (\text{Jensen 不等式}) \tag{68–70}$$

**Proposition 3（核心闭式误差定理）**：在 $n,t\to\infty$、$n/t \to q > 0$ 极限下（仅需 $\mathbb{E}\|\xi\|^4<\infty$，弱于 Ledoit–Péché 12 阶矩与 Lam 20 阶矩假设），Holdout 估计器相对真实协方差 $\Sigma$ 的期望 Frobenius 误差为：

$$\mathbb{E}\left[\|\Xi^H - \Sigma\|_F^2\right] = \left[\frac{k}{t}(3\gamma - 1) - 1\right]\mathbb{E}\left[\tau\!\left(\operatorname{Diag}(V_{\mathrm{in}}^\top\Sigma V_{\mathrm{in}})^2\right)\right] + \mathbb{E}[\tau(\Sigma^2)] \tag{37}$$

- **高斯/球面均匀特例（$\gamma=1$）**：退化为 Lamrani–Bongiorno–Potters (2025) 结论 $\left(\frac{2}{t_{\mathrm{out}}}-1\right)\mathbb{E}[\tau(\operatorname{Diag}(V_{\mathrm{in}}^\top\Sigma V_{\mathrm{in}})^2)] + \mathbb{E}[\tau(\Sigma^2)]$（Eq. 95）。
- **厚尾放大效应**：当 $\gamma > 1$ 时，测试集方差项权重 $(3\gamma - 1)/t_{\mathrm{out}}$ 线性放大（如 $\gamma=6$ 时权重为 17，是高斯的 **8.5 倍**）。

### 2.3 白逆 Wishart 先验下的线性/二次收缩近似与最优切分比 $k_{\mathrm{opt}}$（Section 3.2–3.3）

设总体协方差 $\Sigma$ 服从参数为 $(n,p)$ 的白逆 Wishart 分布（$\mathbb{E}[\tau(\Sigma)]=1, \mathbb{E}[\tau(\Sigma^2)]=1+p$）。

1. **非高斯样本协方差二阶矩（Lemma 1）**：$\mathbb{E}[\tau(E^2)] = 1 + p + q\gamma$，因此训练集最优线性收缩系数为 $r_{\mathrm{in}} = \frac{p}{p + \frac{kn}{kt-1}\gamma}$。
2. **线性收缩近似 Holdout 误差（Corollary 1, Eq. 64）**：

$$\mathbb{E}\left[\|\Xi^H - \Sigma\|_L^2\right] = \left[\frac{k}{t}(3\gamma-1) - 1\right]\left(\frac{p^2}{p + \frac{kn}{kt-1}\gamma} + 1\right) + 1 + p \tag{64}$$

3. **最优切分比 $k_{\mathrm{opt}}$ 渐近标度（Corollary 2, Eq. 72）**：因 $\gamma > 1/3$ 恒成立，存在唯一内点极小值，高维极限下严格满足 $k_{\mathrm{opt}} \propto \sqrt{n}$：

$$k_{\mathrm{opt}} \sim \frac{\sqrt{\gamma(3\gamma-1)\left(p + q\gamma(\gamma q + p^2 + p)\right)}}{\gamma^2 q^2(3\gamma-1) + \gamma p q(3\gamma p + 6\gamma - p - 2) + p^2(3\gamma p + 3\gamma - p - 1)}\,p\sqrt{n} \tag{72}$$

4. **二次收缩改进（Proposition 4 & Corollary 3, Eq. 74–87）**：当 $\mathbb{E}\|\xi\|^6 < \infty$ 且 $\mathbb{E}\|\xi\|^8 < \infty$ 时，以二次多项式 $\alpha_1 E^2 + \alpha_2 E + \alpha_3 \mathbf{1}$ 逼近 Oracle 特征值（约束 $\tau(\cdot)=1$），利用 Lemma 2 导出的三/四阶非高斯迹矩 $\mathbb{E}[\tau(E^3)], \mathbb{E}[\tau(E^4)]$ 给出更精确的误差曲线（无闭式 $k_{\mathrm{opt}}$，需数值寻优）。

---

## 3. 实证/仿真口径、关键指标与审计警示

### 3.1 典型旋转不变噪声分布的 $\gamma$ 解析值（Section 4）

| 噪声范数分布 $s$（满足 $\mathbb{E}[s^2]=n$） | 极限 $\gamma = \lim_{n\to\infty}\frac{\mathbb{E}[\operatorname{Tr}((\xi\xi^\top)^2)]}{n(n+2)}$ | 系数 $(3\gamma - 1)$ | 6/8 阶矩存在性 | 适用二次收缩 |
|---|---|---|---|---|
| 多元高斯 $\xi \sim \mathcal{N}(0,\mathbf{1}_n)$ | **1** | 2 | 存在 | 是 |
| 半径 $\sqrt{n}$ 球面均匀向量 | **1** | 2 | 存在 | 是 |
| 高斯标量缩放 $s \sim \mathcal{N}(0,\sqrt{n})$ | **3** | 8 | 存在 | 是 |
| Student-$t$ 缩放（$\nu > 4$） | $\mathbf{\frac{3(\nu-2)}{\nu-4}}$ | $\frac{5\nu-14}{\nu-4}$ | 需 $\nu > 8$ | 仅 $\nu > 8$ |
| Student-$t$（$\nu=10$） | **4** | 11 | 存在 | 是 |
| Laplace 范数（scale $\sqrt{n/2}$） | **6** | 17 | 存在（Laplace 本身） | 是 |
| Student-$t$（$\nu=5$） | **9** | 26 | **发散** | **否** |

### 3.2 蒙特卡洛仿真设定与核心结果（Figs. 1–4）

- **全参数随机验证（Figs. 2–3）**：$n \in [100,1000]$，$p \in [0.1,9]$，$q \in [0.1,0.9]$，$k$ 遍历 $t$ 的约数（或取 Eq. 72 的 $k_{\mathrm{opt}}$），每组 20,000 次独立模拟 + 95% BCa Bootstrap 置信区间。
- **核心数值发现（Fig. 4：$n=500, p=0.3, q=0.4$，即 $t=1250$）**：
  1. 线性近似理论误差系统性略高于真实蒙特卡洛误差（原文称为“负偏差”），且偏差随 $\gamma$ 增大与 $k$ 减小而放大；
  2. **二次收缩显著消除线性近似偏差**，尤其在最优切分比 $k_{\mathrm{opt}}$ 附近（高斯范数 $\gamma=3$ 贴合度最佳；Student $\nu=10$ 与 Laplace $\gamma=6$ 亦大幅收敛）；
  3. 随着 $\gamma$ 从 1 升至 6，理论误差曲线在 $k_{\mathrm{opt}}$ 附近从“平坦盆地”变为“陡峭深谷”，且 $k_{\mathrm{opt}}$ 向**更小值**（即更大测试集比例）移动：$\gamma=1$ 时 $k_{\mathrm{opt}}\approx 6$–$8$ 均几乎无损，而 $\gamma=6$ 时若 $k$ 选得过大误差急剧飙升；同时 Eq. 72 线性近似给出的 $k_{\mathrm{opt}}$ 仍能较好定位真实最优点。
  4. **论文未报告真实金融股票/期货收益数据集回测**，纯为随机矩阵理论推导与合成蒙特卡洛验证（`未报告` 实盘 Sharpe / 组合波动率）。

### 3.3 审计警示与原预印本笔误记录

1. **原 PDF Eq. (91)–(93) 排版笔误（已核对 p.14–15 原图）**：对于单位球面均匀向量 $u\in\mathbb{S}^{n-1}$，原文误印 $\mathbb{E}[u_1^2 u_2^2] = \frac{n^2}{n(n-1)}$、$\mathbb{E}[u_1^4] = \frac{3}{n(n-1)}$ 及 $\mathbb{E}[\operatorname{Tr}((uu^\top)^2)] = 1 + \frac{3}{n+1}$。正确解析值应为 $\frac{1}{n(n+2)}$、$\frac{3}{n(n+2)}$ 及 $\operatorname{Tr}((uu^\top)^2) = \|u\|^4 \equiv 1$。所幸 Section 4 各项极限 $\gamma$（1, 3, $\frac{3(\nu-2)}{\nu-4}$, 6）实际是按正确公式 $\mathbb{E}[s^4]/[n(n+2)]$ 算出的，**不影响后续结论**。
2. **其他小笔误**：Eq. (77)（p.13）二次项误印 $\alpha_2^2\tau(E^3)$（应为 $\tau(E^2)$）；p.16 对 Laplace 范数脚注称“$\gamma=6$ 对应 Student-$t$ $\nu=6$ 故 6/8 阶矩发散”表述不够严谨——发散的是 $t_6$ 而非 Laplace 分布本身。
3. **假设边界**：严格依赖**样本独立同分布（i.i.d.）**、**旋转不变乘性噪声**及**白逆 Wishart 先验**。真实金融市场存在波动率聚集（自相关）、因子尖峰（spiked eigenvalues）与各向异性厚尾（如不同股票尾指数异质），不可直接套用未修正的 $k_{\mathrm{opt}}$。
4. **单折 Holdout vs $k$-fold CV**：本文分析的是单次切分 Holdout（方差较大），实践中使用 $k$-fold CV 平均（如 NERCOME / 10-fold）会进一步降低估计方差，但本文明确指出“重尾下测试集不可太小（$k$ 偏小）”的定性原则在实践中依然关键。

---

## 4. 跨交易台迁移与落地评估

- **`Ashare_LFT`（A 股低频多因子/组合优化台，`native`）**：
  - **直接落地价值极高**：A 股日频横截面 $n \in [500, 3000]$、滚动窗口 $t \in [250, 750]$（$q \ge 0.5$–$2$）且典型存在强厚尾（$\gamma \gg 1$）。若采用 CV/NERCOME 清洗协方差矩阵用于最小方差或指数增强优化，**绝不能照搬高斯直觉选 $k=10$（仅留 10% 测试集）**：应先用样本去均值残差估计有效 $\hat{\gamma} = \frac{1}{t}\sum_{s=1}^t \frac{\|\hat{\xi}_s\|^4}{n(n+2)}$（或在去波动标准化后估算），按 Eq. (72) 指导测试集留存比例（厚尾越大，$t_{\mathrm{out}}$ 需越大，且切分敏感度陡升）。注意在 A 股应用前须先剥离市场/行业共同波动率聚集（如除以前置市场波动率）。
- **`Futures`（CTA 组合与风险平价台，`direct`）**：
  - **日频/分钟 CTA（可直接用于多品种协方差清洗）**：全市场 40–60 个主力期货品种在日频（$t=120$–$250$）或分钟频下同样处于高 $q$、高 $\gamma$（极端行情日范数飙升）区域，可零 L3 依赖直接用于估计 $\hat{\gamma}$ 校验 Holdout/NERCOME 窗口切分比。
  - **500ms 五档快照近似**：高频多合约协方差矩阵估计受微观噪声与异步成交干扰，通常需先用 Hayashi–Yoshida/Epps 修正而非直接 i.i.d. Holdout。
  - **L3 逐笔依赖**：无。
- **`hft_maker`（高频做市台）**：不适用于超短周期微观协方差；仅可用于日频/跨日多品种库存风险矩阵的参数校准。
