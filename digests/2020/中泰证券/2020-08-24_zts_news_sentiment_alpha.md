---
schema_version: '2.0'
doc_id: pdf_zts_news_sentiment_2020
title: 寻找另类Alpha因子系列之一：基于新闻舆情数据的选股因子
source_type: broker_pdf
institution: 中泰证券
institution_type: sellside_broker
source_channel: Quant-Report
series: 寻找另类Alpha因子系列
authors:
- 唐军
- 李倩云
report_date: '2020-08-24'
year: '2020'
publish_date: '2020-08-24'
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
  futures_treasury: not_applicable
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- nlp_filings_sentiment
- cs_multifactor
- index_enhancement
economic_l1:
- network_graph_alt
- behavioral_crowding
economic_l2:
- nlp_text_sentiment
- herding_attention_noise
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- alt_text_nlp_graph
- price_daily_ohlcv
reproducibility: needs_alt_or_external_data
methodology:
- nlp_llm
- cross_sectional_sorting
- closed_form_formula
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hanzixuan/Quant-Report
digest_rel_path: digests/2020/中泰证券/2020-08-24_zts_news_sentiment_alpha.md
abstract: 中泰证券另类 Alpha 系列之一基于通联数据（1500+ 新闻源，覆盖 99.86% A 股，2016.01–2020.06 月度调仓、剔次新、基准中证 800 等权 1.43%）系统演进新闻舆情选股因子：原始月度情绪均值多空仅 2.91%（夏普 0.70）、新闻数量多空 1.29%（最少报道组占优）、未过滤情绪和多空 3.65%（夏普 0.66，2016 失效）；核心突破在于引入“基本面信息标签 + 强相关（=2）+ 转载去重”三重清洗，多空年化跃升至 8.10%（夏普 1.47、最大回撤 -6.8%）、多头年化 14.53%（月胜率 69%）。市值分层揭示未过滤新闻仅在大盘前 20% 有效而在小盘反转，而基本面强相关清洗后在小盘（多空 13.78%/夏普 1.74，多头 17.90%/空头 -9.28%）与超大盘（多头 17.32%）双双强劲；正面情绪占比 |Pos|/(|Pos|+|Neg|) 达多空 9.81%（夏普 1.31、多头 15.91%）；三重交集多头（基本面强相关情绪和前 20% ∩ 全部强相关情绪波动后 20% ∩ 正面情绪占比前 20%）年化达 31.22%（夏普 1.21、回撤 -17.2%、胜率 70%）。审计特别警示：NLP 情感模型训练期（2014.07–2019.01）与回测期高度重叠，存在潜在样本内 NLP 泄漏风险。
---

# 寻找另类 Alpha 因子系列之一：基于新闻舆情数据的选股因子

## 1. 数据清洗哲学：为何原始新闻情绪近乎无效？
- **数据源**：通联数据（DataYes）1500+ 新闻源，A 股覆盖率 **`99.86%`**，回测区间 `2016-01` 至 `2020-06`（4.5 年，月度调仓，剔次新股，基准中证 800 等权年化 `1.43%`）。
- **核心发现（信噪比工程演进路径）**：
  1. 原始情绪均值（`Mean`）：多空年化仅 `2.91%`（夏普 `0.70`）；
  2. 新闻数量（`Count`）：多空仅 `1.29%`，且**新闻报道最少的分组收益最高**（过度曝光/媒体关注度溢价反向规律）；
  3. 原始情绪之和（`Sum`）：多空 `3.65%`（夏普 `0.66`），2016 年明显失效，且**仅在超大市值前 20% 有效，在小市值股票中直接翻转为负向**（大量题材炒作与软文噪音）；
  4. **三重结构化清洗（关键跃迁）**：仅保留 **`基本面信息` 标签** $\cap$ **`强相关 (=2)`** $\cap$ **同稿转载去重**后，彻底剔除行情播报与题材水文，多空年化飙升至 **`8.10%`（夏普 `1.47`、最大回撤 `-6.8%`）**！

