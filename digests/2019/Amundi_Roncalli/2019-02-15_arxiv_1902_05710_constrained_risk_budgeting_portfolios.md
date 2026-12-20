---
schema_version: '2.0'
doc_id: arxiv_1902_05710
title: 约束风险预算组合：理论、算法、应用与缩放悖论（Constrained Risk Budgeting Portfolios）
source_type: academic_paper
institution: Amundi_Roncalli
institution_type: buy_side_quant
source_channel: arXiv / Amundi Asset Management & Eisler Capital
series: Risk Budgeting Theory Series
authors:
- Jean-Charles Richard
- Thierry Roncalli
report_date: '2019-02-15'
year: '2019'
publish_date: '2019-02-15'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- equity
- rates_bond
- credit_bond
applicable_assets:
- multi_asset
- equity
- etf_lof
- futures_commodity
- futures_index
- futures_treasury
- convertible_bond
migration_matrix:
  cn_equity: direct
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: asset_allocation_fof
strategy_tracks:
- allweather_risk_parity
- cs_multifactor
- index_enhancement
- smart_beta_dividend
economic_l1:
- ml_composite_meta
economic_l2:
- multi_factor_combiner
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- convex_portfolio_opt
- closed_form_formula
kb_status: tier1_verified
external_report_ids:
- arXiv:1902.05710v1
source_url: https://arxiv.org/abs/1902.05710
digest_rel_path: digests/2019/Amundi_Roncalli/2019-02-15_arxiv_1902_05710_constrained_risk_budgeting_portfolios.md
abstract: 针对传统等风险贡献（ERC）及风险预算（RB）组合施加权重约束后“事后风险贡献偏离事前风险预算”的根本矛盾，系统建立了约束风险预算组合（CRBP）的凸优化理论、大规模数值算法与工业级应用框架。核心证明传统最小二乘误差匹配公式（式 3、7、8）既非凸且违反风险单调性（图 1），正确表述为含对数障碍项与凸集指示函数的拉格朗日最小化问题 L(x;λ) = R(x) - λ∑b_i ln(x_i) + 1_Ω(x)（式 11、13），其中仅在未触及边界约束的资产上仍严格保留原始风险预算比例（如 Table 6 与 Table 10 所示）。提出 ADMM-Newton、ADMM-BFGS、ADMM-QP、CCD 及混合 ADMM-CCD 算法（Algorithms 1–7），配合近端算子（Box 截断、ℓ1 球换手率控制）与 Dykstra 交替投影处理一般线性约束 Ax=B, Cx≤D。在 Matlab 基准测试（Table 3）中 ADMM-Newton 与 CCD 最快（相对耗时 1，加速二分+自适应惩罚使 ADMM-BFGS 提速 15 倍）。最后揭示了约束与风险度量齐次性不兼容引发的“缩放悖论”（Table 12：∑_{5..8} x_i≥40% 与 ∑_{1..4} x_i≤60% 给出 σ=5.98% vs 6.56% 两个不同解），并给出最小拉格朗日目标值选解准则。
---

# 约束风险预算组合：理论、算法、应用与缩放悖论（Constrained Risk Budgeting Portfolios）

## 1. 元数据与来源说明

- **论文标题**：Constrained Risk Budgeting Portfolios: Theory, Algorithms, Applications & Puzzles
- **作者**：Jean-Charles Richard（Eisler Capital Quantitative Research），Thierry Roncalli（Amundi Asset Management, Quantitative Research, Paris）
- **版本与日期**：`arXiv:1902.05710v1 [q-fin.PM]`, 2019-02-15（封面日期 January 2019，共 36 页）
- **原始 PDF**：`49_Constrained_Risk_Budgeting_Portfolios_Roncalli2019.pdf`
- **来源链接**：`https://arxiv.org/abs/1902.05710`
- **参考代码仓库**（原文 Appendix B）：`https://github.com/jcrichard`
- **核验方式**：全文 `pdftotext -layout` 逐段核验式 (1)–(24)、Table 1–12、Algorithms 1–7 及 Appendix A–B，并对第 9 页（Figure 1）与第 25 页（Table 12 缩放悖论）进行页面渲染视觉复核。
  - **原文勘误记录**：① 第 9 页 Figure 1 标题误印为 `$x_1 \le x_1^-$`，正文与横轴标签均指下界约束 `$x_1 \ge x_1^-$`；② 第 18 页正文写当前组合为 `x_0 = (25%, 25%, 10%, 15%, 30%)`（加总为 105%），实际 Table 4 中资产 4 权重为 `10.00%`（加总 100%，$\sigma=12.37\%$）。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 无约束风险预算组合与“正确 vs 错误”优化表述（Section 2–3）

