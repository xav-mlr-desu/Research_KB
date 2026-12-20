---
schema_version: '2.0'
doc_id: arxiv_2106_04028
title: Deep Learning Statistical Arbitrage
source_type: academic_paper
institution: Stanford_MS&E
institution_type: academic
source_channel: arXiv cs.LG
series: arXiv Preprint
authors:
- Jorge Guijarro-Ordonez
- Markus Pelger
- Greg Zanotti
report_date: '2022-09-25'
year: '2022'
publish_date: '2022-09-25'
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
- etf_lof
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: adapt_needed
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: ai_ml_infrastructure
strategy_tracks:
- cs_multifactor
- dl_rl_gp_mining
- technical_morphology
economic_l1:
- reversal_mean_reversion
economic_l2:
- short_term_reversal
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
- fundamental_pit
reproducibility: ready_formula
methodology:
- deep_learning
- time_series_signal
- statistical_econometric
- signal_processing
kb_status: tier1_verified
external_report_ids:
- arXiv:2106.04028
source_url: https://arxiv.org/abs/2106.04028
digest_rel_path: digests/2022/Stanford_MSE/2022-09-25_arxiv_2106_04028_dl_statistical_arbitrage.md
abstract: 论文提出统计套利的统一三阶段概念框架：（1）利用条件潜因子模型（IPCA / PCA / Fama-French）构建正交残差套利组合；（2）用数据驱动的 2 层 CNN + 1 层 Transformer 时序滤波器从过去 30 日累计残差中提取局部形态与全局依赖信号；（3）以 FFN 映射为满足杠杆约束（|w^R|_1=1）的风险调整最优权重并端到端联合优化。在 1998–2016（样本外 2002–2016）美股约 550 只最大市值流动股日频实证中，基于 5 因子 IPCA 残差的 CNN+Transformer 夏普高达 4.16（年化均值 8.7%，波动 2.1%，FF8 α=8.3%，t=16），均值-方差目标下年化收益达 18.2%（SR 3.21），且较 Fourier+FFN（SR 1.90）与 OU+阈值（SR 0.97）分别提升约 2 倍与 4 倍。纳入现实交易摩擦（单边 5 bps 换手费 + 1 bp 融券费）后，IPCA 3–5 因子策略仍保留 SR 1.11–1.24；信号在重叠 22 日持有期下夏普仍大于 1（半衰期约 7 日）。
---

# Deep Learning Statistical Arbitrage（深度学习统计套利统一框架）

## 1. 元数据与来源说明

- **标题**：Deep Learning Statistical Arbitrage
- **作者**：Jorge Guijarro-Ordonez（Stanford Dept. of Mathematics）, Markus Pelger（Stanford MS&E）, Greg Zanotti（Stanford MS&E）
- **机构归属**：`Stanford_MS&E`（`academic`；目录名 `Stanford_MSE`）
- **版本与日期**：`arXiv:2106.04028v2 [cs.LG]`，稿件日期 **2022-09-25**（初稿 2019-03-15，arXiv 提交戳 2022-10-07，共 68 页）
- **来源链接**：<https://arxiv.org/abs/2106.04028>
- **核验方式**：全文 68 页 `pdftotext -layout` 逐节阅读，重点核对 Section II 模型定义、Tables I–IX 全部样本外实证与交易摩擦表、Appendix B OU/CNN+Trans 精确公式及 Appendix C Table A.II–A.X。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 三阶段统计套利统一框架（Section II, Eq. 1–6）

1. **残差套利组合构建（Eq. 1）**：将超额收益分解为条件因子模型 $R_{n,t} = \beta_{n,t-1}^\top F_t + \epsilon_{n,t}$，可交易因子模拟组合为 $F_t = (w_{t-1}^F)^\top R_t$，则残差组合为：
   $$\epsilon_t = \left(I_{N_t} - \beta_{t-1}(w_{t-1}^F)^\top\right) R_t = \Phi_{t-1} R_t \tag{1}$$
   **核心洞见**：直接对原始个股收益 $R_t$ 做时序建模（$K=0$）严重低效（因收益被少数公共因子主导且截面异质）；必须先投影提取低相关、近似平稳的**残差**，再对累计残差序列 $x = \operatorname{Int}(\epsilon_{n,t-1}^L) = [\epsilon_{n,t-L}, \sum_{l=1}^2 \epsilon_{n,t-L-1+l}, \dots, \sum_{l=1}^L \epsilon_{n,t-L-1+l}]$ 建模。
   实证对比三类因子模型（滚动无前视估计）：
   - **Fama-French**（$K \in \{1, 3, 5, 8\}$）：过去 **60 日** 滚动 OLS 估计载荷；
   - **PCA**（$K \in \{1, 3, 5, 8, 10, 15\}$）：过去 **252 日** 相关阵提取特征因子 + 过去 **60 日** 回归载荷；
   - **IPCA**（Kelly et al. 2019，46 个横截面排序中心化公司特征，Table A.I）：每年用过去 **240 个月** 月频数据滚动估计条件载荷映射函数 $\beta_{t-1} = \Gamma z_{t-1}$。
