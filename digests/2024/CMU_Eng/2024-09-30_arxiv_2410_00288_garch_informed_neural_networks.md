---
schema_version: '2.0'
doc_id: arxiv_2410_00288
title: GARCH 信息嵌入神经网络波动率预测（GARCH-Informed Neural Networks, GINN）
source_type: academic_paper
institution: CMU_Eng
institution_type: academic
source_channel: arXiv / Carnegie Mellon University College of Engineering
series: Physics-Informed Volatility Modeling
authors:
- Zeda Xu
- John Liechty
- Sebastian Benthall
- Nicholas Skar-Gislinge
- Christopher McComb
report_date: '2024-09-30'
year: '2024'
publish_date: '2024-09-30'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- equity
- futures_index
applicable_assets:
- equity
- etf_lof
- futures_index
- futures_commodity
- futures_treasury
- options_equity
- options_commodity
- fx_crypto
migration_matrix:
  cn_equity: direct
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: direct
research_domain: portfolio_risk
strategy_tracks:
- dl_rl_gp_mining
- options_vrp_covered
- signal_processing_timing
economic_l1:
- volatility_higher_moments
- ml_composite_meta
economic_l2:
- realized_vol_idiosyncratic
- dl_sequence_embedding
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- deep_learning
- statistical_econometric
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- arXiv:2410.00288v1
source_url: https://arxiv.org/abs/2410.00288
digest_rel_path: digests/2024/CMU_Eng/2024-09-30_arxiv_2410_00288_garch_informed_neural_networks.md
abstract: 借鉴物理信息神经网络（PINN）思想，提出 GARCH 信息嵌入神经网络（GINN）：将经典 GARCH(1,1) 对次日条件方差的滚动预测作为正则项嵌入 3 层 256 宽 LSTM 的复合损失函数 Loss = λ·MSE(σ², σ̂²_GINN) + (1-λ)·MSE(σ̂²_GARCH, σ̂²_GINN)，同时考察纯 GARCH 蒸馏特例 GINN-0（λ=0）。在独立验证集 NASDAQ（IXIC）上经参数扫描确定最优权重 λ=0.01。在 1992-06 至 2022-05（样本外 2013-06 起，约 30%）全球 7 大股指（GSPC、DJIA、NYA、RUT、HSI、NIK、FTSE）评估中，GINN 与 GINN-0 合计斩获 21 项指标中的 16 个第一、18 个第二；GINN 平均指标较 GARCH、GJR-GARCH、TGARCH、纯 LSTM 分别提升 5.81%、22.72%、18.79%、22.05%（GINN-0 分别提升 5.43%、22.38%、18.45%、21.70%）。但作者诚实指出：在港股（HSI）与日经（NIK）上非对称模型（TGARCH/GJR-GARCH）反超 GINN；合成 GARCH 仿真显示持续性 π=α+β<0.9 时 GINN 占优，而 π∈[0.9,1) 时 GARCH 持平或更优；FFT 残差频谱表明 GINN 抑制了高频噪声误差但对极低频长周期变化残差更大。
---

# GARCH 信息嵌入神经网络波动率预测（GARCH-Informed Neural Networks, GINN）

## 1. 元数据与来源说明

- **论文标题**：GARCH-Informed Neural Networks for Volatility Prediction in Financial Markets
- **作者**：Zeda Xu（CMU）, John Liechty（Penn State）, Sebastian Benthall（NYU）, Nicholas Skar-Gislinge（Lund Univ.）, Christopher McComb（CMU）
- **主导机构**：College of Engineering, Carnegie Mellon University（一作与通讯/末作单位）
- **版本与日期**：`arXiv:2410.00288v1 [q-fin.CP]`, 2024-09-30（共 9 页）
- **原始 PDF**：`70_GARCH_Neural_Networks_Volatility_Xu2024.pdf`
- **来源链接**：`https://arxiv.org/abs/2410.00288`
- **核验方式**：全文 `pdftotext -layout` 逐行核验，并对第 3–7 页（含 Figure 3 网络结构、Figure 4 工作流、**Table I 完整数值表**、Figure 5–7）进行高分辨率 `page_image` 视觉转录与复核（Table I 在 `pdftotext` 中为空白图像，全部 126 个指标单元格均已由高分图像人工核对）。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 数据定义与真实方差代理（Section II-A, II-C, II-D）

- **对数日收益**（式 1）：$r_t = \ln(P_t / P_{t-1})$（注：从 Table I 的 MSE 量级 5.6–31.5 及 Fig. 5–6 纵轴 `10^-2 ~ 10^2` 判断，实际数值计算对日收益使用了百分比缩放口径，即常见 `arch` 库习惯 $100\times r_t$，原文正文未明示缩放因子 100）。
- **滚动 AR 均值与“真实”当日方差代理**（式 10–11，90 日滚动窗）：
  $$\hat{\mu}_t = \mathrm{AR}(r_{t-90}, r_{t-89}, \dots, r_{t-1}), \qquad \sigma_t^2 = (r_t - \hat{\mu}_t)^2$$
