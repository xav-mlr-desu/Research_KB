---
schema_version: '2.0'
doc_id: arxiv_2306_13661
title: 基于深度多任务学习的时序动量组合构建与 QuantsPlaybook 代码交叉审计（MTL-TSMOM）
source_type: academic_paper
institution: SUTD_Singapore
institution_type: academic
source_channel: arXiv / Expert Systems with Applications (Preprint)
series: Deep Multi-Task Portfolio Construction
authors:
- Joel Ong
- Dorien Herremans
report_date: '2023-06-08'
year: '2023'
publish_date: '2023-06-08'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- futures_commodity
- futures_index
- futures_treasury
- fx_crypto
applicable_assets:
- futures_commodity
- futures_index
- futures_treasury
- etf_lof
- equity
- fx_crypto
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: ai_ml_infrastructure
strategy_tracks:
- cta_trend_momentum
- dl_rl_gp_mining
economic_l1:
- ml_composite_meta
- momentum_trend
- volatility_higher_moments
economic_l2:
- dl_sequence_embedding
- ts_momentum
- realized_vol_idiosyncratic
- range_amplitude
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- deep_learning
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- arXiv:2306.13661v1
source_url: https://arxiv.org/abs/2306.13661
digest_rel_path: digests/2023/SUTD_Singapore/2023-06-08_arxiv_2306_13661_mtl_tsmom_portfolio_construction.md
abstract: 提出硬参数共享的深度多任务学习框架 MTL-TSMOM：共享 LSTM 编码器同时服务主任务（端到端输出连续期货组合权重，优化含 3 bps 换手惩罚的负夏普比率）与 5 个辅助任务（预测 21 日前瞻已实现波动率：CTC、Parkinson、Garman-Klass、Rogers-Satchell、Yang-Zhang，优化负皮尔逊相关系数），联合损失 L_total = μ L_main + λ Σ L_aux,h（μ=λ=0.5）。在 1990–2020 年 78 个 Stevens 连续期货合约（向后比例复权，2000–2020 共 21 年扩展窗口样本外，扣除 3 bps 成本并缩放至 10% 目标波动率）回测中，MTL-TSMOM 净年化收益 7.90%、夏普 0.81、Sortino 1.20、MDD -21.00%（回撤恢复仅 42 个交易日 vs TSMOM 385 日），优于 TSMOM（5.54%/夏普 0.59）与 CTA-MOM（1.66%/夏普 0.21）；消融证明五辅助任务联合训练（7.90%/夏普 0.81）优于无辅助任务（6.63%/夏普 0.69，MDD -36.54%），但部分单辅助任务（Parkinson 0.50、RS 0.57）反而劣化。交叉审计 QuantsPlaybook/D-组合优化/MLT_TSMOM 复现代码发现 10 项实质性偏差与 Bug（含 LSTM 序列维度错误、21 日标签前视泄漏、510880/518880 标的误标、Yang-Zhang 公式错位、辅助头标签错位、未恢复最佳权重及测试期随机 h0/c0 等），禁止直接复用该仓代码。
---

# 基于深度多任务学习的时序动量组合构建与 QuantsPlaybook 代码交叉审计（MTL-TSMOM）

## 1. 元数据与来源说明

- **论文标题**：Constructing Time-Series Momentum Portfolios with Deep Multi-Task Learning
- **作者**：Joel Ong, Dorien Herremans
- **机构**：Singapore University of Technology and Design (SUTD), Singapore
- **版本与日期**：`arXiv:2306.13661v1 [q-fin.CP]`, 2023-06-08（预印本标注 accepted to *Expert Systems with Applications*, June 27, 2023；共 26 页）
- **原始论文 PDF**：`18_Constructing_TSMOM_Portfolios_Ong2023.pdf`；作者官方仓库：`https://github.com/joelowj/mtl-tsmom`
- **arXiv 链接**：`https://arxiv.org/abs/2306.13661`
- **交叉审计代码**：`/home/xav/project/Research_KB/raw_sources/github/track_b/QuantsPlaybook/D-组合优化/MLT_TSMOM/`（完整审阅 `README.md`、`get_data.py`、`src/{core,data_processor,general,module,optimize_multi_model,utils}.py`、`mlt_tsmom.ipynb` 与 `data/hfq_price.csv`）
- **核验方式**：全文 `pdftotext -layout` 精读 + 第 10、15、16 页 `read_file` `page_image` 目视核验（式 8–9、Table 2–3）+ 逐行代码审计与 NumPy 张量维度复核。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 硬参数共享 MTL 架构与联合损失（Section 3，式 1–8）

