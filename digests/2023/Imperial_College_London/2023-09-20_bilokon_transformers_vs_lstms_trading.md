---
schema_version: '2.0'
doc_id: arxiv_2309_11400
title: Transformers versus LSTMs for electronic trading
source_type: academic_paper
institution: Imperial_College_London
institution_type: academic
source_channel: arXiv q-fin.TR
series: LOB Deep Learning Benchmark
authors:
- Paul Bilokon
- Yitao Qiu
report_date: '2023-09-20'
year: '2023'
publish_date: '2023-09-20'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- fx_crypto
applicable_assets:
- fx_crypto
- futures_commodity
- futures_index
- futures_treasury
- equity
- etf_lof
migration_matrix:
  cn_equity: approx_500ms
  futures_commodity: approx_500ms
  futures_index: approx_500ms
  futures_treasury: approx_500ms
  etf_lof: approx_500ms
  convertible_bond: approx_500ms
  options: unassessed
research_domain: ai_ml_infrastructure
strategy_tracks:
- hft_market_making_lob
- dl_rl_gp_mining
economic_l1:
- ml_composite_meta
- liquidity_microstructure
economic_l2:
- dl_sequence_embedding
- lob_imbalance_depth
input_freq: snapshot_500ms
holding_horizon: ultra_hft_sec
data_tiers:
- l2_orderbook_snapshot
reproducibility: needs_feature_eng
methodology:
- deep_learning
- signal_processing
kb_status: tier1_verified
external_report_ids:
- arXiv:2309.11400v1
source_url: https://arxiv.org/abs/2309.11400
digest_rel_path: digests/2023/Imperial_College_London/2023-09-20_bilokon_transformers_vs_lstms_trading.md
abstract: 本文基于 Binance 交易所 10 档高频限价订单簿（LOB）快照数据（平均 tick 间隔约 0.1s），在三类电子交易预测任务上系统对比了 LSTM 系（LSTM/DeepLOB/DeepLOB-Seq2Seq/DeepLOB-Attention/本文提出之 DLSTM）与 Transformer 系（Vanilla Transformer/Informer/Reformer/Autoformer/FEDformer）：（1）绝对中间价预测中，FEDformer/Autoformer 的 MSE 比 LSTM 低 11%–24%，但换算为价差后所有模型样本外 R² 均为负（-0.189 至 -137.322），毫无交易价值；（2）中间价差分回归中，经典 LSTM 在预测步长 5–15 达到最高约 11.5% 的样本外 R²，显著优于 Transformer 系；（3）中间价三分类涨跌预测中，作者将 Autoformer 时序分解块（移动平均趋势+残差）嵌入双分支 LSTM 构建 DLSTM，在 k=20/30/50/100 四个窗口上全部夺冠（准确率 73.10%/70.61%/67.45%/63.73%），且在 0.002%（0.2 bps）手续费模拟交易下全面领先（k=20 时 CPR 3.039、夏普 19.962），推理耗时仅 4.4ms（193.9k 参数），远优于 Autoformer 的 75.2ms（10.64M 参数）。
---

# 电子交易中的 Transformer 与 LSTM 对比研究（Transformers versus LSTMs for Electronic Trading）

## 1. 元数据与原件溯源

