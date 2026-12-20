---
schema_version: '2.0'
doc_id: arxiv_2402_12049
title: Reinforcement Learning for Optimal Execution when Liquidity is Time-Varying
source_type: academic_paper
institution: SNS_Pisa
institution_type: academic
source_channel: arXiv q-fin.TR
series: Optimal Execution RL
authors:
- Andrea Macrì
- Fabrizio Lillo
report_date: '2024-02-20'
year: '2024'
publish_date: '2024-02-20'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
applicable_assets:
- equity
- futures_index
- futures_commodity
- futures_treasury
- etf_lof
migration_matrix:
  cn_equity: direct
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: microstructure_execution
strategy_tracks:
- optimal_execution_tca
- dl_rl_gp_mining
economic_l1:
- liquidity_microstructure
- ml_composite_meta
economic_l2:
- spread_impact_exec
- rl_dynamic_weighting
input_freq: intraday_multi_min
holding_horizon: intraday
data_tiers:
- price_intraday_1m
- l2_orderbook_snapshot
reproducibility: ready_formula
methodology:
- reinforcement_learning
- deep_learning
- closed_form_formula
kb_status: tier1_verified
external_report_ids:
- arXiv:2402.12049v2
source_url: https://arxiv.org/abs/2402.12049
digest_rel_path: digests/2024/SNS_Pisa/2024-02-20_arxiv_2402_12049_rl_optimal_execution_time_varying_liquidity.md
abstract: 针对现实市场中流动性（临时与永久冲击系数）具有动态、潜在且难以实时估计的特征，本文在 Almgren-Chriss 框架下引入双深度 Q 学习（DDQL）构建模型无关（model-agnostic）最优清算策略。在恒定冲击、确定性线性递增/递减冲击、混合体制训练以及 Barger-Lorig 平方根均值回归随机冲击四类仿真环境中，仅使用极简状态特征 (q_t, t, S_{t-1}) 的 DDQL 智能体即可隐式识别潜在冲击趋势，在已知解析解时逼近最优成本，在未知/近似解场景下显著战胜 TWAP 及 Barger-Lorig 泰勒展开近似解。
---

# 流动性时变下的强化学习最优执行（DDQL）

## 1. 元数据与来源说明

