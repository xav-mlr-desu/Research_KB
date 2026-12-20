---
schema_version: '2.0'
doc_id: paper_bayraktar_2009_illiquid_exec
title: Optimal Trade Execution in Illiquid Markets
source_type: academic_paper
institution: UMich_UCSB
institution_type: academic
source_channel: arXiv q-fin.TR
series: arXiv Preprint
authors:
- Erhan Bayraktar
- Michael Ludkovski
report_date: '2009-02-15'
year: '2009'
publish_date: '2009-02-15'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
applicable_assets:
- equity
- futures_commodity
- futures_index
- futures_treasury
- convertible_bond
- etf_lof
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: approx_500ms
  futures_index: approx_500ms
  futures_treasury: approx_500ms
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: adapt_needed
research_domain: microstructure_execution
strategy_tracks:
- optimal_execution_tca
- hft_market_making_lob
economic_l1:
- liquidity_microstructure
economic_l2:
- spread_impact_exec
- order_flow_ofi_trade
input_freq: tick_l3
holding_horizon: intraday
data_tiers:
- l3_tick_order_trade
- l2_orderbook_snapshot
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: https://arxiv.org/abs/0902.2516
digest_rel_path: digests/2009/UMich_UCSB/2009-02-15_bayraktar_ludkovski_illiquid_execution.md
abstract: 论文在离散到达的对手盘订单流（非连续做市环境，典型对应暗池及非流动市场）下研究有限截止期 $T$ 内的大单最优清算脉冲控制问题，目标是在严格凸价格冲击函数 $F(a)$ 下最小化总执行成本。作者从常强度泊松到达推广至（1）订单规模上限约束的复合泊松过程、（2）完全可观测马尔可夫体制切换流动性、（3）隐马尔可夫（HMM）部分观测贝叶斯信念更新，并推导出幂函数深度下可快速求解的连续近似 ODE 与值函数上下界。在 $k=20, T=1, F(a)=a^2/2$ 三体制算例中，部分观测造成的信息损失在无约束下仅为 1%–2%，在成交量约束下升至 4%–5%。
---

# 非流动市场离散订单流下的最优交易执行

## 1. 元数据与来源说明

| 字段 | 核验内容 |
| :--- | :--- |
| 论文标题 | Optimal Trade Execution in Illiquid Markets |
| 作者 | Erhan Bayraktar, Michael Ludkovski |
| 机构 | Department of Mathematics, University of Michigan；Department of Statistics and Applied Probability, UC Santa Barbara |
| 标识符 | `arXiv:0902.2516v1 [q-fin.TR]` |
| 发表日期 | 2009-02-15（PDF 第 1 页侧栏日期） |
| 核心定位 | 理论脉冲控制建模 + 数值算例（非历史实盘回测，无 Sharpe/收益率报告） |
| 原文链接 | `https://arxiv.org/abs/0902.2516` |
| 本地源文件 | `raw_sources/github/track_a/CTA-Quant-Papers/54_Optimal_Trade_Execution_Illiquid_Bayraktar2009.pdf`（共 25 页） |
| 核验方式 | 全文 `pdftotext` 提取 + 第 1、24 页高分辨率图像复核 Table 1 上下界符号与数值 |

## 2. 核心逻辑、精确公式与实现口径

### 2.1 基础模型：常强度泊松对手盘与脉冲控制（Section 1–2）

不同于 Almgren-Chriss 等假设做市商随时提供连续流动性的扩散模型，本文将交易对手到达刻画为强度 $\lambda$ 的泊松点过程 $N_t$（到达时刻 $\sigma_i$）。交易者需在硬截止期 $T$ 内卖出 $k \in \mathbb{N}_+$ 单位库存，到期剩余库存 $\xi_T$ 必须以单笔大单在公开盘口强平。单笔成交量为 $a$ 的价格冲击成本为严格递增、严格凸函数 $F(a)$（鼓励拆单但受制于无后续对手盘的尾部强平风险）。

最小预期冲击成本值函数定义为：
$$v(k, T) = \inf_{\xi \in \mathcal{A}_k} \mathbb{E}\left[\sum_{i:\sigma_i \le T} F(\xi_{\sigma_i-} - \xi_{\sigma_i}) + F(\xi_T)\right]$$
其中 $\mathcal{A}_k$ 为 $\mathcal{F}^N$-适应、非增、整数值且仅在 $N$ 跳跃时刻跳变的策略集（$\xi_0 = k$）。

