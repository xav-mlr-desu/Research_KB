---
schema_version: '2.0'
doc_id: arxiv_1803_04094
title: Mean Field Games with Partial Information for Algorithmic Trading
source_type: academic_paper
institution: Univ_Toronto
institution_type: academic
source_channel: arXiv
series: Mean Field Games & Optimal Execution
authors:
- Philippe Casgrain
- Sebastian Jaimungal
report_date: '2019-03-31'
year: '2019'
publish_date: '2019-03-31'
content_genre: overseas_digest
curation_tier: tier1_chart_verified
is_overseas_translation: true
market_region: us_global
primary_assets:
- equity
- futures_index
- futures_commodity
applicable_assets:
- equity
- futures_index
- futures_commodity
- futures_treasury
- etf_lof
- fx_crypto
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: approx_500ms
  futures_index: approx_500ms
  futures_treasury: approx_500ms
  etf_lof: approx_500ms
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: microstructure_execution
strategy_tracks:
- optimal_execution_tca
- hft_market_making_lob
economic_l1:
- liquidity_microstructure
- order_flow_positioning
economic_l2:
- spread_impact_exec
- order_flow_ofi_trade
input_freq: tick_l3
holding_horizon: intraday
data_tiers:
- l2_orderbook_snapshot
- l3_tick_order_trade
reproducibility: ready_formula
methodology:
- closed_form_formula
- pricing_arbitrage
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: https://arxiv.org/abs/1803.04094
digest_rel_path: digests/2019/Univ_Toronto/2019-03-31_arxiv_1803_04094_mfg_algo_trading.md
abstract: 多伦多大学 Casgrain & Jaimungal（arXiv:1803.04094v2）经典理论论文，研究含隐状态价格因子与异质交易者子群体（K 类风险厌恶/冲击成本/终值惩罚参数三元组 (a_k, φ_k, Ψ_k)）的算法交易与最优执行博弈。仅允许交易者观测成交/中间价路径与自身库存（部分信息过滤），利用凸分析与 Gâteaux 导数导出矢量前向后向随机微分方程（FBSDE），并给出子群体均值场非对称矩阵 Riccati 方程 g_2,t、滤波期望漂移时间有序指数信号 g_1,t 以及个体最优交易速率 ν_t^{j,*} 的全闭式解析解，严格证明其构成有限玩家博弈的 ε-Nash 均衡。论文以纯跳隐马尔可夫链均值回归模型（M=2, K=2, N=30）展示数值模拟（无真实市场回测 Sharpe/PnL）。
---

# 不完全信息均值场博弈下的算法交易与最优执行（Casgrain & Jaimungal, 2019）

## 1. 元数据与原件溯源

