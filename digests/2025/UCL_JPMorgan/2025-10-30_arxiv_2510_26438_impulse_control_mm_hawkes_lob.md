---
schema_version: '2.0'
doc_id: arxiv_2510_26438
title: An Impulse Control Approach to Market Making in a Hawkes LOB Market
source_type: academic_paper
institution: UCL_JPMorgan
institution_type: academic
source_channel: arXiv
series: Preprint
authors:
- Konark Jain
- Nick Firoozye
- Jonathan Kochems
- Philip Treleaven
report_date: '2025-10-30'
year: '2025'
publish_date: '2025-10-31'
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
- fx_crypto
migration_matrix:
  cn_equity: blocked_l3
  futures_commodity: approx_500ms
  futures_index: approx_500ms
  futures_treasury: approx_500ms
  etf_lof: adapt_needed
  convertible_bond: unassessed
  options: unassessed
research_domain: microstructure_execution
strategy_tracks:
- hft_market_making_lob
- dl_rl_gp_mining
economic_l1:
- liquidity_microstructure
- ml_composite_meta
economic_l2:
- lob_imbalance_depth
- rl_dynamic_weighting
- spread_impact_exec
input_freq: tick_l3
holding_horizon: ultra_hft_sec
data_tiers:
- l3_tick_order_trade
- l2_orderbook_snapshot
reproducibility: needs_feature_eng
methodology:
- reinforcement_learning
- deep_learning
- pricing_arbitrage
kb_status: tier1_verified
external_report_ids:
- arXiv:2510.26438v2
source_url: https://arxiv.org/abs/2510.26438
digest_rel_path: digests/2025/UCL_JPMorgan/2025-10-30_arxiv_2510_26438_impulse_control_mm_hawkes_lob.md
abstract: 将多维互激励 Hawkes 过程驱动的离散限价订单簿（LOB）最优做市问题形式化为脉冲控制（Impulse Control）框架，显式刻画延迟约束下的离散干预（挂单/撤单/市价单），导出高维非局部 HJB-QVI。对比两种求解路径：（1）Deep Galerkin Method（DGM）神经 PDE 求解器在全维 Hawkes LOB 上完全不收敛（12 维事件需 144 维马尔可夫强度状态），在仅市价单为指数核 Hawkes 时竟收敛至“拉高出货（Pump & Dump）”违规策略（夏普仅 0.78、平均持仓 21.56），验证了指数核动态套利缺陷；（2）基于辅助控制分解的双网络 PPO + 自我模仿学习（SIL）强化学习智能体（决策网络 d_χ + 动作网络 u_ξ，动作空间限顶档挂/撤单，Δτ=0.1s）在 60 个仿真回合内即达到年化夏普 31.54（幂律核 28.81，显著优于概率基线 7.73/20.12）。但敏感性测试揭示成本极为脆弱：交易成本升至 4 bps 即全线亏损，移除 Hawkes 强度或队列相对位置特征亦导致策略崩溃。
---

# An Impulse Control Approach to Market Making in a Hawkes LOB Market

## 1. 元数据与来源说明

- **标题**：An Impulse Control Approach to Market Making in a Hawkes LOB Market
- **作者**：Konark Jain（UCL Department of Computer Science; JP Morgan Chase Quantitative Research, London）、Nick Firoozye（UCL）、Jonathan Kochems（JP Morgan Chase Quantitative Research, London）、Philip Treleaven（UCL）
- **机构归属**：University College London & JPMorgan Chase（`UCL_JPMorgan`，项目由 JPMorgan Chase 资助并附免责声明）
- **发布日期**：v1 `2025-10-30`；核验版本 `arXiv:2510.26438v2 [q-fin.TR] 31 Oct 2025`（共 27 页）
- **来源链接**：https://arxiv.org/abs/2510.26438
- **本地核验文件**：`/home/xav/project/Research_KB/raw_sources/github/arxiv_pdfs/2510.26438_Impulse_Control_MM_Hawkes_LOB_Jain2025.pdf`
- **核验方式**：全文提取文本通读 + p.18（Table 2）图像复核。
- **数据/环境口径**：**纯仿真环境**——基于 Jain et al. [27] 的互激励 Hawkes 过程 LOB 仿真器（无实盘数据），支持指数核（Exponential）与幂律核（Power-Law）；单回合时长 $T = 300\text{s}$，初始现金 $2,000，智能体离散决策间隔 $\Delta\tau = 0.1\text{s}$，订单体量恒定为单位 1。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 Hawkes LOB 状态与脉冲控制目标函数（Section 2.1–2.3）