**动态规划方程与最优下单量（Eq. 2.1–2.2）**：
$$v(k, T) = \mathbb{E}\left[\min_{a \in \{1,\dots,k\}} \{v(k-a, T-\sigma_1) + F(a)\} \cdot \mathbf{1}_{\{\sigma_1 < T\}} + F(k) \cdot \mathbf{1}_{\{\sigma_1 \ge T\}}\right]$$
$$a(k, T) = \arg\min_{a \in \{1,\dots,k\}} \{v(k-a, T) + F(a)\}$$

**关键解析性质（Proposition 2.1）**：
1. **耦合 ODE 快速求解（Eq. 2.16）**：定义单次交易最大边际收益 $G(k, T) = v(k, T) - \min_{a \in \{0,\dots,k\}} [v(k-a, T) + F(a)]$，则：
   $$\partial_T v(k, T) = -\lambda G(k, T) < 0$$
2. **结构性单调与单位步长跳跃**：
   - $k \mapsto v(k, T)$ 递增且离散凸；$T \mapsto v(k, T)$ 递减且凸；
   - $k \mapsto a(k, T)$ 非减且每次仅跳跃 **1 个单位**（$a(k+1, T) \le a(k, T) + 1$）；
   - $T \mapsto a(k, T)$ 非增右连续，满足 $a(k, 0) = \lfloor k/2 \rfloor$ 与 $\lim_{T\to\infty} a(k, T) = 1$；存在严格分离的临界时间阈值 $t_{(k,i)}$ 使得当 $t_{(k,i+1)} < T \le t_{(k,i)}$ 时 $a(k,T) = i$。
   - **时间-强度尺度不变性（Corollary 2.15）**：$v(k, T; \lambda) = v(k, \alpha T; \lambda / \alpha)$。
   - 由于每步 $a(k, T+h) \in \{a(k,T), a(k,T)-1\}$，在时间网格上仅需一次比较即可高效推进。
3. **可快速蒙特卡洛计算的紧上下界（Lemmas 2.1–2.2）**：
   - 先知下界（允许非整数均分）：
     $$\underline{v}(k, T) = \sum_{n < k-1} F\left(\frac{k}{n+1}\right)\mathbb{P}(N(T)=n) + k F(1)\mathbb{P}(N(T) \ge k-1)$$
   - 常批量上界（最优固定单量 $c^*$）：
     $$\bar{v}(k, T) = \min_{c \in \mathbb{N}_+} \left\{ \left(\lfloor k/c \rfloor F(c) + F(k - c\lfloor k/c \rfloor)\right)\mathbb{P}(N(T) \ge \lfloor k/c \rfloor) + \sum_{n=0}^{\lfloor k/c \rfloor - 1} (n F(c) + F(k - nc))\mathbb{P}(N(T)=n) \right\}$$

### 2.2 三大核心扩展（Section 3）

1. **对手盘规模上限约束（复合泊松过程，Section 3.1）**：
   每笔到达附带随机规模 $Y_i \sim \nu$，约束单次成交 $0 \le \xi_{\sigma_i-} - \xi_{\sigma_i} \le Y_i$。Proposition 3.1 证明最优策略仍为“先挂出理想目标量 $\tilde{a}(k, T)$，再按对手盘容量尽数部分成交（$\tilde{a} \wedge Y_1$）”，ODE 修正为：
   $$\partial_T \tilde{v}(k, T) = -\lambda \left( \tilde{v}(k, T) - [\tilde{v}(k-\tilde{a}, T) + F(\tilde{a})]\nu[\tilde{a}, \infty) + \sum_{y=1}^{\tilde{a}} \nu(y)[\tilde{v}(k-y, T) + F(y)] \right)$$
   （注：与原式符号一致，且相比无约束情况交易者会**略微提前放大挂单量**以防范未来缺乏大单对手。）

2. **完全可观测马尔可夫体制切换（Section 3.2）**：
   流动性状态 $M_t \in E = \{1,\dots,m\}$ 服从生成元矩阵 $Q = (q_{ij})$ 的连续时间马尔可夫链，各体制对应 $(\lambda_i, \nu_i)$。HJB 方程（Lemma 3.1）：
   $$\partial_T v(k, T; i) = -\lambda_i G(k, T; i) + \sum_{j \in E \setminus \{i\}} q_{ij}\left(v(k, T; j) - v(k, T; i)\right)$$

