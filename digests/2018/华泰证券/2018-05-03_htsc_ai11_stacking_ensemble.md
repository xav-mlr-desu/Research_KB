---
schema_version: '2.0'
doc_id: pdf_htsc_ai11_stacking_2018
title: 人工智能 11：人工智能选股之 stacking 集成学习
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券研究所
series: 华泰人工智能系列
authors:
- 林晓明
- 陈烨
- 李子钰
report_date: '2018-05-03'
year: '2018'
publish_date: '2018-05-03'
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
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: ai_ml_infrastructure
strategy_tracks:
- cs_multifactor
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
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- '5931044'
source_url: local://raw_sources/github/track_b/huatai-finengi-report/【华泰金工】人工智能11：人工智能选股之stacking集成学习20180503.pdf
digest_rel_path: digests/2018/华泰证券/2018-05-03_htsc_ai11_stacking_ensemble.md
abstract: 华泰人工智能系列第 11 篇（林晓明/陈烨/李子钰，2018-05-03）针对金融时序不可随机 K 折打乱的痛点，提出改良金融 Stacking 集成框架：以严格时间顺序切分“基模型训练集 -> 元模型验证集 -> 样本外预测”，核心创新在于同时引入【异质基模型 + 异质训练窗口】（长窗稳健捕捉长期规律 + 短窗敏捷适应风格切换）。报告设计模型适配度指标 S = Sharpe / Corr（以 XGBoost_72m 为基准筛选低相关高夏普搭档，优选出 XGBoost_6m 适配度 1.57 与 LR_6m 适配度 1.53）。2011.02–2018.04 全 A 行业中性对冲中证 500 实证中，最优双模型组合 Stacking2（XGBoost_72m + LR_6m，2 个月验证窗，元模型逻辑回归）实现全面跃升：N=4 时年化超额 29.03%、最大回撤由 XGB72m 的 23.28% 断崖式压降至 8.92%、IR 3.70、Calmar 3.25（N=6 时超额 27.75%/IR 3.84）；单因子五分组多空年化 33.82%/夏普 5.03/MDD 6.17%、十分组第 1 与第 10 档 2011–2018 年排名从未易位，月均 IC 10.94%/ICIR 1.47（IC>0 占比 91.86%；2015 年后 IC 12.57%/IR 1.59）。反直觉发现：盲目加入第 3 个基模型（Stacking7）或拉长验证集至 3–4 个月反而劣化绩效。【审计警示】2 个月验证集导致短窗基模型 LR_6m 预测 T+1 时存在 2 个月信息滞后空窗，且回测未计交易成本、未做市值中性化。
---

# 人工智能 11：人工智能选股之 stacking 集成学习

## 1. 改良金融 Stacking 框架与“好而不同”筛选准则
传统机器学习 Stacking 采用随机 K 折交叉验证生成 out-of-fold 预测，**直接用于金融面板数据会造成严重的未来函数穿越**。本报告提出**严格时序改良 Stacking**：
1. **严格时序切分**：在每个调仓截面 $T$，将历史划分为 `[基模型训练期] -> [元模型验证期 V]`，基模型仅在训练期拟合后对验证期 $V$ 输出预测概率，元模型（Logistic Regression）在验证期 $V$ 上学习各基模型权重并预测 $T+1$ 期。
2. **双维度异质性（核心洞见）**：不仅组合**不同算法**（非线性树模型 XGBoost vs 线性广义模型 LR），更组合**不同训练窗口长度**（长窗口 72 个月稳健性 vs 短窗口 6 个月快速响应风格切换）。
3. **基模型适配度量化指标**：以主力基模型（如 `XGBoost_72m`）为锚，定义候选搭档 $m$ 的适配度得分：
   $$S_m = \frac{\text{Sharpe}_m}{\text{Corr}(p_m, p_{\text{anchor}})}$$
   - 以 `XGBoost_72m` 为基准计算候选模型适配度：**`XGBoost_6m`** 得分 `0.96 / 0.61 = 1.57`、**`LR_6m`** 得分 `0.81 / 0.53 = 1.53`，显著优于同质长窗模型（高相关、低互补）。

