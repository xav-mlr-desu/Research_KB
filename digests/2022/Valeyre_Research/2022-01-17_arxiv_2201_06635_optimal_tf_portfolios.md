---
schema_version: '2.0'
doc_id: arxiv_2201_06635
title: Optimal trend following portfolios
source_type: academic_paper
institution: Valeyre_Research
institution_type: independent_research
source_channel: arXiv q-fin.PM / CTA-Quant-Papers
series: arXiv Preprint
authors:
- Sebastien Valeyre
report_date: '2022-01-17'
year: '2022'
publish_date: '2022-01-17'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- futures_index
- futures_treasury
- fx_crypto
applicable_assets:
- futures_commodity
- futures_index
- futures_treasury
- fx_crypto
- etf_lof
- multi_asset
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: native
  futures_index: native
  futures_treasury: native
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: portfolio_risk
strategy_tracks:
- cta_trend_momentum
- allweather_risk_parity
economic_l1:
- momentum_trend
economic_l2:
- ts_momentum
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- convex_portfolio_opt
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- arXiv:2201.06635
source_url: https://arxiv.org/abs/2201.06635
digest_rel_path: digests/2022/Valeyre_Research/2022-01-17_arxiv_2201_06635_optimal_tf_portfolios.md
abstract: 论文在带漂移项（风险溢价 μ）与随机趋势协方差矩阵 C_ξ 的高斯自相关多资产收益模型中，推导最大化组合夏普比率平方的最优线性趋势跟踪权重闭式近似解 ω ≈ C⁻¹(h_ξ C_ξ + h_μ M)C⁻¹。通过对趋势协方差结构的三种简化设定，最优组合被统一分解为四个基础组合的线性叠加：风险平价（RP）、朴素马科维茨（NM）、不可知风险平价（ARP）与风险平价上的趋势跟踪（ToRP）。基于 47 个全球期货品种（24 股指、14 债券、9 外汇，1985–2020）日频回测验证：ToRP 显著优于 ARP 与 NM，剔除 RP 后的 ARP+ToRP 组合夏普突破 1.18–1.25。
---

# Optimal trend following portfolios（多资产最优趋势跟踪组合的统一解析解）

## 1. 元数据与来源说明

- **标题**：Optimal trend following portfolios
- **作者**：Sebastien Valeyre（Valeyre Research, Cannes, France）
- **机构归属**：`Valeyre_Research`（`independent_research`）
- **版本与日期**：`arXiv:2201.06635v1 [q-fin.PM]`，提交日期 **2022-01-17**（首页落款 January 19, 2022，共 33 页）。
- **来源链接**：
  - 原文 arXiv URL：<https://arxiv.org/abs/2201.06635>
  - 收录仓库：<https://github.com/jackywong1228/CTA-Quant-Papers>
- **核验方式**：全文 `pdftotext` 提取 + 第 16–17 页 `page_image` 目视核对（捕获了正文中数值与图 1 图注之间的预印本内部微小差异）。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 多资产自相关+漂移收益模型（Section 2.1, Eq. 1–6）

