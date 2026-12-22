---
schema_version: '2.0'
doc_id: arxiv_2501_16697
title: An Analysis of the Interdependence Between Peanut and Other Agricultural Commodities in China's Futures Market（中国花生期货与油脂油料品种联动性及神经网络预测研究）
source_type: academic_paper
institution: Peking_University
institution_type: academic
source_channel: arXiv:2501.16697v2 [q-fin.CP]
series: arXiv Preprint
authors:
- Suke Li
report_date: '2025-02-25'
year: '2025'
publish_date: '2025-02-25'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- futures_commodity
applicable_assets:
- futures_commodity
migration_matrix:
  cn_equity: not_applicable
  futures_commodity: native
  futures_index: not_applicable
  futures_treasury: not_applicable
  etf_lof: not_applicable
  convertible_bond: not_applicable
  options: adapt_needed
research_domain: derivatives_arb
strategy_tracks:
- cta_fundamental_inventory
- cta_trend_momentum
- dl_rl_gp_mining
economic_l1:
- network_graph_alt
- volatility_higher_moments
- ml_composite_meta
economic_l2:
- supply_chain_industry_graph
- realized_vol_idiosyncratic
- dl_sequence_embedding
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- statistical_econometric
- deep_learning
- time_series_signal
kb_status: tier1_verified
external_report_ids: []
source_url: https://arxiv.org/abs/2501.16697
digest_rel_path: digests/2025/Peking_University/2025-02-25_li_china_peanut_futures_interdependence.md
abstract: 论文研究郑州商品交易所（ZCE）花生期货（2021-02-01 上市）与中国油脂油料四品种主力合约（豆粕、棕榈油、豆油、菜籽油，2021-01 至 2025-01，N=965 交易日）的静态与动态联动结构，并对比 MLP/CNN/LSTM 价格预测。实证发现：(1) 花生与其他四品种无长期协整关系（不可做简单长期价差回归配对），价格水平回归 R²=0.575 但 Durbin-Watson=0.050 提示强伪回归特征；(2) 对数收益率 OLS 回归 R²=0.103，仅豆油（β=0.1823, p<0.001）与菜籽油（β=0.0774, p=0.040）显著；(3) VAR(1) 中滞后棕榈油对花生微弱正向显著（β=0.060, p=0.046），且滞后豆油显著引导棕榈油（β=0.237, p=0.004）；(4) DCC-EGARCH(1,1) 显示花生与豆油动态条件相关性最高（均值 0.306），次为菜籽油（0.270）、棕榈油（0.228）、豆粕（0.166）；(5) 含花生自身历史的 5 特征 10 步 LSTM 预测 1–5 步价格 MSE 最低（23,777.70–35,128.76，MAE 122.35–156.02 元/吨），但论文未报告任何交易策略收益、夏普比或随机游走基线对比。
---

# An Analysis of the Interdependence Between Peanut and Other Agricultural Commodities in China's Futures Market（中国花生期货与油脂油料品种联动性及神经网络预测研究）

## 1. 元数据与来源说明

