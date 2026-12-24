---
schema_version: '2.0'
doc_id: arxiv_2502_18625
title: 'The Market Maker''s Dilemma: Navigating the Fill Probability vs. Post-Fill Returns Trade-Off'
source_type: academic_paper
institution: Oxford_Man
institution_type: academic
source_channel: arXiv
series: Preprint
authors:
- Jakob Albers
- Mihai Cucuringu
- Sam Howison
- Alexander Y. Shestopaloff
report_date: '2025-02-25'
year: '2025'
publish_date: '2025-11-23'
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
- futures_treasury
- equity
- etf_lof
migration_matrix:
  cn_equity: blocked_l3
  futures_commodity: approx_500ms
  futures_index: approx_500ms
  futures_treasury: approx_500ms
  etf_lof: adapt_needed
  convertible_bond: unassessed
  options: unassessed
research_domain: microstructure_execution
strategy_tracks:
- hft_market_making_lob
- optimal_execution_tca
economic_l1:
- liquidity_microstructure
- reversal_mean_reversion
economic_l2:
- lob_imbalance_depth
- order_flow_ofi_trade
- spread_impact_exec
- short_term_reversal
input_freq: tick_l3
holding_horizon: ultra_hft_sec
data_tiers:
- l3_tick_order_trade
- l2_orderbook_snapshot
reproducibility: needs_feature_eng
methodology:
- statistical_econometric
- tree_boosting
- closed_form_formula
- event_study
kb_status: tier1_verified
external_report_ids:
- arXiv:2502.18625v2
source_url: https://arxiv.org/abs/2502.18625
digest_rel_path: digests/2025/Oxford_Man/2025-02-25_arxiv_2502_18625_mm_dilemma_fill_postfill.md
abstract: 基于 Binance BTCUSDT 永续合约实盘随机挂单实验（连续报价模式 232,897 笔、周期报价模式 172,800 笔最小单位 maker 单，彻底消除信号偏差与撤单偏差），实证揭示限价单成交概率与成交后短期收益（markout）之间的结构性负相关困境：当买一/卖一队列极小且对侧极大时成交概率超 90%，但成交后 1s/5s 普遍遭遇显著逆向选择（均值为 -0.8 bp、扣返佣后 -0.3 bp）。无策略朴素做市年化夏普高达 -109.0，简单顺失衡 maker/taker 亦全部亏损。论文提出“不可盈利原则”（预测难度 × 利用容易度 < c），并通过 173 个方向无关微观特征建立“失衡反转（Reversal）”分类模型（逻辑回归与随机森林），逆失衡在高成交概率状态下抢占队首位置，在假设最优返佣（0.5 bp）及最小下单量下将均衡库存做市夏普提升至 +11.97（LR, 阈值 0.24）至 +26.12（LR, 阈值 0.26）。
---

# The Market Maker's Dilemma: Navigating the Fill Probability vs. Post-Fill Returns Trade-Off

## 1. 元数据与来源说明

- **标题**：The Market Maker's Dilemma: Navigating the Fill Probability vs. Post-Fill Returns Trade-Off
- **作者**：Jakob Albers（University of Oxford, Department of Statistics）、Mihai Cucuringu（Oxford-Man Institute of Quantitative Finance, University of Oxford；UCLA）、Sam Howison（Mathematical Institute, University of Oxford）、Alexander Y. Shestopaloff（Queen Mary University of London；Memorial University of Newfoundland）
- **第一/核心机构**：Oxford-Man Institute of Quantitative Finance, University of Oxford（`Oxford_Man`）
- **发布日期**：v1 `2025-02-25`；本次核验版本 `arXiv:2502.18625v2 [q-fin.TR] 23 Nov 2025`（封面日期 `November 25, 2025`，共 46 页）
- **来源链接**：https://arxiv.org/abs/2502.18625
- **本地核验文件**：`/home/xav/project/Research_KB/raw_sources/github/arxiv_pdfs/2502.18625_MM_Dilemma_Fill_PostFill_Albers2025.pdf`
- **核验方式**：全文提取文本通读 + p.24（Table 2 与 Fig. 14–15）、p.25（Fig. 16）、p.26（Section 7.1 定义与公式）图像复核。
- **研究标的与手续费环境**：Binance USDT 本位比特币永续合约（`BTCUSDT` perpetual），最小价差变动 tick size = 0.1 USD（约 0.03 bp，盘口价差几乎恒为 1 tick），采用最优 VIP 费率假设：taker fee = **1.5 bp**，maker fee = **−0.5 bp（即返佣 +0.5 bp）**。
- **核心实验设计（无信号偏差 Signal-Bias-Free Live Experiment）**：
  1. **Continuous Quoting Mode（主结果来源）**：2024-02-12 至 2024-02-19（1 周），双边始终维持最小单位 maker 挂单；若盘口价格离开原价位（不再在 touch）则撤单并重挂至新买一/卖一；共提交 **232,897** 笔，成交 **127,051** 笔，未成交撤单 **105,846** 笔。
  2. **Periodic Quoting Mode（稳健性验证）**：2024-08-21 至 2024-08-31，每 10 秒独立在买一/卖一各挂一笔，若脱离 touch 则撤单；共提交 **172,800** 笔，成交 **95,998** 笔。文中报告两种模式结论基本一致。

