---
schema_version: '2.0'
doc_id: arxiv_2501_07135
title: 'Follow the Leader: Enhancing Systematic Trend-Following Using Network Momentum'
source_type: academic_paper
institution: Imperial_College_London
institution_type: academic
source_channel: arXiv
series: Preprint
authors:
- Linze Li
- William Ferreira
report_date: '2025-01-14'
year: '2025'
publish_date: '2025-01-13'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- futures_commodity
- futures_index
applicable_assets:
- futures_commodity
- futures_index
- futures_treasury
- etf_lof
- equity
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cta_trend_momentum
- graph_network_spillover
economic_l1:
- momentum_trend
- network_graph_alt
economic_l2:
- ts_momentum
- lead_lag_spillover
- similarity_pattern
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- graph_network
- convex_portfolio_opt
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- arXiv:2501.07135v1
source_url: https://arxiv.org/abs/2501.07135
digest_rel_path: digests/2025/Imperial_College_London/2025-01-14_arxiv_2501_07135_follow_the_leader_network_momentum.md
abstract: 提出融合领先滞后检测与凸图学习的网络动量（Network Momentum, NMM）系统性趋势跟踪策略：先以二阶路径签名 Lévy 面积与多种动态时间规整（DTW/DDTW/shapeDTW/shapeDDTW）估计跨品种反对称领先滞后矩阵 V_t，再通过 Kalofolias 光滑信号凸优化学习稀疏非负归一化邻接矩阵 Ã_t 并跨多窗口集成，以加权聚合关联品种的多速度 EWMA 交叉振荡器信号。在 28 个大宗商品与股指期货（2005-2024 样本外及 100 组平稳分块自助采样）上，全部 NMM 变体在配对 Wilcoxon 检验（p≤0.005）下显著超越单变量 MACD 基准，NMM-DDTW-E 自助平均净夏普 0.357（基准 0.277，+29%），真实数据 NMM-DTW-E 达 0.364（基准 0.233），并显著改善空头亏损与收益正偏度。
---

# Follow the Leader: Enhancing Systematic Trend-Following Using Network Momentum

## 1. 元数据与来源说明

- **标题**：Follow the Leader: Enhancing Systematic Trend-Following Using Network Momentum
- **作者**：Linze Li, William Ferreira
- **机构**：Imperial College London, UK（`Imperial_College_London`；注：第二作者邮箱为 `alumni.ucl.ac.uk`）
- **发布日期**：2025-01-14（arXiv 戳记：`arXiv:2501.07135v1 [q-fin.TR] 13 Jan 2025`）
- **来源链接**：https://arxiv.org/abs/2501.07135
- **本地核验文件**：`/home/xav/project/Research_KB/raw_sources/github/track_a/CTA-Quant-Papers/16_Follow_the_Leader_Trend_Li2025.pdf`（23 页）
- **核验方式**：`pdftotext -layout` 全文提取 + p.5（图学习优化）、p.8（Def 4.5 & Def 5.1/5.2）、p.11（Table 2）PNG 图像视觉复核。
- **核心贡献**：针对商品期货缺乏上市公司基本面/供应链图谱的痛点，用“**路径签名 Lévy 面积 / DTW 家族领先滞后矩阵 → Kalofolias 凸图学习稀疏化 → 多窗口集成 → 衰减型响应函数 + 延迟一期成交扣费回测**”构造稳健可解释的跨品种网络动量因子，并用 100 组 Stationary Block Bootstrap 检验统计显著性。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 两类领先滞后检测器（Section 2）

记标准化收益序列为 $\tilde{r}_{n,t}$，构建反对称领先滞后矩阵 $\mathbf{V}_t \in \mathbb{R}^{M \times M}$（$V_{i,j} = -V_{j,i}$）：

1. **二阶路径签名 Lévy 面积（固定滞后 $\ell = \pm 1$，Eq. 1–3）**：
   $$S(X)_{a,t}^{i,j} = \int_{a<r<s<t} dX_r^i dX_s^j, \quad A_{1,2}^{\text{Lévy}} = \frac{1}{2}\big(S(X)_{a,b}^{1,2} - S(X)_{a,b}^{2,1}\big)$$
   离散计算式（Eq. 1）：
   $$A_{1,2}^{\text{Lévy}} := \frac{1}{2}\left[\sum_{a<s<b}(-X_s^i X_{s-1}^j + X_s^j X_{s-1}^i) + X_a^i(X_a^j - X_b^j) + X_a^j(X_b^i - X_a^i)\right]$$
   （引理依据 Cartea et al., 2023 Theorem 1：对 $\tilde{r}_{n,t} = \beta_\ell f(\tilde{r}_{m,t-\ell}) + \epsilon_t$，$f$ 连续且 $\ell = \pm 1$ 时 Lévy 面积符号反映领先方向，可捕获非线性领先滞后。）

