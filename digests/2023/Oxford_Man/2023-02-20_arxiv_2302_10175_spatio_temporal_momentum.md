---
schema_version: '2.0'
doc_id: arxiv_2302_10175
title: 'Spatio-Temporal Momentum: Jointly Learning Time-Series and Cross-Sectional Strategies'
source_type: academic_paper
institution: Oxford_Man
institution_type: academic
source_channel: arXiv
series: Oxford-Man Quantitative Finance
authors:
- Wee Ling Tan
- Stephen Roberts
- Stefan Zohren
report_date: '2023-02-20'
year: '2023'
publish_date: '2023-02-20'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
- futures_index
applicable_assets:
- equity
- futures_index
- futures_commodity
- etf_lof
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- cta_trend_momentum
- dl_rl_gp_mining
economic_l1:
- momentum_trend
- ml_composite_meta
economic_l2:
- ts_momentum
- cs_momentum
- lead_lag_spillover
- dl_sequence_embedding
- multi_factor_combiner
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- deep_learning
- time_series_signal
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- arXiv:2302.10175v1
source_url: https://arxiv.org/abs/2302.10175
digest_rel_path: digests/2023/Oxford_Man/2023-02-20_arxiv_2302_10175_spatio_temporal_momentum.md
abstract: 提出时空动量（Spatio-Temporal Momentum, STMOM）多任务学习框架，将时间序列动量（TSMOM）与截面动量（CSMOM）统一为以全资产历史动量特征张量为输入、同步输出全部资产仓位信号的多目标神经网络，直接优化年化夏普比率并结合 L1 稀疏惩罚与局部小批量换手正则化。在 46 只美国金融股（1995-2022 样本外）与 12 个全球股指期货（2008-2020 样本外）上，最简单的单层感知机（SLP）显著优于更复杂的 MLP、CNN 与 LSTM，股指期货上组合波动率缩放后夏普达 2.066（DMN 为 0.340），美股上与 DMN 合成后夏普提升至 3.304，且在 5-10 bps 交易成本下仍具显著正超额。
---

# Spatio-Temporal Momentum: Jointly Learning Time-Series and Cross-Sectional Strategies

## 1. 元数据与来源说明

- **标题**：Spatio-Temporal Momentum: Jointly Learning Time-Series and Cross-Sectional Strategies
- **作者**：Wee Ling Tan, Stephen Roberts, Stefan Zohren
- **机构**：Department of Engineering Science, Oxford-Man Institute of Quantitative Finance, University of Oxford（`Oxford_Man`）
- **发布日期**：2023-02-20（`arXiv:2302.10175v1 [q-fin.PM]`）
- **来源链接**：https://arxiv.org/abs/2302.10175
- **本地核验文件**：`/home/xav/project/Research_KB/raw_sources/github/track_a/CTA-Quant-Papers/03_Spatio_Temporal_Momentum_Tan2023.pdf`（20 页）
- **核验方式**：`pdftotext -layout` 全文提取 + 关键公式页（p.5-p.6）图像人工复核。未见官方代码仓库链接。
- **核心研究定位**：将传统相互割裂的 TSMOM（仅依赖单资产自身历史收益）与 CSMOM（仅按单资产分数做截面上/下分位满仓多空、丢弃中间分位趋势）统一为多任务时空建模问题，系统验证在低信噪比金融日频数据上“低复杂度稀疏线性映射（SLP + L1）优于高复杂度深度网络”。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 资产与组合层波动率目标收益定义（Eq. 1）

设时刻 $t$ 共有 $N^t$ 个可交易资产，模型输出仓位向量 $\mathbf{X}_t = [X_t^{(1)}, \dots, X_t^{(N^t)}]^\top \in [-1, 1]^{N^t}$，组合日收益按资产层事前波动率缩放：

$$r_{t,t+1}^{\text{TSMOM}} = \frac{1}{N^t} \sum_{i=1}^{N^t} X_t^{(i)} \frac{\sigma_{\text{tgt}}}{\sigma_t^{(i)}} r_{t,t+1}^{(i)}$$

- 年化目标波动率 $\sigma_{\text{tgt}} = 15\%$；
- 事前波动率 $\sigma_t^{(i)}$ 为日频收益率的 **60 日指数加权移动标准差（EWMA std）**；
- 策略对比表 Table 2 / Table 4 进一步在**组合层**追加第二层波动率缩放至年化 15%。

### 2.2 输入时空特征张量（Section 4.1 & 5.3）

构造三维输入张量 $\mathbf{u}_t \in \mathbb{R}^{N^t \times \tau \times d}$，其中 $\tau$ 为回看窗长（SLP/MLP 为 $\tau=5$，DMN/CNN/LSTM 为 $\tau=63$，见 Table 7），每个资产含 $d = 8$ 个动量特征：

