---
schema_version: '2.0'
doc_id: arxiv_2609_14205
title: 'CAST: A Cross-Asset State-Space Trading System for Drawdown Control in Stock Markets'
source_type: academic_paper
institution: Univ_Sydney
institution_type: academic
source_channel: arxiv
series: arXiv:2609.14205v1
authors:
- Yu Peng
- Matloob Khushi
- Josiah Poon
report_date: '2026-09-13'
year: '2026'
publish_date: '2026-09-13'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
- multi_asset
applicable_assets:
- equity
- etf_lof
- futures_commodity
- futures_index
- futures_treasury
- fx_crypto
migration_matrix:
  cn_equity: direct
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: portfolio_risk
strategy_tracks:
- cta_trend_momentum
- allweather_risk_parity
- cs_multifactor
economic_l1:
- momentum_trend
- volatility_higher_moments
- macro_cross_asset
- ml_composite_meta
economic_l2:
- ts_momentum
- realized_vol_idiosyncratic
- style_risk_beta
- multi_factor_combiner
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- statistical_econometric
- signal_processing
- time_series_signal
- convex_portfolio_opt
kb_status: tier1_verified
external_report_ids:
- arXiv:2609.14205
- arXiv:2609.14205v1
source_url: https://arxiv.org/abs/2609.14205
digest_rel_path: digests/2026/Univ_Sydney/2026-09-13_arxiv_2609_14205_cast_kalman_mpc.md
abstract: CAST 摒弃离线 i.i.d. 预测与静态部署范式，构建即插即用的“预测器-控制器”双模块交易系统：预测器 CoKF 在过程噪声协方差中嵌入跨资产日度价格变化相关性，并在多阶积分随机游走（IRW r=1,2,3）间依据逆卡方后验误差在线分配可信度权重；控制器 MPC 基于预测路径与随预测不确定度动态增长的风险惩罚 λω_l 求解亚毫秒级线性规划以显式控制回撤。在 NASDAQ、CSI300、TPX100 与 Global30（2010–2025 零重训样本外、无摩擦口径）上均处于收益-回撤 Pareto 前沿，Global30 MDD 仅 3.1%，2020/2022 危机回撤普遍控制在 0.9%–10.3%。
---

# CAST：面向回撤控制的跨资产状态空间预测-控制交易系统

## 1. 元数据与来源说明

- **论文标题**：*CAST: A Cross-Asset State-Space Trading System for Drawdown Control in Stock Markets*
- **作者与机构**：Yu Peng（School of Computer Science, University of Sydney）、Matloob Khushi（Department of Computer Science, Brunel University London）、Josiah Poon（School of Computer Science, University of Sydney）
- **版本与日期**：arXiv:2609.14205v1 `[cs.CE]`（2026-09-13）
- **来源链接**：[arXiv:2609.14205](https://arxiv.org/abs/2609.14205) | 官方代码：`https://github.com/FanBroWell/CAST`
- **本地核验来源**：`raw_sources/github/arxiv_pdfs/2609.14205_CAST_CrossAsset_Kalman_MPC_2026.pdf`（共 10 页，`pdftotext -layout` 全文读取，并以 `page_image` 高清核验第 1、7、8 页作者机构与 Tables II–IV 及 Fig. 5）
- **测试市场**：NASDAQ（30 股）、CSI300（30 股）、TPX100（30 股）、Global30（跨越 USD/EUR/JPY/GBP/CNY 五币种 30 股）；样本校准期 `2005.01–2010.01`，冻结样本外测试期 `2010.01–2025.04`（`market_region: us_global`）

## 2. 核心逻辑、精确公式与实现口径

### 2.1 状态空间预测器：KF $\to$ CKF $\to$ CoKF（Eq. 4–11）

1. **单资产 $r$ 阶积分随机游走（IRW）卡尔曼滤波（Eq. 4–7）**：将收盘价视为隐含内在价值 $y_k$ 的含噪观测 $P_k = y_k + w_k$，$w_k \sim \mathcal{N}(0,\sigma_w^2)$，且 $r$ 阶差分满足白噪声驱动：
   $$\nabla^r y_k = v_k, \qquad v_k \sim \mathcal{N}(0,\sigma_v^2)$$
   $r=1,2,3$ 分别对应常数（随机游走）、线性趋势与抛物线曲率轨迹。定义状态向量 $x_k = [y_k,\dots,y_{k-r+1}]^\top$，$H=[1,0,\dots,0]$，$Q=\text{diag}(\sigma_v^2,0,\dots,0)$，$F$ 为 $r$ 阶伴随矩阵（companion matrix），执行标准预测-更新递归：
   $$\hat{x}_{k|k-1} = F\hat{x}_{k-1|k-1}, \quad \Sigma_{k|k-1} = F\Sigma_{k-1|k-1}F^\top + Q$$
   $$\hat{x}_{k|k} = \hat{x}_{k|k-1} + K_k\varepsilon_k, \quad \Sigma_{k|k} = \Sigma_{k|k-1} - \zeta_k K_k K_k^\top$$
   其中 $\varepsilon_k = P_k - H\hat{x}_{k|k-1}$，$\zeta_k = H\Sigma_{k|k-1}H^\top + \sigma_w^2$，$K_k = \Sigma_{k|k-1}H^\top/\zeta_k$。噪声参数 $(\sigma_v,\sigma_w)$ 仅在 `2005–2010` 校准一次。

2. **多阶协同卡尔曼滤波（CKF，Eq. 8–10）**：并行运行 $R=3$ 个 IRW 阶数（$r\in\{1,2,3\}$），按最近 $L$ 日预测轨迹平方误差构造**尺度逆卡方（scaled inverse-$\chi^2$）后验**可信度权重（$\delta=10^{-12}$）：
   $$\text{err}_k^{(i,r)} = \sum_{l=1}^{L}\!\left(\hat{P}_{k-L+l|k-L}^{(i,r)} - P_{k-L+l}^{(i)}\right)^2 + \delta, \qquad \mu_k^{(i,r)} = \frac{\bigl(\text{err}_k^{(i,r)}\bigr)^{-L/2}}{\sum_{r'} \bigl(\text{err}_k^{(i,r')}\bigr)^{-L/2}}$$
   资产 $i$ 的 $L$ 步集成预测路径：
   $$\bar{P}_{k+l|k}^{(i)} = \sum_{r=1}^{3} \mu_k^{(i,r)} \hat{P}_{k+l|k}^{(i,r)}, \qquad l = 1,\dots,L$$

