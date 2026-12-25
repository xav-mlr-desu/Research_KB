---
schema_version: '2.0'
doc_id: gh_sgx_full_orderbook_hft
title: SGX FTSE China A50 Full OrderBook Tick Data Trading Strategy — Code & Leakage Audit
source_type: academic_paper
institution: rorysroes_SGX
institution_type: independent_research
source_channel: GitHub Open Source
series: Engineering Code Audit
authors:
- rorysroes (鍾長恕)
report_date: '2022-08-27'
year: '2022'
publish_date: '2022-08-27'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: hk_connect
primary_assets:
- futures_index
applicable_assets:
- futures_index
- futures_commodity
- futures_treasury
- equity
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: approx_500ms
  futures_index: direct
  futures_treasury: approx_500ms
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: microstructure_execution
strategy_tracks:
- hft_market_making_lob
- dl_rl_gp_mining
economic_l1:
- liquidity_microstructure
- momentum_trend
- ml_composite_meta
economic_l2:
- lob_imbalance_depth
- ts_momentum
- multi_factor_combiner
input_freq: tick_l3
holding_horizon: intraday
data_tiers:
- l3_tick_order_trade
- l2_orderbook_snapshot
reproducibility: needs_feature_eng
methodology:
- tree_boosting
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- GH:rorysroes/SGX-Full-OrderBook
source_url: https://github.com/rorysroes/SGX-Full-OrderBook-Tick-Data-Trading-Strategy
digest_rel_path: digests/2022/rorysroes_SGX/2022-08-27_gh_sgx_full_orderbook_hft.md
abstract: 开源项目 rorysroes/SGX-Full-OrderBook-Tick-Data-Trading-Strategy（commit cd3411f，2022-08-27）逐行审计。核验表明仓库实际包含 6 个 Python 2 Jupyter notebooks（非外部描述所称 13 个），且全部使用经典 scikit-learn 分类器（RandomForest、ExtraTrees、AdaBoost、GradientBoosting、SVC，无深度学习模型）处理 2014 年 SGX 富时中国 A50 股指期货（CN 合约）逐笔委托重构的三档盘口数据。特征工程包含 30 个最优卖价历史涨幅窗口（6m~20.5m）与 17 组三档权重方案下的盘口深度比/失衡度（共 64 维特征）。审计揭示 4 项致命方法论与代码缺陷，直接导致输出摘要中 92%~95.6% 的虚高准确率无效：(1) Model_Selection.ipynb 的 GridSearchCV 使用未 purging 的普通 5 折交叉验证且训练集末尾与测试集存在 600s 前视标签重叠；(2) 代码注释误屏蔽 ,'65','66','67' 丢弃逻辑，使价差/卖一/买一绝对价格可能泄入特征矩阵；(3) P&L 计算忽略全部手续费、排队顺位与延迟，假定命中即赚取 0.2*spread 且硬编码 data_2014[0]['67']；(4) rise_ask 用全天均值填充零价存在温和前视，并附 Data_Problem.txt 记录的 7 类 SGX 2014 历史数据时间戳乱序与缺失问题。
---

# SGX 富时中国 A50 全委托簿高频策略源码与泄漏审计

## 1. 元数据与来源说明

- **仓库**：`rorysroes/SGX-Full-OrderBook-Tick-Data-Trading-Strategy`（<https://github.com/rorysroes/SGX-Full-OrderBook-Tick-Data-Trading-Strategy>）
- **最新提交**：`commit=cd3411f4730f601ae1e2db2ba457f38ebf0ece95`（日期 **2022-08-27**，提交者 `鍾長恕`）
- **机构归属**：`rorysroes_SGX`（`independent_research`）
- **实际文件清单核验（纠正外部传闻）**：仓库全量检索共有 **6 个 `.ipynb` notebook**（非某些汇总所称 13 个），且**不含任何深度学习模型**：
  1. `Data_Transformation/order book data/Data_Transformation_Code.ipynb`（MBO 逐笔委托重构三档盘口）
  2. `Data_Transformation/Train_Test_Builder/Train_Test_Builder.ipynb`（64 维特征 + 前视标签构建）
  3. `Feature_Selection/SGX_A50_Market_Feature.ipynb`（市场微观探索，122 cells）
  4. `Feature_Selection/Train_Test_Data_Builder_Feature_Depth_Extractor.ipynb`（深度比提取）
  5. `Feature_Selection/Train_Test_Data_Builder_Feature_Rise_Extractor.ipynb`（涨幅比提取）
  6. `Model_Selection/Model_Selection.ipynb`（5 种 sklearn 分类器滚动训练与 P&L 计算）