传统 TSMOM 将趋势信号 $\mathrm{sgn}(r_{t-252,t}^i)$ 与事前波动率估计 $\sigma_t^i$ 独立建模。本文使用共享 **LSTM 编码器** 提取联合时序表征，再分叉至：
- **1 个主任务 FFN 头**：直接输出资产权重 $w_{t-1,t}^i$，含单边交易成本 $\tau = 3\text{ bps}$ 的组合净收益（式 5）：
  $$r_{t,t+1}^{\rho} = \frac{\sigma_{\mathrm{tgt}}}{S_t}\sum_{i=1}^{S_t} \left(w_{t-1,t}^i r_{t,t+1}^i - \tau \left|w_{t-1,t}^i - w_{t-2,t-1}^i\right|\right)$$
  主任务损失（负夏普比率，式 6）：$\mathcal{L}_{\mathrm{Sharpe\ Ratio}} = -\mathbb{E}[r^{\rho}] / \sigma_{r^{\rho}}$。
- **5 个辅助任务 FFN 头**：联合预测各资产未来 **21 个交易日** 的前瞻已实现波动率（5 种估计量）：
  1. Close-to-close ($\sigma_{\mathrm{ctc}}$)
  2. Parkinson ($\sigma_{\mathrm{p}}$, 1980)
  3. Garman-Klass ($\sigma_{\mathrm{gk}}$, 1980)
  4. Rogers-Satchell ($\sigma_{\mathrm{rs}}$, 1991)
  5. Yang-Zhang ($\sigma_{\mathrm{yz}}$, 2000)
  各辅助任务优化负皮尔逊相关系数（式 7）：$\mathcal{L}_{\mathrm{corr}(y,\hat{y})} = -\frac{S_{y,\hat{y}}}{S_y \cdot S_{\hat{y}}}$。
- **总损失函数（式 8，目视核验自 PDF p.10）**：$\mu = \lambda = 0.5$：
  $$\mathcal{L}_{\mathrm{total}} = \mu \mathcal{L}_{\mathrm{main}} + \lambda \sum_{h \in H} \mathcal{L}_{\mathrm{aux},h} = -\mu\frac{\mathbb{E}[r^{\rho}]}{\sigma_{r^{\rho}}} + \lambda \sum_{h \in H}\left(-\frac{S_{y_h,\hat{y}_h}}{S_{y_h}\cdot S_{\hat{y}_h}}\right)$$

### 2.2 数据集与特征工程（Section 4，式 9–10）

- **资产池**：Nasdaq Data Link 的 Stevens Continuous Futures 数据源 **78 个连续期货合约**（1990–2020，向后比例复权，覆盖商品/FX/固定收益/股指）。
- **15 维输入特征**（均使用 **21 日滑动窗口 Z-score 标准化**以应对非平稳性）：
  - **5 个对数收益**（式 9）：$r_{t-d,t}^i = \ln(P_t^i / P_{t-d}^i)$，$d \in \{1, 21, 63, 126, 252\}$（结算价）；
  - **5 个年化已实现波动率**（式 10）：$\mathrm{RV}_{t-N,t}^i = \sqrt{\frac{252}{N}\sum_{n=1}^N (r_{t-n,t-n+1}^i)^2}$，$N \in \{5, 21, 63, 126, 252\}$；
  - **5 个波动率之波动率（vol of vol）**：对上述 5 个 RV 序列各按固定 21 日窗口再次套用式 (10)。
