---
schema_version: '2.0'
doc_id: arxiv_2201_01770
title: 'NumHTML: Numeric-Oriented Hierarchical Transformer Model for Multi-task Financial Forecasting（面向数值理解的层次化多模态财报电话会 Transformer）'
source_type: academic_paper
institution: Westlake_Univ_UCD
institution_type: academic
source_channel: arXiv:2201.01770v1 [cs.LG] / AAAI 2022
series: AAAI Conference on Artificial Intelligence
authors:
- Linyi Yang
- Jiazheng Li
- Ruihai Dong
- Yue Zhang
- Barry Smyth
report_date: '2022-01-05'
year: '2022'
publish_date: '2022-01-05'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
applicable_assets:
- equity
- convertible_bond
- credit_bond
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: not_applicable
  futures_index: adapt_needed
  futures_treasury: not_applicable
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: direct
research_domain: event_driven
strategy_tracks:
- nlp_filings_sentiment
- earnings_pead_analyst
- dl_rl_gp_mining
economic_l1:
- network_graph_alt
- expectations_events
- volatility_higher_moments
economic_l2:
- nlp_text_sentiment
- earnings_surprise_pead
- realized_vol_idiosyncratic
input_freq: event_irregular
holding_horizon: short_swing
data_tiers:
- alt_text_nlp_graph
- price_daily_ohlcv
reproducibility: needs_alt_or_external_data
methodology:
- nlp_llm
- deep_learning
- event_study
kb_status: tier1_verified
external_report_ids: []
source_url: https://arxiv.org/abs/2201.01770
digest_rel_path: digests/2022/Westlake_Univ_UCD/2022-01-05_yang_numhtml_hierarchical_transformer.md
abstract: 论文针对现有金融语言模型将财报电话会中的金额、百分比、年份等数字当普通词元处理而丧失量级语义的缺陷，提出数值导向层次化多模态 Transformer（NumHTML，AAAI 2022）。模型先在 WWM-BERT 上执行两项结构化自适应预训练任务——四类数值类别分类（货币/时间/百分比/其他，ROC AUC 由 0.904 升至 0.977）与五数同量级最大值比较（准确率由 0.88 升至 0.94）；再将句级文本嵌入与 27 维 Praat 声学特征融合输入句级 Transformer，并采用 Pareto 多任务学习（K=10 偏好向量）联合优化涨跌预测与波动率预测。在 S&P 500 576 场财报电话会（88,829 对齐句，按时间 7:1:2 切分）上，多模态 NumHTML 在 3/15/30 日方向预测全面领先基线（MCC3=0.325**, F1_3=0.722*, F1_30=0.770**），3 日事件多空模拟收益 $77.81、夏普 1.62（对比 Buy-all $36.59/0.76、HTML $72.47/1.52、Ensemble $75.73/1.59），但审计提示回测为零手续费且按单股计价（非等权资金）。
---

# NumHTML: Numeric-Oriented Hierarchical Transformer Model for Multi-task Financial Forecasting（面向数值理解的层次化多模态财报电话会 Transformer）

## 1. 元数据与来源说明

