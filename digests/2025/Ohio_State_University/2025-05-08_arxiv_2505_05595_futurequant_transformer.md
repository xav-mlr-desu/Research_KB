---
schema_version: '2.0'
doc_id: arxiv_2505_05595
title: 'Trading on Uncertainty: FutureQuant Transformer''s Distribution-Based Strategy for Futures Markets'
source_type: academic_paper
institution: Ohio_State_University
institution_type: academic
source_channel: arXiv
series: Preprint
authors:
- Wenhao Guo
- Yuda Wang
- Zeqiao Huang
- Changjiang Zhang
- Shumin Ma
report_date: '2025-05-08'
year: '2025'
publish_date: '2025-05-08'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- futures_commodity
applicable_assets:
- futures_commodity
- futures_index
- futures_treasury
- etf_lof
- options_commodity
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: approx_500ms
  futures_index: approx_500ms
  futures_treasury: approx_500ms
  etf_lof: approx_500ms
  convertible_bond: unassessed
  options: adapt_needed
research_domain: microstructure_execution
strategy_tracks:
- dl_rl_gp_mining
- technical_morphology
- hft_market_making_lob
economic_l1:
- ml_composite_meta
- volatility_higher_moments
- reversal_mean_reversion
economic_l2:
- dl_sequence_embedding
- range_amplitude
- skewness_kurtosis_jump
- short_term_reversal
input_freq: snapshot_500ms
holding_horizon: intraday
data_tiers:
- l2_orderbook_snapshot
- price_intraday_1m
reproducibility: needs_feature_eng
methodology:
- deep_learning
- statistical_econometric
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- arXiv:2505.05595v1
source_url: https://arxiv.org/abs/2505.05595
digest_rel_path: digests/2025/Ohio_State_University/2025-05-08_arxiv_2505_05595_futurequant_transformer.md
abstract: 提出基于分位数回归与 Transformer 编码器（LayerNorm + 4 层多头自注意力 + Conv1D + GlobalAveragePooling1D）的 FutureQuant Transformer 模型，直接以 Pinball Loss 预测中国上期所白银期货 Ag2312 的 500ms 盘口切片未来价格条件分位数（0.05/0.10/0.50/0.90/0.95），构建分位预测区间评估（PICP=0.962, CWC=3.175）及融合分位布林带、RSI(30/70) 与 ATR(1%-3%) 的超买超卖交易规则。需特别警示：论文存在多处方法论与排版瑕疵（如线性外推月/年收益、未扣交易成本、Algorithm 1 多空边界疑似笔误、CWC 公式与数值口径不一致），应仅借鉴其分布预测建模思路并独立重验回测。
---

# Trading on Uncertainty: FutureQuant Transformer's Distribution-Based Strategy for Futures Markets

## 1. 元数据与来源说明

- **标题**：Trading on Uncertainty: FutureQuant Transformer's Distribution-Based Strategy for Futures Markets
- **作者**：Wenhao Guo（Ohio State University）, Yuda Wang（HKU）, Zeqiao Huang（NYU）, Changjiang Zhang（Wenzhou Kean University）, Shumin Ma（Beijing Normal-Hong Kong Baptist University）
- **第一作者机构**：Department of Computer Science & Engineering, Ohio State University（`Ohio_State_University`）
- **发布日期**：2025-05-08（`arXiv:2505.05595v1 [q-fin.TR]`）
- **来源链接**：https://arxiv.org/abs/2505.05595
- **本地核验文件**：`/home/xav/project/Research_KB/raw_sources/github/track_a/CTA-Quant-Papers/20_FutureQuant_Transformer_Guo2025.pdf`（16 页）
- **核验方式**：`pdftotext -layout` 全文提取 + p.1, p.6, p.10, p.11, p.12 图像人工复核。
- **研究市场**：**中国境内期货市场（上期所白银期货主力合约 `Ag2312`）**，通过正规期货公司账户 + C++ API 采集 500ms 行情快照。
- **学术严谨性提示**：p.1 页脚标注 "39th Conference on Neural Information Processing Systems (NeurIPS 2025)"，但 arXiv 戳记为 2025 年 5 月 8 日（早于 NeurIPS 2025 录用结果公布时间），该会议信息未经独立核实，本文按预印本处理并客观记录原文多处公式与回测瑕疵。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 数据字段与预处理（Section 3.1 & 3.3.1）

- 标的：SHFE 白银期货 `Ag2312`（交割月 2023-12）。
- 采集频率：**500ms 盘口变化切片**（即国内 CTP 一档行情 snapshot），字段：`UpdateTime`, `UpdateMillisec`, `LastPrice`, `Volume`, `BidPrice1`, `BidVolume1`, `AskPrice1`, `AskVolume1`。
- 归一化（Eq. 12）：Min-Max 归一化 $X_{\text{norm}} = (X - X_{\min})/(X_{\max} - X_{\min})$（注：若在全数据集上取 $X_{\min}, X_{\max}$ 而非滚动训练集统计量，存在未来函数风险）。
- 输入形态：Quantile LSTM 使用 `window_size_in = 30`、`window_size_out = 1`；**FutureQuant Transformer 仅使用序列长 5、单特征（LastPrice）**（p.6 Model setting）。

