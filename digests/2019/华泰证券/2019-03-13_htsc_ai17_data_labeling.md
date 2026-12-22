---
schema_version: '2.0'
doc_id: pdf_htsc_ai17_labeling_2019
title: 人工智能 17：人工智能选股之数据标注方法实证
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券研究所
series: 华泰人工智能系列
authors:
- 林晓明
- 陈烨
- 李子钰
- 何康
report_date: '2019-03-13'
year: '2019'
publish_date: '2019-03-13'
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
- volatility_higher_moments
economic_l2:
- multi_factor_combiner
- realized_vol_idiosyncratic
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- fundamental_pit
reproducibility: needs_feature_eng
methodology:
- tree_boosting
- convex_portfolio_opt
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- '3676160'
source_url: local://raw_sources/github/track_b/huatai-finengi-report/【华泰金工】人工智能17：人工智能选股之数据标注方法实证20190313.pdf
digest_rel_path: digests/2019/华泰证券/2019-03-13_htsc_ai17_data_labeling.md
abstract: 华泰人工智能系列第 17 篇（林晓明/陈烨/李子钰/何康，2019-03-13）首次引入【100 次独立随机种子】严格实证数据标注方法对树模型选股的系统性影响（2011.01–2019.02，82 因子，72 个月滚动训练+年度时序交叉验证，严格中证 500 行业+市值中性，双边 4‰ 扣费）。三大核心结论：(1) 回归全面胜过分类：XGBR（直接回归截面标准化超额收益）在多空收益（39.01%/夏普 5.70 vs XGBC 38.31%/5.67）与 2% 偏离指增（超额 16.85%/IR 2.63 vs 16.23%/2.53）均显著跑赢传统二分类 XGBC，避免了丢弃中间 40% 样本和离散化信息损失；(2) “种瓜得瓜”的风险调整标签对应律：Sharpe 标签精确拉升夏普（策略 SR 0.71->0.74，多空 SR 5.70->5.91）、IR 标签精准拉升信息比率（2.63->2.71）、Calmar 标签精准拉升卡玛比率（2.59->2.74）；(3) 多标签集成 XGBR-Combine（等权融合 XGBR + XGBR-IR + XGBR-Calmar）全面统治并大幅压缩随机种子波动：1% 偏离组合年化超额 17.86%、最大回撤仅 4.65%、IR 3.16、Calmar 3.87；2% 偏离组合超额 17.89%/IR 2.74，且 100 种子超额标准差从 0.99% 降至 0.78%、IR 标准差从 14.83% 降至 11.62%。【审计捕获】图表 11 将 CON_BP 误标为“一致预期 EP”，图表 40 所印 XGBR-IR 回撤 6.54% 与表 35 的 7.19% 存在口径矛盾。
---

# 人工智能 17：人工智能选股之数据标注方法实证

## 1. 五类数据标注方法设计（从“分类”到“风险调整回归”）
在相同 82 因子特征池、72 个月训练窗与年度时序交叉验证下，系统评测 5 种监督学习标签 $y_{i,t}$：
1. **二分类标签（`XGBC`）**：剔除中间 40% 样本，下期行业中性超额前 30% 标 1、后 30% 标 0；
2. **连续收益回归标签（`XGBR`）**：直接以下期截面去极值标准化收益率（或超额收益）作为连续回归目标，**保留 100% 样本与幅值排序信息**；
3. **夏普风险调整标签（`XGBR-Sharpe`）**：以下期个股收益除以同期个股日收益波动率 $R_{i,t+1} / \sigma_{i,t+1}$；
4. **信息比率标签（`XGBR-IR`）**：以下期个股相对中证 500 日超额收益的均值除以超额波动率（跟踪误差）$\text{IR}_{i,t+1}$；
5. **卡玛风险调整标签（`XGBR-Calmar`）**：以下期个股超额收益除以同期相对回撤深度（惩罚盘中/月中剧烈下杀的高波股）。
- **多标签集成（`XGBR-Combine`）**：对 `XGBR`、`XGBR-IR`、`XGBR-Calmar` 三个异质目标模型的截面标准化预测值等权合成。

## 2. 100 随机种子核心实证（2011-01 至 2019-02，中证 500 严格行业+市值中性，双边 4‰ 费用）

| 模型 / 标签 | 十分组多空年化 | 多空夏普 | 2% 偏离指增年化超额 | 2% 偏离 IR | 2% 偏离 Calmar | 2% 偏离超额种子标准差 |
|---|---:|---:|---:|---:|---:|---:|
| `XGBC`（二分类） | `38.31%` | `5.67` | `16.23%` | `2.53` | 未报告 | 未报告 |
| `XGBR`（收益回归） | `39.01%` | `5.70` | `16.85%` | `2.63` | `2.59` | `0.99%`（IR std `14.83%`） |
| `XGBR-Sharpe` | 未报告 | **`5.91`** | 未报告（策略 SR `0.71->0.74`） | 未报告 | 未报告 | 未报告 |
| `XGBR-IR` | 未报告 | 未报告 | 未报告 | **`2.71`** | 未报告 | 未报告 |
| `XGBR-Calmar` | 未报告 | 未报告 | 未报告 | 未报告 | **`2.74`** | 未报告 |
| **`XGBR-Combine`（2% 偏离）** | 未报告 | 未报告 | **`17.89%`** | **`2.74`** | 未报告 | **`0.78%`**（IR std **`11.62%`**） |
| **`XGBR-Combine`（1% 偏离）** | 未报告 | 未报告 | **`17.86%`** | **`3.16`** | **`3.87`**（MDD **`4.65%`**） | 显著收窄 |

- **两大方法论里程碑**：
  1. **目标函数精准映射律（“你标注什么，模型就优化什么”）**：用 `Sharpe` 标就涨组合夏普，用 `IR` 标就涨信息比率，用 `Calmar` 标就涨卡玛比率——相比硬改复杂损失函数，**修改监督标签是最低成本、最高收益的业务目标对齐手段**。
  2. **多标签集成 = 免费降方差午餐**：保持特征与算法完全不变，仅对多目标标签训练出的模型做集成，即可在提升收益的同时将随机种子带来的超额波动压缩约 **21%**（`0.99% -> 0.78%`）。

## 3. 审计发现
1. **原文表格数据自相矛盾**：图表 40 汇总表中打印 `XGBR-IR` 的最大回撤为 `6.54%`，与正文图表 35 详表中的 `7.19%` 冲突，引用时需以明细表为准。
2. **因子定义笔误**：图表 11 因子清单误将 `CON_BP` 标注为“一致预期 EP”（该笔误在后续 `AI43` 图表 27 中再次复现）。
3. **极值分母稳健性**：`Sharpe / IR / Calmar` 标签在停牌复牌或极低波动/零回撤月份存在分母趋零爆炸风险，工程落地必须对分母加下限截断（flooring）并对标签做严格截面 MAD/分位去极值与 Rank-Gauss 标准化。

## 4. 跨资产 / 期货迁移评估
- **全资产高优先级复用（`direct`）**：期货 CTA 横截面与时序模型普遍受限于样本期短、极端跳空多，直接用原始收益回归极易被个别暴涨暴跌行情主导梯度！改用**波动率/回撤风险调整后标签**（`R / realized_vol`、`R / max_drawdown`）并做 **“原始收益 + 波动调整 + 回撤调整”多标签集成**（完全无需额外另类数据），可直接无缝嵌入 `Futures` 与 `Ashare_LFT` 现有训练流水线，同时稳定收益风险比并压缩训练方差。