- 另附示例样本 CSV（`order_book_3_2014_1_2.csv`、`_UP.csv`、`_DOWN.csv`）及人工数据清洗日志 `Data_Transformation/Data_Problem.txt`（中文记录 2014/3–2014/11 期间 `CNM14/CNN14/CNX14/CNH15` 7 类数据异常）。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 MBO 全委托簿重构与时间转换

- 原始输入为 SGX A50 `CN_Futures_YYYY.MM.DD.csv` 逐笔委托流（字段：`Series`, `SequenceNumber`, `TimeStamp` 纳秒级, `OrderNumber` 十六进制哈希, 数量, 价格×100, 动作标志, 方向 `B/A`）。
- `order_book_tranform` 通过 `pandas.concat` 切片插入/删除维护买卖盘口并导出每 4 行一组的三档快照（`bid_price_1..3`, `bid_quantity_1..3`, `ask_price_1..3`, `ask_quantity_1..3`），价格除 `100.0` 还原；`time_transform` 将时间转换为距开盘 `09:00:00`（`32400s`）的秒数 `time_second_basic`。

### 2.2 64 维盘口特征工程（`Train_Test_Builder.ipynb`）

输出 CSV（`order_book_3_2014_1_2_UP.csv` 共 65 列：第 `0` 列为标签，第 `1..64` 列为特征）：

1. **最优卖价历史涨幅比 `rise_ask`（30 维，列 `1..30`）**：
   取回看窗口 $\Delta \in \{6\text{m},\, 6\text{m}30\text{s},\, 7\text{m},\, \dots,\, 20\text{m}30\text{s}\}$（步长 30s，共 30 个）：
   $$\mathrm{Rise}_{\Delta}(t) = \frac{P^{\mathrm{ask}}_1(t) - P^{\mathrm{ask}}_1(t^*)}{P^{\mathrm{ask}}_1(t^*)} \times 100, \qquad t^* = \min\{\tau < t : \tau \ge t - \Delta\}$$
   （注意：函数首行 `Ask1[Ask1 == 0] = mean(Ask1)` 使用**全天均值**替换零价，属于温和前视污染。）

2. **三档加权盘口深度比与归一化失衡度（34 维，列 `31..64`）**：
   在 **17 组固定权重** `(w1, w2, w3)`（`100`, `010`, `001`, `910`, `820`, `730`, `640`, `550`, `721`, `532`, `111`, `190`, `280`, `370`, `460`, `127`, `235`）下分别计算：
   $$W_A(t) = \sum_{l=1}^{3} w_l Q^{\mathrm{ask}}_l(t), \qquad W_B(t) = \sum_{l=1}^{3} w_l Q^{\mathrm{bid}}_l(t)$$
   $$W_{AB}(t) = \frac{W_A(t)}{W_B(t)}, \qquad W_{A-B}(t) = \frac{W_A(t) - W_B(t)}{W_A(t) + W_B(t)}$$
   （提示：本仓库未实现通常文献中常提到的 weighted midprice / microprice 或盘口斜率回归指标，实际特征仅为上述 `rise_ask` 与 `W_AB / W_A_B` 两类。）

### 2.3 标签定义与分类器集合

- **`traded_label_one_second`（`traded_time = 600s`）**：
  对每秒 `t`，观察未来 `[t, t + traded_time]` 窗口内的最优卖价最小值：
  $$y_t = \mathbb{I}\!\Big(P^{\mathrm{bid}}_1(t) > \min_{\tau \in [t,\, t+600\text{s}]} P^{\mathrm{ask}}_1(\tau)\Big)$$
  该语义刻画“未来 600 秒内买一挂单（若按当时价格反向成交/做空）是否能被动触及低于当前 `bid_1` 的卖价”，实际方向对应**短期下行穿价 / 卖方被动成交事件**（尽管文件名标为 `_UP.csv`，但字面意义极易混淆）。
- **分类器（`Model_Selection.ipynb`）**：`RandomForestClassifier`, `ExtraTreesClassifier`, `AdaBoostClassifier`, `GradientBoostingClassifier`, `SVC`（RBF / Linear），滚动训练窗 `latest_sec = 1800s`（30 分钟），预测窗 `pred_sec = 10s`。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 Notebook 内嵌输出表（`summary_day[0/1/2]`，**存在严重泄漏，仅供反面审计参考**）

