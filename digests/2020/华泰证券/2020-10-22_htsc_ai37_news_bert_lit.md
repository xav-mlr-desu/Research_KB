---
schema_version: '2.0'
doc_id: pdf_htsc_ai37_news_bert_2020
title: 人工智能 37：舆情因子和 BERT 情感分类模型
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券研究所
series: 华泰人工智能系列
authors:
- 林晓明
- 李子钰
- 何康
- 王晨宇
report_date: '2020-10-22'
year: '2020'
publish_date: '2020-10-22'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- futures_commodity
- futures_index
- convertible_bond
migration_matrix:
  cn_equity: native
  futures_commodity: adapt_needed
  futures_index: adapt_needed
  futures_treasury: adapt_needed
  etf_lof: adapt_needed
  convertible_bond: direct
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- nlp_filings_sentiment
- dl_rl_gp_mining
economic_l1:
- network_graph_alt
- expectations_events
economic_l2:
- nlp_text_sentiment
- survey_goldstock_attention
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- alt_text_nlp_graph
- price_daily_ohlcv
reproducibility: needs_alt_or_external_data
methodology:
- nlp_llm
- deep_learning
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- '4356032'
source_url: local://raw_sources/github/track_b/huatai-finengi-report/【华泰金工】人工智能37：舆情因子和BERT情感分类模型.pdf
digest_rel_path: digests/2020/华泰证券/2020-10-22_htsc_ai37_news_bert_lit.md
abstract: 华泰人工智能系列第 37 篇（林晓明/李子钰/何康/王晨宇，2020-10-22）作为华泰 NLP 选股系列的基石篇（后续衔接已精读的 AI41 研报 BERT），系统完成两项工作：(1) Wind 新闻舆情因子严格清洗与跨股票池实证（2017.01–2020.09，剔除因宏观/板块报道误贴标极严重的券商行业及含“快讯/涨/跌”等机械行情稿，30 日线性衰减加权 N_pos - N_neg，行业+市值中性，20 路径滚动平均，单边 2‰ 扣费）：显著呈“大盘强、小盘弱”特征——沪深 300（覆盖率 84.41%）RankIC 高达 6.13%/ICIR 0.42、Top 组合年化 17.79%、多空年化 18.73%/夏普 1.66/MDD 19.47%（2018 熊市较弱）；中证 500（覆盖率 76.16%）RankIC 3.03%/ICIR 0.33/多空 12.35%/夏普 1.42；全 A（覆盖率 63.03%）RankIC 1.79%/ICIR 0.25/多空 5.39%/夏普 0.87；(2) 轻量化中文 BERT 情感分类器微调与可解释审计：选用 RoBERTa-tiny-clue（4 层/312 维/4 头，仅 750 万参数、模型体积 28.3MB）在 125,513 条 Wind 新闻上按 4:1:1 严格时序切分微调（正样本占 18.13%），样本外准确率 0.9826、AUC 0.9746、精确率 0.9736、召回率 0.9744，并引入 Google LIT 可视化工具通过梯度显著性（Salience）与注意力权重审计语义聚焦。【审计警示】本篇 BERT 仅验证了对 Wind 已有标签的拟合精度，并未对无标注增量新闻做选股回测（实盘增量选股验证由 AI41 接力完成）；Wind 正负面新闻绝对条数在 2019 年后发生结构性翻转，实盘需防数据源口径漂移；图表 7 存在 RackIC>0 拼写错误。
---

# 人工智能 37：舆情因子和 BERT 情感分类模型

## 1. 新闻舆情数据清洗规范与衰减因子构造
金融新闻原始数据噪音极大，报告沉淀了极关键的**两条硬清洗规则**：
1. **剔除机械行情播报稿**：标题或正文包含 `快讯`、`涨`、`跌` 等机械播报当日行情的稿件（本质为滞后价格复述，非增量基本面/舆情信息）。
2. **剔除券商行业股票**：因券商研究所频繁出现在各行业新闻正文/署名中，NLP 实体链接常将海量非券商新闻误挂到上市券商股票下，导致券商股情绪因子严重失真。
- **30 日线性衰减情感因子**：对每只股票过去 $D = 30$ 天内每日正面新闻数 $N^+_{i,t-k}$ 与负面新闻数 $N^-_{i,t-k}$ 做线性时间衰减加权：
  $$\text{Sent}_{i,t} = \sum_{k=0}^{29} \left(1 - \frac{k}{30}\right) \left(N^+_{i,t-k} - N^-_{i,t-k}\right)$$
  随后做行业中性 + 市值中性化处理，并以 20 条不同起始日路径等权平均（消除特定调仓日运气），双边/单边扣费按单边 `2‰` 计。

