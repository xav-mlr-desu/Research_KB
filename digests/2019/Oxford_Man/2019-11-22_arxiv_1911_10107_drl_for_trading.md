---
schema_version: '2.0'
doc_id: arxiv_1911_10107
title: Deep Reinforcement Learning for Trading
source_type: academic_paper
institution: Oxford_Man
institution_type: academic
source_channel: arXiv
series: Oxford-Man Institute DRL Trading
authors:
- Zihao Zhang
- Stefan Zohren
- Stephen Roberts
report_date: '2019-11-22'
year: '2019'
publish_date: '2019-11-22'
content_genre: overseas_digest
curation_tier: tier1_chart_verified
is_overseas_translation: true
market_region: us_global
primary_assets:
- futures_commodity
- futures_index
- futures_treasury
applicable_assets:
- futures_commodity
- futures_index
- futures_treasury
- etf_lof
- fx_crypto
- equity
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- cta_trend_momentum
- dl_rl_gp_mining
economic_l1:
- ml_composite_meta
- momentum_trend
economic_l2:
- rl_dynamic_weighting
- ts_momentum
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- reinforcement_learning
- deep_learning
- time_series_signal
kb_status: tier1_verified
external_report_ids: []
source_url: https://arxiv.org/abs/1911.10107
digest_rel_path: digests/2019/Oxford_Man/2019-11-22_arxiv_1911_10107_drl_for_trading.md
abstract: 基于 Oxford-Man 研究所 2019 年经典论文，将连续期货交易建模为马尔可夫决策过程（MDP），对比 Double+Dueling DQN（离散动作{-1,0,1}）、PG（离散动作{-1,0,1}）与 A2C（连续动作[-1,1]）三种以双层 LSTM（64/32 单元）为骨干网络的深度强化学习策略。通过在奖励函数中嵌入 60 日 EWMA 波动率目标缩放及按成交金额计价的手续费惩罚（训练期 bp=20bps），在 2011-2019 年 50 个高流动性全球期货合约（商品25/股指11/固定收益5/外汇9）样本外测试中，组合层面波动率目标化后 DQN 取得夏普 1.288（Calmar 1.025）、A2C 取得夏普 1.050，显著优于 Sign(R)（0.441）与 MACD（0.091）基准，并在 25bp 单边费率下仍保持正收益。
---

# 深度强化学习交易：面向全球连续期货的端到端仓位映射（Zhang, Zohren & Roberts, 2019）

## 1. 元数据与原件溯源

- **原文标题**: Deep Reinforcement Learning for Trading
- **作者**: Zihao Zhang, Stefan Zohren, Stephen Roberts（通讯作者：`zihao@robots.ox.ac.uk`）
- **机构**: Oxford-Man Institute of Quantitative Finance, Department of Engineering Science, University of Oxford
- **版本与日期**: `arXiv:1911.10107v1 [q-fin.CP]`，2019-11-22（共 16 页；后续发表于 *The Journal of Financial Data Science*, 2020, 2(2):25–40）
- **原件路径与校验**: `track_a/CTA-Quant-Papers/01_Deep_RL_for_Trading_Zhang2019.pdf`（已完整提取全文并逐页视觉核验 Table 2 与 Figure 2）
- **数据来源**: Pinnacle Data Corp CLC Database，50 个比例复权（ratio-adjusted）连续期货合约（2005–2019），包含：
  - 商品（25）：CC, DA, GI, JO, KC, KW, LB, NR, SB, ZA, ZC, ZF, ZG, ZH, ZI, ZK, ZL, ZN, ZO, ZP, ZR, ZT, ZU, ZW, ZZ
  - 股指（11）：CA, EN, ER, ES, LX, MD, SC, SP, XU, XX, YM
  - 固定收益（5）：DT, FB, TY, UB, US
  - 外汇/日经（9）：AN, BN, CN, DX, FN, JN, MP, NK, SN（注：原表 Appendix A.4 将 NK 日经指数归入 Forex 子表）
