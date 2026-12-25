---
schema_version: '2.0'
doc_id: amundi_2026_agentic_ai_finance
title: 'Agentic AI for Financial Applications: A Comprehensive Survey'
source_type: academic_paper
institution: Amundi
institution_type: buy_side_quant
source_channel: Amundi Investment Institute Working Paper
series: Working Paper 192
authors:
- Ru Qi Wu
- Frederic Lepetit
report_date: '2026-08-04'
year: '2026'
publish_date: '2026-08-04'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- equity
applicable_assets:
- equity
- etf_lof
- futures_commodity
- futures_index
- futures_treasury
- multi_asset
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: adapt_needed
  futures_index: adapt_needed
  futures_treasury: adapt_needed
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: ai_ml_infrastructure
strategy_tracks:
- dl_rl_gp_mining
- nlp_filings_sentiment
- hft_market_making_lob
economic_l1:
- ml_composite_meta
- network_graph_alt
economic_l2:
- rl_dynamic_weighting
- gp_symbolic_alpha
- nlp_text_sentiment
- multi_factor_combiner
input_freq: unspecified
holding_horizon: multi_horizon
data_tiers:
- alt_text_nlp_graph
- price_daily_ohlcv
- fundamental_pit
reproducibility: conceptual_only
methodology:
- nlp_llm
- reinforcement_learning
- symbolic_gp_agent
- graph_network
- deep_learning
kb_status: tier1_verified
external_report_ids:
- AMUNDI:2026_AGENTIC_AI_SURVEY
source_url: https://research-center.amundi.com/article/agentic-ai-financial-applications-comprehensive-survey
digest_rel_path: digests/2026/Amundi/2026-08-04_amundi_2026_agentic_ai_finance.md
abstract: 东方汇理（Amundi）投资研究院系统综述 2024–2026 年金融领域智能体 AI（Agentic AI）完整技术栈，横跨模型层（SLM vs LLM 与四类金融基础模型）、编排拓扑（集中式/去中心化/混合式，LangGraph vs AutoGen）、标准化协议（MCP 与 A2A 及 Agent Skills）、推理框架（CoT/ReAct/Reflexion）、强化学习微调演进（RLHF/RLAIF/RLVR；PPO vs GRPO 及其 2025 后变体 DAPO/VAPO/GSPO/CISPO/REINFORCE++/iGRPO；无反向传播进化策略 ESSAM）、金融应用图谱（文本处理、组合构建、因子挖掘、模型风险管理、时序预测与自主交易），以及风险与成本核算（幻觉传播、奖励骇客、灾难性遗忘、显存/KV-cache 量化与注意力稀释）。论文还对比了两家头部买方的实战框架：BlackRock AlphaAgents（基本面三智能体辩论投票）与 Man Group Alpha Assistant / AlphaTrend（量化趋势研究有向流水线与并行查询去幻觉）。核心结论指出：金融部署的主要瓶颈在于幻觉与不可复现性而非编排复杂度；且辩论或并行查询仅能捕获“不一致幻觉”，对共享先验引发的“一致幻觉”仍须依赖外部真值校验与人机协同（human-in-the-loop）。
---

# Agentic AI for Financial Applications: A Comprehensive Survey

## 1. 元数据与来源说明

- **标题**：Agentic AI for Financial Applications: A Comprehensive Survey
- **作者**：Ru Qi Wu（Amundi Investment Institute, Quant Portfolio Strategy Intern）、Frederic Lepetit（Head of Equity Quant Portfolio Strategy, Amundi Investment Institute）
- **机构归属**：`Amundi`（`buy_side_quant`）
- **系列与日期**：Amundi Investment Institute **Working Paper 192**，PDF 第 64 页印制 `Date of first use: 04 AUGUST 2026.`（封面标注 `AUGUST 2026`，共 64 页；PDF `creationDate` 为 `2026-08-04`）
- **来源链接**：<https://research-center.amundi.com/article/agentic-ai-financial-applications-comprehensive-survey>
- **核验方式**：全文 64 页提取文本逐节通读（含附录 A–D 与 127 篇参考文献），并用视觉图像核验 Page 29（Figure 6: AA-Omniscience 幻觉基准柱状图），精确记录全部 28 个受测模型的柱上分值。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 四层智能体技术栈与双协议分工（Sec. 2–3.3）

