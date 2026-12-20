---
schema_version: '2.0'
doc_id: pdf_htsc_ai32_alphanet_v1
title: AlphaNet：因子挖掘神经网络（华泰人工智能系列之三十二）
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券金融工程研究
series: 华泰人工智能系列（第32篇）
authors:
- 林晓明
- 陈烨
- 李子钰
- 何康
- 王晨宇
report_date: '2020-06-14'
year: '2020'
publish_date: '2020-06-14'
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
- volatility_higher_moments
- liquidity_microstructure
- reversal_mean_reversion
economic_l2:
- dl_sequence_embedding
- range_amplitude
- turnover_amihud_illiq
- short_term_reversal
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
- '4263797'
source_url: https://github.com/9-state/Huatai-Securities-AlphaNet-Factor-Mining-Neural-Network
digest_rel_path: digests/2020/华泰证券/2020-06-14_pdf_htsc_ai32_alphanet_v1_AlphaNet因子挖掘神经网络.md
abstract: 提出端到端因子挖掘与合成神经网络 AlphaNet（v1），将遗传规划中的时序算子（ts_corr、ts_cov、ts_stddev、ts_zscore、ts_return、ts_decaylinear、ts_mean）改造为自定义神经网络特征提取层，并对 9×30 个股日频量价“数据图片”执行双路径处理（RawPath：特征提取+BN；PoolPath：特征提取+均值/最大/最小池化+BN）后展平接入全连接层（30神经元 ReLU + Dropout 0.5 -> 线性输出）。2011-01-31 至 2020-05-29 全 A 股滚动测试（10 次随机种子均值）显示，经行业、市值、收益率、波动率、换手率五因子中性化后，10 日调仓合成因子 RankIC 均值达 9.54%（IC_IR=1.01，胜率 85.09%），单边千二成本分 5 层 Top 组年化超额 12.42%（IR=3.11）；5 日调仓五因子中性后 RankIC 均值 8.19%（IC_IR=0.92），Top 组年化超额 11.36%。同时通过 SHAP 识别出 ts_corr(low, return1, 10)（正向）、ts_corr(high, return1, 10)（负向）、ts_std(free_turn, 10)（负向）、ts_zscore(low, 10)（负向）等核心贡献特征，并核验记录了社区 PyTorch 复现仓 `Huatai-AlphaNet` 与原研报口径的若干差异。
---

# AlphaNet：因子挖掘神经网络（华泰人工智能系列之三十二）

## 1. 元数据与来源说明

- **报告标题**：AlphaNet：因子挖掘神经网络（华泰人工智能系列三十二）
- **作者**：林晓明、陈烨、李子钰、何康、王晨宇
- **机构**：华泰证券研究所（金工研究/深度研究）
- **报告日期**：2020-06-14（外部报告编号：`4263797`）
- **原始 PDF**：`【华泰金工】人工智能32：AlphaNet：因子挖掘神经网络.pdf`（共 24 页，同仓库内另附 `20200614-华泰人工智能系列之三十二：AlphaNet：因子挖掘神经网络-华泰证券.pdf`）
- **复现代码仓**：`https://github.com/9-state/Huatai-Securities-AlphaNet-Factor-Mining-Neural-Network`（本地路径 `raw_sources/github/track_b/Huatai-AlphaNet/`，含 `Models_v1/AlphaNet_v1.py` 及预处理/训练/回测 4 个 Notebook）
- **核验方式**：逐页读取原始 PDF 正文、公式与回测表格（图表 16–35），并用 `page_image` 目视核验图表 24–25（10 日调仓 SHAP）与图表 34–35（5 日调仓 SHAP），同时逐行审计 `AlphaNet_v1.py` 与全部 `.ipynb`。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 输入张量与原始特征

对单只股票在截面 $t$ 构建二维“数据图片” $X \in \mathbb{R}^{n \times T}$，其中 $n = 9$、历史窗口 $T = 30$ 个交易日（图表 12）：

