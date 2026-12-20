---
schema_version: '2.0'
doc_id: arxiv_2106_08420
title: Trend-Following strategies via Dynamic Momentum Learning
source_type: academic_paper
institution: Insper
institution_type: academic
source_channel: arXiv
series: q-fin.ST
authors:
- Bruno P. C. Levy
- Hedibert F. Lopes
report_date: '2021-11-05'
year: '2021'
publish_date: '2021-09-01'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- futures_commodity
- futures_index
- futures_treasury
- fx_crypto
applicable_assets:
- futures_commodity
- futures_index
- futures_treasury
- fx_crypto
- etf_lof
- equity
- multi_asset
migration_matrix:
  cn_equity: direct
  futures_commodity: native
  futures_index: native
  futures_treasury: native
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- cta_trend_momentum
- cs_multifactor
economic_l1:
- momentum_trend
- ml_composite_meta
economic_l2:
- ts_momentum
- multi_factor_combiner
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- statistical_econometric
- time_series_signal
- convex_portfolio_opt
kb_status: tier1_verified
external_report_ids:
- arXiv:2106.08420v4
source_url: https://arxiv.org/abs/2106.08420
digest_rel_path: digests/2021/Insper/2021-11-05_arxiv_2106_08420_dynamic_momentum_learning.md
abstract: 将 McCormick et al. (2012) 的动态贝叶斯二元逻辑分类器（无需 MCMC，采用遗忘因子与拉普拉斯近似）引入时间序列动量（TSMOM）框架，在 56 个全球期货品种（1980–2020）上对 7 个回看窗口（1/2/4/6/8/10/12 月，共 127 个非空子模型）顺序执行动态模型选择（DMS）与动态模型平均（DMA）。样本外实证（10% 年化波动率目标、扣除交易与移仓成本）显示，TVP-DMS 将夏普比率从朴素 12 月 TSMOM 的 0.81 提升至 1.23（+52%），最大回撤由 25.3% 降至 14.8%（TVP-DMA 为 13.1%），均值-方差投资者愿支付 425.1 bps 年化管理费切换；在 2009 动量崩盘期（2009m03–2010m06），朴素 12 月策略亏损 -25.3%，而 TVP-DMS 斩获 +22.1%（SR=1.32）。
---

# Trend-Following strategies via Dynamic Momentum Learning

## 1. 元数据与来源说明

