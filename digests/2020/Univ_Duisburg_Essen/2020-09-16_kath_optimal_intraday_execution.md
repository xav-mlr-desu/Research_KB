---
schema_version: '2.0'
doc_id: arxiv_2009_07892
title: 'Optimal Order Execution in Intraday Markets: Minimizing Costs in Trade Trajectories'
source_type: academic_paper
institution: Univ_Duisburg_Essen
institution_type: academic
source_channel: arXiv q-fin.TR
series: Intraday Electricity Optimal Execution
authors:
- Christopher Kath
- Florian Ziel
report_date: '2020-10-03'
year: '2020'
publish_date: '2020-10-06'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- futures_commodity
applicable_assets:
- futures_commodity
- futures_index
- futures_treasury
- equity
- etf_lof
migration_matrix:
  cn_equity: blocked_l3
  futures_commodity: approx_500ms
  futures_index: approx_500ms
  futures_treasury: approx_500ms
  etf_lof: blocked_l3
  convertible_bond: blocked_l3
  options: unassessed
research_domain: microstructure_execution
strategy_tracks:
- optimal_execution_tca
- hft_market_making_lob
economic_l1:
- liquidity_microstructure
economic_l2:
- spread_impact_exec
- lob_imbalance_depth
input_freq: intraday_1m
holding_horizon: intraday
data_tiers:
- l3_tick_order_trade
- l2_orderbook_snapshot
reproducibility: needs_feature_eng
methodology:
- statistical_econometric
- convex_portfolio_opt
kb_status: tier1_verified
external_report_ids:
- arXiv:2009.07892v2
source_url: https://arxiv.org/abs/2009.07892
digest_rel_path: digests/2020/Univ_Duisburg_Essen/2020-09-16_kath_optimal_intraday_execution.md
abstract: 本文基于德国 EPEX Spot 连续日内电力市场约 60GB 全订单生命周期 LOB 数据（2018年训练、2019-01 至 2019-11 样本外测试），将订单簿按 1 分钟时间桶与 23 个累计成交量分桶离散化，创新性地采用分交易制度（XBID 跨境耦合 / 交割前60–59分钟切换期 Cutover / 德国本地 Local）的 GAMLSS 罚样条（p-splines）非参数模型同时刻画临时市场冲击与永久市场冲击（40秒归一化延迟近似）的均值与方差，并经遗传算法（GA）求解均值-方差最优拆单轨迹 OptiC（λ=0）与 Optiσ（λ=2×10⁻⁵）。样本外实证表明：瞬时一次性市价扫单（IOBE）在 1000 MWh 大单下中位价差高达 160.58–379.26 €/MWh；在提前量 300 分钟场景下，OptiC 显著优于 TWAP 与 VWAP（单边 t 检验 p < 0.0001），100 MWh 时中位 BAS 降至 1.42 €/MWh（TWAP 1.52、VWAP 1.58）；同时揭示所有主动执行算法成交均价均偏离 ID1/ID3 参考指数 0.70–1.20 €/MWh，证伪了日内策略回测中零冲击按指数成交的常见假设。
---

# 日内市场最优订单执行：交易轨迹成本最小化（Optimal Order Execution in Intraday Markets: Minimizing Costs in Trade Trajectories）

## 1. 元数据与原件溯源

