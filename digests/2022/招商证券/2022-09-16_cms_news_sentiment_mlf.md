---
schema_version: '2.0'
doc_id: pdf_cms_news_sentiment_2022
title: “蓝海启航”系列研究之二：新闻情绪数据在中低频Alpha中的应用
source_type: broker_pdf
institution: 招商证券
institution_type: sellside_broker
source_channel: Quant-Report
series: 蓝海启航系列研究
authors:
- 周靖明
report_date: '2022-09-16'
year: '2022'
publish_date: '2022-09-16'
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
- corporate_events
economic_l1:
- network_graph_alt
- momentum_trend
economic_l2:
- nlp_text_sentiment
- cs_momentum
input_freq: daily
holding_horizon: short_swing
data_tiers:
- alt_text_nlp_graph
- price_daily_ohlcv
reproducibility: needs_alt_or_external_data
methodology:
- nlp_llm
- tree_boosting
- cross_sectional_sorting
- event_study
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hanzixuan/Quant-Report
digest_rel_path: digests/2022/招商证券/2022-09-16_cms_news_sentiment_mlf.md
abstract: 招商证券“蓝海启航”系列之二基于数库（ChinaScope）373 万条新闻情绪数据（全 A 覆盖 97.92%、300 覆盖 99.67%、500 覆盖 100%；测试区间 2016.11–2020.09 共 46 期）系统评估 8 种新闻情绪构造、行业市值中性化、调仓频率、回溯窗长与机器学习融合效果。核心发现：（1）新闻数量与 ln(MV) 极度正相关（t=15–45），中性化后多空夏普反而全面跃升：月调 20D 回溯下 Avg_Score_T 全 A 多空 15.30%/夏普 2.22/回撤 9.56%（显著空头排雷驱动：Top +3.31%/IR 0.85 vs Bottom -10.63%/IR -2.35），沪深 300 多空 13.80%/夏普 1.46，而中证 500 仅净占比 Avg_Score_Num 有效（8.95%/夏普 1.04）；（2）提频至半月/周频显著放大相关性过滤因子威力：周频全 A Avg_Score_REL_Ex 多空达 21.96%/夏普 3.15，半月频沪深 300 Avg_Score_T 达 18.40%/夏普 1.89；（3）与全部 Barra 风格相关 |rho| <= 0.20，融入 Adaboost 选股模型后将沪深 300 多空年化由 8.02%（夏普 0.67/回撤 20.76%）惊人跃升至 23.62%（夏普 2.68/回撤 5.74%），并可对动量因子实现强过滤增强（全 A 动量前 30% 叠加正面情绪由 1.84% 升至 15.22%，沪深 300 由 7.78% 升至 19.35%）。审计同步指出封面日期 2022-09 与数据截止 2020-09 错位、换手率口径异常及未披露交易费率与 NLP 训练窗等风险。
---

# “蓝海启航”系列研究之二：新闻情绪数据在中低频 Alpha 中的应用

## 1. 数据底座与 8 项因子构造矩阵
- **数据源**：数库（ChinaScope）新闻情感库，单条记录含 `relevance`（0–1 相关性）、三分类概率（中性 44% / 正面 39% / 负面 17%）。单篇得分定义为 $s = P(\text{pos}) - P(\text{neg})$（剔除中性新闻）。
- **覆盖度（截至 2020-09-30）**：全 A `97.92%`（3,957 股）、沪深 300 `99.67%`（299 股）、中证 500 `100%`（500 股）。
- **强制中性化依据**：截面回归证实个股月度新闻条数对数与流通市值对数呈高度正相关（`t` 统计量长期在 **`15 ~ 45`** 之间），所有因子必须做**行业+市值中性化**。
- **8 项候选构造**（基线 20D 回溯）：
  - `Avg_Score`（直接求和）、`Avg_Score_T`（时间衰减加权和）；
  - `Avg_Score_REL` / `Avg_Score_REL_T`（乘以相关性权重）；
  - `Avg_Score_REL_Ex` / `Avg_Score_REL_T_Ex`（先剔除 `relevance < 0.7` 后再加权）；
  - `Avg_Score_Num` / `Avg_Score_Num_Ex`（$(N_{\text{pos}} - N_{\text{neg}})/(N_{\text{pos}} + N_{\text{neg}})$，天然去新闻量级偏差）。

## 2. 核心实证结果（行业市值中性化，2016-11-30 至 2020-09-30，46 月）

### 2.1 调仓频率 × 回溯窗口矩阵（十分组多空年化 / 夏普 / 回撤）