### 2.2 分位数回归与 Pinball Loss（Section 2.6, Eq. 3–5）

目标条件分位函数：$q_\beta(x) = \min\{y \in \mathbb{R} \mid P_Y(Y \le y \mid X = x) \le \beta\}$，预测区间 $\hat{C}_\beta(x) = [\hat{q}_{\beta_{\text{lo}}}(x), \hat{q}_{\beta_{\text{hi}}}(x)]$（$\beta_{\text{lo}} = \beta/2, \beta_{\text{hi}} = 1-\beta/2$）。

Pinball Loss（Eq. 5）：
$$\mathcal{L}_{\beta,i} = \begin{cases} (1 - \beta) \cdot (\hat{q}_\beta(x_i) - y_i), & \text{if } \hat{q}_\beta(x_i) \ge y_i \\ \beta \cdot (y_i - \hat{q}_\beta(x_i)), & \text{if } \hat{q}_\beta(x_i) < y_i \end{cases}$$

### 2.3 FutureQuant Transformer 架构（Section 3.2.2, Eq. 6–11, Fig. 1）

- 放弃 Time2Vec 位置编码（文中称测试 3 种实现效果变差，最终保留最佳版本，未给出明确消融表）；以 `LayerNormalization` 替代 `BatchNormalization`：
  $$X_{\text{norm}} = \frac{X - \mu}{\sigma} \odot \gamma + \beta$$
- **4 个 Transformer Encoder 块**，每块含：Multi-Head Attention（$\text{softmax}(QK^\top/\sqrt{d_k})V$）+ Dropout + 残差连接 + 1D 卷积层（`ReLU(Conv1D(X))`）+ 残差连接；
- **Pooling 与输出头**：`GlobalAveragePooling1D(X) = \frac{1}{n}\sum_{i=1}^n X_i` + 2 层 ReLU 全连接层 → 输出 5 个条件分位点 **`{0.05, 0.10, 0.50, 0.90, 0.95}`**。

### 2.4 预测区间评估指标（Section 4.3.1, Eq. 13–15, Table 1）

$$\text{PICP} = \frac{1}{n}\sum_{i=1}^n \mathbf{1}\{y_i \in [L_i, U_i]\}, \quad \text{PINAW} = \frac{1}{n\Delta y}\sum_{i=1}^n (U_i - L_i), \quad \Delta y = y_{\max} - y_{\min}$$
原文 Eq. (15) 给出的修正 CWC 指标（$\eta=30$，目标 90% 置信区间 $[0.05, 0.95]$）：
$$\text{CWC} = (1 - \text{PINAW}) \cdot \exp\!\left[-\eta \cdot \big(\text{PICP} - (1 - \beta)^2\big)\right]$$

> **原文公式勘误提示（经 p.10 图像复核）**：Eq. (15) 存在两处异常——① 标准平方惩罚应为 $(\text{PICP} - (1-\beta))^2$ 而非 $\text{PICP} - (1-\beta)^2$；② 若按字面 $(1-\text{PINAW})\exp(\cdot)$ 计算，$\text{PICP}=0.962$、$1-\beta=0.9$ 时指数项接近 $\exp(-30\times 0.152)\approx 0.01$，不可能得到 Table 1 中的 `3.175`（且文中解释“CWC 越低越窄越好”）。复现评估时应改用标准 PICP + PINAW + Winkler/CRPS 评分。

**模型区间预测对比（Table 1，原文报告值）**：

| 模型 | PICP（目标 0.90） | CWC（原文口径） |
| :--- | ---: | ---: |
| Quantile Gradient Boosting Regression | 0.144 | 24.923 |
| Quantile Linear Regression | 0.541 | 14.034 |
| Quantile LSTM | 0.549 | 14.085 |
| Quantile TCN | 1.000 | 20.609 |
| Quantile-Attention-LSTM | 0.998 | 7.246 |
| **FutureQuant Transformer** | **0.962** | **3.175** |

### 2.5 交易规则与回测报告（Section 4.3.2–4.5, Algorithm 1, Tables 2–5）

使用模型预测的 5 个分位点（0.05, 0.10, 0.50, 0.90, 0.95）构建分位布林带（Quantile Bollinger Band），并基于 5 个分位预测价格用最小二乘法拟合预测偏度（skewness）与峰度（kurtosis）；结合 RSI 与 ATR 构建规则（**Algorithm 1，经 p.11 图像核验**）：
- **买入信号**：`RSI < 30` 且 `price < threshold × lowerBand` 且 `1% ≤ ATR < 3%`（若 `ATR ≥ 3%` 则空仓 `"None"`）；
- **卖出信号**：`RSI > 70` 且 **`price > threshold × lowerBand`**（原文第 11 行明显疑似笔误，应为 `upperBand`）且 `1% ≤ ATR < 3%`；
- 未公开 `threshold` 具体数值、RSI/ATR 计算周期、开平仓滑点与手续费、样本起止日期及训练集/测试集切分。