> **核心研究范式区分**：论文严厉指出从历史 L2/L3 被动观察他人订单推算成交概率存在致命的 **信号偏差（signal bias）**——市场中 >95% 的挂单被撤单（如 Lokin & Yu 2024 估计 1-tick 均衡盘口成交概率 <2%，而本实验随机无主动撤单基准为 **~50%**）。合成挂单（synthetic orders）则无法保证真实成交可达性及忽略冲击/延迟。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 盘口状态、失衡与队列位置定义（Section 1.2）

在买一/卖一（top-of-book）定义队列量 $B_t := Q^b_{t,1}$、$A_t := Q^a_{t,1}$，订单簿失衡（Order Book Imbalance）：
$$\text{imb}_t := \frac{B_t - A_t}{B_t + A_t} \in (-1, 1) \tag{1}$$

对于挂在同侧（near side）最优价位的订单 $o$（买单在买一、卖单在卖一），定义其前方流动性 $LA_t(o) := \sum_{j < j_0} q_{t,1,j}$、后方流动性 $LB_t(o) := \sum_{j > j_0} q_{t,1,j}$，归一化队列位置：
$$QP_t(o) := \frac{LA_t}{LA_t + LB_t}, \quad \max(LA_t, LB_t) > 0 \quad (\text{单笔空队列时为 } 0)$$

微价格（microprice）与中间价（midprice）：
$$p^\mu_t := \frac{B_t p^a_{t,1} + A_t p^b_{t,1}}{B_t + A_t} = \frac{Q^{\text{near}}_t p^{\text{opp}}_{t,1} + Q^{\text{opp}}_t p^{\text{near}}_{t,1}}{Q^{\text{near}}_t + Q^{\text{opp}}_t}, \quad p^{\text{mid}}_t := \frac{p^a_{t,1} + p^b_{t,1}}{2}$$

### 2.2 瞬时与多期价格漂移（Price Drift, Eq. 2–3）

设 $\text{sgn}(o) = +1$（买单）/ $-1$（卖单），挂单时间 $t_0$、成交时间 $t_0 + \tau_0$、基准价 $p_{t_0}$（maker 取同侧最优价，taker 取对侧最优价）：
$$dr(o) := \begin{cases} \text{sgn}(o)\left(\dfrac{p^\mu_{t_0+\tau_0}}{p_{t_0}} - 1\right)\cdot 10000, & \text{if } p^{\text{mid}}_{t_0} = p^{\text{mid}}_{t_0+\tau_0} \\ \text{sgn}(o)\left(\dfrac{p^{\text{mid}}_{t_0+\tau_0}}{p_{t_0}} - 1\right)\cdot 10000, & \text{else} \end{cases} \tag{2}$$
$$dr_\tau(o) := \text{sgn}(o)\left(\frac{p^\mu_{t_0+\tau}}{p_{t_0}} - 1\right)\cdot 10000 \quad (\tau > \tau_0) \tag{3}$$

### 2.3 成交概率回归曲面（Section 4）

将 $Q^{\text{near}}$、$Q^{\text{opp}}$ 各自除以 99% 分位数归一化，并在 $20 \times 20$ 等宽网格的 Delaunay 插值经验成交概率曲面 $z = \text{pr}(Q^{\text{near}}, Q^{\text{opp}})$ 上做 OLS 拟合：
$$z = \beta_0 + \beta_1 Q^{\text{near}} + \beta_2 Q^{\text{opp}} + \beta_3 \text{imb}_{\text{near}} + \epsilon, \quad \text{imb}_{\text{near}} := \frac{Q^{\text{near}} - Q^{\text{opp}}}{Q^{\text{near}} + Q^{\text{opp}}}$$

