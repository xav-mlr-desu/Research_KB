---
schema_version: '2.0'
doc_id: paper_tadi_2021_coint_pairs
title: Evaluation of Dynamic Cointegration-Based Pairs Trading Strategy in the Cryptocurrency Market
source_type: academic_paper
institution: CY_Cergy_Paris_University
institution_type: academic
source_channel: arXiv q-fin.TR
series: arXiv Preprint
authors:
- Masood Tadi
- Irina Kortchemski
report_date: '2021-09-22'
year: '2021'
publish_date: '2021-09-22'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: crypto_global
primary_assets:
- fx_crypto
applicable_assets:
- fx_crypto
- futures_commodity
- futures_index
- equity
- etf_lof
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: derivatives_arb
strategy_tracks:
- cs_multifactor
- hft_market_making_lob
economic_l1:
- reversal_mean_reversion
economic_l2:
- short_term_reversal
input_freq: intraday_1m
holding_horizon: intraday
data_tiers:
- price_intraday_1m
- l2_orderbook_snapshot
reproducibility: ready_formula
methodology:
- statistical_econometric
- time_series_signal
- closed_form_formula
kb_status: tier1_verified
external_report_ids: []
source_url: https://arxiv.org/abs/2109.10662
digest_rel_path: digests/2021/CY_Cergy_Paris_University/2021-09-22_tadi_dynamic_cointegration_pairs_crypto.md
abstract: 论文在 BitMEX 交易所 9 个永续/期货合约（2018-09-27 至 2019-10-02）的 1 分钟行情与盘口最优买卖价上，系统评估动态协整配对与篮子统计套利策略。方法结合线性 Engle-Granger/ADF、非线性 ESTAR-KSS 与多资产 Johansen 协整检验，并使用 Ornstein-Uhlenbeck (OU) 半衰期自适应映射 Z-score 回望窗口，同时计入最优买一/卖一盘口成交可行性验证、至少 1 期信号延迟及 BitMEX 挂单返佣（-0.025%）。实证显示 39 个交易周内 Scenario 2（Johansen 篮子）年化夏普比率达 7.94（总收益 1.44 XBT，其中返佣贡献 0.81 XBT），高于 Scenario 1 单配对的 6.96（ADF）与 6.57（KSS）。
---

# 加密货币市场动态协整配对与篮子交易策略实证评估

## 1. 元数据与来源说明

| 字段 | 核验内容 |
| :--- | :--- |
| 论文标题 | Evaluation of Dynamic Cointegration-Based Pairs Trading Strategy in the Cryptocurrency Market |
| 作者 | Masood Tadi, Irina Kortchemski |
| 机构 | CY Tech, CY Cergy Paris University, Cergy, France |
| 标识符 | `arXiv:2109.10662v1 [q-fin.TR]` |
| 发表日期 | 2021-09-22（PDF 第 1 页侧栏日期） |
| 数据范围 | BitMEX API 1 分钟交易收盘价、成交量及最优买卖价（2018-09-27 至 2019-10-02；3 个月滚动形成期 + 1 周交易期，共 39 个交易周，2018-12-26 起） |
| 交易标的 | 9 个合约（均以 XBT 计价损益）：`XBT/USD`（反向永续）、`ETH/USD`（Quanto 永续）、`ETH/XBT`、`EOS/XBT`、`LTC/XBT`、`XRP/XBT`、`BCH/XBT`、`TRX/XBT`、`ADA/XBT`（交割季月 `Z18/H19/M19/U19`） |
| 原文链接 | `https://arxiv.org/abs/2109.10662` |
| 本地源文件 | `raw_sources/github/track_a/CTA-Quant-Papers/73_Cointegration_Pairs_Trading_Crypto_Tadi2021.pdf`（共 28 页） |
| 核验方式 | 全文 `pdftotext` 提取 + 第 1、19、20、21、25 页图像复核图表、Table VI 数值与返佣占比 |

## 2. 核心逻辑、精确公式与实现口径

### 2.1 三类协整检验框架（Section 5.1）

1. **Engle-Granger / ADF 线性检验**：对配对回归残差价差 $S_t = P_t^1 - \beta P_t^2 - \alpha$ 执行无截距、无趋势 ADF 检验（滞后阶 $p$）：
   $$S_t = \beta S_{t-1} + \sum_{i=1}^{p-1} \gamma_i \Delta S_{t-i} + \epsilon_t, \quad H_0: \beta = 1 \text{ vs } H_a: \beta < 1$$
   置信水平取 $\alpha = 1\%$（拒绝单位根即接受协整）。

