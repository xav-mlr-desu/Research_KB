---
schema_version: '2.0'
doc_id: arxiv_2507_06345
title: Reinforcement Learning for Trade Execution with Market and Limit Orders
source_type: academic_paper
institution: ETH_Zurich
institution_type: academic
source_channel: arXiv
series: Preprint
authors:
- Patrick Cheridito
- Moritz Weiss
report_date: '2025-07-08'
year: '2025'
publish_date: '2026-01-26'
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
- etf_lof
- fx_crypto
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: approx_500ms
  futures_index: approx_500ms
  futures_treasury: approx_500ms
  etf_lof: adapt_needed
  convertible_bond: unassessed
  options: unassessed
research_domain: microstructure_execution
strategy_tracks:
- optimal_execution_tca
- dl_rl_gp_mining
economic_l1:
- liquidity_microstructure
- ml_composite_meta
economic_l2:
- spread_impact_exec
- lob_imbalance_depth
- rl_dynamic_weighting
- order_flow_ofi_trade
input_freq: tick_l3
holding_horizon: intraday
data_tiers:
- l3_tick_order_trade
- l2_orderbook_snapshot
reproducibility: needs_feature_eng
methodology:
- reinforcement_learning
- deep_learning
kb_status: tier1_verified
external_report_ids:
- arXiv:2507.06345v2
source_url: https://arxiv.org/abs/2507.06345
digest_rel_path: digests/2025/ETH_Zurich/2025-07-08_arxiv_2507_06345_rl_execution_market_limit.md
abstract: 提出面向全限价订单簿（LOB）最优执行的 Logistic-Normal Actor-Critic 强化学习框架（开源代码），将每步市价单、多档限价单与场外留存仓位的联合决策建模为单纯形 S_K 上的随机分配问题。借助 logistic 变换的双射性质，导出无需 Jacobian 修正的精确策略梯度 ∇_θ log π_θ(a|s) = ∇_θ log φ_θ(h^{-1}(a)|s)，兼顾直接与间接市场冲击的多智能体 LOB 仿真（噪声 + 失衡反应战术 + TWAP 战略三类交易者，T=150s/300s、Δt=15s/30s、20/60 单位大单占比 20%–60%）中全面战胜 SL、TWAP 与多数情形下的 Dirichlet RL 基线。特征消融表明五档盘口量（尤其指数阻尼加权失衡）是最关键信息，战略大单存在下订单流与自身队列位置信息显著提振执行收益（较 TWAP 提升 0.9–1.68 ticks/lot）。
---

# Reinforcement Learning for Trade Execution with Market and Limit Orders

## 1. 元数据与来源说明

- **标题**：Reinforcement Learning for Trade Execution with Market and Limit Orders
- **作者**：Patrick Cheridito、Moritz Weiss（Department of Mathematics, ETH Zurich, Switzerland）
- **机构归属**：ETH Zurich（`ETH_Zurich`，瑞士 NSF Grant 10003723 资助）
- **发布日期**：v1 `2025-07-08`；核验版本 `arXiv:2507.06345v2 [q-fin.TR] 26 Jan 2026`（共 34 页）
- **来源链接**：https://arxiv.org/abs/2507.06345
- **开源代码**：https://github.com/moritzweiss/rlte
- **本地核验文件**：`/home/xav/project/Research_KB/raw_sources/github/arxiv_pdfs/2507.06345_RL_Execution_Market_Limit_Cheridito2025.pdf`
- **核验方式**：全文提取文本通读 + p.15（Table 1 与 Fig. 4）图像复核。
- **问题设定**：在 $[0, T]$ 内以离散决策步 $t_n = n\Delta t$（主实验 $T=150\text{s}, \Delta t=15\text{s}, N=10$；长周期实验 $T=300\text{s}, \Delta t=30\text{s}$）清仓 $M$ 手（小单 20 手 ≈ 区间总成交量 **20%**；大单 60 手 ≈ **60%**），期末未成交强制市价平仓。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 状态空间、单纯形动作空间与队列保护规则（Section 3.1–3.2）

- **市场公开状态（Market States）**：最优买卖价 $p^b(t), p^a(t)$；前 $K-1$ 档深度量 $(v^{b,1..K-1}, v^{a,1..K-1})$（主实验 $K=6$，观察 5 档）；区间内归一化净订单流：
  - 市价单流 $\Delta M(t)$（买 − 卖）/ 总市价成交量 $\in [-1,1]$
  - 限价单流 $\Delta L(t)$（买 − 卖）/ 总限价挂单量 $\in [-1,1]$
  - 撤单流 $\Delta C(t)$（卖撤 − 买撤）/ 总撤单量 $\in [-1,1]$
  - 中间价漂移 $\Delta p(t) = (p(t) - p(t-\Delta t))/p(t-\Delta t)$
