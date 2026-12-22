---
schema_version: '2.0'
doc_id: pdf_ctsec_spark07_fmp_alpha_combine_2019
title: 借因子组合之力，优化 Alpha 因子合成——“星火”多因子专题报告（七）
source_type: broker_pdf
institution: 财通证券
institution_type: sellside_broker
source_channel: Quant-Report
series: “星火”多因子专题报告
authors:
- 陶勤英
- 张宇
report_date: '2019-09-10'
year: '2019'
publish_date: '2019-09-10'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- futures_commodity
- futures_index
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: portfolio_risk
strategy_tracks:
- cs_multifactor
- index_enhancement
economic_l1:
- ml_composite_meta
economic_l2:
- multi_factor_combiner
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- fundamental_pit
reproducibility: ready_formula
methodology:
- closed_form_formula
- convex_portfolio_opt
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hanzixuan/Quant-Report
digest_rel_path: digests/2019/财通证券/2019-09-10_ctsec_spark07_fmp_alpha_combine.md
abstract: 财通证券“星火”系列第 7 篇系统推导并实证对比了三类因子模拟组合（简单因子组合、纯因子组合、最小波动因子组合 Ω_k^MV = V^{-1}X_k / (X_k'V^{-1}X_k)）及四类 Alpha 因子合成方法（等权、Qian 2007 样本协方差 Max-ICIR、Qian 压缩协方差 Max-ICIR、以及借鉴 Menchero & Lee 2015 的最小波动因子组合资产配置法）。理论证明第 k 个因子的最小波动组合与其他因子的纯因子组合严格零相关，从而可将“求解 K 个 Alpha 因子权重 v_k”等价转化为“对 K 个最小波动因子组合做均值-方差配置 w_k”再映射回 v_k = (1/s_k)Σ G_{kj}^{-1} α_j^{MV}。实证检验 10 大风格三类组合，证实纯因子与最小波动组合 IR 全面压倒简单因子组合；以 Growth/Liquidity/SizeNL/ResVol 4 因子合成多空测试显示：QianShrink 录得最高信息比率 3.58（年化 37.10%、月胜率 87.78%），而最小波动因子组合法（MV）实现最低年化波动（9.72%）与最小最大回撤（5.10%，IR 3.41），显著优于等权（IR 2.40、回撤 11.11%）。
---

# 借因子组合之力，优化 Alpha 因子合成——“星火”多因子专题报告（七）

## 1. 元数据与来源说明

- **报告标题**：借因子组合之力，优化 Alpha 因子合成——“星火”多因子专题报告（七）
- **作者与机构**：陶勤英（S0160517100002）、张宇，财通证券研究所
- **发布日期**：`2019-09-10`
- **本地路径**：`raw_sources/github/track_b/Quant-Report/07-借因子组合之力，优化 Alpha 因子合成.pdf`（13 页）
- **核验口径**：通读全部 13 页公式推导及表 1–表 2（注：原文未明确披露第 4 节实证回测的起止日期区间）。

---

## 2. 三类因子模拟组合与 Menchero-Lee (2015) 合成推导

### 2.1 三类因子组合（FMP）显式权重公式

1. **简单因子组合（Simple FMP）**：回归加权均值 0、加权标准差 1 后一元 WLS，权重 $w_n^S = v_n X_{ns}$（零成本组合，受其他共线风格污染）；
2. **纯因子组合（Pure FMP）**：带行业市值加权收益为 0 约束的多元 WLS 解析解，权重矩阵 $\Omega^P = S(S^\top X^\top V X S)^{-1}(XS)^\top V$（单位暴露于目标因子，对其他风格/行业零暴露）；
3. **最小波动因子组合（Minimum Volatility FMP）**：在给定目标因子单位暴露约束下最小化全市场协方差 $V$ 风险：
   $$\min_w w^\top V w \quad \text{s.t. } w^\top X_k = 1 \quad \Longrightarrow \quad \Omega_k^{\text{MV}} = \frac{V^{-1}X_k}{X_k^\top V^{-1} X_k}$$
   - **关键正交性质**：$\operatorname{Cov}(\Omega_m^P, \Omega_k^{\text{MV}}) = \frac{(\Omega_m^P)^\top V V^{-1}X_k}{X_k^\top V^{-1}X_k} = \frac{(\Omega_m^P)^\top X_k}{X_k^\top V^{-1}X_k} = 0\ (k \neq m)$，即因子 $k$ 的最小波动组合与所有其他因子的纯因子组合严格不相关。

### 2.2 四类 Alpha 合成方法与 MV 映射公式

设复合信号 $\alpha = \sum_{k=1}^K v_k X_k^{(\alpha)}$，其最小波动组合权重 $h = \frac{1}{\lambda}V^{-1}\alpha = \sum_{k=1}^K \underbrace{\left(\frac{v_k s_k}{\lambda}\right)}_{w_k} h_k$，其中 $s_k = X_k^{(\alpha)\top} V^{-1} X_k^{(\alpha)}$、$h_k = V^{-1}X_k^{(\alpha)} / s_k$：
- **Menchero & Lee (2015) 最小波动组合合成法**：把 $K$ 个单因子 MV 组合视作 $K$ 个资产，估计其协方差矩阵 $G_{kl} = h_k^\top V h_l$ 与预期收益 $\alpha_k^{\text{MV}} = \sum_{m=1}^K X_{km}^{\text{MV}} (\text{IR}_m^P \cdot \sigma_m^P)$，求解均值方差最优配置 $w = \frac{1}{\lambda}G^{-1}\alpha^{\text{MV}}$，反解出最优因子合成权重：
  $$v_k = \frac{\lambda w_k}{s_k} = \frac{1}{s_k}\sum_{j=1}^K G_{kj}^{-1}\alpha_j^{\text{MV}}$$
- **Qian (2007) Max-ICIR 及其压缩版**：$w^* \propto \hat\Sigma_{\text{IC}}^{-1}\overline{\text{IC}}$；压缩版 $\hat\Sigma_{\text{Shrink}} = \lambda \Phi + (1-\lambda)\hat\Sigma_{\text{IC}}$，其中 $\Phi_{ij} = \bar{r}\sqrt{s_{ii}s_{jj}}$ 为等平均相关系数目标矩阵。

---

## 3. 核心实证结果（表 1 & 表 2）

### 3.1 十大风格三类因子组合信息比率对比（表 1 精选）

| 因子 | 简单因子组合 (年化 / 波动 / IR) | 纯因子组合 (年化 / 波动 / IR) | 最小波动因子组合 (年化 / 波动 / IR) |
| :--- | :---: | :---: | :---: |
| `Growth` | `4.17% / 2.16% / +1.93` | `5.83% / 1.27% / +4.60` | `5.66% / 1.29% / +4.39`（回撤 `1.02%`） |
| `Liquidity` | `-3.13% / 6.81% / -0.46` | `-7.01% / 2.18% / -3.21` | `-7.83% / 2.21% / -3.54` |
| `SizeNL` | `-2.82% / 4.93% / -0.57` | `-3.53% / 1.73% / -2.04` | `-5.90% / 1.79% / -3.29` |
| `Size` | `-5.63% / 7.15% / -0.79` | `-6.65% / 3.91% / -1.70` | `-8.83% / 3.46% / -2.55` |
| `ResVol` | `-3.25% / 6.67% / -0.49` | `-1.45% / 3.98% / -0.36` | `-5.67% / 3.18% / -1.78` |
| `EarningsYield` | `0.56% / 6.45% / +0.09` | `2.60% / 1.97% / +1.32` | `1.64% / 1.76% / +0.93` |

### 3.2 四大 Alpha 因子（`Growth / Liquidity / SizeNL / ResVol`）合成多空对比（表 2）

| 合成方法 | 年化收益 | 年化波动 | 信息比率 (IR) | 最大回撤 | 月胜率 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `Equal`（等权） | `44.32%` | `18.47%` | `2.40` | `11.11%` | `71.11%` |
| `QianSample`（样本协方差 Max-ICIR） | `34.48%` | `10.20%` | `3.38` | `5.83%` | `84.44%` |
| **`QianShrink`（平均相关压缩 Max-ICIR）** | **`37.10%`** | `10.37%` | **`3.58`** | `6.05%` | **`87.78%`** |
| **`MV`（最小波动因子组合配置法）** | `33.15%` | **`9.72%`** | `3.41` | **`5.10%`** | `86.67%` |

---

## 4. 审计警示与跨资产迁移

- **审计注意点**：(1) 报告表 2 标题笔误印作“多空组合对空净值表现”；(2) 未披露具体样本起止年份与交易成本，且 4 个测试因子本身出自同一风格池（非独立量价/基本面大因子库），与 `SellSide` 15 因子实证对比可见：当因子数量增加至 15+ 且存在弱因子时，必须对 `QianShrink` 施加权重收缩或非负/上限约束防止过集中；(3) `MV` 法依赖高质量个股协方差阵 $V$，其最大优势在于**显式把组合风险模型 $V$ 前置融入 Alpha 合成层**，实现信号层与组合优化层的数学自洽。
- **跨资产迁移**：`Ashare_LFT` 可采用 **`QianShrink`（平均相关收缩 Max-ICIR）** 作为高性价比基准合成器，并在接入结构化风险阵 $V$ 后测试 `MV` 合成降波效果；`Futures` 跨品种截面 CTA 可直接将 $V$ 设为品种收益协方差矩阵，用 `MV` 法或 `QianShrink` 合成趋势/展期/动量/波动多因子。
