---
schema_version: '2.0'
doc_id: paper_sen_2022_hrp_minvar
title: Hierarchical Risk Parity and Minimum Variance Portfolio Design on NIFTY 50 Stocks
source_type: academic_paper
institution: Praxis_Business_School
institution_type: academic
source_channel: CTA-Quant-Papers
series: Overseas Portfolio Optimization Paper
authors:
- Jaydip Sen
- Saikat Mondal
- Abhishek Dutta
- Sidra Mehtab
report_date: '2021-10-23'
year: '2021'
publish_date: '2021-10-23'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- futures_commodity
- multi_asset
migration_matrix:
  cn_equity: direct
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: portfolio_risk
strategy_tracks:
- allweather_risk_parity
- index_enhancement
- cs_multifactor
economic_l1:
- volatility_higher_moments
- ml_composite_meta
economic_l2:
- realized_vol_idiosyncratic
- multi_factor_combiner
input_freq: daily
holding_horizon: long_term
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- convex_portfolio_opt
- graph_network
kb_status: tier1_verified
external_report_ids: []
source_url: local://raw_sources/github/track_a/CTA-Quant-Papers/91_HRP_Minimum_Variance_Design_Sen2022.pdf
digest_rel_path: digests/2021/Praxis_Business_School/2021-10-23_sen_hrp_vs_minvar_portfolio.md
abstract: 基于印度国家证券交易所（NSE）7 个主要行业（汽车、银行、FMCG、IT、金属、医药、地产）各前 10 大权重股及 NIFTY 50 全成分股（共 8 组股票池），使用 2016-01-01 至 2020-12-31 日收盘价对比经典临界线算法/最大夏普基准（CLA）与层次风险平价算法（HRP，采用 Ward 聚类距离与自顶向下递归二分）。在 2021-01-01 至 2021-08-26 样本外测试中，CLA 仅在样本内 5/8 组合取得更高夏普比率，而 HRP 在样本外 7/8 组合显著胜出（NIFTY 50 样本外夏普 2.2213 vs 1.7292），仅医药行业略逊于 CLA，验证了免求逆、去集中化 HRP 的样本外稳健性。
---

# Hierarchical Risk Parity and Minimum Variance Portfolio Design on NIFTY 50 Stocks

## 1. 元数据与来源说明

| 字段 | 核实值 |
|---|---|
| 原文标题 | Hierarchical Risk Parity and Minimum Variance Portfolio Design on NIFTY 50 Stocks |
| 作者 | Jaydip Sen、Saikat Mondal、Abhishek Dutta、Sidra Mehtab |
| 机构 | Dept of Data Science, Praxis Business School, Kolkata, India |
| 报告日期 | `2021-10-23`（PDF 首页未印制发表日期；`pdfinfo` CreationDate `2021-09-09`、ModDate `2021-10-23`，样本截止 `2021-08-26`；源文件命名为 `Sen2022.pdf`，系后续会议/期刊收录年份） |
| 文档来源 | `raw_sources/github/track_a/CTA-Quant-Papers/91_HRP_Minimum_Variance_Design_Sen2022.pdf`（8 页，IEEE 双栏会议格式） |
| 外部链接/DOI | 未报告（首页与尾页无 DOI/会议名标识） |
| 校验方式 | 全文 `pdftotext` 提取 + 首页（p.1）及尾页总结表（p.8）视觉核验 |

## 2. 核心逻辑、精确公式与实现口径

### 2.1 数据集与对比设计

- **股票池**：依据 NSE 2021-07-30 指数权重报告，选取 **8 组组合**：汽车（Auto）、银行（Banking，注 Bandhan Bank 因 2018-03-27 才上市被剔除）、快速消费品（FMCG）、信息技术（IT）、金属（Metal）、医药（Pharma）、房地产（Realty）各前 10 大权重股，以及 NIFTY 50 全 50 只成分股。
- **数据来源与频度**：Yahoo Finance 日频收盘价（`close`），使用简单百分比日收益率 $r_{i,t} = (P_{i,t} - P_{i,t-1})/P_{i,t-1}$；年化波动率按每年 250 个交易日缩放（$\sigma_{\text{ann}} = \sigma_{\text{daily}}\sqrt{250}$）。
- **样本切分**：静态一次性拟合，2021-01-01 建仓后不动态调仓：
  - **训练/样本内**：2016-01-01 至 2020-12-31；
  - **测试/样本外**：2021-01-01 至 2021-08-26。

