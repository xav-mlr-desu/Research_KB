---
schema_version: '2.0'
doc_id: gh_qp_axzq_northbound_ability_2020
title: 金融工程主题报告：北向资金交易能力一定强吗
source_type: broker_pdf
institution: 安信证券
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: 金融工程主题报告
authors:
- 杨勇
- 马晨
report_date: '2020-06-24'
year: '2020'
publish_date: '2020-06-24'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
- futures_index
applicable_assets:
- equity
- futures_index
- etf_lof
migration_matrix:
  cn_equity: native
  futures_commodity: not_applicable
  futures_index: direct
  futures_treasury: not_applicable
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- crowding_sentiment_timing
- industry_rotation
- cs_multifactor
economic_l1:
- order_flow_positioning
economic_l2:
- northbound_foreign_flow
input_freq: daily
holding_horizon: short_swing
data_tiers:
- holdings_flow_inst
- price_daily_ohlcv
reproducibility: needs_alt_or_external_data
methodology:
- time_series_signal
- cross_sectional_sorting
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2020/安信证券/2020-06-24_axzq_northbound_trading_ability.md
abstract: 安信证券从大盘择时、行业选择、个股 Alpha 三维度评估北向资金交易能力：构建波动率归一化趋势指标 North_Indicator=(EMA(t1)-EMA(t2))/std(t2)（t1=3, t2=15），固定起点推进调参 2017 年以来择时年化 15.99%、夏普 1.325、胜率 58.7%、盈亏比 1.74、累计 63.53%（同期沪深 300 -7.09%）；行业上净流入周频 Top4/月频 Top2 超额显著；个股上直接做净流入多空择时胜率仅 51.08%（无择时力），但持股占比分层与行业内净流入 Top5 选股显著（均值胜率 55.6%），月频 Top2 行业×Top5 个股双边千三扣费后年化 35.13%、夏普 1.372。代码审计发现分布式查询 NameError/缩进 Bug、RandomizedSearchCV 违反时序 CV、threshold_h<threshold_l 导致滞回区坍缩、组合优化同日收益前视偏差及行业轮动误用持股市值与复利均值错误。
---

# 金融工程主题报告：北向资金交易能力一定强吗

## 1. 元数据与来源说明

| 字段 | 内容 |
| :--- | :--- |
| 报告标题 | 金融工程主题报告：北向资金交易能力一定强吗 |
| 作者 | 杨勇（S1450518010002）、马晨（研究助理） |
| 机构 | 安信证券（研究中心） |
| 发布日期 | 2020-06-24（实证主要聚焦 2017 年至 2020-05/06；推进训练起点 2014-12） |
| 来源仓库 | `hugo2046/QuantsPlaybook`（`commit: 3906182`） |
| PDF 路径 | `track_b/QuantsPlaybook/C-择时类/北向资金交易能力一定强吗/20200624-安信证券-金融工程主题报告：北向资金交易能力一定强吗.pdf`（18 页） |
| 关联代码 | `py/北向资金交易能力一定强吗.ipynb`（60 cells） |
| KB 重叠核验 | 检索 `kb.sqlite`：`安信证券` 2020-06 及全年无同名 `rpt_*`；相关后续报告包括光大证券 `pdf_ebscn_northbound01_profile_2021`、`pdf_ebscn_northbound03_granular_2022`、开源证券 `wx_3255612153_2247486970_1`/`2247487493_1`；另注意 `rpt_5625392`（中信建投 2024：北向资金不再披露实时交易金额） |
| 核验状态 | `tier1_chart_verified`（完整提取 18 页 PDF 文本并逐行审计 60 个 Notebook Cells） |

## 2. 核心逻辑、精确公式与实现口径

### 2.1 北向资金特征与极值阈值法（表 1–2）

2017 年以来日均净流入 **11.76 亿元**（中位数 12.17 亿元），持股市值占 A 股流通市值约 3%，日成交额占 A 股总成交约 11%，但均值与波动率中枢同步抬升，导致固定阈值失效。关键极值统计：

| 频率与阈值 | 数值（亿元） | 样本数 | 未来 1 期均值 / 胜率 | 未来 2/3 期均值 / 胜率 | 未来 4/5 期均值 / 胜率 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| 日频 $\mu+1\sigma$ | 44.76 | 73 | 1D: +0.46% / 64.38% | 3D: +0.80% / 63.01% | 5D: +0.92% / 68.06% |
| 日频 $\mu-1.5\sigma$ | -37.74 | 35 | 1D: -0.60% / 37.14% | 3D: -1.61% / 34.29% | 5D: -1.16% / 45.71% |
| 日频 $\mu-2\sigma$ | -54.24 | 22 | 1D: -0.49% / 45.45% | 3D: -2.62% / 18.18% | 5D: -2.17% / 31.82% |
| 周频 $\mu+1.5\sigma$ | 210.67 | 11 | 1W: +0.46% / 70.00% | 2W: +2.41% / 70.00% | 4W: +2.80% / 60.00% |
| 周频 $\mu-1.5\sigma$ | -103.46 | 11 | 1W: -0.15% / 45.45% | 2W: -1.05% / 36.36% | 4W: -1.30% / 27.27% |