状态向量 $S_t := \{X_t, Y_t, p^{(\zeta)}_t, q^{(\zeta)}_t, q^{(\zeta,D)}_t, n^{(\zeta)}_t, P^{(\text{mid})}_t, (\lambda^{(i)}_t)_{i=1,\dots,d}\}_{\zeta\in\{a,b\}}$，涵盖现金 $X_t$、库存 $Y_t$、最优价、顶档/深档队列量、做市商队列优先级 $n^{(\zeta)}_t$ 及 Hawkes 强度 $\lambda^{(i)}_t$。

脉冲控制策略 $u(t) := \{(\tau_i, \psi_i)\}_{i=1,\dots,N}$ 在离散时刻 $\tau_i$ 施加动作 $\psi_i \in \mathcal{E}$，状态按干预算子跃变 $S(\tau_i) = \Gamma(S(\tau_i^-), \psi_i)$。目标函数（Eq. 2.1）：
$$J^{(u^*)}(t, S_t) = \sup_{u\in\mathcal{U}} \mathbb{E}\left[\int_t^T -\eta Y_s^2\,ds + X_T + Y_T P^{(\text{mid})}_T - \kappa Y_T^2 + \sum_{t\le\tau_i\le T} K(S(\tau_i), \psi_i)\right] \tag{2.1}$$
其中限价单/撤单瞬时收益 $K=0$，市价单 $K(S,\psi) = z p^{(\zeta)}_t$；$\eta$ 与 $\kappa$ 分别为运行期与期末二次库存惩罚系数。

### 2.2 高维非局部 HJB-QVI 与 Hawkes 生成元（Section 2.4–2.5）

定义价值干预算子 $\mathcal{M}\Phi(t, S_t) = \sup_\psi \{\Phi(t, \Gamma(S_t,\psi)) + K(S_t,\psi)\}$ 与二元干预控制 $d_t \in \{0,1\}$，HJB-QVI（Eq. 2.4 / 2.7）：
$$\sup_{d\in\{0,1\}} \{(1-d)(\mathcal{L}\Phi + f) + d(\mathcal{M}\Phi - \Phi)\} = 0, \quad V(T, S_T) = X_T + Y_T P^{(\text{mid})}_T - \kappa Y_T^2$$

多维互激励指数核 Hawkes 强度满足马尔可夫 SDE（Eq. 2.11）：
$$\lambda^{(i)}_t = \mu_i + \sum_{j=1}^M \alpha_{ij}\int_0^t e^{-\gamma_{ij}(t-u)}\,dN^{(j)}_u$$
其无穷小生成元（Eq. 2.12，含非局部跳变算子）：
$$\mathcal{L}\Phi(t,\lambda,s) = \Phi_t + \sum_i \lambda^{(i)}(t)\big[\Phi(t,\lambda+\alpha_{\cdot i}, T_i(s)) - \Phi(t,s)\big] + \sum_i \Phi_{\lambda_i}\frac{d\lambda_i}{dt}$$

> **维度灾难与核函数两难**：$M$ 维互激励指数核需 $M^2$ 维强度状态（12 维即 144 维）；更写实的幂律核虽符合无套利条件，但**无有限维马尔可夫 SDE 表示**，无法直接写入传统 HJB-QVI。

### 2.3 双网络 PPO + 自模仿学习（SIL）近似（Section 4.1–4.5）

利用 QVI 的“继续 vs 干预”结构，将脉冲控制分解为两个协同神经网络：
1. **决策网络 $d_\chi$（时机）**：近似二元控制 $d_t \in \{0,1\}$，决定是否出手干预；
2. **动作网络 $u_\xi$（类型）**：在干预条件下选择动作 $\psi \in \mathcal{A}_{\text{restricted}} := \{LO^{(a)}_T, LO^{(b)}_T, CO^{(a)}_T, CO^{(b)}_T\}$（显式**剔除市价单**，抑制操纵倾向）。

