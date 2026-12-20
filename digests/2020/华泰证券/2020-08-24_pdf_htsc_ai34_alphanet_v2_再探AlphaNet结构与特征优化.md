---
schema_version: '2.0'
doc_id: pdf_htsc_ai34_alphanet_v2
title: 再探 AlphaNet：结构和特征优化（华泰人工智能系列之三十四）
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券金融工程研究
series: 华泰人工智能系列（第34篇）
authors:
- 林晓明
- 陈烨
- 李子钰
- 何康
report_date: '2020-08-24'
year: '2020'
publish_date: '2020-08-24'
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
- index_enhancement
- dl_rl_gp_mining
economic_l1:
- ml_composite_meta
- liquidity_microstructure
economic_l2:
- dl_sequence_embedding
- turnover_amihud_illiq
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- deep_learning
- cross_sectional_sorting
- convex_portfolio_opt
kb_status: tier1_verified
external_report_ids:
- '4315999'
source_url: https://github.com/industry-report/huatai-finengi-report
digest_rel_path: digests/2020/华泰证券/2020-08-24_pdf_htsc_ai34_alphanet_v2_再探AlphaNet结构与特征优化.md
abstract: 针对 AlphaNet-v1 在 2019 年下半年后表现衰减的问题，提出 AlphaNet-v2 与 AlphaNet-v3 两个升级架构：(1) 扩充 6 个比率类特征（close/free_turn、open/turn、volume/low、vwap/high、low/high、vwap/close），输入矩阵扩至 15×30；(2) 移除特征提取层中的 ts_mean，将池化层与全连接层替换为 LSTM（v2，time_step=3，hidden=30，36,180 参数）或双尺度特征提取层（d=10 与 d=5）+ 双 GRU（v3，time_step=3 与 6，各 27,150 参数）；(3) 训练/验证集划分由 1:1 改为 4:1，优化器改用 Adam(lr=1e-4)，预测改为 10 模型等权集成。2011-01-31 至 2020-07-31（10 日调仓）测试显示：全 A 股中 AlphaNet-v2 RankIC 均值由 9.72% 升至 10.76%（IC_IR 1.00→1.15），中证 500 增强年化超额 17.17%→19.09%（IR 2.73→3.13）；中证 800 内 v2 年化超额 6.19%→7.84%（IR 1.65→2.00）；中证 500 内 v3 RankIC 均值 9.05%→9.70%（IC_IR 0.89→1.00），增强年化超额 9.40%→9.75%（IR 2.19→2.30）。
---

# 再探 AlphaNet：结构和特征优化（华泰人工智能系列之三十四）

## 1. 元数据与来源说明

- **报告标题**：再探 AlphaNet：结构和特征优化（华泰人工智能系列之三十四）
- **作者**：林晓明、陈烨、李子钰、何康
- **机构**：华泰证券研究所（金工研究/深度研究）
- **报告日期**：2020-08-24（外部报告编号：`4315999`）
- **原始 PDF**：`【华泰金工】人工智能34：再探AlphaNet：结构和特征优化.pdf`（共 25 页）
- **来源仓库**：`https://github.com/industry-report/huatai-finengi-report`
- **核验方式**：提取全文并逐表核对图表 3–7、10、14–16、18、21–22、24、26、29、32、34、37，并用 `page_image` 目视核验第 9 页（图表 8–9 比率类遗传规划因子分层净值单调方向），参数量全部经解析公式交叉验算无误。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 三个版本架构演进（图表 3–7）

