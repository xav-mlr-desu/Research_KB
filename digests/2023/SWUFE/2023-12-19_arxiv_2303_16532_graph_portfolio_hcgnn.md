---
schema_version: '2.0'
doc_id: arxiv_2303_16532
title: 'Graph Portfolio: High-Frequency Factor Predictor via Heterogeneous Continual GNNs'
source_type: academic_paper
institution: SWUFE
institution_type: academic
source_channel: arXiv:2303.16532v2 [cs.LG]
series: arXiv Preprint
authors:
- Min Hu
- Zhizhong Tan
- Bin Liu
- Guosheng Yin
report_date: '2023-12-19'
year: '2023'
publish_date: '2023-12-19'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- futures_commodity
- futures_index
applicable_assets:
- futures_commodity
- futures_index
- equity
- etf_lof
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: native
  futures_index: native
  futures_treasury: adapt_needed
  etf_lof: adapt_needed
  convertible_bond: unassessed
  options: not_applicable
research_domain: ai_ml_infrastructure
strategy_tracks:
- graph_network_spillover
- dl_rl_gp_mining
- cta_trend_momentum
- hft_market_making_lob
economic_l1:
- momentum_trend
- volatility_higher_moments
- ml_composite_meta
economic_l2:
- ts_momentum
- breakout_technical
- range_amplitude
- dl_sequence_embedding
input_freq: intraday_1m
holding_horizon: intraday
data_tiers:
- price_intraday_1m
- l2_orderbook_snapshot
reproducibility: needs_feature_eng
methodology:
- graph_network
- deep_learning
- signal_processing
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- arXiv:2303.16532v2
source_url: https://arxiv.org/abs/2303.16532
digest_rel_path: digests/2023/SWUFE/2023-12-19_arxiv_2303_16532_graph_portfolio_hcgnn.md
abstract: 提出异构持续图神经网络（HCGNN, Graph Portfolio）用于中国期货市场高频多品种价格预测：结合多因子定价思想设计短期离散差回归（GAP）、中期移动平均回归（MA）、长期变点检测（CPD）三类异构趋势因子辅助任务及价格预测主任务（PF），利用自注意力动态建图与谱域时空图卷积（StemGNN 骨干：GFT/GConv/IGFT + DFT/1D-Conv/GLU/IDFT）刻画跨品种产业链与替代品相关性，并创新性地提出基于互信息（InfoNCE 近似）的参数重要性正则化权重以缓解异构多任务持续学习中的灾难性遗忘。在 49 个中国期货品种（实含 46 个商品期货及 IF/IC/IH 三个股指期货，2022-02-14 至 02-28）上的实验表明，1 分钟预测 MAE 降至 2.5161（RMSE 7.9261，MAPE 0.0126%），显著优于 StemGNN/STGCN/MTGNN/SSTGNN 及去除互信息的变体。
---

# Graph Portfolio: High-Frequency Factor Predictor via Heterogeneous Continual GNNs

## 1. 元数据与来源说明

- **论文标题**：Graph Portfolio: High-Frequency Factor Predictor via Heterogeneous Continual GNNs
- **作者**：Min Hu（西南财经大学金融学院）、Zhizhong Tan（澳门科技大学创新工程学院）、Bin Liu（通讯作者，西南财经大学统计学院）、Guosheng Yin（香港大学统计与精算学系）
- **主导机构**：`SWUFE`（Southwestern University of Finance and Economics，academic）
- **日期与标识符**：`arXiv:2303.16532v2 [cs.LG]`，修订日期 **2023-12-19**
- **原始链接**：`https://arxiv.org/abs/2303.16532`
- **本地核验来源**：`/home/xav/project/Research_KB/raw_sources/github/track_a/CTA-Quant-Papers/04_Futures_Quant_GNN_Hu2023.pdf`（14 页；已通过 `pdftotext -layout` 提取全文，并结合 `read_file` 图像核验第 1 页封面、第 6–9 页核心公式/Table I–III/Fig. 4 及第 12 页消融实验 Table IV）。
- **实验样本与数据清洗（Section V-A, Table I & Table V）**：
  - 市场与时间：中国期货市场高频 tick 级价格序列，**2022-02-14 至 2022-02-28**（仅约 11 个交易日；正文称共 `388,800` 个价格采样点，Table I 划分总和为 `278,479 + 79,565 + 39,782 = 397,826` 个样本，训练/验证/测试约 7:2:1）：
    - 训练集：`02/14/2022 – 02/23/2022`（278,479 样本）
    - 验证集：`02/23/2022 – 02/25/2022`（79,565 样本）
    - 测试集：`02/25/2022 – 02/28/2022`（39,782 样本）
  - 品种数量核查：摘要称“49 个商品期货”，但核查 Table V 实际包含 **46 个商品期货 + 3 个股指期货（IF、IC、IH）= 49 个主力合约品种**。
  - 清洗规则：剔除缺失值 >50% 的品种、前 5 天或后 5 天无成交记录的品种、单段缺失时长超过 15 分钟的品种；罕见缺失值均值填充，并对序列执行 Z-Score 标准化。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 四项异构任务定义（Section III-B）

