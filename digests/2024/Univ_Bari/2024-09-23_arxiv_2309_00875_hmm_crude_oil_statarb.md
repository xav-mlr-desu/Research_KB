---
schema_version: '2.0'
doc_id: arxiv_2309_00875
title: A Hidden Markov Model for Statistical Arbitrage in International Crude Oil Futures Markets
source_type: academic_paper
institution: Univ_Bari
institution_type: academic
source_channel: arXiv
series: q-fin.GN
authors:
- Viviana Fanelli
- Claudio Fontana
- Francesco Rotondi
report_date: '2024-09-23'
year: '2024'
publish_date: '2024-09-20'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- futures_commodity
applicable_assets:
- futures_commodity
- futures_index
- futures_treasury
- fx_crypto
- multi_asset
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: native
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: derivatives_arb
strategy_tracks:
- cta_term_structure_carry
- index_futures_basis_arb
economic_l1:
- valuation_carry_term
- reversal_mean_reversion
- momentum_trend
economic_l2:
- futures_roll_basis_carry
- gap_reversion
- lead_lag_spillover
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- statistical_econometric
- time_series_signal
- pricing_arbitrage
kb_status: tier1_verified
external_report_ids:
- arXiv:2309.00875v2
source_url: https://arxiv.org/abs/2309.00875
digest_rel_path: digests/2024/Univ_Bari/2024-09-23_arxiv_2309_00875_hmm_crude_oil_statarb.md
abstract: "首次联合检验 Brent、上海 INE 原油（换算为美元）与 WTI 三地原油期货的 Johansen 协整关系，发现存在唯一协整向量（$S_t = F_t^B - 0.6982 F_t^S - 0.3402 F_t^W + 0.4322$），且上海原油误差修正速度（$\alpha_S = 0.4226$）远快于 Brent（0.0640）与 WTI（0.0684）。对价差构建隐马尔可夫区制切换 Ornstein-Uhlenbeck（OU-HMM）模型，并以 Elliott-Erlwein-Mamon 在线滤波 EM 算法动态估计参数。2022-07 至 2023-06 样本外在保守 80bps 交易成本下，PredI（预测区间）年化收益 72.77%、SR=1.0108，ProbI 年化收益 56.37%、SR=1.0849，显著优于传统 Brent-WTI-Dubai（20bps 下最高 7.22%）及两两配对。"
---

# A Hidden Markov Model for Statistical Arbitrage in International Crude Oil Futures Markets

## 1. 元数据与来源说明

