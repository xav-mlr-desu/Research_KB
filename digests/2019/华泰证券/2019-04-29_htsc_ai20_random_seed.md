---
schema_version: '2.0'
doc_id: pdf_htsc_ai20_randseed_2019
title: 人工智能 20：必然中的偶然：机器学习中的随机数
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
report_date: '2019-04-29'
year: '2019'
publish_date: '2019-04-29'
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
- futures_treasury
- etf_lof
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: direct
  options: direct
research_domain: ai_ml_infrastructure
strategy_tracks:
- cs_multifactor
- dl_rl_gp_mining
economic_l1:
- ml_composite_meta
economic_l2:
- multi_factor_combiner
- dl_sequence_embedding
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- fundamental_pit
reproducibility: ready_formula
methodology:
- tree_boosting
- deep_learning
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- '3722628'
source_url: local://raw_sources/github/track_b/huatai-finengi-report/【华泰金工】人工智能20：必然中的偶然：机器学习中的随机数20190429.pdf
digest_rel_path: digests/2019/华泰证券/2019-04-29_htsc_ai20_random_seed.md
abstract: 华泰人工智能系列第 20 篇（林晓明/陈烨/李子钰/何康，2019-04-29）承接 AI19，系统剖析机器学习回测中“随机数”对模型可复现性与收益方差的真实量级：在 4 类主流模型（逻辑回归 Logit、XGBoost、随机森林 RF、多层神经网络 ANN 70-100-10-2 ReLU+Dropout 0.2）上各跑 100 次独立随机种子，并给出 sklearn/XGBoost/Keras(TensorFlow) 工程级确定性复现指南（单线程 CPU + 固定 numpy/tf/python hash 种子）。核心发现：(1) 模型随机性谱系：凸优化 Logit 方差几乎为 0；XGBoost 与 RF 种子方差较窄；非凸神经网络 ANN 种子分化极大（Top 组合最佳 vs 最差种子年化相差 >1.5%，多空年化相差 >2.0%！工程上必须强制执行多随机种子集成）；(2) 图表 39 首次给出 XGBoost 四大不确定性来源的变异系数（CV）统一全景排序：回测时间区间（RankIC CV 5.84% / 多空收益 CV 8.45% / Top 收益 CV 63.34%） >> 样本外数据抽样（1.27% / 2.98% / 3.96%） > 样本内数据抽样（0.62% / 1.58% / 2.09%） > 随机种子（0.20% / 0.85% / 1.25%）。【审计捕获】图表 39 沿用了 AI19 图表 55 的 Top 组合夏普计算 Bug（3.13±1.99）。
---

# 人工智能 20：必然中的偶然：机器学习中的随机数

## 1. 随机性来源拆解与工程级可复现规范
模型训练中的随机数并非噪声小事——在深度学习与列采样树模型中，未固定种子会导致两次回测结果完全漂移。报告给出工业级可复现清单：
1. **随机性核心来源**：树模型的行列子采样（`subsample`, `colsample_bytree`）与特征分裂打平；神经网络的权重随机初始化（Glorot/He）、Mini-batch 随机打乱、Dropout 掩码以及 GPU/多线程异步浮点累加非结合律。
2. **Python 确定性复现操作要点**：
   - `scikit-learn` / `XGBoost`：严格固定 `random_state`（或 `seed`），注意多线程浮点归约仍可能有极微尾差；
   - `Keras / TensorFlow`：必须同时固定 `PYTHONHASHSEED`、`random.seed`、`np.random.seed`、`tf.set_random_seed`，并在追求逐比特复现时强制限制为**单线程 CPU**（或关闭 cuDNN 非确定性算子）。

## 2. 四类模型 100 随机种子敏感性实证（70 因子选股）
- **逻辑回归（`Logit`）**：损失函数严格凸、存在唯一全局最优解，100 次种子下 RankIC、多空收益与 Top 收益方差**近乎为 0**。
- **树模型（`XGBoost` / `Random Forest`）**：因行列采样与贪婪树构建存在温和种子方差，但分布高度集中（XGBoost 种子变异系数：RankIC `0.20%`、多空收益 `0.85%`、Top 收益 `1.25%`）。
- **深度神经网络（`ANN`, 结构 `70-100-10-2`, ReLU + Dropout `0.2`）**：高度非凸损失曲面 + 随机初始化 + Dropout 导致 100 种子结果剧烈分化——**Top 组合最佳与最差种子的年化收益极差超过 `1.5%`，多空年化极差超过 `2.0%`**！
  - **工程铁律**：任何神经网络/深度学习选股或择时策略，**绝对禁止单种子上线或单种子做消融对比**，必须使用 $K \ge 5\text{–}10$ 个独立随机种子训练并对截面标准化预测值取均值（Seed Bagging），否则无法分辨“新特征有效”还是“换了好运气种子”。

## 3. 全景统一度量：XGBoost 四大不确定性来源变异系数（CV）排序（图表 39）
整合 `AI19` 三层级 Bootstrap 与本篇 100 随机种子实验，首次在同一口径下量化四大随机性来源对绩效指标的相对冲击（变异系数 $\text{CV} = \sigma / |\mu|$）：

| 不确定性来源（按破坏力由大到小） | RankIC 变异系数 (CV) | 十分组多空年化收益 CV | Top 组合年化收益 CV |
|---|---:|---:|---:|
| **1. 回测月份区间选择**（`AI19` 方案 3） | **`5.84%`** | **`8.45%`** | **`63.34%`** |
| **2. 样本外截面数据波动**（`AI19` 方案 2） | `1.27%` | `2.98%` | `3.96%` |
| **3. 样本内训练数据扰动**（`AI19` 方案 1） | `0.62%` | `1.58%` | `2.09%` |
| **4. 模型随机种子**（`AI20` 100 seeds） | `0.20%` | `0.85%` | `1.25%` |

- **终极方法论启示**：对树模型而言，**回测时间窗口选择带来的偶然性是随机种子的 30–50 倍**；但在神经网络（`ANN` / `AlphaNet` / `GNN`）上，随机种子方差本身即可吞噬大部分温和特征改进，必须双管齐下（**长跨周期回测 + 多随机种子集成**）。

## 4. 审计发现
1. **继承 `AI19` 的计算 Bug**：本报告图表 39 汇总对比表中，直接沿用了 `AI19` 图表 55 的错误数据（方案 3 `Top 组合夏普比率 = 3.13 ± 1.99`），实为月度重采样夏普年化公式写错所致（真实历史 Top 夏普为 `0.66`），其余 CV 指标未受该项影响。

## 5. 跨资产 / 期货 / HFT 迁移评估
- **全资产 ML/DL 研发基础设施规范（`direct`）**：在 `Ashare_LFT`、`Futures` 以及 `hft_maker` 任何使用深度学习（LSTM/Transformer/AlphaNet/RL/GAN）的实验中，必须将 **“多随机种子平均（Seed Ensembling）+ 确定性种子记录”** 写入标准评估协议；若某项新特征/新架构在 5–10 种子均值下的提升小于 `1.5–2× 种子标准差`，则不应判定为真实 Alpha 改进。