1. **波动率标准化多周期收益（F.1）**：
   $$f_{1}(i, t, k) = \frac{r_{t-k,t}^{(i)}}{\sigma_t^{(i)} \sqrt{k}}, \quad k \in \{1, 20, 63, 126, 252\}$$
2. **波动率归一化 MACD 信号（F.2，Eq. 2，源自 Baz et al., 2015）**：
   $$\text{MACD}(i, t, S, L) = m(i, t, S) - m(i, t, L)$$
   $$\text{MACD}_{\text{norm}}(i, t, S, L) = \frac{\text{MACD}(i, t, S, L)}{\text{std}(p_{t-63:t})}$$
   $$Y_t^{(i)}(S, L) = \frac{\text{MACD}_{\text{norm}}(i, t, S, L)}{\text{std}(\text{MACD}_{\text{norm}}(i, t-252:t, S, L))}$$
   其中 $(S_k, L_k) \in \{(8, 24), (16, 48), (32, 96)\}$，$m(i,t,j)$ 为半衰期 $\text{HL} = \log(0.5)/\log(1-1/j)$ 的指数加权均线。基准 MACD 策略将 3 组尺度经响应函数 $\varphi(y) = \frac{y \exp(-y^2/4)}{0.89}$ 等权平均：$\tilde{Y}_t^{(i)} = \frac{1}{3} \sum_{k=1}^3 \varphi(Y_t^{(i)}(S_k, L_k))$。

**异常值预处理（Appendix B）**：各资产缺失率均 $<10\%$；所有数据缩尾（winsorize）至其 252 日 EWMA 均值 ±5 倍 252 日 EWMA 标准差范围内。

### 2.3 模型架构与多任务夏普损失（Eq. 6–11）

对比 4 类端到端 STMOM 架构（与单输出基准 DMN LSTM 对比）：

- **SLP（单层感知机，Eq. 6）**：将 $\mathbf{u}_t$ 展平为 $\mathbf{u}_t \in \mathbb{R}^m$（$m = N^t \cdot \tau \cdot d$），
  $$\mathbf{X}_t = f(\mathbf{u}_t; \theta) = \tanh(\mathbf{W}^\top \mathbf{u}_t + \mathbf{b}), \quad \mathbf{W} \in \mathbb{R}^{m \times N^t}, \; \mathbf{b} \in \mathbb{R}^{N^t}$$
- **MLP（双隐藏层，Eq. 7）**：$\mathbf{X}_t = \tanh\big(\mathbf{W}^{[2]\top} \tanh(\mathbf{W}^{[1]\top} \mathbf{u}_t + \mathbf{b}^{[1]}) + \mathbf{b}^{[2]}\big)$。
- **CNN（Appendix A.1, Eq. 15–16）**：1-D 因果卷积两层（$\tanh$）+ 平均池化 $P$ + MLP 头。
- **LSTM（Appendix A.1, Eq. 17–23）**：单层 LSTM + time-distributed 全连接层 + $\tanh$ 输出。

**损失函数（Eq. 8–11）**：
$$\mathcal{L}_{\text{sharpe}}(\theta) = \sum_{i=1}^{N^t} \lambda_i \cdot \mathcal{L}_{\text{sharpe}}^{(i)}(\theta), \quad \lambda_i = \frac{1}{N^t}$$
$$R_i(t) = X_t^{(i)} \frac{\sigma_{\text{tgt}}}{\sigma_t^{(i)}} r_{t,t+1}^{(i)}$$
$$\mathcal{L}(\theta) = \mathcal{L}_{\text{sharpe}}(\theta) + \alpha \sum_{w_{ij} \in \mathbf{W}} |w_{ij}| \quad (\text{仅 SLP 施加 } L_1 \text{ 稀疏惩罚})$$

> **原文公式勘误提示（经 p.6 图像核验）**：原文 Eq. (9) 印作
> $$\mathcal{L}_{\text{sharpe}}^{(i)}(\theta) = -\frac{\sum_{t=1}^{T} R_i(t) \times \sqrt{252}}{\sum_{t=1}^{T} R_i(t)^2 - \left[\sum_{t=1}^{T} R_i(t)\right]^2}$$
> 分母缺失平方根且第二项缺失系数 $1/T$（标准样本年化夏普分母应为 $\sqrt{\frac{1}{T}\sum R_i(t)^2 - (\frac{1}{T}\sum R_i(t))^2}$）。复现时应采用标准可微年化夏普形式，此处如实标注原文写法。

### 2.4 交易成本与局部小批量换手正则化（Eq. 12–14）

