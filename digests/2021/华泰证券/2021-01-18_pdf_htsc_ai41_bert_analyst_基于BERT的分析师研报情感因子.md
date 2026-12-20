---
schema_version: '2.0'
doc_id: pdf_htsc_ai41_bert_analyst
title: 基于 BERT 的分析师研报情感因子（华泰人工智能系列之四十一）
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券金融工程研究
series: 华泰人工智能系列（第41篇）
authors:
- 林晓明
- 李子钰
- 何康
- 王晨宇
report_date: '2021-01-18'
year: '2021'
publish_date: '2021-01-18'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- convertible_bond
migration_matrix:
  cn_equity: native
  futures_commodity: not_applicable
  futures_index: adapt_needed
  futures_treasury: not_applicable
  etf_lof: adapt_needed
  convertible_bond: direct
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- nlp_filings_sentiment
- earnings_pead_analyst
- cs_multifactor
economic_l1:
- network_graph_alt
- expectations_events
economic_l2:
- nlp_text_sentiment
- analyst_revision_target
input_freq: event_irregular
holding_horizon: medium_swing
data_tiers:
- alt_text_nlp_graph
- analyst_consensus
- price_daily_ohlcv
reproducibility: needs_alt_or_external_data
methodology:
- nlp_llm
- deep_learning
- cross_sectional_sorting
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- '4421172'
source_url: https://github.com/industry-report/huatai-finengi-report
digest_rel_path: digests/2021/华泰证券/2021-01-18_pdf_htsc_ai41_bert_analyst_基于BERT的分析师研报情感因子.md
abstract: 利用轻量化预训练中文模型 RoBERTa-tiny-clue（4 层、312 隐藏维、4 注意力头、28.3 MB），在 Wind 金融新闻情感标注标题（2017-01 至 2020-09，欠采样均衡后训练/验证/测试集 86,503 / 43,252 / 43,251 条）上微调得到金融情感分类器（测试集准确率 0.9833、AUC 0.9762），再零样本迁移至无标注的朝阳永续 CMB_REPORT_RESEARCH 分析师研报摘要（2010-01 至 2020-12，严控 INTO_DATE 避免未来函数）。在 90 自然日滚动窗口内经时间衰减加权构建原始情感因子 senti，以及将负面情感得分放大 3 倍的调整因子 senti_adj。实证表明（2010-05-04 至 2020-12-31）：(1) senti 与 report_score/report_num 相关度高达 0.7676/0.7340，而 senti_adj 相关性仅 0.1386/0.0655；(2) senti 对传统评分和数量回归取残差后表现大幅衰减（沪深 300 多空从 16.56% 降至 8.27%），而 senti_adj 与其残差 senti_adj_res 几乎无衰减（中证 500 多空 11.15%→11.96%、IR 1.03→1.17，全 A 股 11.11%→11.27%），凸显增量 Alpha；(3) 基于 senti 的中证 800 月频 TOP80 流通市值加权组合（2011-01-31 至 2020-12-31，双边千四）年化收益 14.90%（基准 5.10%）、夏普 0.58、最大回撤 46.50%，2019/2020 年分别达 51.61% 与 69.69%。
---

# 基于 BERT 的分析师研报情感因子（华泰人工智能系列之四十一）

## 1. 元数据与来源说明

- **报告标题**：基于 BERT 的分析师研报情感因子（华泰人工智能系列之四十一）
- **作者**：林晓明、李子钰、何康、王晨宇
- **机构**：华泰证券研究所（金工研究/深度研究）
- **报告日期**：2021-01-18（外部报告编号：`4421172`）
- **原始 PDF**：`【华泰金工】人工智能41：基于BERT的分析师研报情感因子.pdf`（共 24 页）
- **来源仓库**：`https://github.com/industry-report/huatai-finengi-report`
- **核验方式**：全文 `pdftotext -layout` 提取 + 第 9、19 页 `page_image` 视觉核验。**重要细节核验注记**：(1) 第 9 页图表 10 实际标注的过去 90 个自然日权重为 $w = 1/90, 1/89, \dots, 1/2, 1$（实为**调和衰减** $w_k = 1/(k+1)$，而非正文所称“线性衰减”）；(2) 第 1 页摘要称 TOP80 组合“选择 senti 最高的前 100 只股票”，第 19 页正文明确为“前 80 只股票”，以正文和图表名 `TOP80` 为准；(3) 第 5 页图表 2 印刷 `RoBERTa-tiny-clue` 参数量为 `750 万`（`28.3 MB`）；(4) 图表 14 年份列顺序为 `2016, 2017, 2019, 2018, 2020`。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 迁移学习微调流程（第 4–7 页）

