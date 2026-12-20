---
schema_version: '2.0'
doc_id: arxiv_2503_21422
title: 'From Deep Learning to LLMs: A Survey of AI in Quantitative Investment'
source_type: academic_paper
institution: HKUST
institution_type: academic
source_channel: arXiv:2503.21422v1 [q-fin.CP]
series: arXiv Preprint
authors:
- Bokai Cao
- Saizhuo Wang
- Xinyi Lin
- Xiaojun Wu
- Haohan Zhang
- Lionel M. Ni
- Jian Guo
report_date: '2025-03-27'
year: '2025'
publish_date: '2025-03-27'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- equity
applicable_assets:
- equity
- multi_asset
- etf_lof
- futures_commodity
- futures_index
- fx_crypto
migration_matrix:
  cn_equity: direct
  futures_commodity: adapt_needed
  futures_index: adapt_needed
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: market_survey
strategy_tracks:
- dl_rl_gp_mining
- nlp_filings_sentiment
- graph_network_spillover
- optimal_execution_tca
economic_l1:
- ml_composite_meta
- network_graph_alt
economic_l2:
- dl_sequence_embedding
- gp_symbolic_alpha
- rl_dynamic_weighting
- nlp_text_sentiment
- supply_chain_industry_graph
input_freq: unspecified
holding_horizon: multi_horizon
data_tiers:
- price_daily_ohlcv
- l2_orderbook_snapshot
- fundamental_pit
- alt_text_nlp_graph
reproducibility: conceptual_only
methodology:
- deep_learning
- nlp_llm
- reinforcement_learning
- graph_network
- symbolic_gp_agent
- convex_portfolio_opt
kb_status: tier1_verified
external_report_ids:
- arXiv:2503.21422v1
source_url: https://arxiv.org/abs/2503.21422
digest_rel_path: digests/2025/HKUST/2025-03-27_arxiv_2503_21422_survey_dl_to_llms_quant.md
abstract: 港科大（广州）与 IDEA Research 发布的量化投资 AI 综述（37 页，186 篇参考文献），以 Alpha 策略全流水线（数据处理 → 模型预测 → 组合优化 → 订单执行 → 监控反馈）为骨架，系统梳理了量化研究从传统统计人工特征到深度学习端到端建模、再到 LLM 预测器与多智能体（Agent）自动化的三阶段范式演进。重点分类总结了四类金融数据模态、时空图建模与目标函数、学习型与 RL 组合优化/订单执行框架、Embedding 与 Prompt 两类 LLM 情绪及关系图表示、以及 Alpha-GPT/FinMem/FinAgent/FinRobot/FinCon/TradingAgents/InvestorBench 等代表性系统，并从数值推理短板、语义与市场情绪错位、延迟瓶颈、风控/冲击成本缺失等维度指出现有 LLM 落地的机构级鸿沟。
---

# From Deep Learning to LLMs: A Survey of AI in Quantitative Investment

## 1. 元数据与来源说明

- **论文标题**：From Deep Learning to LLMs: A Survey of AI in Quantitative Investment
- **作者**：Bokai Cao、Saizhuo Wang、Xinyi Lin、Xiaojun Wu、Haohan Zhang、Lionel M. Ni（港科大广州 / 港科大 & IDEA Research）、Jian Guo（通讯作者，IDEA Research）
- **主导机构**：`HKUST`（The Hong Kong University of Science and Technology (Guangzhou) & IDEA Research，academic）
- **日期与标识符**：`arXiv:2503.21422v1 [q-fin.CP]`，提交日期 **2025-03-27**（PDF 页眉套用 ACM 模板默认占位符 `August 2018`，实际引用文献覆盖至 2025 年，如 Anis & Kwon 2025）
- **原始链接**：`https://arxiv.org/abs/2503.21422`
- **本地核验来源**：`/home/xav/project/Research_KB/raw_sources/github/arxiv_pdfs/2503.21422v1_Survey_DL_to_LLMs_Quant_HKUST_2025.pdf`（共 37 页，186 篇参考文献；已通过 `pdftotext -layout` 提取全文，并结合 `read_file` 图像核验第 1 页封面、第 4/6/23 页框架与分类图）。
- **定位说明**：本文为**系统性综述论文（Survey）**，不含单一自建因子公式与统一横向基准回测；所有实证数字均转引自各原论文（下文严格标注原文献编号与文中原始表述，未报告指标不予虚构）。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 三阶段演进与 Alpha 闭环流水线（Section 1–2, Fig. 1–3）