2. **KSS 非线性 ESTAR 平滑转换单位根检验**（Kapetanios, Shin & Snell, 2003）：
   假设价差服从单阶指数平滑转换自回归过程（ESTAR(1)，中心阈值 $c=0$）：
   $$\Delta S_t = \gamma_1 \left(1 - e^{-\theta S_{t-1}^2}\right) S_{t-1} + \epsilon_t, \quad \theta > 0,\; -2 < \gamma_1 < 0$$
   在 $\theta = 0$ 处做一阶泰勒展开得到辅助回归：
   $$\Delta S_t = \delta S_{t-1}^3 + \epsilon_t^*, \quad \delta = \gamma_1 \theta, \quad H_0: \delta = 0 \text{ vs } H_1: \delta < 0$$
   置信水平同样取 $1\%$。

3. **Johansen 多资产协整检验**（Johansen, 1991）：
   将 $n$ 个合约构建为无趋势向量误差修正模型 VECM($p$)：
   $$\Delta \mathbf{S}_t = \boldsymbol{\Pi}_0 + \boldsymbol{\Pi}\mathbf{S}_{t-1} - \sum_{i=1}^{p-1} \boldsymbol{\Gamma}_i \Delta \mathbf{S}_{t-i} + \boldsymbol{\varepsilon}_t, \quad \boldsymbol{\Pi} = \sum_{i=1}^p \boldsymbol{\Pi}_i - \mathbf{I}$$
   逐阶检验特征矩阵秩 $r = \operatorname{rank}(\boldsymbol{\Pi}) = 0, 1, \dots, p-1$，提取对应最小半衰期的平稳线性组合权重向量 $\mathbf{w}$。

### 2.2 Ornstein-Uhlenbeck (OU) 半衰期与自适应回望窗口（Section 5.2 & 6）

对平稳价差 $S_t$ 拟合连续时间 OU 过程：
$$dS_t = \theta(\mu - S_t)\,dt + \sigma\,dW_t$$
期望与半衰期解析解为：
$$\mathbb{E}[S_t \mid s_0] = s_0 e^{-\theta t} + \mu(1 - e^{-\theta t}), \qquad t_{1/2} = \frac{\ln 2}{\theta}$$
离散有限差分回归校准 $\theta$：
$$S_t - S_{t-1} = \underbrace{\theta \mu \Delta t}_{a} \underbrace{- \theta \Delta t}_{b} S_{t-1} + \sigma \sqrt{\Delta t}\,W_{t-1} \implies \hat{\theta} = -\frac{b}{\Delta t}$$
随后作者通过将 OU 半衰期等同于 EMA 半衰期 $t_{1/2} = \frac{\ln 0.5}{\ln(1-\lambda)} \approx \frac{\ln 2}{\lambda}$ 推导平滑系数 $\lambda_{\text{EMA}} = \hat{\theta}$（按 $\Delta t = 1$ 分钟步长），再利用质心等价关系映射至 Z-score 滚动 SMA 窗口长度：
$$\lambda_{\text{EMA}} = \frac{2}{N_{\text{SMA}} + 1} \implies N_{\text{SMA}} = \frac{2}{\lambda_{\text{EMA}}} - 1$$
标准化价差 Z-score 为：
$$Z_t^{\text{score}} = \frac{S_t - \bar{S}_t}{\hat{\sigma}(S_t)}, \quad \text{滚动窗口 } N = N_{\text{SMA}}$$

### 2.3 交易信号、整数仓位与微观结构成交假设（Section 6）

- **均值回归开平仓阈值（交叉触发，非水平触发）**：
  - 开多价差：$Z_{t-2}^{\text{score}} < -2$ 且 $Z_{t-1}^{\text{score}} > -2$（自下向上穿回 $-2\sigma$，右侧入场）$\Rightarrow$ 时刻 $t$ 入场做多；
  - 平多价差：$Z_{t-2}^{\text{score}} > -1$ 且 $Z_{t-1}^{\text{score}} < -1$ $\Rightarrow$ 时刻 $t$ 平多；
  - 开空价差：$Z_{t-2}^{\text{score}} > +2$ 且 $Z_{t-1}^{\text{score}} < +2$（自上向下穿回 $+2\sigma$）$\Rightarrow$ 时刻 $t$ 入场做空；
  - 平空价差：$Z_{t-2}^{\text{score}} < +1$ 且 $Z_{t-1}^{\text{score}} > +1$ $\Rightarrow$ 时刻 $t$ 平空。