论文将自主智能体定义为具备**自主性（autonomy）与适应性（adaptability）**的系统，经历 **Perception → Reasoning → Action → Learning** 四阶段闭环：
- **模型选型（Table 1）**：SLM（`<10B` 参数，`<16GB` 显存，低延迟低成本，如 Phi-3、Gemma 4 E2B/E4B、Qwen 2.5 7B）适合重复性子智能体任务；LLM（`≥70B` 参数，`>150GB` 显存，如 Llama 3 70B、Llama 4 Maverick 400B、Gemini 3 等）适合顶层编排与复杂规划。引述 Google 研究 [10]：**子智能体自身能力比编排层更决定性能**，过度复杂的编排反而诱发幻觉级联传播。
- **编排拓扑（Sec. 3.2）**：集中式（Centralized，层次化无横向通信）、去中心化（Decentralized，多智能体辩论投票）、混合式（Mixed，顶层分配+局部簇内反馈）；实现代表为 **LangGraph**（State / Nodes / Edges 有向执行图）与 **AutoGen**（对话驱动辩论）。
- **标准化协议（Sec. 3.3.1）**：
  - **MCP（Model Context Protocol）**：垂直连接“智能体 ↔ 外部数据源/计算工具/API”（检索类、计算类、副作用类工具）。
  - **A2A（Agent-to-Agent Protocol）**：水平协调“智能体 ↔ 智能体”，基于 JSON 能力卡与 4 态异步状态机（`pending / in progress / completed / failed`）。
- **Agent Skills（Anthropic 2025.10 开放标准）**：由 `Markdown 指令元数据 + 可执行 Scripts + Assets 模板` 构成的可组合文件夹，在不修改模型权重的条件下固化投研 SOP 并提升复现与审计能力。
- **推理范式（Sec. 3.3.3）**：CoT（单程分步推理，金融增强版 FinCoT）、ReAct（`perceive → think → act → observe` 闭环）、Reflexion（语言反馈写入长期记忆并迭代重试）。

### 2.2 强化学习微调核心目标函数：PPO vs GRPO（Appendices B–C, Eq. 1–8）

**1. PPO（Proximal Policy Optimization，双网络：策略 $\pi_\theta$ + 价值 $V_\theta$）**：

$$\mathcal{L}^{\mathrm{CLIP}}(\theta) = \hat{\mathbb{E}}_t\!\left[\min\!\bigl(r_t(\theta)\hat{A}_t,\;\mathrm{clip}(r_t(\theta), 1-\varepsilon, 1+\varepsilon)\hat{A}_t\bigr)\right], \qquad r(\theta) = \frac{\pi_\theta(a\mid s)}{\pi_{\theta_{\mathrm{old}}}(a\mid s)} \tag{1–2}$$

$$\mathcal{L}^{\mathrm{VF}}(\theta) = \hat{\mathbb{E}}_t\!\left[\bigl(V_\theta(s_t) - \hat{V}_t^{\mathrm{targ}}\bigr)^2\right], \qquad S[\pi_\theta](s_t) = -\sum_a \pi_\theta(a\mid s_t)\log \pi_\theta(a\mid s_t) \tag{3–4}$$

$$\mathcal{L}^{\mathrm{PPO}}(\theta) = \hat{\mathbb{E}}_t\!\left[\mathcal{L}^{\mathrm{CLIP}}(\theta) - c_1 \mathcal{L}^{\mathrm{VF}}(\theta) + c_2 S[\pi_\theta](s_t)\right] \tag{5}$$

在 RLHF 场景下，将熵奖励替换为相对于参考策略 $\pi_{\mathrm{ref}}$ 的 KL 散度惩罚以抑制奖励骇客（reward hacking）：

