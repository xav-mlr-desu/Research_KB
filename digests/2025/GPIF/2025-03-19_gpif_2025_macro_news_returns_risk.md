---
schema_version: '2.0'
doc_id: gpif_2025_macro_news_returns_risk
title: Impact of macroeconomic news on asset returns and portfolio risk
source_type: academic_paper
institution: GPIF
institution_type: buy_side_quant
source_channel: GPIF Working Paper
series: GPIF Working Paper
authors:
- Amane Saito
- Koichi Miyazaki
report_date: '2025-03-19'
year: '2025'
publish_date: '2025-03-19'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- equity
- rates_bond
- fx_crypto
applicable_assets:
- multi_asset
- equity
- etf_lof
- rates_bond
- futures_index
- futures_treasury
- fx_crypto
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: adapt_needed
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: not_applicable
  options: adapt_needed
research_domain: event_driven
strategy_tracks:
- macro_cycle_clock
- treasury_rates_curve
- allweather_risk_parity
economic_l1:
- macro_cross_asset
- expectations_events
- volatility_higher_moments
economic_l2:
- growth_inflation_credit
- liquidity_rates_fx
- realized_vol_idiosyncratic
input_freq: event_irregular
holding_horizon: short_swing
data_tiers:
- rates_macro_indicators
- analyst_consensus
- price_daily_ohlcv
reproducibility: needs_alt_or_external_data
methodology:
- event_study
- statistical_econometric
- closed_form_formula
kb_status: tier1_verified
external_report_ids:
- GPIF:WP_20250319_MACRO_NEWS
source_url: https://www.gpif.go.jp/en/investment/research/working-paper.html
digest_rel_path: digests/2025/GPIF/2025-03-19_gpif_2025_macro_news_returns_risk.md
abstract: 针对大型养老金在宏观数据发布窗口进行无冲击再平衡的实务需求，论文改进 Andersen et al. (2003) / Hess et al. (2008) 经典新闻意外回归模型，提出两项核心改造：（1）用发布日相对过去 132 个交易日均值与标准差的标准化收益 Z-score 替代 AR(1) 残差；（2）用实时可得的“分析师预测极差 (F_max − F_min)”替代需要全样本前瞻信息的历史意外标准差。基于 2004-01-03 至 2024-12-17 共 252 个月（968 个发布日）的美国四大宏观指标（NFP、CPI、ISM PMI、零售销售 RST）与 7 类资产基准，新模型样本解释力大幅跃升：USGBI 调整 R² 从 2.77% 升至 13.75%、USD/JPY 从 4.12% 升至 10.38%、ACWI 从 1.96% 升至 6.66%，且此前不显著的日本债市 BPI 也变为极显著（R² 从 0.47% 升至 3.72%）。进一步采用 Golub et al. (2018) 场景 Z-score 分解四资产等权组合风险，发现宏观意外虽显著推升单资产波动率分量 V(z)（扩张期 |NFP| +0.244***、衰退期 +0.647**），但同步压低跨资产相关性分量 C(r, Σ)（|NFP| 扩张期 -0.164*、衰退期 -0.488*；|CPI| 扩张期 -0.192*），形成自动对冲机制使组合总风险 Z(r, Σ) 保持稳健。
---

# Impact of macroeconomic news on asset returns and portfolio risk

## 1. 元数据与来源说明

- **标题**：Impact of macroeconomic news on asset returns and portfolio risk
- **作者**：Amane Saito、Koichi Miyazaki（GPIF 员工工作论文，不代表官方观点）
- **机构归属**：`GPIF`（Government Pension Investment Fund，`buy_side_quant`）
- **版本与日期**：GPIF Working Paper，首页印刷日期 **March 19, 2025**（`2025-03-19`，共 13 页；PDF 元数据创建 `2025-03-17`）
- **来源链接**：<https://www.gpif.go.jp/en/investment/research/working-paper.html>
- **外部编号**：`GPIF:WP_20250319_MACRO_NEWS`
- **核验方式**：全文 13 页提取文本逐页通读，并视觉核验 Page 7（Table 2）与 Page 11（Table 4）确保正负号、公式与显著性星号 100% 精确。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 标准化新闻意外回归模型（Sec. 2.1, Eq. 1 & Remark 1）

相比传统研究（如 Andersen et al. 2003、Hess et al. 2008）采用 AR(1) 收益残差与全样本意外标准差，本文提出**完全因果、实时可构建**的双重标准化回归（区分 NBER 扩张期虚拟变量 $D_t^{exp}$ 与衰退期虚拟变量 $D_t^{rec}$）：

