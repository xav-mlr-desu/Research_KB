---
schema_version: '2.0'
doc_id: pdf_htsc_ai23_gp_stock_v2
title: 再探基于遗传规划的选股因子挖掘（华泰人工智能系列之二十三）
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券金融工程研究
series: 华泰人工智能系列（第23篇）
authors:
- 林晓明
- 陈烨
- 李子钰
- 何康
report_date: '2019-08-07'
year: '2019'
publish_date: '2019-08-07'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- futures_index
- futures_commodity
migration_matrix:
  cn_equity: native
  futures_commodity: adapt_needed
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- dl_rl_gp_mining
- index_enhancement
economic_l1:
- ml_composite_meta
- liquidity_microstructure
- reversal_mean_reversion
- momentum_trend
economic_l2:
- gp_symbolic_alpha
- turnover_amihud_illiq
- order_flow_ofi_trade
- short_term_reversal
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- symbolic_gp_agent
- statistical_econometric
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- '3865851'
source_url: https://github.com/industry-report/huatai-finengi-report
digest_rel_path: digests/2019/华泰证券/2019-08-07_pdf_htsc_ai23_gp_stock_v2_再探基于遗传规划的选股因子挖掘.md
abstract: 华泰金工在前期《基于遗传规划的选股因子挖掘》（2019.06）基础上提出并验证三大改进方向：(1) 新增两类适应度指标——互信息（捕捉因子与收益间非线性统计依赖）与多头超额收益（取分层组合第 1 层与第 10 层年化超额较高者）；(2) 针对非线性因子给出两种单因子线性化转换法——Barra 风格三次方回归残差法（NLS）与滚动三次多项式拟合法（每隔 20 日用过去 500 日数据拟合未来 20 日映射）；(3) 引入训练集（前 80%）/验证集（后 20%）交叉验证以控制过拟合（互信息测试中验证集平均适应度在第 5 代达到峰值 0.0221 后收敛回落）。扩展输入字段至 9 个（新增 turn, free_turn）并扩展自定义算子（新增 ts_zscore, rank_sub, rank_div, sigmoid），共挖掘展示 20 个互信息非线性因子（Alpha1~Alpha20）及 4 个多头超额因子（Alpha21~Alpha24）。经行业+4 风格中性及多项式拟合后，Alpha1 多空年化收益 21.58%、夏普 3.31、第 1 层超额 4.48%（IR 1.63）；多头适应度挖掘的 Alpha23 第 1 层年化超额达 7.87%、IR 1.87、RankIC 3.97%。
---

# 再探基于遗传规划的选股因子挖掘（华泰人工智能系列之二十三）

## 1. 元数据与来源说明

- **报告标题**：再探基于遗传规划的选股因子挖掘（华泰人工智能系列之二十三）
- **作者**：林晓明、陈烨、李子钰、何康
- **机构**：华泰证券研究所（金工研究/深度研究）
- **报告日期**：2019-08-07（外部报告编号：`3865851`）
- **原始 PDF**：`【华泰金工】人工智能23：再探基于遗传规划的选股因子挖掘.pdf`（共 32 页）
- **来源仓库**：`https://github.com/industry-report/huatai-finengi-report`
- **核验方式**：全文 `pdftotext -layout` 提取 + 第 12、26 页 `page_image` 视觉核验。发现原报告多处细微编辑差异：第 26 页图表 47 中 `Alpha22` 写为 `rank_div(open, volume)` 而第 28 页正文写为 `-rank_div(open, volume)`（并文字说明“所得商的相反数”）；第 16 页正文把 `Alpha2` 的 `vwap` 笔误写为 `volume`；第 18 页正文把 `Alpha3` 的 `delay(low, 3)` 笔误写为 `delay(low, 5)`；第 29 页正文将 `Alpha23` 的 `rank(high)` 重复写为 `rank(rank(high)`。本摘要均按图表 8、图表 47 及公式主体如实标注。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 三大改进方向与精确公式

1. **新适应度指标**：
   - **互信息（Mutual Information）**：捕捉任意线性与非线性统计依赖。
     $$I(X; Y) = \sum_{y\in Y}\sum_{x\in X} p(x, y) \log\left(\frac{p(x, y)}{p(x)p(y)}\right), \qquad I(X; Y) = \int_Y \int_X p(x, y) \log\left(\frac{p(x, y)}{p(x)p(y)}\right) dx\,dy$$
   - **多头超额收益**：同时考虑正、负方向，跟踪 10 分层第 1 层与第 10 层的组合净值，取样本期期末两者年化超额收益率的较大值作为适应度。