3. **跨资产协同卡尔曼滤波（CoKF，Eq. 11）**：堆叠联合状态 $X_k^{(r)} = [x_k^{(1)\top},\dots,x_k^{(M)\top}]^\top \in \mathbb{R}^{Mr}$；状态转移 $\tilde{F}=\text{blkdiag}(F,\dots,F)$、观测 $\tilde{H}$ 与观测噪声 $\tilde{W}=\text{diag}((\sigma_w^{(i)})^2)$ 均保持块对角/对角，**仅在联合过程噪声协方差 $\tilde{Q}\in\mathbb{R}^{Mr\times Mr}$ 中耦合跨资产相关性**（经济含义：共性冲击驱动隐状态，特质误差属于观测噪声）：
   $$\tilde{Q}_{(i-1)r+1,\,(j-1)r+1} = \rho_{ij}\sigma_v^{(i)}\sigma_v^{(j)}, \qquad \text{其余元素为 } 0$$
   其中 $\rho_{ij}$ 为样本期（`2005–2010`）资产日度价格变动的 Pearson 相关系数。**Lemma 1（退化性）**：当 $\rho = I_M$ 时，CoKF 精确退化为 $M$ 个独立的单资产 CKF。

### 2.2 滚动优化控制器：不确定度惩罚线性规划 MPC（Eq. 12）

针对每个资产建立风险隔离的独立账户 $(N_k^{(i)}, C_k^{(i)}, V_k^{(i)})$（$V_k = C_k + N_k P_k$），每天收盘后求解 $L-1$ 步交易序列 $u_{k+1},\dots,u_{k+L-1}$（$u_k = \Delta N_k$），**仅执行第一步 $u_{k+1}$**，次日重规划：

$$\max_{u_{k+1},\dots,u_{k+L-1}} \sum_{l=1}^{L-1} u_{k+l}\Delta\bar{P}_{k+l|k} - \lambda \sum_{l=1}^{L-1} |u_{k+l}|\,\omega_l$$

**约束条件**：(i) 周期末归零 $\sum_{l=1}^{L-1} u_{k+l} = -u_k$；(ii) 单笔交易额上限 $|u_{k+l}|P_{k+l} \le \beta V_k$（默认 $\beta = 0.5$，无杠杆）。
**不确定度权重**：
$$\omega_l = c\left(\sum_{j=0}^{l-1}\bigl[\bar{F}^j\bigr]_{1,1}^2\right)^{1/2}, \qquad \bar{F} = \sum_{r}\mu_k^{(r)} F^{(r)}$$
（*注*：原文未列出 $c$ 与 $L$ 的具体数值，仅给出风险偏好敏感性网格 $\lambda \in \{0.05, 0.1, 0.3, 0.6\}$。）引入松弛变量 $z_l \ge |u_{k+l}|$ 即可将该优化转化为**亚毫秒级线性规划（LP）**，纯 CPU 实时可跑、无需重训。

