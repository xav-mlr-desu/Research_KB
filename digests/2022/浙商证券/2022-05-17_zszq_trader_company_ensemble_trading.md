---
schema_version: '2.0'
doc_id: gh_qp_zszq_trader_company
title: “Trader-Company”集成算法交易策略——一种自适应寻找市场 Alpha 的方法
source_type: broker_pdf
institution: 浙商证券
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: 算法研究
authors:
- 邱冠华
report_date: '2022-05-17'
year: '2022'
publish_date: '2022-05-17'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: true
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
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: ai_ml_infrastructure
strategy_tracks:
- dl_rl_gp_mining
- cs_multifactor
- index_enhancement
economic_l1:
- ml_composite_meta
- momentum_trend
economic_l2:
- gp_symbolic_alpha
- multi_factor_combiner
- lead_lag_spillover
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- symbolic_gp_agent
- time_series_signal
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/Hugo2046/QuantsPlaybook/tree/master/C-%E6%8B%A9%E6%97%B6%E7%B1%BB/Trader-Company%E9%9B%86%E6%88%90%E7%AE%97%E6%B3%95%E4%BA%A4%E6%98%93%E7%AD%96%E7%95%A5
digest_rel_path: digests/2022/浙商证券/2022-05-17_zszq_trader_company_ensemble_trading.md
abstract: 浙商证券基于 Ito et al. (2020, arXiv:2012.10215 / AAMAS 2021) 构建“交易员-投资公司”集成算法交易策略：每位交易员持有至多 M=10 条由二元算子与激活函数构成的滞后收益符号表达式，投资公司维护 N=100 位交易员并以过去 W=100 日方向性累积收益评估排名，对后 50% 执行最小二乘“教育”、淘汰并用好交易员参数拟合高斯混合分布（GMM）再生，汇总前 50% 交易员预测方向。A 股沪深 300 成分股（2005-01-04 至 2022-04-15）采用 5 日滚动收益预测与日度 20% 分批持仓、扣双边 0.15% 手续费后，等权月均对数收益 2.40%、月波动率 5.29%、夏普 1.41、最大回撤 27.65%，按沪深 300 权重月均 2.23%、夏普 1.34、最大回撤 21.52%。代码审计发现 QuantsPlaybook 复现存在多进程丢失状态演化、GMM 默认 n_components=1 退化为单峰、set_params 未更新 int_params、股票下标 0 被裁掉等多处严重 bug。
---

# “Trader-Company”集成算法交易策略——一种自适应寻找市场 Alpha 的方法

## 1. 元数据与来源说明

| 字段 | 内容 |
| --- | --- |
| 报告标题 | “Trader-Company”集成算法交易策略——一种自适应寻找市场 Alpha 的方法 |
| 机构 / 系列 | 浙商证券研究所 / 金融工程研究 · 算法研究 |
| 署名作者 | 邱冠华（执业证书编号：S1230520010003） |
| 报告日期 | 文件名标注 `2022-05-17`；**核验勘误：PDF 首页右上角误印为 `报告日期：2020 年 05 月 16 日`**，但表 1 数据截至 `20220415` 且参考文献 [1] 为 `arXiv:2012.10215`（2020-12-18 发布），故首页年份 `2020` 明显为模板笔误，实际应为 `2022-05` |
| 库内重叠核验 | `kb.sqlite` 中存在 `rpt_4925529`（浙商证券 `2022-07-19`《Trader-Company 算法与 Selectivity 因子选基应用》），**系后续不同的基金选择应用报告**，故本篇 `external_report_ids: []`（严禁错误挂载） |
| 原始英文文献 | Ito K., Minami K., Imajo K., Nakagawa K., *Trader-Company Method: A Metaheuristic for Interpretable Stock Price Prediction*, `arXiv:2012.10215v1` (2020-12-18) / AAMAS 2021, 9 pages |
| 核验源文件路径 | `track_b/QuantsPlaybook/C-择时类/Trader-Company集成算法交易策略/参考/20220517_浙商证券_金融工程_一种自适应寻找市场alpha的方法：“trader-company”集成算法交易策略.pdf`（13 页） |
| 同目录代码审计 | `Trader_Company.ipynb`、`scr/TC.py`、`scr/activation_funcs.py`、`scr/binary_operators.py`、`scr/utils.py`、`version_0.0.1/`、`Data/data.csv` |

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 数学框架与交易员-公司机制

