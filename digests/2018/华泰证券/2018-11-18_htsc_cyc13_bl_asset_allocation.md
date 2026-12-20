---
schema_version: '2.0'
doc_id: pdf_htsc_cyc13_bl_alloc
title: 周期轮动下的BL资产配置策略——基于大类资产价格的周期运动变化规律
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券金融工程研究
series: 华泰金工周期系列研究之十三
authors:
- 林晓明
- 黄晓彬
- 张泽
- 韩晳
report_date: '2018-11-18'
year: '2018'
publish_date: '2018-11-18'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- multi_asset
- equity
- rates_bond
- futures_commodity
applicable_assets:
- multi_asset
- equity
- etf_lof
- rates_bond
- futures_commodity
- futures_index
- futures_treasury
- fund_public_private
migration_matrix:
  cn_equity: direct
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: native
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: asset_allocation_fof
strategy_tracks:
- macro_cycle_clock
- allweather_risk_parity
economic_l1:
- macro_cross_asset
- ml_composite_meta
economic_l2:
- growth_inflation_credit
- multi_factor_combiner
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- rates_macro_indicators
reproducibility: needs_feature_eng
methodology:
- signal_processing
- convex_portfolio_opt
- statistical_econometric
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- '3530041'
source_url: https://github.com/industry-report/huatai-finengi-report
digest_rel_path: digests/2018/华泰证券/2018-11-18_htsc_cyc13_bl_asset_allocation.md
abstract: 华泰金工将系统周期三因子定价模型（42个月基钦周期、100个月朱格拉周期、200个月库兹涅茨周期，经两级SUMPLE算法合成）输出的滞后5期同比序列增加值（I=-5）作为Black-Litterman（BL）模型的主观收益观点Q，以各资产收益方差构建对角误差矩阵Ω，并设计“大类资产→子类资产”两层分层BL配置框架。在1991-04至2018-10的全球17个股债商指数（9股指+美国总债券指数+7个CRB商品现货）月频样本上，1000点蒙特卡洛敏感性分析显示传统MVO对历史窗口T_cov高度敏感而BL主要受风险厌恶系数λ驱动（对τ、T_cov、T_period、I相对稳健）。2005-07至2018-10回测（月频调仓、未计费率）中，进取型（λ=0.5）、均衡型（λ=1.0）、保守型（λ=1.5）BL策略年化收益分别达17.47%、15.58%、14.05%，夏普比率1.03、1.23、1.35，最大回撤-27.18%、-15.49%、-10.72%，全面超越基准MVO（12.29%、0.48、-64.59%）；从2007-04牛市顶峰起步保守型仍录得夏普1.03（回撤-10.72%）；滚动24个月136个窗口中均衡型BL平均年化收益16.52%、夏普1.220（仅1窗口负收益），显著优于等权基准（5.42%、0.766、36窗口负收益）。
---

# 周期轮动下的 BL 资产配置策略——基于大类资产价格的周期运动变化规律

## 1. 元数据与原件溯源

- **报告标题**：周期轮动下的 BL 资产配置策略——基于大类资产价格的周期运动变化规律
- **系列归属**：华泰金工周期系列研究（第 13 篇）
- **作者**：林晓明（S0570516010001）、黄晓彬（S0570516070001）、张泽、韩晳
- **机构**：华泰证券研究所（金工研究/深度研究）
- **报告日期**：`2018-11-18`（外部报告编号：`3530041`，对应归档记录 `rpt_3530041`）
- **原始 PDF**：`track_b/huatai-finengi-report/【华泰金工】周期系列13：周期轮动下的BL资产配置策略20181118.pdf`（共 34 页）
- **来源仓库**：`https://github.com/industry-report/huatai-finengi-report`
- **核验方式**：全文 `pdftotext -layout` 提取 + 第 12 页分层 BL 观点/误差矩阵公式 `page_image` 视觉核验；核对图表 1–50 与附录一（贝叶斯 BL 推导）、附录二（周期同比增加值与 Hit Rate 表）。
- **前置关联报告**：《金融经济系统周期的确定》《周期三因子定价与资产配置模型》（2017-08）《周期理论与机器学习资产收益预测》（2018-05）。