### 2.3 回测口径与核心实证结果（2010–2025，Tables II–V）

- **重要口径警示（Section IV-A）**：本文采用**无摩擦（frictionless）回测**——**零手续费、零滑点**、无杠杆、单笔 $\le 50\%$ 权益，初始资金 $V_0 = \$1000$；参数与 $\rho_{ij}$ 仅用 `2005–2010` 校准并冻结 15 年。

**表 A：2010–2025 样本外主结果对比（Table II 精选，FV=$1000 起）**

| 方法 | NASDAQ FV / MDD / CR / ASR / SoR | CSI300 FV / MDD / CR / ASR / SoR | TPX100 FV / MDD / CR / ASR / SoR | Global30 FV / MDD / CR / ASR / SoR |
|---|---|---|---|---|
| Informer | 1523 / 0.271 / 0.103 / 0.308 / 0.301 | 1350 / 0.221 / 0.093 / 0.261 / 0.256 | **2914** / 0.215 / **0.345 / 0.701 / 0.712** | **6088** / 0.362 / 0.334 / 0.743 / 0.763 |
| DLinear | 1262 / 0.265 / 0.058 / 0.244 / 0.239 | 1150 / 0.061 / **0.155** / 0.356 / 0.373 | 1119 / 0.203 / 0.037 / 0.145 / 0.140 | 1950 / 0.191 / 0.226 / 0.491 / 0.523 |
| RSR | 2196 / 0.127 / **0.416 / 0.667 / 0.698** | 820 / 0.277 / -0.048 / -0.217 / -0.216 | 504 / 0.759 / -0.059 / -0.270 / -0.266 | 2256 / 0.191 / 0.276 / 0.622 / 0.608 |
| DDG-DA | **2399** / 0.248 / 0.238 / 0.465 / 0.453 | 1200 / 0.126 / 0.098 / **0.436 / 0.459** | 382 / 0.732 / -0.085 / -0.502 / -0.522 | 1351 / 0.092 / 0.209 / 0.523 / 0.394 |
| StockMixer | 1193 / 0.272 / 0.043 / 0.162 / 0.165 | 1090 / 0.535 / 0.011 / 0.132 / 0.124 | 1096 / 0.359 / 0.017 / 0.111 / 0.111 | 3357 / 0.263 / 0.302 / 0.785 / 0.794 |
| **CKF†** | 1236 / **0.103** / 0.136 / 0.339 / 0.343 | 1117 / 0.218 / 0.034 / 0.138 / 0.131 | 1310 / 0.150 / 0.122 / 0.384 / 0.381 | 1178 / 0.107 / 0.097 / 0.331 / 0.327 |
| **CAST†** | 1633 / 0.114 / 0.287 / 0.523 / 0.514 | 1272 / 0.158 / 0.104 / 0.269 / 0.257 | 1152 / **0.134** / 0.071 / 0.228 / 0.226 | 1133 / **0.031** / 0.254 / 0.516 / 0.509 |

*审慎解读*：CAST 的核心优势是**极低回撤与全市场正向风险调整收益一致性**（在 4 个市场均处于 FV–MDD Pareto 前沿），而非绝对收益最优（例如 Global30 上 Informer 净值达 6088、但 MDD 高达 36.2%；CSI300 上 DDG-DA ASR 0.436 高于 CAST 0.269）。此外，零手续费假设对高频调仓偏友好，实盘须计入摩擦成本重验。

**表 B：危机压力测试 MDD（Table III）**

| 方法 | COVID-19 (2020) NASDAQ / CSI300 / TPX100 / Global30 | 2022 加息危机 NASDAQ / CSI300 / TPX100 / Global30 |
|---|---|---|
| Market (B&H) | 0.340 / 0.159 / 0.250 / 0.258 | 0.252 / 0.172 / 0.150 / 0.336 |
| AlphaStock | 0.052 / **0.032** / 0.032 / 0.033 | 0.070 / 0.059 / 0.036 / 0.064 |
| CKF | **0.045** / 0.057 / 0.055 / **0.009** | **0.026** / 0.086 / 0.033 / 0.018 |
| **CAST** | 0.071 / 0.035 / **0.009** / 0.010 | 0.103 / 0.077 / **0.016 / 0.017** |

**表 C：核心消融（Tables IV–V，NASDAQ / CSI300 的 ASR / MDD / FV）**