#### (1) 交易员（Trader）符号化预测器（PDF Eq. 1 / 英文论文 Eq. 5）
针对资产池中第 $i$ 只股票在 $t+1$ 期收益，每位交易员由最多 $M$ 条简单二元滞后收益表达式线性加权而成：

$$\hat{r}_i[t+1] = f_{\Theta}(r_{1:S}[0:t]) = \sum_{j=1}^{M} w_j \, A_j\!\Big(O_j\!\big(r_{P_j}[t-D_j],\; r_{Q_j}[t-F_j]\big)\Big)$$

其中：
- $M \in \{1,\dots,10\}$：表达式项数上限；
- $A_j(x)$：激活函数集合 $\{x,\; \tanh(x),\; \exp(x),\; \operatorname{sign}(x),\; \operatorname{ReLU}(x)\}$（注：英文论文正文亦提及 $\sinh$，表 2 实测为 `exp`）；
- $O_j(x,y)$：二元算子集合 $\{x+y,\; x-y,\; xy,\; x,\; y,\; \max(x,y),\; \min(x,y),\; x>y,\; x<y,\; \operatorname{Corr}(x,y)\}$；
- $P_j, Q_j$：参考股票池内股票索引（支持跨股票领先滞后溢出关系）；
- $D_j, F_j$：滞后阶数，$\in [l,\; \text{max\_lag}+l]$（报告取 `max_lag=9, l=1`，即 $1\sim 10$ 个交易日）；
- $w_j$：权重，初始化随机抽样，教育阶段由最小二乘法（OLS）更新。

#### (2) 历史业绩评估（PDF Eq. 2 / 英文论文 Eq. 6）
方向性累积收益适应度（仅取决于涨跌方向，与预测幅度无关，旨在抑制极值过拟合）：

$$C_i[t] = \sum_{u=0}^{t} \operatorname{sign}(\hat{r}_i[u+1]) \cdot r_i[u+1]$$

注：`Trader_Company.ipynb` Cell 2 的 Markdown 将其误抄为 `sign(r_hat * r)`，实际公式应为 `sign(r_hat) * r`。

#### (3) 投资公司（Company）演化与聚合流程（PDF 表 2 参数）
默认参数：`N=100` 位交易员、`M=10`、`max_lag=9`、`l=1`、`Q=50%`、`time_window=100` 个交易日。每期循环四步：
1. **评估**：按过去 `time_window=100` 日累积收益 $C_i[t]$ 排序；
2. **教育（Educate）**：对排名后 $Q=50\%$ 的交易员保留公式结构，仅用 OLS 重新拟合权重 $w_j$，重算业绩；
3. **淘汰与再生（Prune-and-Generate）**：再次排序，淘汰后 $Q=50\%$ 的交易员；提取前 $1-Q=50\%$ 优秀交易员的 $(m, A_j, O_j, P_j, Q_j, D_j, F_j)$ 参数拟合**多峰高斯混合分布（GMM）**，抽样并取整生成新交易员填补空缺；
4. **聚合（Aggregate）**：报告采用**前 50% 优秀交易员预测均值**（英文论文默认采用线性回归聚合）。

#### (4) 实盘交易改造（PDF 第 3.3 节）
- 日频预测直接交易会产生约 **30%/年** 高额换手成本，吞噬全部超额收益；
- 若降频为周频输入输出，则数据量不足以完成及时演化筛选；
- 报告最终方案：保持**日频输入输出**，将目标与特征收益率均替换为**过去 5 日滚动收益率**；每天仅用 **20% 仓位** 按最新信号开仓，**持有 5 个交易日后平仓**（滚动五份分批）。

### 2.2 报告实证结果核验

#### A 股浙商证券报告（2005-01-04 至 2022-04-15，收益曲线自 2005-06-23 起）
- **单指数直接预测（3.1 节，图 2）**：以 CSI 300 成分股预测 CSI 300 指数，仅 2008 年底前有超额，之后持续平坦（模型长期偏向看多），趋势频繁切换期表现不佳。
- **逐成分股预测等权组合（3.2 节，图 3–4）**：不计费用累计净值 $>20$、年化收益 `19%`，但日频换手手续费约 `30%/年`。
- **5 日滚动交易（3.3 节，表 3，扣双边 `0.15%` 手续费）**：

| 指标 | 沪深 300 | 策略 - 等权 | 策略 - 沪深 300 权重 |
| --- | ---: | ---: | ---: |
| 月均收益（对数） | 0.67% | **2.40%** | 2.23% |
| 月度波动率 | 8.28% | 5.29% | 5.11% |
| 夏普比率 | 0.18 | **1.41** | 1.34 |
| 最大回撤 | 70.75% | 27.65% | **21.52%** |
| 月度跑赢沪深 300 概率 | / | 52.4% | 52.4% |