对 $n$ 资产组合，设预期收益 $\mu$、无风险利率 $r$、协方差 $\Sigma$（$\Sigma_{i,j} = \rho_{i,j}\sigma_i\sigma_j$），定义基于标准差的风险度量（式 1，超额收益记 $\pi = \mu - r$）：

$$\mathcal{R}(x) = -x^\top(\mu - r) + c\sqrt{x^\top \Sigma x}, \qquad RC_i(x) = x_i\left(-(\mu_i - r) + c\frac{(\Sigma x)_i}{\sqrt{x^\top \Sigma x}}\right)$$

当 $c > SR^+ = \max(\sup_{x\in[0,1]^n} SR(x|r), 0)$ 且 $b_i > 0, \sum_{i=1}^n b_i = 1$ 时无约束 RB 组合存在且唯一；令 $\mu_i=r, c=1, b_i=1/n$ 即退化为经典 ERC。

- **错误表述（最小二乘误差匹配，式 3/7/8）**：
  $$x^\star(S,\Omega) = \arg\min_{x \in S\cap\Omega} \sum_{i=1}^n \sum_{j=1}^n \left(\frac{1}{b_i}RC_i(x) - \frac{1}{b_j}RC_j(x)\right)^2$$
  该目标非凸，仅依赖 $1^\top x=1$ 规避零解，且在约束下破坏“风险随约束紧致而单调变化”的结构；在 4 资产算例（Table 2，$x_i \le 30\%$, $b=(30\%,30\%,19.5\%,20.5\%)$）中，未触及边界的资产 3 与 4 事后风险贡献竟倒挂（$b_3<b_4$ 但 $RC_3^\star = 30.52\% > RC_4^\star = 29.04\%$）。

- **正确表述（对数障碍拉格朗日凸规划，式 11/13）**：
  $$x^\star(\Omega,\lambda) = \arg\min_{x} \;\mathcal{L}(x;\lambda) = \mathcal{R}(x) - \lambda\sum_{i=1}^n b_i \ln x_i + \mathbf{1}_\Omega(x)$$
  其中 $\mathbf{1}_\Omega(x)$ 为凸集指示函数（$x\in\Omega$ 取 0，否则取 $+\infty$），外层通过二分法或 Newton-Raphson 搜寻唯一 $\lambda^\star$ 使 $\sum_{i=1}^n x_i^\star(\Omega,\lambda^\star)=1$。该表述将 RB 揭示为**“软风险预算约束下的最小风险组合”**，具有两大优势：
  1. 严格满足 $\kappa_2 \ge \kappa_1 \Rightarrow \mathcal{R}(x^\star(\Omega,\kappa_2)) \ge \mathcal{R}(x^\star(\Omega,\kappa_1))$（式 12）；
  2. 在 Box 约束 $x^- \le x \le x^+$ 下，KKT 条件给出 $RC_i(x) = \lambda b_i + \lambda_i^- x_i - \lambda_i^+ x_i$（式 17），**所有未触及上下界的资产严格保持原始风险预算比例**，触及下界者风险贡献高于目标、触及上界者低于目标。

### 2.2 大规模求解算法体系（Section 3.3 & Appendix A）

传统 SQP / 信任域 / 内点法在处理“对数障碍 + 硬约束”混合结构时易失败。作者提出将目标分裂为 $f(x)+g(z)$（$x-z=0$）并使用 ADMM（式 14–16，Algorithms 1–2）与 CCD（Algorithm 3）：

