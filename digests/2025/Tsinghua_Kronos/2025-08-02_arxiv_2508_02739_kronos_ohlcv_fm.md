---
schema_version: '2.0'
doc_id: arxiv_2508_02739
title: 'Kronos: A Foundation Model for the Language of Financial Markets'
source_type: academic_paper
institution: Tsinghua_Kronos
institution_type: academic
source_channel: arxiv
series: AAAI 2026
authors:
- Yu Shi
- Zongliang Fu
- Shuo Chen
- Bohan Zhao
- Wei Xu
- Changshui Zhang
- Jian Li
report_date: '2025-08-02'
year: '2025'
publish_date: '2025-08-02'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
applicable_assets:
- equity
- etf_lof
- futures_commodity
- futures_index
- fx_crypto
migration_matrix:
  cn_equity: direct
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: adapt_needed
research_domain: ai_ml_infrastructure
strategy_tracks:
- cs_multifactor
- cta_trend_momentum
- dl_rl_gp_mining
economic_l1:
- ml_composite_meta
- volatility_higher_moments
- momentum_trend
economic_l2:
- dl_sequence_embedding
- realized_vol_idiosyncratic
- ts_momentum
input_freq: intraday_multi_min
holding_horizon: multi_horizon
data_tiers:
- price_daily_ohlcv
- price_intraday_1m
reproducibility: needs_feature_eng
methodology:
- deep_learning
- time_series_signal
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- arXiv:2508.02739
source_url: https://arxiv.org/abs/2508.02739
digest_rel_path: digests/2025/Tsinghua_Kronos/2025-08-02_arxiv_2508_02739_kronos_ohlcv_fm.md
abstract: Kronos 是专为金融 K 线（OHLCVA）打造的开源时序基础模型家族（24.7M/102.3M/499.2M 参数），引入基于二元球面量化（BSQ）的层次化粗细双子 Token 化器（k=20, n=2，词表 2^20 压缩为双 2^10）与自回归交叉注意力解码器，在 45 个全球交易所逾 120 亿条 K 线数据上纯金融预训练。零样本下价格预测 RankIC 较最强通用 TSFM 提升 93%、波动率 MAE 降低 9%、合成 K 线保真度提升 22%，且 CSI300/CSI800 模拟回测平均超额年化达 20.84%（IR=1.6491）。
---

# Kronos：面向金融 K 线语言的多市场基础模型（AAAI 2026）

## 1. 元数据与来源说明