换手率与扣费收益定义：
$$\text{TO}_t^{(i)} = \sigma_{\text{tgt}} \left| \frac{X_t^{(i)}}{\sigma_t^{(i)}} - \frac{X_{t-1}^{(i)}}{\sigma_{t-1}^{(i)}} \right|, \quad \tilde{r}_{t,t+1}^{\text{TSMOM}} = \frac{1}{N^t} \sum_{i=1}^{N^t} \left( X_t^{(i)} \frac{\sigma_{\text{tgt}}}{\sigma_t^{(i)}} r_{t,t+1}^{(i)} - c \cdot \text{TO}_t^{(i)} \right)$$

针对非循环模型（SLP）在打乱 minibatch 上无法直接访问连续时刻 $t-1$ 的限制，提出**局部小批量换手正则化（Eq. 14）**：
$$\widetilde{\text{TO}}_t^{(i)} = \sigma_{\text{tgt}} \left| \frac{X_t^{(i)}}{\sigma_t^{(i)}} - \frac{X_{t^*}^{(i)}}{\sigma_{t^*}^{(i)}} \right|$$
其中 $t \neq t^*$ 为同一训练 minibatch 中的相邻样本（注意：若训练前随机打乱样本，则 $t$ 与 $t^*$ 并非真实时间相邻日，作者在 p.12 亦指出这导致正则化后 SLP 换手率均值下降但四分位距与极差扩大）。

### 2.5 数据集、训练配置与核心实证结果

- **数据集 1（美股金融板块）**：CRSP 46 只美股金融股（市值 3 亿至 >2000 亿美元），全样本 1990–2022，扩展窗口每 5 年重训（样本外 1995–2022），90%/10% 训练/验证划分。
- **数据集 2（股指期货）**：Pinnacle CLC 12 个比例复权连续股指期货（SP, YM, EN, ER, MD, XU, XX, CA, LX, AX, HS, NK），全样本 2003–2020，样本外 2008–2020。
- **超参搜索（Table 7–8）**：100 次随机搜索，Adam 优化器，早停 patience=25，Epochs：DMN 100，STMOM 500；网格含 batch `{32,64,128,256}`、dropout `{0.1..0.5}`、hidden `{5,10,20,40,80,160}`、lr `{1e-5..1}`、max grad norm `{1e-4..10}`、L1 权重 $\alpha \in \{10^{-5},\dots,10^0\}$。

**主要样本外绩效（无交易成本，组合层二次波动率缩放至 15%，来源：Table 2 & Table 4）**：

| 策略 | 美股 E[R] | 美股 Vol | 美股 MDD | 美股 Sharpe | 美股 Sortino | 股指期货 E[R] | 股指期货 MDD | 股指期货 Sharpe | 股指期货 Sortino |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Long Only | 0.131 | 0.155 | 0.344 | 0.841 | 1.197 | 0.070 | 0.319 | 0.456 | 0.616 |
| TSMOM (252d) | 0.056 | 0.157 | 0.470 | 0.358 | 0.501 | 0.033 | 0.355 | 0.212 | 0.291 |
| MACD | 0.038 | 0.157 | 0.524 | 0.245 | 0.343 | 0.023 | 0.390 | 0.145 | 0.198 |
| CSMOM (Decile) | -0.101 | 0.154 | 0.964 | -0.655 | -0.880 | -0.107 | 0.838 | -0.697 | -0.929 |
| DMN (LSTM) | 0.487 | 0.167 | 0.260 | 2.920 | 4.647 | 0.055 | 0.391 | 0.340 | 0.478 |
| **STMOM-SLP** | **0.423** | 0.162 | 0.301 | **2.609** | **4.161** | **0.333** | 0.244 | **2.066** | **3.228** |
| STMOM-MLP | 0.175 | 0.169 | 0.410 | 1.040 | 1.590 | 0.288 | 0.238 | 1.776 | 2.699 |
| STMOM-CNN | 0.035 | 0.200 | 0.665 | 0.192 | 0.314 | 0.030 | 0.443 | 0.174 | 0.270 |
| STMOM-LSTM | 0.178 | 0.182 | 0.544 | 1.015 | 1.422 | 0.251 | 0.298 | 1.389 | 2.451 |

> 注：未做二次组合层波动率缩放的原始输出（Table 1 / Table 3）：美股 SLP 夏普 `1.114 (0.182)`、DMN `2.043 (0.263)`；股指期货 SLP 夏普 `1.242 (0.834)`、MLP `1.319 (0.593)`、DMN `0.301 (0.220)`。

**策略合成分散化（美股 Table 5 & Fig. 3）**：
- SLP 与 DMN 相关性仅 `0.46`，与 TSMOM `0.087`、MACD `-0.094`、CSMOM `-0.001`。
- `TSMOM+CSMOM` 夏普 `0.177`；`DMN+CSMOM` 夏普 `2.115`；**`DMN+SLP` 夏普达 `3.304`**（E[R]=0.551, MDD=0.230, Sortino=5.441, Calmar=2.402, Hit Rate=0.603, Ave.P/Ave.L=1.229）。