将经实现波动率缩放（volatility-resized）后的对数收益建模为常数风险溢价 $\mu^j$、瞬时噪声 $\varepsilon_t^j$ 与随机趋势（由独立高斯冲击 $\xi_{t'}^j$ 经指数衰减核 $A^j$ 生成，离散化 OU 过程）之和：

$$r_t^j = \mu^j + \varepsilon_t^j + \sum_{t'=1}^{t-1} A_{t,t'}^j \xi_{t'}^j \tag{1}$$

其中 $\langle \varepsilon_t^j \varepsilon_{t'}^k\rangle = \delta_{t,t'} C_\varepsilon^{j,k}$、$\langle \xi_t^j \xi_{t'}^k\rangle = \delta_{t,t'} C_\xi^{j,k}$、$\langle \varepsilon_t^j \xi_{t'}^k\rangle = 0$。

趋势跟踪组合允许**跨资产信号权重矩阵 $\omega_t^{j,k}$**（用资产 $k$ 的历史趋势信号决定资产 $j$ 的头寸）：

$$\Pi_t^j = \sum_{k=1}^n \omega_t^{j,k} s_k(r_1^k, \dots, r_{t-1}^k), \qquad s_k = \sum_{t'=1}^{t-1} S_{t,t'}^k r_{t'}^k \tag{4, 6}$$

### 2.2 最大化平方夏普比率的近似闭式解（Section 2.2, Eq. 8–9 & Appendix A）

精确最优解需逐期求解 $n^2$ 个非线性二次方程（Eq. A.12）。在假设所有资产使用相同趋势核 $S, A$ 且 $C_\xi, M = \mu\mu^\top$ 远小于噪声协方差 $C_\varepsilon \approx C$ 的条件下，得到稳态近似闭式解：

$$\omega \approx C^{-1}\left(h_\xi C_\xi + h_\mu M\right) C^{-1} \tag{9}$$

其中 $h_\xi = c (SAA^\top)_{t,t}/(SS^\top)_{t,t}$、$h_\mu = c \hat{S}_t / (SS^\top)_{t,t}$ 分别为趋势自相关项与风险溢价漂移项的相对权重系数。

### 2.3 四大基础组合推导（Section 3, Eq. 13, 14, 25, 26）

令 $C = \Sigma \tilde{C} \Sigma$（$\Sigma$ 为对角波动率阵，$\tilde{C}$ 为相关阵），$\mathbf{1}$ 为股/债取 1、外汇取 0 的向量，对 $(M, C_\xi)$ 做不同结构假设可统一还原四大组合：

1. **风险平价组合（Risk Parity, RP, Eq. 13）**：设 $C_\xi = 0$ 且所有非汇率资产夏普相等（$\mu^j \propto \Sigma_{jj}$，外汇 $\mu^j = 0$）：
   $$\Pi_t^{\text{RP}} \propto C^{-1}\Sigma \mathbf{1}$$
2. **朴素马科维茨趋势组合（Naive Markowitz, NM, Eq. 14）**：设 $M = 0$ 且 $C_\xi \propto C$：
   $$\Pi_t^{\text{NM}} \propto C^{-1} s = \sum_k \lambda_k^{-1}(u_k^\top s) u_k$$
   *缺陷*：给小特征值（往往对应虚假相关性噪音）分配了过高相对风险（$\propto \lambda_k^{-1/2}$），实盘极易过拟合。
3. **不可知风险平价（Agnostic Risk Parity, ARP, Eq. 25）**：设 $M=0$ 且归一化趋势相关阵 $\tilde{C}_\xi$ **仅有一个非零特征值、特征向量方向 $u_1$ 未知**（均匀先验平均，对齐 Benichou et al. 2017）：
   $$\Pi_t^{\text{ARP}} \propto \Sigma^{-1} \tilde{C}^{-1/2} \Sigma^{-1} s \tag{25}$$
   *几何意义*：在相关阵的所有主成分（eigenmodes）上分配**等量无条件实现风险**。
4. **风险平价上的趋势跟踪（Trend-on-Risk-Parity, ToRP, Eq. 26）**：设 $\tilde{C}_\xi$ 的唯一主导特征向量**已知即为风险平价方向** $u_1 \propto \mathbf{1}$：
   $$\Pi_t^{\text{ToRP}} \propto \left((\Sigma \mathbf{1})^\top C^{-1} s\right) C^{-1}\Sigma \mathbf{1} \tag{26}$$
   *直觉*：先将所有资产趋势信号投影至 RP 组合得到全局“Risk-On/Risk-Off 趋势标量”，再据此动态加减杠杆持有 RP 组合。

### 2.4 实证参数与估计细节（Section 4.1, Eq. 27–30）

- **标的池（Table 1, p.15）**：**47 个高流动性全球期货**——24 个股指期货、14 个国债期货、9 个外汇期货（**不含商品期货**！）。
- **区间**：全数据 1985-05-08 至 2018-12-31 / **夏普统计 1993-01-01 至 2020-08-27**（原文 p.13 有日期笔误，p.17 结论写 1985–2020）。
- **EMA 趋势信号（Eq. 27）**：$S_{t,t'} = (1-\eta)^{t-t'-1}\ (t>t')$，**$\eta = 1/100$**（日频）。
- **波动率与相关性估计（Eq. 28–30）**：
  - 单资产方差（日频 EMA，$\eta = 1/100$）：$v_t^j = (1-\eta)v_{t-1}^j + \eta (r_t^j)^2$；
  - 跨资产协方差（**周频收益 $\hat{r}_t^j$ 消除全球跨时区错位**，EMA **$\eta' = 1/750$**）：$\hat{C}_t^{ij} = (1-\eta')\hat{C}_{t-1}^{ij} + \eta' \hat{r}_t^i \hat{r}_t^j$，归一化后经**旋转不变估计量（RIE, Bun-Bouchaud-Potters 2016/2017）清洗特征值**得 $C$。

### 2.5 核心实证结果（严格记录原文正文与图注差异）

> **内部核验警示**：本文为 arXiv v1 预印本，**正文 p.16 与图 1 图注 p.17 存在轻微数字差异**，以下并列记录供核查，绝不混用：

| 组合 / 策略 | 正文报告夏普 (p.16) | 图 1 图注夏普 (p.17) | 与 RP 相关性 (Table 2, p.20) | 与 ARP 相关性 (Table 2) |
|---|---:|---:|---:|---:|
| Risk Parity (RP) | 1.32 | 1.24 | 1.00 | 0.23 |
| Agnostic Risk Parity (ARP) | 0.76 | 0.75 | 0.23 | 1.00 |
| Naive Markowitz (NM) | 0.51 | 0.52 | 未报告 | 未报告 |
| Equally Weighted (EW) | 未在正文单列 | 0.65 | 未报告 | 未报告 |
| Trend on Risk Parity (ToRP) | 1.19 | 1.13 | **0.59** | **0.34** |
| **最优组合 (含 RP)** | 未单列 | **1.37** (19.5% ARP / 51% RP / 30% ToRP) | — | — |
| **最优组合 (剔除 RP)** | **1.25** (27% ARP / 73% ToRP) | **1.18** (28% ARP / 72% ToRP) | — | — |

- **实盘稳健权衡建议（p.16）**：ToRP 持仓周期更短、冲击成本更高且与 RP 相关性达 0.59（历史上多头信号多于空头）。作者建议稳健配置为 **75% ARP + 25% ToRP**（图 2 显示 ToRP 权重只要高于约 25%——原文图 2 图注有笔误写 "above 75%"，目视 p.18 曲线实际在权重约 0.25–0.3 以上即突破夏普 1.0！）。
- **未报告项**：**完全未扣除交易成本与市场冲击**；未报告年化收益/波动率绝对值、最大回撤与换手率；未纳入商品期货品种（扩展至商品为自然下一步）。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)

- **可用性（`adapt_needed`）**：不可直接照搬全球股/债/汇 RP 方向（A 股个股相关性结构与做空受限完全不同），但核心数学工具 **RIE 相关矩阵清洗 + ARP 逆平方根去相关配权** $\tilde{C}^{-1/2} s$ 可直接迁移至 **多因子/行业轮动组合权重优化**，避免马科维茨对小特征值噪音的过度押注。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)

- **可直接用于分钟/日频 CTA**：**原生适用（`native`）**！虽然原论文回测仅覆盖 47 个股/债/汇期货，但其公式完全不限资产类别：
  - 将国内 **股指（IF/IH/IC/IM）+ 国债（TS/TF/T/TL）+ 黑色/有色/能化/农产核心主力商品期货** 合并构建协方差矩阵（因同一交易日历，甚至无需用周频对齐时区，但建议保留 RIE 清洗！）；
  - **重要本土化修正**：对于商品期货，不要直接假设所有品种均具有正风险溢价 $\mu^j > 0$（即 ToRP 中 $\mathbf{1}$ 向量需按资产类别区隔：股指/国债/黄金设正漂移，或改用 Carry 方向替代固定 $\mathbf{1}$），而 **ARP（`Sigma^-1 * C_corr^-1/2 * Sigma^-1 * s`）** 可直接跨全品种商品 CTA 落地，显著降低产业链共振品种（如螺纹-铁矿-焦炭）的重复风险暴露！
- **可用 500ms 五档快照近似替代 L3**：不需要 L3。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市/执行 (`hft_maker`)

- **组合风控映射**：高频跨品种套利/做市仓位聚合层可借鉴 **ARP 的特征值风险均衡**思想——监控组合在协方差矩阵各特征模式上的实时风险分布（图 3），避免在第二主成分（股债跷跷板 / 黑色-能化联动因子）上隐性堆积趋势方向性敞口。

### 3.4 可直接落地的候选因子/信号表达式清单

1. **波动率归一化 EMA 趋势信号**：`r_volnorm = log(close / delay(close, 1)) / sqrt(ema(r^2, eta=0.01)); s_ema = ema(r_volnorm, eta=0.01)`（Eq. 27, 30）
2. **ARP 跨品种趋势组合权重**：`w_arp = inv(Sigma) @ inv_sqrt(C_rie) @ inv(Sigma) @ s_ema`（Eq. 25，用周频 EMA $\eta'=1/750$ + RIE 清洗相关阵）
3. **ToRP 全局风险平价趋势权重**：`torp_scalar = (Sigma @ one).T @ inv(C_rie) @ s_ema; w_torp = torp_scalar * (inv(C_rie) @ Sigma @ one)`（Eq. 26）
4. **稳健双组件 CTA 合成权重**：`w_opt_robust = 0.75 * w_arp_voltarget + 0.25 * w_torp_voltarget`（Section 4.2；激进最优含 RP 为 19.5% ARP + 51% RP + 30% ToRP）
