---
schema_version: '2.0'
doc_id: paper_nigro_2025_natgas_drl
title: Risk-Averse Policies for Natural Gas Futures Trading Using Distributional Reinforcement Learning
source_type: academic_paper
institution: Predictive_Layer
institution_type: buy_side_quant
source_channel: arXiv
series: Distributional RL Energy Trading
authors:
- Félicien Hêche
- Biagio Nigro
- Oussama Barakat
- Stephan Robert-Nicoud
report_date: '2025-01-08'
year: '2025'
publish_date: '2025-01-08'
content_genre: overseas_digest
curation_tier: tier1_chart_verified
is_overseas_translation: true
market_region: us_global
primary_assets:
- futures_commodity
applicable_assets:
- futures_commodity
- futures_index
- futures_treasury
- etf_lof
- fx_crypto
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: portfolio_risk
strategy_tracks:
- cta_trend_momentum
- dl_rl_gp_mining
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
- futures_spot_inventory
- alt_text_nlp_graph
reproducibility: needs_alt_or_external_data
methodology:
- reinforcement_learning
- deep_learning
- time_series_signal
kb_status: tier1_verified
external_report_ids: []
source_url: https://arxiv.org/abs/2501.04421
digest_rel_path: digests/2025/Predictive_Layer/2025-01-08_nigro_risk_averse_natgas_futures_drl.md
abstract: 来自 Predictive Layer SA 与 HES-SO 等团队的 2025 年论文，首次系统性将 C51、QR-DQN 与 IQN 三类分布式强化学习（Distributional RL）及其 CVaR 风险敏感变体应用于欧洲 TTF 天然气近月期货（2017–2022，1141 维经分数差分与 PCA 降至 75 维的特征）。在 4 段 90 日样本外分布偏移滚动测试中，C51 平均 P&L 达 881.86（较最优传统 RL DQN 663.6 提升超 32%），QR-DQN_0.3 达 933.92；消融实验表明降低 CVaR 置信度 α 可单调增强 C51 与 IQN 的风险厌恶（IQN 风险状态占比由 60.7% 降至 12.86%），而 QR-DQN_α 行为不稳定。特别注意：论文评估假设零交易成本且每段仅 5 日无初始持仓短回合。
---

# 基于分布式强化学习的天然气期货风险厌恶交易策略（Hêche, Nigro et al., 2025）

## 1. 元数据与原件溯源