- **外部链接**: [https://arxiv.org/abs/1911.10107](https://arxiv.org/abs/1911.10107)

---

## 2. 端到端策略架构、交易规则与精确数学公式

论文摒弃「先预测收益率再人工映射仓位」的两阶段流水线，在线性效用函数假设（风险中性投资者最大化最终财富期望 $E[W_0 + \sum_{t=1}^T \delta W_t]$）下，将交易问题形式化为有限时域 MDP，直接从市场状态输出**目标仓位（target orders）**。

### 2.1 状态空间（State Space）
每个时间步 $t$ 取过去 **60 个交易日** 的特征序列构成单步状态 $S_t$：
1. 归一化收盘价序列（normalised close price series）；
2. 过去 1 个月（~21 日）、2 个月（~42 日）、3 个月（~63 日）与 1 年（252 日）收益率，按 60 日 EWMA 波动率缩放至对应时间尺度，例如年收益率：
   $$\tilde{r}_{t-252,t} = \frac{r_{t-252,t}}{\sigma_t \sqrt{252}}$$
3. 归一化 MACD 指标（引自 Baz et al., 2015）：
   $$\mathrm{MACD}_t = \frac{q_t}{\mathrm{std}(q_{t-252:t})}, \quad q_t = \frac{m(S) - m(L)}{\mathrm{std}(p_{t-63:t})}$$
   其中 $m(S), m(L)$ 为价格的指数加权移动平均，基线组合尺度为 $(S_k, L_k) \in \{(8,24), (16,48), (32,96)\}$；
4. 30 日回看窗口的相对强弱指标（RSI，取值 0–100，20 超卖 / 80 超买）。

### 2.2 动作空间、入场/出场与仓位管理
- **离散动作空间（DQN / PG）**: $A_t \in \{-1, 0, 1\}$，分别代表满仓空头、空仓、满仓多头（**目标仓位模式**，而非增减单指令）。相邻两步动作不变则无换手成本；多头翻空头（$1 \to -1$）承担双倍成本。
- **连续动作空间（A2C）**: $A_t \in [-1, 1]$，允许根据信号强弱连续缩放目标仓位。
- **无显式止损/止盈阈值**: 仓位调整与出场完全由 RL 策略隐式学习，并通过下述波动率缩放机制控制风险敞口。

### 2.3 奖励函数与交易成本/风控假设（核心公式）
采用**加性收益**（additive profits，$r_t = p_t - p_{t-1}$）以避免乘性对数收益惩罚大幅财富增长：
$$R_t = \mu \left[ A_{t-1} \frac{\sigma_{\mathrm{tgt}}}{\sigma_{t-1}} r_t - \mathrm{bp} \cdot p_{t-1} \left| \frac{\sigma_{\mathrm{tgt}}}{\sigma_{t-1}} A_{t-1} - \frac{\sigma_{\mathrm{tgt}}}{\sigma_{t-2}} A_{t-2} \right| \right]$$
- $\sigma_{\mathrm{tgt}}$：目标波动率（常数）；$\sigma_{t-1}$：事前波动率估计（$r_t$ 的 60 日 EWMA 标准差）；
- $\mu$：单合约交易乘数常数，论文设为 $1$；
- $\mathrm{bp}$：按成交名义金额计价的成本率（$1\text{ bp} = 0.0001$）。论文特别指出 $\mathrm{bp}$ 在训练中充当**换手正则化项**，大 $\mathrm{bp}$ 会抑制高频翻仓；
- **执行与滑点说明**: 模型未单独拆解冲击成本或盘口滑点，而是以固定费率 $\mathrm{bp}$ 合并吸收摩擦（训练期设为 `0.0020` = 20bp，测试期评估 1bp–45bp 敏感性，25bp 约对应每手 $3.5）。
- **组合构建与二层波动率目标化**: 等权组合 $R_t^{\mathrm{port}} = \frac{1}{N} \sum_{i=1}^N R_t^i$，主表（Table 2）在组合层再叠加一层波动率目标化，使各模型波动率对齐便于横向比较（Appendix B Table 3 报告无二层缩放的原始信号结果）。

### 2.4 三类 DRL 算法与超参数（Table 1）
所有 Actor / Critic 骨干网络均为**双层 LSTM（64 → 32 单元）+ Leaky-ReLU 激活函数**，按资产大类**分别独立训练**，每 **5 年滚动重训一次**并固定参数进行未来 5 年样本外测试（测试总区间 2011–2019）。

| 模型 | $\alpha_{\mathrm{critic}}$ | $\alpha_{\mathrm{actor}}$ | 优化器 | Batch size | $\gamma$ | 训练期 $\mathrm{bp}$ | 回放池 Memory | 目标网络同步 $\tau$ |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| **DQN**（Fixed Q + Double + Dueling） | 0.0001 | — | Adam | 64 | 0.3 | 0.0020 | 5000 | 1000 |
| **PG**（REINFORCE） | — | 0.0001 | Adam | — | 0.3 | 0.0020 | — | — |
| **A2C**（同步优势 Actor-Critic） | 0.001 | 0.0001 | Adam | 128 | 0.3 | 0.0020 | — | — |

关键目标函数：
- **DQN**: $\mathcal{L}(\theta) = \mathbb{E}\big[(Q_\theta(S,A) - (r + \gamma \max_{A'} Q_{\theta'}(S_{t+1}, A')))^2\big]$（注：论文 Eq. 5 印作 $\arg\max$，实际应为 $\max$）；采用 Fixed Q-targets、Double DQN 与 Dueling DQN 三项稳定化技术。
- **PG**: $\nabla_\theta J(\theta) = \sum_{t=0}^{T-1} \nabla_\theta \log \pi_\theta(A_t|S_t) G_t$，回合结束后 Monte Carlo 更新，方差较大。
- **A2C**: $A_{\mathrm{adv}}(S_t, A_t) = R_t + \gamma V(S_{t+1}|w) - V(S_t|w)$，Actor 最大化 $\mathbb{E}[\log\pi(A|S,\theta)A_{\mathrm{adv}}]$，Critic 最小化 TD-error 均方误差。

### 2.5 基准策略
1. **Long Only**
2. **Sign(R)**: $A_t = \mathrm{sign}(r_{t-252:t})$
3. **MACD Signal**: $A_t = \phi(\widetilde{\mathrm{MACD}}_t)$，其中 $\phi(x) = \frac{x \exp(-x^2/4)}{0.89}$

---

## 3. 实证指标与图表核验（2011–2019 样本外）

### 3.1 组合层波动率目标化结果（Table 2，逐项核验原表 PNG）

| 资产大类 | 模型 | E(R) | Std(R) | DD | Sharpe | Sortino | MDD | Calmar | 胜率% | 盈亏比 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Commodity | Long | -0.710 | 0.979 | 0.604 | -0.726 | -1.177 | 0.350 | -0.140 | 0.473 | 0.989 |
| Commodity | Sign(R) | 0.347 | 0.980 | 0.572 | 0.354 | 0.606 | 0.116 | 0.119 | 0.494 | 1.084 |
| Commodity | MACD | -0.171 | 0.978 | 0.584 | -0.175 | -0.293 | 0.190 | -0.060 | 0.486 | 1.026 |
| Commodity | **DQN** | **0.703** | 0.973 | **0.552** | **0.723** | **1.275** | 0.066 | **0.501** | **0.498** | **1.135** |
| Commodity | PG | 0.062 | 0.982 | 0.585 | 0.063 | 0.106 | **0.039** | 0.023 | 0.495 | 1.029 |
| Commodity | A2C | 0.223 | 0.955 | 0.559 | 0.234 | 0.399 | 0.141 | 0.091 | 0.487 | 1.093 |
| Equity Index | **Long** | **0.668** | 0.970 | 0.606 | **0.688** | **1.102** | 0.132 | **0.509** | **0.542** | 0.948 |
| Equity Index | Sign(R) | 0.228 | 0.966 | 0.610 | 0.236 | 0.374 | 0.344 | 0.077 | 0.528 | 0.930 |
| Equity Index | MACD | 0.016 | 0.962 | 0.618 | 0.017 | 0.027 | 0.311 | 0.006 | 0.519 | 0.927 |
| Equity Index | DQN | 0.629 | 0.970 | 0.606 | 0.648 | 1.038 | 0.161 | 0.381 | 0.541 | 0.944 |
| Equity Index | PG | 0.432 | 0.967 | 0.605 | 0.447 | 0.714 | 0.242 | 0.185 | 0.529 | 0.960 |
| Equity Index | A2C | 0.473 | 0.929 | **0.593** | 0.510 | 0.798 | **0.124** | 0.328 | 0.533 | **0.962** |
| Fixed Income | Long | 0.680 | 0.975 | 0.576 | 0.698 | 1.180 | **0.061** | 0.444 | 0.515 | 1.054 |
| Fixed Income | Sign(R) | 0.214 | 0.972 | 0.592 | 0.221 | 0.363 | 0.080 | 0.083 | 0.504 | 1.019 |
| Fixed Income | MACD | 0.219 | 0.967 | 0.579 | 0.228 | 0.380 | 0.065 | 0.123 | 0.486 | **1.101** |
| Fixed Income | **DQN** | **0.908** | 0.972 | **0.562** | **0.935** | **1.617** | 0.062 | **0.543** | 0.515 | 1.098 |
| Fixed Income | PG | 0.705 | 0.974 | 0.576 | 0.724 | 1.225 | **0.061** | 0.436 | **0.517** | 1.052 |
| Fixed Income | A2C | 0.699 | 0.979 | 0.582 | 0.714 | 1.203 | 0.067 | 0.408 | **0.517** | 1.048 |
| FX | Long | -0.344 | 0.973 | 0.583 | -0.353 | -0.590 | 0.423 | -0.097 | 0.491 | 0.979 |
| FX | Sign(R) | -0.297 | 0.973 | 0.592 | -0.306 | -0.502 | 0.434 | -0.111 | 0.499 | 0.954 |
| FX | MACD | 0.006 | 0.970 | 0.582 | 0.007 | 0.011 | 0.329 | 0.002 | 0.493 | 1.029 |
| FX | **DQN** | **0.528** | 0.967 | **0.553** | **0.546** | **0.955** | 0.183 | **0.313** | **0.510** | **1.051** |
| FX | PG | 0.248 | 0.967 | 0.566 | 0.257 | 0.438 | 0.240 | 0.124 | 0.506 | 1.021 |
| FX | A2C | 0.316 | 0.963 | 0.563 | 0.328 | 0.561 | **0.165** | 0.201 | 0.507 | 1.026 |
| **All (50)** | Long | 0.055 | 0.975 | 0.598 | 0.058 | 0.092 | 0.071 | 0.013 | 0.520 | 0.933 |
| **All (50)** | Sign(R) | 0.429 | 0.972 | 0.582 | 0.441 | 0.737 | 0.038 | 0.201 | 0.510 | 1.031 |
| **All (50)** | MACD | 0.089 | 0.978 | 0.582 | 0.091 | 0.153 | 0.008 | 0.035 | 0.493 | 1.043 |
| **All (50)** | **DQN** | **1.258** | 0.976 | **0.567** | **1.288** | **2.220** | **0.002** | **1.025** | **0.543** | **1.043** |
| **All (50)** | PG | 0.740 | 0.980 | 0.593 | 0.754 | 1.247 | 0.012 | 0.480 | 0.533 | 0.990 |
| **All (50)** | A2C | 1.024 | 0.975 | 0.573 | 1.050 | 1.785 | 0.007 | 0.685 | 0.538 | 1.021 |

### 3.2 关键实证发现与来源局限核验
- **未加二层缩放的原始信号全品种结果（Appendix B Table 3）**: DQN 夏普 1.258（Sortino 2.111，MDD 0.008），A2C 夏普 0.969（Sortino 1.601），PG 夏普 0.602，Sign(R) 0.291，MACD -0.080，Long -0.036。
- **交易成本敏感性（Figure 2 visually verified）**: 1bp–45bp 梯度测试表明，DQN 与 A2C 在 **25bp** 单边成本率下仍维持正夏普（约 0.1–0.3 区间，对应每手约 $3.5），而 Sign(R)/MACD 在 10bp 以上迅速转负。
- **为何 DQN 击败 A2C**: 作者通过 Figure 3 下图指出 A2C 的换手率高于 DQN，导致单次换手平均收益被摩擦侵蚀；DQN 的离散目标仓位 $\{-1,0,1\}$ 与高训练费率 $\mathrm{bp}=20\text{bp}$ 天然诱导更强持仓惯性。
- **局限性/注意事项**:
  1. 样本仅覆盖 2011–2019（股指处于长牛，故股指板块 Long-Only 夏普 0.688 略高于 DQN 0.648），未经过 2020/2022 极端危机检验；
  2. 线性效用函数（风险中性）未直接优化 Sharpe 或下行风险（作者在 Conclusion 中提出未来引入 Distributional RL 与 CVaR——这正好由本文同批的 Hêche & Nigro 2025 推进）；
  3. **未报告**具体 $\sigma_{\mathrm{tgt}}$ 数值与二层组合波动率目标化窗口长度；
  4. **未报告** MDD 数值单位差异（Table 2 中 All-DQN `MDD=0.002` 与 `E(R)=1.258, Std=0.976` 明显是按无量纲净值或论文特定口径计算的归一化比值，复现时需以实际权益曲线重新标定）。

---

## 4. 跨资产与国内商品/股指/国债期货及 HFT 迁移评估

| 评估维度 | 迁移判定 | 具体映射与改造建议 |
|---|---|---|
| **A 股低频/中频 (`Ashare_LFT`)** | `adapt_needed` | 仅需日频 OHLCV，无 L3 依赖；但 A 股个股受 T+1、做空受限（融券成本远超 20bp）及涨跌停制约，建议改造成**宽基/行业 ETF 或股票多头仓位择时**（动作空间改为 $\{0, 0.5, 1\}$ 或 $[0,1]$）。 |
| **国内商品期货 (`Futures`)** | `direct`（日频/分钟 CTA） | **可直接用于分钟/日频 CTA**：状态仅依赖复权收盘价与波动率归一化动量/MACD/RSI，无需 L3 逐笔数据。建议按黑色、有色、能化、农产品、贵金属分板块池化训练（复刻按资产类分组原则），并加入基差/展期因子与国内实际滑点（双边 1–3 tick + 手续费）。 |
| **国内股指/国债期货 (`Futures`)** | `direct`（日频/分钟 CTA） | IF/IH/IC/IM 及 T/TF/TL/TS 均可直接部署；特别需注意论文中**贴水/升水换月**口径——国内需用前复权或基差剥离连续合约（避免移仓跳空污染 $r_t = p_t - p_{t-1}$），且股指期货日内/隔夜成本差异明显。 |
| **500ms 五档快照近似替代 L3** | 不涉及 | 本策略纯日频 OHLCV 驱动，**完全不依赖 L3 逐笔委托/成交**，亦无需 500ms 快照近似。 |
| **高频做市/执行 (`hft_maker`)** | 间接参考 | 不可直接用于毫秒级做市（无盘口深度与队列位置建模），但其**波动率目标缩放加性成本奖励结构**与**目标仓位动作空间设计**可迁移至分钟级执行或低延迟方向性库存偏移控制（状态替换为 OFI/微价格偏移/波动率估计，成本项 $\mathrm{bp}$ 映射为实际半价差与冲击）。 |

---

## 5. 衍生策略/信号/模块卡片清单

已结构化写入 `raw_sources/github/staging/wave_g9_a.jsonl`（共 **4 张**卡片）：

1. `KB_arxiv_1911_10107_01_VOL_SCALED_ADD_REWARD` — 波动率目标缩放加性收益与换手成本奖励函数
2. `KB_arxiv_1911_10107_02_MULTI_HORIZON_MACD_STATE` — 多尺度波动率归一化动量与 MACD/RSI 60日状态特征组
3. `KB_arxiv_1911_10107_03_LSTM_DUELING_DDQN_TRADER` — 双层 LSTM + Dueling/Double DQN 离散目标仓位交易策略
4. `KB_arxiv_1911_10107_04_LSTM_A2C_CONT_TRADER` — 双层 LSTM + A2C 连续目标仓位期货交易策略
