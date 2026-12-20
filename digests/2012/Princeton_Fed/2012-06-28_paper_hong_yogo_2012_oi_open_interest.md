---
schema_version: '2.0'
doc_id: paper_hong_yogo_2012_oi
title: What Does Futures Market Interest Tell Us about the Macroeconomy and Asset Prices?
source_type: academic_paper
institution: Princeton_Fed
institution_type: academic
source_channel: NBER Working Paper 16712 / CTA-Quant-Papers
series: NBER Working Paper
authors:
- Harrison Hong
- Motohiro Yogo
report_date: '2012-06-28'
year: '2012'
publish_date: '2012-06-28'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- futures_commodity
- multi_asset
applicable_assets:
- futures_commodity
- futures_index
- futures_treasury
- fx_crypto
- rates_bond
- equity
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: native
  futures_index: direct
  futures_treasury: direct
  etf_lof: adapt_needed
  convertible_bond: not_applicable
  options: adapt_needed
research_domain: timing_regime
strategy_tracks:
- cta_seat_oi_flow
- cta_term_structure_carry
- macro_cycle_clock
- treasury_rates_curve
economic_l1:
- order_flow_positioning
economic_l2:
- futures_oi_seat_holdings
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- futures_oi_term_seats
- rates_macro_indicators
reproducibility: ready_formula
methodology:
- statistical_econometric
- time_series_signal
- closed_form_formula
kb_status: tier1_verified
external_report_ids:
- NBER:w16712
source_url: http://www.nber.org/papers/w16712
digest_rel_path: digests/2012/Princeton_Fed/2012-06-28_paper_hong_yogo_2012_oi_open_interest.md
abstract: 论文在信息渐进扩散与套利有限（风险承载能力受限）的三期均衡模型中证明：由于总套保需求顺周期且方向不定（生产者做空、消费者做多均推高未平仓量），未平仓合约（Open Interest, OI）增速比期货价格或净套保失衡更能无歧义地揭示未来经济活动与通胀预期。基于 1966–2008 年实证发现：商品期货总名义未平仓量 12 个月几何均值增速每上升 1 个标准差，下月商品组合超额收益上升 0.73%（t=2.50，R²从2.58%升至4.96%），10年期美债超额收益下降 0.32%（t=-3.11），短期利率上升 0.12%（t=3.34），且完全压倒过去收益、基差、CFTC 套保失衡与 CFNAI。
---

# What Does Futures Market Interest Tell Us about the Macroeconomy and Asset Prices?（期货未平仓量增速对宏观与资产收益的预测力）

## 1. 元数据与来源说明

- **标题**：What Does Futures Market Interest Tell Us about the Macroeconomy and Asset Prices?
- **作者**：Harrison Hong（Princeton University & NBER）、Motohiro Yogo（Federal Reserve Bank of Minneapolis）
- **机构归属**：`Princeton_Fed`（`academic`）
- **版本与日期**：NBER Working Paper No. 16712，January 2011，**Revised June 2012**（PDF ModDate 2012-06-28，共 47 页）。
- **来源链接**：
  - 原文 NBER URL：<http://www.nber.org/papers/w16712>
  - 收录仓库：<https://github.com/jackywong1228/CTA-Quant-Papers>
- **核验方式**：全文 `pdftotext` 提取 + 关键公式/表格页 `page_image` 复核（PDF p.19, p.39）。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 三期均衡模型与核心命题（Section 2, Proposition 1）

模型假设存在两类核心摩擦：（1）**信息渐进扩散**（质量 $1-\lambda$ 的非知情投资者对新状态反应不足）；（2）**有限套利**（风险厌恶 $\gamma$ 与波动率 $\sigma^2$ 限制风险吸收）。

在高需求状态 $S^H > S^L$ 下，生产者/消费者承诺交易量 $Y^H$ 并在期货市场对冲（$D_1^P = -Y^H$）。均衡期货价与未平仓量满足（Eq. 7, 14–16）：

$$F_1^H = \omega_1 S^H + (1-\omega_1)\bar{S} - \frac{\omega_1 \gamma \sigma^2 Y^H}{\lambda}, \qquad \omega_1 = \frac{\lambda \text{Var}_0(S_2)}{\lambda\text{Var}_0(S_2)+(1-\lambda)\sigma^2}$$