- **论文标题**：A Hidden Markov Model for Statistical Arbitrage in International Crude Oil Futures Markets
- **作者**：Viviana Fanelli（University of Bari Aldo Moro）、Claudio Fontana（University of Padova）、Francesco Rotondi（Bocconi University，通讯作者）
- **机构**：University of Bari Aldo Moro（第一作者，`Univ_Bari`，academic），联合 University of Padova 与 Bocconi University
- **日期**：论文标注日期 2024-09-23；arXiv v2 提交日期 2024-09-20（`arXiv:2309.00875v2 [q-fin.GN]`）
- **来源链接**：[https://arxiv.org/abs/2309.00875](https://arxiv.org/abs/2309.00875)
- **本地源与核验口径**：`/home/xav/project/Research_KB/raw_sources/github/track_a/CTA-Quant-Papers/52_HMM_Statistical_Arbitrage_Crude_Oil_Fanelli2023.pdf`（25 页）；已通过 `pdftotext -layout` 提取全文，并核验第 1、12、13、14、20 页图像（Table 1–3、Eq. 4.1 及 Table 6）。
- **关键词 / JEL**：Pairs trading; crude oil futures; cointegration; spread process; mean-reverting process; regime switching; stochastic filtering; EM algorithm；JEL: C51, C58, G11, G15。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 三地原油期货协整与 OU-HMM 价差模型（Section 2.1 & 4.1）

设 Brent ($F_t^B$)、上海 INE 原油（人民币计价折算美元，$F_t^S$）、WTI ($F_t^W$) 三个 1 月期连续期货价格构成协整价差（Eq. 2.1）：

$$
S_t := \lambda_0 + \sum_{i \in \{B, S, W\}} \lambda_i F_t^i
$$

数据区间为 **2018-03-26**（INE 原油上市日）至 **2023-06-30**（共 1,374 个日频观测、274 个周频观测）；训练期截至 2022-06-30，样本外测试期为 **2022-07-01 至 2023-06-30**（261 个日频 / 52 个周频观测）。

- **周频协整检验（Table 1 & 2，p.12–13）**：ADF/PP/breakpoint Perron 单位根检验 $p$ 值均 $> 0.83$，一阶差分 $p \le 1\%$，确认为 $I(1)$ 序列。SBIC 选定 VAR(2)；Johansen 迹检验在 $r=0$ 时统计量 **36.107**（临界值 35.193，$p = 0.039$），$r \le 1$ 时 **10.648**（$p = 0.603$），支持唯一协整关系。
- **协整价差与误差修正速度（Eq. 4.1，p.13）**：

$$
S_t = F_t^B - 0.6982 F_t^S - 0.3402 F_t^W + 0.4322
$$

  VECM 调整系数向量为 $\boldsymbol{\alpha} = [0.0640,\; \mathbf{0.4226},\; 0.0684]^\top$——**上海 INE 原油向长期均衡回归速度约为 Brent 与 WTI 的 6.2–6.6 倍**，成为三腿套利超额收益的核心来源。

价差 $S_t$ 由 $N$ 状态隐马尔可夫链 $X_t \in \{e_1, \dots, e_N\}$（转移矩阵 $\Pi$）驱动的 OU-HMM 刻画（Eq. 2.2）：

$$
dS_t = a(X_t)\bigl(\beta(X_t) - S_t\bigr)\,dt + \xi(X_t)\,dW_t
$$

按步长 $\Delta$ 离散化得到（Eq. 2.3–2.4）：

$$
y_{t+1} = \gamma(X_t) + \alpha(X_t) y_t + \eta(X_t) z_t, \qquad z_t \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0, 1)
$$

$$
\alpha(X_t) = e^{-a(X_t)\Delta}, \qquad \gamma(X_t) = \beta(X_t)\bigl(1 - e^{-a(X_t)\Delta}\bigr), \qquad \eta(X_t) = \xi(X_t)\sqrt{\frac{1 - e^{-2a(X_t)\Delta}}{2a(X_t)}}
$$

### 2.2 在线滤波 EM 估计算法（Section 2.2 & Remark 2.1）

采用 Elliott et al. (1995) 与 Erlwein & Mamon (2009) 的测度变换（$\mathbb{P} \to \tilde{\mathbb{P}}$）递推滤波更新潜状态 $\hat{X}_t = \mathbb{E}[X_t \mid \mathcal{F}_t^y]$ 与充分统计量（跳转次数 $\hat{J}^{ij}_t$、占时 $\hat{O}^i_t$、观测矩 $\hat{T}^i_t(f)$），似然对角矩阵为（Eq. 2.6）：

$$
d_t^{ii} = \frac{1}{\eta_i}\exp\left[-\frac{1}{2}\left(\frac{(y_t - y_{t-1}\alpha_i - \gamma_i)^2}{\eta_i^2} - y_t^2\right)\right]
$$

关键数值实现细节（Remark 2.1）：① 初始 20 个日频观测用 OLS 拟合 AR(1)，$N=2$ 时以 $1.3\times$ 与 $0.7\times$ 偏移初始化两状态，$\hat{\pi}_{11}^{(0)} = 0.6, \hat{\pi}_{22}^{(0)} = 0.5$ 破对称；② 分母截断保护（新估计值不超过上期 10 倍/不低于 1/10）；③ **批处理更新 $m = 10$ 日**（每两周刷新参数，每日更新滤波状态）。

> **严谨勘误**：原文 Eq. (2.8) 存在两处排版笔误：① $\hat{\eta}_i^{(t+1)}$ 左侧漏写平方符号，右侧分母误印刷为 $\hat{T}_t^i(y_t^2)$（应为 $\hat{O}_{t+1}^i$）且交叉项漏 `-2` 系数；② $\hat{\pi}_{ij}^{(t+1)}$ 分母误印为 $\hat{O}_{t+1}^j$（应为 $\hat{O}_{t+1}^i$）。另外 Eq. (3.1) 日收益公式写作 $r_t = S_t \frac{S_t - S_{t-1}}{V_t^S} - c|S_t - S_{t-1}|$，实盘复现应采用标准的头寸符号 $-\operatorname{sign}(S_{t-1})\frac{S_t - S_{t-1}}{V_t^S}$ 并对交易成本项按名义敞口 $V_t^S$ 归一化。