- **私有状态（Private States）**：归一化时间 $t/T$、剩余库存 $M(t)/M$、在途挂单数 $m(t)/M(t)$、每笔活动挂单的价位档次与队列位置 $(l_i(t), q^i(t))$（按价位和队列归一化，并附加每档仓位占比向量 $\gamma(t)$ 加速收敛）。
- **单纯形动作空间 $S_K$**：
  $$S_K = \left\{a = (a_0, a_1, \dots, a_K) : \sum_{k=0}^K a_k = 1,\; a_k \ge 0\right\}$$
  - $a_0$：剩余库存中发**市价单**的比例；
  - $a_k\;(k=1,\dots,K-1)$：挂限价单于买一上方 $k$ 个 tick（即 1-tick 价差时对应卖一至卖五）的比例；
  - $a_K$：**留存场外不挂单**的比例（避免过早暴露大单招致逆向狙击）。
  - **队列保护机制**：再平衡时仅在需要缩减某档位时才撤单，且**优先撤销该档队尾（队列位置最差）的挂单**。
- **归一化实施缺口奖励（Normalized Implementation Shortfall, Eq. 3）**：
  $$r(s_n, a_n) = \frac{\bar{r}(s_n, a_n) - \gamma_n p^b(0)}{M}, \quad J(\pi) = \frac{1}{M}\mathbb{E}\left[\sum_{n=0}^{N-1} \bar{r}(s_n, a_n)\right] - p^b(0)$$
  衡量相对初始买一价每手平均多卖出的 tick 数。

### 2.2 Logistic-Normal Actor-Critic 精确策略梯度（Section 4.2–4.4）

区别于不可逆的 softmax 或难以收敛的 Dirichlet 参数化，引入双射 logistic 变换 $h: \mathbb{R}^K \to S_K$ 及其逆映射 $h^{-1}$：
$$a_k = \frac{e^{x_k}}{1 + \sum_{l=0}^{K-1} e^{x_l}}\;(k=0,\dots,K-1), \quad a_K = \frac{1}{1 + \sum_{l=0}^{K-1} e^{x_l}}, \quad x_k = \log\left(\frac{a_k}{a_K}\right)$$
密度函数 $\pi_\theta(a|s) = \frac{1}{(2\pi)^K |\Sigma|^{1/2}\prod_{k=0}^K a_k}\exp\left(-\frac{1}{2}(h^{-1}(a)-\mu_\theta)^\top \Sigma^{-1}(h^{-1}(a)-\mu_\theta)\right)$（注：原文 Eq. (7) 分母写成 $(2\pi)^K$ 而标准 $K$ 维正态为 $(2\pi)^{K/2}$，不影响梯度）。

因归一化项与 $\theta$ 无关，导出精确无偏策略梯度（Eq. 8–9）：
$$\nabla_\theta \log \pi_\theta(a|s) = \nabla_\theta \log \phi_\theta(h^{-1}(a)|s)$$
$$\nabla_\theta J(\pi_\theta) = \mathbb{E}_{x\sim\phi_\theta,\,s_0\sim\rho}\left[\sum_{n=0}^{N-1} A^{\pi_\theta}(s_n, h(x_n))\nabla_\theta \log \phi_\theta(x_n|s_n)\right] \tag{9}$$

- **关键训练工程设计**：
  - **初始化偏置**：输出层权重近零（gain $10^{-5}$），偏置 $b = (-1,\dots,-1) \in \mathbb{R}^K$，使初期优先选择 $a_K$（场外观望），确保早周期能观察到完整至 $T$ 的轨迹、避免局部最优。
  - **方差退火**：$\Sigma_i = \sigma_i I_K$，线性从 $\sigma_{\text{init}}=1.0$ 退火至 $\sigma_{\text{final}}=0.1$（$H=400$ 迭代，每批并行 128 环境 × 10 = $\tau=1,280$ 轨迹，Adam lr = 0.0005，$\lambda_{\text{GAE}}=1$）；评估时采用确定性动作 $h(\mu_\theta)$。
  - **网络结构**：Actor 与 Critic 为独立两层 MLP（128 节点，`tanh` 激活），无 PPO clip。