- **移除 MPC 风险惩罚（$\lambda = 0$）**：NASDAQ 恶化为 `-0.884 / 0.806 / $200`；CSI300 恶化为 `-0.445 / 0.816 / $240`——证明**不确定度风险惩罚 $\lambda\omega_l$ 是回撤控制的决定性引擎**。
- **移除多步预测（单步决策）**：NASDAQ `-0.271 / 0.467 / $627`；CSI300 `-0.165 / 0.420 / $790`。
- **移除 MPC 控制器**：NASDAQ `-0.442 / 0.570 / $453`；CSI300 `-0.015 / 0.352 / $882`。
- **单阶 KF 消融（Table V）**：`KF r=1` 零交易；`KF r=2` NASDAQ `-0.555 / 0.643 / $378`、CSI300 `-0.089 / 0.408 / $778`；`KF r=3` NASDAQ `-0.416 / 0.538 / $506`、CSI300 `-0.264 / 0.429 / $612`——均远劣于多阶融合 CKF 与跨资产 CoKF。
- **误差衰减检验（Fig. 5）**：15 年 5 个 3 年子窗口内，TPX100 上 ALSTM/RSR/DDG-DA 的归一化 RMAE 膨胀至初值的 **8–20 倍**，而 CKF/CAST 始终稳定在 **~1.0** 附近。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频（`Ashare_LFT`）
- **核心借用为“即插即用风险控制层”**：CAST 的解耦设计意味着 `Ashare_LFT` 不必弃用现有 Alpha 模型（如 LightGBM/因子打分），可直接把现有模型预测路径接入 **MPC 不确定度惩罚控制器（Eq. 12）** 并加入交易成本项 $-\gamma |u_{k+l}| P_{k+l}$。
- **扩展瓶颈（Section VI）**：全协方差 $\rho_{ij}$ 为 $O(M^2)$（$M=1000$ 约 50 万参数），A 股千股池须按**申万行业/风格分层低秩耦合**或滚动收缩相关矩阵替代。

### 3.2 商品期货 / 股指期货 / 国债期货（`Futures`）
- **极佳天然匹配——可直接用于分钟/日频 CTA**：期货主力合约池规模通常为 `30–60` 个品种（恰好匹配论文 `M=30` 的黄金维度！），且**商品板块内（黑色/能化/有色/农产品）与股指-国债间存在强跨资产相关性与剧烈机制切换**。CoKF 的三阶 IRW（震荡=1、线性趋势=2、加速/拐点=3）配合跨品种 $\tilde{Q}$ 耦合，以及 MPC 的显式换手成本/波动风险惩罚，可直接升级为多品种 CTA 的状态空间趋势预测器与组合风控层（在 Eq. 12 中补入期货双边手续费与保证金约束即可）。
- **可用 500ms 五档快照近似替代 L3**：若将 CAST 频率下沉至 1m/5m，无需逐笔数据，快照中间价即可作为观测值 $P_k$。
- **依赖逐笔委托无法直接复现**：无 L3 依赖阻塞项。

### 3.3 高频做市/执行（`hft_maker`）
- **数学结构高度契合最优执行与做市状态估计**：
  - **状态变量映射**：CoKF 追踪相关资产（如股指期货 IF/IH/IC/IM 或关联 ETF 与成分期货）的公允中间价（latent intrinsic value $y_k$）与速度/加速度状态，过滤盘口微观噪声 $w_k$；
  - **延迟/撤单/库存控制**：MPC（Eq. 12）求解仅需亚毫秒级 LP，**天然对应高频执行中的 TWAP/AC 轨迹重规划**；将 $\sum u_{k+l}=-u_k$ 替换为目标库存约束并将风险项 $\lambda |u_{k+l}| \omega_l$ 拓展为二次库存惩罚 $+\eta q_{k+l}^2\sigma^2$，即可在行情不确定度 $\omega_l$ 飙升时自动收缩挂单量与库存敞口。

### 3.4 可直接落地的候选因子/控制模块清单
1. `KB_arxiv_2609_14205_01_IRW_MULTIDIM_KF`：多阶积分随机游走（$r=1,2,3$）状态空间卡尔曼滤波（Eq. 4–7）
2. `KB_arxiv_2609_14205_02_CKF_CREDIBILITY_WT`：尺度逆卡方后验误差驱动的多阶在线可信度权重（Eq. 8–10）
3. `KB_arxiv_2609_14205_03_COKF_PROCESS_COUPLING`：过程噪声协方差跨资产耦合 CoKF（Eq. 11）
4. `KB_arxiv_2609_14205_04_MPC_UNCERTAINTY_LP`：预测不确定度惩罚线性规划 MPC 回撤控制器（Eq. 12）