## 2. 完整配置/轮动策略架构与精确数学公式

### 2.1 资产池与回测口径（图表 8、p.14、p.22）

- **资产池（17 个月频指数，`1991-04` 至 `2018-10`）**：
  - **股票（9）**：上证综指（`000001.SH`）、深证成指（`399001.SZ`）、纳斯达克（`IXIC.GI`）、标普 500（`SPX.GI`）、富时 100（`FTSE.GI`）、法国 CAC40（`FCHI.GI`）、德国 DAX（`GDAXI.GI`）、日经 225（`N225.GI`）、恒生指数（`HSI.HI`）。
  - **债券（1）**：美国综合债券总回报指数（U.S. aggregate total return value）。注：图表 8 中债券仅 1 个标的，因此第三、四步子类 BL 实际退化为股、商内部再分配。
  - **大宗商品（7）**：CRB 食品现货（`CRBFD.RB`）、食用油现货（`CRBFO.RB`）、家禽现货（`CRBLS.RB`）、金属现货（`CRBMS.RB`）、工业现货（`CRBRI.RB`）、综合现货（`CRBSA.RB`）、纺织现货（`CRBTS.RB`）。
- **调仓频率与执行假设**：每月末基于历史数据生成预测观点并优化求解权重，**月频调仓**；**未计交易费用、滑点与流动性限制**（原文 p.14、p.22 明确说明）；夏普比率无风险利率 $r_f = 0$（p.15）。
- **仓位与约束**：满仓约束 $\sum_{i=1}^N \omega_i = 1$；原文均值方差与 BL 目标函数未显式写出非负约束 $\omega_i \ge 0$，但图表 29–32、35–37 的持仓比例图全部位于 `[0%, 100%]` 区间，实际回测隐含纯多头限制。未设显式止损规则，风险控制依赖风险厌恶系数 $\lambda$ 与周期下行信号减仓。

### 2.2 Black-Litterman（BL）贝叶斯合成公式（p.7–10、附录一）

1. **先验市场均衡收益分布**：假设 $\boldsymbol{\mu} \sim \mathcal{N}(\boldsymbol{\Pi}, \tau \boldsymbol{\Sigma})$，由 CAPM 逆优化得：
   $$\boldsymbol{\Pi} = \delta \boldsymbol{\Sigma} \boldsymbol{\omega}_{\text{eq}}$$
   因跨资产市值权重难以统一确定，实证取 $\boldsymbol{\omega}_{\text{eq}}$ 为**等权向量**，滚动窗口 $T_{\text{cov}}$ 月估计样本协方差 $\boldsymbol{\Sigma}$，固定市场均衡风险厌恶系数 $\delta = 2$。
2. **周期观点条件分布**：$\mathbf{P}\boldsymbol{\mu} = \mathbf{Q} + \boldsymbol{\epsilon}_v,\ \boldsymbol{\epsilon}_v \sim \mathcal{N}(\mathbf{0}, \boldsymbol{\Omega})$。
3. **贝叶斯后验均值与协方差**（p.9、附录一 p.30）：
   $$\boldsymbol{\mu}_{\text{BL}} = \left[(\tau\boldsymbol{\Sigma})^{-1} + \mathbf{P}^T\boldsymbol{\Omega}^{-1}\mathbf{P}\right]^{-1}\left[(\tau\boldsymbol{\Sigma})^{-1}\boldsymbol{\Pi} + \mathbf{P}^T\boldsymbol{\Omega}^{-1}\mathbf{Q}\right]$$
   $$\boldsymbol{\Sigma}_{\text{BL}} = \boldsymbol{\Sigma} + \left[(\tau\boldsymbol{\Sigma})^{-1} + \mathbf{P}^T\boldsymbol{\Omega}^{-1}\mathbf{P}\right]^{-1}$$