Schwarz IC 优选 **$N = 2$** 个状态，训练期末点估计（Table 3，p.14）：

| 参数 | $\gamma$ | $\alpha$ | $\eta$ | $\beta$（连续） | $a$（连续） | $\xi$（连续） | 驻留概率 $\pi_{ii}$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| State 1 | 0.1632 | 0.8077 | 1.4312 | 0.8490 | 53.3830 | 25.0833 | 0.7138 |
| State 2 | 0.0869 | 0.7313 | 1.4832 | 0.3233 | 78.2361 | 27.2027 | 0.6640 |

### 2.3 五种统计套利开仓规则与统一平仓规则（Section 3.1）

所有策略统一在 $S_t > 0$ 时做空组合 $\lambda$、$S_t < 0$ 时做多组合 $\lambda$，**统一平仓规则为价差穿越零轴（变号）**。前瞻时刻预测均值与方差：$\mathbb{E}[S_t \mid \mathcal{F}_{t-1}^y] = \hat{\gamma}^{(t-1)}(\hat{X}_{t-1}) + \hat{\alpha}^{(t-1)}(\hat{X}_{t-1})S_{t-1}$，$\operatorname{Var}[S_t \mid \mathcal{F}_{t-1}^y] = (\hat{\eta}^{(t-1)}(\hat{X}_{t-1}))^2$。

1. **PV（Plain Vanilla）**：只要 $S_t \ne 0$ 即开仓。
2. **ProbI（Probability Interval / 布林带）**：$S_t \notin (\hat{\mu}_{t-1-n:t-1} \pm q_{0.975}\hat{\sigma}_{t-1-n:t-1})$（等价于 $|z_t| > 1.96$）。
3. **PredI（Prediction Interval，OU-HMM）**：$S_t \notin \bigl(\mathbb{E}[S_t \mid \mathcal{F}_{t-1}^y] \pm q_{0.975}\sqrt{\operatorname{Var}[S_t \mid \mathcal{F}_{t-1}^y]}\bigr)$。
4. **RI（Realized Increment）**：已实现涨跌幅 $x_t = S_t/S_{t-1} - 1$ 超出经验 $[2.5\%, 97.5\%]$ 分位数。
5. **PI（Predicted Increment，OU-HMM）**：预测涨跌幅 $\hat{x}_t = \mathbb{E}[S_{t+1} \mid \mathcal{F}_t^y]/S_t - 1$ 超出经验 $[2.5\%, 97.5\%]$ 分位数。

### 2.4 样本外实证与跨组合对照（Section 4.2–4.4）

按含 INE 策略 $c = 80$ bps（含汇兑摩擦保守估计）、纯美元传统组合 $c = 20$ bps 评估（Table 4 & Table 6，p.17, 20；S&P 500 基准 $R = 16.43\%, SR = 0.8868$；DBO 原油 ETF 基准 $R = -25.46\%, SR = -0.6299$）：

| 期货组合 | 成本 $c$ | PV ($R$ / SR) | ProbI ($R$ / SR) | PredI ($R$ / SR) | RI ($R$ / SR) | PI ($R$ / SR) |
|---|---:|---:|---:|---:|---:|---:|
| **Brent-Shanghai-WTI** | 80 bps | 13.03% / 0.6082 | **56.37% / 1.0849** | **72.77% / 1.0108** | -1.43% / 0.4440 | 22.41% / 0.6836 |
| Brent-Shanghai | 80 bps | -59.05% / 0.003 | 36.29% / 0.8127 | -51.21% / 0.1319 | -24.11% / -1.0759 | -50.73% / 0.1704 |
| Shanghai-WTI | 80 bps | 无协整证据 | — | — | — | — |
| Brent-WTI | 20 bps | 11.39% / 0.8891 | 10.39% / 0.8314 | 10.47% / 0.8278 | 4.88% / 0.5404 | 11.40% / 0.8895 |
| Brent-WTI-Dubai | 20 bps | 6.45% / 0.6195 | 7.21% / 0.7115 | 7.22% / 0.6852 | 0.00% / 0.0363 | -0.60% / -0.0299 |
| Brent-Dubai | 20 bps | 1.24% / 0.171 | 5.65% / 0.5978 | -0.21% / 0.0295 | -0.61% / -0.2278 | -4.64% / -1.2266 |
| WTI-Dubai | 20 bps | 无协整证据 | — | — | — | — |