- 9 个原始日频特征：`return1`（后复权收盘价日收益率）、`open`、`close`、`high`、`low`、`volume`、`vwap`、`turn`（换手率）、`free_turn`（自由流通股换手率）。
- 股票池：全 A 股，剔除 ST、PT 及下一交易日涨跌停或停牌股票。
- 预测目标：未来 10 日或 5 日横截面标准化收益率。
- 样本切片与滚动训练：回测期 `2011-01-31` 至 `2020-05-29`，每半年滚动训练一次；每次取过去 $1500$ 个交易日（隔 2 日采样一次），按时间先后 $1:1$ 划分训练集与验证集；训练重复 10 次随机种子取均值。

### 2.2 自定义特征提取算子与 BN 层

为避免 CNN 局部卷积对特征排列顺序敏感，AlphaNet 对二元算子遍历所有无序特征对 $C_9^2 = 36$ 组，对一元算子遍历全部 $9$ 个特征（图表 7–9，窗口 $d=10$、`stride=10`，窗口数 $w = (30 - 10)/10 + 1 = 3$）：

| 算子 | 精确定义（窗口长度 $d$） | 输出特征数 |
| :--- | :--- | :---: |
| `ts_corr(X, Y, d)` | $\mathrm{Corr}(X_{t-d+1:t}, Y_{t-d+1:t})$ | $h = C_n^2 = 36$ |
| `ts_cov(X, Y, d)` | $\mathrm{Cov}(X_{t-d+1:t}, Y_{t-d+1:t})$ | $h = 36$ |
| `ts_stddev(X, d)` | $\mathrm{Std}(X_{t-d+1:t})$ | $n = 9$ |
| `ts_zscore(X, d)` | $\dfrac{\mathrm{Mean}(X_{t-d+1:t})}{\mathrm{Std}(X_{t-d+1:t})}$ （注：原研报非减去均值，而是均值/标准差） | $n = 9$ |
| `ts_return(X, d)` | 研报图表 7 原文误写为 $\frac{X - \mathrm{delay}(X,d)}{\mathrm{delay}(X,d)} - 1$；实际收益率口径为 $\frac{X_t}{\mathrm{delay}(X,d)} - 1$（`AlphaNet_v1.py` 取窗内末值/首值 $-1$） | $n = 9$ |
| `ts_decaylinear(X, d)` | $\sum_{k=1}^{d} \frac{k}{\sum_{j=1}^d j} X_{t-d+k}$（越近权重越大） | $n = 9$ |
| `ts_mean(X, d)` | $\frac{1}{d}\sum_{k=0}^{d-1} X_{t-k}$ | $n = 9$ |

每个提取器后均接独立 **Batch Normalization** 层将跨算子量纲拉齐（如 `ts_corr` 分布 $(-0.7, 0.4)$ 与 `ts_std` 分布 $(0, 2.3\times 10^7)$ 标准化至约 $(-1.5, 2)$，图表 10）：

$$\hat{Z}^l = \gamma \frac{Z^l - \mu}{\sqrt{\sigma^2 + \varepsilon}} + \beta$$

### 2.3 AlphaNet-v1 网络结构与训练超参（图表 13–14）

- **RawPath**：7 个特征提取层（输出 $2h + 5n = 117$ 通道，$w=3$）$\to$ 独立 BN $\to$ Flatten（$117 \times 3 = 351$ 维）。
- **PoolPath**：同一批 7 个特征提取层 $\to$ 3 个并行池化层 `ts_mean(·, 3)`、`ts_max(·, 3)`、`ts_min(·, 3)`（`stride=3`，$w_{\text{pool}} = 1$）$\to$ 各自独立 BN $\to$ Flatten（$117 \times 3 \times 1 = 351$ 维）。
- **Concat + Head**：$351 + 351 = 702$ 维 $\to$ `Dense(30, ReLU)` $\to$ `Dropout(0.5)` $\to$ `Dense(1, linear)`（权重均为 `truncated_normal` 初始化）。
- **训练超参**（原研报 Keras/TF）：损失 `MSE`、优化器 `RMSProp(lr=1e-4)`、`batch_size=1000`、`early_stopping=10`。