### 2.3 三类交易者交互 LOB 仿真环境（Section 5）

解决历史数据回放“无法模拟间接市场冲击”的根本缺陷，含：
1. **Noise traders**：基于 Abergel & Jedidi (2013) 泊松到达（撤单强度放大 100 倍以缩小队列加速仿真），$\lambda^M = 0.1237$；
2. **Tactical traders（失衡反应者，引入间接冲击）**：定义指数阻尼加权深度失衡：
   $$V^b = \sum_{k=1}^D v^{b,k} e^{-c(k-1)}, \quad V^a = \sum_{k=1}^D v^{a,k} e^{-c(k-1)}, \quad I = \frac{V^b - V^a}{V^b + V^a} \quad (c = 0.65)$$
   按 $d_M I^+$ / $d_M I^-$ 等强度（$d_M = d_{L,k} = d_{C,k} = 2$）顺失衡发市价/限价/撤单；
3. **Strategic trader（引入单边趋势漂移）**：随机多/空方向，每 3s 发 1 手市价单与 2 手买一/卖一限价单。

> **冲击实验发现（Fig. 3）**：在含战术交易者市场中，挂出 **60 手限价单**会造成极强的**间接逆向冲击**（失衡诱发战术方疯狂反向砸盘），甚至超过小体量市价单冲击！

## 3. 实证数据口径、关键指标与审计警示

### 3.1 主实验结果对比（Table 1，$T=150\text{s}, \Delta t=15\text{s}$, 10,000 次 OOS 仿真，单位：ticks/lot）

| 市场环境 | 手数 | E[SL] (σ) | E[TWAP] (σ) | E[DR] (σ) | **E[LN] (σ)** | LN 相对 TWAP 改善 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Noise | 20 | 0.52 (1.19) | −0.06 (0.94) | 0.21 (0.76) | **0.61** (1.03) | +0.67 ticks |
| Noise | 60 | −1.09 (1.34) | −1.40 (0.98) | **−0.71** (1.00) | −0.72 (0.90) | +0.68 ticks |
| Noise & Tactical | 20 | 0.10 (1.43) | 0.48 (0.68) | 0.73 (0.65) | **0.81** (0.64) | +0.33 ticks |
| Noise & Tactical | 60 | −3.36 (0.99) | −0.96 (0.95) | **−0.23** (0.65) | −0.25 (0.67) | +0.71 ticks |
| Noise & Tactical & Strategic | 20 | −1.64 (2.95) | −0.36 (3.03) | 1.06 (2.24) | **1.13** (2.08) | +1.49 ticks |
| Noise & Tactical & Strategic | 60 | −2.51 (3.67) | −1.45 (3.46) | 0.03 (1.97) | **0.23** (2.15) | **+1.68 ticks** |

- **SL（Submit & Leave）**：含战术交易者时 60 手巨亏 **−3.36 ticks**（直接暴露巨单引爆反向跟随）。
- **方差对比**：LN 在多数环境下亦显著低于启发式基线（如含战略交易者 20/60 手时 σ 从 3.03/3.46 降至 2.08/2.15）。
- **学习到的自适应行为（Fig. 6–7）**：无战术者时激进挂 $a_1/a_2$；有战术者时 60 手大单大量分配至 **$a_5/a_6$（深档或场外留存）** 避免惊动盘口；有战略者时，监测到对方抛压即以 **$a_0$（市价单）** 抢跑止损，对方买入时切至 **$a_5/a_6$** 耐心等高价！

### 3.2 长周期 $T=300\text{s}$ 扩展与特征消融（Table 10 & Table 11）

- **$T=300\text{s}, \Delta t=30\text{s}$（Table 10，LN 全场 6 行全部第一）**：Noise & Tactical & Strategic 下大单（注：标题 120 手）E[LN] = **+0.26** vs DR **−1.35** / TWAP **−3.42** / SL **−3.96**；小单（40 手）E[LN] = **+2.32** vs DR **+1.62** / TWAP **−1.09**。
- **特征消融（Table 11，$T=150\text{s}$）**：

| 市场环境 | 手数 | LN-D（去订单流与漂移） | LN-V（去盘口深度量） | LN-O（去自身档位与队位） | LN（全特征） |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Noise | 20 | 0.61 | **0.38** | 0.61 | **0.61** |
| Noise | 60 | −0.79 | −0.73 | −0.77 | **−0.72** |
| Noise & Tactical | 20 | 0.76 | **0.58** | 0.78 | **0.81** |
| Noise & Tactical | 60 | −0.25 | **−0.36** | **−0.23** | −0.25 |
| Noise & Tactical & Strategic | 20 | 0.99 | **0.69** | 1.09 | **1.13** |
| Noise & Tactical & Strategic | 60 | **0.00** | 0.11 | 0.10 | **0.23** |

