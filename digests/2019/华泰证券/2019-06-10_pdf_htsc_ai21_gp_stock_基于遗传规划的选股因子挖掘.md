---
schema_version: '2.0'
doc_id: pdf_htsc_ai21_gp_stock
title: 基于遗传规划的选股因子挖掘（华泰人工智能系列之二十一）
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券金融工程研究
series: 华泰人工智能系列（第21篇）
authors:
- 林晓明
- 陈烨
- 李子钰
- 何康
report_date: '2019-06-10'
year: '2019'
publish_date: '2019-06-10'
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
- volatility_higher_moments
- reversal_mean_reversion
economic_l2:
- gp_symbolic_alpha
- order_flow_ofi_trade
- range_amplitude
- realized_vol_idiosyncratic
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- symbolic_gp_agent
- cross_sectional_sorting
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- '3779864'
source_url: https://github.com/industry-report/huatai-finengi-report
digest_rel_path: digests/2019/华泰证券/2019-06-10_pdf_htsc_ai21_gp_stock_基于遗传规划的选股因子挖掘.md
abstract: 华泰金工在开源遗传规划框架 gplearn 上进行四项深度定制：(1) 扩充含时序/截面算子在内的 17 个自定义函数与 8 个基础函数；(2) 将单因子截面预处理（5×MAD 去极值、行业+市值+20日收益/换手/波动中性化、标准化）与 RankIC 计算嵌入适应度评估；(3) 支持 Python 并行加速矩阵计算。在全 A 股（2010-01-04 至 2019-05-31）仅输入 7 个原始日频量价字段（OPEN/CLOSE/HIGH/LOW/VOLUME/VWAP/RETURNS），以未来 20 个交易日收益率为预测目标（population_size=1000, generations=3, 耗时约 14 小时），挖掘出 6 个可解释且低相关的增量因子 Alpha1~Alpha6。经行业与 4 个常见风格中性化后，Alpha1（correlation(div(vwap, high), high, 10)）RankIC 均值 3.83%、IC_IR 0.94、IC>0 占比 84.55%、多空夏普 4.04；Alpha2（ts_sum(rank(correlation(high, low, 20)), 20)）RankIC 均值 3.95%、IC_IR 0.78、多空夏普 2.92；除 Alpha4 与 Alpha5 相关性 0.81 外，其余因子两两相关系数均值均不超过 0.17。
---

# 基于遗传规划的选股因子挖掘（华泰人工智能系列之二十一）

## 1. 元数据与来源说明

- **报告标题**：基于遗传规划的选股因子挖掘（华泰人工智能系列之二十一）
- **作者**：林晓明、陈烨、李子钰、何康
- **机构**：华泰证券研究所（金工研究/深度研究）
- **报告日期**：2019-06-10（外部报告编号：`3779864`）
- **原始 PDF**：`【华泰金工】人工智能21：基于遗传规划的选股因子挖掘.pdf`（共 25 页）
- **来源仓库**：`https://github.com/industry-report/huatai-finengi-report`
- **核验方式**：全文 `pdftotext -layout` 提取 + 第 11 页 `page_image` 视觉核验。发现原报告图表 12 及第 20 页中 `Alpha6` 括号笔误写作 `ts_sum(div(add(high,low)), close), 5)`（多出一个右括号），正确语义应为 `ts_sum(div(add(high, low), close), 5)`；第 16 页正文两处误拼 `Alpah2`，本摘要均已注明并按原图口径记录。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 `gplearn` 源码级定制与参数设置（图表 7、8、10）

- **核心范式**：“先有公式、后有逻辑”（归纳法），将公式表示为二叉树（S-expression），通过交叉（crossover）、子树变异（subtree mutation）、点变异（point mutation）和 Hoist 变异进行进化。
- **四项定制改进**：
  1. 详述并配置 `gplearn` 核心超参数；
  2. 扩充函数集：在 8 个基础函数（`add`, `sub`, `mul`, `div`, `abs`, `sqrt`, `log`, `inv`；其中 `sqrt(X)` 取 `abs(X)` 开方，`log(X)` 取 `abs(X)` 对数）之外，新增 17 个自定义算子：`rank`, `delay(X,d)`, `correlation(X,Y,d)`, `covariance(X,Y,d)`, `scale(X,a)`, `delta(X,d)`, `signedpower(X,a)`, `decay_linear(X,d)`, `indneutralize(X,indclass)`, `ts_min`, `ts_max`, `ts_argmin`, `ts_argmax`, `ts_rank`, `ts_sum`, `ts_product`, `ts_stddev`；
  3. 嵌入单因子截面预处理与测试框架：支持在适应度计算时对候选因子做中性化；
  4. 引入 Python 并行运算加速矩阵计算（双路 E5-2650 处理器，1000 个公式进化 3 代耗时约 14 小时）。