### 2.2 趋势择时指标 `North_Indicator` 与推进分析（p.7–9）

$$\text{North\_Indicator}_t = \frac{\text{EMA}(\text{Northflow}_{t-t_1:t}) - \text{EMA}(\text{Northflow}_{t-t_2:t})}{\text{std}(\text{Northflow}_{t-t_2:t})}$$

- 交易规则：大于 `Threshold_P` 开多，小于 `Threshold_N` 平仓（滞回区间维持原仓位）；以 2014-12 为固定起点做expanding推进分析（walk-forward），每 10 天更新一次阈值参数。
- 参数敏感性（图 9 矩阵）：最优稳定组合 **$t_1=3,\ t_2=15$**（平均开仓周期 5.5 天；收益风险比 `1.514`），`t1=3, t2=10` 收益风险比虽最高（`1.803`）但平均持有仅 3 天交易过频。
- **2017 年以来沪深 300 择时绩效（图 10）**：年化收益 **15.99%**（摘要累计 `63.53%`，同期沪深 300 `-7.09%`）、年化波动 **10.56%**、最大回撤 **10.15%**、Sharpe **1.325**、胜率 **58.7%**（摘要 `58.6%`）、盈亏比 **1.74**（摘要 `1.7`）、信号频率 **5.5 天**。

### 2.3 行业选择、个股选股与复合策略（p.9–16）

- **行业 Beta**：对 2142 只北向标按申万一级汇总净流入，周频净流入 Top4 稳健跑赢等权（上榜最多为大消费、大金融、电子），月频 Top2 亦有效但 2019 年超额走弱。
- **个股 Alpha 拆解**：
  - 净买入 Top10 与净卖出 Top10 均高收益（重合率高达 **70%**，实质都是北向“核心资产”高成交大市值股）；直接持有**月末持仓市值 Top10**（茅台、恒瑞、平安、格力、美的、长电、伊利出现 ≥30/41 次）超额持续。
  - **持股占比因子**（持股市值 / 流通市值，剔除 0 持股后 10 分组）单调性极佳（图 22）。
  - **个股择时失效（表 3）**：对 34 只热门股按上周净流入/流出做多空，平均胜率仅 **51.08%**、盈亏比 **1.0547**（贵州茅台 47.09%、药明康德 30.81%）。
  - **行业内选股有效**：28 个行业内周频选净流入 Top5 相对行业指数超额胜率均值 **55.6%**、盈亏比 **1.21**（传媒、有色、农林牧渔最强）。
- **“先行业后个股”复合策略（双边千三，次日开盘买入，2017–2020）**：

| 策略 | 费前/费后说明 | 年化收益率 | 年化波动率 | 最大回撤 | Sharpe |
| :--- | :--- | :---: | :---: | :---: | :---: |
| 月频流入 Top2 行业 × 各 Top5 个股（图 26） | **费后**（双边千三） | **35.13%** | 24.14% | 24.44% | **1.372** |
| 周频流入 Top4 行业 × 各 Top5 个股（图 27） | **费前**（扣费后降至约 24%） | 39.42% | 24.39% | 19.66% | 1.534 |

### 2.4 QuantsPlaybook 代码逐行审计（发现 9 项严重 Bug）

笔记本仅复现了第 2 章大盘择时（并自扩多指数优化），Cell 45 坦言聚宽无直接北向净流入资金字段故第 3–4 章行业与个股未完整复现。**审计缺陷清单：**

1. **分页查询三重崩溃 Bug（Cell 02 `distributed_query`）**：`n = n_days // limit` 错把块数当块大小；内部引用未定义变量 `dates`（应为 `days`，`NameError`）；`if pos1 < n_days: ... pd.concat` **错误缩进在 `while` 循环内**，每轮重复拼接尾部数据。
2. **静态指数成分前视偏差（Cell 02 `is_index_cons`）**：合并全历史 2014–2020 所有调仓日成分股进静态字典，忽略时间维度，将未来新纳入沪深 300/创业板的股票提前打标。
3. **`RandomizedSearchCV` 违反时序与泄露（Cell 22 & 30）**：默认使用随机/非时序 `cv=None`（3-fold KFold），破坏状态滞回变量 `flag[trade]=flag[previous_day]` 的时序依赖，且允许未来数据泄露进训练折。
4. **参数空间失控致滞回区坍缩（Cell 22, 24, 30）**：
   - `shortperiod` 与 `longperiod` 独立采样 `randint(3, 100)`，允许 `short > long`（CV 日志出现 `longperiod=49, shortperiod=51`）反转信号符号；
   - **`threshold_h` 与 `threshold_l` 同分布独立采样 `N(-0.5, 0.45)`，允许 `threshold_h < threshold_l`！** Cell 24 `best_params_` 实测输出 `threshold_h = -0.499 < threshold_l = -0.160`，导致 `predict()` 中 `if v > -0.499: flag=1` 先行吞掉死区，滞回策略彻底坍缩为单阈值开关（全样本过拟合输出年化 `25.95%` / 回撤 `-16.46%` / 误标 Sharpe `164.50%`；滚动输出年化 `23.71%` / 回撤 `-16.89%` / 误标 Sharpe `154.04%`）。