- **原始标题**：*An Analysis of the Interdependence Between Peanut and Other Agricultural Commodities in China's Futures Market*
- **作者与机构**：Suke Li（北京大学软件与微电子学院，School of Software and Microelectronics, Peking University）。
- **发表/修订日期**：`2025-02-25`（`arXiv:2501.16697v2 [q-fin.CP]`）。
- **来源链接**：[arXiv:2501.16697](https://arxiv.org/abs/2501.16697) / 原始 PDF：`raw_sources/github/track_a/CTA-Quant-Papers/19_Peanut_Agricultural_China_Futures_Li2025.pdf`（15 页）。
- **核验口径**：`pdftotext -layout` 全文 15 页提取，完整核对 Tables 1–7 统计检验、OLS、VAR(1)、DCC-EGARCH(1,1) 公式与神经网络多步预测指标。

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 样本与分布特征（Section 3.1 & Table 1）

- **标的与样本期**：中国商品期货 5 个油脂油料主力连续合约——**花生（PK，ZCE，5 吨/手，2 元/吨跳点，±4% 涨跌停）**、豆粕（M）、棕榈油（P）、豆油（Y）、菜籽油（OI），时间跨度 `2021-01` 至 `2025-01`（价格样本 $N=965$，对数收益率样本 $N=964$）。
- **对数收益统计（Table 1）**：五品种 ADF 检验 $p=0.0$（均弱平稳），Jarque-Bera 正态性检验均拒绝正态分布：
  - 花生：均值 `-0.000285`、方差 `0.000138`（日波约 `1.17%`，五品种最低）、偏度 `+1.4207`、峰度 `15.3358`（低流动性导致厚尾极端异常值明显）；
  - 豆粕：方差 `0.000249`、偏度 `-2.6415`、峰度 `25.3974`；棕榈油：方差 `0.000413`（最高）；豆油 `0.000238`；菜籽油 `0.000224`。

### 2.2 静态回归、VAR(1) 引导关系与 DCC-EGARCH(1,1)（Sections 3.2–3.3）

1. **无协整与 OLS 对比（Tables 2–3）**：
   - 协整检验显示花生与其余四品种**不存在显著长期协整关系**；
   - **价格水平回归（Table 2，$N=965$）**：$R^2=0.575$（豆粕 `+0.938`、豆油 `+0.746`、棕榈油 `-0.533`、菜油 `-0.188`，均 $p<0.001$），但 **Durbin-Watson = `0.050`**，呈现严重残差一阶正自相关（典型非平稳序列伪回归警示，系数不可直接用于静态对冲比）；
   - **对数收益率回归（Table 3，$N=964$）**：$R^2 = 0.103$（Adj. $R^2=0.100$，$F=27.63, p<0.001$，$DW=2.056$，但残差 $JB=13,330.98$ 极度非正态）：
     - **豆油** $\beta = 0.1823$（$t=4.12, p<0.001$，最核心同步驱动）；
     - **菜籽油** $\beta = 0.0774$（$t=2.06, p=0.040$）；
     - 豆粕（$\beta=0.0448, p=0.066$）与棕榈油（$\beta=-0.0186, p=0.516$）在 5% 水平不显著。
2. **VAR(1) 领先滞后矩阵（Section 3.3）**：
   $$y_t = b + B_1 y_{t-1} + \varepsilon_t$$
   - 花生方程：滞后 1 日**棕榈油**呈微弱正向显著（$\beta = +0.060, p = 0.046$），滞后豆油边际负向（$\beta = -0.080, p = 0.090$），脉冲响应整体微弱；
   - **重要衍生发现（油脂内部领先滞后）**：滞后 1 日**豆油**强 Granger 引导**棕榈油**（$\beta = +0.237, p = 0.004$）；菜籽油存在显著 1 阶自回归动量（$\beta = +0.110, p = 0.029$）。
3. **DCC-EGARCH(1,1) 动态相关性与波动率溢出**：
   - 因标准 GARCH 对豆粕波动率拟合不显著，统一采用 EGARCH(1,1)：
     $$\ln(\sigma_{i,t}^2) = \omega_i + \alpha_i \left(\frac{|\epsilon_{i,t-1}|}{\sigma_{i,t-1}} - \sqrt{\frac{2}{\pi}}\right) + \gamma_i \frac{\epsilon_{i,t-1}}{\sigma_{i,t-1}} + \beta_i \ln(\sigma_{i,t-1}^2)$$
   - 动态相关更新：$Q_t = (1-\alpha-\beta)\bar{Q} + \alpha z_{t-1}z_{t-1}^\top + \beta Q_{t-1}$，归一化 $R_t = \text{diag}(Q_t)^{-1/2} Q_t \text{diag}(Q_t)^{-1/2}$；
   - **花生与各品种平均动态条件相关性排名**：**豆油 `0.306`** $>$ **菜籽油 `0.270`** $>$ **棕榈油 `0.228`** $>$ **豆粕 `0.166`**。

### 2.3 MLP / CNN / LSTM 多步价格预测对比（Section 4 & Tables 4–7）

按 80% 训练 / 20% 测试划分，向前预测 1–5 交易日收盘价（元/吨，无交易策略回测，夏普/收益均`未报告`）：

| 实验配置（特征数 / 输入步长） | 最优模型 | Step 1 MSE / MAE | Step 2 MSE / MAE | Step 5 MSE / MAE | 关键观察 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| 4 特征（不含花生）/ 步长 10（Table 4） | MLP | 554,976.65 / 614.90 | 553,358.31 / 609.81 | 590,137.62 / 637.41 | 仅靠外生四油脂误差极大（>600 元/吨），CNN/LSTM 崩坏至 >1400 |
| **5 特征（含花生）/ 步长 10（Table 5）** | **LSTM** | **26,772.50 / 132.76** | **23,777.70 / 122.35** | **35,128.76 / 155.54** | 加入花生自身历史后误差骤降 80%+，LSTM 全面领先 MLP/CNN |
| 5 特征（含花生）/ 步长 5（Table 6） | LSTM（Step 2 CNN 优） | 36,098.45 / 155.59 | 49,423.64 / 174.59 (CNN) | 45,982.56 / 168.83 | 步长缩短至 5 整体劣于步长 10 |
| 5 特征（含花生）/ 步长 1（Table 7） | CNN (S1) / LSTM (S2–5) | 27,665.55 / 131.11 | 29,555.45 / 142.31 | 26,680.28 / 129.51 | **仅 1 步滞后即可逼近 10 步 LSTM！** |

- **方法论严格审计**：(1) 直接预测**非平稳价格水平**（约 8,000–11,000 元/吨），且 **未对比最朴素的 Random Walk 基线 $\hat{P}_{t+h}=P_t$**——日波 1.17% 对应单日约 100 元/吨波动，表 7 仅 1 步滞后 MAE 达 131 元/吨、与随机游走接近，说明 NN 价格预测未证明具备超额可交易 Alpha；(2) 未披露交易成本、主力换月复权方式及任何交易收益指标。

---

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：不适用（国内农产品期货产业链联动研究）。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - *可直接用于分钟/日频 CTA*：**三个高价值国内期货原生结论**：
    1. **避坑伪协整配对**：花生（PK）与豆油/菜油/棕榈油/豆粕**无长期协整**，不可盲目做均值回归统计套利，只适合做动态相关性风控（DCC-EGARCH 风险对冲权重，首选豆油 `0.306` 与菜油 `0.270`）；
    2. **油脂板块跨品种 Lead-Lag 信号**：VAR(1) 揭示的 **豆油→棕榈油（$\beta=+0.237, p=0.004$）** 与 **菜籽油 1 日自回归动量（$\beta=+0.110, p=0.029$）** 可在 `Futures` 油脂油料子板块独立做 OOS 扣费验证；
    3. **品种波动率建模选型**：豆粕等存在非对称冲击的农产品，**EGARCH(1,1)** 优于对称 GARCH(1,1)。
  - *可用 500ms 五档快照近似替代 L3*：无微观盘口依赖；注意花生期货成交量相对偏低、厚尾极端值多（峰度 `15.34`），实盘需限制单品种容量与流动性滑点。
  - *依赖逐笔委托无法直接复现*：无。
- **高频做市/执行（`hft_maker`）**：豆油–棕榈油–菜籽油–花生的 DCC-EGARCH 动态相关系数可用于油脂油料做市组合的跨品种库存对冲与风险限额计算。
- **可直接落地的候选因子/信号表达式清单**：
  1. `dcc_egarch_oilseed_corr`：花生与豆油/菜油/棕榈油/豆粕的时变 DCC-EGARCH(1,1) 动态相关性矩阵 $R_t$（用于跨品种对冲与组合协方差估计）；
  2. `soy_oil_lead_palm_oil_1d = ret_Y(t-1)`（预测棕榈油次日收益的跨品种领先滞后因子，原文 $\beta=0.237, p=0.004$）；
  3. `rapeseed_oil_ar1_mom = ret_OI(t-1)`（菜籽油短期 1 日自回归动量，原文 $\beta=0.110, p=0.029$）。