#### 英文原论文基准对比（`arXiv:2012.10215`，表 3–4，100 次随机种子均值±标准差）
- **美股 S&P 500（日频，2000-05 至 2018-05 训练 / 至 2020-05 测试）**：Market `ACC 55.09% / AR -5.45% / SR -0.20`；VAR `AR 3.51% / SR 0.28`；SFM `AR 5.95% / SR 0.52`；RF `AR 4.38% / SR 0.28`；GP `AR -0.27% / SR -0.03`；**TC `ACC 55.68±1.16% / AR 10.72±0.86% / SR 1.32±0.11 / CR 1.57±0.44`**。
- **英股 LSE（小时频，77 只股票，2016-09 至 2019-09）**：Market `AR -3.34% / R/R -0.177`；RF `AR 10.45% / R/R 1.23`；**TC `AR 32.32±1.04% / R/R 2.23±0.07 / CR 3.32±0.44`**。
- **消融实验（美股）**：去除淘汰 `TC w/o prune`（SR `0.34`）、用单峰高斯 `TC unimodal`（SR `0.02`）、改用 MSE 评分 `TC MSE`（SR `0.30`）、仅一元算子 `TC unary`（SR `0.46`）均大幅恶化，验证了**多峰 GMM + 方向性收益适应度 + 教育与淘汰闭环**的必要性。
- **原论文未报告**：交易手续费、滑点、卖空借券成本与冲击成本（仅计单位多空名义收益）。浙商证券报告未报告 5 日滚动策略的换手率、年均交易次数、单笔胜率及是否允许做空的具体口径（3.3 节文本未明说多空或纯多头，仅表 3 标注跑赢基准概率）。

### 2.3 QuantsPlaybook 源码逐行审计（发现多处严重 Bug）

经逐行核查 `scr/TC.py`、`scr/activation_funcs.py`、`scr/binary_operators.py`、`scr/utils.py`、`Trader_Company.ipynb` 及 `version_0.0.1/`，发现以下严重缺陷：

1. **【严重 Bug — 多进程状态丢失】`scr/TC.py:390-417`**：`Company.fit()` 使用 `multiprocessing.Pool.imap()` 将 `self` 序列化复制给子进程执行 `educate()` 与 `prune_and_generate()`，子进程对 `self.traders` 的修改**完全不会回传主进程或跨 chunk 保留**，导致模型退化为“每个 chunk 从头演化”。
2. **【严重 Bug — GMM 退化为单峰】`scr/TC.py:165-171`**：`mixture.GaussianMixture(init_params='random_from_data')` 未指定 `n_components`，sklearn **默认为 `n_components=1`**（即单峰高斯！），与原论文强调“必须使用多峰分布”的消融结论（单峰 SR 从 `1.32` 暴跌至 `0.02`）背道而驰。`BayesianGaussianMixture` 同样未传 `n_components`。
3. **【严重 Bug — `int_params` 过期未更新】`scr/TC.py:213-216`**：`Trader.set_params()` 只更新了 `self.funcs_params`，**未同步更新 `self.int_params`**，导致被淘汰再生后的交易员若后续晋升为好交易员，`_get_trader_info()` 仍读取其**初始淘汰前的陈旧参数**。
4. **【严重 Bug — 边界裁剪越界与漏股】`scr/TC.py:121-141`**：初始化 `D, F` 取值 `[1, max_lag]`，而 `_parameter_bounds_check()` 却将 `D, F` 裁剪到 `[0, max_lag-1]`（允许 `D=0`），并将股票下标 `P, Q` 裁剪到 **`[1, stock_num-1]`，永久剔除下标 0 的股票**。
5. **【严重 Bug — 多空方向/聚合/适应度失配】**：
   - `scr/activation_funcs.py:19-20`：`sign(x)` 返回 **`{0, 1}`** 而非 `{-1, 0, 1}`；
   - `scr/TC.py:451`：`aggregate_method='LINEAR'` 分支错误返回回归权重向量 `func(prediction_matrix, y_true)` 而非预测收益率；
   - `scr/TC.py:482-484`：`gaussian_generate()` 实际只是调用 `trader.reset_params()` 做均匀随机重置，并非高斯采样；
   - `scr/TC.py:293-297`：`calc_accuracy()` 计算复合简单收益 `expm1(sum(log1p(rets)))`（遇单日 `ret <= -1` 会出 `NaN`），而非 PDF 的累加对数收益 $\sum \text{sign}(\hat r) r$；
   - `scr/binary_operators.py:55-58`：`Corr(x, y)` 返回标量（notebook 中亦未启用）。