2. **时序信号提取 $\theta(\cdot)$**：$\theta_{n,t-1} = \theta(\operatorname{Int}(\epsilon_{n,t-1}^L))$，窗口 **$L = 30$ 日**（稳健性检验 $L = 60$ 日）。
3. **联合交易配置优化（Eq. 2–5）**：将残差权重 $w_{t-1}^\epsilon = \tilde{w}(\theta(\epsilon_{t-1}^L))$ 映射回股票权重并施加 $L_1$ 杠杆约束：
   $$w_{t-1}^R = \frac{w_{t-1}^{\epsilon\top}\Phi_{t-1}}{\|w_{t-1}^{\epsilon\top}\Phi_{t-1}\|_1} \tag{3}$$
   端到端优化年化 Sharpe 目标或均值-方差目标 $\max \mathbb{E}[w_{t-1}^{R\top} R_t] - \gamma \operatorname{Var}(w_{t-1}^{R\top} R_t)$（实验中 $\gamma = 1$）。

### 2.2 三类信号与配置模型精确公式（Section II.D & Appendix B）

1. **OU + 阈值基准（Avellaneda & Lee 2010 / Yeo & Papanicolaou 2017，Section II.D.1 & App. B.B）**：
   假设 $dX_t = \kappa(\mu - X_t)dt + \sigma dB_t$，由离散 AR(1) $X_{t+1} = a + b X_t + e_t$（$\Delta t = 1, b < 1$）估计：
   $$\hat{\kappa} = -\frac{\log(\hat{b})}{\Delta t}, \quad \hat{\mu} = \frac{\hat{a}}{1-\hat{b}}, \quad \frac{\hat{\sigma}}{\sqrt{2\hat{\kappa}}} = \sqrt{\frac{\hat{\sigma}_e^2}{1-\hat{b}^2}}$$
   当拟合优度 $R^2 > c_{\mathrm{crit}}$ 且偏离度 $s = \frac{X_L - \hat{\mu}}{\hat{\sigma}/\sqrt{2\hat{\kappa}}}$ 超过阈值 $c_{\mathrm{thresh}}$ 时反向开仓（最优基准 $c_{\mathrm{thresh}}=1.25, c_{\mathrm{crit}}=0.25$）。
2. **FFT + FFN（Section II.D.2）**：对 $L$ 日累计残差做离散傅里叶变换得系数 $\theta_{\mathrm{FFT}} = [a_0, \dots, a_{L/2}, b_1, \dots, b_{L/2-1}] \in \mathbb{R}^L$，输入 3 层 ReLU FFN（维度 `16-8-4`，dropout `0.25`）。
3. **2 层 CNN + 1 层 Transformer + FFN（主模型，Section II.D.3 & App. B.C, Eq. A.1–A.3）**：
   - **2 层因果/局部 CNN（带实例归一化与残差连接）**：$D = 8$ 个滤波器，卷积核大小 $D_{\mathrm{size}} = 2$（两层叠加感受野为 3 天）：
     $$y_{l,d}^{(0)} = b_d^{(0)} + \sum_{m=1}^{D_{\mathrm{size}}} W_{d,m}^{(0)} x_{l-m+1}^{(0)}, \qquad x_{l,d}^{(1)} = \mathrm{ReLU}\!\left(\frac{y_{l,d}^{(0)} - \mu_d^{(0)}}{\sigma_d^{(0)}}\right)$$
     $$y_{l,d}^{(1)} = b_d^{(1)} + \sum_{m=1}^{D_{\mathrm{size}}} \sum_{j=1}^D W_{d,j,m}^{(1)} x_{l-m+1,j}^{(1)}, \qquad \tilde{x}_{l,d} = \mathrm{ReLU}\!\left(\frac{y_{l,d}^{(1)} - \mu_d^{(1)}}{\sigma_d^{(1)}}\right) + x_l^{(0)}$$
   - **1 层多头自注意力 Transformer**：$H = 4$ 个注意力头，隐层维度 `HDN = 2D = 16`，dropout `0.25`，仅取最末步全局投影 $\theta_{\mathrm{CNN+Trans}} = h_L^{\mathrm{proj}}$ 送入 FFN 输出残差权重。
   - **滚动训练协议（Table A.II）**：训练窗口 **1000 日（4 年）**，每 **125 日** 重训，batch size = 125 日（非重叠时序块），Adam `lr=0.001`，100 epochs。