- **论文标题**: *Optimal Order Execution in Intraday Markets: Minimizing Costs in Trade Trajectories*
- **作者**: Christopher Kath, Florian Ziel（University Duisburg-Essen, Chair for Environmental Economics）
- **机构**: `Univ_Duisburg_Essen`（学术机构 / `academic`）
- **发布日期**: `2020-10-03`（首页标注 `arXiv:2009.07892v2 [q-fin.TR] 3 Oct 2020`；页脚 `Preprint submitted to Elsevier, October 6, 2020`；*注：文件名沿用 v1 占位日期 `2020-09-16`*）
- **官方链接**: [https://arxiv.org/abs/2009.07892](https://arxiv.org/abs/2009.07892)
- **原始文件与核验方式**: `Research_KB/raw_sources/github/track_a/CTA-Quant-Papers/89_Optimal_Order_Execution_Intraday_Kath2020.pdf`（34 页）；经 `pdftotext -layout` 全文提取并核验 Tables 1–5、Eqs. (1)–(31) 与 Figs. 3–9。
- **数据集与工具**: EPEX Spot SE 德国小时级连续日内电力订单簿（约 60GB，逐笔订单含起止生存时间戳 $[s, e]$）；**2018 年全样本训练、2019-01-01 至 2019-11-27 样本外测试**（*注：2.1 节正文中某句仅提 2019-01-01 至 2019-11-27，紧接两句明确补充完整 2018 年为训练集*）。使用 R 包 `gamlss`（`pb` 罚样条）与 `GA`（650 代遗传算法）；原文未公开代码仓库。
- **原件笔误提醒**: ① Eq. (19)–(20) 中价格方差项印为 $\sigma_k^2 k$（疑似多印 `k`）；② Eq. (29) 误印为 $\prod F_k = 1$（实为求和归一化）；③ Table 5 标题误写 "Average BAS"，实际内容为买卖成交均价（且 `300 MWh/300 min/OptiC/Buy` 均值 `(29.26)` 为 `(39.26)` 的排版笔误）。

---

## 2. 核心逻辑与精确数学公式

### 2.1 二维订单簿离散化（时间桶 × 累计成交量分桶，Eqs. 1–3）

单条逐笔挂单记录为 $Z: \{y_{t,d}, v_{t,d}, s_{t,d}, e_{t,d}, d_{t,d}\}$（价格、数量、挂单生效秒、失效/撤单秒、买卖方向）。按距交割剩余时间切分为 $N$ 个 1 分钟时间桶 $k=1,\dots,N$（至交割前 30 分钟停止交易），并按累计深度量 $CS$ 切分为 23 个成交量分桶 $b_r$（$[0,1], [1,5], [5,10],\dots,[25,30], [30,40],\dots,[90,100], [100,125],\dots,[175,200], [200,250], [250,300], [300,400], [400,500], [500,\infty]$ MWh）：

$$
O_{t,k,r,d} = \left\{(y,v,s,e,d)\in Z \;\middle|\; s < 60k \land e \ge 60(k-1) \land CS \in b_r\right\}
$$

### 2.2 分交易制度的 GAMLSS 非参数临时与永久市场冲击（Eqs. 4–17）

拓展 Almgren-Chriss (2001) 价格模型（无漂移项），总冲击分解为当期临时冲击与滞后一期永久冲击：

$$
I_k(n_k,k,t) = I_k^{\text{temp}}(n_k,k,t) + I_k^{\text{perm}}(n_{k-1},k-1,t), \qquad y_k = y_{k-1} + \sigma_k \xi_k - I_{k-1}^{\text{perm}}(n_{k-1},k-1,t)
$$

- **临时冲击近似（Fig. 6a）**: 由同分钟内各成交量桶的中位订单簿深度买卖价差（BAS）直接拟合。
- **永久冲击近似（Fig. 6b）**: 取 10 秒成交均价，**等待 40 秒让订单簿重新归一化**，再用随后 20 秒的中位 BAS 与交易前聚合 BAS 之差衡量永久冲击。
- **三制度切分（针对欧洲 XBID 跨境耦合在交割前 60 分钟解耦造成的流动性断崖）**:
  $$
  t_{\text{XBID}}:\; k \le N-61, \qquad t_{\text{cutover}}:\; k \in \{N-60,\, N-59\}, \qquad t_{\text{local}}:\; k > N-58
  $$
- **GAMLSS 罚样条分布模型**（$I_k \sim \mathcal{N}(\mu_k, \sigma_k^2)$，均以 $\log$ 为连接函数，$n_k=0$ 时置零）：
  $$
  \log(\mu_k) = f_{\text{XBID}}(n_k,k,t) + f_{\text{cutover}}(n_k,k,t) + f_{\text{local}}(n_k,k,t)
  $$
  其中 $f_{\text{XBID}} = \mathbf{1}_{\{t_{\text{XBID}}\}}\big(\beta_0 + g_1(k) + g_2(n_k) + \beta_1 we(t) + \beta_2 h(t)\big)$，$g(\cdot)$ 为带二阶导惩罚 $\gamma \|f''\|^2$ 的三次 p-spline；$we(t), h(t)$ 为周末与峰/谷时段虚拟变量（`cutover` 仅含 2 个 $k$ 值，故仅用线性项 $\beta_1 k$）。均值与方差模型形式相同。

### 2.3 均值-方差最优拆单目标（OptiC 与 Optiσ，Eqs. 18–21, Table 1）

$$
\min_{n_k} \;\left(\sum_{k=2}^N n_k \mu_k^{\text{perm}} + \sum_{k=1}^N n_k \mu_k^{\text{temp}}\right) + \lambda\left(\sum_{k=1}^N n_k^2 \sigma_k^2 + \sum_{k=1}^N n_k^2 \sigma_{\text{perm}}^2(n_k,k,t) + \sum_{k=1}^N n_k^2 \sigma_{\text{temp}}^2(n_k,k,t)\right)
$$

约束：买入时 $n_k \ge 0$，$\sum_{k=1}^N n_k = X$。基准参数（Table 1，2018 年）：均价 $S_0 = 47.22\,\text{€/MWh}$，年化日波动 $\sigma = 20.57\,\text{€/MWh}$，漂移 $\mu=0$；**OptiC** 设 $\lambda = 0$，**Optiσ** 设 $\lambda = 2\times 10^{-5}$。采用遗传算法（650 代）求解。

基准对比算法：IOBE（首分钟全额吃单 $n_1=X$）、TWAP（均分 $n_k=X/N$）、历史成交量权重 VWAP（$n_k = (X/N)F_k$，$F_k = \hat{v}_k / \bar{\hat{v}}$，用 2018 年历史静态分桶量）。

---

## 3. 实证指标与结论

### 3.1 样本外中位 BAS 与单边 t 检验（Tables 2–3, 2019 样本外，单位 €/MWh）

| 执行量 [MWh] | 提前量 [分钟] | IOBE 中位 (均值) | TWAP 中位 (均值) | VWAP 中位 (均值) | OptiC 中位 (均值) | Optiσ 中位 (均值) | OptiC < TWAP/VWAP p 值 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 100 | 90 | 19.06 (72.40) | 2.97 (5.90) | 2.99 (5.91) | **2.84 (5.74)** | 2.91 (5.81) | 0.12 / 0.11 |
| 100 | 300 | 20.09 (34.14) | 1.52 (2.63) | 1.58 (2.81) | **1.42 (2.33)** | 1.50 (2.60) | **<0.0001 / <0.0001** |
| 300 | 90 | 66.20 (368.53) | **2.97 (5.90)** | 3.34 (6.56) | 3.48 (6.81) | 3.41 (6.77) | 1 / 0.96 |
| 300 | 300 | 20.09 (124.14) | 1.71 (2.92) | 1.72 (3.02) | **1.59 (2.54)** | 1.65 (2.79) | **<0.0001 / <0.0001** |
| 1000 | 90 | 379.26 (1043.25) | 6.03 (13.34) | **5.75 (12.71)** | 6.18 (18.19) | 6.13 (15.65) | 1 / 1 |
| 1000 | 300 | 160.58 (294.70) | **1.71 (2.92)** | 1.86 (3.25) | 1.73 (2.74) | 1.97 (3.22) | **<0.0001 / <0.0001**（注：均值更低） |

*经济意义估算（Sec. 4.2）*：按每日每小时执行 100 MWh、相对 TWAP 节省约 8 ct/MWh 半价差计，年化节省 **70,080 欧元**；300 MWh 提前 300 分钟场景下，相对 IOBE 单小时即节省 **2,775 欧元**。

### 3.2 轨迹行为、成本方差与参考价偏差（Tables 4–5, Figs. 8–9）

- **规避流动性断崖（Fig. 8）**: `OptiC` 在早期放缓成交，于 `k≈185`（距交割约 115 分钟）开始加速并在 **XBID 解耦切换期（Cutover）完全停止交易**，从而避开极高点差时段；`Optiσ` 因指数级冲击成本抑制了风险厌恶引起的提前扫单，轨迹反而接近平缓的 TWAP。
- **成本方差（Table 4，成交量加权 StdBAS）**: 提前量 300 分钟时，OptiC 在 100/300/1000 MWh 三档方差均最低（`18.66 / 19.22 / 19.73` vs TWAP `23.41 / 24.67 / 24.68`），但在 90 分钟大单场景下因 2018 年 GAM 低估了尾段极端冲击，表现差于 TWAP/VWAP。
- **证伪指数价成交假设（Table 5，2019 买卖成交价）**: 提前 300 分钟参考均价 ID3=`38.30 €/MWh`，提前 90 分钟 ID1=`38.32 €/MWh`。即便是 OptiC 在 100 MWh/300 min 下买价仍为 `38.99`（卖价 `37.75`），**所有主动吃单算法均需付出约 `0.70–1.20 €/MWh` 的半价差/冲击溢价**。
- **随机抽样鲁棒性（Fig. 9）**: 随机删除 25%/40%/50% 交易日后，结论保持不变——**长窗口/中小单选 OptiC，短窗口/超大单选 TWAP/VWAP**。

---

## 4. 跨资产与国内商品/股指/国债期货及 HFT 迁移评估

### 4.1 A 股低频/中频 (`Ashare_LFT`)
- `blocked_l3`（完整复现层面）：原文依赖逐笔挂单生命周期 $[s, e]$ 与无上限深度累计重建，且 A 股缺乏类似欧洲 XBID 跨市场耦合解耦机制。但**工程方法论可直接借鉴**：在 T0/ETF 执行与冲击成本模型（TCA）中，按「时间切片 × 成交量分桶」拟合非参数 GAMLSS 冲击曲面，并**规避开盘集合竞价后/尾盘/午间复牌等高价差时段**；同时严格警示回测禁用 VWAP/收盘指数零冲击假设。

### 4.2 国内期货（`Futures`：商品 / 股指 / 国债）
- **不可直接用于分钟/日频 CTA**: 本文面向主动拆单执行，不产生方向性 Alpha。
- **可用 500ms 五档快照近似替代（`approx_500ms`）**:
  - **临时冲击曲线**: 国内商品/股指/国债期货具备 **500ms 5 档盘口快照**，对于单笔不超过前 5 档累积深度的中小单，可直接按分钟聚合 5 档深度 BAS 拟合 GAMLSS 罚样条临时冲击曲线。
  - **制度切换映射**: 可将 XBID/Cutover/Local 三制度替换为国内特有节点——**早盘开盘前 5 分钟 / 日盘收市前 / 夜盘开收切换 / 主力合约移仓换月周**。
  - **永久冲击近似**: 可结合逐笔/切片成交价与 10–40 秒后盘口中位价变化做滞后回归近似（注：国内商品品种间最小变动价位 tick size 占价差比重远大于电力，需引入 tick-level 离散修正）。
- **依赖 L3 逐笔数据受阻**: 超出 5 档深度的极端大单（如 1000 MWh 对应国内清仓级大单）及精准挂单生存期/撤单重构依赖全量逐笔委托（MBO/L3），国内商品期货公开行情无法直接复现。

### 4.3 高频做市/执行 (`hft_maker`)
- **状态变量与执行映射**: 将 `OptiC` / `Optiσ` 的 `n_k` 轨迹作为 TWAP/VWAP 之上的一层**制度感知（Regime-Aware）母单调度器（Parent Order Scheduler）**，输出每分钟目标成交量；底层子单则交由盘口失衡/挂单排队模型决定 Passive 挂单（赚取 BAS）还是 Aggressive 吃单（支付本文估计的 $I_k^{\text{temp}}$）。当预期剩余窗口缩短（类似 `lead_time=90 min` 且量极大）时，应自动退化/收缩回保守的 TWAP/VWAP 均匀切片，防止非参数样条在样本外尾部外推失真。

---

## 5. 衍生因子/模型卡片清单

已写入 `raw_sources/github/staging/wave_g8_c.jsonl`（共 **4 张**结构化卡片）：
1. `KB_arxiv_2009_07892_01_VOL_BUCKET_BAS` — 1 分钟 × 23 成交量分桶订单簿买卖价差（BAS）
2. `KB_arxiv_2009_07892_02_GAM_TEMP_IMPACT` — 分制度 GAMLSS 罚样条临时市场冲击函数
3. `KB_arxiv_2009_07892_03_GAM_PERM_IMPACT` — 40 秒归一化延迟永久市场冲击模型
4. `KB_arxiv_2009_07892_04_OPTIC_OPTISIGMA_TRAJ` — 均值-方差最优拆单轨迹求解器（OptiC / Optiσ）