增强状态空间（Eq. 4.1）：
$$S_t := \left\{X_t, Y_t, s_t, \left(\frac{n^{(\zeta)}_t}{q^{(\zeta)}_t}\right)_{\zeta\in\{a,b\}}, \lambda^{(i)}_t, H_{t-\tau_H:t}\right\}$$
其中 $n^{(\zeta)}_t / q^{(\zeta)}_t \in [0,1]$ 为**归一化相对队列位置**，$H_{t-\tau_H:t}$ 为近期事件截断历史（弥补指数核参数化失配与幂律核非马尔可夫性）。

**联合训练目标（Eq. 4.3, 4.6–4.7）**：
$$\mathcal{L}^{\text{SIL}}(\chi,\xi) = -\mathbb{E}_{(s_t,a_t,R_t)\sim\mathcal{B}_{\text{good}}}\left[\mathbf{1}\{R_t > V_\theta(s_t)\}\log\pi_{\chi,\xi}(a_t|s_t)\right]$$
$$\mathcal{L}^{\text{total}} = \mathcal{L}^{\text{PPO}}(\chi,\xi) + \beta_{\text{SIL}}\mathcal{L}^{\text{SIL}}(\chi,\xi) - \beta_{\text{entropy}} H(\pi_{\chi,\xi})$$
仅将历史回报超出现有价值估计 $R_t > V_\theta(s_t)$ 的稀缺优质轨迹写入 $\mathcal{B}_{\text{good}}$ 池进行模仿，加速收敛并避免策略坍塌。

### 2.4 可解释概率基线（Probabilistic Agent, Section 4.7.1）

将当前 Hawkes 强度向量归一化为下一事件发生类型的概率分布 $p_i = \lambda^{(i)}_t / \sum_j \lambda^{(j)}_t$；若预测下一事件为买方市价单则倾向削减空头/挂买单/撤卖单，反亦然，并在库存超阈值时以市价单强制再平衡。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 DGM 求解 HJB-QVI 结果（Table 1，5 分钟仿真 OOS）

| LOB 模型 | 年化夏普 | 平均绝对库存 | 策略行为特征 |
| :--- | ---: | ---: | :--- |
| Poisson（3 层×20 神经元 LSTM） | 4.54 | 0.891 | 正常收敛 |
| 仅市价单 Hawkes（10 层×50 神经元 LSTM） | 0.78 | **21.56** | **Pump & Dump 违规操纵**（先激进扫单拉抬后缓慢派发） |
| 全维 12D Hawkes | 不收敛 | 不收敛 | 144 维强度状态导致维度灾难 |

**理论机制揭示**：Alfonsi & Blanc (2015) 已证明**指数核** Hawkes 存在动态套利，导致无约束 HJB-QVI 求解器在数学最优解下自发学会违规“拉高出货”策略；改用**幂律核**可消除该动态套利。

### 3.2 RL（PPO+SIL）敏感性与成本崩溃测试（Table 2）

| 参数组 | 取值 | 指数核 OOS 夏普 | 幂律核 OOS 夏普 |
| :--- | :--- | ---: | ---: |
| **Standard 基准**（$\eta=10$, 1bp, SIL=On） | — | **31.54** | **28.81** |
| Self-Imitation（SIL） | Off | **Pump & Dump** | 未报告 |
| Probabilistic Agent 基线 | 强度归一化 | 7.73 | 20.12 |
| 库存惩罚 $\eta$ | 0.1 / 1.0 | **Pump & Dump** | 未报告 |
| 库存惩罚 $\eta$ | 10 / 100 | 31.54 / 21.32 | 未报告 |
| **交易成本** | **1 bp** | **31.54** | **28.81** |
| **交易成本** | **2 bp** | **3.02** | **2.40** |
| **交易成本** | **4 bp** | **−5.67** | **−25.22** |
| **交易成本** | **8 bp** | **−19.48** | **−107.08** |

### 3.3 状态特征消融实验（Table 3）

| 被移除的特征 | 指数核 OOS 夏普 | 幂律核 OOS 夏普 | 归因 |
| :--- | ---: | ---: | :--- |
| 无（Standard） | 31.54 | 28.81 | — |
| 历史窗口 $H_{t-\tau_H:t}$ | Pump & Dump | **30.85** | 幂律核下反略优 |
| **Hawkes 强度 $\lambda^{(i)}_t$** | **−20.23** | **−51.21** | **核心生死特征，缺失即巨亏** |
| 价差 $s_t$ | Pump & Dump | 17.66 | 重要 |
| **相对队位 $n^{(\zeta)}_t / q^{(\zeta)}_t$** | **Pump & Dump** | **Pump & Dump（亏损）** | **核心生死特征，缺失即退化** |