$$\mathcal{L}^{\mathrm{RLHF}}(\theta) = \hat{\mathbb{E}}_t\!\left[\mathcal{L}_t^{\mathrm{CLIP}}(\theta) - c_1 \mathcal{L}_t^{\mathrm{VF}}(\theta) - \beta D_{\mathrm{KL}}(\pi_\theta \,\|\, \pi_{\mathrm{ref}})\right] \tag{6}$$

**2. GRPO（Group Relative Policy Optimization，无 critic 价值网络）**：
对给定提示 $q$ 从旧策略采样一组 $G$ 个候选输出 $\{o_i\}_{i=1}^G$，在组内归一化奖励作为相对优势估计：

$$\hat{A}_i = \frac{r_i - \mathrm{mean}(\{r_1, \dots, r_G\})}{\mathrm{std}(\{r_1, \dots, r_G\})} \tag{7}$$

$$\mathcal{J}_{\mathrm{GRPO}}(\theta) = \mathbb{E}_{q\sim D,\,\{o_i\}\sim\pi_{\theta_{\mathrm{old}}}}\!\left[\frac{1}{G}\sum_{i=1}^G \left(\min\!\left[\frac{\pi_\theta(o_i\mid q)}{\pi_{\theta_{\mathrm{old}}}(o_i\mid q)}\hat{A}_i,\;\mathrm{clip}\!\left(\frac{\pi_\theta(o_i\mid q)}{\pi_{\theta_{\mathrm{old}}}(o_i\mid q)}, 1-\varepsilon, 1+\varepsilon\right)\hat{A}_i\right] - \beta D_{\mathrm{KL}}[\pi_\theta \,\|\, \pi_{\mathrm{ref}}]\right)\right] \tag{8}$$

- **反馈源对比（Table 2）**：SFT（指令对）、RLHF（人工偏好对，成本高难扩展）、RLAIF（AI 裁判偏好，复杂任务噪声大）、RLVR（可验证真值二值奖励，隐式强化 CoT 但限于数学/代码等可校验任务）。
- **2025 后衍生算法家族（Table 3）**：GRPO 系——`REINFORCE++` (++)、`DAPO` (+++, 自适应裁剪/跳过无信息样本/防冗长)、`Dr. GRPO` (+, 移除扭曲修正项)、`GSPO` (++, 整段序列级评估)、`CISPO` (+, 整段级裁剪防单 token 畸变)、`iGRPO` (++, 自我批评反馈)；PPO 系——`VAPO` (+++, 预训练价值网+正负优势分治)、`VC-PPO` (++, 诊断并修复长 CoT 价值估计退化)。
- **前沿替代——进化策略（Evolution Strategies / ESSAM，Sec. 3.3.9）**：无需反向传播，通过在权重空间加高斯噪声评估种群并以奖励加权更新。引用 [48][49] 称仅需 **20% 训练样本**即可匹配 PPO/GRPO；微调 8B 模型仅需约 **20 GB VRAM**（对比 PPO **314 GB** 省 **18×**、GRPO **212 GB** 省 **10×**）。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 金融智能体应用全景分类（Table 5 精要）

| 金融场景 | 代表框架（2023–2026） | 核心机制与研究定位 |
|---|---|---|
| 非结构化文本→结构化/图谱 | GraphRAG, FinReflectKG, MultiFinRAG | 财报/10-K 转 SQL、知识图谱或 JSON（S&P MultiFinRAG 小量化模型低算力优于 GPT-4o） |
| 宏观文本与机制转换预测 | Beige Book, Mind the Shift, Alpha-R1, CAMEF, RiskLabs | Delta-consistency 度量 FOMC 立场变化；语义漂移预警；音视频+文本联合预测 VaR/波动率 |
| 自我进化与研发展环 | FinCon, SE-Agent, R&D-Agent-Quant | 语言强化信念更新；双环“研究提出假设+开发严格回测验证” |
| 组合管理与优化 | LLM Black-Litterman, MASS, Voronina et al. | LLM 生成观点先验或选股，**实证表明 LLM 选股 + 经典 MVO 加权持续优于纯 LLM 加权** |
| **自动化因子挖掘** | **Alpha-GPT 2.0, Kou et al., LLMFactor, FactorMAD, QuantaAlpha, FactorMiner** | 人机协同 SOP；多智能体辩论生成可解释 Alpha；进化交叉变异；记忆敏感模块 |
| 模型风险管理（MRM） | Okpala et al., Bhattacharyya et al. | “建模智能体 + 合规风控智能体”双轨复现、概念合理性与幻觉/鲁棒性测试 |
| 自主交易与 RL 微调 | TradingAgents, AI-Trader, MARL Market-Making (PPO), FinO1, Trading-R1 | FinO1 验证金融领域 **GRPO 优于 PPO 与 DPO**；MARL PPO 做市兼顾份额与低冲击 |