- **论文标题**: *Transformers versus LSTMs for electronic trading*
- **作者**: Paul Bilokon, Yitao Qiu（Department of Computing, Imperial College London）
- **机构**: `Imperial_College_London`（学术机构 / `academic`）
- **发布日期**: `2023-09-20`（首页标注 `arXiv:2309.11400v1 [q-fin.TR] 20 Sep 2023`；标题页日期 `September 21, 2023`）
- **官方链接**: [https://arxiv.org/abs/2309.11400](https://arxiv.org/abs/2309.11400)
- **原始文件与核验方式**: `Research_KB/raw_sources/github/track_a/CTA-Quant-Papers/66_Transformers_vs_LSTMs_Trading_Bilokon2023.pdf`（39 页）；经 `pdftotext -layout` 全文提取并核验 Tables 1–8 与全部核心公式。
- **数据集与硬件**: 通过 `cryptofeed` + `kdb+tick` 采集 Binance 10 档 LOB 快照（非逐笔委托 MBO，平均间隔 ~0.1s）：
  - **Task 1（BTC-USDT, 2022-07-15）**: 1 天，863,397 ticks（70%/10%/20% 划分）；
  - **Task 2（BTC-USDT, 2022-07-03 至 07-06）**: 4 天，3,432,211 ticks（80%/10%/10% 划分）；
  - **Task 3（ETH-USDT, 2022-07-03 至 07-14）**: 12 天，10,255,144 ticks（前 6 天训练 / 中 3 天验证 / 后 3 天测试；Fig. 19 手续费夏普扫描扩至 2022-07-13 至 07-24）。
  - 训练硬件：Task 1–2 用 RTX A5000 (24GB)，效率对比用 RTX 3090 (24GB)；原文未公开自研 DLSTM 代码仓库（基线引用 Autoformer/FEDformer/DeepLOB/DLinear 开源仓）。
- **重要原件笔误提醒**: ① Eq. (11) 标签不等号与涨跌语义写反；② Table 1 正文引用 `336` 步时误用了 `720` 步的数值（`0.771→0.608`、`0.771→0.643`）；③ Table 4 中 `k=50` 的 LSTM 行与 Table 3 中 `k=20` 的 LSTM 行数值完全重复（疑为复制粘贴笔误）；④ 模拟交易假定按中间价成交、无冲击成本，且仅测试 `0.002%`（0.2 bps）极低手续费，故绝对年化夏普虚高（只应看相对排序）。

---

## 2. 核心逻辑与精确数学公式

### 2.1 输入特征定义与三类预测任务（Eqs. 1–11）

10 档限价订单簿快照（无逐笔订单 ID/撤单队列）：

$$
x_t = \left[p_{i,t}^{\text{ask}},\, v_{i,t}^{\text{ask}},\, p_{i,t}^{\text{bid}},\, v_{i,t}^{\text{bid}}\right]_{i=1}^{10} \in \mathbb{R}^{40}, \qquad p_t^{\text{mid}} = \frac{p_{1,t}^{\text{ask}} + p_{1,t}^{\text{bid}}}{2}
$$

- **Task 1（绝对中间价预测）**: 输入含 $p_t^{\text{mid}}$（$\mathbb{R}^{41}$），预测未来 $k\in\{96,192,336,720\}$ 步绝对价 $p_{t+\tau}^{\text{mid}}$，采用 z-score 标准化（仅训练集均值/方差）。
- **Task 2（中间价差分回归）**: 直接回归 $d_{t+\tau} = p_{t+\tau}^{\text{mid}} - p_t^{\text{mid}}$（输入窗口 $L_x=100$，输出 $k=100$ 步）。*注：因差分序列近似平稳，Autoformer/FEDformer 的时序分解模块失效，故未纳入该任务对比。*
- **Task 3（中间价三分类涨跌预测，Tsantekidis / Zhang 平滑标签）**:

$$
m_-(t) = \frac{1}{k}\sum_{i=0}^{k-1} p_{t-i}^{\text{mid}}, \qquad m_+(t) = \frac{1}{k}\sum_{i=1}^{k} p_{t+i}^{\text{mid}}, \qquad l_t = \frac{m_+(t) - m_-(t)}{m_-(t)}
$$

> *原件 Eq. (8)–(9) 下标印为 $p_{t-k}^{\text{mid}}/p_{t+k}^{\text{mid}}$ 且 `i=0..k`，上式按其语义修正记号。* 分类阈值 $\delta$（单位 $10^{-4}$，Table 8）按类别大致均衡设定：$k=20 \Rightarrow \delta=0.17$，$k=30 \Rightarrow \delta=0.3$，$k=50 \Rightarrow \delta=0.6$，$k=100 \Rightarrow \delta=0.92$（三分类：$l_t > \delta$ 上涨、`[−δ, δ]` 平稳、$l_t < -\delta$ 下跌；*注：原件 Eq. 11 将 0=fall 与 2=rise 的不等号写反*）。

### 2.2 DLSTM 架构与 Transformer 分类适配（Eq. 36, Sec. 5.3.1–5.3.2）

- **DLSTM（Decomposition + LSTM）**: 受 DLinear 与 Autoformer 启发，先用带 Padding 的移动平均池化将输入序列 $X_T$ 分解为趋势项与残差项：
  $$
  X_t = \text{AvgPool}\!\left(\text{Padding}(X_T)\right), \qquad X_r = X_T - X_t
  $$
  分别送入两条独立 LSTM 分支提取隐藏状态 $H_t, H_r$，求和后经 Linear + Softmax 输出三分类概率。采用 Cross-Entropy 损失、batch=64、Adam lr=$10^{-4}$、10 epochs 早停。
- **Transformer 分类适配**: 将完整预测序列（而非仅末步预测）输入 Linear + Softmax，以充分利用 DMS 多步预测与平滑标签的双侧窗口信息。

### 2.3 模拟交易评估指标（Eqs. 37–38）

信号为 2 做多、0 做空（单向持仓直至反向信号），加入 `t + 5` ticks 延迟，按中间价、单次 $\mu=1$ 单位成交：

$$
\text{CPR} = \sum_{t} s_t \cdot \mu \cdot \left(p_{t,\text{holding}}^{\text{mid}} - p_{t,\text{settlement}}^{\text{mid}}\right), \qquad \text{SR} = \sqrt{365}\cdot \frac{\text{Mean}(\text{daily CPR})}{\text{Std}(\text{daily CPR})}
$$

---

## 3. 实证指标与结论

### 3.1 Task 1：绝对中间价预测与负样本外 $R^2$（Tables 1–2）

- **误差指标（Table 1，MSE 单位 $10^{-2}$ / MAE 单位 $10^{-1}$）**:
  - `k=96`: FEDformer MSE `0.0793`（比 LSTM `0.104` 低 24%）、Autoformer `0.0926`（低 11%）、Informer `1.411`、Reformer `2.186`、Transformer `2.836`。
  - `k=720`: FEDformer `0.608`（比 LSTM `0.771` 低 21%）、Autoformer `0.643`（低 16%）、Reformer 爆表至 `72.57`。
- **致命结论——换算价差后样本外 $R^2$ 全部为负（Table 2）**: 所有模型在 $k\in\{96,192,336,720\}$ 下均 $<0$（FEDformer `-0.189` 至 `-0.364`，Autoformer `-0.521` 至 `-1.032`，LSTM `-0.414` 至 `-0.946`，Transformer 最差 `-87.899`，Reformer 最差 `-137.322`），说明**低 MSE/MAE 具严重误导性，绝对价预测无法用于交易**。

### 3.2 Task 2：中间价差分回归（Sec. 5.2.2, Fig. 12）

- 经典 **LSTM 表现最优**，在预测步长 `5–15` ticks 达到最高约 **`11.5%`** 的样本外 $R^2$；CNN-LSTM（DeepLOB 回归版）与之相近；Informer、Reformer、Vanilla Transformer 均明显弱于 LSTM。

### 3.3 Task 3：三分类涨跌预测精度（Tables 3–4）

| 模型 | k=20 Acc / F1 | k=30 Acc / F1 | k=50 Acc / F1 | k=100 Acc / F1 |
| :--- | ---: | ---: | ---: | ---: |
| MLP | 61.58 / 61.47 | 59.19 / 58.48 | 55.65 / 54.98 | 57.03 / 56.01 |
| LSTM | 62.77 / 62.78 | 60.64 / 60.45 | 62.77* / 62.78* | 53.49 / 52.36 |
| DeepLOB | 70.29 / 70.24 | 67.23 / 67.15 | 63.32 / 63.37 | 58.12 / 57.86 |
| DeepLOB-Seq2Seq | 70.40 / 70.37 | 67.56 / 67.49 | 63.62 / 63.59 | 58.30 / 57.77 |
| DeepLOB-Attention | 70.04 / 70.01 | 67.21 / 66.96 | 64.05 / 63.94 | 59.16 / 58.50 |
| Autoformer | 68.89 / 68.91 | 67.93 / 67.77 | 60.17 / 58.40 | 59.18 / 57.83 |
| FEDformer | 65.37 / 65.20 | 66.57 / 65.83 | 63.46 / 62.52 | 57.97 / 54.14 |
| Informer | 68.71 / 68.71 | 65.41 / 65.13 | 61.76 / 61.55 | 56.11 / 55.81 |
| Reformer | 68.01 / 67.95 | 64.28 / 64.06 | 60.43 / 60.37 | 54.92 / 54.47 |
| Vanilla Transformer | 67.80 / 67.77 | 64.25 / 64.13 | 59.51 / 59.46 | 55.42 / 54.72 |
| **DLSTM（本文）** | **73.10 / 73.11** | **70.61 / 70.59** | **67.45 / 67.59** | **63.73 / 63.05** |

*注：标 `*` 处为原件 Table 4 印刷值（与 Table 3 的 k=20 LSTM 行完全相同，疑为原件笔误）。*

### 3.4 模拟交易与推理效率（Tables 5–7）

- **零手续费模拟（Table 5，3 天测试集）**: LSTM 系与 Transformer 均产生极高理论收益（如 `k=20`: LSTM CPR `15.396`/SR `51.489`，DLSTM `14.966`/SR `46.949`，Transformer `14.553`/SR `59.995`，DeepLOB `13.859`/SR `56.094`，Autoformer `9.942`/SR `32.688`）。
- **0.002%（0.2 bps）手续费模拟（Table 6）**: **DLSTM 在全部 4 个窗口全面第一**：
  - `k=20`: **DLSTM `3.039` / SR `19.962`** vs LSTM `2.102`/`15.160`, DeepLOB `1.964`/`15.082`, Transformer `1.860`/`13.894`, Autoformer `0.189`/`-8.704`。
  - `k=100`: **DLSTM `1.180` / SR `9.811`** vs DeepLOB `0.823`/`7.993`, LSTM `0.778`/`6.014`, Transformer `0.118`/`-23.496`, Autoformer `-0.061`/`-14.835`。
- **计算与部署效率（Table 7，RTX 3090）**:

| 模型 | MACs | 参数量 | 单步推理耗时 | 显存占用 | 理论复杂度（时间 / 空间） |
| :--- | ---: | ---: | ---: | ---: | :--- |
| **DLSTM** | **6.72 M** | **193.9 k** | **4.4 ms** | **1,404 MiB** | $O(L)$ / $O(L)$ |
| DeepLOB | 36.42 M | 143.91 k | 6.3 ms | 2,250 MiB | $O(L)$ / $O(L)$ |
| Transformer | 1.25 G | 10.64 M | 17.7 ms | 3,534 MiB | $O(L^2)$ / $O(L^2)$ |
| Informer | 1.15 G | 11.43 M | 22.1 ms | 4,361 MiB | $O(L\log L)$ / $O(L\log L)$ |
| Reformer | 1.17 G | 5.84 M | 23.6 ms | 4,966 MiB | $O(L\log L)$ / $O(L^2)$ |
| FEDformer | 1.25 G | 16.47 M | 38.3 ms | 3,556 MiB | $O(L)$ / $O(L)$ |
| Autoformer | 1.25 G | 10.64 M | 75.2 ms | 5,394 MiB | $O(L)$ / $O(L)$ |

*尽管 Autoformer/FEDformer 理论复杂度为 $O(L)$，实测耗时反而比 Vanilla Transformer 慢 2–4 倍，且单次训练超过 12 小时。*

---

## 4. 跨资产与国内商品/股指/国债期货及 HFT 迁移评估

### 4.1 A 股低频/中频 (`Ashare_LFT`)
- `approx_500ms`：核心输入仅依赖 L2 盘口价量快照（**不依赖 L3 逐笔委托队列**）。可将 3s 快照（$R^{40}$）用于日内 T0/打板/开盘微观信号，或将 DLSTM 双分支趋势+残差分解结构直接迁移至 **1min/日频横截面多特征序列预测**（注意评估指标必须用收益率 $R^2$ 或 IC，严禁用绝对价格 MSE）。

### 4.2 国内期货（`Futures`：商品 / 股指 / 国债）
- **不可直接用于分钟/日频原样复现**（需重训与重新标定阈值 $\delta$）。
- **可用 500ms 五档快照近似替代（`approx_500ms`）**: 国内商品/股指/国债期货主力合约普遍具备 **500ms 5 档盘口快照**（特征维度 $R^{20}$ 或含中间价 $R^{21}$），完全匹配本文输入范式（无 L3 逐笔委托依赖）。建议：
  1. 严格重设 `mid-price` 成交假设为**吃单买一/卖一（含滑点）+ 实际交易所手续费**（原文 0.2 bps 远低于国内股指/多数商品 taker 费率，需转向 maker 挂单或拉长预测步长至 $k\ge 50$–$100$）。
  2. 股指（IF/IC/IM）与国债（T/TL）跳动较平稳、流动性连续，DLSTM 的 $O(L)$ 推理耗时（4.4 ms，若改 C++/ONNX 可压至微秒级）极适合作高频择时信号源。
- **依赖 L3 逐笔数据受阻**: **无**。原文全程基于快照 LOB。

### 4.3 高频做市/执行 (`hft_maker`)
- **状态变量映射**: DLSTM 输出的 3 分类后验概率差 $\alpha_t = P(\text{rise}) - P(\text{fall})$ 可直接作为 Avellaneda-Stoikov / GLFT 做市框架中的短周期公允价漂移修正项（$\hat{p}_t^{\text{micro}} = p_t^{\text{mid}} + \gamma \alpha_t$）。
- **延迟与撤单控制**: 原文推理 4.4 ms（PyTorch GPU）配合 500ms 期货切片绰绰有余，但仍须注意 Binance ~0.1s 异步 tick 与国内固定 500ms 切片的差异；应设置概率滞后/置信度阈值以减少频繁撤改单导致的反向选择与申报费惩罚。

---

## 5. 衍生因子/模型卡片清单

已写入 `raw_sources/github/staging/wave_g8_c.jsonl`（共 **3 张**结构化卡片）：
1. `KB_arxiv_2309_11400_01_DLSTM_LOB_CLS` — DLSTM 时序分解双分支 LOB 涨跌预测模型
2. `KB_arxiv_2309_11400_02_LOB_SMOOTH_LABEL` — 盘口平滑中间价变动率标签（$l_t$）
3. `KB_arxiv_2309_11400_03_LSTM_MIDDIFF_REG` — LSTM 中间价差分回归短期 Alpha 信号