- **基座模型**：`RoBERTa-tiny-clue`（4 层 Transformer、312 隐藏维、4 注意力头、参数量原文标 `750 万`、模型 `28.3 MB`，对比 `BERT-base` 12 层/768/12/1.1 亿/392 MB）。
- **微调语料**：Wind 金融新闻（`2017-01`～`2020-09`），筛选 A 股个股相关新闻并剔除含“走强、涨、跌、拉升、封板”的行情类标题；仅取标题文本，正=1/负=0，负面随机欠采样至均衡（训练集 `86,503` / 验证集 `43,252` / 测试集 `43,251` 条）。
- **微调超参数**（图表 4）：`learning_rate=1e-5`、`num_train_epochs=5`、`max_seq_length=500`。测试集准确率 **`0.9833`**，AUC **`0.9762`**。
- **研报文本推理**：朝阳永续 `CMB_REPORT_RESEARCH` 表（`2010-01`～`2020-12`），提取摘要并删除“风险提示”之后内容，按句号分句并剔除“数据来源/相关资料”等噪声句；使用 Google LIT（`PAIR-code/lit`）Salience Maps 可解释性验证（图表 6–9），模型聚焦“上升/向好/稳健”等正面词与“透支/不容乐观/竞争加剧/下滑”等负面词。
- **严控未来函数**：区分研报创建日 `CREATE_DATE` 与入库日 `INTO_DATE`，仅在研报**进入数据库后**才纳入计算。

### 2.2 四类研报因子的精确构建公式（第 8–9 页）

1. **原始情感因子 `senti`**：单句情感得分 $s = p_{\text{pos}} - 0.5$；对交易日 $t$ 取过去 90 个自然日内已入库研报，按创建日 $c$ 对每篇摘要句均、再对同日多篇研报取均得 $Score_{i,c}$，再按图表 10 衰减权重求和：
   $$\mathrm{senti}_{i,t} = \sum_{k=0}^{89} w_k \cdot Score_{i, t-k}, \qquad w_k = \frac{1}{k+1} \in \left\{1, \frac{1}{2}, \dots, \frac{1}{90}\right\}$$
2. **负面 3 倍加权调整因子 `senti_adj`**：针对研报正负样本比约为 `3:1` 的结构性乐观偏差，构造非对称情感得分：
   $$s_{\text{adj}} = \begin{cases} p_{\text{pos}} - 0.5, & p_{\text{pos}} \ge 0.5 \\ 3(p_{\text{pos}} - 0.5), & p_{\text{pos}} < 0.5 \end{cases}$$
   随后按与 `senti` 相同的聚合与 90 日衰减求和。
3. **传统对比因子**：
   - `report_score`：取朝阳永续 `SCORE_ID`（0=无, 1=卖出, 2=减持, 3=中性, 5=增持, 7=买入），相同聚合加权；
   - `report_num`：过去 90 自然日每日研报篇数，相同衰减加权。
4. **增量残差因子**：将 `senti`、`senti_adj` 分别对 `report_score` 和 `report_num` 截面回归取残差，得 `senti_res` 与 `senti_adj_res`。

### 2.3 相关性与单因子测试结果（`2010-05-04`～`2020-12-31`，图表 17–19、34–35）

- **截面相关性**（图表 17）：
  - `senti` vs `report_score`=`0.7676`，vs `report_num`=`0.7340`，vs `senti_adj`=`0.5878`，vs 对数市值=`0.2133`。
  - `senti_adj` vs `report_score`=**`0.1386`**，vs `report_num`=**`0.0655`**，vs 一致预期 ROE=`0.1781`，vs 对数市值=`-0.0802`（极低冗余度！）。

- **月频单因子测试汇总**（流通市值平方根 WLS 回归 + 行业市值中性五层等权，双边千四）：

