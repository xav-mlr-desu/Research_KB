---
schema_version: '2.0'
doc_id: pdf_ebscn_mf33_tech_link_2020
title: 多因子系列报告之三十三：科技关联因子，专利数据再挖掘
source_type: broker_pdf
institution: 光大证券
institution_type: sellside_broker
source_channel: Quant-Report
series: 光大多因子系列报告
authors:
- 周萧潇
- 刘均伟
report_date: '2020-04-29'
year: '2020'
publish_date: '2020-04-29'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- futures_commodity
- etf_lof
migration_matrix:
  cn_equity: native
  futures_commodity: adapt_needed
  futures_index: not_applicable
  futures_treasury: not_applicable
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- graph_network_spillover
- cs_multifactor
- index_enhancement
economic_l1:
- network_graph_alt
- momentum_trend
economic_l2:
- supply_chain_industry_graph
- lead_lag_spillover
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- alt_text_nlp_graph
- price_daily_ohlcv
reproducibility: needs_alt_or_external_data
methodology:
- graph_network
- closed_form_formula
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- '4230727'
source_url: https://github.com/hanzixuan/Quant-Report
digest_rel_path: digests/2020/光大证券/2020-04-29_ebscn_mf33_tech_link_patent.md
abstract: 光大证券多因子系列之三十三将 Lee et al. (2019, JFE) 与 Nguyen et al. (2020) 科技关联度框架落地 A 股 16 个制造/TMT 行业（2011–2020.03），基于 145 个 IPC 二级专利分类与 5 年期发明公布（fmgb_5Y）构建公司间技术向量余弦相似度。为突破原始 IPC 类目正交假设，引入 145×145 专利跨类共现矩阵 Pat_t 构造广义余弦相似度 Tech_Pat_ij = T_i Pat T_j' / (||T_i|| ||T_j||)，将原始科技动量（IC 1.84%/IR 0.18、多空 4.80%/夏普 1.02）升级为 V2 改进科技均值回复因子 Improved_Tech_Mean_Rev_fmgb_5Y：IC 跃升至 2.55%（IR 0.23）、多空年化 7.50%（夏普 1.67）、多头超额 10.61%（IR 2.11）；经 ROE/OP_Q_YOY/Mom1M/STD1M/Turn1M/BP 六因子中性化后仍进一步升至 IC 2.62%/IR 0.24、多空 7.10%（夏普 1.62）、多头超额 9.86%（IR 1.92）。【重大数学审计发现】报告 V2 分子公式漏乘了 Ret_i 的权重 Tech_ij，代数上并不等于加权价差（否则将与 V1 恒等！），而是意外引入了节点度倒数加权的反转修正项，复现时须严格分辨其真实数学来源。
---

# 多因子系列报告之三十三：科技关联因子，专利数据再挖掘