- 当生产者套保需求足够大，即 $Y^H > \lambda(S^H - S^L)/(\gamma \sigma^2)$ 时（Eq. 14），**利好消息下期货价格反而下跌（$F_1^H < F_1^L$）**，导致过去收益作为信号发生符号反转；
- 与之相反，无论是生产者做空（$Y^H>0$）还是消费者做多（$Y^H<0$），**高状态下的未平仓量总高于低状态（$O_1^H > O_1^L$）**。
- **Proposition 1**：在满足参数限制 Eq. 18 下，未平仓量增速 $O_1/O_0$ **始终正向无歧义地预测未来超额收益 $E_1[R_2]$**（债券因经济繁荣利空则反向预测）。其本质是**价格对数量中隐含宏观新闻的反应不足（动量机制）**，而非风险溢价均值回归。

### 2.2 数据范围与指标精确构造（Section 3）

- **样本**：CRB 期货与现货价格 + CFTC COT 持仓数据（1982-01 至 1982-11 CFTC 停采 11 个月已剔除）。
  - 商品：30 个品种（农业 14、能源 5、畜牧 5、金属 6），回归样本 **1966:1–2008:12**。
  - 外汇（8 种）、债券（10 种）、股指（14 种）：回归样本 **1984:1–2008:12**。
- **完全抵押期货月度总收益（Eq. 19）**：对剩余期限 $>1$ 且 $<13$ 个月的合约等权平均；板块内等权，商品总组合对 4 个板块等权：
  $$R_{i,t,T} = \frac{F_{i,t,T} R_{f,t}}{F_{i,t-1,T}} \tag{19}$$
- **核心预测变量——未平仓量增速（Open Interest Growth, Section 3.3.1）**：
  1. 对单个商品计算美元名义未平仓量：$DO_{i,t} = S_{i,t} \times \text{OI}_{i,t}$；
  2. 板块内汇总名义未平仓量并计算月度增速 $g_{s,t}$；
  3. 4 个板块等权平均得总增速，再取 **12 个月几何平均**降噪：
     $$\text{OIG}_{t}^{(12)} = \left(\prod_{k=0}^{11} (1 + g_{t-k})\right)^{1/12} - 1$$
  - *替代口径（Footnote 4, p.16）*：不含现货价，直接计算单品种合约张数增速 → 板块内取**中位数** → 四板块等权平均，原文报告结果极其接近。
- **商品基差（Basis, Eq. 20）**：
  $$\text{Basis}_{i,t,T} = \left(\frac{F_{i,t,T}}{S_{i,t}}\right)^{1/(T-t)} - 1 \tag{20}$$
  依次取单品种各合约中位数 → 板块内品种中位数 → 四板块等权平均（注意：此定义与 Gorton et al. 相反，**低基差 = Backwardation**）。
- **市场净套保失衡（Market Imbalance）**：商业交易者美元名义持仓之差除以之和 $\frac{\sum (S_{\text{comm}} - L_{\text{comm}})}{\sum (S_{\text{comm}} + L_{\text{comm}})}$，四板块等权。
- **宏观控制变量**：1M T-bill 短期利率、Moody's Aaa 减短期利率的信用/期限利差（Yield Spread）、芝加哥联储全国活动指数（CFNAI，85 项月度经济指标加权）。

### 2.3 核心实证结果（标准化回归系数：自变量 +1σ 对应的下月超额收益百分点变化）

**表 6（p.39）：商品组合超额收益预测（1966:1–2008:12，异方差稳健 $t$ 值）**

| 预测变量 | (1) 基准 | (2) +OI增速 | (4) +过去收益赛马 | (6) +套保失衡赛马 | (8) +CFNAI赛马 |
|---|---:|---:|---:|---:|---:|
| Short rate | -0.51 (-2.42) | -0.48 (-1.85) | -0.50 (-1.98) | -0.50 (-1.99) | -0.55 (-2.12) |
| Yield spread | -0.51 (-2.68) | -0.44 (-2.03) | -0.48 (-2.41) | -0.42 (-1.90) | -0.57 (-2.54) |
| Commodity basis ($F/S$) | -0.57 (-2.05) | -0.52 (-1.91) | -0.52 (-1.91) | -0.53 (-1.92) | -0.62 (-1.88) |
| **Commodity OI growth** | — | **0.73 (2.50)** | **0.77 (1.85)** | **0.69 (2.42)** | **0.68 (1.88)** |
| Past 12M returns | — | — | -0.08 (-0.22) | — | — |
| Market imbalance | — | — | — | 0.12 (0.60) | — |
| CFNAI | — | — | — | — | 0.30 (0.93) |
| **$R^2$ (%)** | **2.58** | **4.96** | **4.98** | **5.02** | **6.20** |

**跨市场核心结果汇总（表 7–10, p.40–43）**