4. **二次效用优化**：
   $$\max_{\boldsymbol{\omega}} \left(\boldsymbol{\omega}^T \boldsymbol{\mu}_{\text{BL}} - \frac{1}{2}\lambda \boldsymbol{\omega}^T \boldsymbol{\Sigma}_{\text{BL}} \boldsymbol{\omega}\right) \quad \text{s.t.}\quad \sum_{i=1}^N \omega_i = 1$$
   （对比基准 MVO 直接以历史均值 $\boldsymbol{\mu}$ 与历史协方差 $\boldsymbol{\Sigma}$ 代入同一效用函数。）

### 2.3 两层分层周期三因子观点生成（p.10–13，第 12 页已视觉核验）

- **步骤一（两级 SUMPLE 提取全球周期三因子）**：对股 $M$、债 $N$、商 $K$ 个资产的对数价格同比序列分别做 **42 个月（基钦）、100 个月（朱格拉）、200 个月（库兹涅茨）** 高斯滤波，得到 $3\times 3=9$ 组滤波序列；第一级分别在各大类内部做 SUMPLE 合成，第二级再跨股/债/商做 SUMPLE 合成，得统一三因子 $X_{42}, X_{100}, X_{200}$。以各大类 SUMPLE 合成同比序列 $Y_S, Y_B, Y_C$ 做多元回归：
  $$Y_S = \beta_0^S + \beta_1^S X_{42} + \beta_2^S X_{100} + \beta_3^S X_{200}$$
  $$Y_B = \beta_0^B + \beta_1^B X_{42} + \beta_2^B X_{100} + \beta_3^B X_{200}$$
  $$Y_C = \beta_0^C + \beta_1^C X_{42} + \beta_2^C X_{100} + \beta_3^C X_{200}$$
  *注：高斯滤波窗宽、边界处理及 SUMPLE 算法具体迭代细节未在本文复述，需追溯周期系列报告 6/7/9。*
- **步骤二（大类层面观点矩阵与误差矩阵）**：采用绝对观点 $\mathbf{P} = \mathbf{I}_3$，观点收益向量为同比序列增加值 $\mathbf{Q} = [\Delta Y_S, \Delta Y_B, \Delta Y_C]^T$，定义领先/滞后指标 $I \in \{-8, \dots, 8\}$（原文误写为“正整数”，实际为整数）：
  - 领先 $N$ 期（$I=+N$）：未来 $N$ 期外推同比值 − 未来 $(N-1)$ 期外推同比值；
  - 当期（$I=0$）：当期拟合同比值 − 前一期拟合同比值；
  - 滞后 $N$ 期（$I=-N$）：前 $N$ 期拟合同比值 − 前 $(N+1)$ 期拟合同比值。
  依据《周期理论与机器学习资产收益预测》（2018-05，附录二图表 50），实证统一取 **$I=-5$（滞后 5 期同比增加值）**。误差矩阵取各大类 SUMPLE 序列收益率方差构成的**对角矩阵** $\boldsymbol{\Omega} = \text{diag}(\sigma_s^2, \sigma_b^2, \sigma_c^2)$。
- **步骤三、四（子类层面二阶 BL 配置）**：分别对 $Y_S, Y_B, Y_C$ 做三周期高斯滤波得类内三因子 $(X_{42}^a, X_{100}^a, X_{200}^a),\ a\in\{S,B,C\}$，回归各子类资产同比序列得到 $\Delta Y_{S_i}, \Delta Y_{B_j}, \Delta Y_{C_k}$，同样构造 $\mathbf{P}_S = \mathbf{I}_M, \mathbf{Q}_S, \boldsymbol{\Omega}_S = \text{diag}(\sigma_{S_1}^2,\dots,\sigma_{S_M}^2)$ 求解类内权重，最后乘以大类权重得到最终配置权重。

### 2.4 最优参数配置（图表 26）

| 策略 | 风险厌恶 $\lambda$ | 协方差窗 $T_{\text{cov}}$（月） | $\tau$ | 周期窗 $T_{\text{period}}$（月） | 领先滞后 $I$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| 基准均值方差 MVO | `0.5` | `5` | — | — | — |
| 保守型 BL | `1.5` | `30` | `0.1` | `160` | `-5` |
| 均衡型 BL | `1` | `30` | `0.1` | `160` | `-5` |
| 进取型 BL | `0.5` | `30` | `0.1` | `160` | `-5` |