### 2.3 核心实证结果（美股约 550 只最大市值股，OOS 2002–2016，Tables I, III, IX & A.X）

**Table I（无摩擦，Sharpe 目标函数）**：

| 模型 | 因子 $K$ | FF SR | FF $\mu$ | FF $\sigma$ | PCA SR | PCA $\mu$ | PCA $\sigma$ | IPCA SR | IPCA $\mu$ | IPCA $\sigma$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **CNN+Trans** | 0 (原始收益) | 1.64 | 13.7% | 8.4% | 1.64 | 13.7% | 8.4% | 1.64 | 13.7% | 8.4% |
| CNN+Trans | 1 | 3.68 | 7.2% | 2.0% | 2.74 | 15.2% | 5.5% | 3.22 | 8.7% | 2.7% |
| CNN+Trans | 3 | 3.13 | 5.5% | 1.8% | **3.56** | **16.0%** | 4.5% | 3.93 | 8.6% | 2.2% |
| **CNN+Trans** | **5** | 3.21 | 4.6% | 1.4% | 3.36 | 14.3% | 4.2% | **4.16** | **8.7%** | **2.1%** |
| CNN+Trans | 15 | — | — | — | 2.30 | 7.6% | 3.3% | 4.17 | 8.4% | 2.0% |
| Fourier+FFN | 5 | 1.66 | 3.1% | 1.8% | 1.98 | 12.4% | 6.3% | 1.90 | 7.7% | 4.1% |
| OU+Thresh | 5 | 0.38 | 0.9% | 2.3% | 0.73 | 4.4% | 6.1% | 0.97 | 3.8% | 4.0% |

- **Alpha 显著性（Table II）**：`CNN+Trans` 在 `IPCA K=5` 下对 FF8 回归年化 $\alpha = 8.3\%$（$t_\alpha = 16^{***}, R^2 = 3.9\%$）；在 `PCA K=5` 下 $\alpha = 14.1\%$（$t_\alpha = 13^{***}, R^2 = 1.3\%$）。
- **均值-方差目标（Table III, $\gamma=1$）**：`CNN+Trans` 在 `PCA K=5` 达 $\mu = 19.6\%, \sigma = 7.1\%, \mathrm{SR} = 2.75$；在 `IPCA K=5` 达 $\mu = 18.2\%, \sigma = 5.7\%, \mathrm{SR} = 3.21$。
- **跨因子族相关性极低（Table A.VIII）**：不同因子族策略收益相关性仅 **0.21–0.44**（如 PCA5 vs IPCA5 为 **0.29**），具备极强分散化价值。

**Table IX & A.X（纳入现实交易摩擦：单边换手费 `5 bps` + 融券持有费 `1 bp/日`）**：
$$\mathrm{cost}(w_{t-1}^R, w_{t-2}^R) = 0.0005\|w_{t-1}^R - w_{t-2}^R\|_1 + 0.0001\|\min(w_{t-1}^R, 0)\|_1$$

| 因子 $K$ | IPCA Sharpe 目标 SR ($\mu$ / $\sigma$) | IPCA MV 目标 SR ($\mu$ / $\sigma$) | PCA Sharpe 目标 SR ($\mu$ / $\sigma$) | PCA MV 目标 SR ($\mu$ / $\sigma$) |
|---:|---:|---:|---:|---:|
| 0 | 0.52 (8.5% / 16.3%) | 0.22 (2.6% / 11.9%) | 0.52 (8.5% / 16.3%) | 0.22 (2.6% / 11.9%) |
| 1 | 0.85 (5.9% / 6.9%) | 0.86 (5.5% / 6.4%) | 0.88 (7.3% / 8.4%) | 0.79 (9.0% / 11.4%) |
| **3** | **1.24 (6.6% / 5.4%)** | **1.16 (6.9% / 5.9%)** | **0.90 (5.7% / 6.3%)** | 0.62 (4.7% / 7.6%) |
| **5** | **1.11 (5.5% / 5.0%)** | **1.02 (5.3% / 5.3%)** | **0.81 (4.5% / 5.6%)** | 0.68 (4.4% / 6.4%) |
| 10 | 0.98 (5.1% / 5.2%) | 1.04 (5.4% / 5.2%) | -0.08 (-0.4% / 4.8%) | -0.08 (-0.4% / 4.6%) |
| 15 | 0.94 (4.8% / 5.1%) | 1.02 (5.1% / 5.0%) | -0.87 (-3.7% / 4.3%) | -0.96 (-3.5% / 3.7%) |