$$\frac{r_t - \bar{r}_t}{\sigma_t} = \alpha + \sum_{i=1}^{I} \beta_i^{exp}\cdot D_t^{exp}\cdot S_{i,t} + \sum_{i=1}^{I} \beta_i^{rec}\cdot D_t^{rec}\cdot S_{i,t} + \epsilon_t \tag{1}$$

- **被解释变量（单资产新闻日 Z-score）**：$\bar{r}_t$ 与 $\sigma_t$ 为发布日 $t$ **之前 132 个交易日（约 6 个月）**的日收益率均值与标准差；
- **对比旧版意外度量（Table 1）**：$S_{i,t}^{\text{legacy}} = \frac{A_{i,t} - F_{i,t}}{\mathrm{STD}(A_i - F_i)}$（分母依赖全样本事后信息，实盘不可得）；
- **本文实时意外度量（Table 2, Remark 1）**：以发布前分析师一致预期**极差**（最高预测 $F_{i,t}^{\max}$ 减最低预测 $F_{i,t}^{\min}$）归一化：
  $$S_{i,t}^{\text{range}} = \frac{A_{i,t} - F_{i,t}}{F_{i,t}^{\max} - F_{i,t}^{\min}}$$
  经济学直觉：即使实际值偏离中位数 $F_{i,t}$ 较大，只要分析师分歧（极差）也宽，则“市场意外程度”有限；反之若分析师高度一致而实际值偏离，则构成强烈意外冲击。
- **绝对值风险回归（Table 3）**：将左侧与右侧同步替换为 $\left|\frac{r_t-\bar{r}_t}{\sigma_t}\right|$ 与 $|S_{i,t}^{\text{range}}|$，用于分离“意外方向”与“意外幅度”对资产绝对偏离风险的解释力。

### 2.2 组合场景 Z-score 及其波动率-相关性正交分解（Sec. 3.1, Eqs. 2–6）

针对 GPIF 四大传统资产等权组合（$n=4$：ACWI、WGBI、TPXT、BPI），引入 Golub et al. (2018) 马氏距离与 Kinlaw & Turkington (2013/2014) 相关性意外分解：

1. **马氏距离（Mahalanobis Distance, Eq. 2）**：
   $$MD(\mathbf{r}, \boldsymbol{\Sigma}) = \sqrt{(\mathbf{r}-\bar{\mathbf{r}})^T \boldsymbol{\Sigma}^{-1}(\mathbf{r}-\bar{\mathbf{r}})}$$
   其中 $\bar{\mathbf{r}}$ 与 $\boldsymbol{\Sigma}$ 由发布日前 **132 个交易日**的日收益向量样本估计。
2. **场景 Z-score（Scenario Z-score, Eq. 3）**：
   $$Z(\mathbf{r}, \boldsymbol{\Sigma}) = \frac{MD(\mathbf{r}, \boldsymbol{\Sigma})}{\sqrt{n}}$$
3. **波动率 Z-score（Volatility Z-score, Eq. 4）**：将资产间相关系数置零（仅保留各资产个体标准化收益向量 $\mathbf{z}$）：
   $$V(\mathbf{z}) = \sqrt{\frac{\mathbf{z}^T\mathbf{z}}{n}}$$
4. **相关性 Z-score（Correlation Z-score, Eqs. 5–6）**：利用相关系数矩阵 $\boldsymbol{\Lambda}$ 与单位化 Z-score 向量 $\hat{\mathbf{z}} = \mathbf{z}/\sqrt{\mathbf{z}^T\mathbf{z}}$：
   $$C(\mathbf{r}, \boldsymbol{\Sigma}) = \frac{Z(\mathbf{r}, \boldsymbol{\Sigma})}{V(\mathbf{z})} = \sqrt{\hat{\mathbf{z}}^T \boldsymbol{\Lambda}^{-1}\hat{\mathbf{z}}}$$
   $C(\mathbf{r}, \boldsymbol{\Sigma})$ 对收益向量幅度具备**尺度不变性（scale invariant）**，仅取决于各资产冲击的相对方向与相关结构。若 $V(\mathbf{z})$ 上升而 $C(\mathbf{r}, \boldsymbol{\Sigma})$ 下降，即表明跨资产负向/低相关冲击在组合层相互抵消。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 样本与时间对齐口径（p.5 & Remark 2）