2. **非线性因子的线性化转换方法**（除直接输入 XGBoost/NN 等机器学习模型外）：
   - **三次方回归残差法**（参考 Barra Menchero, 2010 的非线性规模因子 NLS）：
     $$X_n(NLS) = X_n(F^3) - b\,X_n(F), \qquad \text{s.t.}\ \sum_n X_n(NLS) X_n(F) = 0$$
     实务中直接用 $F^3$ 对 $F$ 过原点回归取残差，形态呈中间高、两端低，无需引入收益标签但难以刻画非对称关系。
   - **滚动三次多项式拟合法**：
     $$r_{i,t+1} = a F_{it}^3 + b F_{it}^2 + c F_{it} + d$$
     每隔 `20` 个交易日滚动回归一次，使用历史 `500` 个交易日作为回归样本，拟合参数用于转换未来 `20` 个交易日的因子值。效果优于三次方残差法，但需逐因子独立拟合、不具备跨因子通用性。

3. **交叉验证控制过拟合**（图表 4、7）：
   - 区间：`2010-01-04` 至 `2019-07-31`，剔除 ST、PT、下交易日涨停和停牌股票。前 `80%` 时间截面为训练集，后 `20%` 为验证集；观察每代新因子在验证集上的平均适应度收敛性作为早停依据。
   - 互信息测试进化统计（图表 7）：第 1~8 代验证集平均适应度分别为 `0.0135 → 0.0159 → 0.0174 → 0.0204 → 0.0221（峰值，平均长度 7.32）→ 0.0205 → 0.0201 → 0.0198`。

### 2.2 扩展特征与算子集（图表 5、6）

- **原始特征（9 个）**：在 AI21 基础上新增 `turn`（换手率）、`free_turn`（自由流通股换手率），其余为 `return1, open, close, high, low, volume, vwap`。
- **新增算子**：`ts_zscore(X, d)`（原文定义写为“平均值除以标准差”，注意与标准 `(X-mean)/std` 口径有别，复现需核查）、`rank_sub(X, Y)`（`rank(X) - rank(Y)`）、`rank_div(X, Y)`（`rank(X) / rank(Y)`）、`sigmoid(X) = [1 + exp(-X)]^{-1}`；同时将 `correlation`/`covariance` 改名为 `ts_corr`/`ts_cov`，保留基础算子并移除 `indneutralize`（改为适应度评估前统一做行业+4 风格中性化）。
- **回测口径**：月频（20 交易日）调仓，下日 `vwap` 换仓，单边费率 `0.15%`，全 A 等权基准（年化收益 `6.15%`、波动率 `27.15%`、夏普 `0.23`、最大回撤 `63.15%`），20 条轨道去路径依赖。

### 2.3 互信息适应度挖掘因子（Alpha1~Alpha20，图表 8、9）

全 20 个因子均经行业+市值+20 日收益/波动/换手率中性化；图表 9 统计的是原始分层中**最高收益层**表现（多呈“中间高、两端低”倒 U 型）：

| 因子 | 表达式（图表 8） | 互信息 | RankIC | 最高层年化超额 / IR | 最高层换手 |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Alpha1** | `-ts_cov(delay(turn, 3), volume, 7)` | `0.0197` | `-0.81%` | `4.48% / 1.62` | `157.36%` |
| **Alpha2** | `-ts_cov(delay(volume, 5), vwap, 4)` | `0.0198` | `-0.57%` | `3.79% / 1.55` | `158.07%` |
| **Alpha3** | `-ts_cov(ts_cov(delay(low, 3), turn, 7), turn, 7)` | `0.0193` | `0.91%` | `2.68% / 1.21` | `163.12%` |
| **Alpha4** | `-ts_cov(ts_cov(sub(vwap, close), high, 5), turn, 7)` | `0.0243` | `-0.92%` | `2.09% / 0.53` | `155.37%` |
| **Alpha5** | `-mul(ts_sum(vwap, 5), ts_cov(volume, vwap, 3))` | `0.0222` | `4.03%` | `4.19% / 1.37` | `155.88%` |
| **Alpha6** | `-ts_cov(ts_max(turn, 7), free_turn, 9)` | `0.0168` | `4.03%` | `3.35% / 1.85` | `159.21%` |
| Alpha7~20 | 摘要收录见原图表 8（如 `Alpha11: -ts_cov(mul(close, return1), turn, 7)` RankIC `3.32%`、`Alpha13` MI 最高 `0.0392`、`Alpha19` MI `0.0279` / RankIC `2.85%`） | `0.0222~0.0392` | `0.46%~3.32%` | `1.07%~3.25%` | `102.47%~163.23%` |

**Alpha1~Alpha6 两种非线性线性化转换对比（图表 15~16、21~22、27~28、33~34、39~40、45~46）**：

| 因子 | 三次方残差法：多空年化 / 夏普 / 回撤 | 多项式拟合法：第 1 层超额 / IR | 多项式拟合法：多空年化 / 夏普 / 回撤 |
| :--- | :---: | :---: | :---: |
| **Alpha1** | `14.68% / 3.32 / 5.50%` | `4.48% / 1.63`（第 1~10 层严格单调） | `21.58% / 3.31 / 9.15%` |
| **Alpha2** | `17.47% / 3.41 / 5.66%` | `3.78% / 1.52`（严格单调） | `20.50% / 3.29 / 5.99%` |
| **Alpha3** | `13.68% / 1.77 / 11.19%` | `1.19% / 0.34`（严格单调） | `11.80% / 1.46 / 12.05%` |
| **Alpha4** | `6.90% / 0.93 / 16.90%` | `1.07% / 0.27` | `9.01% / 0.92 / 25.46%` |
| **Alpha6** | `10.64% / 1.88 / 8.46%` | `1.68% / 0.68` | `8.98% / 1.60 / 8.14%` |