| 场景设定 | 全 A 最优因子与业绩 | 沪深 300 最优因子与业绩 | 中证 500 最优因子与业绩 |
|---|---|---|---|
| **20D 回溯 / 月度调仓** | `Avg_Score_T`: IC `1.08%`/IR `0.20`, **L-S `15.30%`/SR `2.22`/MDD `9.56%`** (Top `+3.31%` vs **Bottom `-10.63%`**)<br>`Avg_Score_REL_T_Ex`: Top `+4.31%`(IR `1.07`) / Bottom `-9.24%` / L-S `14.64%`(SR `2.17`) | `Avg_Score_T`: IC `2.42%`/IR `0.30`(`t=2.01`), **L-S `13.80%`/SR `1.46`/MDD `11.69%`** (Top `+5.05%` vs Bottom `-8.13%`) | 和类因子全失效；**仅 `Avg_Score_Num` 有效**：L-S **`8.95%`/SR `1.04`** |
| **20D 回溯 / 半月调仓** | `Avg_Score_REL_Ex`: IC `1.20%`/IR `0.18`, **L-S `19.27%`/SR `2.81`/MDD `10.67%`** | `Avg_Score_T`: **L-S `18.40%`/SR `1.89`/MDD `7.77%`**（沪深 300 最优频率！） | `Avg_Score_Num`: L-S **`11.54%`/SR `1.27`** |
| **20D 回溯 / 周度调仓** | **`Avg_Score_REL_Ex`**: IC `1.08%`/`t=2.57`, **L-S `21.96%`/SR `3.15`/MDD `11.54%`** | 提频至周频后减弱（`Avg_Score` `13.09%`/SR `1.29`） | **`Avg_Score_Num`**: IC `1.76%`/`t=3.40`, **L-S `13.52%`/SR `1.45`** |
| **5D 回溯 / 月度调仓** | `Avg_Score_T`: **L-S `19.01%`/SR `2.69`**（但覆盖降至 1,872 股） | `Avg_Score_T`: L-S `13.72%`/SR `1.45` | `Avg_Score_Num`: L-S `14.06%`/SR `1.34`（覆盖 320 股） |

- **正交性**：`Avg_Score_T` 与 `Avg_Score_REL_T_Ex` 与全部 Barra 大类风格因子相关性满足 **`|\rho| <= 0.20`**，提供极纯粹的另类增量。

### 2.2 三大实战应用验证（2016-11 至 2020-09）
1. **事件驱动**：情绪因子相对过去 20D 均值偏离 `±3SD` 触发事件后，呈现约 120 交易日不对称漂移（正面约 `+2.5%`，负面持续下杀至约 `-4.0%`）。
2. **Adaboost 机器学习多因子融合（极其震撼的大盘跃升）**：
   - **全 A**：IC `11.64% -> 11.82%`（IR `1.27 -> 1.30`），L-S `43.13%` (SR `3.82`) -> **`44.68%` (SR `4.00`)**；
   - **沪深 300**：IC `5.41% -> 6.77%`（IR `0.57 -> 0.72`），L-S 由 `8.02%`（SR `0.67`、MDD `20.76%`）暴增至 **`23.62%`（SR `2.68`、MDD `5.74%`）**（多头超额 `4.54% -> 7.85%`，空头由 `-3.97%` 深化至 **`-13.38%`**！）。
3. **动量因子双重排序增强**：
   - **全 A 动量前 30%**：不区分年化 `1.84%`；叠加正面情绪飙升至 **`15.22%`**；叠加负面情绪骤降至 **`-10.96%`**！
   - **沪深 300 动量前 30%**：不区分 `7.78%`；叠加正面情绪飙升至 **`19.35%`**；叠加负面情绪骤降至 **`-9.89%`**！

## 3. 严格审计发现（4 项硬伤与口径警示）
1. **【报告日期与数据区间错位】**：PDF 封面落款为 `2022年09月`（文件名 `20220916`），但全篇全部图表数据截止于 **`2020-09-30`**（实为 2020 年末旧报告路演 PPT 复用，缺失 2021–2022 熊市与风格切换样本外验证！）。
2. **【换手率与费率口径不明】**：第 19–22 页十分组表中月均换手率仅印作 `6.63%~9.00%`（与正常 20D 新闻因子月换手 ~60%–85% 差整整一个数量级，疑似未除以分组权重 `0.1` 而误按全市场占比计算）；同时第 28 页声称“在考虑成本以后”却全篇**未披露单边费率 bps**，周频多空 `21.96%` 扣实盘双边 3‰ 后真实净收益需大幅折价。
3. **【图文结论小幅自相矛盾】**：第 33 页文字称“缩短回溯期表现提升均不明显”，但第 32 页数据显示全 A `Avg_Score_T` 在 5D 回溯下 L-S 从 `15.30%/SR 2.22` 跳升至 `19.01%/SR 2.69`（代价是覆盖股票数由 2,836 骤降至 1,872）。
4. **【NLP 模型训练窗未披露】**：未说明 ChinaScope 情感模型是否使用了 2016–2020 区间标注语料（存在与中泰研报同类样本内 NLP 泄漏风险）；且单新闻事件图（第 36 页）未明确 x 轴起点 1 是否包含事件发生当日（T=0）跳空收益。

## 4. 跨资产迁移与与中泰研报横向对比
- **横向互补结论**：中泰（通联）强调**内容标签清洗（基本面+去重）**，招商（数库）强调**强制市值中性化 + 空头排雷主导 + 动量交互过滤 + 中证 500 必须用占比口径 `Avg_Score_Num`**；两篇叠加即可形成完整的中文新闻舆情工程最佳实践（`基础去重基本面过滤 + 相关性≥0.7 + 市值行业中性化 + 动量×正面情绪交互 + 底部负面情绪排雷`）。
- **跨资产迁移**：在商品期货（`adapt_needed`）上，将“动量前 30% × 正面供需新闻情绪 / 剔除负面情绪”双重过滤用于 CTA 截面动量组合，可检验是否显著过滤掉假突破与政策逆转陷阱。
