---
schema_version: '2.0'
doc_id: pdf_htsc_ai12_feat_sel_2018
title: 人工智能 12：人工智能选股之特征选择
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券研究所
series: 华泰人工智能系列
authors:
- 林晓明
- 陈烨
report_date: '2018-07-25'
year: '2018'
publish_date: '2018-07-25'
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
- etf_lof
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: direct
  options: adapt_needed
research_domain: ai_ml_infrastructure
strategy_tracks:
- cs_multifactor
- index_enhancement
- dl_rl_gp_mining
economic_l1:
- ml_composite_meta
economic_l2:
- multi_factor_combiner
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- fundamental_pit
reproducibility: needs_feature_eng
methodology:
- tree_boosting
- statistical_econometric
- convex_portfolio_opt
kb_status: tier1_verified
external_report_ids:
- '5931043'
source_url: local://raw_sources/github/track_b/huatai-finengi-report/【华泰金工】人工智能12：人工智能选股之特征选择20180725.pdf
digest_rel_path: digests/2018/华泰证券/2018-07-25_htsc_ai12_feature_selection.md
abstract: 华泰人工智能系列第 12 篇（林晓明/陈烨，2018-07-25）系统对比 6 种特征选择方法（Filter 过滤法：F 检验+K=60、互信息 MI+K=60、F+FPR、F+FDR；Embedded 嵌入法：L1-SVM、随机森林重要度）在 LR_6m、XGBoost_6m 与 XGBoost_72m 三类选股模型上的样本外实证（2011.01–2018.07，70 因子池，严格行业+市值中性、2% 个股偏离上限的沪深 300 与中证 500 指数增强）。核心实证发现：(1) 模型 AUC 在保留约 50/70 特征处见顶，最高频入选因子均为量价类（exp_wgt_return_6m、bias_turn_1m、std_FF3factor_1m）；(2) 对主力 XGBoost_72m，F+FPR 过滤法可将沪深 300 增强超额由 6.08% 提至 6.65%（MDD 5.25%->3.75%、IR 1.72->1.93、Calmar 1.16->1.77），将中证 500 增强超额由 15.36% 提至 17.78%（MDD 7.36%->5.69%、IR 2.38->2.78、Calmar 2.09->3.13）；F+K=60 表现相近（300 超额 7.01%/IR 1.92，500 超额 17.48%/IR 2.76/Calmar 3.39）；(3) 诚实负面结论：L1-SVM 与 RF 等嵌入法反而损伤 XGBoost_72m 绩效，且在人工精选 70 因子池上特征选择增益上限小于 3%，真正主战场在于原始高维噪音特征池预筛。【审计警示】超参在 2010 年样本上用随机 90/10 切分调优（尚未引入 AI14 时序 CV），第 23 页存在“基于互信息+FPR”复制笔误。
---

# 人工智能 12：人工智能选股之特征选择

## 1. 特征选择方法体系与实证框架
报告从工程实用性出发，对比 Filter（过滤式，低算力）与 Embedded（嵌入式，借模型稀疏/重要度）共 **6 种主流方法**（因算力过高跳过 Wrapper 包装法）：
1. **单变量过滤法（Filter）**：
   - `F-test + SelectKBest (K=60)`（方差分析 $F$ 统计量，捕捉线性相关性）；
   - `Mutual Information (MI) + SelectKBest (K=60)`（互信息，捕捉非线性依赖）；
   - `F-test + FPR`（按假阳性率 $p < \alpha$ 动态保留，不固定 $K$）；
   - `F-test + FDR`（Benjamini-Hochberg 控错误发现率动态保留）。
2. **模型嵌入法（Embedded）**：
   - `L1-SVM`（$L_1$ 正则线性支持向量机稀疏系数过滤）；
   - `Random Forest Importance`（基于基尼不纯度减少量的特征重要度截断）。
- **严格指增回测框架（2011-01 至 2018-07）**：70 个经典多因子池，在 `LR_6m`、`XGBoost_6m`、`XGBoost_72m` 三个基模型上滚动执行特征选择，进入**严格行业中性 + 市值中性 + 单股权重偏离上限 2%** 的沪深 300 与中证 500 线性规划指增组合。

## 2. 核心实证结果（主力模型 `XGBoost_72m`，严格行业+市值中性，2% 偏离）
- **特征数量敏感性与高频入选特征**：随保留特征数增加，样本外 AUC 在约 **50/70 个特征**附近见顶后趋平；跨期入选频率最高的前列特征高度集中于**量价与波动类因子**（`exp_wgt_return_6m`、`bias_turn_1m`、`std_FF3factor_1m`）。

| 基准组合 | 特征选择方法 | 年化超额收益 | 最大回撤 (MDD) | 信息比率 (IR) | Calmar 比率 |
|---|---|---:|---:|---:|---:|
| **沪深 300 增强** | 无特征选择（基准 `XGB72m`） | `6.08%` | `5.25%` | `1.72` | `1.16` |
| 沪深 300 增强 | **`F + FPR`** | **`6.65%`** | **`3.75%`** | **`1.93`** | **`1.77`** |
| 沪深 300 增强 | **`F + K=60`** | **`7.01%`** | 未报告 | **`1.92`** | 未报告 |
| **中证 500 增强** | 无特征选择（基准 `XGB72m`） | `15.36%` | `7.36%` | `2.38` | `2.09` |
| 中证 500 增强 | **`F + FPR`** | **`17.78%`** | **`5.69%`** | **`2.78`** | **`3.13`** |
| 中证 500 增强 | **`F + K=60`** | **`17.48%`** | `5.16%` | **`2.76`** | **`3.39`** |

- **重要负面与边界结论（高度诚实）**：
  1. **嵌入式二次筛特征适得其反**：`L1-SVM` 和 `RF Importance` 筛选后再喂给 `XGBoost_72m` 反而**全面跑输无筛选基准**（XGBoost 自身具备树分裂隐式特征选择，前置模型过滤与主模型归纳偏置错配时会错杀有效交互因子）。
  2. **精选因子池边际提升有限（`< 3%`）**：在已有 70 个经人类投研精选的低噪音成熟因子上，任何特征选择方法的年化超额提升都较为温和（`< 3%`）；特征选择的真正主战场在于**数千维遗传规划/高频衍生粗特征池的去噪降维**。

## 3. 审计发现
1. **早期验证集切分瑕疵**：超参数在 2010 年样本上仍采用**随机 90/10 切分**（报告发布于 `AI14` 引入严格时序交叉验证之前），在面板数据中存在轻微跨期信息泄漏隐患。
2. **原文排版笔误**：第 23 页章节/图表标题重复误印为 `基于互信息+FPR`（实为对应其他过滤组合的复制粘贴错误）。

## 4. 跨资产 / 期货迁移评估
- **全资产通用（`direct`）**：在期货 CTA（尤其是品种数量仅 30–60 个的横截面低自由度场景）中，特征维数过高极易过拟合；`F+FPR` / `F+FDR` 等动态统计学过滤法计算极快且可随市场有效因子数量动态缩放特征子集，**切忌用 L1 线性模型给树模型做前置特征筛选**（会误删纯非线性交互特征，这与 `AI10` 宏观正交结论一脉相承）。
