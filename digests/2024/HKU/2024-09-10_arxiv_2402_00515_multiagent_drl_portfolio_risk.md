---
schema_version: '2.0'
doc_id: arxiv_2402_00515
title: Developing A Multi-Agent and Self-Adaptive Framework with Deep Reinforcement Learning for Dynamic Portfolio Risk Management
source_type: academic_paper
institution: HKU
institution_type: academic
source_channel: arXiv / AAMAS 2024
series: AAMAS 2024 Multi-Agent Portfolio Risk
authors:
- Zhenglong Li
- Vincent Tam
- Kwan L. Yeung
report_date: '2024-09-10'
year: '2024'
publish_date: '2024-05-06'
content_genre: overseas_digest
curation_tier: tier1_chart_verified
is_overseas_translation: true
market_region: us_global
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- futures_index
- multi_asset
migration_matrix:
  cn_equity: direct
  futures_commodity: adapt_needed
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: portfolio_risk
strategy_tracks:
- dl_rl_gp_mining
- allweather_risk_parity
economic_l1:
- ml_composite_meta
- volatility_higher_moments
economic_l2:
- rl_dynamic_weighting
- realized_vol_idiosyncratic
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- reinforcement_learning
- deep_learning
- convex_portfolio_opt
kb_status: tier1_verified
external_report_ids: []
source_url: https://arxiv.org/abs/2402.00515
digest_rel_path: digests/2024/HKU/2024-09-10_arxiv_2402_00515_multiagent_drl_portfolio_risk.md
abstract: 香港大学（HKU）发表于 AAMAS 2024 的多智能体自适应组合风险管理框架 MASA（arXiv:2402.00515v4）。通过松耦合流水线整合三个协同模块：① TD3 智能体最大化对数收益并结合 Jensen-Shannon 散度动作引导奖励；② 主动式市场观察者（DC 方向变化 / MLP / LSTM）输出市场趋势向量 v_m 与动态风险边界 σ_s；③ 二次规划约束求解器输出权重微调向量 a_Ctrl，合成最终多头满仓权重 a_Final = a_RL + a_Ctrl。在 2013.09–2023.08 的 CSI 300、DJIA、S&P 500 前 10 大市值股票（后 3 年样本外）测试中，MASA 全面击败 CRP/EG/OLMAR/PAMR/CORN/RMR/EIIE/PPN/RAT/TD3-Profit：CSI 300 上 MASA-MLP 年化 8.87% / Sharpe 0.27 / MDD 31.78%，DJIA 上 MASA-DC 年化 15.52% / Sharpe 0.80 / MDD 16.21%，S&P 500 上 MASA-MLP 年化 22.49% / Sharpe 0.92 / MDD 26.50%。注意：论文未明确建模交易费用与滑点。
---

# MASA：面向动态组合风险管理的多智能体自适应深度强化学习框架（Li, Tam & Yeung, 2024）

## 1. 元数据与原件溯源