- **关键结构解释（Section III.N, Figures 14–18）**：学出的注意力头呈现鲜明的**“慢涨急跌”非对称响应**——残差上行时注意力聚焦 30 日窗口**早期（前 20 日）**，下行时急剧聚焦**最近 10 日**，即自动学出 "escalators up, elevators down"。
- **信号持续性与稀疏性（Section III.K & III.M）**：重叠持有期下夏普**半衰期约 7 日**（1 日目标信号在 22 日持有期仍 SR > 1，针对 B 日直接优化可达 ~1.5）；仅交易权重最大的 **10%** 股票仍保留 SR > 2（无摩擦下）。
- **未报告/局限性**：未计入市场冲击成本；高 $K$ PCA（$K \ge 10$）在 `5 bps` 成本下转为负夏普；未考察涨跌停与 T+1 限制。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)

- **可用性（`adapt_needed`）**：A 股全市场（约 5000 股）虽受**融券难/成本高**约束（论文假设融券费仅 1 bp/日，A 股远高于此且券源受限），但两大核心发现可直接迁移：
  1. **用 IPCA / Barra 残差替代原始收益**作为 CNN+Transformer 的输入（大幅提升多头选股/行业增强信噪比，将预测目标变为剥离风格后的残差收益）；
  2. 将输出限制为**纯多头相对基准增强（如中证 500/1000 指增权重约束）或配合股指期货 IC/IM 对冲做市场中性**，并按 B=5/10 日直接优化多期持有目标以适配 A 股千一印花税/双边摩擦。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)

- **可直接用于分钟/日频 CTA**：**高度契合（`direct`）**！期货天生多空双向无融券成本、流动性高且摩擦远低于论文的 5 bps（国内主力商品期货单边约 0.5–2 bps）！
  - 可用 **PCA（$K=3\text{--}5$）** 或**板块因子残差**构建跨品种统计套利残差面板（黑色/能化/油脂/有色截面残差），再喂入同一套 `2-layer CNN + 1-layer Transformer` 提取 30 根 K 线（日线或 15m/30m 分钟线）的非对称均值回归+趋势混合形态！
  - 注意论文明确警示：PCA 因子数不要过度增加（$K=10, 15$ 叠加成本后收益迅速恶化），建议控制在 **$K = 2\text{--}5$**。
- **可用 500ms 五档快照近似替代 L3**：不需要 L3。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市/执行 (`hft_maker`)

- **概念映射**：将“截面因子残差”映射为同品种跨期/跨市场价差（如主力-次主力、股指-ETF、Spot-Perp），用极轻量 2 层 CNN + 1 层注意力替代固定 OU z-score 阈值开平仓，有望自动捕捉订单流冲击下的“非对称快跌慢涨”反转形态。

### 3.4 可直接落地的候选因子/信号表达式清单

1. **条件潜因子/PCA 残差累计序列**：`eps_t = R_t - beta_{t-1} @ (w_F^T @ R_t); x_cum = cumsum(eps[t-30:t])`（Eq. 1，PCA 用 252 日相关阵 + 60 日载荷）
2. **OU 参数化均值回归信号（基准）**：`s_ou = (X_L - mu_hat) / (sigma_hat / sqrt(2 * kappa_hat))`，过滤条件 `R2 > 0.25 & |s_ou| > 1.25`（App. B.B）
3. **CNN+Transformer 端到端残差交易信号**：输入 `x_cum ∈ R^30` → 2 层 CNN (`D=8, Dsize=2`, InstanceNorm + ReLU + 残差) → 1 层 MHA (`H=4, HDN=16`) → 取末步 `h_L^proj` 经 FFN 输出权重并做 L1 归一化（Eq. A.1–A.3, Table A.II）