- **估计系数**（原文报告 $R^2 = 0.946$）：$\beta_0 = 0.5649$、$\beta_1 = 0.0159$（$p=0.000$）、$\beta_2 = 0.1013$（$p=0.065$）、$\beta_3 = -0.3166$（$p=0.000$）。
- **大单推论**：在初始队列 $(LA_{t_0}, Q^{\text{opp}}_{t_0})$ 下挂出体量为 $q$ 的限价单全部成交概率，等价于最小单位订单在 $(LA_{t_0} + q, Q^{\text{opp}}_{t_0})$ 下的成交概率。
- **在途更新近似（需 L3）**：提出线性插值启发式 $QP_t \cdot \text{pr}(LB_t, Q^{\text{opp}}_t) + (1-QP_t) \cdot \text{pr}(LA_t, Q^{\text{opp}}_t)$（论文未实测，因 Binance 缺 L3）。

> **Binance 成交时刻精确队位还原技巧（Section 5）**：利用 Binance 公开逐笔成交流在单笔 taker 扫单突发成交中按**撮合优先级顺序**广播所有 maker fill ID 的特性，结合己方挂单 ID 计算爆发成交中排在前面的体量总和，即可精确还原成交时刻的 $QP_T(o)$（无需 L3 委托流）。

### 2.4 失衡反转（Reversal）预测模型与 173 维特征（Section 7.1–7.2）

- **样本筛选**：选取初始预测成交概率 $>80\%$ 的订单子集 $\mathfrak{O}$（共 **182,381** 笔，对侧队列均值比同侧大 **40%**，即逆失衡挂单），前 50% 训练、后 50% 测试。
- **正样本标签**（占比约 **15%**）：订单 $o$ 成交于 $T(o)$，且成交后第一次价格变动 $T' \ge T$ 的方向对订单有利（$\phi(o)=1$，否则为 $0$）。
- **建模**：标准化 173 维特征（买卖方向对称变换：near/opp、same-direction/opp-direction，故无需区分多空），训练 Logistic Regression（含截距 $\alpha_0$ 与系数 $\alpha_i$）与 Random Forest 对比。
- **四大类特征（5 个多尺度非重叠窗口：100ms, 1s, 5s, 30s, 300s × 3 个连续非重叠窗口 w0, w1, w2）**：
  1. **价格动态（Price Dynamics）**：`stdev_100`、`stdev_500`（近 100/500 个 10s 收益率标准差，对应约 16.66/83.33 分钟）；各窗口 `amplitude`（高低极差）、`ret_vwap`（窗口 VWAP 相对当前 touch 对数收益）。
  2. **成交量形态（Trade Volume Patterns）**：`max_size`、`avg_size`、`buy_count`、`sell_count`、`total_buy`、`total_sell`。
  3. **动量/微结构自相关（Momentum）**：`ret_autocov`（相邻成交收益率自协方差）、`ret_sum`（累计对数收益）、`trade_intensity`（平均成交间隔时间；在特征重要性讨论中亦记作 `avg_time_tr`/`velocity_tr`）。
  4. **LOB 状态（LOB State）**：`top_bid_liq`、`top_ask_liq`、`ob_bid_half` / `ob_ask_half`（吃穿 $500K 深度 VWAP 相对 touch 的价差 bp）、`totb_mean`（近 10 分钟最优价位平均存活时间）、`age`（距上次最优价变化的秒数）。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 队列规模 × 排队位置条件 1s Markout 收益（Table 1，不含返佣，单位：bp）

| 队列规模组合 | 队列位置 $QP_T$ | 均值 (bp) | 最小值 (bp) | 最大值 (bp) | 标准差 (bp) |
| :--- | :--- | ---: | ---: | ---: | ---: |
| 大同侧 / 小对侧（顺失衡） | 0 – 0.1（队首） | **−0.058** | −9.2 | 6.3 | 1.0 |
| 大同侧 / 小对侧 | 0.1 – 0.4 | −0.586 | −9.5 | 7.0 | 1.3 |
| 大同侧 / 小对侧 | 0.4 – 0.75 | −0.743 | −8.6 | 6.0 | 1.3 |
| 大同侧 / 小对侧 | 0.75 – 1（队尾） | −0.775 | −27.3 | 9.5 | 1.6 |
| 大同侧 / 大对侧 | 0 – 0.1 | −0.296 | −8.9 | 4.1 | 0.9 |
| 大同侧 / 大对侧 | 0.75 – 1 | **−1.157** | −5.8 | 8.0 | 1.1 |
| 小同侧 / 小对侧 | 0 – 0.1 | −0.562 | −16.7 | 18.8 | 1.6 |
| 小同侧 / 小对侧 | 0.75 – 1 | −0.677 | −19.8 | 20.2 | 2.2 |
| 小同侧 / 大对侧（逆失衡） | 0 – 0.1 | −0.539 | −19.0 | 21.0 | 0.8 |
| 小同侧 / 大对侧 | 0.75 – 1 | −0.763 | −14.6 | 10.7 | 0.9 |