| 维度 | AlphaNet-v1 | AlphaNet-v2 | AlphaNet-v3 |
| :--- | :--- | :--- | :--- |
| 输入“数据图片” | $9 \times 30$ | $15 \times 30$（+6 比率特征） | $15 \times 30$ |
| 特征提取层 | 7 算子（含 `ts_mean`），$d=10, s=10$ | 6 算子（去 `ts_mean`），$d=10, s=10$ | 双支路：分支 1 ($d=10, s=10$) + 分支 2 ($d=5, s=5$)，各 6 算子 |
| 特征维度 & BN 参数 | $2 \times 36 + 5 \times 9 = 117$（BN: 234） | $2 \times C_{15}^2 + 4 \times 15 = 270$（BN: 540） | 每支路 270 维（BN: 540+540） |
| 后续网络层 | Pool(`mean/max/min`, $d=3,s=3$) + `Dense(30, ReLU)` + `Dropout(0.5)` | `LSTM(time_step=3, units=30)` + `BN` | `GRU_1(t=3, units=30)`+`BN` 与 `GRU_2(t=6, units=30)`+`BN` 并联 |
| 时序/全连接参数量 | Pool BN 702 + FC 21,090 + Out 31 | LSTM+BN **36,180** + Out 31 | GRU+BN **27,150×2** + Out 61 |
| 总可训练参数 | 22,057 | 36,751 | 55,441 |
| 优化器 / 学习率 | RMSProp / `1e-4` | Adam / `1e-4` | Adam / `1e-4` |
| 训练 / 验证划分 | `1 : 1` | `4 : 1`（验证集更关注近期样本） | `4 : 1` |
| `batch_size` | 1000 | 全 A: 2000；中证 800: 800；中证 500: 500 | 中证 500: 500 |
| 集成方式 | 10 次种子测试取均值 | 10 模型预测值等权平均为合成因子 | 10 模型预测值等权平均 |

> 参数量核验：$15\times 14/2 = 105$，$2\times 105 + 4\times 15 = 270$，BN 参数 $= 2\times 270 = 540$；LSTM $= 4\times(270+30+1)\times 30 + 60 = 36{,}180$；GRU $= 3\times(270+30+1)\times 30 + 60 = 27{,}150$，与原文图表 5、7 分毫不差。

### 2.2 扩充的 6 个比率类特征（图表 10）与示范因子（图表 8–9）

受遗传规划挖掘结果启发，新增以下 6 个量价比率特征与基础 9 特征拼接为 15 通道输入：

1. `close / free_turn`（价格 / 自由流通股换手率）
2. `open / turn`（开盘价 / 换手率）
3. `volume / low`（成交量 / 最低价）
4. `vwap / high`（均价 / 最高价）
5. `low / high`（日内相对振幅下沿比）
6. `vwap / close`（日内均价相对收盘偏离）

研报第 9 页展示了 2 个含比率特征的代表性遗传规划单因子（2010-01~2019-12 五分层净值，`page_image` 目视确认方向）：
- **因子 1**：`ts_corr(div(open, free_turn), close, 10)` —— 第一层净值最低（约 0.45）、第五层净值最高（约 1.45），严格单调**负向**（`direction = -1`）。
- **因子 2**：`ts_corr(div(volume, low), close, 10)` —— 第一层净值最高（约 1.35）、第五层净值最低（约 0.40），严格单调**正向**（`direction = +1`）。

### 2.3 回测结果汇总（2011-01-31 ~ 2020-07-31，10 日调仓，单边千二成本，双边换手上限 60%）

**表 1：单因子 IC 与五分层测试（图表 16、18、24、26、32、34）**

| 股票池 | 模型 | RankIC 均值 | IC_IR | IC>0 占比 | Top 层年化超额 | 多空年化收益 | 多空夏普 | Top 组 IR |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 全 A 股 | AlphaNet-v1 | 9.72% | 1.00 | 85.71% | 12.35% | 45.00% | 5.64 | 3.07 |
| 全 A 股 | **AlphaNet-v2** | **10.76%** | **1.15** | **90.34%** | **14.93%** | **49.61%** | **6.28** | **3.80** |
| 中证 800 | AlphaNet-v1 | 8.37% | 0.73 | 76.05% | 7.80% | 31.95% | 3.17 | 1.68 |
| 中证 800 | **AlphaNet-v2** | **8.63%** | **0.75** | 76.05% | **8.36%** | 30.99% | **3.34** | **1.71** |
| 中证 500 | AlphaNet-v2 | 9.05% | 0.89 | 82.77% | 8.73% | 34.09% | 3.88 | 1.78 |
| 中证 500 | **AlphaNet-v3** | **9.70%** | **1.00** | **83.19%** | **8.86%** | **37.23%** | **4.23** | **1.81** |

**表 2：行业市值中性指数增强策略（个股偏离上限 1%，图表 21、29、37）**