## 2. 核心实证结果（2011-02 至 2018-04，70 因子，行业中性对冲中证 500）
- **最优配置 `Stacking2`**：基模型 = `XGBoost_72m` + `LR_6m`，元模型验证窗 `V = 2 个月`，元模型 = `Logistic Regression`。

| 策略 / 模型（N=4/行业，对冲中证 500） | 年化超额收益 | 最大回撤 (MDD) | 信息比率 (IR) | Calmar 比率 |
|---|---:|---:|---:|---:|
| `XGBoost_72m`（单一长窗） | 未单独列 N=4 简表（回撤 `23.28%`） | `23.28%` | 未报告 | 未报告 |
| **`Stacking2`（`XGB72m + LR6m`, V=2m）** | **`29.03%`** | **`8.92%`** | **`3.70`** | **`3.25`** |
| `Stacking2`（N=2..6 区间） | `27.75% – 30.98%` | `<= 8.92%`（N=4） | 最高 **`3.84`**（N=6） | 最高 `3.25`（N=4） |
| `Stacking7`（加入第 3 基模型） | `28.15%` | `11.29%` | 低于 `Stacking2` | 低于 `Stacking2` |

- **单因子合成检验（`Stacking2` 预测概率）**：
  - **IC 表现**：全区间月均 RankIC **`10.94%`**、ICIR **`1.47`**、`IC > 0` 占比 **`91.86%`**；2015 年以后表现进一步强化至月均 IC **`12.57%`**、ICIR **`1.59`**、`IC > 0` 胜率 **`94.74%`**。
  - **分层多空**：五分组多空年化 **`33.82%`**、夏普 **`5.03`**、最大回撤仅 **`6.17%`**，Top 组相对全 A 等权年化超额 **`12.60%`**、IR **`3.58`**；十分组检验中，第 1 档与第 10 档在 2011–2018 连续 8 年间排名**从未发生一次反转易位**。
- **关键反直觉消融**：
  1. **并非基模型越多越好**：加入第 3 个基模型（`Stacking7`）后，超额收益由 `29.03%` 降至 `28.15%`，最大回撤由 `8.92%` 恶化至 `11.29%`。
  2. **验证集不宜过长**：元模型验证期 `V` 拉长至 `3–4` 个月后，最大回撤显著抬升、敏捷度下降。

## 3. 审计发现与工程缺陷
1. **短窗基模型的“验证期信息空窗”缺陷**：为了给元模型留出 2 个月严格样本外验证期，`LR_6m` 的训练样本被迫停留在 `[T-8, T-2]`，导致其在预测 $T+1$ 时**丢失了最近 2 个月的最新市场风格信息**！工程上更优的做法是在元模型学完权重后，将各基模型用含最新 2 个月的完整窗口重训一次（refit on latest window）再做加权预测，或改用滚动 Out-of-Fold 历史预测流训练元模型。
2. **零交易成本与无市值中性**：全篇组合构建未扣双边交易费用且未控市值敞口，高超额绝对值（`29%+`）不可直接对标严约束指增实盘。
3. **原报告图表笔误**：图表 6 标题误印为 `(训练数据为 6 个月)`（实为多窗口对比），文中多处将 `Calmar` 拼写为 `Calmer`。

## 4. 跨资产 / 期货迁移评估
- **商品期货 / 股指期货（`direct`）**：**“长窗非线性主模型 + 短窗线性敏捷模型”的异质窗口 Stacking**（按 `Sharpe / Corr` 选配搭档）对 CTA 多因子与多策略配置极具实战价值！尤其在商品期货风格切换剧烈（通胀趋势 vs 震荡均值回归）时，将 5–10 年长窗模型与 6–12 月短窗模型动态融合，能显著压缩换挡期回撤；工程实现时务必修复上述 2 个月空窗问题（采用滚动历史 OOF 流训练元模型 + 最新全窗基模型推理）。