- **论文标题**: *Reinforcement Learning for Optimal Execution when Liquidity is Time-Varying*
- **作者**: Andrea Macrì（Scuola Normale Superiore, Pisa）, Fabrizio Lillo（Scuola Normale Superiore, Pisa & University of Bologna）
- **机构**: `SNS_Pisa`（学术机构 `academic`）
- **发布日期**: `2024-02-20`（首页标注 `arXiv:2402.12049v2 [q-fin.TR] 20 Feb 2024`，PDF 内文日期 `February 21, 2024`）
- **来源链接**: [https://arxiv.org/abs/2402.12049](https://arxiv.org/abs/2402.12049)
- **原始文件与验证**: `Research_KB/raw_sources/github/track_a/CTA-Quant-Papers/55_RL_Optimal_Execution_Liquidity_Macri2024.pdf`（22 页）；全文经 `pdftotext -layout` 提取并针对公式/表格关键页（pp. 4, 15, 17–18）逐页图像核验。
- **代码开源说明**: 原文未附公开代码仓库链接，仅在 Algorithm 1 与 Table 1 完整披露算法伪代码与超参数；引用 Ning, Lin & Jaimungal (2021) `[27]` 的归一化方案与 DDQN 架构。

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 三类市场冲击基准模型（Sec. 2.1）

将交易窗口 $[0, T]$ 等分为 $N$ 个子区间，步长 $\tau = T/N$，初始库存 $q_0$，每步卖出量 $v_t$，剩余库存 $q_t$。

1. **恒定冲击 Almgren-Chriss (A&C) 基准（Eq. 1–2）**：

$$
S_t = S_{t-1} - g\!\left(\frac{v_t}{\tau}\right)\tau + \sigma \tau^{1/2}\xi, \qquad \tilde{S}_t = S_{t-1} - h\!\left(\frac{v_t}{\tau}\right)
$$

其中 $g(v_t/\tau)=\kappa (v_t/\tau)$，$h(v_t/\tau)=\tilde{\alpha}(v_t/\tau)$，记 $\alpha = \tilde{\alpha}\tau$。执行缺口（Implementation Shortfall）目标为：

$$
\mathrm{IS} = S_0 q_0 - \sum_{t=1}^{N} \tilde{S}_t v_t
$$

CARA 风险厌恶参数 $\lambda$ 下最优库存为 $q_t^* = q_0 \frac{\sinh(\omega(T-t))}{\sinh(\omega T)}$，其中 $2(\cosh(\omega\tau)-1)=\frac{\lambda\sigma^2\tau}{2\tilde{\alpha}}$。本文设风险中性 $\lambda = 0$，故恒定冲击下离散最优策略退化为 TWAP：$v_t^* = q_0/N$。

2. **确定性线性时变冲击（Eq. 3）**：

$$
\sum_{t=1}^{N}\tilde{S}_t v_t = \sum_{t=1}^{N}(S_{t-2}-\kappa_{t-1}v_{t-1})v_t - \sum_{t=1}^{N}\alpha_t v_t^2
$$

采用线性趋势 $\kappa_t = \kappa_0 \pm \beta_\kappa t$、$\alpha_t = \alpha_0 \pm \beta_\alpha t$（均保证 $\kappa_t>0, \alpha_t>0$），并令均值等于恒定实验参数（$\kappa_5=0.001, \alpha_5=0.002$）。理论基准通过 SciPy 二次规划求解。

3. **随机均值回归冲击 Barger-Lorig (2019)（Eq. 4–5）**：

$$
\begin{aligned}
dS_t &= -\kappa_t \nu_t dt + \sigma dW_t, \qquad \tilde{S}_t = S_{t-1} - \alpha_t \nu_t \\
d\kappa_t &= \lambda_\kappa(\theta_\kappa - \kappa_t)dt + \sigma_\kappa\sqrt{\kappa_t}dB_t^{(1)} \\
d\alpha_t &= \lambda_\alpha(\theta_\alpha - \alpha_t)dt + \sigma_\alpha\sqrt{\alpha_t}dB_t^{(2)}, \qquad \langle B_t^{(1)}, B_t^{(2)} \rangle = \omega
\end{aligned}
$$

在 $\alpha_0=\theta_\alpha, \kappa_0=\theta_\kappa$ 假设下，围绕长期均值泰勒展开的近似最优交易速率为（Eq. 5，TWAP 扰动解）：

$$
\nu_t = \left(\frac{1}{N-t} + \frac{\lambda_\alpha(\theta_\alpha-\alpha_t)}{2\alpha_t} + (N-t)\frac{\lambda_\kappa(\theta_\kappa-\kappa_t)}{6\kappa_t}\right) \times q_t
$$

离散化交易量取 $v_t = \nu_t \tau$。

### 2.2 DDQL 算法设计与状态-动作-奖励机制（Sec. 2.2 & Table 1）

- **极简状态空间（模型无关核心）**: 仅对比两组可观测特征 $(q_t, t)$（简称 `Q,T`）与 $(q_t, t, S_{t-1})$（简称 `Q,T,S`），**完全不输入**潜在参数 $\kappa_t, \alpha_t$。所有输入按 `[27]` 归一化至 $[-1,1]$，中间价 $S_{t-1}$ 做 min-max 归一化为 $\bar{S}_t$。
- **TWAP 锚定二项探索（Eq. 6）**: 以概率 $\epsilon$ 探索时，卖出量从二项分布采样：

$$
v_t = \begin{cases} \sim \mathrm{Bin}\!\left(q_t, \frac{1}{N-t}\right), & \zeta \le \epsilon \\ \arg\max_{v'\in[0,q_t]} Q_{\mathrm{main}}(s_t, v' \mid \theta_{\mathrm{main}}), & \text{else} \end{cases}
$$

该设计使探索阶段的期望路径自然锚定 TWAP，同时严格满足只卖不买与 $v_t \le q_t$ 约束。
- **单步奖励与 Double Q 目标（Eq. 7, 9）**:

$$
r_t = S_{t-1}v_t - \alpha v_t^2, \qquad y_t^j(\theta_{\mathrm{tgt}}) = \begin{cases} r_t^j, & t = N \\ r_t^j + \gamma Q_{\mathrm{tgt}}\!\left(s_{t+1}^j, \arg\max_v Q_{\mathrm{main}}(s_t^j, v \mid \theta_{\mathrm{main}}) \mid \theta_{\mathrm{tgt}}\right), & t < N \end{cases}
$$

*(注：原文 Eq. (8) 展开式中印刷符号作 $S_1+\kappa v_1$，与 Eq. (1) 的负向永久冲击 $-g\tau$ 存在符号印刷瑕疵；且 Eq. (9) 中 $v^*$ 的状态角标写作 $s_t^j$ 而非标准 Double DQN 的 $s_{t+1}^j$，Algorithm 1 同样如此，复现时需特别留意。)*
- **网络结构与固定超参数（Table 1）**: 全连接前馈网络 **5 层 × 30 隐藏节点**，激活函数 `leakyReLu`，ADAM 优化器 lr = `0.0001`，Batch size `b = 32`，回放池容量 `L = 15,000`（满容量时减半），训练 `M = 10,000` episodes（混合实验每种体制各 10,000），测试 `B = 5,000` episodes，每 `m = 100` 步衰减 $\epsilon \leftarrow 0.995\epsilon$ 并同步 $\theta_{\mathrm{tgt}}\leftarrow\theta_{\mathrm{main}}$，折扣因子 $\gamma = 1$（风险中性），`N = 10`，`q_0 = 20`，`S_0 = 10$`，`σ = 0.00001`（极低价格噪声以隔离流动性冲击效应）。

### 2.3 原文核验实证结果汇总（Tables 2, 4, 6, 7, 8, 10, 11）

评估指标为相对于基准现金回收 $C_b = \sum v_t \tilde{S}_t$ 的收益差 $\Delta P\&L = (C_{\mathrm{agent}}-C_b)/C_b$（单位：**bps**）。

| 实验场景 | 输入特征 | 理论/近似基准 $\mathbb{E}[\mathrm{IS}]$ | DDQL $\mathbb{E}[\mathrm{IS}]$ | TWAP $\mathbb{E}[\mathrm{IS}]$ | $\Delta P\&L$ vs Theo (bps) | $\Delta P\&L$ vs TWAP (bps) | 原文出处 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| 恒定冲击 ($\kappa=0.001, \alpha=0.002$) | `Q,T` | 0.2607 | 0.2698 | 0.2607 | $-0.455 \pm 2.5$ | — | Table 2 |
| 恒定冲击 | `Q,T,S` | 0.2607 | 0.2652 | 0.2607 | $-0.225 \pm 1.6$ | — | Table 2 |
| 递增冲击（同分布训练测试） | `Q,T` | 0.1449 | 0.2401 | 0.2326 | $-4.76 \pm 1.1$ | $\approx 0$ (`-3.20e-5`) | Table 4 |
| 递增冲击（同分布训练测试） | `Q,T,S` | 0.1449 | 0.1944 | 0.2326 | $-2.42 \pm 1.1$ | 未单独列表 | Table 4 |
| 递减冲击（同分布训练测试） | `Q,T` | 0.2566 | 0.3080 | 0.3588 | $-2.58 \pm 0.03$ | 未单独列表 | Table 6 |
| 递减冲击（同分布训练测试） | `Q,T,S` | 0.2566 | 0.2877 | 0.3588 | $-1.51 \pm 0.5$ | 未单独列表 | Table 6 |
| **混合训练→递增测试** | `Q,T` | 0.1449 | 0.2554 | 0.2326 | $-5.34 \pm 1.1$ | $-0.92$ | Table 7 |
| **混合训练→递增测试** | **`Q,T,S`** | 0.1449 | **0.1319** | 0.2326 | **$+0.65 \pm 0.9$** | **$+5.2$** | Table 7 |
| **混合训练→递减测试** | `Q,T` | 0.2566 | 0.3696 | 0.3588 | $-5.62 \pm 0.32$ | $-0.51$ | Table 8 |
| **混合训练→递减测试** | **`Q,T,S`** | 0.2566 | **0.2456** | 0.3588 | **$+0.86 \pm 0.03$** | **$+6.5$** | Table 8 |
| **随机冲击 $\lambda_{\alpha,\kappa}^{(\mathrm{low})}=1$** | `Q,T` | $0.3129 \pm 0.63$ | $0.2789 \pm 0.011$ | 未报告 | $+1.8 \pm 3.19$ | — | Table 10 |
| **随机冲击 $\lambda_{\alpha,\kappa}^{(\mathrm{low})}=1$** | **`Q,T,S`** | $0.3129 \pm 0.63$ | **$0.2572 \pm 0.007$** | 未报告 | **$+2.5 \pm 3.27$** | — | Table 10 |
| **随机冲击 $\lambda_{\alpha,\kappa}^{(\mathrm{high})}=5$** | `Q,T` | $0.5017 \pm 1.83$ | $0.3200 \pm 0.0084$ | 未报告 | $+9.2 \pm 73.3$ | — | Table 11 |
| **随机冲击 $\lambda_{\alpha,\kappa}^{(\mathrm{high})}=5$** | **`Q,T,S`** | $0.5017 \pm 1.83$ | **$0.3158 \pm 0.0112$** | 未报告 | **$+9.4 \pm 73.4$** | — | Table 11 |

*(随机冲击参数 Table 9：$\theta_\kappa=0.001, \theta_\alpha=0.002, \sigma_\kappa=\sigma_\alpha=0.002, \omega=0.9$，满足 Feller 条件。混合测试中 `Q,T,S` 略优理论 $\mathbb{E}[\mathrm{IS}]$ 系因强价格特征隐式利用极小噪声及离散网格分布差异所致。)*

**关键洞察**：为什么加入价格 $S_{t-1}$ 是混合体制与随机冲击成败的关键？因为当价格波动极小时（$\sigma=10^{-5}$），历史卖出动作造成的累计价格变化 $S_{t-1}-S_0$ 直接暴露了潜在永久冲击 $\kappa_t$ 的幅度与演化斜率——**DDQL 借由 $(q_t, t, S_{t-1})$ 隐式反演了未观测的流动性体制**。但需警惕：在真实高波动市场（$\sigma$ 远大于冲击引起的价差）中，仅靠 $S_{t-1}$ 反演 $\kappa_t$ 的信噪比将急剧下降！

---

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)