**原文报告的策略指标（Tables 2–4）**：

| 指标 | Quantile-Attention LSTM | FutureQuant Transformer | 真实值上界参考（Table 3） |
| :--- | ---: | ---: | ---: |
| 30 分钟窗口累计收益 | 0.102117% | **0.1193%** | 0.175% |
| 回撤 > 0.001 次数（Fig. 5–6） | 320 | **193** | 未报告 |
| 原文外推 1 个月累计收益 | 12.254% | 14.316% | 21% |
| 原文外推 1 年累计收益 | 154.400% | 180.381% | 264.6% |
| 波动率 / 最大回撤 | 未报告 | 未报告 | 1.653 / -35.997% |

> **重大回测核验警示**：① 原文 1 个月与 1 年收益系简单线性乘数外推（如 `0.1193% × 120 ≈ 14.316%`、`0.175% × 120 = 21%`、`21% × 12.6 = 264.6%`），既未复利也未考虑夜盘/日盘交易时长与重叠持仓；② **完全未扣除手续费与买卖价差**（白银期货单跳 1 元/千克，盘口滑点与日内平今仓手续费对 30 分钟 0.12% 收益极度敏感）；③ Table 3 显示使用“真实未来值”回测时最大回撤仍达 `-35.997%`、波动率 `1.653`。因此严禁将上述收益数字视为实盘预期。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：
  - 原文为单品种商品期货 500ms 快照超短线分布预测，不直接适用 A 股日频选股。其“**Pinball Loss 多分位数输出 → 区间宽度（不确定性）+ 五分位偏度/峰度**”范式可迁移至 A 股指数/ETF 波动率预测与尾部风险控制（如预测未来 5 日收益 5%/10%/50%/90%/95% 分位，用于仓位缩放或避开极端左尾）。

- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：不建议直接使用原文未经验证的 Algorithm 1 硬阈值反转规则；建议将“Transformer 分位数分布预测头（5/10/50/90/95%）”作为 **1m/5m/15m K 线 CTA 策略的动态止盈止损带宽与波动率过滤模块**。
  - **可用 500ms 五档快照近似替代 L3**：**原生就是 500ms 国内 CTP 一档快照数据**（`LastPrice`, `Volume`, `BidPrice1/Vol1`, `AskPrice1/Vol1`），国内所有商品、股指、国债期货及 ETF 期权均可无缝升级至 **五档快照（L1/L2）** 获取更完整盘口失衡与挂单深度特征（作者仅使用了 `LastPrice` 单特征，浪费了已采集的买卖一价量！）。
  - **依赖逐笔委托无法直接复现**：无 L3 逐笔依赖。

- **高频做市/执行 (`hft_maker`)**：
  - 在高频做市与最优执行中，**条件分位预测区间（如 5%–95% 未来 5s–30s 价格变动区间）** 比点预测 mid-price 更有价值：
    - 可直接指导 **动态报价半价差**（$w_{\text{half}} \propto \hat{q}_{0.90} - \hat{q}_{0.10}$）；
    - 当五分位偏度显著左偏/右偏时自动调整库存倾斜（inventory skew）；
    - 当预测区间宽度超出阈值（类似原文 `ATR ≥ 3%` 休眠条件）时自动撤单避险，防范毒性订单流冲击。
  - 工程落地须补全滚动归一化、真实成交成本与排队优先级撮合模拟，且 Transformer 仅输入序列长 5 在 GPU/ONNX 上推理延迟完全可控。

- **可直接落地的候选因子/信号表达式清单**：
  1. `KB_arxiv_2505_05595_01_QUANTILE_BOLL_BAND`：基于 Pinball Loss Transformer 预测的五分位动态价格带 $\{\hat{q}_{0.05}, \hat{q}_{0.10}, \hat{q}_{0.50}, \hat{q}_{0.90}, \hat{q}_{0.95}\}$。
  2. `KB_arxiv_2505_05595_02_PRED_INTERVAL_WIDTH`：预测区间归一化宽度（PINAW / 不确定性因子）$(\hat{q}_{0.95} - \hat{q}_{0.05}) / \Delta y$。
  3. `KB_arxiv_2505_05595_03_PRED_SKEW_KURT`：基于五分位预测价格拟合的预期条件偏度与峰度风险指标。
  4. `KB_arxiv_2505_05595_04_RSI_ATR_QBAND_REV`：结合分位带、RSI(30/70) 与 ATR(1%–3%) 波动率过滤的超买超卖反转信号（落地须修正原文卖出侧 `lowerBand` 笔误为 `upperBand` 并补充成本回测）。