- **论文标题**：*Kronos: A Foundation Model for the Language of Financial Markets*
- **作者与机构**：Yu Shi†, Shuo Chen, Bohan Zhao, Wei Xu, Jian Li（清华大学交叉信息研究院 IIIS）；Zongliang Fu†, Changshui Zhang（清华大学自动化系）
- **发表与日期**：arXiv:2508.02739v1 `[q-fin.ST]`（2025-08-02；本地文件名标注 AAAI 2026）
- **来源链接**：[arXiv:2508.02739](https://arxiv.org/abs/2508.02739)｜开源模型：`https://github.com/shiyu-coder/Kronos`
- **本地核验来源**：`raw_sources/github/arxiv_pdfs/2508.02739_Kronos_OHLCV_FM_AAAI2026.pdf`（全 36 页文本及第 5–7 页图表/消融表核验）

## 2. 核心逻辑、精确公式与实现口径

### 2.1 两阶段框架：BSQ 层次化 K 线 Token 化与交叉注意力自回归

输入为 $D=6$ 维连续 OHLCVA 序列（Open, High, Low, Close, Volume, Amount），先分维做 Z-score 标准化并裁剪至 $[-5, 5]$（Appendix C）；缺失价格视作序列硬断点切分，成交量/成交额缺失填 0 且训练期以 5% 概率随机置零增强鲁棒性（Appendix B，含 1min–Weekly 分频段价格跳变/低流动性/停滞过滤 Table 4）。

1. **Stage 1：BSQ（Binary Spherical Quantization）层次化分词器**
   将 $k$-bit（$k=20$）二值球面编码拆分为等长粗子 Token $b_t^c$ 与细子 Token $b_t^f \in \{-1, 1\}^{k/2}$，把词表参数从 $2^{20}=1,048,576$ 降至双 $2^{10}=1,024$（参数量压缩 **99.8%**：Kronos-base 词表参数从 1,744.8M 降至 3.4M，Table 12）。联合训练目标（Eq. 2）：
   $$\mathcal{L}_{\text{tokenizer}} = \mathcal{L}_{\text{coarse}} + \mathcal{L}_{\text{fine}} + \lambda \mathcal{L}_{\text{quant}}, \quad \lambda = 1$$
   其中 $\mathcal{L}_{\text{coarse}} = \mathbb{E}\|x - E_{\text{dec}}(b^c)\|^2$ 迫使粗子 Token 编码主结构，$\mathcal{L}_{\text{fine}} = \mathbb{E}\|x - E_{\text{dec}}(b)\|^2$ 编码残差细节；BSQ 关键超参 $\beta=0.05, \gamma_0=1.0, \gamma=1.1, \zeta=0.05$，量化失真满足严格上界 $\mathbb{E}\|u - \hat{u}\| < \sqrt{2 - 2/\sqrt{L}} < \sqrt{2}$（Appendix H Q2）。码本利用率：**粗码本 `97.66%`、细码本 `85.25%`**（Table 11）。

2. **Stage 2：层次化自回归解码器（Decoder-only Transformer + RoPE + RMSNorm）**
   融合输入嵌入 $v_i = W_{\text{fuse}}([e_c(b_i^c); e_f(b_i^f)])$ 并叠加 5 维时间周期嵌入（minute-of-day, hour-of-day, day-of-week, day-of-month, month-of-year）。条件概率链式分解（Eq. 4–8）：
   $$p(b_t \mid b_{<t}) = p(b_t^c \mid b_{<t}) \cdot p(b_t^f \mid b_{<t}, b_t^c)$$
   $$p(b_t^c \mid b_{<t}) = \text{softmax}(W_c h_t), \qquad h_t^{\text{update}} = \text{CrossAttn}\bigl(q=e_c(\hat{b}_t^c), k=v=h_t\bigr), \qquad p(b_t^f \mid b_{<t}, b_t^c) = \text{softmax}(W_f h_t^{\text{update}})$$
   训练时用**模型自身采样** $\hat{b}_t^c$ 而非 teacher-forcing，降低曝光偏差；目标为双步负对数似然 $\mathcal{L}_{ar}$。上下文上限 **512 tokens**。

### 2.2 模型家族与预训练语料（Table 1, 5, 13）

| 模型 | 层数 | $d_{\text{model}}$ | $d_{\text{ff}}$ | Heads | 词表 ($2^k$) | 总参数量 | LR / Weight Decay |
|---|---:|---:|---:|---:|---:|---:|---|
| Kronos-small | 8 | 512 | 1024 | 8 | $2^{20}$ | 24.7M | `1e-3` / `0.01` |
| Kronos-base | 12 | 832 | 2048 | 16 | $2^{20}$ | 102.3M | `5e-4` / `0.05` |
| Kronos-large | 18 | 1664 | 3072 | 32 | $2^{20}$ | 499.2M | `2e-4` / `0.10` |

- **预训练语料**：>120 亿条 K 线，覆盖 **45 个全球交易所**、7 种时间粒度（1min–Weekly），含股票、ETF、中国期货（Table 13：75 品种、6,331.9 万条，自 2010-01-01）、外汇（1,023 货币对）、加密货币；对期货/外汇/加密实施重采样防股票主导。**严格时间切分**：预训练截止 `2024-06`，所有测试自 `2024-07` 起。

### 2.3 下游信号构造与核心实验结果

- **推理超参（Table 6）**：价格/收益预测与回测用 `T=0.6, top-p=0.90, N=10` 次蒙特卡洛采样均值（Test-Time Scaling，Fig. 7 显示随 $N=1\to 20$ 单调提升）；波动率预测 `T=0.9, top-p=0.90, N=1`；合成生成 `T=1.0, top-p=0.95, N=1`。
- **衍生因子与信号公式（Eq. 11–13）**：
  - 预测收益率：$\hat{r} = \hat{p}_{t+H}/p_t - 1$
  - 生成式已实现波动率：$\hat{\sigma}^2 = \sum_{i=1}^{H-1} \bigl(\log(\hat{p}_{i+1}) - \log(\hat{p}_i)\bigr)^2$
  - 回测多步平均预期收益信号：$R_{t \to t+H} = \frac{\frac{1}{H}\sum_{i=1}^H \hat{p}_{t+i} - p_t}{p_t}$

**表 A：五大任务汇总核心表现（Tables 10, 14–21，11 市场/交易所平均）**

| 任务（指标） | Kronos-small | Kronos-base | Kronos-large | 最强基线（对照） |
|---|---:|---:|---:|---|
| 价格预测（IC / RankIC） | 0.0431 / 0.0254 | 0.0435 / 0.0258 | **0.0440 / 0.0267** | Time-MOE-B `0.0174 / 0.0138`（Full-shot TimesNet `0.0317 / 0.0143`） |
| 收益预测（IC / RankIC） | 0.0665 / 0.0622 | 0.0682 / 0.0634 | **0.0702 / 0.0675** | Moirai-B RankIC `0.0533` / Time-MOE-S IC `0.0495` |
| 已实现波动率（MAE↓ / $R^2$↑） | 0.0384 / 0.2490 | 0.0372 / 0.2470 | **0.0370 / 0.2624** | GARCH `0.0405 / 0.2323`（Moment-B `0.0444 / 0.1468`） |
| 合成 K 线判别分 / TSTR RankIC | 0.2876 / 0.0268 | 0.3009 / 0.0275 | **0.3048 / 0.0282** | DiffusionTS `0.2504 / 0.0102` |
| A 股回测 CSI300（AER / IR） | 0.1805 / 1.2394 | 0.1911 / 1.3782 | **0.2193 / 1.4177** | Moment-large `0.1655 / 1.1993` |
| A 股回测 CSI800（AER / IR） | 0.1772 / 1.6050 | 0.1867 / 1.6652 | **0.1974 / 1.8805** | Moment-large `0.1707 / 1.5361` |
| **A 股回测均值（AER / IR）** | 0.1789 / 1.4222 | 0.1889 / 1.5217 | **0.2084 / 1.6491** | Moment-large `0.1681 / 1.3677` |

- *回测参数（Appendix D）*：Qlib 引擎，CSI300 `k=50, n=5`，CSI800 `k=200, n=10`，最短持有 5 日，单边交易成本 `0.15%`。
- **关键架构消融（Table 2）**：连续回归 Direct-AR（Price RankIC `0.0149`, Vol $R^2$ `0.1608`） < 连续 Student-t 混合 Prob-AR（`0.0102`, `0.1383`） < 并发子 Token Kronos-Parallel（`0.0226`, `0.1784`） < **Kronos-small 顺序粗细预测（`0.0254`, `0.2490`）**。分词器消融（Table 9）：Transformer 层次损失（MAE `0.0785`）几乎无损于标准损失（`0.0781`），显著优于 CNN（`0.0916`）。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：**直接适用（`direct`）**。已开源权重，零样本即可在 CSI300/CSI800 上作为强基座产生多步预期收益 $R_{t\to t+H}$ 与实现波动率 $\hat{\sigma}^2$ 因子；也可提取冻结 Transformer 末层隐状态 $h_t$ 作为特征喂入下游 GBDT/MLP，或与公式化因子库正交融合（FactorMiner Table 8 已证实 Chronos-2 类端到端 TSFM 与 110 公式因子库相关系数仅 `0.0399`）。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - *可直接用于分钟/日频 CTA*：**高度直接适用（`direct`）**。预训练语料已显式包含 75 个中国期货品种（1m/5m/15m/D，6,331.9 万条），且 BSQ 球面量化天然对**重尾跳空与极值异常稳健**；其 $R_{t\to t+H}$ 与生成式 $\hat{\sigma}^2$ 可直接用于单品种时序 CTA 趋势与波动率择时、头寸动态波动率目标化（Volatility Targeting）。国债期货波动较小，建议对 `T` 与重采样频率调优并做微调。
  - *可用 500ms 五档快照近似替代 L3*：Kronos 原生面向 OHLCVA K 线，可直接由 500ms 快照聚合成 10s/30s/1min Bar 输入（需关注推理延迟与 `N=10` 采样计算开销）。
  - *依赖逐笔委托无法直接复现*：无 L3 逐笔委托依赖。
- **高频做市/执行 (`hft_maker`)**：499M/102M 模型推理较慢（不适合微秒报价路径），但 **Kronos-small（24.7M）** 可在异步线程生成未来 1–5 分钟的**合成价格路径分布与条件实现波动率 $\hat{\sigma}^2$**，用作做市商动态价差/库存厌恶系数 $\gamma\sigma^2$ 的实时先验输入，或用于离线生成**高保真合成压力测试 K 线**训练 RL 执行代理（TSTR 思路）。
- **可直接落地的候选因子/信号表达式清单**：
  1. `KB_arxiv_2508_02739_01`：BSQ 层次化粗细双子 Token 量化目标（Eq. 2，可复用于盘口/分钟 Bar 离散化）。
  2. `KB_arxiv_2508_02739_02`：层次化粗细条件自回归与交叉注意力分解（Eq. 4–8）。
  3. `KB_arxiv_2508_02739_03`：多步平均预期收益 Alpha 信号 $R_{t\to t+H} = (\frac{1}{H}\sum_{i=1}^H \hat{p}_{t+i} - p_t)/p_t$。
  4. `KB_arxiv_2508_02739_04`：生成式未来实现波动率信号 $\hat{\sigma}^2 = \sum_{i=1}^{H-1} (\log \hat{p}_{i+1} - \log \hat{p}_i)^2$。