| 选股池 / 基准 | 模型 | 年化收益 | 夏普比率 | 最大回撤 | 年化超额 | 跟踪误差 | 超额最大回撤 | 信息比率 | Calmar | 月胜率 | 调仓双边换手 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 全 A / 中证 500 | v1 | 22.43% | 0.88 | 45.20% | 17.17% | 6.28% | 11.05% | 2.73 | 1.55 | 76.32% | 58.50% |
| 全 A / 中证 500 | **v2** | **24.41%** | **0.96** | 47.73% | **19.09%** | **6.11%** | **8.47%** | **3.13** | **2.26** | **80.70%** | 58.90% |
| 中证 800 | v1 | 11.19% | 0.49 | 39.68% | 6.19% | 3.76% | 8.81% | 1.65 | 0.70 | 69.30% | 59.59% |
| 中证 800 | **v2** | **12.88%** | **0.56** | 42.50% | **7.84%** | 3.92% | **8.19%** | **2.00** | **0.96** | **74.56%** | 59.87% |
| 中证 500 | v2 | 14.06% | 0.54 | 48.02% | 9.40% | 4.30% | 7.15% | 2.19 | 1.31 | 70.18% | 58.82% |
| 中证 500 | **v3** | **14.39%** | **0.55** | 49.06% | **9.75%** | **4.24%** | **6.05%** | **2.30** | **1.61** | **76.32%** | 58.70% |

> 同期基准：中证 500 年化 3.96%（夏普 0.15，最大回撤 65.20%）；中证 800 年化 4.53%（夏普 0.19，最大回撤 50.91%）。另注意 2019–2020 年全 A 增强逐年收益 v2 为 47.66% / 38.64%（显著高于 v1 的 41.77% / 27.06%，图表 22）。

### 2.4 与“遗传规划+随机森林”的定位对比（图表 14）

- **AlphaNet（端到端深度学习）**：因子挖掘与合成共用同一目标函数，免维护因子池，易跨股票池/频率迁移；缺点是可解释性较低、嵌入的算子种类不及 GP 丰富。
- **遗传规划+随机森林（两步法）**：流程可控、表达式显式可解释、算子库更丰富；缺点是人工干预重，换池/换周期需重新挖掘与训练。

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：原生适配（`native`）。v2（LSTM）在算力与效果之间性价比最高（仅 36,751 参数，全 A 增强 IR 3.13）；v3（双尺度 GRU）适合成分股池较小的增强策略（如中证 500/1000）以提升多周期信息融合。实践提示：必须保留 10 模型等权集成与 `4:1` 近端验证划分；`vwap/high`、`low/high`、`vwap/close` 属无量纲特征，抗价格尺度漂移能力优于原始 OHLC。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - **可直接用于分钟/日频 CTA**：将 `turn`、`free_turn` 替换为成交量/持仓量（或持仓量变化率）即可直接构造 $15\times 30$ 张量；双尺度特征提取（v3 中 $d=5$ 与 $d=10$）天然适配商品期货短/中波段共振。
  - **可用 500ms 五档快照近似替代 L3**：可将比率类构造思想迁移为 `mid/micro_price`、`vwap_bar/high_bar`、`low_bar/high_bar`、`vol_bar/spread` 等盘口无量纲比率输入 GRU/LSTM。
  - **依赖逐笔委托无法直接复现**：无（完全基于 OHLCV 聚合特征）。
- **高频做市/执行（`hft_maker`）**：不直接部署 36k/55k 参数的 LSTM/GRU 在逐笔主路径上；但 `vwap/high`、`low/high`、`vwap/close` 三个纯价内无量纲比率及其滚动相关系数可作为极低延迟的微结构状态特征，用以识别趋势吞没/收盘强弱偏度并调节报价偏移。
- **可直接落地的候选因子/信号表达式清单**：
  1. `ts_corr(open / free_turn, close, 10)`（方向 `-1`，图表 8 五分层单调递减）
  2. `ts_corr(volume / low, close, 10)`（方向 `+1`，图表 9 五分层单调递增）
  3. 6 个扩充比率特征：`close/free_turn`、`open/turn`、`volume/low`、`vwap/high`、`low/high`、`vwap/close`
  4. `AlphaNet-v2`（15×30 + 6 算子 + LSTM(3, 30) + BN + 10 模型集成）
  5. `AlphaNet-v3`（双尺度 $d\in\{5,10\}$ + 双 GRU(3/6, 30) + BN）