- **原始输入特征（图表 9，仅 7 个日频原始量价字段）**：`RETURNS`（后复权收盘价日收益）、`OPEN`、`CLOSE`、`HIGH`、`LOW`、`VOLUME`、`VWAP`。
- **核心参数（图表 10）**：`generations = 3`，`population_size = 1000`，`init_depth = (1, 4)`，`tournament_size = 20`，`metric = 自定义 RankIC`，`p_crossover = 0.4`，`p_subtree_mutation = 0.01`，`p_hoist_mutation = 0`，`p_point_mutation = 0.01`，`p_point_replace = 0.4`。

### 2.2 数据预处理、适应度与单因子测试口径

- **股票池与回测区间**：全 A 股（剔除 ST、PT 及下一交易日停牌股票），`2010-01-04` 至 `2019-05-31`。
- **预测目标**：个股未来 `20` 个交易日收益率。
- **适应度计算流程**（第 10 页）：每个截面日 $t$ 得到因子向量 $F_t$ 后依次执行：
  1. **中位数去极值**：设 $F_M = \text{median}(F_t)$，$F_{M1} = \text{median}(|F_t - F_M|)$，将 $F_t$ 截断在 $[F_M - 5 F_{M1},\ F_M + 5 F_{M1}]$；
  2. **中性化**：对中信一级行业哑变量、对数市值、过去 20 日收益率、过去 20 日平均换手率、过去 20 日波动率回归取残差；
  3. **标准化**：减均值除标准差，计算与未来 20 日收益的 **Spearman RankIC**，取全样本均值作为适应度。
  - 注：第 12 页“回归法”单因子测试中另述去极值为 $D_M \pm 5 D_{MAD}$，权重采用流通市值平方根 WLS 回归：
    $$r^{T+1} = X^T a^T + \sum_j Indus_j^T b_j^T + \ln\_mkt^T b^T + \varepsilon^T$$
- **分层回测口径**：10 层等权、20 交易日调仓、下交易日按当日 `vwap` 换仓、单边交易费用 `0.15%`，采用 20 条不同起始日轨道消除路径依赖效应。
- **进化过程统计（图表 11）**：第 1 代平均长度 `7.86` / 平均适应度 `0.81%`；第 2 代 `4.57` / `1.86%`；第 3 代 `5.35` / `2.43%`。

### 2.3 挖掘出的 6 个选股因子与实证指标（图表 12、13、14–29、33、34）

| 因子 | 原报告表达式 | 适应度（中性后 RankIC） | 中性后 IC_IR | 中性后 IC>0 占比 | 中性后因子收益均值 | `|t|` 均值 | 多空年化收益 / 夏普 / 回撤 | 半衰期（交易日，未中性） |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Alpha1** | `correlation(div(vwap, high), high, 10)` | `3.83%` | `0.94` | `84.55%` | `0.31%` | `1.94` | `11.11% / 4.04 / 2.21%` | `9` |
| **Alpha2** | `ts_sum(rank(correlation(high, low, 20)), 20)` | `3.95%` | `0.78` | `77.89%` | `0.36%` | `2.31` | `12.81% / 2.92 / 4.16%` | `15` |
| **Alpha3** | `-ts_stddev(volume, 5)` | `3.67%` | `0.36` | `62.97%` | `0.46%` | `4.41` | `11.89% / 1.49 / 15.77%` | `35` |
| **Alpha4** | `-mul(rank(covariance(high, volume, 10)), rank(ts_stddev(high, 10)))` | `3.41%` | `0.59` | `73.48%` | `0.34%` | `2.26` | `10.18% / 2.94 / 4.23%` | `19` |
| **Alpha5** | `-mul(ts_sum(rank(covariance(high, volume, 5)), 5), rank(ts_stddev(high, 5)))` | `2.94%` | `0.48` | `70.61%` | `0.33%` | `2.46` | `8.82% / 2.40 / 4.92%` | `21` |
| **Alpha6** | `ts_sum(div(add(high,low)), close), 5)`（应为 `ts_sum(div(add(high, low), close), 5)`） | `2.45%` | `0.46` | `68.09%` | `0.34%` | `2.44` | `15.46% / 4.48 / 2.51%` | `5` |

