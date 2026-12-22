---
schema_version: '2.0'
doc_id: gh_qp_zszq_gold_stock_beta_2022
title: 金股数据库及金股组合增强策略（一）（含 QuantsPlaybook 复现代码审计）
source_type: broker_pdf
institution: 浙商证券
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: 金股数据库及金股组合增强策略
authors:
- 邱冠华
report_date: '2022-08-20'
year: '2022'
publish_date: '2022-08-20'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
migration_matrix:
  cn_equity: native
  futures_commodity: not_applicable
  futures_index: not_applicable
  futures_treasury: not_applicable
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: event_driven
strategy_tracks:
- broker_gold_stocks
- earnings_pead_analyst
economic_l1:
- expectations_events
economic_l2:
- survey_goldstock_attention
- analyst_revision_target
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- analyst_consensus
- price_daily_ohlcv
reproducibility: needs_alt_or_external_data
methodology:
- statistical_econometric
- cross_sectional_sorting
- event_study
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2022/浙商证券/2022-08-20_zszq_gold_stock_beta_enh.md
abstract: 浙商证券自 2020 年 1 月起搭建涵盖 37 字段、1,267 位分析师、12,928 条月度金股推荐记录的金股数据库，利用贝叶斯共轭先验 Beta(1,1) 对每位分析师历史金股“正收益成功率”与“跑赢所属申万一级行业超额概率”建模，输出 Beta 后验期望作为分析师动态胜率打分，并按单股全部推荐分析师后验概率均值做 5 分组选股。在 2020-01 至 2022-08 样本内，统计期成功率 Top 组（0.8–1.0 分位）录得年化收益 52.10%、夏普 1.72、最大回撤 -17.24%、Calmar 3.02；近 1 年滚动成功率 Top 组年化 51.76%、夏普 1.69。但文本勘误发现表 3 数学错算（Beta(5,3) 期望误写为 0.38 而非 0.625）及表 7 标题复制错误；QuantsPlaybook 逐行代码审计更揭露 5 项致命缺陷，含当月收益滚入后验概率的致命当月前视泄漏、行业基准误读个股收盘价矩阵等。
---

# 金股数据库及金股组合增强策略（一）（含 QuantsPlaybook 复现代码审计）

## 1. 元数据与来源说明

- **报告标题**：金股数据库及金股组合增强策略（一）
- **作者与机构**：邱冠华（S1230520010003），浙商证券研究所（金融工程深度）
- **发布日期**：`2022-08-20`
- **来源仓库**：`hugo2046/QuantsPlaybook`
- **本地路径**：
  - PDF：`raw_sources/github/track_b/QuantsPlaybook/B-因子构建类/金股增强策略/20220822_浙商证券_投资策略_金融工程深度：金股数据库及金股组合增强策略（一）.pdf`（12 页）
  - 代码：`金股增强策略.ipynb` 与 `scr/core.py` 等复现脚本
- **核验口径**：通读全部 12 页 PDF 文本并逐行审计 `scr/core.py` 及 Notebook 实跑输出。

---

## 2. 核心逻辑、数学建模与PDF实证结果

### 2.1 数据库结构与贝叶斯 Beta 共轭先验建模

- **数据覆盖**：`2020-01` 至 `2022-08`，37 个字段，收录 **1,267 位分析师**、**12,928 条**公开券商月度金股推荐记录。
- **二值成功判定口径**：
  1. **绝对收益成功率**：某金股推荐当月收盘涨跌幅 $r_{i,t} > 0$ 记成功（$k=1$），否则记失败；
  2. **行业超额概率**：某金股当月收益跑赢其所属申万一级行业月度涨幅 $r_{i,t} > r_{\text{ind}(i),t}$ 记成功，否则记失败。
- **Beta-二项共轭更新**：
  - 设定无信息均匀先验 $p_a \sim \operatorname{Beta}(\alpha_0=1, \beta_0=1)$；
  - 对分析师 $a$ 在考察窗口 $W \in \{\text{全统计期}, \text{近 1 年}, \text{近 3 月}\}$ 内累计推荐成功次数 $S_{a,t}$ 与失败次数 $F_{a,t}$，后验分布为：
    $$p_{a,t} \mid \mathcal{D}_{t} \sim \operatorname{Beta}(\alpha_{a,t}, \beta_{a,t}), \qquad \alpha_{a,t} = 1 + S_{a,t}, \quad \beta_{a,t} = 1 + F_{a,t}$$
  - **后验期望得分（拉普拉斯平滑胜率）**：
    $$\hat{p}_{a,t} = \mathbb{E}[p_{a,t}] = \frac{\alpha_{a,t}}{\alpha_{a,t} + \beta_{a,t}} = \frac{1 + S_{a,t}}{2 + S_{a,t} + F_{a,t}}$$
  - 对当月被多位分析师 $a \in \mathcal{A}_{i,t}$ 共同推荐的金股 $i$，取推荐分析师后验得分均值作为股票得分：$\text{Score}_{i,t} = \frac{1}{|\mathcal{A}_{i,t}|} \sum_{a \in \mathcal{A}_{i,t}} \hat{p}_{a,t}$。按横截面 5 等分（0–0.2 至 0.8–1.0 分位），月末等权调仓持有 Top 组（0.8–1.0）。

