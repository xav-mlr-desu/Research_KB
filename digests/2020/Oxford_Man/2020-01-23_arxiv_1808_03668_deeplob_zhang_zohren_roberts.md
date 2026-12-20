---
schema_version: '2.0'
doc_id: arxiv_1808_03668
title: 'DeepLOB: Deep Convolutional Neural Networks for Limit Order Books'
source_type: academic_paper
institution: Oxford_Man
institution_type: academic
source_channel: arXiv
series: q-fin.CP
authors:
- Zihao Zhang
- Stefan Zohren
- Stephen Roberts
report_date: '2020-01-23'
year: '2020'
publish_date: '2020-01-23'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
applicable_assets:
- equity
- futures_commodity
- futures_index
- futures_treasury
- etf_lof
migration_matrix:
  cn_equity: approx_500ms
  futures_commodity: approx_500ms
  futures_index: approx_500ms
  futures_treasury: approx_500ms
  etf_lof: approx_500ms
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: ai_ml_infrastructure
strategy_tracks:
- hft_market_making_lob
- dl_rl_gp_mining
economic_l1:
- ml_composite_meta
- liquidity_microstructure
- momentum_trend
economic_l2:
- dl_sequence_embedding
- lob_imbalance_depth
- ts_momentum
input_freq: tick_l3
holding_horizon: ultra_hft_sec
data_tiers:
- l2_orderbook_snapshot
- l3_tick_order_trade
reproducibility: ready_formula
methodology:
- deep_learning
- time_series_signal
- signal_processing
kb_status: tier1_verified
external_report_ids:
- arXiv:1808.03668v6
source_url: https://arxiv.org/abs/1808.03668
digest_rel_path: digests/2020/Oxford_Man/2020-01-23_arxiv_1808_03668_deeplob_zhang_zohren_roberts.md
abstract: '提出面向限价订单簿（LOB）原始十档价量序列的混合深度网络 DeepLOB（约 6 万参数，单次前向推理 0.253ms）。通过带步长的空间卷积层（1x2@16 stride 1x2 ×2 与 1x10@16）自动提取跨价位微价格（micro-price）特征，再经 Inception@32 模块捕获多时间尺度动态衰减特征，最终送入 64 单元 LSTM 输出未来 k 步涨/平/跌概率。在 FI-2010 基准（Setup 2）上 k=10/20/50 准确率达 84.47%/74.85%/80.51%（F1 达 83.40%/72.82%/80.35%），全面超越同期基准；在 LSE 一年（逾 1.34 亿条）实盘数据上 5 只训练股与 5 只零样本迁移股表现几乎一致（k=20 F1: 70.15% vs 68.48%），验证了盘口特征的跨标的通用性。'
---

# DeepLOB: Deep Convolutional Neural Networks for Limit Order Books

## 1. 元数据与来源说明