- **时间跨度**：**2004-01-03 至 2024-12-17**，共 252 个月，4 类美国宏观指标合计 **N = 968** 个不重复发布日（NFP 与 PMI 偶有同日发布）。
- **4 类美国宏观指标**：非农就业月度增量（NFP）、CPI 同比增速（CPI）、ISM 制造业 PMI 月度变化（PMI）、零售销售月度变化（RST）。
- **NBER 衰退期**：2007-12 至 2009-06，以及 2020-02 至 2020-04。
- **7 类资产基准与跨时区收益口径（Remark 2）**：ACWI (JPY)、SPXT (USD)、WGBI (JPY)、USGBI (USD)、USD/JPY 使用**发布日前收→当日收**；日本本土资产 TOPIX 含息 (TPXT, JPY) 与野村债指 BPI (JPY) 因美早盘发布时日股债已收盘，使用**发布日收→次日收**。

### 3.2 单资产回归核心对比（Table 1 vs Table 2 vs Table 3，**原文表格精确值**）

**模型解释力跃升对比（Adjusted $R^2$ 与 F 值）**：

| 指标 | ACWI (JPY) | SPXT (USD) | WGBI (JPY) | USGBI (USD) | TPXT (JPY) | BPI (JPY) | USD/JPY |
|---|---:|---:|---:|---:|---:|---:|---:|
| Table 1（旧版 STD 意外）Adj $R^2$ | 1.96% | 1.08% | 0.60% | 2.77% | 1.56% | 0.47% *(F=1.57 不显著)* | 4.12% |
| **Table 2（极差意外 $S^{\text{range}}$）Adj $R^2$** | **6.66%** | **2.85%** | **0.80%** | **13.75%** | **2.91%** | **3.72%** *(F=5.67\*\*\*)* | **10.38%** |
| Table 3（绝对值 $|S^{\text{range}}|$ 风险）Adj $R^2$ | 2.30% | 0.42% | -0.13% | **7.34%** | 1.86% | 1.17% | 2.39% |

**Table 2（极差意外对方向性 Z-score 收益的回归系数，核心项）**：
- **扩张期 NFP（`NFP^exp`）**：ACWI **+1.034\*\*\***、SPXT **+0.705\*\*\***、USGBI **-1.776\*\*\***、TPXT **+0.631\*\*\***、BPI **-0.915\*\*\***、USD/JPY **+1.171\*\*\***（股市喜强就业、美债日债受加息预期打压大跌、美元升值）。
- **扩张期 CPI（`CPI^exp`）**：USGBI **-0.529\*\***、USD/JPY **+0.758\*\*\***（股指不显著）。
- **扩张期 PMI（`PMI^exp`）**：全 7 类资产均显著——ACWI **+0.768\*\*\***、SPXT **+0.525\*\*\***、WGBI **+0.440\*\*\***（日元贬值驱动）、USGBI **-1.043\*\*\***、TPXT **+0.498\*\*\***、BPI **-0.391\*\***、USD/JPY **+0.897\*\*\***。
- **扩张期 RST（`RST^exp`）**：USGBI **-0.666\*\*\***、BPI **-0.339\***、USD/JPY **+0.557\*\*\***。
- **衰退期显著项**：`NFP^rec` → TPXT **-1.058\***；`CPI^rec` → USD/JPY **+1.310\*\***；`PMI^rec` → TPXT **+0.905\***；`RST^rec` → WGBI **+1.026\***、TPXT **+1.590\*\***。

*(Table 3 绝对值风险要点：扩张期 `|NFP|` 显著推升全部 7 类资产绝对波动，其中 USGBI 达 **+1.052\*\*\***、USD/JPY **+0.570\*\*\***；衰退期 `|NFP|` 推升 USGBI **+1.169\*\*\***、TPXT **+1.343\*\*\***；反常发现扩张期 `|RST|` 对 ACWI (**-0.283\*\***) 与 TPXT (**-0.282\***) 系数为负，作者推测零售数据发布于 NFP/CPI 之后，若与前两者方向相悖可能缓和单边波动预期。)*

### 3.3 四资产等权组合风险分解（Table 4, p.11，**原文表格精确值**）