5. **组合优化同日收益前视偏差（Cell 41）**：`ret_dic[col_name] = (tmp * y).reindex(y.index)` 用**当日信号 `tmp` 乘当日收益 `y`（缺少 `.shift(-1)`）**输入 `opt_portfolio` 优化权重（仅 Cell 42 评估阶段补了 `pct_chg.shift(-1)`）。
6. **滚动起点与 PDF 不符 + 死代码（Cell 20 & 31）**：`per_s = X.shift(1)` 未使用；滚动起点用 2017 年 90 天窗口而非 PDF 的 `2014-12`；Cell 19 Markdown 分子误写 `EMA(North_Indicator)`（代码正确为 `X`）；Cell 27/33 将 Sharpe/Calmar 误格式化为百分数。
7. **行业轮动语义替代失败（Cell 52–54）**：用**持仓市值** `share_number * close` 替代净流入，实质只重排大市值权重行业；且 `pivot_table(..., aggfunc={'share_number': sum})` 产生 MultiIndex 列与平表 `close_df` 相乘风险；Cell 48 对 `share_ratio` 直接跨股求和无经济学意义。
8. **收益复利与调仓错误（Cell 59）**：`(1 + (r_industry < 5) * log_ret.shift(-1)).cumprod().mean(axis=1)` 同时犯了两大错误——把**对数收益**塞进 `(1+r).cumprod()`，且对累积净值曲线取 `.mean(axis=1)`（等于买入持有各行业不周频再平衡）！
9. **缺失第 4 章全量复现**：完全未实现个股净流入 Top10、持有市值 Top10、持股比例 10 分组、34 只个股择时及行业内 Top5 复合策略。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：**重大数据披露时效警示**——港交所自 2024 年起逐步停止披露北向实时及日频净买入成交额（仅保留日度总成交额及季度级持股披露；见 `kb.sqlite` 关联研报 `rpt_5625392`）。因此本文的**日频/周频 `North_Indicator` 与行业净流入轮动在 2024-08 后已无法使用原数据源继续实盘！** 历史样本内可作为研究基准，实盘需**迁移替代代理**：(a) 宽基/行业 ETF 份额净申赎资金流（`etf_iopv_pcf_fund_nav`）套用同一 `North_Indicator` 波动率归一化动量框架；(b) 季度级陆股通持股比例与核心资产权重仍可用于低频选股监控。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：**`futures_index`（IF/IH/IC/IM）逻辑直通**，将输入序列 `Northflow` 替换为 **股指期货前 20 席位净持仓变化 / ETF 日度申赎净流入 / 大单净流入金额**，严格约束 `shortperiod < longperiod` 且 `threshold_h > threshold_l`、使用扩展窗口 `TimeSeriesSplit` 推进调参。`futures_commodity` 不直接适用外资流，但同一 Z-score 趋势滞回框架可平移至仓单变化/席位净持仓流。
  - **可用 500ms 五档快照近似替代 L3**：无必须依赖 L3 的组件。
  - **依赖逐笔委托无法直接复现**：无。
- **高频做市/执行 (`hft_maker`)**：不直接适用日频北向流，但“个股净资金流择时失效（51% 胜率）而截面相对资金流有效”的结论提示执行端不应根据滞后单股资金流做逆势/顺势抢跑，更适合作为指数级宏观风偏与宽基趋势 Regime 状态标签。
- **可直接落地的候选因子/信号表达式清单**：
  1. `flow_ind_z = (ema(net_flow, 3) - ema(net_flow, 15)) / std(net_flow, 15)`（通用波动率归一化资金流趋势指标；可替换为 ETF 净申赎或股指主力净持仓变化）
  2. `nb_hold_ratio = nb_holding_mv / float_mcap`（季度更新低频外资重仓占比因子，剔除 0 持股）
  3. `flow_dual_select = top_k_within(top_m_industries(sum_ind_flow), flow, k=5, m=2)`（月频先选行业再选股）
