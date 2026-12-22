---
schema_version: '2.0'
doc_id: arxiv_2402_12659
title: 'FinBen: An Holistic Financial Benchmark for Large Language Models（FinBen：面向 36 个数据集、24 项任务与 15 个大模型的金融大模型全景基准评测）'
source_type: academic_paper
institution: TheFinAI_WHU_Manchester
institution_type: academic
source_channel: arXiv:2402.12659v2 [cs.CL]
series: arXiv Preprint / IJCAI-2024 FinNLP
authors:
- Qianqian Xie
- Weiguang Han
- Zhengyu Chen
- Jimin Huang
- Alejandro Lopez-Lira
- Sophia Ananiadou
report_date: '2024-06-19'
year: '2024'
publish_date: '2024-06-19'
content_genre: tool_news_note
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
- multi_asset
applicable_assets:
- equity
- credit_bond
- multi_asset
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: unassessed
  futures_index: adapt_needed
  futures_treasury: not_applicable
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: ai_ml_infrastructure
strategy_tracks:
- nlp_filings_sentiment
- dl_rl_gp_mining
economic_l1:
- network_graph_alt
- ml_composite_meta
economic_l2:
- nlp_text_sentiment
- dl_sequence_embedding
input_freq: daily
holding_horizon: short_swing
data_tiers:
- alt_text_nlp_graph
- price_daily_ohlcv
- fundamental_pit
reproducibility: needs_alt_or_external_data
methodology:
- nlp_llm
- reinforcement_learning
kb_status: tier1_verified
external_report_ids: []
source_url: https://arxiv.org/abs/2402.12659
digest_rel_path: digests/2024/TheFinAI_WHU_Manchester/2024-06-19_xie_finben_llm_financial_benchmark.md
abstract: 论文推出首个大规模开源金融大语言模型评测基准 FinBen（覆盖信息抽取、文本分析、问答、文本生成、风险管理、市场预测与交易决策 7 大维度、24 项任务、36 个数据集，含新构建的 Regulations/EDTSum/FinTrade），在 16×A100 GPU 耗资约 5.1 万美元评测 15 个代表性通用与金融垂类 LLM。实证揭示三大关键边界：(1) 通用顶配模型（GPT-4/Gemini）在命名实体识别、情感分析与多轮财报问答占优，但在因果检测（CD F1≤0.03）、数值标注（FNXL 全员 0.00）和抽取式摘要（ECTSUM ROUGE-1 全员 0.00）几乎全军覆没；(2) 所有 LLM 在直接股价涨跌预测（BigData22/ACL18/CIKM18 的 MCC 仅 -0.07 至 0.08，接近随机猜测）及高不平衡表格风控（信贷/欺诈/破产 MCC 多为 0.00）上全面败给传统模型；(3) 在接入 FinMem 记忆体 Agent 的 10 股 FinTrade 交易决策中，仅 ≥70B 大模型能稳定遵循指令，GPT-4 录得均值累计收益 28.19%±25.27%、夏普 1.51±1.08、最大回撤 18.34%±9.77%，但置信区间极宽且 GPT-4o（SR -0.19）与 LLaMA3-70B（SR -0.04）反为负值。
---

# FinBen: An Holistic Financial Benchmark for Large Language Models（FinBen：面向 36 个数据集、24 项任务与 15 个大模型的金融大模型全景基准评测）

## 1. 元数据与来源说明