- **基准统计模型**（Python `arch` 6.1.0，90 日滚动拟合，式 4–6）：
  - `GARCH(1,1)`：$\sigma_t^2 = \alpha_0 + \alpha_1\varepsilon_{t-1}^2 + \beta_1\sigma_{t-1}^2$
  - `GJR-GARCH(1,1,1)`：$\sigma_t^2 = \alpha_0 + \alpha_1\varepsilon_{t-1}^2 + \gamma_1\varepsilon_{t-1}^2\mathbf{1}_{\{\varepsilon_{t-1}<0\}} + \beta_1\sigma_{t-1}^2$
  - `TGARCH(1,1,1)`：$\sigma_t^2 = \alpha_0 + \alpha_1|\varepsilon_{t-1}| + \gamma_1|\varepsilon_{t-1}|\mathbf{1}_{\{\varepsilon_{t-1}<0\}} + \beta_1\sigma_{t-1}^2$（注：原文式 6a 左侧写 $\sigma_t^2$，实际标准 Zakoian 口径为 $\sigma_t$，如实标注原文写作形式）。

### 2.2 GINN 与 GINN-0 混合架构及复合损失（Section II-D–F, Figure 3–4）

- **网络结构（PyTorch，纯 LSTM 与 GINN 完全相同，Figure 3）**：
  - 输入：过去 90 日历史代理方差序列 $(\sigma_{t-90}^2, \dots, \sigma_{t-1}^2)$；
  - 3 层 LSTM（每层宽度 `256`，层间 Dropout）$\to$ Linear(`256 -> 128`) $\to$ BatchNorm(`128`) $\to$ ReLU(`128`) $\to$ Linear(`128 -> 1`) $\to$ 预测方差 $\hat{\sigma}_t^2$；
  - 优化器：AdamW，训练 `300 epochs`（多轮重复训练降噪）。
- **GINN 复合损失（式 17）**：以固定均值 GARCH(1,1) 滚动预测 $\hat{\sigma}_{t,\mathrm{GARCH}}^2$ 作为正则项嵌入损失函数：
  $$\mathcal{L}_{\mathrm{GINN}} = \lambda \cdot \mathrm{MSE}\big(\sigma_t^2, \hat{\sigma}_{t,\mathrm{GINN}}^2\big) + (1-\lambda)\cdot \mathrm{MSE}\big(\hat{\sigma}_{t,\mathrm{GARCH}}^2, \hat{\sigma}_{t,\mathrm{GINN}}^2\big)$$
  - **独立超参搜索**（Section II-H）：在单独留出的 **NASDAQ (IXIC)**（1992-06-01 至 2022-05-31，2013-06-01 切分）上扫描 $\lambda\in[0,1]$（0–0.2 步长 0.01，0.2–1 步长 0.05），确定最优 **`λ = 0.01`**。
- **GINN-0 特例（式 18）**：$\lambda = 0$，即训练损失完全不直接访问 $\sigma_t^2$，仅拟合 $\hat{\sigma}_{t,\mathrm{GARCH}}^2$：
  $$\mathcal{L}_{\mathrm{GINN-0}} = \mathrm{MSE}\big(\hat{\sigma}_{t,\mathrm{GARCH}}^2, \hat{\sigma}_{t,\mathrm{GINN}}^2\big)$$

### 2.3 样本外完整实证结果（Table I，视觉转录，2013-06-01 至 2022-05-31）

数据集：7 大股指（Yahoo Finance，1992-06-01 至 2022-05-31，每指约 7,500 交易日，以 `2013-06-01` 严格划分 70% 训练 / 30% 样本外测试）。

| 指数 | 指标 | GARCH | GJR-GARCH | TGARCH | LSTM | **GINN** | **GINN-0** |
|---|---|---:|---:|---:|---:|---:|---:|
| **GSPC** | $R^2$ | 0.299 | -0.053 | -0.092 | 0.011 | **0.329** | 0.319 |
| | MSE | 16.471 | 24.473 | 25.263 | 23.241 | **15.774** | 16.004 |
| | MAE | 1.094 | 1.159 | 1.162 | 1.181 | 1.042 | **1.041** |
| **DJIA** | $R^2$ | 0.266 | -0.061 | 0.017 | 0.011 | **0.339** | 0.295 |
| | MSE | 22.049 | 31.477 | 29.112 | 29.726 | **19.847** | 21.173 |
| | MAE | 1.122 | 1.192 | 1.169 | 1.185 | 1.068 | **1.053** |
| **NYA** | $R^2$ | 0.266 | -0.159 | -0.131 | 0.031 | **0.323** | 0.321 |
| | MSE | 19.654 | 30.593 | 29.783 | 25.950 | **18.114** | 18.170 |
| | MAE | 1.098 | 1.192 | 1.168 | 1.139 | **1.045** | 1.051 |
| **RUT** | $R^2$ | 0.267 | -0.094 | -0.005 | -0.016 | **0.323** | 0.313 |
| | MSE | 13.221 | 19.486 | 17.817 | 18.318 | **12.214** | 12.388 |
| | MAE | 1.068 | 1.129 | 1.105 | 1.145 | 0.976 | **0.974** |
| **HSI** | $R^2$ | 0.035 | -0.003 | **0.079** | -0.154 | 0.052 | 0.058 |
| | MSE | 5.823 | 6.096 | **5.601** | 6.969 | 5.721 | 5.685 |
| | MAE | **1.116** | 1.136 | 1.124 | 1.217 | 1.154 | 1.145 |
| **NIK** | $R^2$ | 0.004 | 0.073 | **0.100** | -0.158 | 0.059 | 0.066 |
| | MSE | 6.153 | 5.763 | **5.595** | 7.154 | 5.812 | 5.770 |
| | MAE | 1.110 | 1.086 | 1.075 | 1.127 | **1.036** | 1.047 |
| **FTSE** | $R^2$ | -0.004 | -0.034 | 0.072 | -0.036 | **0.154** | 0.144 |
| | MSE | 16.391 | 16.851 | 15.100 | 16.918 | **13.819** | 13.979 |
| | MAE | 1.177 | 1.197 | 1.155 | 1.263 | **1.081** | 1.088 |