- **滚动回测设置**：每年从头重训（expanding window，共 21 轮，测试期 2000–2020），训练集末 20% 作验证集；Adam 优化器、最多 200 epoch、early stopping patience = 25、网格搜索超参（Table 1：LSTM/MLP 层数 1–4、隐藏单元 `{32, 64, 126, 252}`[注：原文笔误 `126` 应为 `128`、max grad norm `{0.01, 0.1, 0.}`]、Dropout `{0.05..0.20}`、LR `{1e-4..1e-1}`）。

### 2.3 核验后的实证绩效与消融研究（2000–2020，净收益 3 bps，10% 波动缩放）

**1. 主实验对比（目视核验自 PDF p.15 Table 2）**

| 指标 | TSMOM (12M) | CTA-MOM (Baz 2015) | **MTL-TSMOM** |
|---|---:|---:|---:|
| 年化收益 (%) | 5.54 | 1.66 | **7.90** |
| 年化夏普比率 | 0.59 | 0.21 | **0.81** |
| 年化 Sortino 比率 | 0.83 | 0.31 | **1.20** |
| 收益回撤比 (Ret/MDD) | 0.28 | 0.04 | **0.38** |
| 最大回撤 (%) | **-19.88** | -41.63 | -21.00 |
| 最大回撤持续期（交易日） | 432 | 3066 | **103** |
| 最大回撤恢复期（交易日） | 385 | N.A. | **42** |
| 正收益占比 (%) | **53.44** | 51.44 | 51.62 |

- **危机保护与低相关性**（Section 5.3 & Fig 4–5）：与 US MSCI 总收益指数的 252 日滚动相关性稳定在 **`[-0.24, 0.28]`**（显著窄于基准的 `[-0.77, 0.81]`）；在 2008 GFC 与 2020 新冠崩盘期分别跑赢 US MSCI **57%** 与 **34.4%**。

**2. 辅助任务消融实验（目视核验自 PDF p.16 Table 3）**

| 辅助任务配置 | 年化收益 (%) | 夏普比率 | Sortino 比率 | 最大回撤 (%) |
|---|---:|---:|---:|---:|
| None（无辅助任务） | 6.63 | 0.69 | 1.02 | -36.54 |
| Close-to-close | 6.85 | 0.71 | 1.05 | -21.30 |
| Parkinson | 4.61 | 0.50 | 0.74 | -38.20 |
| Garman-Klass | 6.67 | 0.70 | 1.03 | -34.82 |
| Rogers-Satchell | 5.32 | 0.57 | 0.85 | **-18.69** |
| Yang-Zhang | 7.03 | 0.73 | 1.08 | -25.66 |
| **MTL-TSMOM (All 5)** | **7.90** | **0.81** | **1.20** | -21.00 |

> **关键洞察**：并非每个单辅助任务都带来正迁移（`Parkinson`/`RS` 反而拖累夏普），但五类前瞻波动率共同训练在收益、夏普、Sortino 与回撤之间达成全面最优。

### 2.4 QuantsPlaybook `MLT_TSMOM` 复现代码交叉审计报告（严重失真警告）

对 `QuantsPlaybook/D-组合优化/MLT_TSMOM/` 逐行审阅发现，该复现将标的改为 4 只 A 股 ETF 后引入了 **10 项实质性偏差与 Bug**，Notebook Cell 12 展示的指标（`MTL_TSMOM`: 年化收益 `6.09%`, 夏普 `1.036`, Sortino `1.555`, MDD `-6.07%`, 年化波动 `5.87%` vs `Benchmark`: 年化收益 `9.57%`, 夏普 `0.617`, MDD `-22.13%`）**不可采信，禁止直接用于生产**：