## 3. 实证指标与图表核验

### 3.1 蒙特卡洛参数敏感性（1000 随机样本，图表 9–25）

- **MVO 敏感性**：参数空间 $\lambda\in[0.05,5], T_{\text{cov}}\in[5,70]$。对 $\lambda$ **弱敏感**，对 $T_{\text{cov}}$ **强敏感**（$T_{\text{cov}}<20$ 月表现更好，$20\sim 45$ 月先升后降，$>45$ 月走弱），反映历史均值依赖短期动量。
- **BL 敏感性**：$\lambda\in[0.05,5], \tau\in[0.01,0.1], T_{\text{cov}}\in[5,70], T_{\text{period}}\in[80,160], I\in[-8,8]$。仅对 $\lambda$ **强敏感**（$\lambda<0.5$ 追求高收益高波动，$\lambda\approx 1.5$ 夏普高且稳，$\lambda\approx 5$ 高度集中于债券），对 $\tau, T_{\text{cov}}, T_{\text{period}}, I$ 均**弱敏感**；$I>0$（未来外推）随领先期数增加表现变差，当期及滞后 1–5 期较稳定。

### 3.2 全样本回测（`2005-07` 至 `2018-10`，图表 28，未计费率）

| 策略 / 代表基准 | 累计收益率 | 年化收益率 | 年化波动率 | 最大回撤 | 夏普比率 ($r_f=0$) | Calmar 比率 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **进取型 BL（$\lambda=0.5$）** | `744.40%` | **`17.47%`** | `16.93%` | `-27.18%` | `1.03` | `0.64` |
| **均衡型 BL（$\lambda=1.0$）** | `581.12%` | `15.58%` | `12.63%` | `-15.49%` | `1.23` | `1.01` |
| **保守型 BL（$\lambda=1.5$）** | `470.68%` | `14.05%` | `10.39%` | **`-10.72%`** | **`1.35`** | **`1.31`** |
| 均值方差策略 MVO | `364.76%` | `12.29%` | `25.40%` | `-64.59%` | `0.48` | `0.19` |
| 纳斯达克（最佳股指） | `232.90%` | `9.50%` | `16.44%` | `-51.81%` | `0.58` | `0.18` |
| 上证综指 | `140.32%` | `6.84%` | `28.88%` | `-70.97%` | `0.24` | `0.10` |
| 美国债券总指数 | `63.11%` | `3.76%` | `3.14%` | `-3.83%` | `1.20` | `0.98` |
| CRB 金属现货（最佳商品） | `128.52%` | `6.44%` | `20.52%` | `-61.45%` | `0.31` | `0.10` |

*注：报告图表 28 与图表 34 中 Calmar 取绝对值口径（年化收益/|最大回撤|），且上证综指在牛市顶峰负收益 `-3.33%` 处标注 `0.05`（未带负号）。*

### 3.3 极端压力与任意起点稳健性（图表 34、图表 47）

- **牛市顶峰起测（`2007-04` 至 `2018-10`，图表 34）**：保守型 BL 在 2007-12 至 2008-09 全仓债券规避全球股灾，录得年化 `8.78%`、波动 `8.51%`、回撤 `-10.72%`、夏普 **`1.03`**、Calmar `0.82`；均衡型 `8.35% / 9.78% / -15.49% / 0.85`；进取型 `7.47% / 12.89% / -27.18% / 0.58`（同期上证综指 `-3.33% / -70.97%`）。
- **滚动 24 个月任意起点测试（136 窗口，均衡型 BL vs 等权，图表 47）**：
  - 年化收益：均值 `16.52%` vs `5.42%`（中位数 `6.44%` vs `3.98%`，仅 `1/136` = `0.74%` 窗口为负 vs 等权 `36/136` = `26.47%` 负收益）；
  - 夏普比率：均值 **`1.220`** vs `0.766`（中位数 `0.854` vs `0.450`）；
  - Calmar：均值 `6.022` vs `1.898`（中位数 `0.876` vs `0.354`）。

### 3.4 关键实现风险与核验注记