### 2.2 两种组合构建算法口径

1. **CLA（文中实际实现说明）**：
   - 在 Python 中循环随机生成 10,000 组权重绘制有效前沿，并取**无风险利率假设为 1% 时的最大夏普比率组合**（`idmax`）作为文中标注的 "CLA" 最优风险组合。
   - *严谨性提示*：严格意义上，文中实现是基于蒙特卡洛抽样的最大夏普组合，并非 Markowitz 临界线算法（CLA）的精确解析迭代或纯全局最小方差组合（GMVP）。

2. **HRP（Hierarchical Risk Parity，遵循 López de Prado 2016）**：
   无需协方差矩阵求逆或正定假设，即使面对奇异或高条件数协方差矩阵亦稳定收敛。分三阶段实现：
   - **Stage 1：层次树聚类（Tree Clustering）**：使用凝聚型层次聚类 `scipy.cluster.hierarchy.linkage`，**本文明确采用 `ward` 距离**（区别于 López de Prado 原文的 `single` linkage），在高波动环境下最小化簇间方差距离，输出树状图与聚类合并矩阵。
   - **Stage 2：准对角化（Quasi-Diagonalization）**：递归将合并矩阵中的簇节点替换为原始成分股，重排协方差矩阵 $\Sigma$ 行列，使高相关资产相邻排列、低相关资产远离主对角线（保留原有基，不做特征值旋转）。
   - **Stage 3：自顶向下递归二分（Recursive Bisection）**：将排序后资产池递归对半拆分为子集 $L, R$，子集方差按内部逆方差组合（IVP）计算：
     $$w_i^{\text{IVP}} = \frac{1/\sigma_i^2}{\sum_{j \in C} 1/\sigma_j^2}, \quad V_C = (w_C^{\text{IVP}})^\top \Sigma_{C,C} \, w_C^{\text{IVP}}$$
     拆分权重分配因子：
     $$\alpha = 1 - \frac{V_L}{V_L + V_R}, \quad w_L \leftarrow \alpha \, w_L, \quad w_R \leftarrow (1 - \alpha) \, w_R$$
     时间复杂度在基础情形为 $O(\log_2 n)$、最坏情形 $O(n)$，且为确定性精确解。

### 2.3 核验后的全部 8 组实证对比（表 I–IX）

*(注：原文存在若干排版瑕疵——摘要/正文混用 "seven / eight / nine sectors"；Section IV 首段误留其他论文的 LSTM/Keras/Google Colab 模板句，但全篇结果仅包含 CLA 与 HRP；第 8 页 NIFTY 50 表格标题重复印为 `TABLE VII`，正文称之为 Table VIII。下表严格摘自各对应原始表格。)*

| 行业 / 股票池 | 训练 Vol (CLA) | 训练 SR (CLA) | 训练 Vol (HRP) | 训练 SR (HRP) | 测试 Vol (CLA) | 测试 SR (CLA) | 测试 Vol (HRP) | 测试 SR (HRP) | 样本外胜出 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Auto（Table I） | 0.2112 | **0.6977** | 0.2264 | 0.6210 | 0.2067 | 0.6641 | 0.2138 | **0.7468** | **HRP** |
| Banking（Table II） | 0.2418 | **0.7789** | 0.2606 | 0.5447 | 0.2497 | 0.9786 | 0.2473 | **1.0713** | **HRP** |
| FMCG（Table III） | 0.1642 | 0.9941 | 0.1694 | **1.1003** | 0.1253 | 1.4569 | 0.1272 | **2.0365** | **HRP** |
| IT（Table IV） | 0.1740 | 0.8668 | 0.1807 | **0.9466** | 0.1864 | 3.2244 | 0.1911 | **3.4354** | **HRP** |
| Metal（Table V） | 0.2432 | 0.4917 | 0.2698 | **0.8340** | 0.2592 | 2.2038 | 0.2790 | **2.9052** | **HRP** |
| Pharma（Table VI） | 0.1839 | **0.8677** | 0.1939 | 0.7937 | 0.1739 | **0.9885** | 0.1794 | 0.6058 | **CLA** |
| Realty（Table VII p.7） | 0.2493 | **1.0380** | 0.2548 | 0.9987 | 0.2670 | 1.1767 | 0.2671 | **1.3097** | **HRP** |
| NIFTY 50（Table VII/VIII p.8） | 0.1409 | **1.0552** | 0.1655 | 0.9913 | 0.1345 | 1.7292 | 0.1449 | **2.2213** | **HRP** |

