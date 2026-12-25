---
schema_version: '2.0'
doc_id: acadian_ai_systematic_investing
title: 'AI in Systematic Investing: Continuity and Transformation'
source_type: academic_paper
institution: Acadian
institution_type: buy_side_quant
source_channel: Acadian Investment Insights
series: Equities Research Insights
authors:
- Acadian Asset Management
report_date: '2026-10-01'
year: '2026'
publish_date: '2026-10-01'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
- multi_asset
applicable_assets:
- equity
- multi_asset
- futures_commodity
- futures_index
- etf_lof
migration_matrix:
  cn_equity: direct
  futures_commodity: adapt_needed
  futures_index: adapt_needed
  futures_treasury: adapt_needed
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: adapt_needed
research_domain: ai_ml_infrastructure
strategy_tracks:
- dl_rl_gp_mining
- cs_multifactor
- nlp_filings_sentiment
economic_l1:
- ml_composite_meta
economic_l2:
- dl_sequence_embedding
- gp_symbolic_alpha
- multi_factor_combiner
input_freq: unspecified
holding_horizon: unspecified
data_tiers:
- alt_text_nlp_graph
- fundamental_pit
- price_daily_ohlcv
reproducibility: conceptual_only
methodology:
- nlp_llm
- symbolic_gp_agent
- deep_learning
kb_status: tier1_verified
external_report_ids:
- ACADIAN:AI_SYSTEMATIC_INVESTING
source_url: https://www.acadian-asset.com/investment-insights/equities/ai-in-systematic-investing-continuity-and-transformation
digest_rel_path: digests/2026/Acadian/2026-10-01_acadian_ai_systematic_investing.md
abstract: Acadian 面向机构资产所有者发表的现代 AI 系统化投资架构与治理框架白皮书（6 页）。文章指出：现代 AI（大模型与 Agentic AI）并未改变系统化投资的底层本质（寻找并高效捕获定价错误），但正从两方面重构投研体系：（1）技术栈重构（Exhibit 1）——底层算力/能源/外采数据与基础大模型（Foundation Models）外移至外部工业生态，而自研壁垒上移至专有研究与知识库、专有模型、AI Agents 与编排层（Orchestration）；（2）职责抽象化跃迁（Table 1）——以价值信号设计为例，从 Level 1（人选单一指标，系统排序）、Level 2（人定调整项，系统去污染）、Level 3（人定特征/目标/约束，ML 非线性拟合）演进至 Level 4（人定研究协议、合规数据与验证标准，Agent 自主提出、测试并迭代候选信号）。文章强调，因主动投资高度竞争且 AI 本身不创造新错误定价，决定长期超额收益的并非“是否接入 AI”，而是四大组织护城河：人才（People）、工具（Tools）、数据（Data）与文化（Culture，Exhibit 2 给出 12 项实操评估准则）。本文为定性框架报告，无回测数字或公式。
---

# AI in Systematic Investing: Continuity and Transformation

## 1. 元数据与来源说明

- **标题**：AI in Systematic Investing: Continuity and Transformation
- **作者**：Acadian Asset Management（PDF 原文未署名个人作者）
- **机构归属**：`Acadian`（`buy_side_quant`）
- **出版与日期**：PDF 封面印刷日期 **OCTOBER 2026**（共 6 页；PDF 元数据 `creationDate: 2026-10-05`、`modDate: 2026-10-05`）
- **来源链接**：<https://www.acadian-asset.com/investment-insights/equities/ai-in-systematic-investing-continuity-and-transformation>
- **核验方式**：全文 6 页提取文本逐字通读，并视觉核验 Page 3（Exhibit 1 技术栈分层图与 Table 1 四级抽象表）。

## 2. 核心架构框架与方法论设计

> **说明**：本文属于机构级定性研究与 AI 投研治理蓝图，**不包含数学公式或实证收益表**。以下严格依据原文 Exhibit 1、Table 1 与 Exhibit 2 提炼。

### 2.1 现代 AI 驱动的量化投研技术栈重构（Exhibit 1 核验）

随着参数规模达百亿/千亿级的基础大模型（Foundation Models）依赖海量训练数据、专用算力与基础设施，量化机构技术栈出现“**外采下沉、壁垒上移**”的结构性分化：

| 层级（自上而下） | 核心模块 | 归属边界 | 是否新增要素 |
|---|---|---|---|
| Layer 4 | **Orchestration（编排层）** + **Agents（智能体）** | 内部自研（Internally developed） | **Agents 为新要素**（编排重要性显著上升） |
| Layer 3 | **Proprietary Models（专有预测/组合模型）** | 内部自研 | 延续并升级 |
| Layer 2 | **Proprietary Research & Knowledge Bases（专有研究与知识库）** | 内部自研 | 延续并强化（供 Agent 检索复用） |
| Layer 1 | **Foundation Models（基础大模型）** | 外部采购（Externally sourced） | **新要素**（亮蓝描边标注） |
| Layer 0 | **Compute, Energy, Infrastructure** + **Vendored Data** | 外部采购 | 算力/能源依赖急剧放大 |

核心启示：通用分析工具商品化后，量化管理人的差异化 Alpha 来源上移至**专有知识库、专有模型、Agent 工作流与编排标准**。