> **关键机制发现与审慎评述（Section III–IV）**：
> 1. **持续性门槛（仿真 GARCH(1,1)）**：定义 $\pi = \alpha + \beta$；当高持续性 $0.9 \le \pi < 1$ 时传统 GARCH 与 GINN 持平或更优，而低持续性 $\pi < 0.9$ 时 GINN 更易胜出。
> 2. **为何 GINN-0（纯拟合 GARCH）也能击败 GARCH？** 曲线对比（Fig. 6）显示 GINN/GINN-0 均明显更平滑、尖峰更温和。由于 $R^2$/MSE/MAE 对极端误差与错位尖峰惩罚过重，LSTM 隐式起到了时序平滑正则化作用。作者特别警示：评估指标本身可能偏爱平滑预测，未必最优反映期权定价或尾部风控所需峰值灵敏度！
> 3. **频域证据（Figure 7，FFT 残差幅值谱）**：GINN 残差在高频（短期日度）区间幅值显著低于 GARCH，但在极低频（长期）区间幅值高于 GARCH。
> 4. **基准依赖局限**：在杠杆效应显著的亚洲市场（HSI、NIK）上 GARCH(1,1) 本身失效（$R^2 \le 0.035$），拖累 GINN/GINN-0 落后于 TGARCH（$0.079 / 0.100$）。实际落地若目标市场有明显非对称性，应将正则项升级为 TGARCH/GJR-GARCH。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：可直接用于全市场指数波动率择时、目标波动率仓位缩放及 Barra 风险模型特异性波动率预测；但建议：① 将 `AR(90)` 残差平方替换为 5 分钟高频已实现方差（RV）以大幅降低日度代理噪音；② 因 A 股存在明显跌市放量/杠杆效应，建议对比 `TGARCH-Informed NN`。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：日频 CTA 波动率缩放（`vol targeting`）及趋势策略动态止损带宽可**直接**采用 GINN/GINN-0（`λ=0.01` 或 `0`），尤其在 $\pi=\alpha+\beta < 0.9$ 的商品品种上平滑效果可减少无谓调仓换手；对 `2020-03` 类突发极端尖峰，需同时监控原始 GARCH/TGARCH 防止低估尾部风险！
  - **可用 500ms 五档快照近似替代 L3**：不适用（本文为日频收益序列，若扩展至日内波动率预测可用 1m/5m RV）。
  - **依赖逐笔委托无法直接复现**：无。
- **高频做市/执行 (`hft_maker`)**：不可直接用于微秒级报价，但“用参数化物理/统计先验模型输出作为轻量化神经网络正则项”的思想极适合做市商日内短期已实现波动率（Avellaneda-Stoikov $\sigma$ 参数）估计——避免黑盒 LSTM 在低信噪比下过拟合，同时降低参数抖动导致的报价撤挂损耗。
- **可直接落地的候选因子/信号表达式清单**：
  1. `GINN_Hybrid_Vol`: $\mathcal{L}=0.01\cdot\mathrm{MSE}(\sigma_t^2,\hat{\sigma}^2)+0.99\cdot\mathrm{MSE}(\hat{\sigma}_{\mathrm{GARCH}}^2,\hat{\sigma}^2)$
  2. `GINN0_Distill_Vol`: $\mathcal{L}=\mathrm{MSE}(\hat{\sigma}_{\mathrm{GARCH}}^2,\hat{\sigma}^2)$（纯平滑蒸馏版）
  3. `GARCH_Persistence_Regime`: $\pi_t = \alpha_t + \beta_t$（用于自适应切换传统 GARCH 与 GINN，阈值 `0.9`）
  4. `AR_Resid_RV_Proxy`: $\sigma_t^2 = (r_t - \mathrm{AR}_{90}(r_{t-90:t-1}))^2$