- **原始标题**：*NumHTML: Numeric-Oriented Hierarchical Transformer Model for Multi-task Financial Forecasting*
- **作者与机构**：Linyi Yang、Yue Zhang（西湖大学西湖高等研究院/工学院）；Ruihai Dong、Barry Smyth（University College Dublin）；Jiazheng Li（University of Warwick）。
- **发表/上传日期**：`2022-01-05`（`arXiv:2201.01770v1 [cs.LG]`，发表于 AAAI 2022）。
- **来源链接**：[arXiv:2201.01770](https://arxiv.org/abs/2201.01770) / 原始 PDF：`raw_sources/github/track_a/CTA-Quant-Papers/68_NumHTML_Hierarchical_Transformer_Yang2022.pdf`（9 页）。
- **核验口径**：`pdftotext -layout` 全文 9 页通读，完整核对 Eqs. (1)–(10) 与 Tables 1–4 实证及消融结果。

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 四大核心模块架构（Section 3）

1. **结构化自适应预训练（Structured Adaptive Pre-training，增强词级 WWM-BERT 数值理解）**：
   - **任务一：数值类别分类（NCC）**：基于触发词与规则将含数字语句多标签标注为四类——`Monetary`（货币金额）、`Temporal`（时间年份）、`Percentage`（百分比）、`Other`，微调 WWM-BERT；验证集 **LRAP 由 `0.920` 提至 `0.973`**、**ROC AUC 由 `0.904` 提至 `0.977`**（Table 1）；
   - **任务二：同量级数值大小比较（MC）**：冻结倒数第二层后，输入同类别相似量级的 5 个数字列表（如 `[$1.2, $2.5, $5, $9.8, $9.9]`），经 BiLSTM + Softmax 预测最大值索引；验证集全类别准确率由 **WWM-BERT `0.88` 提至 `0.94`**（Table 2：货币 `0.93`、时间 `0.85`、百分比 `0.99`）。
2. **多模态融合与句级 Transformer 编码器（Section 3.2）**：
   - 解决长文档超 512 token 限制：对每句 $W_i$ 取增强 WWM-BERT 倒数第二层平均池化得句向量 $T_i$，与 Praat 提取的 **27 维声学特征** $A_i$ 对齐拼接并加句级位置编码 $P_i$：$s_i^{(k)} = (T_i^{(k)}, A_i^{(k)}) + P_i$；输入句级自注意力 Transformer 编码整场电话会。
3. **Pareto 多任务学习（Pareto MTL，Section 3.3）**：
   - 过去多任务模型（Sawhney et al. 2020）为提升波动率预测往往牺牲方向预测精度；本文采用 Lin et al. (2019) Pareto MTL，在目标空间 $\mathbb{R}_+^2$ 设置 $K=10$ 个单位偏好向量 $\{u_1,\dots,u_{10}\}$ 将 3.45 亿参数多目标优化转化为 7 维受约束子问题，自动产出动态任务权衡权重：
     $$F = \alpha_{\text{pareto},1}\sum_i (\hat{y}_i - y_i)^2 + \alpha_{\text{pareto},2}\sum_j (\hat{y}_j - y_j)^2$$
     （注：原文 Eq. (5) 与正文把 `pareto` 拼写笔误为 `patero`，且正文误将两权重均印为 `α_patero1`。）

### 2.2 S&P 500 财报电话会实证与交易模拟（Section 4 & Tables 3–4）

- **数据集**：Qin & Yang (2019) 公开 S&P 500 财报电话会文本-音频对齐数据集，共 **576 场电话会**、**88,829 句**，按时间顺序严格 **7:1:2** 划分训练/验证/测试集；预测窗口 $n \in \{3, 7, 15, 30\}$ 交易日，波动率目标 $v_{[0,n]} = \ln\sqrt{\frac{1}{n}\sum_{i=1}^n (r_i - \bar{r})^2}$。
- **涨跌方向预测（Table 3，高者优）**：

| 模型 | $MCC_3$ | $MCC_7$ | $MCC_{15}$ | $MCC_{30}$ | $F1_3$ | $F1_7$ | $F1_{15}$ | $F1_{30}$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Price-based LSTM | 0.069 | 0 | 0.097 | 0 | 0.271 | 0.694 | 0.200 | 0.765 |
| Text-only HTML | 0.195 | 0.007 | 0.119 | 0.022 | 0.623 | 0.688 | 0.648 | 0.700 |
| Text-only **NumHTML** | **0.229\*\*** | 0.009 | 0.122 | 0.031 | **0.689\*** | 0.691 | 0.644\*\* | **0.727\*** |
| Multi-modal HTML | 0.280 | 0.125 | 0.196 | 0.131 | 0.696 | 0.695 | 0.703 | 0.748 |
| Multi-modal Ensemble (Sawhney) | 0.321 | 0.128 | 0.191 | 0.128 | 0.702 | 0.698 | 0.702 | 0.761 |
| NumHTML (w/o Pareto MTL) | 0.293 | **0.129** | 0.198 | 0.133 | 0.701 | **0.700** | 0.711 | 0.759 |
| NumHTML (w/o Adaptive Pre-training) | 0.282 | 0.121 | 0.199 | 0.130 | 0.697 | 0.668 | 0.705 | 0.746 |
| **NumHTML (Multi-modal 完整版)** | **0.325\*\*** | 0.126 | **0.206\*\*** | **0.136\*** | **0.722\*** | 0.697 | **0.716\*** | **0.770\*\*** |

- **3 日事件交易模拟（Table 4，基于 $n=3$ 预测做多/做空，零费率、每股交易 1 股）**：
  - `Buy-all`: Profit `$36.59`, Sharpe `0.76`；`Short-sell-all`: `-$36.59`, `-0.77`；`Random`: `-$25.78`, `-0.58`；
  - `MRDM`: `$38.75`, `0.81`；`HTML`: `$72.47`, `1.52`；`NumHTML (w/o Pareto)`: `$73.90`, `1.53`；`Ensemble`: `$75.73`, `1.59`；
  - **`NumHTML (完整版)`**：Profit **`$77.81`**，Sharpe **`1.62`**（同时在 Fig. 3 中取得多模态波动率预测最低平均 MSE）。
- **核心局限与严谨审计**：(1) **总样本仅 576 场电话会**（测试集约 115 场），小样本统计功效有限；(2) **交易模拟设定极度简化**：零交易费用、每次仅买卖 **1 股**（价格加权而非等资金加权，高价股主导盈亏）、且未说明交易执行是否在电话会次日开盘而非当日收盘（盘后电话会若取当日收盘存在 1 日前视风险）；(3) 依赖高质量句级对齐音频（A 股业绩说明会较难批量获取全量对齐音频）。

---

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：
  - *高价值迁移组件（即便纯文本也有效！）*：看 Table 3，**纯文本版 NumHTML（`MCC_3=0.229` vs `HTML 0.195`）已取得显著增益**！在 A 股场景中，可直接将 **“NCC 四类数值分类 + MC 同量级大小比较”结构化自适应预训练**迁移到中文 FinBERT / 财报年报 / 业绩预告 / 券商深度研报 / 互动易问答文本上，让模型真正理解“同比增速 35% vs 12%”、“营收 50 亿 vs 5 亿”；再叠加 **Pareto MTL 联合预测事件后 3–30 日超额收益与已实现波动率**，大幅增强 PEAD 与研报 NLP 因子表现。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - *可直接用于分钟/日频 CTA*：不适用（上市公司电话会事件驱动，商品无对应财报电话会；仅可对**期权 `options_equity`** 直接应用——预测业绩会后 3–30 日已实现波动率可用于美股/个股期权财报跨式波动率交易）。
  - *可用 500ms 五档快照近似替代 L3*：不适用。
  - *依赖逐笔委托无法直接复现*：无。
- **高频做市/执行（`hft_maker`）**：不适用。
- **可直接落地的候选模型/组件清单**：
  1. `Numeral_Adaptive_Pretrain_NCC_MC`：中文财报/研报编码器的数值类别分类（货币/时间/百分比/其他）+ 5 数最大值比较两阶段自适应预训练；
  2. `Hierarchical_Doc_Transformer`：词级编码 $\rightarrow$ 句级池化 $\rightarrow$ 句级自注意力 Transformer（突破长公告/年报 512 token 截断）；
  3. `Pareto_MTL_RetVol_Head`：以 $K=10$ 偏好向量联合优化事件后收益方向与 $n$ 日波动率预测（同时输出 Alpha 方向与期权/风控波动率信号）。