- **迁移判断**: `direct`（作为多因子组合换仓/大单调仓的智能执行引擎，非选股 Alpha）。
- **落地方式**: A 股日内成交量与盘口流动性呈典型 **U 型日内模式**（开盘冲击大/尾盘收敛或临收盘急剧波动），恰好对应 Sec. 3.2 的递增/递减及混合冲击体制。将特征从单一 `S_{t-1}` 扩展为 **到达价偏离 $(S_{t-1}-S_0)/S_0$ + 日内相对成交量/盘口深度/实现价差** 后，DDQL 可替代静态 TWAP/VWAP。
- **关键风险**: 真实 A 股日内价格波动率 $\sigma$ 远高于文中 $10^{-5}$ 的玩具设置，若不引入盘口深度/成交额/波动率特征并调小风险中性假设（$\gamma < 1$ 或加入方差惩罚），`Q,T,S` 会过度对价格噪声过拟合。此外，原文未纳入非线性平方根临时冲击（$\propto v^\eta, \eta\approx 0.5$）与买卖价差动态。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)

- **可直接用于分钟/日频 CTA**: **适用**。CTA 策略在调仓换月、日内突破追单或尾盘平仓时，可用 Barger-Lorig 扰动式（Eq. 5）作为**轻量级零训练规则执行器**：用滚动成交量/挂单量代理实时 $\hat{\alpha}_t, \hat{\kappa}_t$ 及其相对长期均值 $\theta_\alpha, \theta_\kappa$ 的偏离，当流动性暂时低于均值（$\alpha_t > \theta_\alpha$）时自动降速。
- **可用 500ms 五档快照近似替代 L3**: **适用**。期货大额市价单拆单仿真环境可直接用 500ms 快照校准的临时/永久冲击系数和日内流动性 U 型曲线驱动 DDQL 训练，无须依赖 L3 逐笔委托。
- **依赖逐笔委托无法直接复现**: 本论文框架**不依赖逐笔委托**（基于离散时间区间执行与聚合冲击 $\kappa_t, \alpha_t$）。