| 测试日索引 | 排名第一模型 | Accuracy Mean | Accuracy Std | F1-score | 其他模型 Accuracy Mean 范围 |
|---|---|---:|---:|---:|---|
| `summary_day[0]` | `AdaBoostClassifier` | 0.9291 | 0.1881 | 0.6959 | 0.8050 (`SVC`) – 0.9239 (`ExtraTrees`) |
| `summary_day[1]` | `ExtraTreesClassifier` | 0.9562 | 0.1473 | 0.6995 | 0.8427 (`SVC`) – 0.9495 (`AdaBoost`) |
| `summary_day[2]` | `ExtraTreesClassifier` | 0.9541 | 0.1621 | 0.8039 | 0.8970 (`SVC`) – 0.9503 (`AdaBoost`) |

（注：已提交的 `Model_Selection.ipynb` Cell 13 源码中滚动循环被临时改为 `for i in range(0, 10, self.pred_sec):` 仅跑 1 步，而 Cell 18–20 保留的是此前多步运行的历史输出。）

### 3.2 四项致命代码/方法论缺陷审计（红旗警示）

1. **严重的标签重叠与非因果 CV 泄漏**：
   - `latest_sec = 1800s` 训练集末尾最多 600 秒的样本标签**直接读取测试窗口 `[t+1800, t+2400]` 的未来价格**（零 embargo/purge）。
   - `GridSearchCV(model, model_grid, cv=5)` 在强自相关 1 秒采样、600s 前视标签序列上执行默认 K-fold/StratifiedKFold，导致验证折几乎完全记忆相邻训练样本状态——**这是 92%–95.6% 虚高准确率的根源**。
2. **注释残留导致价格/价差特征泄漏**：
   - `Model_Selection.ipynb` Cell 13：`X_train = data_train.drop(['0'],axis=1)#,'65','66','67'],axis=1)`，原本应剔除的价差 `'65'`、卖一价 `'66'`、买一价 `'67'` 被注释掉，若输入 CSV 含这 3 列（Cell 31 明确访问了 `'65'` 与 `'67'`），绝对价格水平直接泄入决策树分裂特征。
3. **失真 P&L 模型与跨日索引 Bug（Cell 31）**：
   - 命中（`pred == 1, y == 1`）直接计赚 `0.2 * spread[j]`，错判计亏 `0.2 * (bid[t] - bid[t+600])`——**零手续费、零冲击、零排队顺位、零延迟**，且默认 `pred=1` 即必以盘口全价差成交。
   - 亏损计算第一项硬编码 `data_2014[0]['67']` 而非 `data_2014[day]['67']`，多日循环时将跨日错误相减。
4. **工程过时与历史数据异常**：
   - 全仓库采用 **Python 2** 语法（`print '...'`、`map(...)` 直接入 `np.array`、已废弃的 `pd.sort`）及作者本机绝对路径 `/home/rory/Demo/...`，无法直接复现运行。
   - `Data_Problem.txt` 极具参考价值地记录了 SGX A50 2014 年历史数据的 7 类真实脏数据问题：盘前乱序、微秒差过小导致快照错乱、缺失值（`8.51E+15` 科学计数法损坏订单号）、跨日挂单残影、交错时间戳。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Futures（股指期货 / A50 / IF / IC / IM）** | `direct`（仅特征思想） | 仅需买卖 3 档/5 档快照（国内股指 500ms 快照完全满足），无需 L3 MBO；但**严禁直接复用该仓库的训练与回测脚本**。 | 可在 `Futures` 特征库中抽取 **多权重三档/五档盘口失衡度 `W_AB / W_A_B`** 作为基础候选因子，但建模必须采用 **Purged/Embargoed Walk-Forward CV**（间隔 ≥ 标签预测窗 `600s`），并接入真实手续费与滑点。 |
| **hft_maker（高频做市）** | `approx_500ms` | 盘口失衡特征 `W_A_B` 可与 `hftbacktest` 深度失衡 z-score 框架对照；但原仓库的 MBO `concat` 重构性能极差（单日秒级循环），不可用于生产。 | 把该仓库当作 **反面教材审计清单**：检查自家所有高频 ML 流水线是否犯了“前视标签无 embargo、零价用全局均值填充、价格列误留特征、假定成交零排队成本”四大错误。 |
| **Ashare_LFT（A 股低频）** | `adapt_needed` | 概念上可将盘口挂单加权失衡降频为日内聚合订单失衡特征（`I^book`），但原 2014 年 SGX 股指期货脚本本身不适用。 | 无直接代码迁移价值，建议仅保留其 `W_A_B` 加权公式与 `Data_Problem.txt` 中的盘口脏数据质检用例。 |
