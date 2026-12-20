---
schema_version: '2.0'
doc_id: arxiv_2011_09607
title: 'FinRL: A Deep Reinforcement Learning Library for Automated Stock Trading in Quantitative Finance'
source_type: academic_paper
institution: Columbia_AI4Finance_NYUSH
institution_type: academic
source_channel: arXiv q-fin.TR
series: NeurIPS 2020 Deep RL Workshop / arXiv v2
authors:
- Xiao-Yang Liu
- Hongyang Yang
- Qian Chen
- Runjia Zhang
- Liuqing Yang
- Bowen Xiao
- Christina Dan Wang
report_date: '2022-03-02'
year: '2022'
publish_date: '2022-03-02'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
- etf_lof
applicable_assets:
- equity
- etf_lof
- futures_index
- futures_commodity
- fx_crypto
migration_matrix:
  cn_equity: direct
  futures_commodity: adapt_needed
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: ai_ml_infrastructure
strategy_tracks:
- dl_rl_gp_mining
- cs_multifactor
- crowding_sentiment_timing
economic_l1:
- ml_composite_meta
- behavioral_crowding
economic_l2:
- rl_dynamic_weighting
- crowding_bubble_risk
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
- price_intraday_1m
reproducibility: needs_feature_eng
methodology:
- reinforcement_learning
- deep_learning
- closed_form_formula
kb_status: tier1_verified
external_report_ids: []
source_url: https://arxiv.org/abs/2011.09607
digest_rel_path: digests/2022/Columbia_AI4Finance_NYUSH/2022-03-02_finrl_drl_stock_trading.md
abstract: 论文提出三层模块化开源深度强化学习量化交易框架 FinRL（环境层/代理层/应用层），将股票自动化交易建模为纳入交易成本、买卖价差与风险厌恶湍流度门控的马尔可夫决策过程（MDP），内置 DQN/DDPG/PPO/SAC/A2C/TD3/MADDPG 等算法，并覆盖单股交易、多股交易与组合配置三类基准任务。在 2019-01-01 至 2020-09-23 美股回测中，PPO 单股/ETF 交易夏普比率 1.10–1.49（基准 S&P 500 为 0.74），DJIA 30 成分股 TD3/DDPG 多股交易夏普 1.38/1.28、组合配置夏普 1.03/0.98（基准 DJIA 0.48、最小方差 0.44）。
---

# FinRL：面向自动化股票交易的深度强化学习量化框架

## 1. 元数据与来源说明

| 字段 | 核验内容 |
| :--- | :--- |
| 论文标题 | FinRL: A Deep Reinforcement Learning Library for Automated Stock Trading in Quantitative Finance |
| 作者 | Xiao-Yang Liu*, Hongyang Yang*, Qian Chen, Runjia Zhang, Liuqing Yang, Bowen Xiao, Christina Dan Wang†（*同等贡献，†通讯作者） |
| 机构 | Columbia University（EE/Statistics/CS）、AI4Finance LLC、Ion Media Networks、Imperial College London、New York University (Shanghai) |
| 标识符 | `arXiv:2011.09607v2 [q-fin.TR]`；初版发表于 NeurIPS 2020 Deep Reinforcement Learning Workshop（Vancouver, Canada） |
| 核验日期 | 2022-03-02（arXiv v2 PDF 第 1 页侧栏日期）；v1 会议年份 2020 |
| 代码仓库 | `https://github.com/AI4Finance-LLC/FinRL-Library`（论文摘要披露） |
| 原文链接 | `https://arxiv.org/abs/2011.09607` |
| 本地源文件 | `raw_sources/github/track_a/CTA-Quant-Papers/62_Deep_RL_Automated_Stock_Trading_Yang2020.pdf`（共 12 页） |
| 核验方式 | 全文 `pdftotext` 提取 + 第 1、6、7、8 页高分辨率图像人工复核公式、算法对比表及 Table 1/2 配色 |

## 2. 核心逻辑、精确公式与实现口径

### 2.1 三层架构与 MDP 建模

FinRL 采用三层解耦架构（Figure 1）：**金融市场环境层（Environment）** $\to$ **DRL 交易代理层（Agent）** $\to$ **交易应用层（Application）**。底层环境基于 OpenAI Gym 时间驱动仿真器实现，内置 6 大指数市场接口（NASDAQ-100、DJIA、S&P 500、HSI、SSE 50、CSI 300）及自定义数据导入接口，支持日频、小时频与分钟频粒度。

自动交易被建模为马尔可夫决策过程（MDP）$(S, A, r, P, \gamma)$：

1. **状态空间 $S_t$**：
   - 账户现金余额 $b_t \in \mathbb{R}_+$；
   - 当前持仓股数 $h_t \in \mathbb{Z}_+^n$（$n$ 为标的数）；
   - 行情特征：收盘价 $p_t \in \mathbb{R}_+^n$、开/高/低价 $o_t, h_t, l_t \in \mathbb{R}_+^n$（原文对持仓与最高价符号均记作 $h_t$，实现中应区分）、成交量 $v_t \in \mathbb{R}_+^n$；
   - 技术指标：MACD $M_t \in \mathbb{R}^n$、RSI $R_t \in \mathbb{R}_+^n$ 等；
   - 风险状态：金融湍流度指标 $turbulence_t \in \mathbb{R}$。