- **三阶段演进**：
  1. **传统统计阶段**：人工设计符号因子 + 线性/统计计量模型，重度依赖研究员经验；
  2. **深度学习（DL）阶段**：可扩展表征学习贯穿数据到执行，捕获时空依赖与非线性关系，但面临过拟合、黑盒可解释性与多模态推理局限；
  3. **LLM 与智能体（Agent）阶段**：由“AI 辅助预测（AI-powered）”转向“AI 自主工作流（AI-automated）”，同时扮演**预测器（Predictor）**与**智能体（Agent）**两类角色。
- **Alpha 策略闭环流水线（Fig. 3）**：
  - **投研端**：`Pre-processing`（缺失填充/清洗/标准化）→ `Factor mining`（合成/提取/筛选）→ `Modelling`（学习/推理）→ `Portfolio optimization`（收益目标/风险约束/求解）
  - **执行端**：`Order execution`（拆单调度/算法交易/低延迟网络编程）
  - **监控反馈**：`Risk analysis`（分解/度量/管理）闭环反馈至组合约束与权重调整。

### 2.2 金融数据四模态与因子工程谱系（Section 3.1, Table 1）

| 数据模态 | 子类与特征 | 典型实例 | 代表方法/文献 |
| :--- | :--- | :--- | :--- |
| **Numerical（数值）** | 规则/不规则行情 + 低频基本面 | 1min K 线、Tick 级 LOB、财务报表 | DeepLOB [184]、[16, 131, 134, 149] |
| **Relational（关系）** | 两两有向/无向边 $(v_1, r, v_2)$、超边 $R=\{n_i\}\subseteq V$ | 知识图谱、产业链、概念/行业超图 | RSR [46]、ST-Trader [58]、[127, 159] |
| **Alternative（另类）** | 文本、图像及其他模态 | 社交媒体/新闻、卫星图像、WiFi/手机信令 | [59, 64, 87, 101, 118, 128] |
| **Simulation（仿真）** | 规则、时序生成、订单流、多智能体四类 | VAE/GAN/Diffusion、MarS、DiGA、ABIDES | Tail-GAN [32]、MarS [84]、DiGA [61]、ABIDES [18] |

- **特征工程二分法（Section 3.1.2）**：
  - **符号因子（Symbolic factors）**：可读性强，依赖遗传编程（GP [14, 121, 179]）与神经符号回归（AlphaEvolve [34, 167]），受限于算子空间与多样性；
  - **机器学习因子（ML factors）**：如 FactorVAE [42] 等编码器-解码器隐表示或模型预测输出，表达能力强但可解释性受限。

### 2.3 深度学习在 Alpha 流水线的四环节架构（Section 3.2–3.4）

1. **模型预测 — 依赖建模与优化目标**：
   - **时序建模**：CNN [24, 57, 112]、RNN/LSTM [108, 177]、Transformer [148] 及不规则时间间隔衰减/订单分段建模（[185, 66]）；
   - **空间建模**：隐式自注意力（无先验图 [46]）vs 显式稀疏图/图结构学习（GNN/GAT/超图 [74, 77, 127, 159, 186]）与扩散图生成（DiffStock [36, 166]）；
   - **时空耦合**：解耦式（先空间超图再时序卷积 [58]、MATCC [20]）vs 耦合式 [127, 140]；
   - **优化目标**：
     - 中间目标（Intermediary）：单资产回归（MSE）/分类（CE，如 LARA 去噪采样重标注 [172]）、截面相对排序（pair-wise 局部排序 [41] 与 IC/global 排序）；
     - 端到端目标（End-goal）：直接以组合收益率/夏普比率优化仓位向量（如 Deep Inception Networks [96]），但受限于数据量与任务复杂度。
2. **组合优化（Section 3.3）**：
   - 传统方法：单期 Markowitz 均值-方差（+换手/稀疏正则、协方差降维估计、VaR/CVaR 风险度量）与多期在线学习/随机控制（Follow-the-Winner / Follow-the-Loser [81]）；
   - 学习增强型：残差因子分布预测 + Markowitz（[63]）、NN 预测收益风险后接入优化器（[103]）、连续时间 GBM 随机控制高斯策略（[141]）；
   - 端到端 RL：纯收益回报（[65]）、夏普奖励策略梯度（[143]）、相邻期仓位 $L_1$ 换手惩罚成本敏感 DRL（[182]）、元学习多风格选择（[110]）。
3. **订单执行（Section 3.4）**：
   - 传统最优控制：Bertsimas-Lo [12] 与 Almgren-Chriss [7] 离散模型、GBM 连续随机控制 [48, 72] 及非线性/随机流动性与临时均值回归冲击推广（Almgren 2003/2012 [5, 6]、Fouque et al. [49]）；
   - 强化学习框架：`State`（剩余时间/当前持仓/LOB）、`Action`（报单/改单/撤单）、`Reward`（交易成本与市场冲击）。代表作：Q-learning 扩展 A-C [56]、DQN 拆单 [89]、零期末库存 Double-DQN [109]、PPO 端到端执行 [35, 90]、多资产策略蒸馏 [44]、多智能体仿真与鲁棒性验证 [91, 92]。