- **论文标题**：Trend-Following strategies via Dynamic Momentum Learning
- **作者**：Bruno P. C. Levy、Hedibert F. Lopes（Insper，巴西圣保罗）
- **机构**：Insper（`Insper`，academic）
- **日期**：Working Paper September 2021；arXiv 提交版本 2021-11-05（`arXiv:2106.08420v4 [q-fin.ST]`）
- **来源链接**：[https://arxiv.org/abs/2106.08420](https://arxiv.org/abs/2106.08420)
- **本地源与核验口径**：`/home/xav/project/Research_KB/raw_sources/github/track_a/CTA-Quant-Papers/11_Dynamic_Momentum_Learning_Levy2021.pdf`（44 页）；已通过 `pdftotext -layout` 提取全文，并核验第 1、10–12、22、24、31 页图像（核心公式、Table 2、Figure 1 与 Figure 2）。
- **关键词 / JEL**：Time-Series Momentum; Dynamic Classifier; Dynamic Portfolio Allocation; Crashes; Binary Forecasting；JEL: C11, C53, C58, G11, G17。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 基准：波动率缩放时间序列动量（Naive-TSMOM，Section 2）

对资产 $i$ 在月份 $t$ 的对数收益 $r_{it}$，定义回看期为 $L$ 的累计动量（Eq. 1）与 EWMA 事前年化波动率估计（Eq. 3，衰减因子 $\delta = 0.97$，$D$ 为每年观测数）：

$$
Mom_{it}^L = \sum_{l=1}^{L} r_{i,t-l}, \qquad \sigma_{it}^2 = D \sum_{l=0}^{\infty} (1-\delta)\delta^l (r_{i,t-1-l} - \bar{r}_i)^2
$$

朴素组合在目标年化波动率 $\sigma_{tg} = 40\%$ 下对 $N_t$ 个可得资产等权配置（Eq. 2, 4）：

$$
r_{pt}^{TSMOM,L} = \frac{1}{N_t}\sum_{i=1}^{N_t} \operatorname{sign}(Mom_{it}^L)\,\frac{\sigma_{tg}}{\sigma_{it}}\, r_{it}
$$

### 2.2 动态二元分类器（TVP / CP Logistic State-Space Model，Section 3）

定义二元收益方向标签 $s_t = \mathbb{1}(r_t \ge 0) \in \{0, 1\}$。对于某一包含特定回看期子集的特征向量 $x_t$（含截距项），状态空间模型为（Eq. 5–7）：

$$
s_t \sim \operatorname{Bernoulli}(p_t), \qquad \operatorname{logit}(p_t) = \log\frac{p_t}{1 - p_t} = x_t'\theta_t
$$

$$
\theta_t = \theta_{t-1} + \omega_t, \qquad \omega_t \sim \mathcal{N}(0, W_t)
$$

采用遗忘（折扣）因子 $\lambda_t \in (0, 1]$ 避免 MCMC：若 $\theta_{t-1} \mid \mathcal{D}_{t-1} \sim \mathcal{N}(m_{t-1}, C_{t-1})$，则预测分布为 $\theta_t \mid \mathcal{D}_{t-1} \sim \mathcal{N}(a_t, R_t)$，其中 $a_t = m_{t-1}, \; R_t = C_{t-1}/\lambda_t$。一步向前上涨概率预测（Eq. 8）：

$$
\hat{s}_{t|t-1} = \frac{1}{1 + e^{-x_t' a_t}}
$$

观测到 $s_t$ 后，用牛顿-拉普拉斯正态近似更新后验（Eq. 9–10，其中 $l(\theta_t) = \log[p(s_t \mid \theta_t)p(\theta_t \mid \mathcal{D}_{t-1})]$）：

$$
m_t = a_t - D^2 l(\theta_t)^{-1} Dl(\theta_t), \qquad C_t = -D^2 l(\theta_t)^{-1}
$$

预测似然的拉普拉斯近似为（Eq. 12）：

$$
p(s_t \mid \mathcal{D}_{t-1}) \approx (2\pi)^{d/2}\,\bigl|\{D^2 l(\theta_t)\}^{-1}\bigr|^{1/2}\, p(s_t \mid \mathcal{D}_{t-1}, \theta_t)\, p(\theta_t \mid \mathcal{D}_{t-1})
$$

- **TVP（时变参数）**：每步在网格 $\lambda_t \in \{0.98, 0.99, 1\}$ 上最大化 Eq. (12) 自动选取，使系数可在动量与反转之间切换。
- **CP（常参数）**：固定 $\lambda = 1$（等价于递推静态逻辑回归）。

### 2.3 动态动量学习：DMA 与 DMS（Section 3.1）

考虑 $K = 7$ 个候选回看窗口 $L \in \{1, 2, 4, 6, 8, 10, 12\}$ 月，排除空模型后共有 $M = 2^K - 1 = 127$ 个子模型并行运行。用遗忘因子 $\alpha_t \in \{0.99, 1\}$ 递推预测与更新各模型概率（Eq. 13–14, 16）：

$$
\pi_{t|t-1,i} = \frac{\pi_{t-1|t-1,i}^{\alpha}}{\sum_{l=1}^{M} \pi_{t-1|t-1,l}^{\alpha}}, \qquad \pi_{t|t,i} = \frac{\pi_{t|t-1,i}\, p_i(s_t \mid \mathcal{D}_{t-1})}{\sum_{l=1}^{M} \pi_{t|t-1,l}\, p_l(s_t \mid \mathcal{D}_{t-1})}
$$

其中 $\alpha_t = \arg\max_{\alpha_t} \sum_{l=1}^M \pi_{t|t-1,l}\, p_l(s_t \mid \mathcal{D}_{t-1})$，初始均匀先验 $\pi_{0|0,i} = 1/M$。
- **DMA（动态模型平均，Eq. 17）**：$\hat{s}_{t|t-1}^{DMA} = \sum_{l=1}^M \pi_{t|t-1,l}\,\hat{s}_{t|t-1}^l$。
- **DMS（动态模型选择）**：每期选择预测概率 $\pi_{t|t-1,i}$ 最高的单一子模型输出 $\hat{s}_{t|t-1}^{DMS}$。
- **特征包含概率（Inclusion Probability，Section 5）**：$IP^L = \sum_{j=1}^M \mathbb{1}(L \in \mathcal{M}_j)\, p(\mathcal{M}_j \mid \mathcal{D}_t)$。

交易方向规则为：$\hat{s}_{t|t-1} \ge c$ 做多（$+1$），$< c$ 做空（$-1$）。默认阈值 $c = 0.5$，稳健性检验采用滚动 3 年 CV1（$\{0.490, 0.491, \dots, 0.510\}$）与 CV2（$\{0.45, 0.46, \dots, 0.55\}$），以及附录中的贝叶斯期望效用决策。经济效用增益 $\Phi$（bps/年，Fleming et al., 2001，Eq. 22，风险厌恶 $\gamma = 10$）度量均值-方差投资者愿为从 Naive-12m 切换至某模型而支付的年化管理费。

### 2.4 数据与实证表现（Section 4–5）

- **数据口径**：Refinitiv/Datastream 连续期货合约（1980-01 至 2020-09，月频对数收益，月末换月调价），共 **56 个品种**：12 个发达市场股指期货、25 个商品期货、11 个主权债期货、8 个外汇期货；前 36 个月作为训练预热期，全部策略均按 Baltas & Kosowski (2020) 扣除再平衡与移仓成本，并统一事后缩放至 **10% 年化波动率**（以便横向对比）。
- **样本外预测精度（Table 1，p.18）**：Naive-12m 准确率为 52.3%（Naive-1m 仅 50.1%）；引入分类器后，**CP-DMS** 准确率达 **53.3%**（MAE 相对 CP-12m 降低 **0.470%**），**TVP-DMS** 准确率为 **53.1%**（MAE 降低 **0.502%**，CV1 下达 53.2%），**DMA** 双方均为 **53.1%**。
- **全样本经济表现（Table 2，$c = 50\%$，p.22）**：

| 策略 | 月均换手 (%) | 年化均值 (%) | 年化波动 (%) | 最大回撤 (%) | 夏普比率 SR | 效用费 $\Phi$ (bps) |
|---|---:|---:|---:|---:|---:|---:|
| **TVP-DMS** | 101.3 | **12.3** | 10.0 | 14.8 | **1.23** | **425.1** |
| **CP-DMS** | 79.0 | 11.7 | 10.0 | 17.0 | 1.17 | 366.3 |
| **TVP-DMA** | 85.6 | 10.6 | 10.0 | **13.1** | 1.06 | 254.5 |
| **CP-DMA** | 67.9 | 10.5 | 10.0 | 15.1 | 1.05 | 240.4 |
| TVP-1m | 79.6 | 8.6 | 10.0 | 15.3 | 0.86 | 42.7 |
| TVP-12m | 55.3 | 6.1 | 10.0 | 20.1 | 0.61 | -203.6 |
| Naive-12m（基准） | 77.1 | 8.1 | 10.0 | 25.3 | 0.81 | 0.0 |
| Naive-1m | 305.9 | 3.9 | 10.0 | 23.0 | 0.39 | -411.5 |

- **稳健性检验**：CV1 下（Table 3）TVP-DMS SR=**1.24**（$\Phi = 439.2$ bps）、CP-DMS SR=1.16（$\Phi = 349.3$ bps）；CV2 下（Table 4）TVP-DMS SR=1.09（$\Phi = 277.9$ bps）；贝叶斯期望效用决策下（Table 7）CP-DMS SR=1.12（$\Phi = 306.91$ bps）、TVP-DMS SR=1.11（$\Phi = 302.45$ bps）。
- **分资产类别表现（Figure 1，p.24，柱状图目测近似值）**：**商品期货提升最为突出**，TVP-DMS 夏普比率约 1.08、CP-DMS 约 0.92、TVP-DMA 约 0.82、Naive-12m 仅约 0.43；主权债小幅跑赢（约 0.43–0.50 vs 0.40）；股指略弱（约 0.31 vs 0.35）；**外汇（FX）显著跑输**（约 0.13–0.24 vs 0.40）。
- **2009 动量崩盘期（Table 5，2009m03–2010m06，p.29）**：Naive-12m 累计亏损 **-25.3%**（SR = **-1.57**）；TVP-DMS 累计盈利 **+22.1%**（SR = **1.32**，$\Phi = 4,541$ bps），TVP-DMA +15.4%（SR = 1.22），CP-DMS +16.0%（SR = 1.12），TVP-1m 甚至达到 +41.3%（SR = 2.04）。Figure 2（p.31）显示 2009 年初反弹后，10m/12m 动量包含概率骤降至 ~0.40，而 1m 动量跃升并长期维持在 >0.50。
- **后危机期（Table 6，2010m07–2020m09，p.32）**：Naive-12m 衰减至 SR = **0.50**（年化 5.0%）；**CP-DMS** 达 SR = **1.18**（$\Phi = 698.9$ bps，MaxDD 10.4%），**TVP-DMS** 达 SR = **1.10**（$\Phi = 609.3$ bps，MaxDD 13.7%）。2020 年 3–9 月 Covid 窗口内，Naive-12m 仅 -0.6%（4–9 月 -8.6%），而 TVP-DMS 盈利 **+18.4%**、CP-DMS 盈利 **+15.0%**。

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：`direct`（仅需日频收盘价即可合成月频/周频多窗口收益率特征）。A 股存在显著的**短期反转 + 中期动量切换**特征，TVP 逻辑回归正好允许权重在负（反转）与正（动量）之间自适应切换。实盘落地建议将候选窗口调整为适合 A 股的日频/周频尺度（如 5/10/20/60/120/250 日），并在行业指数或宽基 ETF 上独立训练；全市场个股层面 127 个并行模型计算轻量（拉普拉斯近似无 MCMC），但须警惕 A 股做空受限导致多空对称信号退化为多头仓位择时。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - **可直接用于分钟/日频 CTA**：**原生适用（`native`）**，且原论文实证显示**商品期货增益最大**（SR 翻倍以上）。国内商品期货主力连续合约可直接迁移日频/周频/月频多速度 DMA/DMS 框架，将 $L$ 从月度映射为交易日（如 5/10/20/40/60/120/240 日）；若用于周度或双周调仓，需同步控制 $\lambda_t$ 与 $\alpha_t$ 网格以防止过拟合与高换手磨损。
  - **可用 500ms 五档快照近似替代 L3**：无需逐笔订单簿数据，日频/分钟 bar 收益即可驱动。
  - **依赖逐笔委托无法直接复现**：无此依赖。
- **高频做市/执行（`hft_maker`）**：模型不针对亚秒级微观结构，但其无 MCMC 的**递推拉普拉斯 + 遗忘因子二元分类器**架构计算复杂度极低（单步 $O(M d^3)$），可作为盘口方向概率预测（将特征替换为短期 OFI、盘口失衡、微价格动量）的在线状态滤波器，实时调节报价偏斜（inventory skew）与动量/反转模式切换。
- **可直接落地的候选因子/信号表达式清单**：
  1. `KB_arxiv_2106_08420_01_TVP_DMS_TSMOM`：TVP-DMS 动态动量学习方向信号（全样本 SR=1.23，崩溃期抗跌最优）。
  2. `KB_arxiv_2106_08420_02_TVP_DMA_TSMOM`：TVP-DMA 概率加权平均动量信号（全样本最低回撤 13.1%）。
  3. `KB_arxiv_2106_08420_03_CP_DMS_TSMOM`：常参数 CP-DMS 动量分类信号（后危机期 2010–2020 SR=1.18 最优、换手更低）。
  4. `KB_arxiv_2106_08420_04_FAST_SLOW_MOM_IP`：快慢动量包含概率差 $IP^{\text{fast}} - IP^{\text{slow}}$（自动识别市场趋势拐点/状态切换的元因子）。
  5. `KB_arxiv_2106_08420_05_VOL_SCALED_TSMOM_NAIVE`：EWMA 波动率缩放多期累计收益基准特征 $\operatorname{sign}(\sum_{l=1}^L r_{t-l})/\sigma_{it}$。