- **原始标题**：*FinBen: An Holistic Financial Benchmark for Large Language Models*
- **作者与机构**：Qianqian Xie、Jimin Huang（The Fin AI）、Weiguang Han、Min Peng（武汉大学）、Sophia Ananiadou（曼彻斯特大学）、Alejandro Lopez-Lira（佛罗里达大学）、Xiao-Yang Liu（哥伦比亚大学）、Benyou Wang（香港中文大学深圳）等 33 位合作者。
- **发表/修订日期**：`2024-06-19`（`arXiv:2402.12659v2 [cs.CL]`；配套 IJCAI-2024 FinNLP-AgentScen 竞赛）。
- **来源链接**：[arXiv:2402.12659](https://arxiv.org/abs/2402.12659) / 原始 PDF：`raw_sources/github/track_a/CTA-Quant-Papers/86_FinBen_LLM_Financial_Benchmark_Xie2024.pdf`（26 页）。
- **核验口径**：`pdftotext -layout` 全文提取，重点核对 Tables 2–5（36 数据集全览、12 主力 LLM 零样本/少样本得分与 FinTrade 10 股交易对比）。

---

## 2. 核心评测体系与实证边界发现

### 2.1 七大任务谱系（36 数据集 / 24 任务，Table 2）

| 维度 | 核心任务与数据集（新构建标 `*`） | 主评测指标 |
| :--- | :--- | :--- |
| **Information Extraction (IE)** | NER / FiNER-ORD / FinRED / 因果分类 SC / 因果检测 CD / 数值标注 FNXL / 类比解析 FSRL | Entity F1, EM Acc |
| **Textual Analysis (TA)** | 情感分析（FPB, FiQA-SA, TSA）/ 新闻标题（Headlines）/ 美联储鹰鸽（FOMC）/ 论证分析（FinArg）/ MultiFin / 并购（MA）/ ESG（MLESG） | F1, Acc, RMSE |
| **Question Answering (QA)** | 财报多步数值推理（FinQA, TATQA, ConvFinQA）/ 法规长问答（`*Regulations`） | EM Acc, ROUGE, BERTScore |
| **Text Generation (TG)** | 电话会抽取摘要（ECTSum）/ 金融新闻生成摘要（`*EDTSum`） | ROUGE, BERTScore, BARTScore |
| **Forecasting** | 价格+推文股价涨跌预测（BigData22, ACL18, CIKM18） | Acc, **MCC** |
| **Risk Management (RM)** | 信用评分（German, Australian, LendingClub）/ 欺诈（ccf, ccfraud）/ 破产困境（polish, taiwan）/ 理赔（PortoSeguro, travelinsurance） | F1, **MCC** |
| **Decision-Making** | 基于 FinMem Agent 框架的 10 只美股历史价格+新闻+情绪交易（`*FinTrade`，3,384 条） | CR, SR, DV, AV, MD |

### 2.2 关键量化实证结论（Tables 3–5，3 次运行均值）

1. **强项（信息抽取与金融情绪分类）**：
   - `NER` / `FINER-ORD`：GPT-4 领先（Entity F1 `0.83` / `0.77`）；
   - `FPB` / `Headlines` 情感与标题分类：指令微调金融模型 **FinMA-7B** 领跑（F1 `0.88` / `0.97`），但泛化脆弱——在 FOMC、MultiFin、MA、MLESG 上远落后于 GPT-4（`0.71 / 0.65 / 0.79 / 0.35`）与 Gemini；中文金融微调模型 `CFGPT-7B` 在英文任务上甚至明显劣于其基座 `InternLM-7B`（跨语言灾难性遗忘）。
2. **彻底失效区（直接数值抽取、因果检测、直接预测涨跌与表格风控）**：
   - 复杂数值抽取 **`FNXL` 全员 `0.00`**、`FinRED` ≤ `0.02`、`CD` ≤ `0.03`、`ECTSUM` 抽取摘要 ROUGE-1 全员 `0.00`；
   - **直接股价方向预测（BigData22 / ACL18 / CIKM18）全员接近随机猜测**：即便 GPT-4（MCC `0.03 / 0.02 / 0.02`）与 Gemini（`0.04 / 0.04 / 0.02`）也仅微超零，大幅落后于传统专门模型；
   - **高不平衡表格风控（信贷/欺诈/破产）**：大多数 LLM 塌缩为全猜多数类导致 **`MCC = 0.00`**（例：`ccf` 上 FinGPT/InternLM F1 看似 `1.00` 或 `0.96`，但 MCC 为 `0.00`！仅 GPT-4 在 Australian 达 `0.47`、Gemini 在 LendingClub 达 `0.19`）。
3. **FinTrade 单股 Agent 决策（Tables 4–5，10 股均值 ± 95% 置信区间，仅 ≥70B 模型可稳定遵循指令）**：

| 模型 | 累计收益 CR (%) | 夏普比率 SR | 年化波动 AV (%) | 最大回撤 MD (%) |
| :--- | :---: | :---: | :---: | :---: |
| **GPT-4（FinMem Agent）** | **28.19 ± 25.27** | **1.51 ± 1.08** | 39.88 ± 20.66 | **18.34 ± 9.77** |
| Gemini | 14.95 ± 28.04 | 1.03 ± 1.24 | 34.67 ± 22.23 | 20.13 ± 11.36 |
| LLaMA2-70B | 4.02 ± 24.65 | 0.52 ± 1.48 | 34.86 ± 20.38 | 25.55 ± 16.83 |
| GPT-3.5-Turbo | 4.48 ± 22.23 | 0.15 ± 0.82 | 45.39 ± 23.35 | 28.83 ± 15.40 |
| Buy & Hold | -4.00 ± 22.39 | 0.02 ± 0.87 | 56.43 ± 21.00 | 30.67 ± 17.48 |
| LLaMA3-70B | -2.57 ± 22.63 | -0.04 ± 1.19 | 43.42 ± 24.65 | 29.31 ± 15.57 |
| **GPT-4o** | **-5.54 ± 19.12** | **-0.19 ± 0.84** | 43.62 ± 20.67 | 29.96 ± 18.89 |
| PPO / DQN / A2C（传统 RL 基线） | `-0.56% / -2.99% / -4.22%` | `0.01 / -0.17 / -0.26` | `43.7%` | `28.9%–31.8%` |

- **严格审计提示**：(a) Table 4 仅含 10 只美股，95% 置信区间极宽（如 GPT-4 收益 `28.19 ± 25.27%`、夏普 `1.51 ± 1.08`），且 **GPT-4o 表现反而不如 GPT-4 与 Buy&Hold**，说明 LLM 交易 Agent 存在极强的模型版本/Prompt 脆弱性与潜在预训练时间污染风险；(b) 全基准以英文与美股为主，未显式核算高频 API 推理成本与实盘冲击成本。

---

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：
  - *精准指导 LLM 分工定位*：FinBen 的 5.1 万美元大规模实证为量化团队划出清晰红线——**让 LLM 做它真正擅长的“上游非结构化信息抽取/情感分类/政策鹰鸽判别/财报问答与因子语义生成”**（对应 `RD-Agent`/`FactorMiner`/`QuantaAlpha` 范式），**绝不要把原始表格数值或裸 K 线直接丢给 LLM 做端到端涨跌预测或信贷/风险打分**（MCC≈0，远逊于 GBDT/统计模型）；若构建交易决策 Agent，必须使用 ≥70B 级高推理模型，并严格审计历史数据预训练泄漏与宽置信区间风险。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - 同理，LLM 适合处理央行/FOMC 鹰鸽声明（对应国债期货/汇率/黄金宏观看法）、产业链供需新闻事件分类，不适合直接替换数值型 CTA 信号或波动率模型。
- **高频做市/执行（`hft_maker`）**：不适用（LLM 推理延迟与数值精度均不满足毫秒级撮合）。
- **可直接落地的工程选型规则清单**：
  1. `LLM_Quant_Division_Of_Labor`：IE/情感/鹰鸽/事件打标用 LLM（或轻量垂类微调模型），表格风控/截面排序/时序预测坚持用 GBDT/统计/专用深网；
  2. `Imbalanced_Risk_Metric_Rule`：在不平衡金融分类任务中强制以 **MCC**（而非 F1/Acc）为门禁，拦截“全猜多数类”的假高分模型；
  3. `Agent_Capacity_Threshold`：复杂多步记忆交易 Agent 需 ≥70B 参数及大上下文模型，且必须对模型版本升级做全套 OOS 回归防退化（如 GPT-4 → GPT-4o 性能倒挂）。