**特征重要性排序**：① **五档盘口量（`v_b, v_a`）最重要**（即便在战略趋势市移除亦令 20 手从 1.13 暴跌至 0.69）；② **订单流失衡与价格漂移（`ΔM, ΔL, ΔC, Δp`）次之**（战略市 60 手移除后从 +0.23 跌至 0.00）；③ **自身队列位置（`l_i, q^i`）仅在战略趋势市显著重要**（60 手移除后从 +0.23 跌至 +0.10）。

- **计算开销**：单配置在 128 核 EPYC + RTX 4090 上训练耗时约 **1 小时 28 分 至 1 小时 55 分**（Table 7）。

### 3.3 审计警示与原文瑕疵

1. **未包含显式手续费/返佣差异**：收益度量完全基于相对初始买一价的 tick 差，**未对 $a_0$ 市价单加收 taker 费或对 $a_1$ 限价单计入 maker 返佣**；若引入真实市场 taker/maker 费差，最优分配会向被动档位显著倾斜。
2. **纯合成泊松仿真、零实盘校验**：风格化市场假设价格极少波动超 5 ticks、无波动率聚集（非 Hawkes）、无隐藏单/冰山单；且单次成交体量相对总成交占比 20%–60% 偏极高。
3. **Table 10 标签笔误 & Eq. (7) 常数笔误**：Table 10 标题与正文均注明测试 **40 与 120 手**，但表格 `#Lots` 列误印为 `20` 与 `60`；Eq. (7) 分母多写平方根 $(2\pi)^K$（应为 $(2\pi)^{K/2}$），不影响策略梯度。
4. **未设置风险厌恶惩罚**：训练目标纯最大化期望收益（未惩罚 σ），高方差策略依赖后期手工评估挑选。

## 4. 跨交易台迁移与落地评估

- **`Futures`（国内期货市场，500ms 五档快照高度契合）**：
  - **500ms 五档快照近似友好（`approx_500ms`）**：本文决策周期长达 **15s–30s**（而非微秒/毫秒），状态空间恰好只需 **5 档盘口深度量**（$K-1=5$ 与国内 CTP 五档行情天然 1:1 匹配！）；`ΔM`（净主动成交）、`ΔL`/`ΔC`（可由五档快照增量差分近似）及指数阻尼五档加权失衡 `I`（$c=0.65$）均**无需 L3 逐笔**即可实时计算。
  - **核心落地场景**：大单母单切片后的 **150s–300s 微观子单执行引擎（Optimal Execution）**，取代死板 TWAP/一次性挂卖一；尤其在国内商品/股指期货高参与率（>15% 区间成交量）场景下，“将大单保留在场外 $a_K$ 防止诱发其他高频失衡跟随者砸盘”的机制极度写实。
  - **改造必做项**：① 奖励函数加入**真实平今/平昨/双边手续费差**与 **CVaR/方差风险惩罚**；② 用实盘 500ms 回放 + 实测冲击模型（Almgren-Chriss / 指数衰减瞬态冲击）替代纯泊松噪声环境；③ 精确队位 `q^i` 在 500ms 下改用成交消耗估算队列位置近似（消融表 Table 11 已证明在非极强单边市丢失队位特征损失很小）。
- **`hft_maker`（方法论可复用）**：
  - **Logistic-Normal 单纯形策略参数化**是极佳的通用工具：凡涉及多价位挂单比例分配（报价梯队 skewing + 留存仓位 + 对冲吃单比例），均可用双射变换直接替换 softmax/Dirichlet，获得精确低方差策略梯度；“初始化 bias 倾向观望 $a_K$ + 线性方差退火”可直接复用。
- **`Ashare_LFT`（A 股机构执行算法）**：
  - **可直接借鉴至 A 股 TWAP/VWAP 智能挂单层**（$\Delta t=15\text{s}-30\text{s}$ 与 A 股 3s Level-2 快照频率高度匹配）：A 股 5 档盘口深度量 + 撤单流特征完备，只需在动作空间与奖励函数中加入 **T+1、最小 100 股整手、印花税与佣金**约束。对于日频选股信号本身无直接 Alpha 贡献，但能显著降低大资金调仓实施缺口（IS）。