6. **【数据与回测口径偏差】`Trader_Company.ipynb` Cell 5 & Cell 7**：
   - `Data/data.csv` 仅为 **6 个宽基指数**（`000300.SH, 000905.SH, 399006.SZ, 000906.SH, 000852.SH, 881001.WI`），并非 300 只成分股；且传入 `without_target=True, stock_num=len(codes)-1` 导致最后一列永远不会被抽样。
   - `get_backtesting()` 采用**纯多头 `{0, 1}`** 且对 `benchmark` 执行 `shift(-1)`，未复现 PDF 的 5 日滚动预测、20% 分批持仓与双边 `0.15%` 手续费。
   - `version_0.0.1/scr/` 无多进程 bug，但 `calc_accuracy()` 未按股票列求和（全市场混合标量），且 `aggregate()` 使用 `1/MSE` 反加权（与 PDF 的“前 50% 等权”不一致）。

---

## 3. 多资产迁移与落地评估

### A 股低频/中频（`Ashare_LFT`）
- **定位**：属于**跨标的领先滞后 + 符号化弱学习器集成**元启发式框架，可作为中证 300 / 中证 500 指数增强或行业 ETF 择时的独立非传统 Alpha 源。
- **落地前提**：必须先修复上述 5 处源码 bug（改回严格串行滚动状态更新、`n_components >= 3~5` 多峰 GMM、同步 `int_params`、修复 `sign` 与 `0..S-1` 索引、补齐 5 日滚动标签 + 分批执行 + 真实印花税/佣金）。此外，个股层面需处理**融券不可得约束**（纯多头或指增超配/低配实现），并限制候选池规模以控制组合搜索空间过拟合。

### 商品期货 / 股指期货 / 国债期货（`Futures`）
- **可直接用于分钟/日频 CTA**：**是（最契合）**。期货支持天然双向多空（与原论文 Eq. 2 的 `sign(r_hat) * r` 评估函数完全一致），无印花税且手续费远低于 A 股股票（适合策略较高的方向切换频率）；跨品种池（例如黑色系上下游、油脂油料、股指 IH/IF/IC/IM 或国债 T/TF/TL）天然存在领先滞后与价差关系，非常适合 `O_j(x, y)` 的 `x-y`、`x>y`、`min/max` 二元算子自动挖掘。
- **可用 500ms 五档快照近似替代 L3**：不涉及 L3 委托簿数据；若迁移至日内分钟/5 分钟频 CTA，可直接输入合约收益率矩阵。
- **依赖逐笔委托无法直接复现**：无此依赖。

### 高频做市/执行（`hft_maker`）
- **状态变量映射**：原策略每根 bar 滚动执行 `N=100` 个交易员评估与 GMM 拟合，计算延迟过高，不适合毫秒级在线重训练；但可将离线挖掘出的稳定领先滞后二元表达式（如关联期货/现货跨市场 `x - y`、`x > y` 信号）编译为轻量级特征注入 fair-value 偏移项，用于动态调整报价偏斜（skew）与库存目标。
- **延迟/撤单/库存控制**：原论文 `l=1` 对应至少 1 个决策周期的执行延迟；高频迁移时需加入换手惩罚与最小持有期，避免信号翻转导致高撤单率与队列优先级损失。

### 可直接落地的候选因子/信号表达式清单
1. `KB_gh_qp_zszq_trader_company_01_TRADER_ALPHA_EXPR`：交易员符号化二元滞后收益组合表达式（需特征工程框架实现，非单行 DSL）。
2. `KB_gh_qp_zszq_trader_company_02_DIR_CUM_RET_FITNESS`：交易员方向性累积收益适应度 $\sum \operatorname{sign}(\hat r_i[u+1]) r_i[u+1]$。
3. `KB_gh_qp_zszq_trader_company_03_COMPANY_GMM_PRUNE`：Company 教育（OLS）- 淘汰 - 多峰 GMM 再生与 Top-50% 聚合器。
4. `KB_gh_qp_zszq_trader_company_04_STAGGERED_5D_TRANCHE`：5 日滚动目标预测与日度 20% 分批持仓执行模块（压降日频换手损耗）。