2. **动态时间规整 DTW 家族（可变滞后 / 非同步序列，Eq. 4–5）**：
   - **DTW**：在边界、单调、步长约束下最小化欧氏局部代价寻找最优规整路径 $W^* = \{(i_l, j_l)\}_{l=1}^L$，取索引差众数作为滞后：$\ell = \text{Mode}(\Delta W(X, Y)), \;\Delta w_k = j - i$。
   - **DDTW（导数 DTW，Eq. 5）**：为消除“奇异点”错配，先用局部斜率代替原始值：
     $$D_X[X_n] = \frac{(X_n - X_{n-1}) + (X_{n+1} - X_{n-1})/2}{2}, \quad n \in [2, m-1]$$
   - **shapeDTW / shapeDDTW**：将单维序列嵌入为以 $X_i$ 为中心的局部窗口子序列 $d_i \in \mathbb{R}^{l}$（原文取描述符长度 $l=11$）或窗口导数向量，再运行依赖型多维 DTW。

### 2.2 凸图学习稀疏化与多窗口集成（Section 3, Def 3.1, Eq. 6–7）

以领先滞后矩阵 $\mathbf{V}_t \in \mathbb{R}^{M \times M}$ 作为光滑信号矩阵 $\mathbf{X}$ 代入 Kalofolias (2016) 凸优化问题（CVXPY + MOSEK 求解）：
$$\min_{\mathbf{A}} \; \text{tr}\big(\mathbf{V}_t^\top (\mathbf{D} - \mathbf{A}) \mathbf{V}_t\big) - \alpha \mathbf{1}^\top \log(\mathbf{A}\mathbf{1}) + \beta \|\mathbf{A}\|_F^2$$
$$\text{s.t. } A_{i,j} = A_{j,i}, \; A_{i,j} \ge 0 \; (\forall i \neq j), \; \text{diag}(\mathbf{A}) = 0$$
- $-\alpha \mathbf{1}^\top \log(\mathbf{A}\mathbf{1})$ 防止出现孤立节点；$\beta \|\mathbf{A}\|_F^2$ 控制稠密/稀疏度，网格搜索 $\alpha, \beta \in \{0.001, 0.01, 0.1, 1, 10, 100\}$；
- **多窗口集成（Eq. 7）**：$\bar{\mathbf{A}}_t = \frac{1}{S}\sum_{s=1}^S \mathbf{A}_t^{(s)}$，单窗口 $\delta=132$ 日，集成窗口 $\delta \in \{22, 44, 66, 88, 110, 132\}$ 日（$S=6$）；
- **对称度归一化（Eq. 6）**：$\tilde{\mathbf{A}}_t = \mathbf{D}_t^{-1/2} \bar{\mathbf{A}}_t \mathbf{D}_t^{-1/2}$。

### 2.3 时间序列与网络动量特征（Section 4.2–4.3, Def 4.1–4.5）

1. 后向巴拿马运河法拼接连续期货价格 $P_{t,m}$，日价差 $\Delta_{t,m} = P_{t,m} - P_{t-1,m}$；
2. 用 22 日 EWMA 标准差 $\sigma_{t,m}^{22}$ 归一化：$\tilde{\Delta}_{t,m} = \Delta_{t,m} / \sigma_{t,m}^{22}$，并累积为波动率归一化价格 $\tilde{P}_{t,m} = \sum_{i=0}^{t} \tilde{\Delta}_{i,m}$；
3. **多速度 EWMA 交叉振荡器（Def 4.4）**：$k \in \{1, 2, 3, 4, 5, 6\}$（$K=6$），$\alpha_{\text{fast}}(k) = 1/2^k$，$\alpha_{\text{slow}}(k) = 1/(M \cdot 2^k)$（注：此处 $M>1$ 为快慢尺度比），
   $$R_{t,m}^k := \mu(\tilde{P}_m, \alpha_{\text{fast}}(k)) - \mu(\tilde{P}_m, \alpha_{\text{slow}}(k))$$
4. **网络动量特征（Def 4.5）**：
   $$\tilde{R}_{t,m}^k := \sum_{n \in \mathcal{N}_t(m)} \tilde{A}_{m,n} R_{t,n}^k$$
   > **原文排版勘误提示（经 p.8 图像复核）**：原文 Def 4.5 求和号内误写为 $R_{t,m}^k$，而紧随其后的文字明确定义为关联市场 $n$ 的同速振荡器 $R_{t,n}^k$。另外 p.10 条目 5 的第二小点把 `NMM-SDDTW-E` 误拼为 `NMM-SDTW-E`。