### 2.4 LLM 作为预测器与智能体的系统分类（Section 4, Fig. 7–9）

#### （1）LLM-Based Predictor（Section 4.1）
- **Embedding 分类器**：BERT/RoBERTa、FinBERT（Araci [9]、Zhuang et al. [98]）、FinLlama（基于 Llama-2-7B 微调 [79]）；以及建模**新闻间交互网络**的 **FININ [144]**（预训练向量 + 金融理论影响量化器，不做微调）。
- **Prompt 情绪分类**：Lopez-Lira & Tang [99] 验证 ChatGPT 对美股新闻标题分类信号在控制传统资产定价因子后仍具显著预测力；[175] 将相似方法迁移至**中国 A 股中文财经新闻**；[156] 融合结构化量价与推文做多模态判断。
- **关系图构建**：从文本/音视频/新闻中抽取静态或动态金融关系图（REFinD [71]、**FinDKG [86]** 动态全球金融知识图谱、CMIN [100] 基于转移熵因果注意力融合文本与股票相关性）。
- **直接时序与风险预测**：零样本时序预测 [53]、重编程对齐语言空间 **TIME-LLM [67]** 与 **S2IP-LLM [117]**；金融领域 **GPT-4 CoT 多模态预测 NASDAQ-100 [168]**（优于 ARMA-GARCH 与 GBDT）及 **RiskLabs [19]**（融合财报电话会文本+语音语调+行情+新闻，多任务预测波动率与 VaR）。

#### （2）领域金融 LLM 与直接因子生成（Section 4.2.1）
- **金融大模型**：英文（BloombergGPT [151]、FinGPT [164]、PIXIU [157]）；中文（CFGPT [83]、DISC-FinLLM [25] 及 [152, 181]）。
- **直接因子挖矿 Agent**：
  - **Alpha-GPT [145]** 与 **Alpha-GPT 2.0 [171]**：人机交互式因子挖掘，迭代提案、人工反馈并输出可执行因子代码，实现“从挖掘到建模与分析”闭环自动化；
  - **Cheng & Tang [26]**：仅向 ChatGPT/GPT-4 提供数据结构 Schema（防数据窥探），由其先验知识直接提出并编写新股票收益因子 Python 代码；
  - **Kim, Muhn & Nikolaev [73]**：LLM 分析财报并预测未来盈利趋势，构造调仓策略。

#### （3）LLM-Based Quant Agent 架构演进（Section 4.2.2–4.2.3）

| 系统/框架 | 核心架构特征 | 综述引用之关键实验表现（如原文报告） |
| :--- | :--- | :--- |
| **FinMem [169]** | 画像（Profiling）+ 分层记忆（Working + 长短期分层）+ 决策引擎 | 在复杂行情下累计收益与夏普优于基线交易智能体（具体数值未在综述正文列出） |
| **FinAgent [180]** | 多模态（数值/文本/视觉）+ 双层反思（Dual-level reflection）+ 工具增强 | 在 6 个股票与加密货币数据集上显著优于 SOTA 基线 |
| **FinVision [45]** | 多模态多智能体（新闻摘要 + K 线技术分析 + 历史信号反思） | 优于买入持有与 RL；训练周期显著短于 FinAgent（绝对收益略低于 FinAgent） |
| **FinRobot [165]** | 开源四层平台（Agent / 算法 / LLMOps&DataOps / 多源基座 + Smart Scheduler） | 验证了市场预测与文档分析有效性 |
| **FinCon [170]** | 机构“经理-分析师”层级协作 + 双层风控自我批评信念更新 | 单股：CR **82.871%**、SR **1.972%**\*；组合：CR **113.836%**、SR **3.269%**\*（原文 Sharpe Ratio 后疑误印 `%` 号） |
| **TradingAgents [155]** | 模拟交易公司多角色辩论（基本面/情绪/技术分析师 + 交易员） | 累计收益、夏普与最大回撤均显著优于基线 |
| **InvestorBench [82]** | 统一评测基准（股票/加密/ETF，含感知/画像/记忆/行动模块） | 闭源大模型整体优于开源与领域微调模型；开源大模型随参数量提升表现变强 |

### 2.5 机构级落地瓶颈与研究鸿沟（Section 3.5 & 4.3）