| 被预测资产 | 样本期 | 对应 OI 增速变量 | 基准 $R^2$ → +OI $R^2$ | 标准化系数 ($t$-stat) | 关键结论 |
|---|---|---|---:|---:|---|
| 10Y 美债 (Table 7A) | 1966–2008 | **商品 OI 增速** | 3.15% → **4.26%** | **-0.32 (-3.11)** | 显著预测通胀升温与债市走弱，压倒过去商品收益与 CFNAI |
| 1M 短期利率变化 (Table 7B) | 1966–2008 | **商品 OI 增速** | 0.74% → **4.02%** | **+0.12 (+3.34)** | 领先短期利率与高频通胀预期 |
| 外汇组合 (Table 8) | 1984–2008 | 外汇 OI 增速 | 2.03% → **4.55%** | **+0.37 (+2.48)** | 预测力强于远期贴水（Basis -0.24, $t=-1.43$）与套保失衡 |
| 10Y 美债 (Table 9) | 1984–2008 | 债券 OI 增速 | 1.95% → **3.55%** | **-0.31 (-1.91)** | 强于债券动量与债券套保失衡（均不显著） |
| 美股 CRSP (Table 10) | 1984–2008 | 股票 OI 增速 | 1.05% → 1.68% | +0.38 (1.38) | 方向符合预期但统计最弱（控套保失衡后升至 0.50, $t=1.76$） |

**描述性事实（Table 4, p.37）**：商品 12M 名义 OI 增速月度均值 1.47%、标准差 2.06%、自相关 0.90；与 CFNAI 相关系数 **0.36**，与过去 12M 商品收益相关 **0.51**，与基差几乎无关（**-0.07**），与商业净空失衡正相关（**0.31**）。

### 2.4 假设与未报告项

- **未构建可交易多空夏普/回撤**：本文为宏观预测回归研究，**未报告**基于 OI 择时策略的年化夏普比率、最大回撤或交易成本（亦未做截面单品种 OI 增速排序，仅做板块/市场总量层面时间序列预测）。
- **结构性扩张与金融化**：2003-06 至 2008-06 商品美元名义 OI 从 620 亿美元飙升至 4920 亿美元（p.20），用**增速**而非水平可缓解趋势但仍可能受交易所扩容、保证金政策及资金流入影响。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)

- **可用性（`adapt_needed`）**：A 股无个股级期货 OI，但存在两个直接镜像：（1）用国内**商品期货全市场总持仓额 12M/6M 增速**作为工业景气/通胀领先宏观时钟指标，用于周期板块 vs 成长/长债风格轮动；（2）用融资余额增速/股指期货 OI 增速作为市场整体参与度和信息渐进扩散的宏观择时辅助变量（注意 A 股监管限仓变化会制造结构性断点）。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)

- **可直接用于分钟/日频 CTA**：**原生适用（`native`）**！国内期货交易所每日盘后完整发布各品种全合约持仓量（无需像海外依赖每周 CFTC COT 滞后报告！）。
  - 优先采用 **Footnote 4 的纯张数增速中位数口径**（避免价格涨跌自身混入美元名义 OI），构造 60/120/252 日平滑未平仓量增速，同时用于**板块/市场宏观仓位择时**与**国债期货（T/TF/TL）反向通胀预警信号**（Table 7A）。
- **可用 500ms 五档快照近似替代 L3**：国内期货 500ms 行情快照直接推送实时累计 `open_interest` 字段！可在日内捕捉增仓上行/减仓回落等“量价仓”微结构状态。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市/执行 (`hft_maker`)

- **状态变量映射**：日内 `dOI/dt`（实时持仓量变化率）可区分“主动新开仓信息流”与“平仓/换手噪音流”。当价格变动伴随 `dOI > 0`（持续净增仓）时，信息渐进扩散概率更高、趋势持续性更强，做市商应减弱逆势挂单强度并加快库存偏置调整。

### 3.4 可直接落地的候选因子/信号表达式清单

1. **商品板块名义未平仓量 12M 几何均值增速**：`comm_doig_12m = pow(prod(1 + pct_change(sum_dollar_oi, 21), 12), 1/12) - 1`（日频近似：`ts_mean(pct_change(sum_dollar_oi, 21), 252)`）
2. **纯张数 OI 增速（剥离价格混杂，Footnote 4）**：`comm_oi_qty_g = sector_median(pct_change(contract_oi_total, 252))`
3. **跨资产通胀预警（商品 OI 增速 → 国债期货做空信号）**：`bond_signal_from_comm_oi = -zscore(comm_doig_12m)`（Table 7A，$t=-3.11$）
4. **汇率/股指期货未平仓量增速**：`asset_oi_g = ts_mean(pct_change(total_oi, 21), 252)`（外汇 Table 8，$t=2.48$）
5. **中位数期限归一化基差**：`basis_med = sector_median(contract_median(pow(F/S, 1/(T-t)) - 1))`（低值 = Backwardation，方向 `-1`）