- **原文标题**: Developing A Multi-Agent and Self-Adaptive Framework with Deep Reinforcement Learning for Dynamic Portfolio Risk Management
- **作者**: Zhenglong Li（`lzlong@hku.hk`）、Vincent Tam（`vtam@eee.hku.hk`）、Kwan L. Yeung（`kyeung@eee.hku.hk`）
- **机构**: The University of Hong Kong（香港大学）
- **发表会议与版本**: Proc. of the 23rd International Conference on Autonomous Agents and Multiagent Systems (**AAMAS 2024**), Auckland, May 6–10, 2024；`arXiv:2402.00515v4 [q-fin.PM]`，2024-09-10（共 9 页）
- **原件路径与校验**: `track_a/CTA-Quant-Papers/96_Multi_Agent_DRL_Portfolio_Risk_Li2024.pdf`（已完整提取全文，无公式/数字截断；核验 Table 1 与 Table 2）
- **实验数据集**: 覆盖 **2013-09 至 2023-08**（前 5 年训练、中间 2 年验证、最后 **3 年样本外测试**），选取 **CSI 300（沪深 300）、DJIA（道琼斯工业平均指数）、S&P 500（标普 500）** 按市值排名的**前 10 大成分股**（另在扩展性实验中验证 DJIA/S&P 500 的 20 股与 30 股组合）
- **外部链接**: [https://arxiv.org/abs/2402.00515](https://arxiv.org/abs/2402.00515)

---

## 2. 端到端策略架构、交易规则与精确数学公式

单智能体 DRL 组合优化常在剧烈波动市场中过度偏向收益最大化而忽视下行风险。**MASA（Multi-Agent and Self-Adaptive）** 采用**松耦合流水线（loosely-coupled pipelining）**架构解耦收益追求与风险控制，即使单一模块失效系统仍可降级运行。

### 2.1 组合约束与风险度量定义（Section 2.3）
- **多头满仓权重约束**（无杠杆、无做空）:
  $$C_t = \sum_{i=1}^N a_{t,i} p_{t,i}^c, \qquad \forall a_{t,i} \in \mathbf{A}_t:\; a_{t,i} \ge 0,\quad \sum_{i=1}^N a_{t,i} = 1$$
- **短期组合风险（基于 Markowitz 协方差分解）**:
  $$\sigma_{p,t} = \sigma_\beta + \sigma_{\alpha,t}, \qquad \sigma_{\alpha,t} = \sqrt{\mathbf{A}_t^\top \Sigma_k \mathbf{A}_t} = \|\Sigma_k \mathbf{A}_t\|_2$$
  *(注：论文 Eq. 3 原文将 $\|\Sigma_k^{1/2} \mathbf{A}_t\|_2$ 简写/误写为 $\|\Sigma_k \mathbf{A}_t\|_2$，标准二次型定义应为 $\sqrt{\mathbf{A}_t^\top \Sigma_k \mathbf{A}_t}$。)* $\Sigma_k \in \mathbb{R}^{N\times N}$ 为过去 $k$ 日资产日收益率协方差矩阵。
- **长期组合风险（年化波动率）与夏普比率**:
  $$Vol_p = \sqrt{\frac{252}{T-1}\sum_{t=1}^T (r_{p,t} - \bar{r}_{p,t})^2}, \qquad \mathrm{SR} = \frac{R_p - r_f}{Vol_p}$$

### 2.2 三智能体协同流水线（Algorithm 1 & Figure 1）
每个交易日 $t$ 执行以下 4 步闭环：
1. **市场观察者（Market Observer Agent）**: 输入近期市场状态 $o_t$，前瞻性地输出动态风险边界 $\sigma_{s,t}$ 与市场趋势向量 $\mathbf{v}_{m,t}$（实现方式可插拔：**DC 方向变化算法**、**MLP** 或 **LSTM**），并维护历史反馈档案 $\hat{M} = (o_{t-1}, o_t, \sigma_{s,t-1}, \mathbf{v}_{m,t-1})$ 定期更新；
2. **收益优化智能体（RL-based Agent, TD3）**: 基于 Twin Delayed DDPG 策略 $\pi_t$（经 Softmax 归一化）生成偏重收益的初始权重建议 $\mathbf{a}_t^{RL}$；
3. **风险约束求解器（Solver-based Agent）**: 以二次规划（QP）求解器（亦可扩展为进化算法/PSO）结合 $\sigma_{s,t}, \mathbf{v}_{m,t}$ 对 $\mathbf{a}_t^{RL}$ 输出调整向量 $\mathbf{a}_t^{Ctrl}$：
   $$\min_x \frac{1}{2} x^\top P x + q^\top x \quad \text{s.t.} \quad Gx + s = h,\; s \ge 0,\dots$$
   *(注：原文仅给出 Figure 1 中的标准 QP 形式，未在正文中展开 $P, q, G, h$ 的显式矩阵构造代码或约束阈值参数。)*
4. **合成与执行**: 最终下单目标权重为：
   $$\mathbf{a}_t^{Final} = \mathbf{a}_t^{RL} + \mathbf{a}_t^{Ctrl}$$
   并将元组 $(o_{t-1}, \mathbf{a}_{t-1}^{Final}, \mathbf{a}_{t-1}^{RL}, o_t, r_{t-1})$ 存入经验回放池 $\hat{D}$。

### 2.3 JSD 动作多样性引导奖励函数（Eq. 6–8）
为了防止 TD3 智能体与求解器各自陷入局部最优，MASA 引入 **Jensen-Shannon 散度（JSD）** 作为双向通信奖励，使 RL 策略逐步学会求解器的风险偏好：
$$J(\theta) = \lambda_1 J_r(\theta) + \lambda_2 J_{JS}(\theta)$$
- **收益奖励（平均对数增长率）**:
  $$J_r(\theta) = \frac{1}{T}\log\left(C_0 \prod_{t=1}^T r_t\right) = \frac{1}{T}\left(\log C_0 + \sum_{t=1}^T \log r_t\right), \quad r_t = \frac{C_t}{C_{t-1}}$$
- **动作引导奖励（最小化 RL 原始权重与求解器修正后权重的 JSD）**:
  $$J_{JS}(\theta) = -\frac{1}{T}\sum_{t=1}^T D_{JS}\!\left(\mathbf{a}_t^{RL} \,\|\, \mathbf{a}_t^{Final}\right)$$

### 2.4 交易成本与超参数披露核查
- **交易成本/滑点**: **未报告**（全文及实验章节均未显式建模佣金、印花税、冲击成本或滑点，仅在公式中以 $C_t = \sum a_{t,i} p_{t,i}^c$ 计算收盘价净值变动）；
- **未报告超参数**: TD3 网络层宽、学习率、$\lambda_1/\lambda_2$ 权重、协方差回看窗口 $k$、DC 阈值、无风险利率 $r_f$、调仓阈值及止损规则均**未在正文披露**；
- **统计显著性**: 所有结果取 **10 次独立运行均值**，并经 **Wilcoxon 秩和检验**（显著性水平 $0.05$）验证（除 S&P 500 上与 OLMAR 的对比外均显著优于基准）。

---

## 3. 实证指标与图表核验（2020.09–2023.08 样本外，Top-10 成分股）

### 3.1 主实验结果（Table 1）

| 模型 | CSI 300 AR% | CSI 300 MDD% | CSI 300 SR | CSI 300 Risk | DJIA AR% | DJIA MDD% | DJIA SR | DJIA Risk | S&P 500 AR% | S&P 500 MDD% | S&P 500 SR | S&P 500 Risk |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CRP（等权） | 7.19 | 33.96 | 0.19 | 0.0131 | 11.44 | 19.66 | 0.58 | 0.0095 | 18.09 | 37.12 | 0.65 | 0.0143 |
| EG | 7.19 | 33.94 | 0.19 | 0.0131 | 11.39 | 19.66 | 0.57 | 0.0095 | 18.03 | 36.88 | 0.65 | 0.0142 |
| OLMAR | -3.50 | 55.67 | -0.17 | 0.0217 | -13.89 | 59.89 | -0.54 | 0.0179 | **29.34** | 68.52 | 0.55 | 0.0275 |
| PAMR | -14.24 | 49.32 | -0.47 | 0.0223 | -37.72 | 81.72 | -1.35 | 0.0174 | 3.63 | 59.08 | 0.05 | 0.0263 |
| CORN | -2.06 | 59.28 | -0.13 | 0.0219 | 1.62 | 41.76 | 0.00 | 0.0122 | -6.90 | 62.97 | -0.21 | 0.0200 |
| RMR | 5.77 | 41.96 | 0.07 | 0.0215 | -12.98 | 61.23 | -0.51 | 0.0180 | -4.12 | 85.48 | -0.09 | 0.0280 |
| EIIE | 6.84 | 31.77 | 0.18 | 0.0122 | 10.81 | 18.24 | 0.58 | 0.0089 | 16.50 | 35.80 | 0.63 | 0.0135 |
| PPN | 6.74 | **31.19** | 0.18 | **0.0119** | 10.50 | 17.95 | 0.57 | 0.0087 | 16.65 | 34.17 | 0.65 | 0.0130 |
| RAT | 6.78 | 31.48 | 0.18 | 0.0121 | 10.62 | 18.19 | 0.57 | 0.0088 | 17.03 | 34.92 | 0.65 | 0.0133 |
| TD3-Profit | 7.18 | 33.97 | 0.19 | 0.0128 | 11.45 | 19.65 | 0.58 | 0.0095 | 18.09 | 37.12 | 0.65 | 0.0143 |
| **MASA-MLP** | **8.87** | 31.78 | **0.27** | **0.0119** | 13.17 | 19.89 | 0.69 | 0.0088 | 22.49 | 26.50 | **0.92** | 0.0116 |
| **MASA-LSTM** | 8.72 | 31.83 | 0.26 | 0.0121 | 13.50 | 19.58 | 0.71 | 0.0087 | 22.12 | 26.61 | 0.90 | 0.0117 |
| **MASA-DC** | 8.70 | 31.77 | 0.25 | 0.0120 | **15.52** | **16.21** | **0.80** | **0.0086** | 14.88 | **24.29** | 0.60 | **0.0112** |

### 3.2 消融实验（Table 2, CSI 300）

| 层级 | 模型 | AR (%) | MDD (%) | SR | Risk |
|---|---|---:|---:|---:|---:|
| 单智能体 | TD3-Profit | 7.18 | 33.97 | 0.19 | 0.0128 |
| 单智能体 | TD3-PR（收益+短期风险） | 7.21 | 33.96 | 0.19 | 0.0128 |
| 单智能体 | TD3-SR（夏普奖励） | 7.18 | 33.98 | 0.19 | 0.0128 |
| 双智能体（无观察者） | MASA-w/oMktObs | 8.17 | 32.71 | 0.23 | 0.0121 |
| 三智能体（无动作奖励） | MASA-MLP | 8.46 | 32.26 | 0.25 | 0.0119 |
| 三智能体（无动作奖励） | MASA-LSTM | 8.27 | 32.42 | 0.24 | 0.0121 |
| 三智能体（无动作奖励） | MASA-DC | 7.93 | 32.34 | 0.21 | 0.0119 |
| **三智能体（含 JSD 奖励）** | **MASA-MLP** | **8.87** | 31.78 | **0.27** | **0.0119** |
| **三智能体（含 JSD 奖励）** | **MASA-LSTM** | 8.72 | 31.83 | 0.26 | 0.0121 |
| **三智能体（含 JSD 奖励）** | **MASA-DC** | 8.70 | **31.77** | 0.25 | 0.0120 |

*(注：增量分解非常清晰——仅引入 Solver 风险纠偏即带来 AR +0.99%、MDD -1.26%、SR +0.04；叠加市场观察者再增 AR +0.29%；加入 JSD 动作奖励再增 AR +0.41%、MDD -0.48%。)*

### 3.3 大规模可扩展性（Section 4 正文报告）
- **DJIA Top-20 成分股**: MASA-MLP 取得 **SR 0.80 / AR 14%**，对比最优基准 SR 0.61 / AR 11%。
- **DJIA Top-30 / S&P 500**: 正文定性报告仍显著优于全部基准（具体数字在未附于本 PDF 的 Appendix 中，故标记**未报告**）。

### 3.4 关键核验 Caveat
- 观察 Table 1 可见 `TD3-Profit` 与 `CRP` 等权基准几乎完全一致（CSI 300: 7.18 vs 7.19；DJIA: 11.45 vs 11.44；S&P 500: 18.09 vs 18.09），强烈暗示无约束 TD3 在缺乏风险正则时容易塌缩至近等权输出，真正的核心超额来自 **Solver 二次规划投影层 + JSD 引导闭环**；
- 论文未包含交易成本与换手率，**实际落地必须为 QP 求解器增加 L1 换手惩罚项** $\gamma_{\mathrm{tc}} \|x - a_{t-1}\|_1$。

---

## 4. 跨资产与国内商品/股指/国债期货及 HFT 迁移评估

| 评估维度 | 迁移判定 | 具体映射与改造建议 |
|---|---|---|
| **A 股低频/中频 (`Ashare_LFT`)** | `direct`（多头满仓权重原生适配） | **论文已在沪深 300 Top-10 实证验证**！天然满足多头满仓无做空约束，极适合改造为**A 股宽基/行业 ETF 轮动或核心股票池动态风控层**（建议加回双边千一成本、单票权重上限与 L1 换手惩罚，并将观察者替换/增配拥挤度与北向资金流）。 |
| **国内商品期货 (`Futures`)** | `adapt_needed` | 需解除 $a_{t,i} \ge 0$ 与 $\sum a = 1$ 的多头满仓限制，改为允许正负权重与杠杆约束 $\sum |a_{t,i}| \le L_{\max}$、板块敞口上限与保证金风险边界；可将 DC 方向变化观察者直接用于日频/分钟级商品板块波动体制切换。 |
| **国内股指期货 (`Futures`)** | `direct`（跨合约/现货组合风控） | IF/IH/IC/IM 风格配置及股指增强多头叠加风控，可直接套用「Alpha 引擎（TD3/截面因子）+ QP 风险投影层 + DC/MLP 体制观察者 + JSD 一致性反馈」三层架构。 |
| **500ms 五档快照近似替代 L3** | 不涉及 | 日频组合权重再平衡框架，无 L3 逐笔数据依赖。 |
| **高频做市/执行 (`hft_maker`)** | 概念/工程架构迁移 | 「**激进 Alpha 策略层 + 凸优化硬约束风控层（QP/安全滤波器）+ 体制观察者**」的三段松耦合架构是极佳的实盘安全范式（Safe RL），即使 RL 层出现异常也能由求解器兜底；但单步 QP 求解需选用高速 OSQP/qpOASES 以满足亚毫秒预算。 |

---

## 5. 衍生策略/信号/模块卡片清单

已结构化写入 `raw_sources/github/staging/wave_g9_a.jsonl`（共 **4 张**卡片）：

1. `KB_arxiv_2402_00515_01_MASA_TD3_SOLVER_PIPE` — MASA 双智能体 TD3 收益 + QP 风险约束流水线策略
2. `KB_arxiv_2402_00515_02_MASA_MARKET_OBSERVER` — MASA 主动式市场观察者模块（DC/MLP/LSTM）风险边界信号
3. `KB_arxiv_2402_00515_03_MASA_JSD_ACTION_REWARD` — 基于 Jensen-Shannon 散度的动作多样性引导奖励函数
4. `KB_arxiv_2402_00515_04_SHORT_TERM_COV_RISK` — 短期协方差风险边界与长周期年化波动率约束指标