| 字段 | 内容 |
| :--- | :--- |
| **原文标题** | DeepLOB: Deep Convolutional Neural Networks for Limit Order Books |
| **作者** | Zihao Zhang, Stefan Zohren, Stephen Roberts |
| **机构** | Oxford-Man Institute of Quantitative Finance, Dept. of Engineering Science, University of Oxford（`Oxford_Man`） |
| **版本与日期** | `arXiv:1808.03668v6 [q-fin.CP]`，2020-01-23（首次提交 2018-08） |
| **原文链接** | [https://arxiv.org/abs/1808.03668](https://arxiv.org/abs/1808.03668)（作者代码库：`https://github.com/zcakhaa`） |
| **本地归档** | [1808.03668_DeepLOB_Zhang_Zohren_Roberts_2018.pdf](file:///home/xav/project/Research_KB/raw_sources/github/arxiv_pdfs/1808.03668_DeepLOB_Zhang_Zohren_Roberts_2018.pdf)（12 页） |
| **核验方式** | `pdftotext -layout` 全文提取 + 第 5 页架构图与公式视觉核验（`page_image`） |

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 输入张量、动态 Z-Score 归一化与平滑标签（Section III）
- **数据集**：
  1. **FI-2010**：Nasdaq Nordic 5 只股票连续 10 个交易日（按每 10 个事件降采样聚合）。Setup 1 为 9 折递增前向滚动验证；Setup 2 为前 7 天训练、后 3 天测试。
  2. **LSE（伦敦证交所）**：2017-01-03 至 2017-12-24（`08:30–16:00`，剔除集合竞价），逾 **1.34 亿条**原始全深度更新（日均每只约 15 万事件，平均间隔 **0.192 秒**）。前 6 个月训练、中 3 个月验证、后 3 个月测试；训练股为 LLOY、BARC、TSCO、BT、VOD，零样本迁移测试股为 GLEN、HSBC、CNA、BP、ITV。
- **输入张量布局**（Eq. 6）：取最近 $T=100$ 个盘口状态，每个状态含 10 档买卖价量共 40 维特征，组成 $X \in \mathbb{R}^{100 \times 40}$：
  $$x_t = \left\{p_a^{(i)}(t), v_a^{(i)}(t), p_b^{(i)}(t), v_b^{(i)}(t)\right\}_{i=1}^{10}$$
- **动态 5 日滚动 Z-Score 归一化**：对 LSE 非平稳长序列，使用**过去 5 个交易日**的均值与标准差（按标的独立统计）对当日盘口标准化，避免前视偏差与制度切换失效。
- **双向平滑标签定义**（Eq. 1–4）：
  $$p_t = \frac{p_a^{(1)}(t) + p_b^{(1)}(t)}{2}, \qquad m_-(t) = \frac{1}{k}\sum_{i=0}^{k} p_{t-i}, \qquad m_+(t) = \frac{1}{k}\sum_{i=1}^{k} p_{t+i}$$
  $$l_t^{\text{FI-2010}} = \frac{m_+(t) - p_t}{p_t}, \qquad l_t^{\text{LSE}} = \frac{m_+(t) - m_-(t)}{m_-(t)}$$
  > **核验说明**：原文 Eq. (2) 中 $m_-(t)$ 的求和范围印刷为 $i=0$ 到 $k$（共 $k+1$ 项除以 $k$），属于论文轻微笔误；复现时建议按 $k$ 项等权均值 $\frac{1}{k}\sum_{i=0}^{k-1} p_{t-i}$ 实现。设定阈值 $\alpha$ 将 $l_t > \alpha$ 标为 `+1`（涨）、$l_t < -\alpha$ 标为 `-1`（跌）、其余为 `0`（平稳）。

### 2.2 网络架构设计与微价格物理意义（Section IV, Fig. 3–4）
1. **空间-时间卷积模块（Conv Block，零填充，LeakyReLU $\alpha=0.01$）**：
   - 第 1 组：`Conv(1×2@16, stride=1×2)` $\to$ `Conv(4×1@16)` $\to$ `Conv(4×1@16)`。步长 `(1×2)` 避免把 $\{p^{(i)}, v^{(i)}\}$ 与 $\{v^{(i)}, p^{(i+1)}\}$ 错误共享权重，分别提取每档价量联合表征。
   - 第 2 组：`Conv(1×2@16, stride=1×2)` $\to$ `Conv(4×1@16)` $\to$ `Conv(4×1@16)`。自动将买、卖同档特征整合，物理意义上对应**各档位广义微价格（Micro-price，Eq. 7）**：
     $$p^{\text{micro price}} = I p_a^{(1)} + (1 - I) p_b^{(1)}, \qquad I = \frac{v_b^{(1)}}{v_a^{(1)} + v_b^{(1)}}$$
   - 第 3 组：`Conv(1×10@16)` $\to$ `Conv(4×1@16)` $\to$ `Conv(4×1@16)`。整合全部 10 档盘口特征，输出维度收敛为 `(100, 1)`（16 通道）。
   - 卷积核不含池化层（除 Inception 内部），避免时序位置信息丢失导致欠拟合。
2. **Inception 模块（`Inception@32`，Fig. 4）**：并行三条支路并在通道维拼接，类似自动学习多衰减权重的时间序列移动平均滤波器：
   - 支路 1：`Conv(1×1@32)` $\to$ `Conv(3×1@32)`
   - 支路 2：`Conv(1×1@32)` $\to$ `Conv(5×1@32)`
   - 支路 3：`MaxPool(3×1, stride=1)` $\to$ `Conv(1×1@32)`
3. **LSTM 与输出层**：`LSTM(64 units)` 替代全连接层（参数量从 >630k 骤降至 **~60k**），末端 Softmax 输出三分类概率 $(p_{\text{down}}, p_{\text{stat}}, p_{\text{up}})$。
4. **训练超参（Section V.A）**：交叉熵损失，Adam 优化器（学习率 `0.01`，`epsilon=1`），mini-batch `32`，验证集准确率 20 epoch 不提升即早停（FI-2010 约 100 epoch，LSE 约 40 epoch），NVIDIA Tesla P100 GPU。

### 2.3 实证基准与零样本跨股迁移结果（Tables I–IV, Fig. 5–9）

**FI-2010 Setup 2 对比（Table II）与推理延迟（Table III）**：

| 模型 | $k=10$ Acc / F1 (%) | $k=20$ Acc / F1 (%) | $k=50$ Acc / F1 (%) | 前向推理耗时 (ms) | 参数量 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| SVM | — / 35.88 | — / 43.20 | — / 49.42 | — | — |
| CNN-I | — / 55.21 | — / 59.17 | — / 59.44 | 0.025 | 768k |
| LSTM | — / 66.33 | — / 62.37 | — / 61.43 | 0.061 | — |
| C(TABL) | 84.70 / 77.63 | 73.74 / 66.93 | 79.87 / 78.44 | 0.229 | — |
| **DeepLOB** | **84.47 / 83.40** | **74.85 / 72.82** | **80.51 / 80.35** | **0.253** | **~60k** |

*(Setup 1 滚动 9 折中，DeepLOB $k=10/50/100$ 的 Acc / F1 分别为 78.91%/77.66%、75.01%/74.96%、76.66%/76.58%，Table I。)*

**LSE 一年实盘测试与零样本迁移（Table IV）**：

| 实验组 | $k=20$ Acc / F1 (%) | $k=50$ Acc / F1 (%) | $k=100$ Acc / F1 (%) |
| :--- | :---: | :---: | :---: |
| 样本内训练股（LLOY, BARC, TSCO, BT, VOD） | 70.17 / 70.15 | 63.93 / 63.49 | 61.52 / 60.65 |
| **零样本迁移股（GLEN, HSBC, CNA, BP, ITV）** | **68.62 / 68.48** | **63.44 / 62.84** | **61.46 / 60.77** |

- **简易交易模拟（Section V.D, Fig. 7–8）**：每次 1 股，信号 `+1` 时在 $t+5$ 步买入并持有至 `-1` 卖出（日终清仓，**按中间价撮合且不含手续费**）。所有 10 只股票（含 5 只未参与训练的迁移股）在 $k=20, 50, 100$ 上均取得显著为正的单笔平均收益（单位 GBX）与极高 $t$ 统计量；长预测窗口 $k=100$ 尽管分类准确率低于 $k=20$，但因信号更稳健、累计收益反而更高。
- **LIME 可解释性分析（Section V.E, Fig. 9）**：对比 CNN-I 因大核和 MaxPool 导致大量输入区域失活，DeepLOB 精准激活近端档位与关键时刻的价量变化特征，将原本不确定（$P(\text{Stationary})=0.46$）的样本置信提升至 $0.71$。

---

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)
- 原模型面向事件驱动超高频方向预测，不直接适配日频选股；但可将**每日/半日聚合的 DeepLOB 上涨概率均值与偏度**，或将其预训练的 `Inception+LSTM` 编码器迁移至**A 股 10 档 L2 快照（3 秒帧）**，作为端到端的盘口微结构 Alpha 因子（如日度“微观买压持续度”）。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)
- **可直接用于分钟/日频 CTA**：不适合直接把 0.2 秒级 Softmax 标签用于分钟/日频趋势交易，但可将 DeepLOB 的 **64 维隐状态或预测概率序列在 1m/5m 周期聚合为订单簿动能特征**，配合 `l_t = (m_+ - m_-)/m_-` 标签框架重训为 1m–5m 预测器。**重要优势**：文中跨股零样本迁移（`68.48%` vs `70.15%`）强烈暗示可用**跨品种池化训练（Pooled Training）**解决单一冷门期货主力合约样本不足、易过拟合的问题！
- **可用 500ms 五档快照近似替代 L3**：DeepLOB 的输入本质上是**等距/逐事件切片的静态多档快照矩阵**，无需逐笔委托号！将第 3 组卷积核由 `1×10@16` 改为 `1×5@16`、输入改为 $\mathbb{R}^{100 \times 20}$，即可无缝迁移到国内期货 500ms 五档快照（及 A 股 L2 3s 快照）。注意：快照采样间隔固定（500ms）会使时间卷积核对应物理时间（`3×1`=1.5s、`5×1`=2.5s），建议同时保留 `Δt` 或滚动成交量作为附加通道。
- **依赖逐笔委托无法直接复现**：原文 10 档全深度数据平均事件间隔仅 **0.192 秒**（保留全部挂撤单瞬时微震荡），而国内期货 500ms 切片会丢失约 2–3 次以上事件中间态及 L6–L10 深档位挂单墙结构；若要复现完整 0.2s 事件流级精度，必须依赖交易所逐笔/全深度（L3）行情。