1. **单位量纲不匹配**：$\mathbf{Q}$ 使用对数同比序列的拟合差值 $\Delta Y$（而非预期月收益率），原文指出整体缩放 $\mathbf{Q}$ 影响不大、相对强弱更关键，但在实盘融合多类观点时需做量纲对齐或波动率标准化。
2. **高斯滤波未来函数审查**：若回测滚动窗口 $T_{\text{period}}=160$ 月内重新估计滤波与 SUMPLE 相位，虽避免全样本前视，但 200 个月周期在 160 月窗口内不足 1 个完整周期；复现时务必逐月滚动拟合且严禁使用双边零相位滤波全样本输出。
3. **未计费率与现货不可直接交易**：CRB 现货指数不可直接交易，若替换为商品期货需计入展期收益与保证金成本；同时本文未报告换手率。
4. **周期长度非平稳风险**：42/100/200 月为近百年平均估计，单轮周期受政策与外生冲击可能显著拉长或缩短。

## 4. 跨资产与商品/股指/国债期货迁移评估

- **A 股低频/中频 (`Ashare_LFT`) — 可直接用于月频大类/风格/ETF 轮动**：用沪深 300、中证 500、恒生、国债 ETF、黄金/商品 ETF 构成国内可交易资产池，以滚动同比周期三因子作 BL 观点，可替代传统主观拍仓位的权益—债券—黄金配置引擎。不适用于个股日频选股。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频/月频 CTA 宏观配置**：**股指期货（IF/IH/IC/IM）、国债期货（T/TF/TL/TS）、商品主力指数（南华能化/金属/农产品/黑色）**均具备长历史月频连续价格序列，可直接搭建两层分层周期 BL 组合（仅需日/月 OHLCV 价格，无 L2/L3 依赖）。需特别注意商品主力切换复权与展期贴水处理，以及将 `ΔY` 转化为可比波动率单位的预期收益输入。
  - **500ms 五档快照近似替代 L3**：**不适用**（本策略为月频宏观周期配置，不依赖盘口深度或逐笔委托）。
  - **依赖逐笔委托无法直接复现**：**无**（零微观结构依赖）。
- **高频做市 / 执行 (`hft_maker`) — 不适用**：仅可作为低频宏观 Regime 先验调节做市组合的隔夜库存偏向或日间风险预算上限，不能直接驱动秒级挂撤单。
- **可直接落地的候选信号/模块表达式**：
  - `bl_post_mu = inv(inv(tau*Sigma) + P.T@inv(Omega)@P) @ (inv(tau*Sigma)@Pi + P.T@inv(Omega)@Q)`
  - `cyc_view_lag5 = Y_hat_t_minus_5 - Y_hat_t_minus_6`（其中 `Y_hat` 为严格因果滚动窗口拟合的 `[42M, 100M, 200M]` 周期三因子回归值）
  - `Omega_diag = diag(rolling_var(r_assets, window=T_cov))`

## 5. 衍生策略/信号/模块卡片清单

对应 staging JSONL（`raw_sources/github/staging/wave_g9_b.jsonl`）共收录 **4** 张结构化卡片：

1. `KB_pdf_htsc_cyc13_bl_alloc_01_CYC3_SUMPLE_YOY_VIEW`：周期三因子回归与滞后 5 期同比增量观点生成（`macro_cross_asset` / `growth_inflation_credit`）
2. `KB_pdf_htsc_cyc13_bl_alloc_02_BL_BAYES_POSTERIOR`：周期观点 Black-Litterman 贝叶斯后验收益与协方差合成（`ml_composite_meta` / `multi_factor_combiner`）
3. `KB_pdf_htsc_cyc13_bl_alloc_03_HIER_BL_TWO_STAGE`：大类—子类两层分层周期 BL 资产配置框架（`macro_cross_asset` / `growth_inflation_credit`）
4. `KB_pdf_htsc_cyc13_bl_alloc_04_BL_VOL_OMEGA`：基于资产收益方差的 BL 对角观点误差矩阵 $\Omega$（`volatility_higher_moments` / `realized_vol_idiosyncratic`）