- **整数合约化**：单配对若 $|\beta| < 1$ 则除以 $|\beta|$ 后四舍五入得整数权重 $S_t^{\text{modified}} = w_1 P_t^1 + w_2 P_t^2 + c$；篮子策略取整数权重 $\min_i |w_i| = 1$。
- **三类实验场景**：
  - **Scenario 1（动态单配对）**：每周从通过 1% 显著性检验（ADF 或 KSS）的配对中选择**半衰期最短**的一对交易 1 周（Table IV）。
  - **Scenario 2（动态 9 合约篮子）**：每周剔除高相关的 XBT 交割合约仅保留 `XBT/USD` 永续，在 Johansen 候选组合中按（1）系数 p-value $< 10\%$、（2）单位组合初始名义价值 $< 1$ XBT（实操放宽至 $< 3$ XBT）、（3）半衰期最短，选出最优整数权重篮子（Table V）。
  - **Scenario 3（静态全配对诊断）**：跳过选对步骤，用固定 1 天回望窗口对全部 28 个两两组合全周期交易 39 周（Table VI）。
- **费用与成交仿真**：BitMEX Maker 挂单返佣 **$-0.0250\%$**、Taker 市价费率 **$0.0750\%$**、永续资金费率 $\pm 0.0100\% / 8\text{h}$。订单仅在信号生成后至少 1 个周期、且目标报价档位上市场实际成交量/挂单量可覆盖时才记为成交（避免乐观立即成交假设）。

### 2.4 核验实证绩效（Figures 5–7，Tables IV–VI）

| 策略场景 | 初始资金尺度 | 累计/总收益 | 返佣贡献占比 | 标准差 | 年化夏普 ($r_f=0$) | 最大回撤 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Scenario 1 — ADF 动态单配对 | ~1 XBT/周 | 约 1.56 XBT（图 5：不含返佣 ~1.01 + 返佣 ~0.55）；正文称月均 17.3% | **35%** | 30.0% | **6.96** | ~0.15 XBT |
| Scenario 1 — KSS 动态单配对 | ~1 XBT/周 | 约 1.20 XBT（图 5：不含返佣 ~0.87 + 返佣 ~0.33）；正文称月均 13.9% | **26%** | 25.8% | **6.57** | ~0.15 XBT |
| Scenario 2 — Johansen 动态篮子 | ~1 XBT/周 | **1.44 XBT**（正文笔误写作 `XB`；其中返佣 **0.81 XBT**） | **56.25%** | 24.7% | **7.94** | 未单列精确值（与 ~0.15 XBT 同段） |

- **Scenario 3（Table VI，28 对静态组合，1 XBT 初始资金，对比 50/50 买入持有）**：
  - 盈利日占比 **63.01% – 81.69%**；全部 28 对的 Buy-and-Hold 收益均为负（`-25.35%` 至 `-64.64%`）。
  - 表现最差：`ETH(P)-ETH(F)`（P&L `0.10 XBT`，年化收益 `10.17%`，最大回撤 `-40.41%`，夏普 **0.29**，交易 3262 笔/市价 369 笔）。
  - 表现最优：`TRX-ADA`（P&L `3.63 XBT`，年化收益 `362.18%`，波动 `17.77%`，最大回撤 `-24.12%`，RoMaD `15.06`，夏普 **20.38**，交易 3122 笔/市价 479 笔）；其次 `LTC-ADA`（夏普 `12.43`）、`XRP-ADA`（夏普 `11.06`）、`BCH-ADA`（夏普 `10.21`）。
  - Scenario 1/2 风险调整收益超越了 Scenario 3 中超过 70% 的单配对。

### 2.5 关键审阅警示（Caveats）