## 1. 学术渊源与图谱相似度构建
- **底层机制**：Lee, Sun, Wang & Zhang (2019, *JFE*) 提出投资者的有限注意力导致技术高度相似的跨行业关联公司存在价格传导滞后（Technological Momentum）；Nguyen et al. (2020) 进一步提出考虑 IPC 分类间本身存在共现关联的广义相似度矩阵。
- **数据与窗口选择**：16 个制造/TMT 行业（2011–2020.03），比较不同专利类型后发现 **5 年期发明公布（`fmgb_5Y`）**比 1 年发明授权拥有高得多的网络稠密度与图覆盖率，效果最佳。
- **两代科技相似度矩阵**（$T_i \in \mathbb{R}^{145}$ 为公司 $i$ 在 145 个 IPC 二级分类上的专利占比向量）：
  1. **原始余弦相似度**：$\text{Tech}_{i,j} = \frac{T_i T_j'}{\|T_i\| \|T_j\|}$
  2. **跨类共现修正相似度（引入 $145 \times 145$ 共现关联矩阵 $\text{Pat}_t$）**：
     $$\text{Tech\_Pat}_{i,j} = \frac{T_i \, \text{Pat}_t \, T_j'}{\|T_i\| \, \|T_j\|}$$
     *(当某专利同时落入两个 IPC 二级分类时计入共现，刻画跨学科技术邻近性。)*

## 2. 核心因子定义与【关键数学公式审计】
- **基础科技动量（`Tech_Momentum`）**：
  $$\text{Tech\_Mom}_i = \frac{\sum_{j \ne i} \text{Tech}_{i,j} \cdot \text{Ret}_j}{\sum_{j \ne i} \text{Tech}_{i,j}}$$
- **V1 科技均值回复**：$\text{Tech\_Mean\_Rev\_V1}_i = \text{Tech\_Mom}_i - \text{Ret}_i$
- **V2 改进科技均值回复（`Improved_Tech_Mean_Rev`）——【重大数学审计发现！】**：
  报告原文写出的 V2 构造公式为：
  $$\text{V2}_i = \frac{\sum_{j \ne i} \left( \text{Tech\_Pat}_{i,j} \cdot \text{Ret}_j - \text{Ret}_i \right)}{\sum_{j \ne i} \text{Tech\_Pat}_{i,j}}$$
  **严格代数展开检验**：
  1. 如果作者本意是“相似公司与本公司收益率差值的加权平均” $\frac{\sum_{j\ne i} w_{ij}(\text{Ret}_j - \text{Ret}_i)}{\sum_{j\ne i} w_{ij}}$，则它**数学上恒等于 V1**（$\text{Tech\_Mom}_i - \text{Ret}_i$），根本不可能产生不同回测结果！
  2. 正因为原文分子中**漏掉了 $\text{Ret}_i$ 前面的权重 $\text{Tech\_Pat}_{i,j}$**，展开后实际变成了：
     $$\text{V2}_i = \text{Tech\_Mom\_Pat}_i - \frac{N-1}{\sum_{j \ne i} \text{Tech\_Pat}_{i,j}} \cdot \text{Ret}_i$$
  3. **深层含义**：该“意外公式”实则给个股自身月收益反转项 $\text{Ret}_i$ 乘上了**节点总关联度（度中心性）的倒数** $\frac{N-1}{d_i}$——即**技术越冷门/越孤立的公司给予越强的反转权重，技术越处于中心枢纽的公司反转权重越轻**！这虽在回测中带来了极显著的夏普跃升（甚至经 `Mom1M` 线性中性化后依然留存，因为 $\text{Ret}_i / d_i$ 是非线性交互项！），但**绝非作者字面宣称的“配对价差均值”**。复现与上实盘前务必对两项分解做消融实验（比较 `Tech_Mom_Pat`、标准 `V1`、与显式交互项 $-\text{Ret}_i / d_i$）。

## 3. 实证表现（2011 至 2020-03，16 制造/TMT 行业）

| 因子版本 | IC 均值 | ICIR | 多空年化 | 多空夏普 | 多头年化超额 | 多头 IR |
|---|---|---|---|---|---|---|
| 原始 `Tech_Momentum` (`fmgb_5Y`) | 1.84% | 0.18 | 4.80% | 1.02 | 未报告 | 未报告 |
| **`Improved_Tech_Mean_Rev_fmgb_5Y` (V2)** | **2.55%** | **0.23** | **7.50%** | **1.67** | **+10.61%** | **2.11** |
| **V2 经六因子正交中性化后** (`ROE/OP_Q_YOY/Mom1M/STD1M/Turn1M/BP`) | **2.62%** | **0.24** | **7.10%** | **1.62** | **+9.86%** | **1.92** |

*(另注 PDF 轻微排版瑕疵：表 2 复制粘贴误将正向 IC 写为“第一组”，目录中图表 10/11 编号重复。)*

## 4. 跨资产迁移评估
- **A 股图谱动量/反转（`native`）**：本篇两大精华皆可直接复用：（1）用跨类共现矩阵 $\text{Pat}_t$ 打破独热标签正交限制（同样适用于**产业链概念共现图、基金共同重仓图、新闻共现图**）；（2）验证“图节点度倒数调制反转强度 $-\text{Ret}_i / d_i$”这一意外发现的非线性交互 Alpha 是否在所有关联图谱（供应链/分析师共覆盖）上普适成立！
- **商品期货（`adapt_needed`）**：可用产业链上下游投入产出表或宏观/品种相关性共现矩阵构造品种关联图谱 $W_{ij}$，测试品种关联领先滞后动量 $\sum_j W_{ij} r_j / \sum_j W_{ij}$ 与度调制反转项。