2. **动作空间 $A_t$**：
   - 离散单股场景：$a \in \{-1, 0, 1\}$（卖出、持有、买入）；
   - 多股/多数量场景：$a \in \{-k, \dots, -1, 0, 1, \dots, k\}$，表示对单标的卖出或买入至多 $k$ 股；
   - 组合配置场景：由连续动作 Actor-Critic 网络输出权重或调仓向量。

3. **奖励函数 $r(s, a, s')$**（内置三种标准形式）：
   - 组合净值增量：
     $$r(s, a, s') = v' - v$$
   - 组合对数收益率：
     $$r(s, a, s') = \log\left(\frac{v'}{v}\right)$$
   - 窗口夏普比率（$R_t = v_t - v_{t-1}$，$t=1,\dots,T$）：
     $$S_T = \frac{\operatorname{mean}(R_t)}{\operatorname{std}(R_t)}$$
   - 亦支持用户自定义加入波动率缩放惩罚、交易成本或风险厌恶项。

### 2.2 内置 DRL 算法矩阵（Figure 2）

| 算法 | 类别 | 状态-动作空间 | 适用演示任务 | 核心改进特性 |
| :--- | :--- | :--- | :--- | :--- |
| DQN / Double DQN / Dueling DQN | Value-based | 仅离散 | 单股交易 | Target network + 经验回放；Double 降高估；Dueling 分离状态价值与优势头 |
| DDPG | Actor-Critic | 仅连续 | 多股交易、组合配置 | 深度确定性策略梯度，擅长高维连续动作 |
| A2C | Actor-Critic | 离散与连续 | 全部三类任务 | 优势函数 + 并行梯度更新，大批量更稳定 |
| PPO | Actor-Critic | 离散与连续 | 全部三类任务 | 裁剪代理目标函数，方差更小、实现稳健 |
| SAC | Actor-Critic | 仅连续 | 多股交易、组合配置 | 最大熵正则化，平衡探索-利用、提升稳定性 |
| TD3 | Actor-Critic | 仅连续 | 多股交易、组合配置 | Clipped Double Q + 延迟策略更新 + 目标策略平滑 |
| MADDPG | Actor-Critic | 仅连续 | 多股交易、组合配置 | 多智能体协同/竞争扩展 |

### 2.3 交易摩擦与金融湍流度风险门控（Section 4.4）

1. **交易成本参数化**：支持按笔固定费用（Flat fee）或按成交额比例费率（原文以 `1/1000`、`2/1000` 作为常用示例）；流动性成本通过将买卖价差（Bid-Ask Spread）叠加至收盘成交价进行模拟。
2. **金融湍流度熔断指标**（引用 Kritzman & Li, 2010，原文 Eq. (1)）：
   $$\text{turbulence}_t = (\mathbf{y}_t - \boldsymbol{\mu})\,\boldsymbol{\Sigma}^{-1}\,(\mathbf{y}_t - \boldsymbol{\mu})' \in \mathbb{R}$$
   其中 $\mathbf{y}_t \in \mathbb{R}^n$ 为当期资产收益向量，$\boldsymbol{\mu} \in \mathbb{R}^n$ 为历史收益均值向量，$\boldsymbol{\Sigma} \in \mathbb{R}^{n\times n}$ 为历史收益协方差矩阵。实质为横截面收益对历史均值与协方差结构的马氏距离平方。**风控触发规则**：当 $\text{turbulence}_t$ 超过预设阈值时，代理暂停买入并逐步卖出全部持仓。

### 2.4 数据划分与核验回测结果（Tables 1–2，Figures 3–5）

- **数据划分示意图（Figure 3）**：训练集 `2009-01-01` 至 `2015-10-01`、验证集 `2015-10-01` 至 `2016-01-01`、测试/交易集 `2016-01-01` 至 `2020-09-23`（支持按日/月/季/年滚动重训）。
- **单股交易表现（Table 1，PPO，2019-01-01 至 2020-09-23，初始资金 \$100,000）**：

| 指标 | SPY | QQQ | GOOGL | AMZN | AAPL | MSFT | S&P 500 基准 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 期末净值 | 127,044 | 163,647 | 174,825 | 192,031 | 173,063 | 172,797 | 133,402 |
| 年化收益 | 14.89% | 32.33% | 37.40% | 44.94% | 36.88% | 36.49% | 17.81% |
| 年化波动 | 9.63% | 27.51% | 33.41% | 29.62% | 25.84% | 33.41% | 27.00% |
| 夏普比率 | **1.49** | 1.16 | 1.12 | 1.40 | 1.35 | 1.10 | 0.74 |
| 最大回撤 | 20.93% | 28.26% | 27.76% | 21.13% | 22.47% | 28.11% | 33.92% |

- **多股交易与组合配置（Table 2，DJIA 30 成分股，2019-01-01 至 2020-09-23，初始资金 \$1,000,000）**：
  原表以字体颜色区分两类任务（橙色为**多股交易**，蓝色为**组合配置**），已通过第 8 页原图核验：

| 指标 | TD3（多股交易） | TD3（组合配置） | DDPG（多股交易） | DDPG（组合配置） | Min-Var | DJIA 基准 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 期末净值 | 1,403,337 | 1,381,120 | 1,396,607 | 1,281,120 | 1,171,120 | 1,185,260 |
| 年化收益 | 21.40% | 17.61% | 20.34% | 15.81% | 8.38% | 10.61% |
| 年化波动 | 14.60% | 17.01% | 15.89% | 16.60% | 26.21% | 28.63% |
| 夏普比率 | **1.38** | 1.03 | 1.28 | 0.98 | 0.44 | 0.48 |
| 最大回撤 | 11.52% | 12.78% | 13.72% | 13.68% | 34.34% | 37.01% |

### 2.5 关键审阅警示（Caveats）

1. **未披露实测摩擦与超参细节**：正文仅说明支持费率（如千一/千二）和价差参数，但 Table 1/2 未报告具体采用的佣金率、滑点、湍流度阈值、网络结构与训练随机种子数；换手率、胜率亦**未报告**。
2. **基准口径错位**：Table 1 使用 S&P 500 指数作为单只科技股（AAPL/AMZN/GOOGL/MSFT/QQQ）PPO 交易的对比基准，未提供标的自身的买入持有（Buy-and-Hold）收益作为对照（2019–2020 年美股科技龙头本身大幅跑赢 S&P 500）。
3. **测试区间与图 3 不一致**：Figure 3 绘制测试集自 `2016-01-01` 起，而 Table 1 与 Table 2 仅报告 `2019-01-01` 至 `2020-09-23`（含 2020 年初新冠熔断），存在区间截取说明缺失。
4. **单次实验无统计显著性**：未报告多随机种子（multi-seed）均值±标准差，DRL 对种子与超参高度敏感。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)