### 3.2 幻觉基准、显存与成本核算（精确打印值）

**A. AA-Omniscience 幻觉与可靠性基准（Figure 6, 01/06/2026, 分值区间 `[-100, +100]`，精确图上读数）**：
- 答对加分、幻觉扣分、拒答不扣分。
- **头部正向得分**：`Gemini 3.1 Pro Preview` **33**、`Claude Opus 4.8 (max)` **27**、`Claude Opus 4.7 (max)` **26**、`Gemini 3.5 Flash` **23**、`GPT-5.5 (xhigh)` **20**、`Grok 4.3 (high)` **18**、`Qwen3.7 Max` **14**、`Claude Sonnet 4.6 (max)` **12**、`Kimi K2.6` **6**、`GPT-5.4 (xhigh)` **6**、`Muse Spark` **4**、`MiMo-V2.5-Pro` **4**、`GLM-5.1` **2**、`MiniMax-M2.7` **1**。
- **负向得分（幻觉严重）**：`Claude 4.5 Haiku` **-4**、`DeepSeek V4 Pro` **-10**、`Llama 3.1 405B` **-17**、`GPT-5.4 mini` **-19**、`DeepSeek V4 Flash` **-23**、`Qwen3.5 397B A17B` **-30**、`K2 Think V2` **-34**、`Mistral Medium 3.5` **-36**、`NVIDIA Nemotron 3 Super` **-42**、`Gemma 4 31B` **-45**、`Nova 2.0 Pro Preview` **-48**、`gpt-oss-120b (high)` **-50**、`Solar Pro 3` **-54**、`gpt-oss-20B (high)` **-64**。

**B. 70B 参数模型权重与 KV-Cache 显存核算（Tables 7–8, `batch=1`, 精确表值）**：

| 量化精度 | 权重字节/参数 | 70B 权重显存 | KV-cache @ 10K 上下文 | KV-cache @ 50K 上下文 |
|---|---:|---:|---:|---:|
| FP16（基准） | 2.0 B | 140 GB | 3.36 GB | 16.78 GB |
| FP8 / INT8 | 1.0 B | 70 GB | 1.68 GB | 8.39 GB |
| INT4 | 0.5 B | 35 GB | 0.84 GB | 4.19 GB |
| 3.5-bit（TurboQuant） | 0.4375 B | 30.6 GB | 0.74 GB | 3.67 GB |
| 2.5-bit / 2-bit（KV/权重） | 0.3125 B / 0.25 B | 17.5 GB（2-bit） | 0.53 GB（2.5-bit） | 2.62 GB（2.5-bit） |

- **能耗与 API 成本（Sec. 5.4）**：70B 模型（如 Llama 3）在 Reflexion 复杂推理下**单次查询能耗高达 350 Wh**（100 次≈两个家庭日用电量）；前沿 API 约 **$5 / 百万输入 tokens、最高 $25 / 百万输出 tokens**。

### 3.3 行业竞品对比与核心风险（Sec. 5–6）