### 2.2 投研职责“渐进抽象化”四级阶梯（Table 1 核验：以价值信号为例）

| 抽象层级 | 系统职责（System's Role） | 研究员职责（Designer's Role） | 范式特征 |
|---|---|---|---|
| **Level 1. Specify Valuation Metric** | 按指定估值比率（如 B/P、E/P）对公司排序 | 选择具体估值指标并提供数据 | 人在问题内指定一切规则 |
| **Level 2. General Valuation Measure** | 对估值指标进行去污染调整（如无形资产、风险暴露） | 规定需执行的调整口径 | 人定义修正公式 |
| **Level 3. Generalized Signal Design** | 运用机器学习（ML）拟合非线性预测关系 | 定义候选特征、建模目标、约束与验证测试 | 系统在人定框架内搜寻函数 |
| **Level 4. Generalized Research Process** | **自主提出、测试、拒绝并迭代优化候选价值信号** | **定义研究协议（protocol）、允许数据边界与验证标准** | **Agentic AI 取得研究路径自主权** |

关键警示：抽象度越高，**人类上层决策的杠杆与后果越重大**（“higher-level responsibility cannot come with lower-level ignorance”），且仍必须依靠人类进行事后审慎判断。原文同时指出，类似四级抽象同样适用于数据接入、组合构建、执行、风险管理与交易环节。

### 2.3 资产所有者评估管理人 AI 能力的四大透镜（Exhibit 2，12 项细则）

| 维度 | 核心问题 | 三项关键实践准则 |
|---|---|---|
| **People（人才）** | AI 需要何种专业能力与判断力？ | （1）**AI 专长**：理解基础模型能力与局限；（2）**分析监督**：严查“看似合理实则错误”、非预期方法/数据及**历史回测前视偏差（look-ahead bias）**；（3）**投研与方法论功底**：保持底层投资逻辑、统计与数据缺陷洞察力 |
| **Tools（工具）** | 如何部署与治理 AI 工具？ | （1）**划定自主边界**：在工程领域给予更大自由，在**投资建模领域严格限定范围与约束**；（2）**理性采购**：按任务匹配外部模型与成本（算力/数据/集成/运维），勿盲目追求顶配；（3）**管理复杂度**：统一数据、业务逻辑与生命周期控制标准 |
| **Data（数据）** | 如何为 AI 优化数据？ | （1）**工业级数据管线**：标准化映射与溯源（provenance/lineage），确保可复现与排错；（2）**沉淀机构知识**：系统保存历史研究、代码、文档、验证结果及**失败教训（what failed and why）**；（3）**严格访问控制**：定义 AI 读取/修改边界，防止专有信息泄露至外部模型 |
| **Culture（文化）** | 如何在不陷入混乱下创新？ | （1）**审慎实验**：容忍有理有据的失败，但严格筛选可规模化留存的成果；（2）**坚守投资纪律**：以人类判断锚定投资的“what and why”，**避免 AI 生成海量“投资垃圾（investment slop）”**；（3）**保持健康怀疑**：实验成本越低，**验证门槛（evidentiary bar）必须越高**——复杂方法须证明超越简单透明替代方案的增量价值 |

## 3. 实证数据口径、关键指标与审计警示

- **实证数据缺失声明**：本白皮书为纯框架与治理指南，**不包含任何样本期、IC、夏普、超额收益或模型对比表**，文中引用了两篇 Acadian 先前文献（2019 *Machine Learning in Quant Investing*、2024 *Generative AI in Systematic Investing*）及 Kaplan et al. (2020) Scaling Laws。
- **审计警示**：
  1. 面向机构客户的概念宣传材料（首页标注 *For institutional investor use only*），无实盘或回测数据佐证；
  2. 明确提示现代 AI **不创造新的错误定价机会**，若将生产力提升简单等同于主动超额收益提升属于谬误；
  3. 重点防范大模型/Agent 自动化挖因子时的**隐藏前视偏差（look-ahead bias）**、过拟合以及无经济逻辑的“investment slop”。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Ashare_LFT / Research_KB 平台** | `direct` | 无额外行情数据依赖；直接适用于本团队 Agentic 量化研发与知识库建设。 | **高度契合当前 Research_KB + 多 Agent 研发架构**：（1）强化 Layer 2 **“机构知识库”** 建设（不仅存成功因子，必须固化**失败/证伪/虫洞标记记录** `local_falsified / impl_bug_flagged`）；（2）对挖因子 Agent 实施 Table 1 Level 4 严格协议约束——明确白名单 PIT 数据、固定样本外隔离、严禁泄露外部专有信息；（3）对工程脚本编写赋予高自治权，但对实盘信号准入维持更高统计门槛。 |
| **Futures（CTA / 股指 / 国债）** | `adapt_needed` | 需配套期货数据血缘（主连切换、复权规则、交易成本口径）标准化。 | 可将“四维治理准则”用于期货因子/ML 模型自动化挖掘管线，防止 Agent 误用未来主连切换信息或低估滑点。 |
| **hft_maker（高频做市）** | `adapt_needed` | 微秒级线上执行与大模型推理延迟不匹配。 | 基础大模型与 Agent 仅适用于**离线研究、盘口异常诊断与工程自动化**，严禁直接介入毫秒/微秒级在线撮合报价路径。 |