- **原文标题**: Risk-Averse Policies for Natural Gas Futures Trading Using Distributional Reinforcement Learning
- **作者**: Félicien Hêche（HES-SO）、Biagio Nigro（Predictive Layer SA, Morges, Switzerland）、Oussama Barakat（Univ. Bourgogne-Franche-Comté）、Stephan Robert-Nicoud（HES-SO）
- **机构**: Predictive Layer SA（瑞士能源量化机器学习策略提供商）与 HES-SO 联合研究；资助项目 InnoSuisse 54228.1 IP-ICT
- **版本与日期**: `arXiv:2501.04421v1 [cs.LG]`，2025-01-08（共 21 页）
- **原件路径与校验**: `track_a/CTA-Quant-Papers/22_Risk_Averse_NatGas_Futures_RL_Heche2025.pdf`（已完整提取全文并视觉核验 Page 11 Figure 4 四段训练/测试切分时间轴）
- **数据来源**: Predictive Layer SA 提供的欧洲 **TTF 天然气近月期货**（Front-month futures，到期前 **7 天**展期至次月合约）日频数据集，时间范围 **2017-01-03 至 2022-12-27**，含 1141 维价格/跨品种/欧洲城市天气/欧洲储气库基本面特征
- **外部链接**: [https://arxiv.org/abs/2501.04421](https://arxiv.org/abs/2501.04421)

---

## 2. 端到端策略架构、交易规则与精确数学公式

### 2.1 MDP 与环境/状态空间（Environment & State）
- **回合设计（Episode）**: 每个回合固定为连续 **5 个交易日**（$H=5$），回合初始空仓 $c_0 = 0$；测试期按非重叠 5 日回合切分。
- **特征预处理**: 1141 维原始特征向量 $o_t$ 包含 K 线统计、关联大宗商品价格、欧洲核心城市天气与天然气库存。先经**分数阶差分（Fractional Differentiation）**实现平稳化，再用滑动窗口做秩（rank）与平滑处理，随后通过 **PCA 降维至 75 维**（由 DQN 调优选定）。
- **单步观测与序列输入**: $\hat{s}_t = (x_t, c_t)$，其中 $x_t$ 为 75 维 PCA 特征拼接当日近月价差 $\Delta_t = p_t - p_{t-1}$（EUR/MWh），$c_t \in [-10, 10]$ 为当前净持仓手数。完整状态为过去 **10 个交易日** 序列：
  $$s_t = [\hat{s}_{t-9}, \hat{s}_{t-8}, \ldots, \hat{s}_t]$$
  （基线 Extra-Trees 直接输入未降维的当日 1141 维 $o_t$。）

### 2.2 动作空间、仓位更新与风险约束
- **动作空间**: 离散加减仓指令 $a_t$（单日最多买入或卖出 **3 手**，即 $|a_t| \le 3$；注：论文未逐一列出整数步长集合，应为 $\{-3,-2,-1,0,1,2,3\}$）。
- **仓位裁剪规则**:
  $$c_{t+1} = \min\{10, \max\{c_t + a_t, -10\}\}$$
- **Extra-Trees 动作映射**: 二分类预测涨跌 $\hat{y}_t \in \{-1, 1\}$（或 $\{0,1\}$ 映射为满额 3 手），以 $a_t = 3\hat{y}_t$ 下单。
- **折现因子**: $\gamma = 0.9$。

### 2.3 奖励函数（核心发现：滚动夏普作为非平稳归一化）
$$R(s_t, a_t) = c_t \cdot \frac{\Delta_{t+1}}{\sigma_{t+1}}, \quad \sigma_{t+1} = \mathrm{std}(\Delta_{t-8}, \ldots, \Delta_{t+1})$$
- 无风险利率设为 0，使用最近 **10 个交易日** 价差标准差。
- **关键洞见（Section 6.3）**: 作者发现仅使用夏普比率奖励并**不会**自动产生风险厌恶行为（RL 策略的风险状态占比甚至高于忽略波动率的 Extra-Trees）；但相比原始 P&L 或 P&L 的 z-score，该奖励因充当自适应滑动窗口 z-score 归一化，极大缓解了能源危机期间的非平稳性并显著提升表现。
- **交易成本假设**: **零交易成本假设**（Section 5.2.1 明确声明测试评估 $\sum_t c_t \Delta_{t+1}$ 假设零交易成本，未包含手续费与滑点）。

### 2.4 风险度量：CVaR 与三类分布式 RL 策略
定义累积折现回报随机变量 $Z(s_t, a_t) = \sum_{t' \ge t} \gamma^{t'} R(s_{t'}, a_{t'})$，分布式 Bellman 算子 $\hat{T}Z(s_t, a_t) \stackrel{D}{=} R(s_t, a_t) + \gamma Z(s_{t+1}, a_{t+1})$。风险敏感策略以最大化 **条件风险价值（CVaR）** 替代最大化期望：
$$\mathrm{CVaR}_\alpha(X) = \frac{1}{\alpha}\int_0^\alpha \mathrm{VaR}_\gamma(X)\,d\gamma = \mathbb{E}[X \mid X \le \mathrm{VaR}_\alpha(X)] = \inf_{\delta \in \mathcal{U}} \mathbb{E}[\delta X]$$
其中风险包络 $\mathcal{U} = \{\delta \in \mathcal{P} : \delta(\omega) \in [0, 1/\alpha], \int \delta\,dP = 1\}$ 赋予最差 $\alpha$ 分位情形最高 $1/\alpha$ 倍概率权重，赋予对分布偏移（train-test shift）的鲁棒性。

1. **C51 与 $\mathrm{C51}_\alpha$（Categorical DQN）**:
   - 用 $N_{\mathrm{atoms}} = 51$ 个均匀支撑点 $z_j = v_{\min} + j\Delta z$ 离散化 $Z$ 的分布，网络输出 Softmax 概率 $P_\theta(s_t, a_t)_j$，通过投影交叉熵损失训练。
   - CVaR 估计与风险敏感策略：
     $$\mathrm{CVaR}_\alpha(Z(s_t, a_t)) \simeq \frac{1}{\alpha} \sum_{z_i \le q_\alpha} z_i P_\theta(s_t, a_t)_i, \quad \pi_{\mathrm{C51}_\alpha}(s_t) = \arg\max_a \mathrm{CVaR}_\alpha(Z(s_t, a))$$
   - 网络结构：C51 为 1 层 LSTM(128) + Dense(64,64)，lr=`5e-5`，bs=32；$\mathrm{C51}_\alpha$ 为 2 层 LSTM(128,128) + Dense(128,64)，lr=`1e-4`，bs=8。

2. **QR-DQN 与 $\mathrm{QR\text{-}DQN}_\alpha$（Quantile Regression DQN）**:
   - 取消固定支撑范围限制，学习 $L$ 个固定等权分位 $\tau_i = i/L$ 的分位值 $T_\theta(s_t, a_t)_i$，损失函数为非对称分位数 Huber 损失：
     $$\rho_\tau^k(u) = |\tau - \delta_{\{u<0\}}| \frac{\mathcal{L}_k(u)}{k}, \quad \mathrm{CVaR}_\alpha \simeq \frac{1}{\alpha L} \sum_{k \le \alpha L} T_\theta(s_t, a)_k$$
   - 网络结构：2 层 LSTM(128,128) + Dense(64,64)（risk-sensitive 为 Dense(64,32)），lr=`1e-4`，bs=16/64。

3. **IQN 与 $\mathrm{IQN}_\alpha$（Implicit Quantile Network）**:
   - 每步从 $U([0,1])$ 连续采样分位水平 $\beta$，通过余弦基嵌入 $\phi_\theta(\beta) = \mathrm{FC}(\cos(\pi\beta), \dots, \cos(32\pi\beta))$ 与状态表征 $\psi_\theta(s_t)$ 做 Hadamard 逐元素乘积：$T_\theta(s_t, a_t, \beta) = f_\theta(\psi_\theta(s_t) \odot \phi_\theta(\beta))_{a_t}$。
   - 训练采样 $N=64, N'=32$；决策采样 $K=64$。风险敏感变体 $\mathrm{IQN}_\alpha$ **仅需将决策采样分布由 $U([0,1])$ 改为 $U([0,\alpha])$**。
   - 网络结构：2 层 LSTM(128,64) + Dense(32)（embedding 维 32），lr=`1e-4`，bs=16/32。

*(注：所有神经网络均使用 BatchNorm、Dropout=0.3、ReLU、Adam 优化器；超参数在 $\alpha=0.7$ 上调优后固定用于其余 $\alpha \in \{0.1, 0.3, 0.5, 0.9\}$。)*

### 2.5 四段滚动实验切分（Figure 4 视觉核验）
总样本 2017-01-03 至 2022-12-27，依次取 4 段 90 日历日测试窗口（显著经历 2022 年俄乌冲突导致的 TTF 剧烈分布偏移）：
- Exp. 1：训练 `2017-01-03`–`2022-01-01`，测试 `2022-01-01`–`2022-04-01`
- Exp. 2：训练 `2017-01-03`–`2022-04-01`，测试 `2022-04-01`–`2022-06-30`
- Exp. 3：训练 `2017-01-03`–`2022-06-30`，测试 `2022-06-30`–`2022-09-28`
- Exp. 4：训练 `2017-01-03`–`2022-09-28`，测试 `2022-09-28`–`2022-12-27`

*(风险状态定义：持仓 $|c_t| \ge 7$ 且波动率 $\sigma_t > \hat{\sigma}$，其中 $\hat{\sigma}$ 设为使满仓极值策略约 40% 时间处于风险状态。)*

---

## 3. 实证指标与图表核验

### 3.1 风险中性与 $\alpha=0.7$ 策略对比（Table 1 & Table 2）

| 策略 | Exp.1 P&L | Exp.2 P&L | Exp.3 P&L | Exp.4 P&L | **平均 P&L** | **平均风险状态%** |
|---|---:|---:|---:|---:|---:|---:|
| Extra-Trees（准确率: 44.62/48.57/52.86/38.46%） | 65.37 | 401.3 | 758.5 | 268.7 | 373.47 | 39.64% |
| DQN | 460.3 | 266.7 | 899.4 | 1028 | 663.60 | 41.36% |
| Prioritized DQN | 304.4 | 190.6 | 634.4 | **1493** | 655.60 | **27.38%** |
| Dueling DQN | 1274 | 361 | 622.2 | -4.27 | 563.23 | 57.01% |
| Prioritized Dueling DQN | 1292 | 288.3 | 144.9 | 655.7 | 595.22 | 46.65% |
| **C51** | 1287 | 51.35 | 762.1 | 1427 | **881.86** | 42.82% |
| $\mathrm{C51}_{0.7}$ | 1382 | 78.02 | **1367** | 279.4 | 776.60 | 31.64% |
| QR-DQN | 1612 | 239.7 | 764.5 | 108.1 | 681.08 | 50.10% |
| $\mathrm{QR\text{-}DQN}_{0.7}$ | **1659** | -9.201 | 984 | 860 | 873.45 | 66.83% |
| IQN | 1308 | **567.5** | 464 | 325.3 | 666.20 | 60.70% |
| $\mathrm{IQN}_{0.7}$ | 1343 | 258.4 | 206.9 | 927.4 | 683.92 | 44.83% |

*(注：C51 均值 881.86 较传统 RL 最优 DQN 663.6 提升 **+32.89%**，与摘要声称 "more than 32%" 一致。)*

### 3.2 CVaR 置信度 $\alpha$ 消融实验（Tables 3–8）

| 置信度 | $\mathrm{C51}_\alpha$ 均值 P&L | $\mathrm{C51}_\alpha$ 风险% | $\mathrm{QR\text{-}DQN}_\alpha$ 均值 P&L | $\mathrm{QR\text{-}DQN}_\alpha$ 风险% | $\mathrm{IQN}_\alpha$ 均值 P&L | $\mathrm{IQN}_\alpha$ 风险% |
|---|---:|---:|---:|---:|---:|---:|
| 无风险敏感（期望） | **881.86** | 42.82% | 681.08 | **50.10%** | 666.20 | 60.70% |
| $\alpha = 0.9$ | 595.50 | 36.01% | 751.80 | 57.28% | **757.08** | 58.26% |
| $\alpha = 0.7$ | 776.60 | 31.64% | 873.45 | 66.83% | 683.92 | 44.83% |
| $\alpha = 0.5$ | 398.02 | 22.29% | 687.68 | 66.82% | 357.08 | 31.84% |
| $\alpha = 0.3$ | 241.54 | 34.60% | **933.92** | 60.43% | 266.20 | **12.86%** |
| $\alpha = 0.1$ | 143.12 | **13.93%** | 671.42 | 64.10% | 209.22 | 21.43% |

**核心结论与未报告/局限提示**:
- **$\mathrm{IQN}_\alpha$ 可控性最强**: 风险状态占比覆盖 **12.86%–60.70%**（$\mathrm{IQN}_{0.1}$ 在 Exp.2/3/4 连续三段 P&L=0、风险状态=0，中位数为 0%），宽于 $\mathrm{C51}_\alpha$（13.93%–42.82%），且无 $\mathrm{C51}_{0.3}$ 那样的异常反弹；
- **$\mathrm{QR\text{-}DQN}_\alpha$ 行为反直觉**: 降低 $\alpha$ 并未降低风险状态（$\alpha=0.7/0.5$ 反升至 66.8%），反而 $\mathrm{QR\text{-}DQN}_{0.3}$ 录得全表最高均值 P&L 933.92（作者推测分位数回归结合 CVaR 对偶表示增强了跨分布鲁棒性）；
- **重大实证局限**: ① **零交易成本**且未计滑点；② 未报告夏普比率、最大回撤、卡玛比率或年化收益；③ 5 日独立回合初始空仓、未考核长周期连续持仓；④ 1141 维专有基本面/天气数据未开源，无法逐特征复现。

---

## 4. 跨资产与国内商品/股指/国债期货及 HFT 迁移评估

| 评估维度 | 迁移判定 | 具体映射与改造建议 |
|---|---|---|
| **A 股低频/中频 (`Ashare_LFT`)** | `adapt_needed` | 可借鉴 IQN-CVaR 分位数头与连续可调风险厌恶旋钮（$\alpha$ 随市场拥挤度/波动率机制动态切换）；但 A 股选股/择时需替换 TTF 专有天气储气特征，改为量价+基本面+资金流，并补足双边千一~千二交易摩擦。 |
| **国内商品期货 (`Futures`)** | `direct`（核心算法框架）/ 需替换外生数据 | **算法可直接用于日频/分钟 CTA**：特别适合**极端波动与地缘/政策冲击品种**（如原油 SC、燃料油 FU、集运欧线 EC、玻璃/纯碱、碳酸锂），将欧洲天气/储气库替换为国内**仓单、库存、开工率、现货基差与利润**，并按 7 日前移规则展期。务必在奖励中加入真实手续费+滑点惩罚，且去除 5 日强制归零。 |
| **国内股指/国债期货 (`Futures`)** | `direct`（算法框架） | IF/IC/IM 及 T/TL 可用 IQN-CVaR 在事件窗口（如议息/重要会议前）收紧 $\alpha$ 实现平滑降仓，而非粗暴二值清仓。 |
| **500ms 五档快照近似替代 L3** | 不涉及 | 日频策略，无 L3 逐笔委托/成交依赖，亦不需 500ms 快照近似。 |
| **高频做市/执行 (`hft_maker`)** | 概念迁移 | **IQN 隐式分位数尾风险评估 + 动态 $\alpha$ 调度**极适合作为高频做市/库存管理的**风险厌恶控制层**：将状态换为盘口失衡/库存 $q_t$/短期已实现波动率，当盘口流动性骤降或库存逼近阈值时自动下调 $\alpha$ 切换为保守报价偏斜策略。 |

---

## 5. 衍生策略/信号/模块卡片清单

已结构化写入 `raw_sources/github/staging/wave_g9_a.jsonl`（共 **4 张**卡片）：

1. `KB_paper_nigro_2025_natgas_drl_01_SHARPE_NORM_REWARD` — 10 日滚动夏普比率归一化持仓奖励函数
2. `KB_paper_nigro_2025_natgas_drl_02_C51_CVAR_POLICY` — C51-CVaR 分布式强化学习风险厌恶交易策略
3. `KB_paper_nigro_2025_natgas_drl_03_QRDQN_CVAR_POLICY` — QR-DQN 分位数回归分布式 RL 交易策略
4. `KB_paper_nigro_2025_natgas_drl_04_IQN_CVAR_POLICY` — IQN 隐式分位数网络可调 CVaR 风险厌恶交易策略