3. **部分可观测隐马尔可夫（HMM）贝叶斯过滤（Section 3.3）**：
   交易者无法直接观测 $M_t$，仅能基于历史订单到达时刻与规模更新状态后验信念 $\Pi_i(t) = \mathbb{P}_{\vec{\pi}}(M_t = i \mid \mathcal{F}_t^N) \in D$（单形空间）：
   - **无订单到达的静默期内（Eq. 3.11–3.12）**：定义 $\vec{m}(t, \vec{\pi}) = \vec{\pi} \cdot e^{t(Q - \Lambda)}$（$\Lambda = \operatorname{diag}(\lambda_1,\dots,\lambda_m)$），则信念连续向低流动性状态漂移：
     $$\Pi_i(t+u) = \frac{m_i(u, \Pi(t))}{\sum_{j \in E} m_j(u, \Pi(t))}$$
   - **观察到规模为 $Y_\ell$ 的新订单到达时（Eq. 3.13）**：贝叶斯离散跳变更新：
     $$\Pi_i(\sigma_\ell) = \frac{\lambda_i \nu_i(Y_\ell)\Pi_i(\sigma_\ell-)}{\sum_{j \in E} \lambda_j \nu_j(Y_\ell)\Pi_j(\sigma_\ell-)}$$
   - 当交易者认为进入“低流动性”概率增大时，会主动放大单笔卖单量以防期末强平损失。

4. **幂函数冲击深度连续近似 ODE（Section 3.4，Corollary 3.6）**：
   当放开整数约束且深度满足幂函数 $F(x) = x^\gamma$（$\gamma > 1$）时，值函数具尺度分解 $\hat{u}(x, T) = x^\gamma u(T)$，最优清算**比例** $a(T) = a(k,T)/k$ 直接满足一维标量 ODE（初值 $a(0) = 1/2$）：
   $$\partial_T u(T) = \lambda u(T)\left(\frac{1}{[1 + u(T)^{1/(\gamma-1)}]^{\gamma-1}} - 1\right), \quad u(0)=1$$
   $$a(T) = \frac{u(T)^{1/(\gamma-1)}}{1 + u(T)^{1/(\gamma-1)}}, \qquad \partial_T a(T) = \frac{\lambda}{\gamma-1}a(T)(1-a(T))\left((1-a(T))^{\gamma-1} - 1\right) < 0$$
   作者指出即使 $k \ge 20$，该连续近似也非常精准。

### 2.3 核验数值算例（Section 4，Table 1）

参数设定：$T = 1$，$k = 20$，二次冲击成本 $F(a) = a^2/2$；三体制 `E = {High, Med, Low}`，生成元
$$Q = \begin{pmatrix} -2 & 2 & 0 \\ 1 & -4 & 3 \\ 0 & 2 & -2 \end{pmatrix}$$
到达强度 $\vec{\lambda} = [3, 3, 1]$，零截断泊松订单规模均值 $\vec{\mu} = [8, 4, 4]$。HMM 网格离散步长 $\Delta t = 0.01$。

| 观测模式 | 初始状态 / 先验 $\Pi_0$ | 下界 $\underline{v}$ | 无约束最优 $v$ | 容量约束最优 $\tilde{v}$ | 上界 $\bar{v}$ |
| :--- | :--- | :---: | :---: | :---: | :---: |
| 完全可观测 | $i = 1$ (High) | 73.16 | 77.80 | 83.54 | 83.31 |
| 完全可观测 | $i = 2$ (Med) | 84.26 | 88.36 | 98.97 | 93.50 |
| 完全可观测 | $i = 3$ (Low) | 98.94 | 102.22 | 114.25 | 107.11 |
| 部分可观测 | $(1, 0, 0)$ | 73.16 | 78.70 | 86.20 | 83.31 |
| 部分可观测 | $(0, 1, 0)$ | 84.26 | 90.49 | 103.14 | 93.50 |
| 部分可观测 | $(0, 0, 1)$ | 98.94 | 103.03 | 119.05 | 107.11 |
| 部分可观测 | $(1/3, 1/3, 1/3)$ | 85.46 | 89.21 | 102.73 | 94.64 |

- **核心定量发现**：无约束下隐藏流动性状态造成的信息成本仅约 **1%–2%**（在高低体制过渡态 `Med` 最大）；叠加成交量上限约束后信息成本放大至 **4%–5%**；上下界相对差约 **10%–15%**（注：约束值 $\tilde{v}$ 可略超无约束固定批量上界 $\bar{v}$）。