- **直接可用模块**：`turbulence_t` 湍流度指标可直接用于宽基指数（沪深 300/中证 500/中证 1000）或行业指数层面的极端波动风险开关，作为仓位降档或熔断过滤条件，计算开销极低且无前视偏差（仅用滚动历史 $\boldsymbol{\mu}, \boldsymbol{\Sigma}$）。
- **需改造环节**：FinRL 默认环境允许无涨跌停与无 T+1 限制的连续调仓；迁移至 A 股需加入 T+1 可卖股数约束、涨跌停拒单、停牌掩码、印花税（仅卖出）与整手（100 股）约束。此外，直接端到端输出 300–5000 只股票仓位易过拟合，更务实的用法是用 PPO/TD3/SAC 在 5–15 个正交风格/Alpha 因子上做**动态因子权重分配**或仓位择时。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)

- **可直接用于分钟/日频 CTA**：
  - `turbulence_t` 跨品种收益率马氏距离可直接用于多品种 CTA 组合（如黑色/有色/能化/股指）的尾部相关性突变预警与保证金降杠杆门控。
  - PPO/TD3 组合配置架构可迁移至日频/分钟频股指期货（IF/IH/IC/IM）或商品主力连续合约的动态权重配置，需补齐保证金占用、逐日盯市与展期换月（Roll Yield）调整。
- **可用 500ms 五档快照近似替代 L3**：FinRL 原文仅使用 OHLCV + 简单技术指标，不依赖 L3 数据；若下沉至分钟/秒级执行，可用 500ms 五档盘口价差/失衡度替换原始闭合价特征。
- **依赖逐笔委托无法直接复现**：无此依赖；论文不涉及 L3 逐笔委托队列建模。

### 3.3 高频做市/执行 (`hft_maker`)

- **状态变量与控制映射**：论文为日频/分钟频低频资产配置仿真框架，未考虑盘口排队位置、撤单率与逆向选择成本。但其中的三层架构思想（状态观测 $\to$ 动作 $\to$ 带风控惩罚奖励）可用于离线强化学习训练做市/执行的**高层风控调参器**（如将 `turbulence_t` 映射为短期价格冲击regime开关，动态放大报价价差或收紧最大库存阈值）；底层毫秒级挂撤单与库存偏斜仍需结合 Avellaneda-Stoikov / 队列模型实现。

### 3.4 可直接落地的候选因子/信号表达式清单

1. **金融湍流度极端风险因子（可执行公式）**：
   `turbulence_t = (r_t - rolling_mean(r, W)) @ inv(rolling_cov(r, W)) @ (r_t - rolling_mean(r, W)).T`（建议对样本协方差加 Ledoit-Wolf 收缩或岭正则项防止奇异）。
2. **湍流度熔断仓位开关**：
   `risk_scale_t = 0.0 if turbulence_t > quantile(turbulence_{t-W:t-1}, q) else 1.0`（或使用渐进式线性降仓）。
3. **FinRL DRL 收益-回撤复合奖励模板**：
   `r_t = log(v_t / v_{t-1}) - c_tx * abs(delta_w_t).sum() - lambda_turb * max(0, turbulence_t - tau)`（作为 RL 代理训练接口）。