## 2. 跨股票池实证绩效（2017-01 至 2020-09，行业+市值中性，单边 2‰ 费用）

| 股票池 | 平均因子覆盖率 | 月均 RankIC | ICIR | Top 组年化收益 | 多空年化收益 | 多空夏普 | 多空最大回撤 |
|---|---:|---:|---:|---:|---:|---:|---:|
| **沪深 300** | **`84.41%`** | **`6.13%`** | **`0.42`** | **`17.79%`** | **`18.73%`** | **`1.66`** | `19.47%` |
| **中证 500** | `76.16%` | `3.03%` | `0.33` | 未报告 | `12.35%` | `1.42` | 未报告 |
| **全 A** | `63.03%` | `1.79%` | `0.25` | 未报告 | `5.39%` | `0.87` | 未报告 |

- **显著“大盘强、小盘弱”Alpha 特征**：与传统量价反转在小盘占优恰好互补，新闻舆情在大盘白马（沪深 300，覆盖率 84.41%）中信息密度高、传播与机构再定价充分，但在 2018 年单边熊市中情绪因子承压回撤较大。

## 3. 轻量化 BERT 微调（`RoBERTa-tiny-clue`）与 Google LIT 可解释审计
- **模型选型（极致性价比）**：采用 **`RoBERTa-tiny-clue`**（仅 **4 层 Transformer / 312 隐藏维 / 4 注意力头**，总参数仅 **7.5M**、磁盘体积仅 **28.3 MB**），兼顾语义精度与高吞吐生产部署推理速度。
- **严格时序划分与样本外指标**：全量 `125,513` 条带情感标注的 Wind 财经新闻（正面占 `18.13%`），按 `4 : 1 : 1` 严格按时间先后切分为训练/验证/测试集（杜绝同一事件跨集合泄露）：
  - 样本外测试集：Accuracy = **`0.9826`**、AUC = **`0.9746`**、Precision = **`0.9736`**、Recall = **`0.9744`**。
- **Google LIT（Language Interpretability Tool）模型体检**：利用梯度显著性（Salience Map）与自注意力热力图逐词检查模型判别依据，验证模型真实聚焦于“业绩预增/违规处罚/中标/减持”等核心实体语义，而非记忆发布媒体名或标点模板。

## 4. 审计发现与风险提示
1. **“模仿商业标签”尚未闭环选股增量**：本篇 BERT 微调的核心贡献在于复现/替代昂贵的商业情感标注管线并验证轻量化架构可行性，但尚未检验对未标注增量文本（公告/研报/股吧）的实际选股 Alpha——该闭环由华泰后续已入库精读的 **`AI41`（基于 BERT 的分析师研报情感因子）** 接棒完成。
2. **第三方数据口径漂移风险**：文中图表显示 Wind 正面与负面新闻绝对数量在 **2019 年后发生剧烈结构性翻转**（数据供应商底层算法或抓取源变更），提示工程中切勿直接使用未截面标准化的绝对条数差 `N_pos - N_neg`，务必按日/按月做截面标准化或自建开源轻量大模型统一打分口径。
3. **原文笔误**：图表 7 表头误将 `RankIC > 0` 拼写为 `RackIC > 0`。

## 5. 跨资产 / 期货 / 转债迁移评估
- **可转债（`direct`）**：正股负面舆情（监管问询/担保违约/业绩暴雷）对转债信用风险与溢价率杀伤立竿见影，`RoBERTa-tiny` 级别轻量模型可在毫秒级完成盘中全市场公告与新闻风险排雷。
- **商品期货（`adapt_needed`）**：需替换实体链接词典为品种产业链上下游实体（矿山/港口/装置检修/环保限产/政策收储），过滤行情播报类新闻的硬清洗规则与 30 日（商品宜缩短至 3–10 日）线性衰减范式可直接复用。