| # | 位置 | 缺陷类别 | 精确代码证据与后果 |
|---|---|---|---|
| 1 | `get_data.py:18` vs `README.md` / nb Cell 3 | **标的错配** | 文档声称使用黄金 ETF `518880.SH`，但代码与 `data/hfq_price.csv` 实际抓取的是**红利 ETF `510880.SH`**（其余三只为 `510300.SH`, `513100.SH`, `159915.SZ`）。 |
| 2 | `data_processor.py:173-177` & `:88-93` | **21 日标签前视泄漏** | `auxiliary_fields` 使用 `shift(-21)`、`OTO` 使用 `shift(-2)`，而 `TimeSeriesSplit(gap=0, test_size=1)` 未设间隔（purge gap），导致训练/验证集末尾 21 天的未来波动率标签**直接覆盖验证集与测试日**。 |
| 3 | `utils.py:37-44` & `module.py:114-129` | **LSTM 维度根本错误** | `trans2tensor` 按 `dim=1` 堆叠输出形状为 `(T, N=4, F=15)`，但 `nn.LSTM(..., batch_first=True)` 将**交易日 `T` 当作 batch、将按代码字典序排列的 4 只 ETF (`159915, 510300, 510880, 513100`) 当作时间序列 `seq_len=4`**！模型完全未沿时间维度建模。 |
| 4 | `module.py:67-71` | **策略性质篡改** | `MainTaskNN` 末尾强行加 `Softmax(dim=1)`（跨资产维），把多空波动率目标 TSMOM 变成了**纯多头满仓（$\sum w_i = 1$）轮动**，与论文完全不同。 |
| 5 | `module.py:125-128` | **推理期随机噪声** | `LSTMEncoder.forward` 每次前向（含 `eval()`/`predict_data()`）均用 `torch.randn` 随机初始化 `(h0, c0)`，导致回测预测结果不可复现。 |
| 6 | `general.py:161-162` | **Yang-Zhang 公式错位** | `std_co = np.log(cprice[1:] / oprice[:-1]).var(ddof=1) * k` 错误地用**昨日开盘价**，Yang-Zhang 标准开盘至收盘项应为**当日** `ln(C_t / O_t)`。 |
| 7 | `data_processor.py:128-140` & `module.py:179-186` | **5 个辅助头标签全部错位** | `preparer_data` 在 `YangZhang_21` 后追加 `Vr_21`，`get_multi_cols` 保留 DataFrame 列序，导致 `auxiliary` 顺序为 `[Parkinson, GK, RS, YZ, CTC]`，而 `module.py` 堆叠顺序为 `[CTC, Parkinson, GK, RS, YZ]`——五个头语义整体左移一位。 |
| 8 | `general.py:66-101` & `:34-43` | **损失权重严重失衡** | (a) `calc_corrcoef` 注释称 `(T, H, N)` 实为 `(T, N, H)`，经广播与 `diagonal().mean(dim=0).sum()` 实际算出 $-\frac{1}{H}\sum_{n,h}\rho$（经 NumPy 验证）；(b) `share_loss` 内的 `calc_sharpe_ratio` 乘以 $\sqrt{252} \approx 15.87$，使主损失相对辅助损失隐含放大约 80 倍（若对比论文式 8 未年化负夏普求和）。 |
| 9 | `general.py:324-326` & `data_processor.py:65-67` | **特征与收益口径偏移** | 特征用 `ln_return_5` 替代论文的 `ln_return_63`；vol-of-vol 用 `Raw.rolling(21).std(ddof=0)` 而非年化 RMS；`OTO` 用简单收益 `pct_change().shift(-2)` 而非 nb 声称的 `ln(Open_{t+2}/Open_{t+1})`；且回测函数 `calc_strategy_returns` **未扣 3 bps 交易成本、未缩放至 `target_vol`**。 |
| 10 | `core.py:146-189` & `optimize_multi_model.py:53-55` | **工程 Bug** | `core.py` early stopping 不保存/恢复最优权重；`fit()` 跨 924 个滚动窗口不重置模型参数且硬编码 `.cuda()`；`trans2tensor` 将前 273 天 warmup NaN 静默填 `0`；`optimize_multi_model.py` 传入错误参数名 `mpl_layers`/`mpl_dropout`（实际应为 `mlp_layers`/`mlp_dropout`），调用即报 `TypeError`。 |

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频（`Ashare_LFT`）
- **评级**：`adapt_needed`。论文原始任务为多空期货，迁入 A 股股票/ETF 时若保留 `Softmax` 满仓纯多头约束，应将其定位为**风险感知型多任务配置网络**而非 TSMOM；更推荐保留论文“**5 类前瞻波动率负相关辅助头**”的设计思想，将其移植到现有 `Alpha158` / 多因子选股 LSTM 或 GRU-Transformer 骨架上（主任务为横截面 IC/RankIC 或组合夏普，辅助任务为预测未来 20 日 CTC/GK/YZ 波动率），提升模型对高波拥挤股的自动降权能力。**切勿直接使用 QuantsPlaybook 版本**，必须修复上述 10 项问题，尤其是设置 `gap >= 21` 的 Purge 间隔与正确的 `(batch=N, seq_len=T, F)` 张量布局。