### 2.4 原研报实证结果（2011-01-31 ~ 2020-05-29，10 次随机种子均值）

**IC 测试（图表 16、图表 26）**：

| 调仓周期 | 口径 | RankIC 均值 | RankIC 标准差 | IC_IR | IC>0 占比 |
| :---: | :--- | :---: | :---: | :---: | :---: |
| 10 日 | 合成因子 | 10.33% | 11.56% | 0.89 | 81.20% |
| 10 日 | 行业市值中性 | 10.48% | 11.29% | 0.93 | 81.75% |
| 10 日 | 五因子中性（行业/市值/10日收益/波动/换手） | **9.54%** | 9.44% | **1.01** | **85.09%** |
| 5 日 | 合成因子 | 9.01% | 10.92% | 0.83 | 80.24% |
| 5 日 | 行业市值中性 | 9.03% | 10.59% | 0.85 | 80.58% |
| 5 日 | 五因子中性（行业/市值/5日收益/波动/换手） | **8.19%** | 8.90% | **0.92** | **83.12%** |

**分 5 层测试（单边千分之二交易成本，次日 VWAP 换仓，图表 19、图表 29）**：

| 调仓周期 | 口径 | 第 1 层年化超额 | 第 5 层年化超额 | 多空年化收益 | 多空夏普 | Top 组 IR | Top 组胜率 |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 10 日 | 合成因子 | 13.51% | -24.37% | 49.41% | 5.64 | 3.29 | 79.91% |
| 10 日 | 五因子中性 | **12.42%** | -22.33% | **44.29%** | **5.84** | **3.11** | **77.23%** |
| 5 日 | 合成因子 | 13.07% | -32.18% | 65.90% | 7.22 | 3.02 | 73.66% |
| 5 日 | 五因子中性 | **11.36%** | -29.31% | **57.01%** | **7.28** | **2.70** | **68.39%** |

> 不计交易成本时（图表 18、28），10 日五因子中性 Top 组年化超额 18.50%（IR 4.76），5 日五因子中性 Top 组年化超额 23.03%（IR 5.69）。

**行业市值中性中证 500 增强策略（单边千二成本，图表 22、图表 32）**：
- **10 日调仓**（双边换手约 58%）：偏离上限 0.5% / 1% / 1.5% / 2% 对应年化超额收益率 **15.67% / 16.38% / 16.45% / 16.63%**，IR **2.99 / 2.72 / 2.49 / 2.36**，超额最大回撤 **7.37% / 8.06% / 8.64% / 9.27%**，月胜率 75.45%~71.16%（同期中证 500 年化 1.83%、夏普 0.07）。
- **5 日调仓**（双边换手上限 30%，实测约 30.7%）：偏离上限 0.5% / 1% 对应年化超额收益率 **17.23% / 17.55%**，IR **3.30 / 2.92**，超额最大回撤 **7.64% / 8.65%**，月胜率 **77.95% / 76.07%**。

### 2.5 SHAP 可解释性核心发现（2020-01 模型，图表 24–25、34–35）

- **10 日调仓 Top-5**：
  1. `BN(ts_corr(low, return1, 10))`（**正向**：低值偏蓝在左、高值偏红在右）
  2. `BN(ts_corr(high, return1, 10))`（**负向**：红左蓝右）
  3. `BN(ts_std(free_turn, 10))`（**负向**：高换手率波动惩罚显著）
  4. `BN(ts_zscore(low, 10))`（**负向**）
  5. `BN(ts_min(BN(ts_corr(high, return1, 10)), 3))`（**负向**）
- **5 日调仓 Top-5**：`BN(ts_corr(low, return1, 10))`（正向）、`BN(ts_corr(high, return1, 10))`（负向）、`BN(ts_max(BN(ts_zscore(high, 10)), 3))`、`delay(BN(ts_corr(low, return1, 10)), 20)`、`BN(ts_std(free_turn, 10))`（负向）。

### 2.6 社区 PyTorch 代码仓（`Huatai-AlphaNet`）审计发现