| 股票池 | 因子 | RankIC 均值 | IC_IR | TOP 组合年化超额 | 多空年化 | 多空夏普 | TOP IR | 月均换手 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 沪深 300 | `senti` | **`4.38%`** | `0.31` | **`7.39%`** | **`16.56%`** | **`1.34`** | **`1.00`** | `72.35%` |
| 沪深 300 | `senti_res` | `1.74%` | `0.14` | `3.79%` | `8.27%` | `0.76` | `0.59` | `83.19%` |
| 沪深 300 | `senti_adj` | `2.36%` | `0.18` | `5.40%` | `9.72%` | `0.86` | `0.82` | `78.67%` |
| 沪深 300 | `senti_adj_res` | `2.17%` | `0.16` | `4.95%` | `8.66%` | `0.77` | `0.75` | `79.93%` |
| 中证 500 | `senti` | `3.71%` | `0.26` | `5.58%` | `10.36%` | `0.91` | `0.83` | `75.07%` |
| 中证 500 | `senti_adj` | `2.91%` | `0.28` | `6.26%` | `11.15%` | `1.21` | `1.03` | `80.82%` |
| 中证 500 | `senti_adj_res` | `2.98%` | **`0.30`** | **`7.03%`** | **`11.96%`** | **`1.32`** | **`1.17`** | `81.99%` |
| 全 A 股 | `senti` | `3.71%` | `0.31` | `4.18%` | `12.21%` | `1.26` | `0.78` | `72.57%` |
| 全 A 股 | `senti_adj` | `2.81%` | `0.27` | `4.39%` | `11.11%` | `1.21` | `0.89` | `79.14%` |
| 全 A 股 | `senti_adj_res` | `2.80%` | `0.26` | **`4.53%`** | `11.27%` | `1.23` | **`0.93`** | `80.43%` |

- 对比基准（附录图表 34、35）：沪深 300 中 `report_num` RankIC `5.11%`（多空 `16.54%`、IR `0.98`），`report_score` RankIC `4.01%`（多空 `12.10%`、IR `0.62`）；中证 500 中 `senti_adj_res`（多空 `11.96%`、TOP IR `1.17`）显著超越 `report_num`（`9.53%`/`0.74`）和 `report_score`（`7.92%`/`0.47`）。
- **行业内表现分化**（图表 29–30）：`senti` 在石油石化、食品饮料、传媒、银行、机械等行业显著有效；在通信、商贸零售、建筑等行业无效或反向。
- **TOP80 绝对收益组合**（中证 800 成分股，月频流通市值加权，双边千四，`2011-01-31`～`2020-12-31`，图表 31–33）：年化收益 **`14.90%`**（中证 800 `5.10%`），波动率 `25.50%`，夏普 **`0.58`**（vs `0.22`），最大回撤 `46.50%`（vs `50.90%`），月均双边换手 `84.70%`；2019 年 **`51.61%`**、2020 年 **`69.69%`**（基准 `33.71%` / `25.79%`）。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：**原生高价值另类因子 (`native`)**。实盘落地建议两条关键原则：(1) 必须严格以数据库 `INTO_DATE` 而非研报撰写日构建点时（PIT）特征；(2) 若因子库已含分析师覆盖度/评级因子，应优先引入负面 3 倍加权并做正交化后的 **`senti_adj_res`**，其在中证 500/全 A 增量显著；且建议直接升级为更贴合研报语料域的金融领域 LLM/FinBERT 以消除“新闻标题微调→研报摘要推理”的域偏移风险。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：不适用个股分析师研报数据 (`not_applicable`)。但“轻量中文 BERT 在标注新闻标题微调 → 零样本预测无标注行业研究文本 → 负面 3 倍非对称加权 → 90 日调和衰减聚合”的 NLP 管线可迁移至商品期货产业研报/期市资讯情绪打分及沪深 300/中证 500 股指期货成分股聚合情绪择时 (`adapt_needed`)。
  - **可用 500ms 五档快照近似替代 L3**：不适用。
  - **依赖逐笔委托无法直接复现**：无。
- **可转债 (`convertible_bond`)**：**可直接映射正股因子 (`direct`)**，将正股 `senti_adj_res` 映射至对应可转债，筛选基本面与卖方预期边际恶化前的风险回避标的及高景气正股转债。
- **高频做市/执行 (`hft_maker`)**：**不适用**（事件驱动且发布延迟远超毫秒级；但可将负面极端新闻事件作为盘前黑名单/停机风控开关）。
- **可直接落地的候选因子/信号表达式清单**：
  1. `senti_{i,t} = sum_{k=0}^{89} (1/(k+1)) * mean_reports(mean_sents(p_pos - 0.5))`（原始研报情感衰减因子，严控 `INTO_DATE`）
  2. `senti_adj: s_adj = (p_pos - 0.5) if p_pos >= 0.5 else 3 * (p_pos - 0.5)`（负面 3 倍非对称情感因子）
  3. `senti_adj_res = resid(OLS(senti_adj ~ 1 + report_score + report_num))`（低冗余增量 Alpha 因子，中证 500 TOP IR `1.17`）