- **风险特征（Monte Carlo VaR，Table 5，$N_{sim}=1000$，p.18）**：BSW 三腿虽收益突出，但**尾部回撤远大于股指**：PredI 日度 $VaR_{99\%} = \mathbf{-10.16\%}$（$VaR_{95\%} = -5.80\%$），ProbI 日度 $VaR_{99\%} = \mathbf{-10.86\%}$（对比 S&P 500 仅 $-2.80\%$），需预留充足保证金缓冲。
- **稳健性检验（Figure 9–11）**：交易成本 $c$ 接近 100 bps 时 S&P 基准方才占优；缩短训练样本（向后推迟 $t_0$）会削弱协整稳定性，体现最低样本量要求；改变切分日 $t_B$（2021–2023）整体仍维持正收益。

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：`adapt_needed`。A 股个股融券成本高且受限，三腿协整 OU-HMM 价差策略更适合迁移至**同行业龙头配对/三元组合的多头相对价值轮动**或**A/H 两地上市溢价**均值回归，而无法直接照搬对称做空统计套利。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - **可直接用于分钟/日频 CTA**：**原生适用（`native`）**！尤其是国内已上市跨境联动品种（如 **INE 原油 SC vs Brent/WTI**、沪伦铜/铝/锌、豆油/棕榈油/菜油三元压榨价差、**股指期货 IF/IH/IC/IM 跨品种**、**国债期货 T/TF/TS/TL 碟式利差**）。特别值得强调的是，INE 原油作为新兴基准合约展现出极高误差修正速度（$\alpha_S = 0.4226$），但实盘必须严格对冲 **CNY/USD 汇率敞口**、对齐三地交易时段（上海夜盘 vs 伦敦/纽约连续交易），并使用标准头寸收益核算（修复原文 Eq. 3.1 隐患）。
  - **可用 500ms 五档快照近似替代 L3**：无需 L3 数据；在跨境/跨品种套利落地时，500ms 五档快照可用于估算三腿同步可成交 VWAP 与盘口冲击滑点，以防止单边成交（legging risk）。
  - **依赖逐笔委托无法直接复现**：无此依赖。
- **高频做市/执行（`hft_maker`）**：OU-HMM 在线滤波 EM 无需全量重训，可将协整价差 $S_t$ 替换为主力合约与关联标的（如 SC 与近远月 Brent）的秒级/分钟级合成公平价偏差。当前预测区间 `PredI` 突破即视为**统计套利开仓或做市库存偏斜信号**，而误差修正速度差异（$\alpha_S \gg \alpha_B, \alpha_W$）直接指示应优先在慢腿还是快腿挂单/吃单。
- **可直接落地的候选因子/信号表达式清单**：
  1. `KB_arxiv_2309_00875_01_BSW_COINT_SPREAD`：Brent-Shanghai-WTI 三腿协整价差 $S_t = F_t^B - 0.6982 F_t^S - 0.3402 F_t^W + 0.4322$。
  2. `KB_arxiv_2309_00875_02_OUHMM_PREDI_BAND`：OU-HMM 一步向前预测区间突破信号 `PredI`（BSW 80bps 下年化 72.77%、SR=1.0108）。
  3. `KB_arxiv_2309_00875_03_OUHMM_PI_SIGNAL`：OU-HMM 预测价差增幅分位信号 `PI`（BSW 80bps 下年化 22.41%、SR=0.6836）。
  4. `KB_arxiv_2309_00875_04_PROBI_ZSCORE_BAND`：滚动布林带 / Z-score 概率区间信号 `ProbI`（BSW 80bps 下年化 56.37%、SR=1.0849，换手更低）。
  5. `KB_arxiv_2309_00875_05_VECM_ADJUST_SPEED`：VECM 误差修正速度不对称度 $\alpha_S / (\alpha_B + \alpha_W)$（用于识别跨市场套利篮子中的“主导回归腿”）。