1. **分裂方案 (14)**：$f(x) = \mathcal{R}(x) - \lambda\sum b_i \ln x_i$，$g(z) = \mathbf{1}_\Omega(z)$。$z$ 步即欧氏投影 $P_\Omega(x^{(k)}+u^{(k-1)})$；
2. **分裂方案 (15)**：$f(x) = \mathcal{R}(x) + \mathbf{1}_\Omega(x)$，$g(z) = -\lambda\sum b_i \ln z_i$。$x$ 步在纯波动率度量下退化为标准 QP，而 $z$ 步具有解析近端算子：
   $$z_i^{(k)} = \frac{\phi(x_i^{(k)}+u_i^{(k-1)}) + \sqrt{\phi^2(x_i^{(k)}+u_i^{(k-1)})^2 + 4\phi\lambda b_i}}{2\phi}$$
3. **混合 ADMM-CCD（Algorithm 4）**：在方案 (14) 的 $x$ 更新步内用坐标下降闭式正根迭代（无需 Hessian 求逆），其中：
   $$\alpha_i = c\sigma_i^2 + \phi\sigma(x),\quad \beta_i = c\sigma_i\sum_{j\ne i}x_j\rho_{i,j}\sigma_j - (\pi_i + \phi v_{x,i}^{(k)})\sigma(x),\quad \gamma_i = -\lambda b_i\sigma(x)$$
   $$x_i = \frac{-\beta_i + \sqrt{\beta_i^2 - 4\alpha_i\gamma_i}}{2\alpha_i}$$
4. **常用约束近端算子（Appendix A.2）与 Dykstra 交替投影（Algorithms 5–6）**：
   - 等式 $Ax=B$：$v - A^\dagger(Av-B)$；
   - 半空间 $c^\top x \le d$：$v - \frac{(c^\top v - d)_+}{\|c\|_2^2} c$；
   - Box $x^- \le x \le x^+$：逐元截断 $T(v; x^-, x^+)$；
   - 一般线性约束 $\Omega = \{Ax=B\} \cap \{Cx\le D\} \cap \{x^-\le x\le x^+\}$：拆解为基本凸集交集并用 Dykstra 算法（Algorithms 5–6）精确求投影；
   - **双边换手率 $\ell_1$ 球约束** $\tau(x|x_0) = \|x-x_0\|_1 \le \tau^\star$（Section 4.2）：
     $$\mathrm{prox}_g(x) = x - \mathrm{prox}_{\tau^\star \max}(|x-x_0|)\odot\mathrm{sign}(x-x_0)$$
     其中 $\mathrm{prox}_{\lambda\max}(v) = \min(v, s^\star)$，$s^\star$ 满足 $\sum_{i=1}^n (v_i - s^\star)_+ = \lambda$（式 24）。
5. **工程加速（Algorithms 7 & Appendix A.7）**：温启动二分法（每次 $\lambda$ 更新沿用上一轮 $x^{(0)}$）+ 自适应惩罚 $\phi^{(k)}$（默认 $\phi^{(0)}=1, \mu=10^6, \tau=\tau'=2$）。区间初始化建议 $a_\lambda = 0.5\mathcal{R}(x_{RB}), b_\lambda = 2.0\mathcal{R}(x_{RB})$。

### 2.3 数值算例与核心实证结果（Tables 3–12）