设多元期货序列为 $X \in \mathbb{R}^{N \times T}$（$N=49$ 为图节点/品种数），共享历史窗口 $X_{t-T:t-1}$ 与自适应邻接矩阵 $A \in \mathbb{R}^{N \times N}$，同时学习主预测任务与三个受多因子定价启发的异构趋势因子辅助任务 $\mathcal{T} = \{\text{CPD}, \text{GAP}, \text{MA}, \text{PF}\}$：

1. **主任务 — 未来价格预测（PF, Eq. 1）**：
   $$F\left[X_{t-T}, \dots, X_{t-1}, A; \Theta, W\right] \rightarrow \left[X_t, \dots, X_{t+T'-1}\right]$$
2. **短期趋势因子 — 离散差/极差回归（GAP Regression, Eq. 2）**：
   $$\Delta X_t^{(l)} = \frac{X_{\max} - X_{\min}}{l}$$
   其中 $X_{\max} = \max(X[:, t:t+l-1])$、$X_{\min} = \min(X[:, t:t+l-1])$，$l$ 为滑窗长度（实验设 $l = 20$）。
3. **中期趋势因子 — 移动平均回归（MA Regression, Eq. 3）**：
   $$\bar{X}_t = (h * X)_t = \sum_{i=-M}^{M} h(i) X(t - i), \quad \sum_{i=-M}^{M} h(i) = 1$$
   作为低通滤波器平滑噪声，输入为历史结算/价格序列（实验窗口设 40）。
4. **长期趋势因子 — 变点检测二分类（CPD, Eq. 4–6）**：
   使用 `ruptures` 动态规划算法最小化分段代价：
   $$\min C(x, \tau) = \sum_{k=1}^{K} c(x_{t_k..t_{k+1}}), \quad c(x_{a..b}) = \sum_{t=a+1}^{b} \|x_t - \bar{x}_{a..b}\|_2^2$$
   变点趋势标签由阈值 $\eta > 0$ 判定：
   $$y_{x_{t_k}} = \begin{cases} 1, & \max(x_{t_k..t_{k+1}}) - x_{t_k} > \eta \cdot x_{t_k} \\ 0, & \max(x_{t_k..t_{k+1}}) - x_{t_k} \le \eta \cdot x_{t_k} \end{cases}$$
   实验滑动窗口设为 60，采用交叉熵损失。

### 2.2 自注意力建图与谱域时空骨干（Section IV-A & IV-D）

- **自适应相关矩阵（Eq. 8）**：
  $$Q = X A_Q, \quad K = X A_T, \quad A = \operatorname{softmax}\left(\frac{Q K^T}{\sqrt{d}}\right)$$
  实验设定自注意力维度 $d = 32$（搜索空间 $\{16, 32, 64, 128\}$）。
- **时空模块 $f(X; \Theta)$**：沿用 StemGNN 架构，共堆叠 **2 个带残差连接的 Spatio-Temporal Block**：
  - 空间图卷积：图傅里叶变换（GFT）$\rightarrow$ 可学习核图卷积（GConv，通道数 64）$\rightarrow$ 逆图傅里叶变换（IGFT）；
  - 时序模块：离散傅里叶变换（DFT）$\rightarrow$ 1D 卷积（kernel size = 3）$\rightarrow$ 门控线性单元（GLU）$\rightarrow$ 逆离散傅里叶变换（IDFT）。
  - 两层输出拼接后经全连接层 $g(f; W)$ 映射至四个任务输出空间（Eq. 7）。

### 2.3 基于互信息的异构持续学习正则化（Section IV-B & IV-C）

传统持续学习（如 SI/EWC/TWP）以损失梯度 $\Omega = |\partial L / \partial \Theta|$ 衡量参数重要性，但 CPD（交叉熵分类）与 GAP/MA/PF（不同尺度的回归）损失空间异构不可比。论文提出按 `CPD → GAP → MA → PF` 顺序持续训练，并构造二次代理损失（Eq. 9）：

$$L_k(\Theta, W) = L_k^{\text{single}}(\Theta, W) + \lambda_1 \sum_{n=1}^{k-1} \sum_{i,j} [\Omega_\Theta]_{ij}\left([\Theta]_{ij} - [\Theta_n^*]_{ij}\right)^2 + \lambda_2 \sum_{n=1}^{k-1} \sum_{i,j} [\Omega_W]_{ij}\left([W]_{ij} - [W_n^*]_{ij}\right)^2$$

其中参数重要性权重 $\Omega = \{\Omega_\Theta, \Omega_W\}$ 由**互信息（MI）梯度**替代损失梯度（Eq. 10–11）：
$$\Omega^\Theta = \left[\frac{\partial \left(\operatorname{MI}(X_{k+1}; Z_{k+1}) + \operatorname{MI}(g(Z_{k+1}; W); X_{k+1})\right)}{\partial \theta_p}\right]_{ij}, \quad \Omega^W = \left[\frac{\partial \operatorname{MI}(g(Z_{k+1}; W); X_{k+1})}{\partial w_q}\right]_{ij}$$

由于真实互信息难计算，采用 **InfoNCE 下界**近似（Eq. 14–15）：
$$\max_\Theta \operatorname{MI}(f(X; \Theta); f(X'; \Theta)) \ge \log B + \frac{1}{B} \sum_{i=1}^{B} \log \frac{s(X_i, X_i')}{\sum_{j=1}^{B} s(X_i, X_j')}, \quad s(X_i, X_j') = \exp\left(\frac{f(X_i;\Theta)^T f(X_j';\Theta)}{r}\right)$$
分类任务（CPD）采用监督 InfoNCE 扩展形式（p.7 未编号公式，结合同类正样本集合 $P := \{p \mid y(X_p) = y(X_i)\}$ 与权重 $\alpha, \beta$）。

- **关键超参数（Section V-B3）**：`self-attention dim = 32`，`GConv channel = 64`，`1D conv kernel = 3`，$\lambda_1 = \lambda_2 = 1 \times 10^{-5}$，滑动窗口 `GAP=20 / MA=40 / CPD=60`，`lr = 0.001`（每 5 epoch 衰减 0.7），`epochs = 100`，RTX 3090 GPU，报告结果为 **20 次运行的最佳值（best of 20 runs）**。

### 2.4 实证结果核验（Table II, III, IV & Fig. 4）

#### （1）HCGNN 各任务整体表现（Table II）

| 预测周期 | 回归指标 | Forecast | MA | GAP | 分类指标 | CPD |
| :--- | :--- | ---: | ---: | ---: | :--- | ---: |
| 1min | MAE | 2.52 | 2.03 | 2.02 | Precision | 0.72 |
| 1min | RMSE | 7.93 | 6.36 | 6.84 | Recall | 0.92 |
| 1min | MAPE (%) | 0.01 | 0.01 | 0.01 | Accuracy / F1 | 0.73 / 0.81 |
| 15min | MAE | 7.54 | 7.43 | 2.78 | Precision | 0.72 |
| 15min | RMSE | 19.75 | 18.79 | 9.54 | Recall | 0.89 |
| 15min | MAPE (%) | 0.04 | 0.04 | 0.04 | Accuracy / F1 | 0.72 / 0.79 |

#### （2）收盘价预测基线对比（Table III）

| 模型 | 1min MAE | 1min RMSE | 1min MAPE (%) | 15min MAE | 15min RMSE | 15min MAPE (%) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| StemGNN | 15.24 | 52.35 | 0.08 | 21.63 | 73.69 | 0.16 |
| MTGNN | 64.58 | 126.08 | 0.77 | 84.29 | 171.09 | 1.19 |
| STGCN | 16.79 | 36.88 | 0.19 | 16.94 | 37.23 | 0.23 |
| SSTGNN | 68.68 | 135.75 | 1.09 | 223.80 | 389.30 | 4.34 |
| **HCGNN** | **2.52** | **7.93** | **0.01** | **7.54** | **19.75** | **0.04** |

#### （3）消融实验（Table IV，4 位小数）

| 模型变体 | 1min MAE | 1min RMSE | 1min MAPE (%) | 15min MAE | 15min RMSE | 15min MAPE (%) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| w/o GAP+CPD+MA | 4.1820 | 13.1008 | 0.0278 | 11.5928 | 36.9416 | 0.0933 |
| w/o GAP+CPD | 3.3287 | 9.4018 | 0.0236 | 9.9714 | 32.6971 | 0.0768 |
| w/o MA+CPD | 3.5683 | 9.5595 | 0.0253 | 10.4207 | 33.1246 | 0.0774 |
| w/o GAP+MA | 3.7432 | 9.5364 | 0.0229 | 11.0984 | 33.9850 | 0.0816 |
| w/o MA | 2.9518 | 9.2294 | 0.0211 | 9.1012 | 26.9308 | 0.0535 |
| w/o GAP | 2.8674 | 9.1361 | 0.0149 | 8.6386 | 25.8250 | 0.0588 |
| w/o CPD | 2.8638 | 9.1593 | 0.0188 | 8.6637 | 25.7559 | 0.0504 |
| w/o MI（传统损失梯度） | 6.8644 | 17.6328 | 0.1236 | 16.6115 | 48.7536 | 0.2857 |
| **HCGNN（完整版）** | **2.5161** | **7.9261** | **0.0126** | **7.5356** | **19.7487** | **0.0409** |

- 关键发现：用传统损失梯度替代互信息（`w/o MI`）会导致 1min MAE 恶化至 `6.8644`（比单任务 `4.1820` 更差），证实异构任务间必须使用尺度不变的互信息度量参数重要性。

#### （4）Top-K 模拟回测（Section V-C2 & Fig. 4）
- 规则：测试集 `2022-02-25` 至 `2022-02-28`，每 2 分钟再平衡，等权选入 2 分钟预测涨跌幅超过 `±0.1%`（论文原文多头写 `0.1%`、空头写 `0.001`）的前 `K=10` 品种做多/做空，交易成本设为 `0.001`（0.1%）。
- 报告收益：**HCGNN 累计收益约 140%**（其中多头贡献 `60.51%`，空头贡献 `73.84%`，二者之和 134.35%，略低于正文概述的 "up to 140%"），同期 MTGNN 为 **-4.8%**。
- 关联网络解释（Fig. 9）：学出的邻接矩阵成功捕捉了黑色产业链（rb/hc/j/jm/i/zc）、油脂油料（a/b/m/rm/y）、化工（sc/L/PP/TA/v/bu）及替代品（au/ag、m/rm/p）联动。

### 2.5 严谨性审查与复现风险提示（重要）

1. **极短样本期与单次最佳报告**：全样本仅约 11 个交易日，回测区间仅 `2022-02-25`–`02-28`（周五至周一两个交易日，正值俄乌冲突爆发引发大宗商品剧烈波动），且报告结果为 **"best of 20 runs"**（存在选择偏差）。
2. **疑似前瞻与非平稳性隐患**：
   - `GAP`（Eq. 2）与 `CPD`（Eq. 4–6）使用未来/全段 `[t:t+l-1]` 或 `ruptures` 离线动态规划标签；作为训练监督目标本身合理，但文中未明确 `MA`（Eq. 3 为双向对称核 $\sum_{i=-M}^M$）、`Z-Score` 标准化与均值填充是否在训练集内严格独立拟合（若全局拟合则存在数据泄露）。
   - 直接对原始价格水平做回归易获得极低 MAPE（0.01%），建议实盘迁移时改为**收益率或波动率标准化对数收益回归**，并严格执行滚动 Walk-Forward 切分。
   - **T+0 与单笔成本**：原文 `0.1%` 成本相对国内主力期货 2 分钟真实滑点+手续费设定偏高，但仍录得 134%+ 累计收益，复现前务必核查标签对齐（shift 方向）与是否成交于预测时刻的可执行对手价。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频（`Ashare_LFT`）
- **迁移判定**：`adapt_needed`。A 股 T+1 制度与日频低信噪比下无法直接复用 2 分钟多空拓扑交易，但**“异构多任务（短/中/长趋势标签）+ 互信息持续学习（InfoNCE 重要性权重）”**框架可直接迁移至日频多因子神经网络：以截面收益率为核心任务，以波动率极差、均线趋势、制度变点为辅助正则任务，配合行业/供应链先验图与自注意力图联合建模。

### 3.2 商品期货 / 股指期货 / 国债期货（`Futures`）
- **迁移分类**：**可用 500ms 五档快照（及 1 分钟 Bar）近似替代并复现**；原论文虽然提到 tick-level，但核心特征仅依赖单一价格序列的滑窗 `GAP`/`MA`/`CPD` 与跨品种价格图，**不依赖 L3 逐笔委托（Order-by-Order）队列**，因此国内 CTP 500ms 五档快照的中间价 `mid_price` 或 `1m close` 均可直接驱动。
- **商品期货（`native`）**：中国 46 个主力商品品种高度吻合文中产业链图谱（黑色、能化、油脂油料、有色、贵金属），可落地为**分钟/15 分钟级跨品种相对强弱预测模型**；建议将预测目标由价格水平改为未来 $H$ 分钟对数收益，并引入持仓量/成交量与基差作为节点多维特征。
- **股指期货（`native`）**：论文数据集本身已纳入 IF/IC/IH；在股指期货日内 CTA 中可将“股指 + 期权隐波代理 + 利率/商品风险偏好锚”构造成小图预测分钟级方向。
- **国债期货（`adapt_needed`）**：TS/TF/T/TL 仅 4 个品种，跨品种信息维度有限，更适合作为宏观节点嵌入更大跨资产图谱。

### 3.3 高频做市/执行（`hft_maker`）
- **映射定位**：不适合直接作为毫秒级做市报价模型（GFT/DFT + 自注意力跨 49 品种推理延迟通常在毫秒至十毫秒量级，高于 FPGA/C++ 微秒级报价回路），但非常适合作为**中频 Alpha 偏斜（mid-price drift / skew）引擎与库存方向风控开关**：
  - 将 `HCGNN` 的 `CPD` 变点概率作为**趋势爆发预警状态变量**，当 `P(CPD=1)` 跃升时拉宽逆向挂单价差或触发撤单保护，降低被知情交易者逆向选择（adverse selection）的风险；
  - 将 `GAP` 预测值作为短周期波动率/价差宽度调节器，动态调整做市双边报价偏移量与库存回补阈值。

### 3.4 可直接落地的候选因子/信号表达式清单

1. **短窗价格极差离散度因子（GAP Dispersion Ratio）**：
   `(ts_max(close, l) - ts_min(close, l)) / l`（`l=20`，可标准化除以 `close` 消除量纲差异）。
2. **低通滤波均线趋势因子（MA Low-pass Filter）**：
   `sum_{i=0}^{M} h(i) * settle(t - i)`（实盘改造为**因果单边核**，严禁使用未来 $t+i$ 点，如 EMA 或三角加权均线）。
3. **变点突破状态标签（CPD Regime Signal）**：
   基于在线/滚动 PELT 变点检测或简化的波动率归一化回撤突破规则判定趋势切换（`eta > 0`）。
4. **互信息正则化多任务时空图信号（HCGNN Multi-task Predictor）**：
   `HCGNN(CPD, GAP, MA, PF; Omega_MI)` 输出未来 1m/15m 预期收益率，作为跨品种 CTA 多空排序打分信号（实盘须改为滚动 Walk-Forward 训练并剔除样本内 Z-Score 泄露）。