### 3.3 高频做市/执行 (`hft_maker`)

- **状态变量与探索机制映射**:
  - `Bin(q_t, 1/(N-t))` 二项探索技巧非常适合实盘仿真微调：相比纯随机动作探索，围绕 TWAP 均值采样大幅降低无意义极端库存轨迹、加速策略收敛。
  - 论文仅考虑市价单清算与线性冲击，高频执行落地需扩充动作空间为 `{被动挂单偏移, 主动吃单比例}`，并将奖励函数从 $S_{t-1}v_t - \alpha v_t^2$ 替换为含真实排队成交概率、半价差与逆向选择的净执行 PnL。
- **延迟/撤单/库存控制**: 风险厌恶可通过将 $\gamma=1$ 下调或在 $r_t$ 中加入 $-\lambda \mathrm{Var}(\text{remaining inventory})$ 实现，避免高波动时段为等待更低冲击而承担过大库存敞口。

### 3.4 可直接落地的候选因子/信号表达式清单

1. `AC_EXEC_IS_COST`: $\mathrm{IS} = S_0 q_0 - \sum_{t=1}^N \tilde{S}_t v_t$，通用执行成本评估（TCA）基准与 RL 负奖励核心。
2. `BARGER_LORIG_EXEC_RATE`: $\nu_t / q_t = \frac{1}{N-t} + \frac{\lambda_\alpha(\theta_\alpha-\alpha_t)}{2\alpha_t} + (N-t)\frac{\lambda_\kappa(\theta_\kappa-\kappa_t)}{6\kappa_t}$，随机流动性下可解析落地的动态拆单速度修正项。
3. `DDQL_LATENT_LIQ_STATE`: 归一化输入特征 $(q_t, t, \bar{S}_{t-1})$ 拓展至真实市场代理 $(q_t/q_0, t/N, (S_{t-1}-S_0)/(\sigma S_0), \text{depth}_t/\bar{\text{depth}}, \text{spread}_t)$。
4. `TWAP_BINOMIAL_EXPLORE`: $v_t \sim \mathrm{Bin}(q_t, 1/(N-t))$，受限库存清仓问题的通用安全探索算子。