### 2.4 响应函数、仓位与保守延迟扣费口径（Section 5, Def 5.1–5.2）

- **尾部衰减型响应函数（Def 5.1，经 p.8 图像核验 $\lambda = \sqrt{2}$）**：
  $$r(x) := c_\lambda \cdot x \cdot e^{-\lambda^2 x^2 / 2}, \quad \lambda = \sqrt{2}$$
  在 $x = \pm \lambda^{-1} = \pm 1/\sqrt{2}$ 达到极值，压制极端拥挤趋势尾部的仓位风险。
- **目标波动率手数仓位（Def 5.2，年化目标波动率 $\sigma_{\text{tgt}} = 10\%$）**：
  $$X_{t,m} := \frac{1}{M}\left(\frac{1}{K}\sum_{k=1}^K r(R_{t,m}^k)\right) \cdot \big(F_{t,m} \cdot E_{t,m} \cdot \sigma_{t,m}^{22}\big)^{-1} \cdot \Gamma \cdot \frac{\sigma_{\text{tgt}}}{\sqrt{252}}$$
  其中 $F_{t,m}$ 为合约乘数，$E_{t,m}$ 为兑美元汇率，$\Gamma$ 为名义 AUM。
- **保守执行与成本假设**：$t$ 日信号于 $t+1$ 日按半个买卖价差 $s_m/2$ 成交建仓，于 **$t+2$ 日**实现毛 PnL：$r'_{t,m} = X_{t-2,m}\Delta_{t,m}F_{t,m}E_{t,m} - |X_{t-1,m}-X_{t-2,m}|\frac{s_m}{2}F_{t-1,m}E_{t-1,m}$（按原文公式 $r_{t+2,m} - c_{t+1,m}$ 对齐）。

### 2.5 数据集与核心实证结果（28 个期货品种，2005–2024 样本外）

样本含 14 个农产品、3 个能源、6 个股指、5 个金属（Bloomberg 连续合约，训练起始 2002-06，样本外 2005-01 至 2024-06）。核心指标如下（来源：Table 2 & Table 3）：

| 模型 | 自助平均 Gross | 自助平均 Cost | 自助平均 Net | 自助平均 Sharpe | 自助平均 Sortino | 自助 Skew | 真实 Net Sharpe (05-24) | 真实 MDD | 真实 Skew | Wilcoxon p | KS p |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| MACD (基准) | 0.057 | 0.027 | 0.030 | 0.277 | 0.515 | 0.395 | 0.233 | 0.227 | 0.645 | - | - |
| NMM-DTW | 0.064 | 0.029 | 0.034 | 0.315 | 0.592 | 0.441 | 0.243 | 0.274 | 0.630 | 0 | 0.018 |
| **NMM-DTW-E** | 0.063 | 0.023 | 0.039 | 0.353 | 0.669 | 0.457 | **0.364** | 0.203 | 0.683 | 0 | 0 |
| NMM-DDTW | **0.064** | 0.029 | 0.034 | 0.315 | 0.590 | 0.450 | 0.257 | 0.247 | **0.759** | 0 | 0.012 |
| **NMM-DDTW-E** | 0.063 | 0.023 | **0.039** | **0.357** | **0.684** | 0.486 | 0.298 | 0.244 | 0.719 | 0 | 0 |
| NMM-SDTW | 0.064 | 0.028 | 0.035 | 0.319 | 0.606 | 0.458 | 0.351 | **0.163** | 0.704 | 0 | 0.005 |
| NMM-SDTW-E | 0.062 | **0.022** | 0.039 | 0.355 | 0.677 | 0.473 | 0.307 | 0.222 | 0.691 | 0 | 0 |
| NMM-SDDTW | 0.062 | 0.029 | 0.032 | 0.296 | 0.568 | 0.507 | 0.189 | 0.289 | 0.589 | 0.005 | 0.077 |
| NMM-SDDTW-E | 0.062 | 0.023 | 0.038 | 0.350 | 0.679 | **0.509** | 0.328 | 0.208 | 0.720 | 0 | 0 |
| **NMM-LEVY** | 0.064 | 0.027 | 0.036 | 0.336 | 0.624 | 0.419 | 0.356 | 0.204 | 0.675 | 0 | 0 |
| NMM-LEVY-E | 0.060 | 0.024 | 0.035 | 0.323 | 0.610 | 0.454 | 0.300 | 0.208 | 0.673 | 0 | 0.002 |