## 2. 完整实证递进表（2016-01 至 2020-06，月频五分组）

| 因子版本与过滤规则 | 多头年化 (Top20%) | 多空年化 | 多空夏普 | 最大回撤 | 核心结论与特征 |
|---|---|---|---|---|---|
| 原始情绪均值 | 未报告 | `2.91%` | `0.70` | 未报告 | 噪音大、区分度弱 |
| 原始新闻条数 | 未报告 | `1.29%` | 未报告 | 未报告 | 报道最少组收益最高（低关注度溢价） |
| 原始情绪之和（未清洗） | 未报告 | `3.65%` | `0.66` | 未报告 | 仅大盘前 20% 有效，小盘反转 |
| **基本面 + 强相关(=2) + 去重情绪和** | **`14.53%`** | **`8.10%`** | **`1.47`** | **`-6.8%`**（多头 `-27.5%`） | 多头月胜率 **69%**；小盘多空 **`13.78%`/夏普 `1.74`**（多头 `17.90%`/空头 `-9.28%`）；大盘多头 `17.32%` |
| 月度情绪变化量（$\Delta$） | `-1.70%` | 反转 | 未报告 | 未报告 | 顶部骤增反转（Top `-1.70%` vs Bottom `+3.11%`），不宜追高 |
| **正面情绪占比** $\frac{\|\text{Pos}\|}{\|\text{Pos}\|+\|\text{Neg}\|}$ | **`15.91%`** | **`9.81%`** | **`1.31`** | 未报告 | 自动消除新闻绝对数量与市值偏差 |
| **三重交集多头策略**（基本面强相关和前 20% ∩ 全部强相关波动率后 20% ∩ 正面占比前 20%） | **`31.22%`** | — | **`1.21`**（多头） | **`-17.2%`** | 月胜率 **`70%`**（零交易成本、极窄交集风险见审计） |

## 3. 严格审计发现（4 项关键风险与 PDF 勘误）
1. **【重大方法学风险：NLP 样本内泄漏！】**：报告披露通联底层 NLP 情绪分类模型的训练语料区间为 **`2014-07` 至 `2019-01`**，与本策略 `2016-01` 至 `2020-06` 的回测区间高度重叠（超过 65% 的回测期落入 NLP 训练集）！若情感词典/分类器权重在训练时用过未来股价表现打标或见过 2016–2018 特定暴雷词汇，将显著虚高样本内 Alpha；上实盘必须以 **2020–2025 严格真样本外**检验为准。
2. **【短样本 + 零费用 + 窄交集过拟合风险】**：回测期仅 4.5 年，且三重 20% 交集组合（理论平均覆盖仅 ~0.8%–2% 股票池）持股极少、未列明冲击成本与双边换手，年化 `31.22%` 不可作为实盘预期收益基准。
3. **【PDF 内部口径笔误】**：表 23 标题印作“流通市值最小 20%”，而对应正文叙述为“最小 30%”。
4. **未做 Barra 市值/行业全风格中性化对比**：虽通过“市值分组检验 + 正面占比归一化”部分控制了规模效应，但未像招商证券（2022）那样报告完整行业市值中性化后的 IC/IR 表，实盘入库前须补跑严格风格正交检验。

## 4. 跨资产迁移评估
- **A 股另类 NLP 因子工程（`native`）**：本篇最核心的工程黄金法则极具迁移价值——**新闻舆情工程的胜负不在复杂大模型，而在“事件类型过滤（基本面 vs 水文）+ 强实体相关性过滤 + 转载去重 + 正面占比/低情绪波动率”四步清洗流水线**！
- **商品期货（`adapt_needed`）**：同样适用于大宗商品资讯 NLP（如卓创/我的钢铁/金十新闻）：必须过滤掉纯盘面行情复盘快讯，仅保留**基本面供需/检修/库存/政策强相关去重新闻**，构造品种情绪正面占比与情绪波动稳定性指标。