**关键结论**：只有**大同侧队列且处于队首 0–10%**（顺失衡+先发队位）时，1s markout 接近 0（−0.058 bp，加 0.5 bp 返佣后为正）；小同侧队列时队首与队尾差异极小（−0.539 vs −0.763 bp），因后方缓冲流动性 $LB_T$ 同样单薄。

### 3.2 传统基准策略扣费后惨败（Table 2，含返佣/手续费）

| 策略 | 交易笔数 | 平均收益 (bp) | 标准差 (bp) | 平均持仓时间 (s) |
| :--- | ---: | ---: | ---: | ---: |
| Imbalance taker（顺失衡 >0.5 吃单） | 18,927 | **−1.9621** | 2.1653 | 15.04 |
| Naive maker（无条件双边挂单） | 12,623 | −0.4307 | 2.6486 | 22.56 |
| Imbalance maker w/o cancel（顺 >0.5 挂单） | 8,851 | −0.4705 | 2.8529 | 32.17 |
| Imbalance maker w/ cancel（失衡归零撤单） | 7,333 | −0.4921 | 3.1143 | 38.83 |

注：Imbalance taker **扣费前**平均约 **+1 bp/往返**（Fig. 15），但双边 1.5 bp taker fee（合计 3 bp）彻底吞噬利润；简单失衡撤单仅能防范失衡缓慢恶化，无法防范大单瞬间击穿队列。

### 3.3 Reversal 模型策略回测（Table 3 & Table 4，测试期约 3.5 天）

**Balanced-Inventory 往返策略代表性阈值（Table 4，每往返加 1.0 bp 双边返佣）**：

| 模型 | 阈值 $p$ | 日均成交笔数 | 往返均益 (bp) | 标准差 (bp) | 平均持仓 (s) | 年化夏普（按小时计） | p-value |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Naive 基准 | 0.00 | 15,380 | −0.44 | 2.73 | 11.39 | **−109.00** | 0.5000 |
| Logistic Regression | 0.22 | 1,060 | −0.22 | 10.63 | 165.32 | −15.88 | 0.2504 |
| Logistic Regression | **0.24** | 654 | **+0.71** | 13.69 | 267.66 | **+11.97** | 0.0160 |
| Logistic Regression | **0.26** | 426 | **+1.21** | 18.10 | 409.26 | **+26.12** | 0.0303 |
| Logistic Regression | 0.28 | 270 | +0.90 | 22.52 | 595.97 | +12.32 | 0.1650 |
| Random Forest | 0.30 | 1,330 | +0.03 | 8.90 | 141.75 | +1.30 | 0.0287 |
| Random Forest | **0.32** | 972 | **+0.31** | 9.65 | 194.22 | **+12.08** | 0.0078 |
| Random Forest | **0.34** | 692 | **+0.59** | 12.20 | 272.14 | **+13.48** | 0.0133 |
| Random Forest | 0.36 | 454 | +0.02 | 14.45 | 414.03 | +0.30 | 0.2501 |

**Undirectional 策略（Table 3，5s post-fill markout，不含返佣）**：LR 在 $p=0.36$ 首次转正（+0.27 bp，日均 69 笔，fill prob 0.7913），$p=0.48$ 达 +3.49 bp（日均 11 笔）；RF 在 $p=0.46$ 首次转正（+0.05 bp，日均 96 笔）。

**核心反转特征（RF 置换重要性 Top-6，归一化分数）**：`ret_autocov_sum_30s_w0`（1.00，文中亦写 `ret_autocorr_sum_30s_w0`）、`velocity_tr_30s_w0`（0.93）、`ob_bid_liq`（0.67）、`totb_mean`（0.57）、`sell_count_30s_w0`（0.27）、`amplitude_100ms_w0`（0.12）。**经济画像**：高波动/高成交频率/短顶档存活期 + 近 15s 价格负自协方差（震荡而非单边趋势） + 100ms 内突然跌至薄买一新低（但深档仍有支撑）+ 近 15s 出现大量但小体量的卖单消耗并刚出现买盘切换。