**交易成本敏感性（美股 Table 6，夏普比率）**：

| 策略 | 0 bps | 1 bp | 2 bps | 3 bps | 5 bps | 10 bps |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Long Only | 0.841 | 0.838 | 0.835 | 0.832 | 0.826 | 0.812 |
| DMN | 2.920 | 2.768 | 2.615 | 2.462 | 2.153 | 1.375 |
| DMN+Reg | 2.073 | 2.015 | 1.957 | 1.899 | 1.782 | 1.486 |
| SLP | 2.609 | 2.427 | 2.243 | 2.060 | 1.691 | 0.762 |
| **SLP+Reg** | **2.672** | **2.534** | **2.395** | **2.256** | **1.976** | **1.271** |

**SHAP 可解释性分析（Fig. 5–6）**：对单只股票 BAC 的前 20 重要特征全部由波动率归一化 MACD 主导，且主要是**其他金融股滞后 1–5 日的 MACD 特征**（而非 BAC 自身），如 `AJG_t-4_MACD_32_96`（呈均值反转效应）与 `JEF_t-3_MACD_32_96`（呈动量溢出效应）。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：
  - 局限与风险：论文美股实验仅覆盖 **46 只同板块（金融）固定股票**，若直接迁移至全市场 A 股（>5000 只），SLP 参数量 $m \times N = N^2 \cdot \tau \cdot d$ 平方爆炸且股票池随上市/退市动态变化。
  - 可行落地方案：限定在**行业指数/申万一级行业（31 个）**、**宽基指数/风格指数**或**高流动性板块龙头池（30–50 只）**上运行 STMOM-SLP，叠加 A 股 T+1/涨跌停掩码与单边 10–15 bps 成本校验；尤其值得测试论文提示的“与单资产 DMN 信号融合降相关性”。
  - 注意美股原文 1995–2022 金融板块内存在极强均值回归/领涨溢出特征（且未报告扣除融资借券成本后的纯多空可执行性），A 股融券受限，需评估多头增强（long-only / 指数增强超配低配）口径。

- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：本模型输入完全基于日频收盘收益与 MACD，属于**原生可直接落地的日频/多分钟 CTA 框架**！在全球 12 个股指期货上 STMOM-SLP 取得 2.066 夏普，大幅超越单资产 DMN（0.340）。迁移至国内 4 大股指期货（IF/IH/IC/IM）、4 大国债期货（T/TF/TS/TL）以及分板块商品期货主力连续合约（黑色、有色、能化、农产品各 10–20 个高流动性品种）时，$N^t$ 极小、合约池固定且支持多空双向与 T+0，与论文设置高度同构。建议保留 L1 稀疏惩罚并在真实时间顺序 batch 上计算换手惩罚（修正原文打乱 batch 的近似缺陷）。
  - **可用 500ms 五档快照近似替代 L3**：不涉及 L3 逐笔数据。
  - **依赖逐笔委托无法直接复现**：无。

- **高频做市/执行 (`hft_maker`)**：
  - 原文为日频组合仓位生成，无盘口状态变量与撤单逻辑。其“联合跨品种状态张量 + 单层稀疏线性映射 + L1 特征选择”思想可降维迁移为**跨品种关联短期预测（如 IF/IH/IC/IM 或黄金/白银/铜 100ms–1s 级 mid-price 变动）**，用线性 L1 回归/SLP 替代高延迟深度网络，避免过拟合与推理延迟抖动。

- **可直接落地的候选因子/信号表达式清单**：
  1. `KB_arxiv_2302_10175_01_VOL_NORM_RET`：多周期波动率标准化收益 $r_{t-k,t}^{(i)} / (\sigma_t^{(i)} \sqrt{k})$，$k \in \{1, 20, 63, 126, 252\}$（$\sigma_t^{(i)}$ 为 60 日 EWMA 标准差）。
  2. `KB_arxiv_2302_10175_02_MACD_NORM_RESP`：三尺度波动率归一化 MACD 及 Baz 响应函数信号 $\tilde{Y}_t^{(i)} = \frac{1}{3}\sum \varphi(Y_t^{(i)}(S_k, L_k))$。
  3. `KB_arxiv_2302_10175_03_STMOM_SLP_L1`：基于全品种时空张量 $\mathbf{u}_t \in \mathbb{R}^{N^t \times 5 \times 8}$ 的 L1 正则化单层感知机多任务夏普优化仓位信号。
  4. `KB_arxiv_2302_10175_04_MINIBATCH_TO_REG`：非循环多资产策略的局部小批量换手正则化项（落地时建议改用真实连续时间窗口 $t, t-1$）。
  5. `KB_arxiv_2302_10175_05_CROSS_ASSET_LEADLAG_MACD`：经 SHAP 验证的跨资产滞后 1–5 日慢速 MACD（32, 96）领先滞后与反转特征。