> 关键发现：① **多窗口集成（`-E`）显著降成本**（DTW 系列交易成本从 0.029 降至 0.022–0.023，较基准降约 19%）；② **空头端显著止损**（Table 4：MACD 自助空头夏普 -0.396、MDD 0.635；NMM-DDTW-E 空头亏损缩减 35%、夏普升至 -0.300、偏度达 1.155）；③ **低相关性与反对信号日超额**（Fig. 2–3, Table 6：与基准 PnL 相关性 0.71–0.89，符号一致率 85%–90%；符号相反日 NMM-DTW-E 真实年化超额达 +4.3%，NMM-SDTW 达 +5.7%）；④ **偏度期限结构**（Fig. 4）：在日频至 2 个月期限显著提高正偏度（2 个月处达峰值），半年至 1 年正偏度衰减快于纯 MACD。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：
  - 不适合直接用于全市场 5000+ 只个股（凸图学习复杂度随节点数 $O(M^2 \sim M^3)$ 飙升，且个股本身已有供应链/分析师覆盖/持仓重合等更强基本面网络）。
  - **高价值迁移场景**：在 **申万一级行业指数（31 个）** 或 **宽基/风格/红利行业 ETF 池（20–40 只）** 上构建日频领先滞后图（NMM-LEVY / NMM-DDTW-E），生成行业轮动与 ETF 趋势增强信号。

- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：完全原生契合国内 CTA 商品期货多品种组合！国内黑色（RB/HC/I/J/JM）、能化（SC/FU/TA/MA/EG/PP/L）、有色贵金属（CU/AL/ZN/NI/AU/AG）、油脂油料（M/Y/P/OI/RM）产业链联动极强，且无基本面日频实时数据，使用 **Lévy 面积 + DDTW 多窗口集成 + Kalofolias 凸图学习** 完全仅需日频 OHLC/结算价即可捕捉“上游/龙头领涨 → 跟随品种补涨”的跨品种溢出！
  - 工程优化建议：① 用**多进程缓存/增量求解**控制每日凸优化耗时（28–60 品种在 MOSEK/CVXPY 下秒级完成）；② 可针对不同速度 $k$ 分别学习对应时间尺度的邻接矩阵（原文结论建议）；③ 本框架采用保守 $t+2$ 收益结算与半价差成本，夏普 0.35 虽低于深度黑盒，但具备高透明、强正偏度、低过拟合与极佳的实盘可复现性。
  - **可用 500ms 五档快照近似替代 L3**：无 L3 依赖；Lévy 面积甚至可用于 1m/5m 日内高频跨品种领先滞后检测（如螺纹钢与铁矿石、原油与燃料油、IF 与 IC）。
  - **依赖逐笔委托无法直接复现**：无。

- **高频做市/执行 (`hft_maker`)**：
  - 离散 Lévy 面积（Eq. 1）计算复杂度极低（$O(\delta)$），非常适合作为 **日内秒级/分钟级跨品种领涨指标**（例如用 AU/AG、CU/AL、SC/FU 的 Lévy 面积判断关联合约报价偏移方向），指导做市商提前调整双边报价中心（skew）；但 DTW 动态规划与 CVXPY 凸图优化仅适合低频周期离线刷新邻接权重。

- **可直接落地的候选因子/信号表达式清单**：
  1. `KB_arxiv_2501_07135_01_VOL_SCALED_MACD_OSC`：22 日 EWMA 波动率标准化价格累积与多速度（$k=1..6$）EWMA 交叉振荡器 $R_{t,m}^k$。
  2. `KB_arxiv_2501_07135_02_LEVY_AREA_LEADLAG`：基于二阶路径签名离散公式的跨品种 Lévy 面积领先滞后指标 $A_{i,j}^{\text{Lévy}}$（窗口 $\delta \in \{22..132\}$）。
  3. `KB_arxiv_2501_07135_03_DTW_DDTW_LAG`：DDTW / shapeDDTW（描述符长 $l=11$）非同步序列索引差众数滞后矩阵。
  4. `KB_arxiv_2501_07135_04_GRAPH_LEARNED_NMM`：Kalofolias 凸图学习稀疏对称归一化多窗口集成网络动量 $\tilde{R}_{t,m}^k = \sum \tilde{A}_{m,n} R_{t,n}^k$。
  5. `KB_arxiv_2501_07135_05_REVERTING_SIGMOID_RESP`：尾部衰减型趋势响应函数 $r(x) = c_\lambda x e^{-x^2}$（$\lambda=\sqrt{2}$）。