### 3.4 原文公式瑕疵与实证审计警示

1. **Section 7.1 两处明显排版笔误（经 p.26 图像核实）**：① 收益率方向符号写反为 $\text{ret}_{T,T'}(o) := \text{sgn}(o)(p(o)/p_{T'} - 1)\cdot 10000$（对买单应为 $p_{T'}/p(o) - 1$）；② Logistic 回归公式分母漏负号，印为 $1 / (1 + \exp(\alpha_0 + \sum \alpha_i x_i))$，而 Section 7.4 将正系数解读为增大反转概率，复现时须取标准负号形式。
2. **Table 2 与 Table 4 口径差异**：Naive maker 在 Table 2 为 12,623 笔 / 均持仓 22.56s / 均益 −0.4307 bp，而 Table 4 ($p=0.00$) 为 15,380 笔/日 / 均持仓 11.39s / 均益 −0.44 bp（约 2 倍持仓时间差异可能源于 roundtrip vs 单腿口径，原文未明确说明）。
3. **极端容量与费率敏感性**：测试期仅 **3.5 天**（2024 年 2 月加密单边牛市高波动期）、仅**最小下单量**、且假设 **+0.5 bp maker rebate** 与**零延迟**。若无返佣（国内期货/股票无 maker rebate，甚至需付手续费），LR $p=0.24$ 的 +0.71 bp 往返均益将转为 **−0.29 bp**（扣去 1.0 bp 双边返佣），盈利几乎完全依赖返佣或更大相对价差。
4. **OLS 共线性提示**：Section 4 OLS 含 `Q_near` 与 `imb` 后，`Q_near` 系数为正（`+0.0159`）是控制了 `imb`（`−0.3166`）后的残差项，绝不能误读为“同侧队列越长成交率越高”。

## 4. 跨交易台迁移与落地评估

- **`hft_maker`（原生最相关，关键工程启示）**：
  - 证伪了学术界常见“Avellaneda-Stoikov Poisson 随机成交”假设与无条件顺失衡挂单范式；实盘做市核心指标必须是**联合目标 `P(fill) × E[markout | fill]`** 而非单独预测成交概率。
  - **逆失衡抢队首**思路极具价值：与其在失衡明朗后排队尾吃逆向选择，不如在 `ret_autocov < 0` 的震荡急跌瞬时于薄顶档试探抢占队首位置，同时监控深档支撑（`ob_bid_half`）。
  - 但须警惕：A 股/国内商品/股指期货没有 Binance 级的 0.5 bp maker rebate（国内多数品种双边开平手续费非负，仅部分交易所做市商享有返佣），且**单笔成交量放大时市场冲击/逆向选择线性或凹性恶化**。
- **`Futures`（国内期货市场，500ms 五档快照近似 vs 依赖 L3 阻塞）**：
  - **不可直接复现部分**：精确队位还原 $QP_t(o)$ 依赖 Binance 撮合优先级成交流（类 L3），国内 CTP/上期所等 **500ms 五档快照**无法获取真实排队位置与 100ms 内逐笔自协方差（`ret_autocov_100ms`、`amplitude_100ms`）。
  - **500ms 快照可近似部分**：① Section 4 成交概率回归（用 `BidVolume1/AskVolume1` 与 `imb` 近似）及大相对 tick 品种的队列失衡过滤；② 在**1–5 秒乃至分钟级**重构 4 类低维反转特征（`ret_autocov`、成交密度、顶档与 5 档深度比 `ob_half`、最优价存活期 `totb_mean`），作为被动执行（Limit-Order Execution / 减少吃单滑点）的挂单时机过滤器。
  - **CTA 策略启发**：日频/分钟级不可直接使用本文超短频做市信号，但“高成交笔数+低成交额/单笔小额消耗”与“负自协方差急跌反转”逻辑可抽象为日内分钟线微观反转因子备选。
- **`Ashare_LFT`（A 股低频/日内执行）**：
  - 股票受 T+1 与较高印花税/佣金约束，双边均衡库存做市不适用（`blocked_l3`）。
  - 仅在机构大单 **T0 执行 / VWAP-TWAP 被动挂单算法**中具有借鉴意义：避免在买盘明显强于卖盘时追着大队列挂买单（成交必遭遇逆向选择），优先在盘口急挫、短周期收益负自相关且深档有承接时挂被动单（降低机会成本与逆向漂移）。