### 3.2 商品期货 / 股指期货 / 国债期货（`Futures`）
- **可直接用于分钟/日频 CTA**：**是（`direct`）**！基于论文原版架构（参考官方仓库 `joelowj/mtl-tsmom` 并核对无泄漏）可直接在国内商品/股指/国债连续主力合约池上训练。
  - **显著优势**：相比 Wood 2021 的 CPD-DMN（超过 2 bps 劣化），Ong 2023 已显式将 **3 bps 交易成本写入式 (5)**，净夏普仍达 0.81 且最大回撤恢复仅 42 个交易日，更贴合国内期货实盘摩擦；
  - **国内改进建议**：将 252 年化常数统一为实际交易日数；按品种流动性调整 $\tau$（股指/国债可设 1–2 bps，中小商品设 3–5 bps）；可将辅助任务扩展为**前瞻最大回撤或下行半方差**；可考虑在输入中加入 Wood 2021 的 GP-CPD 得分以进一步降低危机切换滞后。
- **可用 500ms 五档快照近似替代 L3**：无需 L3；日内迁移可将 OHLC range-based 波动率估计量替换为分钟 Bar 极值计算的 Parkinson/GK/YZ。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市/执行（`hft_maker`）
- **映射思路**：Hard-parameter sharing MTL 范式非常适合高频盘口模型（如 DeepLOB/Transformer 改造）：**主任务**预测未来 $k$ 秒执行方向/短期 alpha 或做市最优报价偏斜（inventory-aware PnL），**辅助任务**联合预测未来多尺度已实现波动率、价差（spread）及盘口极差（Parkinson/YZ 对应分钟/秒级高低点），共享状态向量同时编码方向动量与局部波动风险。

### 3.4 可直接落地的候选因子/信号表达式清单
1. **`MTL_TSMOM_WEIGHT`**：硬参数共享 LSTM + 5 辅助波动率头（CTC/Parkinson/GK/RS/YZ）+ 含成本惩罚夏普损失主头，直接输出权重 $w_{t-1,t}^i$（须修正 QuantsPlaybook 张量维度并设置 Purge `gap >= 21`）。
2. **`LOG_RET_ZSCORE`**：`zscore_21d(ln(close / delay(close, d)))`，$d \in \{1, 21, 63, 126, 252\}$（结算价）。
3. **`RV_AND_VOLOFVOL`**：`rv_n = sqrt((252/n) * sum(ln_ret^2, n))`，$n \in \{5, 21, 63, 126, 252\}$，以及 `vol_of_vol_n = sqrt((252/21) * sum(rv_n^2, 21))`，统一 21 日滚动 Z-score。
4. **`RANGE_VOL_AUX`（5 类波动率辅助目标集）**：CTC、Parkinson、Garman-Klass、Rogers-Satchell、Yang-Zhang（修正 `ln(C_t/O_t)` 同日口令）的 21 日前瞻值，用作任意深度组合模型的辅助风险监督信号。