- **未中性化对照（图表 13）**：Alpha1~Alpha6 未中性化 RankIC 均值分别为 `5.04%`、`2.39%`、`9.07%`、`9.17%`、`9.25%`、`3.05%`；仅做行业+市值中性后 RankIC 分别为 `4.88%`、`1.99%`、`6.36%`、`8.41%`、`8.30%`、`3.81%`。
- **对照因子半衰期（图表 33，未中性）**：负对数总市值 `198` 日、负 20 日收益率 `14` 日、负 20 日换手率 `45` 日、负 20 日波动率 `70` 日。可见 GP 挖掘的量价因子普遍衰减较快（Alpha1~6 仅 `5~35` 日）。
- **相关性矩阵（图表 34）**：`Alpha4` 与 `Alpha5` 相关性为 `0.81`（逻辑同源，仅窗口与平滑差异），其余任意两因子间相关系数均值介于 `-0.04` 至 `0.17`，增量信息特征显著。
- **非线性分层现象**：Alpha1 第 1 层年化超额 `-1.32%` 逊于第 2 层 `+1.27%`（第 2~10 层单调递减）；Alpha3 呈典型“中间好、两头差”（第 5 层 `+2.90%`，第 1 层 `-3.05%`，第 10 层 `-13.58%`）；Alpha4、Alpha5 第 4 层最佳，第 1 层与后几层偏弱。

> 注：原报告为单数据集（无样本外验证集切分），该局限在后续《人工智能23：再探基于遗传规划的选股因子挖掘》中通过引入训练集/验证集交叉验证加以改进。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：**原生可直接落地 (`native`)**。6 个因子仅依赖日频 OHLCV + VWAP，无额外财务/L2 数据依赖。`Alpha1`（IC_IR `0.94`，半衰期 9 日）和 `Alpha2`（IC_IR `0.78`，半衰期 15 日）最适合周频/双周频调仓增强；`Alpha3` 呈倒 U 型非线性，不宜直接线性加权，更适合输入树模型/神经网络或经分段/多项式映射后使用；`Alpha6` 半衰期仅 5 日且第 1 层偏弱，更适合作为短周期空头剔除信号。月均双边换手较高（约 `146%~165%`），实盘需配合换手率惩罚项与组合优化控制冲击成本。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：`Alpha1`（`corr(vwap/high, high, 10)`）、`Alpha2`（时序版可改写为 `ts_sum(ts_rank(corr(high, low, 20), 60), 20)`）、`Alpha3`（成交量波动率）、`Alpha4`/`Alpha5`（量价协方差×高价波动率，去除截面 `rank` 后用时序分位数 `ts_rank` 替代）以及 `Alpha6`（`(high+low)/close` 日内偏度代理）均只依赖 K 线 OHLCV 与结算/VWAP 均价，可直接用于股指/商品日频或分钟频 bar 构造特征。但商品期货横截面品种少（仅 30~50 个活跃品种），截面 `rank` 噪声大且未区分多空趋势状态，需改用时序归一化与多品种中性验证。
  - **可用 500ms 五档快照近似替代 L3**：本报告全部为日频 K 线公式，**不涉及 L3 逐笔数据**；若向高频拓展，可在 500ms 快照合成的 1s/5s/1m bar 上用 `(amount/volume)` 近似 `vwap` 并复算相同算子结构。
  - **依赖逐笔委托无法直接复现**：无。
- **高频做市/执行 (`hft_maker`)**：**不直接用于微秒/毫秒级挂撤单报价**，但 `corr(vwap/high, high, N)`（衡量价格冲高时均价跟进效率）与 `-cov(high, volume, N) * std(high, N)`（衡量放量冲高后的衰竭风险）可映射为日内分钟级趋势衰竭/库存偏斜状态变量：当价格创新高但 `vwap/high` 下降或放量滞涨出现时，做市商可提前收紧多头库存上限或拉宽卖侧报价防逆向选择。
- **可直接落地的候选因子/信号表达式清单**：
  1. `correlation(div(vwap, high), high, 10)`（Alpha1，方向 `+1`，半衰期 9d，周/双周频）
  2. `ts_sum(rank(correlation(high, low, 20)), 20)`（Alpha2，方向 `+1`，半衰期 15d）
  3. `-ts_stddev(volume, 5)`（Alpha3，非线性倒 U 型，方向 `0` 或按绝对值低拥挤过滤）
  4. `-mul(rank(covariance(high, volume, 10)), rank(ts_stddev(high, 10)))`（Alpha4，方向 `+1`，与 Alpha5 同源二选一）
  5. `ts_sum(div(add(high, low), close), 5)`（Alpha6，修正原 PDF 括号笔误，方向 `+1`，半衰期 5d，偏向空头端排雷）