| 测试场景 | 关键对比结果（原文引用） |
|---|---|
| **计算耗时对比（Table 3，Matlab 相对值）** | (1) 基础 / (2) 加速二分 / (3) 自适应 $\phi$：ADMM-Newton `2 / 1 / 1`；CCD（仅可分约束）`1 / 1 / -`；ADMM-CCD `10 / 9 / 8`；ADMM-QP `220 / 120 / 110`；ADMM-BFGS `380 / 280 / 25`（提速 15 倍）。注：脚注 9 指出 Python 中 QP 表现与 Matlab `quadprog` 不同。 |
| **5 资产动态换手控制（Tables 4–7，$x_0\pm 5\%$）** | 无约束 ERC 波动率 `11.88%`、换手 `22.18%`；对数障碍 C-RB 波动率 `12.14%`、换手降至 `14.22%`，且未触界资产 #1/#3/#4 严格保持 `RC_i=2.35%`（`RC*_i=19.39%`），#2 下界 `λ^-=3.13`, #5 上界 `λ^+=0.73`；Naive 两步法与最小二乘法均破坏等风险贡献（Table 7）。 |
| **7 股 Smart Beta 流动性约束（Table 10）** | 小盘股 #5–#7 固定为市值权重（3%/2%/1%）：C-ERC 组合波动率 `14.68%`（CW `14.50%`, ERC `15.23%`），大盘股 #1–#4 在全组合层面严格实现 `RC*_i = 23.46%` 均等，而 LC-ERC（`23.39%–23.57%`）与 LS-ERC（`22.89%–24.23%`）均失真。 |
| **8 资产 $\ell_1$ 换手率控制（Table 11，初始各 12.5%）** | $\tau^\star$ 从 `0%` 升至 `70%` 时，优化解从等权平滑收敛至无约束 ERC（$\tau^\star=61.02\%$ 达饱和）。 |
| **缩放悖论（Table 12，8 资产权益下限）** | 数学等价的 $\sum_{i=5}^8 x_i \ge 30\%$ 与 $\sum_{i=1}^4 x_i \le 70\%$ 得到略异解（$\sigma=5.20\%, \mathcal{L}=13.29\%$ vs $\sigma=5.43\%, \mathcal{L}=20.86\%$）；收紧至 $40\%/60\%$ 后差异显著（$\sigma=5.98\%, \mathcal{L}=10.68\%$ vs $\sigma=6.56\%, \mathcal{L}=28.27\%$）！原因在于 $\sum x_i=1$ 由 $\lambda$ 隐式控制而非集合 $\Omega$。**选解准则**：比较 $\mathcal{L}(x^\star(\lambda^\star);\lambda^\star)$ 并取全局最小值。 |

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：高度适配。① 大盘/中盘指增与红利 Smart Beta 组合可直接使用 **C-ERC** 锁定低流动性小盘或行业权重，保证核心持仓在全协方差意义下严格风险均衡；② 月频/周频多因子风险预算组合直接用 $\ell_1$ 换手率近端算子替代经验平滑，精准控制双边换手成本；③ 涉及行业暴露/风格中性约束 $Ax=B, Cx\le D$ 时，需警惕 Section 5.2 的缩放悖论，统一采用“权益下限”或“多初值比对 $\mathcal{L}(x^\star;\lambda^\star)$”。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：日频/周频多品种 CTA 组合层（趋势/展期/基本面多策略子池）可**直接**采用 ADMM-CCD + Box/$\ell_1$ 换手率约束构建风险预算仓位分配器，解决高相关板块（如黑色系、油脂油料）权重过度集中问题；若输入协方差采用短窗口滚动估计，Box/$\ell_1$ 约束可大幅降低高频再平衡换手。
  - **可用 500ms 五档快照近似替代 L3**：不适用（本文为组合优化层框架，不依赖盘口逐笔微观特征；若将流动性上限作为 Box 上界 $x^+$，可用日/分钟成交额或五档深度估算冲击容量）。
  - **依赖逐笔委托无法直接复现**：无。
- **高频做市/执行 (`hft_maker`)**：不直接用于微秒级报价决策，但其 **CCD 闭式正根更新 + 温启动二分法**适合低延迟多合约库存风险预算再平衡（数十至数百品种毫秒级求解）；且 $\ell_1$ 换手率约束自然对应多品种联合库存调整的冲击成本预算（No-trade zone 扩张）。
- **可直接落地的候选因子/信号表达式清单**：
  1. `CRB_LogBarrier`: $\min_x \mathcal{R}(x) - \lambda\sum b_i\ln x_i + \mathbf{1}_\Omega(x)$（主框架）
  2. `CRB_ADMM_CCD`: Algorithm 4（带闭式正根的坐标下降 + 投影，支持百品种级扩展）
  3. `CRB_Turnover_L1`: $\Omega=\{x:\|x-x_0\|_1\le\tau^\star\}$，闭式 $\mathrm{prox}_{\tau^\star\max}$ 软上限投影
  4. `C_ERC_SmartBeta`: 小盘/低流动性集合 $x_i = x_{cw,i}$，核心池全局等风险贡献
  5. `CRB_Scaling_Diag`: 对不等价表达约束候选解计算 $\mathcal{L}(x^\star;\lambda^\star)$ 选全局最优