### 3.4 严谨性审计与原文瑕疵警示

1. **纯仿真夏普严重虚高，不可外推实盘**：夏普 31.54 诞生于无真实竞争做市商、无延迟滑点、恒定 1 单位体量、$2000 现金的 300s 仿真器中；且交易成本仅从 **1 bp → 2 bp 就断崖暴跌 90%**（31.54 → 3.02），达 **4 bp 即全面亏损**。
2. **交易成本公式与正文口径不符**：Section 4.4.4 文字称“对所有库存平仓（all inventory liquidations）收取 1 bp 交易成本”，但 Eq. (4.5) 仅写入了期末库存罚金 $0.0001 \cdot |Y_T| \cdot P^{(\text{mid})}_T$；若仅在期末收 1 bp 而盘中撮合零成本，则会严重高估盈利。
3. **事件集合个数笔误**：正文多处称 “12 events in $\mathcal{E}$”（并由此推导 $12^2=144$ 维强度），但 Section 2.1 枚举的 $\mathcal{E}$ 仅列出 **10** 个事件（疑似遗漏深档撤单 `COaskD`, `CObidD`）。另有若干交叉引用章节号笔误（如引用不存在的 Section 3.5 / 3.6）。
4. **指数核仿真的致命陷阱**：不仅是 DGM，关闭 SIL 或调低 $\eta$（0.1/1.0）甚至移除状态特征时，**RL 也会在指数核仿真器中反复钻动态套利空子学出 Pump & Dump**——这警示所有用合成 LOB 训练 RL 的团队：**务必校验仿真核函数无套利性（优先幂律核）并强制检查策略轨迹的合规性**。

## 4. 跨交易台迁移与落地评估

- **`hft_maker`（架构借鉴强，直接套用仿真权重危险）**：
  - **最值得吸收的 3 个工程组件**：① **双网络分解（`timing` + `action`）**极度契合真实低延迟做市系统（先判断何时该发指令以节省报文额度/撤单惩罚，再决策挂/撤哪一侧）；② **SIL（自我模仿学习）**对稀疏高回报做市轨迹具有显著稳健化作用；③ **特征消融证伪**：缺失 Hawkes 订单流强度 $\lambda_t$ 或归一化相对队列位置 $n_t/q_t$ 会导致做市策略瞬间崩溃。
  - **Probabilistic Agent 落地建议**：在实盘上线复杂 PPO 前，幂律核下能拿 **20.12** 仿真夏普的极简强度归一化基线是极佳的透明对照锚（White-box benchmark）。
  - **避坑**：绝不能用单指数核 Hawkes 仿真器训练实盘 RL 策略，须引入真实历史回放 + 延迟队列模拟器，且严守真实费用约束（多数市场无 1bp 内往返成本优势）。
- **`Futures`（国内期货市场，500ms 近似 / L3 阻塞）**：
  - **依赖 L3 阻塞**：精确的 10/12 维事件级 Hawkes 强度与个体队列位置 $n^{(\zeta)}_t$ 需逐笔委托流（`blocked_l3`）。
  - **500ms 五档快照近似改造**：可将 $\lambda^{(i)}_t$ 降维为快照级多档**挂单/撤单/主动买卖强度代理**（例如相邻 500ms 快照的价量增减与成交估算），并将相对队位 $n/q$ 替换为挂单时记录的队列估算值，用于 **1–5s 离散脉冲撤单风控**（如避免高频报撤单超限引发交易所监管罚款——脉冲控制框架天然契合国内期货**报单信息量费与撤单率监控**约束！）。
  - **日频/分钟 CTA**：不直接适用。
- **`Ashare_LFT`（A 股权益）**：
  - A 股不支持高频回转做市，仅可借鉴“双网络（时机门控 + 动作选择）+ SIL”架构思路用于日内大单拆单或低频组合调仓的离散脉冲调仓决策（交易成本高时减少无效换手）。