对该第三方复现仓（数据区间 `2011-01-31 ~ 2024-12-31`，窗口样本形状 `(930008, 9, 30)`，仅跑通前 7 轮滚动测试）的源码审计发现 **4 处影响实证结果的关键缺陷**（其 notebook 输出的测试期 Mean RankIC 仅在 `-2.17% ~ +2.63%` 徘徊，不可与原研报混淆）：

1. **`ts_decaylinear` 权重方向反置**：`weights = torch.arange(d, 0, -1)` 将最大权重 $d$ 赋给窗口最旧一日 `index=0`，而非最新一日 `index=-1`。
2. **`ts_corr` 分母偏差**：分子 `cov = ((x-x_mean)*(y-y_mean)).sum(dim=3)` 未除以 `d-1`，而分母 `torch.std` 默认 `unbiased=True` 除以 `sqrt(d-1)`，导致输出被放大 $(d-1)$ 倍（幸有后续 BN 缩放部分抵消）。
3. **标签定义错误**：`AlphaNet_Dataprocessing_v1_2.ipynb` 中 `y.append(df.iloc[i+40]['return1'])` 取的是窗口结束后第 10 天的 **单日** 收益率，而非未来 10 日累计收益率。
4. **回测推理遗漏标准化且取负号**：`AlphaNet_v1_backtest.ipynb` 的 `compute_RankIC` 未调用 `train_scaler.transform` 直接传入原始 `X`，且 `y_preds = -model(...)` 手动取反。

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：原生适配（`native`）。端到端框架直接消费日频 OHLCV + VWAP + 换手率，无需维护庞大人工因子池；但实盘需注意 (a) 修复上述标签与算子实现、(b) 用横截面 RankNorm/MAD 去极值替代全训练期 `StandardScaler` 以防范跨期量纲漂移、(c) 多随机种子集成（≥10 模型）平抑神经网络方差。SHAP 析出的 4 个单算子可立即并入线性/GBDT 因子库检验正交增量。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - **可直接用于分钟/日频 CTA**：输入矩阵完全只需 OHLCV + 成交额/VWAP + 持仓量（替代 `free_turn`），可直接改造为截面多品种排序或时序多空预测网络（注意把 `ts_corr(low, return1, 10)` 与 `ts_corr(high, return1, 10)` 迁移到日频或 15m/60m bar 检验品种差异）。
  - **可用 500ms 五档快照近似替代 L3**：若将 AlphaNet 下沉至日内 5s/30s/1m bar，可直接用快照聚合的中间价/买卖一价/盘口量失衡/成交量构造 9~15 通道“数据图片”，无需 L3 逐笔数据。
  - **依赖逐笔委托无法直接复现**：本文本身不依赖逐笔委托数据（`price_daily_ohlcv`），无 L3 阻塞项。
- **高频做市/执行（`hft_maker`）**：不建议直接在线推理 702 维全连接网络做微秒级报价；可将轻量化的 `ts_corr(low, r)`、`ts_corr(high, r)` 与 `ts_zscore(low)` 等滚动算子改为 O(1) 增量更新的状态变量（如指数衰减均值/协方差），用于秒~分钟级的短周期公平价偏移（skew）或挂撤单择时信号，配合库存控制项使用。
- **可直接落地的候选因子/信号表达式清单**：
  1. `ts_corr(low, return1, 10)`（方向 `+1`，原研报 10d/5d SHAP 第 1）
  2. `ts_corr(high, return1, 10)`（方向 `-1`，原研报 10d/5d SHAP 第 2）
  3. `ts_stddev(free_turn, 10)`（方向 `-1`，原研报 10d SHAP 第 3 / 5d 第 5）
  4. `ts_zscore(low, 10)` = `ts_mean(low, 10) / ts_stddev(low, 10)`（方向 `-1`，原研报 10d SHAP 第 4）
  5. `AlphaNet-v1` 双路径端到端网络（修补后 PyTorch 实现，推荐多种子集成 + 截面标签标准化）