**汇总结论（Table IX，p.8）**：
- **样本内（2016–2020）**：CLA 在 **5/8** 组合（Auto、Banking、Pharma、Realty、NIFTY 50）夏普更高，且所有 8 组波动率均低于 HRP；
- **样本外（2021.01–2021.08）**：HRP 在 **7/8** 组合夏普比率全面反超 CLA（仅医药行业失守），尽管样本外波动率在 7/8 组合仍略高于 CLA，但其更高的权重分散度与去样本内过拟合效应带来更优的风险调整收益。

**关键局限性**：
1. 样本外区间仅约 8 个月（单一强牛市行情），未经过完整熊市/震荡市周期检验；
2. 未报告交易成本、换手率、最大回撤、有效资产数 $N_{\text{eff}}$ 与统计显著性检验；
3. 使用 2021 年 7 月指数成分股回溯 2016 年数据，存在轻微幸存者偏差。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频（`Ashare_LFT`）
- **迁移评级**：`direct`（直接落地）。HRP+Ward 聚类对 A 股行业内选股、宽基指数（沪深 300/中证 500/中证 1000）多因子选股后的权重分配，以及行业 ETF 轮动组合构建均零门槛可用。特别在样本量相对资产数偏小（$T/N$ 不高、协方差矩阵接近奇异）时，能显著抑制均值-方差优化（MVO）的极端集中与换手抖动。建议将静态拟合升级为月度/季度滚动窗口再平衡，并对比 `ward` 与 `single`/`complete` linkage 及协方差收缩（Ledoit-Wolf）。

### 3.2 商品期货 / 股指期货 / 国债期货（`Futures`）
- **可直接用于分钟/日频 CTA**：**是（Direct）**。国内商品期货多板块（黑色/有色/能化/农产品/贵金属）天然具有强层级相关结构，与 HRP 的树聚类假设高度契合。对日频 CTA 多策略/多品种子账户资金分配，HRP-Ward 可自动将高度同涨同跌的“黑色系”归为一簇并限制其总风险预算，避免等权或单纯 IVP 重复押注同一宏观因子。
- **可用 500ms 五档快照近似替代 L3**：不适用（组合权重分配层仅需日频或低频收益序列）。
- **依赖逐笔委托无法直接复现**：无。
- **股指期货 / 国债期货**：适合多品种基差/曲线/趋势子策略的风险预算分配层。

### 3.3 高频做市/执行（`hft_maker`）
- **迁移评级**：`not_applicable`（低频组合配置算法，不适用于高频微观报价）。但在多品种做市资本金划拨层，可每周期用日内已实现协方差矩阵运行 HRP 分配各交易台风控限额与库存上限。

### 3.4 可直接落地的候选因子/信号表达式清单

1. **Ward-HRP 递归二分权重分配器**（`KB_paper_sen_2022_hrp_minvar_01_HRP_WARD_BISECT`）：接收 $T \times N$ 收益矩阵，执行 Ward 聚类 → 准对角化 → 自顶向下逆方差二分，输出非负、总和为 1 的稳健权重向量 $w^{\text{HRP}}$。
2. **有效前沿最大夏普随机抽样基准**（`KB_paper_sen_2022_hrp_minvar_02_CLA_MAX_SHARPE_BENCH`）：作为HRP样本外评估的对照基准（10,000 次蒙特卡洛权重抽样取最大 Sharpe 组合）。