### 2.4 关键审阅警示（Caveats）

1. **纯理论模型，无实盘资产漂移与数据校准**：模型假设资产中间价无漂移、无波动率风险厌恶（未计入持仓延迟的价格下行风险），且未在真实暗池/股票逐笔数据上做样本外实证回测。
2. **冲击函数外生且静态**：实际限价盘口存在短暂冲击后的弹性恢复（Resilience，如 Obizhaeva-Wang）及大单拆单导致的信息泄漏（对手盘观察到连续卖单后改变到达强度 $\lambda$）。
3. **单一交易场所假设**：未建模暗池与公开限价订单簿（LOB）之间的同步路由分配及价格延迟问题（作者在结论中讨论了独立泊松叠加的情形）。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)

- **不作为选股 Alpha，而作为执行层/冲击成本估算器**：A 股微盘股、低流动性可转债或公募大额建仓/减仓时，面对稀疏成交与硬截止期（如尾盘集合竞价或调仓窗口），可将 **Corollary 3.6 的连续近似 ODE** 作为比静态 TWAP 更优的动态清算比例参考曲线，按近期实测成交到达率 $\hat{\lambda}_t$ 动态调节单笔挂单比例。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)

- **可直接用于分钟/日频 CTA**：不适合直接做方向性 CTA 策略；但其 **HMM 流动性状态信念 $\Pi(t)$** 可用作日频/分钟频冷门商品品种（或远月合约、国债期货 TF/T 换月期）的**流动性枯竭预警因子**（当静默时间变长导致低流动性概率飙升时，自动收缩仓位上限或提前移仓）。
- **可用 500ms 五档快照近似替代 L3**：可将 500ms 快照间成交笔数增量/挂单量变化近似视作离散复合泊松到达 $(N_t, Y_t)$，校准三体制 $(\lambda_i, \mu_i, Q)$ 后实时递推 $\Pi(t)$，适用于国内商品期货与股指期货主力/次主力合约大单拆单。
- **依赖逐笔委托无法直接复现**：精确刻画单笔对手盘规模分布 $\nu(y)$ 与精确到达间隔 $\sigma_i$（尤其是大宗撮合/暗池/OTC 期权做市询价）仍依赖逐笔成交/委托流（L3/MBO）。

### 3.3 高频做市/执行 (`hft_maker`)

- **直接对应的核心场景**：
  - **状态变量映射**：剩余待清仓量 $k$ = 做市商当前净库存 $|q_t|$；剩余期限 $T$ = 风险窗口/收市前强平倒计时；对手盘流 $(\lambda, \nu)$ = 同侧主动成交到达强度与单笔规模分布；$\Pi(t)$ = 实时贝叶斯隐含流动性体制信念（静默期自动向低流动性状态漂移，避免在流动性抽干前过度捂单）。
  - **延迟/撤单/库存控制映射**：当库存较高且剩余时间接近临界阈值 $t_{(k,i)}$ 或 $\Pi_{\text{Low}}(t)$ 上升时，做市商应逐级放大挂单量（步长 1）或主动吃单降低尾盘冲击风险。实盘需在 $F(a)$ 中补入波动率库存惩罚项 $\frac{1}{2}\gamma \sigma^2 q_t^2$ 与临时/永久冲击衰减。

### 3.4 可直接落地的候选因子/信号表达式清单

1. **连续近似最优清算比例 ODE（二次冲击 $\gamma=2$）**：
   `du/dT = -lambda * u(T)**2 / (1 + u(T)); u(0) = 1` $\implies$ 解析可积得 `a_frac(T) = u(T) / (1 + u(T))`（单次按剩余库存 $k \cdot a_{\text{frac}}(T)$ 挂单）。
2. **隐马尔可夫流动性信念连续漂移更新（静默期 $\Delta t$）**：
   `m = pi_prev @ expm((Q - diag(lam)) * dt); pi_curr = m / m.sum()`
3. **隐马尔可夫流动性信念到达跳变更新（观测成交量 $y$）**：
   `w = lam * nu_prob(y) * pi_curr; pi_post = w / w.sum()`（其中 `pi_post[Low]` 可直接作为流动性枯竭风险信号）。
4. **先知成本下界/常批量上界快速估计算子**：
   用于回测/TCA 快速评估某非流动合约在 $[0, T]$ 内拆单清算的理论冲击成本区间 $[\underline{v}, \bar{v}]$。