1. **语言情绪 vs 市场情绪错位**：LLM 依赖语言线索而非定价预期差，容易误判“利好出尽”等情形；需结合历史量价、波动率与盈利预期做跨模态对齐或 RL 校准。
2. **数值表征与推理短板**：文本 Token 化破坏低信噪比连续数值序列精度；综述建议将传统 DL/计量模型作为**工具（Tool）**由 LLM Agent 编排调用，或采用量子化/专用数值编码器与分位数回归融合。
3. **实时延迟瓶颈**：零样本/CoT 推理难以满足毫秒级市场响应，需向轻量化微调模型或“慢思考 LLM + 快响应数值模型（如卡尔曼滤波/传统回归）”混合架构演进。
4. **跨资产关系缺失**：直接用于时序预测的 LLM 缺乏显式截面关系机制，需引入图学习/动态知识图谱（如 FinDKG）嵌入。
5. **组合风控与执行摩擦盲区**：现有 Agent 多聚焦**单资产无摩擦交易**，普遍缺乏多资产分散化约束、CVaR 尾部风险控制、交易成本建模与 LOB 市场冲击仿真。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频（`Ashare_LFT`）
- **迁移判定**：`direct`（文献中已有 [175] 中文财经新闻情绪、[25, 83] 中文金融 LLM 及 Alpha-GPT [145, 171] 的 A 股实践脉络）。
- **落地建议**：
  1. **因子挖掘层**：采用 `Alpha-GPT / Schema-only` 模式辅助人工研究员快速生成并验证可解释符号因子表达式（避免黑盒过拟合）；
  2. **另类数据层**：用微调后的开源中文 LLM / FinBERT 离线批处理公告、研报、电话会与股吧新闻，构造**截面情绪修正 + 产业链动态知识图谱（FinDKG 式）**，对齐次日/周度收益并控制行业/市值暴露；
  3. **组合优化层**：绝不能将 LLM 直接输出当做仓位，应将 LLM 情绪/盈利预测作为预期收益输入，交由成熟的带换手惩罚与行业中性约束的凸优化器求解。

### 3.2 商品期货 / 股指期货 / 国债期货（`Futures`）
- **迁移分类**：`adapt_needed`（综述主要覆盖股票/加密/ETF；**不适合直接驱动分钟级或 Tick 级交易**，但可改造应用于日/周频基本面与事件驱动维度）。
- **适用边界**：
  - 可用于**日频/周频 CTA 另类情绪与宏观研报汇总**：通过 LLM 从现货资讯、行业库存报告、政策新闻、交易所公告提取供给/需求冲击方向与宏观通胀/流动性叙事（适配国债期货政策文本情绪、商品基本面多空评分）；
  - **禁止直接将 LLM 用于 500ms 快照或逐笔委托高频预测**（延迟与数值精度严重不匹配）；
  - 期货执行端可借鉴 Section 3.4 中的 **成本敏感 DRL / Almgren-Chriss + PPO 执行框架**（依赖 500ms 盘口或 L3 逐笔仿真环境，如 MarS/ABIDES）。

### 3.3 高频做市/执行（`hft_maker`）
- **映射定位**：综述 3.4 节为执行算法提供了完整路线图：在高频/日内大单执行层，`hft_maker` 应聚焦 **Almgren-Chriss 离散/连续最优控制** 的改进（非线性冲击、临时均值回归）与 **PPO / Double-DQN 拆单状态机**（状态：`remaining_time, inventory, LOB_imbalance/spread`；动作：`limit/market/modify/cancel`；奖励：实施差额 + 冲击成本 + 期末库存惩罚）。LLM 仅可处于离线层（构建仿真环境、总结 TCA 归因报告或自动化搜索执行超参数）。

### 3.4 可直接落地的候选因子/信号/工作流清单

> 注：本篇为综述，下列条目对应综述归纳的代表性方法范式与概念信号（均标注 `is_executable_dsl: false`）。

1. **Prompt 结构化新闻情绪信号（LLM-Prompt Sentiment）**：`LLM_Prompt_Classify(news_headline) in {-1, 0, +1}`（对应 [99, 175]，日频聚合为股票截面多空得分）。
2. **新闻交互网络影响因子（FININ News Influence）**：`f_quantify(Embed(news_i), NewsGraph_Interact, MarketState)`（对应 [144]，刻画多条新闻共振放大效应）。
3. **动态知识图谱关系嵌入信号（FinDKG / GNN）**：`GNN(H_t, G_t^{LLM-DKG}(text, audio, news))`（对应 [86, 114, 163]，提取跨公司/跨产业链动态事件传导）。
4. **LLM 人机协同符号因子生成引擎（Alpha-GPT Agent）**：`AlphaAgent(schema, human_feedback) -> python_factor_expr`（对应 [26, 145, 171]，自动化提出新因子代码并纳入本地回测验收）。