### 3.3 高频做市/执行 (`hft_maker`)
- **状态变量与延迟评估**：GPU 单次前向推理 **0.253ms**（仅 6 万参数，经 TensorRT/ONNX INT8 量化与 C++ 推理引擎部署可进一步压缩至数十微秒级），可直接作为高频做市商的实时短期方向预测器 $p_{\text{up}} - p_{\text{down}} \in [-1, 1]$。
- **落地映射与关键风险警示**：
  1. **严禁直接按中间价模拟市价吃单**：作者明确说明其模拟假设“被动入场、主动出场”等价于 mid-mid 且未扣费；在实盘高频做市中，应将 DeepLOB 输出的概率差作为 **GLFT 做市公式（`arxiv_1105_3115` Prop. 4）中的漂移项 $\mu_t$**，用于动态偏移双边报价或触发逆向选择撤单，而非单纯 taker 扫单。
  2. **标签去噪权衡**：$k=100$ 信号更平滑、累计收益更高，适合做慢一拍的库存调仓信号；$k=10/20$ 响应更快，适合防扫单撤单保护。
  3. **5 日滚动归一化工程规范**：必须按标的在线维护过去 5 日统计量，避免新主力换月或涨跌停极端波动期间输入特征漂移爆炸。

### 3.4 可直接落地的候选因子/信号表达式清单
1. `micro_price_imbalance_l1`: $I = \frac{v_b^{(1)}}{v_a^{(1)}+v_b^{(1)}}, \quad p^{\text{micro}} = I p_a^{(1)} + (1-I) p_b^{(1)}$
2. `smooth_mid_label_ret(k)`: $l_t = \frac{m_+(t) - m_-(t)}{m_-(t)}$（双向滑动均值去噪收益率标签，用于训练任何高频/中频分类器）
3. `deeplob_dir_score(X_{t-99:t})`: $p_{\text{up}}(X) - p_{\text{down}}(X) \in [-1, 1]$（`Conv(1x2 stride 1x2)` $\times 2$ + `Conv(1xM)` + `Inception@32` + `LSTM@64` 端到端概率差）
4. `rolling_5d_lob_zscore`: $(x_t - \mu_{5d}) / (\sigma_{5d} + \varepsilon)$（盘口价量非平稳特征动态归一化算子）