1. **返佣高度主导利润**：Scenario 2 中挂单返佣（`0.81 XBT`）占总已实现收益（`1.44 XBT`）高达 **56.25%**；ADF/KSS 单配对返佣也占 **35%/26%**。在没有负 Maker 费率（如 A 股印花税或国内商品期货手续费）的市场中，净利会大幅缩水甚至转负。
2. **收益与夏普口径偏差风险**：样本仅覆盖 2018-12 至 2019-09（39 周）熊震荡期，且作者未披露夏普比率具体年化因子；另核对 Figure 6 柱状图，`Scenario 1 ADF` 的 9 根月度柱直观均值约 ~10%，与正文“月均 17.3%”存在明显差异（可能为不同资本基数/分母口径），使用时需谨慎。
3. **未完整模拟挂单排队与逆向选择**：尽管检查了“报价档位存在可成交量”，但限价单在高频配对中仍面临队列优先级（Queue Position）和单腿成交风险（Legging Risk），且 `XBT/USD` 与 `ETH/USD` 的资金费率与交割基差收敛未逐笔拆解。
4. **非线性检验并未提升收益**：KSS 检验夏普（6.57）反而低于简单线性 ADF（6.96），作者明确指出协整是必要非充分条件，流动性才是盈利关键。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)

- **不可直接照搬的原因**：A 股无做空机制（融券券源稀缺且年化成本 6%–10%）、印花税单边千分之 0.5–1 且无 Maker 返佣、T+1 制度无法执行分钟级往返统计套利。
- **可迁移思想**：可将 **OU 半衰期 $\to$ 自适应窗口 $N_{\text{SMA}} = 2/\hat{\theta} - 1$** 迁移至低频同行业双股/ETF 相对价值轮动（以持有多头强弱切换替代融券做空），或用于行业间估值/动量差值的均值回归择时窗口自适应。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)

- **可直接用于分钟/日频 CTA**：
  - **最契合赛道**！国内商品期货同产业链跨品种（如螺纹/热卷 RB-HC、焦炭/焦煤 J-JM、豆油/棕榈油 Y-P、豆粕/菜粕 M-RM）与股指跨品种（IF/IH/IC/IM）均支持双向开仓、无印花税、日内 T+0。
  - 可直接复现 Scenario 1（ADF + OU 半衰期选对 + 右侧穿回 $\pm 2\sigma$ 入场、$\pm 1\sigma$ 止盈）及 Scenario 2（Johansen 多品种协整篮子），并将“每周重估”改为根据手续费/滑点调整后的半衰期周期（如 5–30 分钟或日频），务必用**真实双边手续费 + 1–2 tick 滑点**重测，剔除对返佣的依赖。
- **可用 500ms 五档快照近似替代 L3**：在执行端检查双腿盘口买一/卖一量能覆盖与价差成本，完全可用国内期货 500ms 五档快照实现，无需 L3 逐笔数据。
- **依赖逐笔委托无法直接复现**：信号与基础执行均不依赖 L3；仅在追求极端 Maker 排队优先级仿真时才需逐笔委托。

### 3.3 高频做市/执行 (`hft_maker`)

- **状态变量与控制映射**：
  - 将实时价差 Z-score $Z_t$ 映射为跨品种/期现联合做市的 **公允价偏差（Alpha Skew）**，同时用 OU 均值回归速度 $\hat{\theta}$ 控制回归预期衰减。
  - **延迟与库存控制**：本文揭示“返佣占总利润 26%–56%”说明纯高频协整套利实质上与**被动双腿做市**高度重合；实盘必须管控单腿先成交后的 **Legging Risk**（如先被动挂流动性较差腿，成交后立即以 IOC/限价对冲高流动性腿），并在跳跃（Jump）发生后强制暂停开仓并重算 $\hat{\beta}, \hat{\theta}$。

### 3.4 可直接落地的候选因子/信号表达式清单

1. **OU 均值回归速度与半衰期**：
   `b = OLS_slope(delta_S_t ~ 1 + S_{t-1}); theta_hat = -b / dt; half_life = ln(2) / theta_hat`
2. **自适应 EMA/SMA 回望窗口**：
   `N_sma = clip(round(2.0 / theta_hat - 1.0), N_min, N_max)`（注：需限定 $\hat{\theta} \in (0, 2)$ 且以 $\Delta t = 1$ bar 归一化）
3. **右侧穿回式配对入场信号（交叉确认）**：
   `entry_long = (z_score[t-2] < -2.0) & (z_score[t-1] > -2.0); exit_long = (z_score[t-2] > -1.0) & (z_score[t-1] < -1.0)`（空头对称）
4. **KSS 非线性协整检验统计量**：
   `delta_hat, t_kss = OLS(delta_S_t ~ S_{t-1}**3)`（无截距项，检验 $H_0: \delta = 0$ vs $H_1: \delta < 0$）
