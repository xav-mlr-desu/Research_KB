---
schema_version: '2.0'
doc_id: arxiv_2509_21244
title: 'Multivariate Quadratic Hawkes Processes – Part II: Non-Parametric Empirical Calibration'
source_type: academic_paper
institution: CFM_Paris
institution_type: buy_side_quant
source_channel: arXiv q-fin.TR
series: arXiv Preprint
authors:
- Cecilia Aubrun
- Michael Benzaquen
- Jean-Philippe Bouchaud
report_date: '2025-09-25'
year: '2025'
publish_date: '2025-09-25'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- futures_index
- futures_treasury
- futures_commodity
- equity
applicable_assets:
- futures_index
- futures_treasury
- futures_commodity
- equity
- etf_lof
migration_matrix:
  cn_equity: direct
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: direct
research_domain: microstructure_execution
strategy_tracks:
- hft_market_making_lob
- optimal_execution_tca
- cta_trend_momentum
economic_l1:
- volatility_higher_moments
economic_l2:
- realized_vol_idiosyncratic
input_freq: intraday_1m
holding_horizon: intraday
data_tiers:
- price_intraday_1m
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- arXiv:2509.21244
source_url: https://arxiv.org/abs/2509.21244
digest_rel_path: digests/2025/CFM_Paris/2025-09-25_arxiv_2509_21244_multivariate_quadratic_hawkes_ii_calibration.md
abstract: 论文系多变量二次霍克斯过程（MQHawkes）实证校准篇（Part II，理论篇见 Aubrun et al., Quantitative Finance 2023）。针对逐笔数据微结构噪声与高频 λ̄dt≫1 下点过程校准失稳难题，作者将 MQHawkes 粗粒化为适配 1 分钟 K 线的离散多变量二次 GARCH（MQARCH / 2D-QGARCH）模型，提出一套无需设定核函数形状的四步非参数广义矩（Yule-Walker 方程）校准方案：利用 [r,-r] 镜像对称化数据完全剥离奇对称杠杆核，依次估计 (1) 自 Hawkes/自 Zumbach 核，(2) 跨资产线性/二次趋势核，(3) 跨资产当期已实现协方差反馈核 ϕ_×^i，(4) 原始数据上的自/跨杠杆核 L_j^i（并证明可用作最大似然估计的稳健初值）。在 6 只美国主力期货（2013–2023，10:00–15:00，1 分钟 OHLC，含 E-mini、E-mini-3、NASDAQ、DOW JONES、CRUDE OIL、TBOND）与 317 只 S&P500 成分股（单因子残差 2D-QGARCH）上的实证揭示三大新 stylized facts：(a) 首次实证识别“跨资产 Zumbach 效应”——E-mini 近期趋势显著推升其他股指及国债/原油未来波动率（自身核中原油最显著 ||(k_ii)^2||_1=0.0140，TBOND 次之 0.00506，E-mini 0.00342）；(b) 发现全新的“当期已实现协方差波动率反馈”——两资产过往收益协方差仅在同期（τ1=τ2）驱动未来波动率，如股指/TBOND 负协方差加剧（避险切换）会压低 TBOND 未来波动、推升 E-mini 短期波动（||ϕ_×^i||_1 最高达 E-mini3→E-mini 的 0.378 与原油对股指的 -0.283~-0.304）；(c) 清晰识别高度普适的跨资产杠杆效应（E-mini 负收益普遍抬升其他期货与 317 只个股的残差波动率），全市场期货成对内生性谱半径达 0.73–0.90，个股残差系统内生性均值达 0.96（自反馈均值 0.94）。
---

# Multivariate Quadratic Hawkes Processes – Part II: Non-Parametric Empirical Calibration

## 1. 元数据与来源说明

- **标题**：Multivariate Quadratic Hawkes Processes – Part II: Non-Parametric Empirical Calibration
- **作者**：Cecilia Aubrun（Chair of Econophysics and Complex Systems; LadHyX, École Polytechnique; CFM）、Michael Benzaquen（同前）、Jean-Philippe Bouchaud（Chair of Econophysics and Complex Systems; CFM; Académie des Sciences）
- **机构归属**：`CFM_Paris`（`buy_side_quant`）
- **版本与日期**：`arXiv:2509.21244v1 [q-fin.TR]`，arXiv 提交日期 **2025-09-25**（首页落款 September 26, 2025，共 49 页）
- **来源链接**：<https://arxiv.org/abs/2509.21244>
- **核验方式**：全文 49 页提取文本重点精读（Sections I–VII + Appendices A–G），并用视觉图像核验 Page 12（Figure 7 四个 6×6 核范数热力图）；核对 Eq. (1)–(24)、Tables I–V 及文内符号细节。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 从 MQHawkes 点过程到离散 2D-MQARCH 近似（Sec. II, Eq. 5–10）