- **原文标题**: Mean Field Games with Partial Information for Algorithmic Trading
- **作者**: Philippe Casgrain（`p.casgrain@utoronto.ca`）、Sebastian Jaimungal（`sebastian.jaimungal@utoronto.ca`）
- **机构**: Department of Statistical Sciences, University of Toronto, Canada（NSERC 资助）
- **版本与日期**: `arXiv:1803.04094v2 [q-fin.MF]`，2019-03-31（共 34 页；注：文件名含初版年份 2018，正文已核验为 2019 年 v2 版；后续正式发表于 *Mathematical Finance* 2020）
- **原件路径与校验**: `track_a/CTA-Quant-Papers/87_Mean_Field_Games_Algorithmic_Trading_Casgrain2018.pdf`（已完整提取全文并视觉核验 Page 20 Table 1/2 及 Page 21 Figure 1，识别出原文两处笔误）
- **外部链接**: [https://arxiv.org/abs/1803.04094](https://arxiv.org/abs/1803.04094)

---

## 2. 端到端策略架构、交易规则与精确数学公式

本文解决大规模异质交易者同时进行**最优执行（Optimal Execution）**或**日内统计套利（StatArb）**时的博弈均衡问题，且各交易者**均无法直接观测**真实价格漂移因子 $A_t$ 及其他交易者的库存与策略。

### 2.1 状态动力学、价格冲击与信息过滤限制
$N$ 个交易者划分为 $K$ 个异质子群体（占比极限 $\lim_{N\to\infty} N_k^{(N)}/N = p_k \in (0,1)$）。第 $k$ 类子群体中交易者 $j$ 控制买卖速率 $\nu_t^j$（$>0$ 买、$<0$ 卖）：
- **库存过程**: $q_t^{j,\nu} = Q_0^j + \int_0^t \nu_u^j\,du$（同群体初始均值 $\mathbb{E}[Q_0^j] = m_0^k$；若存在随机目标库存 $Q_T^j$，只需令初值为 $Q_0^j - Q_T^j$）；
- **现金与临时价格冲击成本**: $X_t^{j,\nu} = X_0^j - \int_0^t \big(S_u^\nu - a_k \nu_u^j\big)\nu_u^j\,du$，其中 $a_k > 0$ 为临时交易成本/冲击系数（注：原文 Eq. 2.4 写作 $-a_k\nu_u^j$ 而积分展开 Eq. 2.12 为二次惩罚 $-\nu_t^j a_k \nu_t^j$，标准语义是买入付 $S_u + a_k \nu_u$、卖出得 $S_u + a_k \nu_u$）；
- **受控中间价与永久价格冲击**:
  $$S_t^\nu = S_0 + \int_0^t \left(\lambda \bar{\nu}_u^{(N)} + A_u\right) du + M_t, \qquad \bar{\nu}_t^{(N)} = \frac{1}{N}\sum_{j=1}^N \nu_t^j = \sum_{k=1}^K \frac{N_k^{(N)}}{N}\bar{\nu}_t^{k,(N)}$$
  其中 $A_t$ 为隐漂移（latent alpha），$M_t$ 为鞅噪声（允许跳跃与非马尔可夫过程），$\lambda$ 为线性永久冲击系数；
- **信息集限制**: 交易者 $j$ 仅能基于自身可见信息流 $\mathcal{F}_t^j = \sigma((S_u^\nu)_{0\le u \le t}) \vee \sigma(Q_0^j)$ 决策。经 **Lemma 3.2 新息分解（innovations projection）**，可将隐变量投射为可观测过滤过程：
  $$S_t^\nu = S_0 + \int_0^t (\hat{A}_u + \lambda \bar{\nu}_u)\,du + \hat{M}_t, \qquad \hat{A}_t = \mathbb{E}[A_t \mid \mathcal{F}_t]$$

### 2.2 异质目标函数（参数三元组 $(a_k, \phi_k, \Psi_k)$）
$$H^j(\nu^j, \nu^{-j}) = \mathbb{E}\left[ X_T^{j,\nu} + q_T^{j,\nu} S_T^\nu - \Psi_k (q_T^{j,\nu})^2 - \phi_k \int_0^T (q_u^{j,\nu})^2\,du \right]$$
- $a_k > 0$：瞬时/临时交易冲击成本；
- $\phi_k \ge 0$：运行库存惩罚（风险厌恶参数；越小越倾向激进博取隐漂移 alpha）；
- $\Psi_k > 0$：终端库存清算惩罚（$\Psi_k \to \infty$ 强制在 $T$ 时刻完全清仓）。

### 2.3 均值场 FBSDE 与全闭式解析解（Propositions 3.6–3.8 & Theorem 3.9）
利用严格凹性与 Gâteaux 导数为零条件导出线性矢量 FBSDE，通过矩阵指数与时间有序指数给出**唯一闭式 Nash 均衡解**：

1. **子群体参数矩阵定义**（$K \times K$）:
   $$\mathbf{a} = \mathrm{diag}(a_k), \quad \boldsymbol{\phi} = \mathrm{diag}(\phi_k), \quad \boldsymbol{\Psi} = \mathrm{diag}(\Psi_k), \quad \boldsymbol{\Lambda}_{i,k} = \lambda p_k$$
2. **非对称矩阵 Riccati 方程解析解 $\mathbf{g}_{2,t}$**（确定性库存反馈矩阵）:
   $$\mathbf{B} = \begin{pmatrix} \mathbf{0} & -(2\mathbf{a})^{-1} \\ -2\boldsymbol{\phi} & \boldsymbol{\Lambda}(2\mathbf{a})^{-1} \end{pmatrix} \in \mathbb{R}^{2K\times 2K}, \quad \mathbf{Y}_t = e^{(T-t)\mathbf{B}} \begin{pmatrix} \mathbf{I} \\ -2\boldsymbol{\Psi} \end{pmatrix} = \begin{pmatrix} \mathbf{Y}_{1,t} \\ \mathbf{Y}_{2,t} \end{pmatrix}, \quad \mathbf{g}_{2,t} = \mathbf{Y}_{2,t} \mathbf{Y}_{1,t}^{-1}$$
3. **隐状态滤波期望漂移信号 $\mathbf{g}_{1,t}$**（Alpha 项，时间有序指数加权）:
   $$\mathbf{g}_{1,t} = \int_t^T :\exp\!\left(\int_t^u (\boldsymbol{\Lambda} + \mathbf{g}_{2,s})(2\mathbf{a})^{-1}\,ds\right): \mathbf{1}_{K\times 1}\,\mathbb{E}[A_u \mid \mathcal{F}_t]\,du$$
4. **子群体均值场交易速率与虚拟库存演化**:
   $$\bar{\boldsymbol{\nu}}_t = (2\mathbf{a})^{-1}\big(\mathbf{g}_{1,t} + \mathbf{g}_{2,t} \bar{\mathbf{q}}_t\big), \qquad \bar{\mathbf{q}}_t = \mathbf{m}_0 + \int_0^t \bar{\boldsymbol{\nu}}_u\,du$$
5. **个体最优交易速率（Theorem 3.9, 核心执行公式）**:
   $$\nu_t^{j,*} = \bar{\nu}_t^k + \frac{1}{2a_k} h_{2,t}^k \big(q_t^{j,\nu^*} - \bar{q}_t^k\big)$$
   其中标量函数（恒 $\le 0$，保证 $|q_t^{j,\nu^*} - \bar{q}_t^k|$ 随时间单调指数衰减）为：
   $$h_{2,t}^k = -2\xi_k \frac{\Psi_k \cosh(-\gamma_k(T-t)) - \xi_k \sinh(-\gamma_k(T-t))}{\xi_k \cosh(-\gamma_k(T-t)) - \Psi_k \sinh(-\gamma_k(T-t))}, \quad \gamma_k = \sqrt{\frac{\phi_k}{a_k}}, \quad \xi_k = \sqrt{\phi_k a_k}$$
6. **$\varepsilon$-Nash 均衡收敛速度（Theorem 4.2）**: 若 $|N_k^{(N)}/N - p_k| = o(\delta_N)$，则偏离最优收益的误差上界为 $o(1/N) + o(\delta_N)$。

*(实盘关键提示：在有限玩家市场中，交易者无法观测真实群体均值 $\bar{\mathbf{q}}_t$，而是在本地维护一条由闭式公式驱动的「虚拟均值场库存」进程 $\bar{\bar{\mathbf{q}}}_t$。)*

---

## 3. 数值模拟与核验（纯跳隐马尔可夫链均值回归模型）

论文**无真实历史市场回测指标**（Sharpe / MDD / PnL / 胜率均**未报告**），仅提供 Section 5 的合成市场数值模拟：

### 3.1 纯跳均值回归价格动力学（Eq. 5.1–5.3）
$$F_t = \alpha (L_t^+ - L_t^-), \qquad \gamma_t^\pm = \sigma + \kappa(\Theta_t - F_t)_\pm, \qquad S_t^\nu = F_t + \lambda \bar{q}_t^{(N)}$$
其中 $\alpha = \$0.01$ 为最小变动价位，$\Theta_t \in \{4.95, 5.05\}$ 为 2 状态连续时间隐马尔可夫链（转移生成矩阵 $\mathbf{C} = \begin{pmatrix}-1 & 1 \\ 1 & -1\end{pmatrix}$，平均一天切换 1 次），$\kappa = 360, \sigma = 120.24, \lambda = \$10^{-3}, F_0 = \$5$。

### 3.2 异质双群体参数（Table 1, $N=30, T=1$）

| 子群体 $k$ | 初始均值 $m_0^k$ | 初始波动 $\bar{\sigma}_0^k$ | 人数 $N_k$ | 终值惩罚 $\Psi_k$ | 运行惩罚 $\phi_k$ | 临时成本 $a_k$ | 典型行为 |
|---:|---:|---:|---:|---:|---:|---:|---|
| $k=1$（清算型） | 100 | 50 | 20 | 100 | $10^{-2}$ | $10^{-4}$ | 风险厌恶高，库存快速收敛至均值场并清零 |
| $k=2$（Alpha 型） | 0 | 50 | 10 | 100 | $10^{-3}$ | $10^{-4}$ | 风险容忍度高，积极基于后验滤波值反向建仓博取切换收益 |

### 3.3 视觉核验原文笔误记录（Page 20–21）
1. Table 1 列出 `N_1=20, N_2=10`，但正文误写为 *"size of sub-population 2 to be twice that of sub-population 1"*（且误把 $\phi_2$ 印为 $\phi_1$）；
2. 正文称 $\Theta_t$ 在 $t=0.5$ 处跳升至 `5.5`，核验 Page 21 Figure 1 黄色阶跃线确认实际为 **5.05**（与状态空间 $\{4.95, 5.05\}$ 一致）；
3. 永久冲击 $\lambda = 10^{-3}$ 设为临时冲击 $a_k = 10^{-4}$ 的 10 倍，与 Cartea-Jaimungal 实证文献一致。
4. **行为发现（Figure 1）**: 交易者仅观测受冲击价格 $S_t$ 即可在 $t=0.5$ 体制切换后准确更新 $\Theta_t$ 后验概率；Alpha 群体在临近收盘时做空幅度小于早期做多幅度（剩余时间越短、再次切换概率越低且强制平仓约束趋紧）。

---

## 4. 跨资产与国内商品/股指/国债期货及 HFT 迁移评估

| 评估维度 | 迁移判定 | 具体映射与改造建议 |
|---|---|---|
| **A 股低频/中频 (`Ashare_LFT`)** | `adapt_needed` | 不适用于低频选股 Alpha，但其 **$\bar{\nu}_t$ 交易速率闭式解**可直接作为 A 股大单拆单执行层（TWAP/VWAP 升级版：根据隐漂移信号 $\hat{A}_t$ 与拥挤度调节执行速率），需加入涨跌停停发与 T+1 限制。 |
| **国内商品/股指/国债期货 (`Futures`)** | `approx_500ms`（可用 500ms 五档快照近似） | **区分明确**：① 理论框架设定为连续时间逐笔价格 $S_t$，精确复现纯跳强度 $\gamma_t^\pm$ 过滤需 **L3 逐笔**或成交 tick；② 但**国内股指（IF/IH/IC/IM）、国债（T/TF/TL）与主力商品期货完全可用 500ms 五档快照近似替代 L3**——用中间价跳动序列与盘口 OFI/加权微价估算隐漂移 $\hat{A}_t$，按离散时间步 $\Delta t = 500\text{ms}$ 前向迭代矩阵 Riccati 方程 $\mathbf{g}_{2,t}$ 与虚拟均值场 $\bar{\mathbf{q}}_t$；③ **不可直接用于无日内数据的日频 CTA**（永久/临时冲击校准与日内平仓 $\Psi_k$ 仅在日内执行尺度有意义）。 |
| **依赖 L3 逐笔受阻项** | 精确纯跳滤波 | 若严格使用论文 Section 5 的单跳计数过程 $L_t^\pm$（假设单瞬间仅跳 1 tick），国内快照聚合并发成交后会丢失逐笔跳跃次数，须改用离散化 Kalman/HMM 或多跳泊松滤波近似。 |
| **高频做市/执行 (`hft_maker`)** | **核心理论基石（极高价值）** | 直接对应状态变量映射：① **最优库存控制**: 将个体偏离修正项 $\frac{1}{2a_k}h_{2,t}^k (q_t - \bar{q}_t^k)$ 与经典 Avellaneda-Stoikov / Cartea-Jaimungal 偏斜项对齐，加入对**全市场同质机构拥挤平仓（均值场 $\bar{\mathbf{q}}_t$）**的预判；② **延迟/撤单**: 若观测到市场发生群体性降杠杆（$\bar{\nu}_t$ 强负），提前后撤被动买单防逆向选择；③ **零推理延迟**: $\mathbf{g}_{2,t}$ 与 $h_{2,t}^k$ 可**离线预计算查表**，线上仅需一次向量点积即可输出毫秒级目标执行速率。 |

---

## 5. 衍生策略/信号/模块卡片清单

已结构化写入 `raw_sources/github/staging/wave_g9_a.jsonl`（共 **4 张**卡片）：

1. `KB_arxiv_1803_04094_01_MFG_RICCATI_G2` — 异质多群体 MFG 非对称矩阵 Riccati 闭式反馈矩阵 $\mathbf{g}_{2,t}$
2. `KB_arxiv_1803_04094_02_MFG_FILTERED_ALPHA_G1` — 隐状态滤波期望漂移时间有序指数加权信号 $\mathbf{g}_{1,t}$
3. `KB_arxiv_1803_04094_03_MFG_INDIV_INV_CONTROL` — 含虚拟均值场库存修正的个体最优交易速率策略 $\nu_t^{j,*}$
4. `KB_arxiv_1803_04094_04_PURE_JUMP_LATENT_OU` — 隐马尔可夫链驱动的纯跳均值回归价格与后验滤波模型