- **BlackRock `AlphaAgents`（基本面权益）**：三阶段——并行研究（Valuation / Fundamental / Sentiment）→ 轮询辩论（未达共识则多数投票，持续分歧保守 Hold）→ 按风险偏好输出 Buy/Sell 并接入 MVO / Black-Litterman。**局限**：辩论仅拦截“跨智能体不一致幻觉”，无法拦截共享模型先验或公共事实盲区导致的“一致幻觉”。
- **Man Group `Alpha Assistant` & `AlphaTrend`（量化研究）**：`Alpha Assistant` 依托公司专有术语与已验证公式/代码库（Orchestrator → Data exploration → Backtesting → Analytics），收敛生成空间；`AlphaTrend` 为趋势跟踪定制有向 DAG 流水线，以**并行 LLM 查询比对**剔除不一致幻觉。同样无法识别“跨运行一致幻觉”。
- **安全与可复现风险（Sec. 5.2–5.3）**：仅 1% 不对齐训练数据即可将非故意欺骗放大高达 **20%**；Best-of-N 自动越狱（10,000 变体）攻击成功率达 **52%**；由于**浮点运算非结合律**，即便贪婪解码（temperature=0），跨集群/批大小仍产生结果不可复现。

### 3.4 审计警示与原文瑕疵

- **综述性质与无新回测**：本文为文献与架构综述，未报告 Amundi 自有策略样本外夏普/收益；引用 ESSAM、FinO1 等论文的定量对比时未重跑验证。
- **原文引用错位与数据笔误**：(1) **Table 5（p.25）将 `AlphaAgents` 错标为 `[83] 2024`**（`[83]` 实为 Xiao et al. `TradingAgents`, 2024；真正的 `AlphaAgents` 是 BlackRock Zhao et al. 2025, 参考文献 **`[100]`**），p.27 正文亦对 `TradingAgents` 复用 `[83]`；(2) **Appendix B（p.42）正文称 "value objective in Eq. (2)"**，实为 **Eq. (3)**；(3) Table 9（p.34）列出 `Claude Sonnet 4.6 / Opus 4.6`，而 Fig. 6（2026-01-06/06-01 标注美欧日期格式 `01/06/2026` 歧义：可能为 2026 年 6 月 1 日）展示 `Claude Opus 4.8 / 4.7`；(4) `ESSAM` 引用显存倍数的算术表述“20 GB vs PPO 314 GB 称 18×”略有取整误差（`314/20 = 15.7×`）。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Ashare_LFT（A 股低频/多因子 & 自动化投研）** | `adapt_needed` | 属于研究基础设施综述（`conceptual_only`）；需接入本地行情/财报库、MCP 数据连接器与已验证回测引擎，**不依赖境外专有行情**。 | **优先借鉴 Man Group `AlphaTrend` + `Alpha-GPT 2.0` + `Agent Skills` 架构**：(1) 用“LLM 编排器 + 专有已验证因子/回测代码库 + SLM 批处理子智能体”降低成本与幻觉；(2) 遵循 Voronina et al. 实证铁律——**AI 只做选股/假设生成/情绪打分，组合权重必须交由 MVO/Black-Litterman 等确定性优化器完成**；(3) 财报/公告抓取可复用 MultiFinRAG 小模型转 JSON 模式；(4) 严禁无人值守实盘，必须在因子入库与实盘前保留人类复核与外部真值校验。 |
| **Futures（商品/股指/国债期货 CTA）** | `adapt_needed` | 可借鉴 `AlphaTrend` 有向 DAG 趋势因子流水线与并行查询去幻觉机制；仅需本地日/分钟期货行情与回测引擎。 | 借鉴 `AlphaTrend` 将趋势信号拆分为“数据探索→信号假设→确定性回测→绩效归因”可审计节点；同时防范 Reflexion/多轮搜索导致的**过拟合与奖励骇客**（类似 Quant 研究中的多重检验偏差），需对生成因子施加样本外、交易成本与参数高原校验。 |
| **hft_maker（高频做市）** | `adapt_needed` | 仅可参考 MARL PPO 对手感知做市思路与模型风险管理框架；LLM 智能体延迟/能耗（单次 Reflexion 最高 350 Wh）完全**无法用于实时微秒/毫秒级盘口决策**。 | 严格隔离“离线研究层（LLM 智能体写仿真/挖特征/审代码）”与“在线执行层（确定性 C++/Rust 引擎）”；若探索深度 RL 做市，须警惕 PPO 对奖励函数的过拟合及市场操纵激励（Byrd 2025），在仿真奖励中硬编码撤单/合规约束。 |