连续时间多变量二次霍克斯过程（$dP_t^i = \epsilon_i dN_t^i$）的强度方程（Eq. 5）：

$$\lambda_{i,t} = \lambda_{i,\infty} + \sum_{j=1}^N \int_{-\infty}^t L_j^i(t-s)\,dP_s^j + \sum_{j\le k}^N \iint_{-\infty}^t K_{jk}^i(t-s, t-u)\,dP_s^j dP_u^k \tag{5}$$

在 1 分钟粗粒化网格上 $\bar{\lambda}dt \gg 1$，点过程直接校准失稳（Appendix A 仿真证实）。利用 $\sigma_t^{(\Delta t)2}/\Delta t \to \lambda_t$，将模型改写为双变量离散时间 **2D-MQARCH（MQGARCH）**（Eq. 7–8，$r_{i,t} = \sigma_{i,t}\xi_{i,t}$，$\mathbb{E}[\xi_{i,t}\xi_{j,t'}]=\delta_{ij}\delta_{tt'}$，$\imath$ 为另一资产）：

$$\sigma_{i,t}^2 = \sigma_{i,\infty}^2 + \sum_{j=1}^2\sum_{\tau=1}^\infty L_j^i(\tau)r_{j,t-\tau} + \sum_{j=1}^2\sum_{\tau=1}^\infty \phi_j^i(\tau)r_{j,t-\tau}^2 + 2\sum_{j=1}^2\sum_{\tau_1<\tau_2} K_j^i(\tau_1,\tau_2)r_{j,t-\tau_1}r_{j,t-\tau_2}$$
$$+ \sum_{\tau=1}^\infty \phi_\times^i(\tau)(r_{i,t-\tau}r_{\imath,t-\tau} - C) + \sum_{\tau_1\neq\tau_2} K_\times^i(\tau_1,\tau_2)r_{i,t-\tau_1}r_{\imath,t-\tau_2} \tag{7}$$

其中 $C=\mathbb{E}[r_{1,t}r_{2,t}]$。系统长期平均方差满足线性矩阵方程（Eq. 9–10），稳定条件为反馈矩阵 $n_j^i := \sum_{\tau=1}^\infty \phi_j^i(\tau)$ 的**谱半径严格小于 1**：

$$\begin{pmatrix}\sigma_1^2 \\ \sigma_2^2\end{pmatrix} = \begin{pmatrix}1-n_1^1 & n_2^1 \\ n_1^2 & 1-n_2^2\end{pmatrix}^{-1}\begin{pmatrix}\sigma_{1,\infty}^2 \\ \sigma_{2,\infty}^2\end{pmatrix} \tag{9}$$

*注：原文 Eq. (9) 矩阵非对角符号印刷少写了负号（应为 `-n_2^1` 与 `-n_1^2`，对照 Appendix C p.27 正写 `σ^2 = σ_∞^2 + [φ]σ^2` 易验证）。*

### 2.2 1 分钟数据构造、日内去季节化与鞅化（Sec. III, Eq. 11–17）

- **1 分钟对数收益与 Bachelier 综合波动率估计量**（仅用 OHLC，剔除开盘 9:30–10:00 与尾盘 15:00–16:00，仅保留 **10:00–15:00**）：
  $$r_{t,d}^i = \log\!\left(\frac{c_{t,d}^i}{o_{t,d}^i}\right), \qquad \sigma_{t,d}^i = \frac{1}{3}\frac{h_{t,d}^i - l_{t,d}^i}{o_{t,d}^i} + \frac{2}{3}\frac{|c_{t,d}^i - o_{t,d}^i|}{o_{t,d}^i} \tag{11–12}$$
- **双步归一化去季节化**（消除 U/J 型日内曲线与长周期低频波动）：先按过去 100 天同时段分钟方均根归一化，再按全样本同时段平均波动归一化（Eq. 13–16）。
- **手工“鞅化”（Martingalisation，Eq. 17 & Appendix B）**：通过滞后 1 阶高斯条件期望剥离可预测的买卖价差弹跳自相关，构造“意外收益” $r_{t,d}^i \leftarrow r_{t,d}^i - \mathbb{E}[r_{t,d}^i \mid \mathcal{F}_{t-1,d}]$，最后统一标准化至方差 1。

### 2.3 四步非参数矩估计（Yule-Walker）与对称化解耦（Sec. IV.B–C, Appendix C–D）

定义四组经验协方差结构（截断滞后 $q$，实证 $q=50$ 对 $\phi, K$；$q=30$ 对 $L, \phi_\times$），总未知数 $4q^2+6q$：
- $C_{ij}(\tau) = \mathbb{E}(\sigma_{i,t}^2 r_{j,t-\tau}^2) - \mathbb{E}(\sigma_i^2)\mathbb{E}(\sigma_j^2)$（Eq. 18，主定 $\phi_j^i$，幂律-指数拟合 $n e^{-\beta\tau}(1+\gamma\tau)^{-\alpha}$）
- $D_{ij}(\tau_1,\tau_2) = \mathbb{E}[(\sigma_{i,t}^2 - \langle\sigma_{i,t}^2\rangle_t)r_{j,t-\tau_1}r_{j,t-\tau_2}]$（Eq. 19，非对角呈明显**秩 1 主导**，主特征向量拟合 $a e^{-b\tau}$，对应 Zumbach 核 $K_j^i(\tau_1,\tau_2)\approx k_j^i(\tau_1)k_j^i(\tau_2)$）
- $D_{\times,j}(\tau_1,\tau_2) = \mathbb{E}[(\sigma_{j,t}^2 - \langle\sigma_{j,t}^2\rangle_t)r_{j,t-\tau_1}r_{\jmath,t-\tau_2}]$（Eq. 20，**实证发现非时间对角项 $\tau_1\neq\tau_2$ 近乎全为噪声**，故可简化 $K_\times^j(\tau_1,\tau_2)=0$，仅保留同期 $\phi_\times^j(\tau)$！）
- $V_{ij}(\tau) = \mathbb{E}(\sigma_{i,t}^2 r_{j,t-\tau})$（Eq. 21，拟合 $a e^{-b\tau}$，主定杠杆核 $L_j^i$）

**关键创新——镜像对称化四步解耦流程**：构造镜像数据 $[-r, \sigma]$ 并追加至原始 $[r, \sigma]$，使奇对称杠杆项严格归零 $\mathbb{E}'(\sigma_t r_{t-\tau})\equiv 0$ 而所有偶次项严格不变。按量级由大到小逐步估计：
1. **单变量自核**：估计 $(\phi_i^i, K_i^i)$（量级最大且最稳定）；
2. **跨资产线性与二次趋势核**：令 $\phi_\times=k_\times=0$，估计 $(\phi_j^i, K_j^i)_{i\neq j}$ 并反解基线 $\sigma_{i,\infty}^2$；
3. **跨资产同期协方差核**：固定前两步，估计 $\phi_\times^i(\tau)$（与噪声截断后 $K_\times^i=0$）；
4. **自/跨杠杆核**：切回原始未对称化数据，剔除线性核贡献后估计 $L_j^i(\tau)$。

### 2.4 单因子个股残差 2D-QGARCH 模型（Sec. VI, Eq. 22–24）

为避免 317 只股票两两配对的维度灾难，将个股 1 分钟收益分解为市场因子（E-mini 收益 $f_{0,t}$）与特质残差 $e_{i,t}$：$r_t^i = \beta_i f_{0,t} + e_{i,t}$。假定市场因子服从 1D-QGARCH，而个股残差方差同时受自身及市场因子的杠杆、Hawkes 与 Zumbach 趋势反馈驱动（实证发现日内尺度 $e_i f_0$ 协方差核 $K_\times^i$ 可忽略）：

$$\sigma_{i,t}^2 = \sigma_{i,\infty}^2 + \sum_k L_i^i(k)e_{i,t-k} + \sum_k L_0^i(k)f_{0,t-k} + \sum_k \phi_i^i(k)e_{i,t-k}^2 + \sum_k \phi_0^i(k)f_{0,t-k}^2$$
$$+ 2\sum_{k_1<k_2} K_i^i(k_1,k_2)e_{i,t-k_1}e_{i,t-k_2} + 2\sum_{k_1<k_2} K_0^i(k_1,k_2)f_{0,t-k_1}f_{0,t-k_2} \tag{24}$$

## 3. 实证数据口径、关键指标与审计警示

### 3.1 六大期货成对校准核心矩阵（2013–2023，Figure 7 视觉核验精确数值）

成对线性核谱半径区间：**0.73–0.90**（接近临界）。以下数值按 Page 12 Figure 7 逐格核验（**x 轴 = 触发源 source，y 轴 = 被影响目标 target**）：

- **自/跨 Hawkes 线性核 L1 范数 `||φ_j^i||_1`（Fig. 7a）**：
  - 对角线自反馈均极强：`TBOND 0.80`、`E-mini 0.76`、`E-mini3 0.76`、`DOW JONES 0.74`、`NASDAQ 0.72`、`CRUDE OIL 0.60`。
  - 跨资产主通道：E-mini 作触发源（首列）带动 `NASDAQ 0.15`、`TBOND 0.12`、`CRUDE OIL 0.10`、`DOW JONES 0.08`，但对几乎相同的 `E-mini3` 为 **`-0.19`**；TBOND 列对所有合约稳定在 **`0.06–0.07`**；`DOW JONES → E-mini` 达 **`0.26`**；NASDAQ 触发源列整体极弱（`-0.01` 至 `0.02`，仅对 TBOND `0.13`）。
- **自/跨 Zumbach 趋势核范数 `||(k_j^i)^2||_1`（Fig. 7b，单位 $\times 10^{-2}$）**：
  - 对角线自趋势反馈：`CRUDE OIL 1.400`（最显著）、`TBOND 0.506`、`E-mini 0.342`、`NASDAQ 0.224`、`E-mini3 0.201`、`DOW JONES 0.137`。
  - **首次识别跨资产 Zumbach**：E-mini 过去趋势对所有其他合约均有明显影响（`DOW JONES 0.086`, `TBOND 0.073`, `E-mini3 0.060`, `CRUDE OIL 0.040`, `NASDAQ 0.037`）；TBOND 过去趋势同样跨资产推升股指波动（`0.020–0.028`），且对 E-mini 的衰减速度慢于反向作用（Fig. 6b）。
- **自/跨杠杆核范数 `||L_j^i||_1`（Fig. 7c，部分不稳定项被置零剔除）**：
  - **E-mini 为全市场核心负杠杆源（首列）**：`E-mini -0.77`、`TBOND -0.68`、`NASDAQ -0.6`、`DOW JONES -0.6`、`CRUDE OIL -0.56`、`E-mini3 -0.45`；TBOND 自身杠杆呈弱正号 **`+0.055`**，TBOND→E-mini 为 **`+0.16`**（反映股债负相关期避险切换）。注意杠杆效应主战场在日频，日内仅截取 10:00–15:00 剥离隔夜后信号明显偏弱。
- **同期已实现协方差反馈核范数 `||ϕ_×^i||_1`（Fig. 7d，全新发现）**：
  - 股指近远月：`E-mini3 → E-mini` **`+0.378`**、`E-mini → E-mini3` **`+0.184`**（显著正反馈）；`DOW JONES → E-mini` **`-0.259`**。
  - **原油–股指（2013–2023 正相关期）**：所有股指与原油的协方差加剧均**压低原油未来波动率**（`-0.283` 至 `-0.304`）。
  - **国债–股指（负相关避险期）**：所有股指与 TBOND 的协方差负相关加剧（flight to quality）均**压低 TBOND 未来波动率**（`+0.138` 至 `+0.185`）。二者经济学含义一致：**过往协方差绝对值扩大时，反而趋于压低原油与国债的未来波动率**。

*Table IV–V 精确拟合参数（E-mini vs TBOND，Appendix F）：* `C_E (α=0.740, n=3.0845)`, `C_{E,T} (α=0.1184, n=1.8810)`, `C_{T,E} (α=0.1151, n=2.0408)`, `C_T (α=0.2088, n=3.5990)`；`D_{×E} (α=0.0911, n=-0.6743)`, `D_{×T} (α=0.1062, n=-0.3118)`（均取 `β=1e-8, γ=10.00`）。

### 3.2 317 只 S&P500 个股残差单因子校准（2013–2023，Sec. VI.C）

- **全系统接近临界**：残差 2D-QGARCH 内生性均值 **`0.96`**（所有股票均 `> 0.955`），对应外生基线方差仅占 `⟨σ_{i,∞}^2⟩_i = 0.04`；残差自 Hawkes 均值 `⟨||ϕ_i^i||⟩_i = 0.94`（横截面极度统一，灰带极窄，Fig. 8）。
- **市场因子跨界驱动**：市场波动率对残差波动率的直接反馈均值 `⟨||ϕ_0^i||⟩_i = 0.02`（最大 **`0.12`**，金融/地产/工业最高）；残差自 Zumbach 均值 `⟨||(k_i^i)^2||⟩_i = 0.012`（地产 `0.017`、公用事业 `0.018` 最高）；市场趋势直接跨界驱动残差波动率均值 `⟨||(k_0^i)^2||⟩_i = 4.7 × 10^{-4}`。
- **跨资产杠杆高度普适**：个股自杠杆 `L_i^i` 分歧极大（甚至有正值），但 **E-mini 负收益对所有 317 只股票残差波动率的跨资产杠杆 `L_0^i` 呈极度一致的负指数形态**（Fig. 9 横截面误差带极窄）。

### 3.3 审计警示与原文瑕疵

- **原文公式与记号笔误**：(1) 正文 Eq. (9) 非对角项缺负号（应为 `-n_2^1, -n_1^2`）；(2) p.15 脚注 5 将内生性矩阵写为 `max(||ϕ_0^0||, ||ϕ_i^0||)`，实际应为 `max(||ϕ_0^0||, ||ϕ_i^i||)`；(3) Fig. 7 子图 (a)/(b)/(c) 标题沿用 "i row, j column" 但底注及正文解读均为 "x 轴=触发源，y 轴=目标"，阅读热力图时应以列（触发源）→行（目标）核对；(4) Eq. (17) 及 Appendix C 使用四阶矩，厚尾分布下存在估计不稳与发散风险（作者建议未来换用 Chicheportiche 2014 混合矩）。
- **数据截断与未报告项**：仅使用 10:00–15:00 日内数据，**完全剔除了隔夜跳空与开收盘时段**（而杠杆效应主战场恰好在日频）；忽略三元及以上高阶交互（仅成对校准）；仅做拟合与机理刻画，**未做样本外波动率预测 RMSE/QLIKE 对比或衍生品/策略回测**。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Futures（期货 CTA / 股指 / 商品 / 国债）** | `direct` | **极佳的可复现性**：全文仅需 **1 分钟 OHLC K 线**（无需 L3 逐笔，甚至无需盘口挂单快照！），完全适配国内期货现有分钟库。 | **一级推荐落地波动率预测与风险模型**：(1) 用 Eq. (12) Bachelier 1m 波动率估计量替换单纯 `|r|` 作为高频波动率代理（抗噪声更好且无开盘跳空）；(2) 在股指（IF/IC/IM）、国债（T/TL）、原油（SC）与主力商品上部署 **4 步 2D-QGARCH 校准**，实时提取“主指数趋势→商品/国债波动率”的 **跨 Zumbach 预警因子**（捕捉股指急趋势触发的跨品种波动共振）；(3) 将**同期已实现协方差反馈 $\phi_\times^i$** 加入股债风险平价/波动率目标组合，动态响应“股债负相关避险切换期”国债与股指的非对称波动演变。 |
| **hft_maker（高频做市）** | `direct` | 1 分钟粗粒化校准可直接用于日内波动率状态机与库存风控；若用于事件级点过程报价，则需回归原文 Part I 的 L3 逐笔事件驱动形式（需注意 $\bar{\lambda}dt \ll 1$ 约束）。 | 可将“股指基准合约（如 IF/ES）近期趋势与负收益（跨 Zumbach + 跨杠杆）”作为其他相关品种做市报单的**提前拉宽价差信号**；鉴于成对系统谱半径 0.73–0.90 近临界，在极端单边急跌（跨杠杆+自 Zumbach 叠加）期间须防波动率级联爆发。 |
| **Ashare_LFT（A 股低频/多因子）** | `direct` | 国内 A 股全市场 1 分钟 OHLC 数据完备，**原生可复现**单因子残差 2D-QGARCH。 | 两个可立即落地的方向：(1) **特质波动率预测升级**：将传统 Barra/GARCH 残差波动率升级为含“市场指数趋势 $k_0^i$ + 市场负收益杠杆 $L_0^i$”的单因子 2D-QGARCH，尤其改善地产/金融/公用事业板块的日内风控；(2) 提取横截面**个股残差内生性/临界度因子**（`||ϕ_i^i||` 与 `||(k_i^i)^2||`），刻画情绪自激抱团强度与潜在闪崩脆弱性。 |