*(注：Alpha5 完整数据见原报告图表 39~40，本文未读取该页表格字节，故不补录具体数字。)*

### 2.4 多头超额收益适应度挖掘因子（Alpha21~Alpha24，图表 47、48、51、54、57、60）

| 因子 | 表达式（图表 47） | 第 1 层年化超额 / IR / 胜率 | RankIC | 多空年化 / 夏普 / 回撤 | 与成交量相关系数 |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Alpha21** | `-sigmoid(rank(ts_cov(turn, close, 10)))` | `3.25% / 0.77 / 65.22%` | `4.06%` | `10.82% / 3.69 / 3.23%` | `-0.06` |
| **Alpha22** | `rank_div(open, volume)`（正文第 28 页加负号 `-rank_div(open, volume)`） | `7.57% / 1.11 / 61.74%` | `2.61%` | `10.38% / 1.16 / 22.96%` | `-0.20` |
| **Alpha23** | `-sigmoid(rank_div(mul(volume, high), rank(high)))` | `7.87% / 1.87 / 73.91%` | `3.97%` | `9.74% / 1.32 / 20.71%` | `-0.41` |
| **Alpha24** | `sigmoid(ts_prod(rank_div(vwap, free_turn), 3))` | `5.23% / 1.51 / 64.35%` | `2.63%` | `8.23% / 1.30 / 15.90%` | `-0.21` |

- 注意相关性矩阵（图表 48）：`Alpha22/23/24` 相互相关性高达 `0.58~0.60`，且与成交量因子负相关（`-0.20` 至 `-0.41`），实质均捕获“低成交量/低换手+相对高价”或“量价背离”的多头弹性；唯 `Alpha21` 与其余三者及成交量、市值均几乎零相关（`-0.06` 至 `0.14`），独立性极佳。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：**原生可直接落地 (`native`)**。互信息适应度挖掘出的 `Alpha1`/`Alpha2` 经 500 日滚动三次多项式线性化后，呈现几乎完美的 10 层单调性与 3.3 左右多空夏普；若实盘采用 XGBoost/LightGBM/AlphaNet 等非线性合成器，可直接输入原始因子免去滚动拟合开销。`Alpha21`（与成交量/市值零相关，多空夏普 `3.69`）与 `Alpha23`（第 1 层超额 `7.87%`、月胜率 `73.91%`）适合纳入多头增强因子池，但需注意 `Alpha22/23/24` 存在一定低流动性暴露，实盘组合优化需配合流动性约束与换手惩罚。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：**方法论框架**（互信息适应度 + 时间序列早停验证 + 多项式映射）可完全迁移至期货信号挖掘。具体表达式中 `Alpha1`、`Alpha2`、`Alpha21` 等含 `turn`/`free_turn` 的公式在期货市场需替换为成交量/持仓量比 `volume / open_interest`（换手代理指标）；将截面 `rank` 替换为时序分位数 `ts_rank` 后即可应用于商品/股指期货日频或分钟 bar。
  - **可用 500ms 五档快照近似替代 L3**：本报告全部基于日频 OHLCV + 换手率，不涉及 L3 逐笔数据。
  - **依赖逐笔委托无法直接复现**：无。
- **高频做市/执行 (`hft_maker`)**：报告核心价值在于**非线性特征评估方法论**——在高频执行预测中，许多盘口特征（如挂单量与成交率、量价滞后协方差）对未来 1~10 秒收益常呈 U 型/倒 U 型非单调关系，传统 IC 会直接漏检。用**互信息（MI）做特征筛选 + 滚动验证早停**可直接迁移至高频 L2 特征工程。
- **可直接落地的候选因子/信号表达式清单**：
  1. `-ts_cov(delay(turn, 3), volume, 7)`（AI23 Alpha1，非线性倒 U 型；配滚动 500d 三次多项式映射后方向 `+1`，多空夏普 `3.31`）
  2. `-ts_cov(delay(volume, 5), vwap, 4)`（AI23 Alpha2，非线性倒 U 型；配滚动三次多项式映射后方向 `+1`，多空夏普 `3.29`）
  3. `-sigmoid(rank(ts_cov(turn, close, 10)))`（AI23 Alpha21，方向 `+1`，与量/市值零相关，多空夏普 `3.69`）
  4. `-rank_div(open, volume)`（AI23 Alpha22，正文符号版，方向 `+1`，第 1 层超额 `7.57%`）
  5. `-sigmoid(rank_div(mul(volume, high), rank(high)))`（AI23 Alpha23，方向 `+1`，第 1 层超额 `7.87%`、IR `1.87`）