| 解释变量 | 场景总风险 $Z(\mathbf{r},\boldsymbol{\Sigma})$ | 波动率分量 $V(\mathbf{z})$ | 相关性分量 $C(\mathbf{r},\boldsymbol{\Sigma})$ |
|---|---:|---:|---:|
| Intercept | 0.920\*\*\* | 0.889\*\*\* | 1.012 |
| `|NFP^exp|` | 0.083 | **0.244\*\*\*** | **-0.164\*** |
| `|CPI^exp|` | -0.007 | 0.102 | **-0.192\*** |
| `|PMI^exp|` | **0.284\*** | **0.239\*\*** | -0.003 |
| `|RST^exp|` | -0.240 | -0.202\* | -0.081 |
| `|NFP^rec|` | 0.071 | **0.647\*\*** | **-0.488\*** |
| Adjusted $R^2$ / F-value | 0.11% / 0.74 | 1.68% / 1.14 | 0.17% / 0.64 |

*(核心发现：无论是扩张期还是衰退期，非农 NFP 意外均剧烈推升组合底层资产波动率 $V(\mathbf{z})$，但同步显著压低跨资产相关性 $C(\mathbf{r},\boldsymbol{\Sigma})$，实现**股债汇自然对冲**，令组合总体 $Z(\mathbf{r},\boldsymbol{\Sigma})$ 在统计上近乎免疫。)*

### 3.4 审计警示与原文瑕疵

1. **极差归一化分母风险（严重实现隐患）**：$F^{\max}_{i,t} - F^{\min}_{i,t}$ 在分析师高度一致时可能逼近于零甚至为零，导致 $S_{i,t}^{\text{range}}$ 出现极端杠杆异常值（报告未披露截尾/Winsorize 处理或零分母情形，亦未报告分析师覆盖人数变化对极差的系统性偏差！建议工程落地改为预测**横截面标准差 $\sigma_F$** 或对极差做分位数下限截断）。
2. **跨时区噪音混入（Remark 2 自述）**：ACWI、WGBI 与 USD/JPY 在亚欧时段已交易了部分非美信息，用日度 `close-to-close` 会稀释美国早盘发布瞬间的纯净冲击（高频分钟窗更精确）。
3. **无预测模型检验与低显著性**：Table 4 三个回归的 F 检验**全部不显著**（Adj $R^2$ 仅 0.11%–1.68%），且衰退期仅覆盖 22 个月（GFC + COVID），子样本极小；此外 `C(r, Σ)` 截距 `1.012` 未标显著性星号（未说明检验零假设为 0 还是 1）。
4. **参考文献年份微瑕**：正文 p.10 引作 `Kinlaw and Turkington (2014)`，文末参考文献 [6] 印作 `(2013)`。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Futures（国债 / 股指 / 外汇期货）** | `direct` | 需宏观日历发布的**实际值 + 分析师一致预期（中位数、最高/最低或离散度）**，如 Bloomberg / Wind / 路透经济日历（**国内缺失实时分布数据则 `needs_alt_or_external_data`**）；资产端仅需日频连续合约收益率与 132 日协方差矩阵。 | **事件驱动风控与调仓避让**：(1) 将 `S_range` 迁移至中国 **PMI、社融/M2、CPI/PPI、GDP** 与美国 **NFP/CPI** 发布日，用 1 分钟/5 分钟窗口替代日度收益以消除跨时区噪声；(2) 国债期货（T/TL）对 NFP/PMI/社融意外敏感度最高（参考 USGBI 13.75% $R^2$），大额调仓应避开超预期低分歧（窄极差）发布窗口；(3) 对 $S^{\text{range}}$ 分母强制施加 `max(range, floor)` 或改用预期标准差，防止单点异常值爆仓。 |
| **Ashare_LFT（A 股低频 / 多资产配置）** | `adapt_needed` | 需接入宏观指标发布预期分布与股债汇日频净值；`Z/V/C` 组合分解公式完全开源即用。 | **组合压力测试利器**：将 `Scenario Z-score = Volatility Z-score × Correlation Z-score` 直接部署到 A 股-国债-黄金-美股 ETF 组合日度监控看板中，持续监测重大宏观发布日与通胀冲击下 `C(r, Σ)` 是否由 `<1` 的对冲保护转为 `>1` 的股债双杀。 |
| **hft_maker（高频做市）** | `adapt_needed` | 需毫秒/秒级新闻源推送及日历倒计时，仅借助本文关于“高共识+超预期放大绝对波动”的理论先验。 | 对接宏观事件日历，在 **NFP / CPI / PMI / 央行决议** 发布前按预期分歧度（低分歧 = 高意外弹性风险）动态拉宽做市报价价差并压低库存限额；具体撤单参数仍需本地盘口实测校准。 |