### 2.2 研报核心实证绩效（2020-01 至 2022-08）

| 策略口径（Top 0.8–1.0 分位等权组） | 年化收益率 | 夏普比率 | 最大回撤 | 卡玛比率 (Calmar) | 5 组单调性备注 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| 统计期成功率（全样本扩展窗） | `52.10%` | `1.72` | `-17.24%` | `3.02` | 5 组月均收益严格单调：`1.08% / 2.53% / 2.82% / 3.37% / 4.13%`（累计净值 `1.29 → 2.95`） |
| 统计期超额概率（跑赢申万一级行业） | `41.86%` | `1.43` | `未报告` | `未报告` | 单调性弱于绝对成功率口径 |
| 近 1 年滚动成功率 | `51.76%` | `1.69` | `-18.92%` | `2.74` | 与全样本几乎持平且自适应能力更强 |
| 近 1 年滚动超额概率 | `46.80%` | `1.62` | `-16.99%` | `2.75` | 相对统计期超额口径明显改善 |

- **样本短板警示**：回测期仅 32 个月（`2020-01 ~ 2022-08`），恰好覆盖 2020–2021 成长牛市与 2022 景气赛道结构市，未经历 2023–2024 金股拥挤抱团瓦解与微盘流动性冲击；未披露交易滑点与金股实际发布日滞后成本。

### 2.3 PDF 内部勘误与 QuantsPlaybook 代码逐行审计（5 项致命缺陷）

**PDF 内部文本/数值错漏**：
1. **表 3 期望值错算**：当 $\alpha=5, \beta=3$ 时，正确后验期望应为 $5/(5+3) = 0.625$，原文表 3 首行却错印为 `0.38`（实为 $3/8 = 0.375$ 的倒置值）；
2. **表 7 标题复制错误**：正文讨论近 1 年指标，表 7 标题仍错误沿用“统计期内”。

**QuantsPlaybook `scr/core.py` 逐行审计（5 项致命缺陷）**：
1. **致命当月前视泄漏（In-Month Lookahead Bias）**：`get_author_proba` 滚动计算 `beta_window` 时直接包含当前 `monthEnd` 本月的涨跌成败（**缺失 `.shift(1)`**），而下游 `get_stock_group_returns` 随即评估同一 `monthEnd` 对应的 `next_returns`，导致用本月已实现结果挑选本月金股！
2. **行业基准变量张冠李戴（Copy-Paste Bug）**：代码先查询并缓存了 `self.industry_price`，但在构造 `month_industry_pct` 时却错误地透视了 `self.stocK_price`（个股收盘价矩阵），导致超额收益口径完全失真（`self.industry_price` 全程闲置）！
3. **跨股票零值稀释后验期望**：代码按 `['author', 'code']` 透视后直接跨全股票列求均值，将分析师在该窗口内根本未推荐的股票以 `0` 计入分母，严重压低高频覆盖型分析师得分。
4. **静态期末行业归属前视**：查询申万一级行业时直接传入回测结束日 `self.end_dt`，而非当期调仓日 `tradeDate`。
5. **发布时滞与整月收益错配**：Notebook Cell 3 明确统计券商金股平均发布日为月初第 **`3.53` 个交易日**，但回测直接按上月末 `MonthEnd` 收盘价建仓吃满整月收益，虚增了前 3–4 个交易日（含发布日高开跳空）的不可交易 Alpha。

---

## 3. 工程化改造与跨资产迁移评估

- **A 股股票 (`cn_equity`: `native`)**：
  - **可落地的修正版特征**：(1) 严格对分析师历史成功/失败次数执行 `shift(1)`，且按实际可获知日（如每月第 2–4 个交易日收盘或发布日次日 VWAP）建仓；(2) 用行业中性超额收益或市值-行业双中性残差替代绝对收益 `r > 0`，防止牛市全面膨胀所有分析师胜率；(3) 引入后验方差惩罚或下置信界（Lower Confidence Bound / Thompson Sampling，如 $\hat{p}_{a,t} - \lambda \sigma_{a,t}$），避免仅推荐 1 次且碰巧成功的新人分析师与长期老牌分析师混淆；(4) 建议作为多因子选股的增量事件因子或指数增强组合加权约束，而非纯 30 只高波动金股单策略。
- **期货 / 期权 (`not_applicable`)**：依赖卖方权益月度金股推荐文本池，无期货/期权直接映射。
- **ETF / 可转债 (`adapt_needed`)**：可将 top 分位金股按所属行业汇总计算“高质量分析师行业共识度”用于行业 ETF 轮动，或映射正股金股共振信号至对应可转债。
