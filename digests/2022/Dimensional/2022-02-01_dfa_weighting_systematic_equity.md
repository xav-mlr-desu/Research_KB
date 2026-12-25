---
schema_version: '2.0'
doc_id: dfa_weighting_systematic_equity
title: 'Weighting for the Right One: Weighting Scheme Design for Systematic Equity Portfolios'
source_type: academic_paper
institution: Dimensional
institution_type: buy_side_quant
source_channel: Dimensional Research Insights
series: Dimensional Research Paper
authors:
- Wei Dai
- Namiko Saito
- Gigi Wang
report_date: '2022-02-01'
year: '2022'
publish_date: '2022-02-01'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- fund_public_private
migration_matrix:
  cn_equity: direct
  futures_commodity: not_applicable
  futures_index: adapt_needed
  futures_treasury: not_applicable
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: portfolio_risk
strategy_tracks:
- cs_multifactor
- index_enhancement
- smart_beta_dividend
- optimal_execution_tca
economic_l1:
- ml_composite_meta
- liquidity_microstructure
economic_l2:
- multi_factor_combiner
- turnover_amihud_illiq
- spread_impact_exec
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- price_daily_ohlcv
- fundamental_pit
reproducibility: ready_formula
methodology:
- cross_sectional_sorting
- statistical_econometric
- event_study
kb_status: tier1_verified
external_report_ids:
- DFA:WEIGHTING_SYSTEMATIC_EQUITY
source_url: https://www.dimensional.com/us-en/insights/d360-you-want-the-size-value-and-profitability-premiums-but-how-ce
digest_rel_path: digests/2022/Dimensional/2022-02-01_dfa_weighting_systematic_equity.md
abstract: 论文系统检验八种系统化股票加权方案（美国 CRSP+Compustat，1974-07 至 2019-12，半年再平衡）：五种“忽略市场价格”的非价格加权（等权、排名加权、Z 分数 CDF 乘积加权、逆波动率加权、基本面加权）与三种“价格锚定”加权（Rank×Mcap、Z-score×Mcap、Integrated Core）。研究揭示忽略价格的三重致命缺陷：(1) 隐性微盘暴露极度失控——Z-score、Rank、等权、逆波在微盘（仅占市值 4%）权重分别逾 90%、80%、65%、50%，Z-score 加权平均市值仅 $281M（市场的 1/200），47% 权重比超 100 倍，将苹果（4.12% 市值权重）压缩至 0.002bps，且表观 FF5 显著 Alpha 在剔除微盘后全部归零（Z-score 月均截距自 0.34%, t=3.28 骤降至 -0.04%, t=-0.84）；(2) 忽视价格破产预警——基本面加权因财报滞后在西尔斯（Sears）破产前将相对市值权重比一路推高至 70 倍；(3) 换手与流动性陷阱——10 亿美元规模在 5% 参与率上限下，10 个交易日后仍有 40% 的 Z-score 组合与 28% 的 Rank 组合无法清仓，年化单边换手达 54%/48%。引入市值锚定后，换手暴降逾 20pct（Rank×Mcap 24%、Z-score×Mcap 31%、Integrated Core 22%），且 Integrated Core 通过分组内市值加权消除小变动噪声交易、精准均衡三大溢价（FF5 载荷：Size 0.19, Value 0.15, Prof 0.13，TE 2.9%），所有持仓权重比均严格控制在 (0, 3] 内，显著优于仍含 50x 尾端及盈利倾斜失衡的 Z-score×Mcap（TE 7.4%）。
---

# Weighting for the Right One: Weighting Scheme Design for Systematic Equity Portfolios

## 1. 元数据与来源说明

- **标题**：Weighting for the Right One: Weighting Scheme Design for Systematic Equity Portfolios
- **作者**：Wei Dai、Namiko Saito、Gigi Wang（Dimensional Fund Advisors；致谢 Savina Rizova, Wes Crill, Marlena Lee）
- **机构归属**：`Dimensional`（`buy_side_quant`）
- **日期核验**：首页印刷日期为 **`February 2022`**，PDF 元数据 `creationDate` 为 **`2022-02-01`**（共 29 页，含 14 页正文、10 页图表、1 页附录与文献、4 页披露）。
- **来源链接**：<https://www.dimensional.com/us-en/insights/d360-you-want-the-size-value-and-profitability-premiums-but-how-ce>（*注：按批次元数据登记链接；本篇为 2022 年独立白皮书，与 2021 年《Pursuing Multiple Premiums》同属 Dimensional 多因子组合构建研究系列*）
- **核验方式**：全文 29 页提取文本逐行精读，并高清渲染视觉核验 Page 15（Exhibit 1 完整回归表 + Exhibit 2 Panel A 市值分组堆叠柱图）与 Page 22（Exhibit 10 价格锚定回归表 + Exhibit 11 细分象限权重矩阵）。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 五种非价格加权方案（Sec. 2，PDF Page 3，半年再平衡：6/12 月末）

样本为美国全部普通股（剔除 REITs、tracking stocks、investment companies；剔除微盘口径为去掉底部 4% 市值）。盈利能力定义为 $(\mathrm{OIBDA} - \mathrm{InterestExpense}) / \mathrm{BE}$，相对价格为 $P/B$：

1. **Equal Weighting**：$w_i = 1/N$。
2. **Rank Weighting**：分别对市值（大→小）、$P/B$（高→低）、盈利能力（低→高）做独立单变量排序（高期望收益赋高排名），取三者平均排名后重新排名（并列同序如 `1, 2, 2, 4, 5`）得到最终排名 $R_i$，按 $w_i \propto R_i$ 加权。
3. **Z-score Weighting**：计算三维度原始横截面 Z 分数 $z_{i,k} = (x_{i,k} - \bar{x}_k) / \sigma_k$，通过标准正态分布 CDF 变换至 $(0,1)$：
   $$u_{i,\mathrm{size}} = 1 - \Phi(z_{i,\mathrm{size}}), \qquad u_{i,\mathrm{val}} = 1 - \Phi(z_{i,\mathrm{val}}), \qquad u_{i,\mathrm{prof}} = \Phi(z_{i,\mathrm{prof}}) \tag{1}$$
   $$w_i \propto u_{i,\mathrm{size}} \cdot u_{i,\mathrm{val}} \cdot u_{i,\mathrm{prof}} \tag{2}$$
   其中 $\Phi(z)=\frac{1}{\sqrt{2\pi}}\int_{-\infty}^{z} e^{-t^2/2}\,dt$。
4. **Inverse Volatility Weighting**：$w_i \propto 1 / \sigma_i^{(60\mathrm{d})}$，其中 $\sigma_i^{(60\mathrm{d})}$ 为过去 60 个交易日日收益标准差（最少要求 20 个交易日）。
5. **Fundamental Weighting**：按最新财年“经济足迹”加权：$w_i \propto \mathrm{BE}_i + \mathrm{Sales}_i + \mathrm{CashFlow}_i$。

### 2.2 三种价格锚定加权方案（Sec. 3，PDF Pages 9–10）

1. **Rank × Mcap**：$w_i \propto R_i \cdot \mathrm{MCap}_i$。
2. **Z-score × Mcap**：$w_i \propto \bigl(u_{i,\mathrm{size}} u_{i,\mathrm{val}} u_{i,\mathrm{prof}}\bigr) \cdot \mathrm{MCap}_i$。
3. **Integrated Core**：按市值、$P/B$、盈利能力三维独立排序交叉分组，组内**严格市值加权**，组间乘以按预期收益方向平滑递增的倍率乘数（multiplier）：$w_i \propto M_{g(i)} \cdot \mathrm{MCap}_i$。

### 2.3 核心诊断指标

- **个股权重比（Weight Ratio）**：$\mathrm{WR}_i = w_i^{\mathrm{strat}} / w_i^{\mathrm{mkt}}$。
- **清仓变现分析（Liquidation Analysis，Exhibit 7）**：假定规模 $A = \$1\mathrm{B}$、最大日参与率 $5\%$（日最大可卖股数为 2019 年 12 月总成交量 / 21 × 5%），测算 $N \in \{1, 3, 5, 10, 20\}$ 个交易日可完成清仓的组合市值占比。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 非价格加权全市场 vs 剔除微盘对比（Exhibits 1, 6, 7, 9，1974-07 – 2019-12，原文精确表值）

| 指标 | Market | Equal | Rank | Z-score | InvVol | Fundamental |
|---|---:|---:|---:|---:|---:|---:|
| **全市场：年化复合收益（%）** | 11.8 | 13.8 | 16.8 | **17.9** | 15.3 | 13.6 |
| **全市场：年化跟踪误差（%）** | — | 10.7 | 12.0 | **12.9** | 7.6 | 4.5 |
| **全市场：FF5 月度截距（t 值）** | — | 0.10 (1.43) | **0.26 (2.83)** | **0.34 (3.28)** | **0.14 (3.26)** | -0.05 (-1.53) |
| **全市场：FF5 Size / Value / Prof 载荷** | — | 0.86 / 0.11 / **-0.18** | 0.92 / 0.30 / **-0.09** | 0.95 / 0.36 / **-0.07** | 0.67 / 0.17 / 0.07 | 0.11 / 0.33 / 0.14 |
| **全市场：加权平均市值（$M）** | 53,352 | 2,251 | 1,091 | **281** | 3,460 | 40,120 |
| **全市场：年化单边换手（整体 / 微盘）** | 6% / 11% | 32% / 36% | 48% / 48% | **54% / 54%** | 43% / 50% | 20% / 34% |
| **权重比 > 100x 占比（Exh. 3）** | — | 19% | **33%** | **47%** | 10% | 0% |
| **清仓进度：1 日 / 10 日（Exh. 7, $1B）** | — | 62.7% / 84.2% | 46.9% / **71.6%** | **34.2% / 59.6%** | 68.4% / 88.0% | 98.8% / 99.9% |
| **剔除微盘：年化超额（%）** | — | 1.4 | 3.0 | 3.5 | 2.3 | 1.4 |
| **剔除微盘：FF5 月度截距（t 值）** | — | **-0.01 (-0.18)** | **-0.04 (-1.03)** | **-0.04 (-0.84)** | **0.00 (0.05)** | **-0.07 (-2.03)** |

*注：苹果（Apple，2019-12 市场权重 **412bps**）在各非价格策略中的权重（Exhibit 4 精确值）：Equal `3bps`、Rank `1bp`、Z-score **`0.002bps`**（剔除微盘后甚至降至 **`0.0003bps`**，即 $1B 组合仅买 $30 苹果！）、InvVol `5bps`、Fundamental `162bps`。此外，正文写等权年化单边换手 `33%`，而 Exhibit 6 表格精确值为 **`32%`**（微差 1pct，以表格为准）。*

*注 2（Exhibit 2 Panel A 视觉近似读数）：2019-12 微盘（bottom 4%）权重占比：Z-score `>90%`、Rank `>80%`、Equal `~65%`、InvVol `~55%`（正文写 slightly above 50%）、Fundamental `~8%`。*

*注 3（破产案例，Exhibit 5）：Northwest Airlines（2005-09）、Lehman Brothers（2008-09）、General Motors（2009-06）、Sears（2018-10）破产前 5 年，由于价格先行暴跌而财报滞后更新，基本面加权被动持续超配，Sears 权重比自 8x 飙升至 **~70x**！*

### 3.2 价格锚定加权方案横向对比（Exhibits 10, 11, 12, 13，1974-07 – 2019-12，精确表值/图值）

| 指标 | Market | Rank × Mcap | Z-score × Mcap | **Integrated Core** |
|---|---:|---:|---:|---:|
| 年化复合收益（%） | 11.8 | 13.5 | 15.2 | **13.5** |
| 年化波动率（%） | 15.5 | 15.4 | 17.7 | 15.7 |
| 年化超额 vs 市场（%） | — | 1.7 | 3.3 | 1.6 |
| **年化跟踪误差（%）** | — | 3.0 | 7.4 | **2.9** |
| **FF5 月度截距（t 值）** | — | 0.01 (0.64) | 0.01 (0.32) | -0.01 (-0.50) |
| **FF5 Size / Value / Prof 载荷** | — | 0.11 / 0.24 / 0.09 | 0.61 / 0.35 / 0.12 | **0.19 / 0.15 / 0.13** |
| **小盘总权重 / 相对市场倍数（Exh. 11）** | 7.8% | 14.7% (1.89x) | **50.0% (6.43x)** | **18.2% (2.35x)** |
| **大盘成长：Low Prof / High Prof 权重比** | — | 0.39x / 0.74x | **0.23x / 0.15x (倒挂!)** | **0.45x / 0.84x** |
| **大盘价值：Low Prof / High Prof 权重比** | — | 1.12x / 1.52x | **0.95x / 0.96x (失效!)** | **0.93x / 1.36x** |
| **权重比分布（Exh. 12）** | — | 均 ≤5x（36%/44%/15%/5%） | **19% 在 (10,50]x** | **均 ≤3x（42%/27%/31%）** |
| **年化单边换手（整体 / 微盘，Exh. 13）** | 6% / 11% | 24% / 27% | 31% / 32% | **22% / 21%** |

**核心反例（Exhibit 14 等价平均排名陷阱）**：在 3,000 只股票中，**公司 A**（小盘、成长、低盈利，排名 `2750 / 800 / 800`）与 **公司 B**（大盘、价值、高盈利，排名 `50 / 2300 / 2000`）的**平均排名完全相同（`1450 / 3000`）**！在 `Rank × Mcap` 中二者被赋予完全相同的相对权重比，而 `Integrated Core` 可精准排除/低配公司 A 并超配公司 B。

### 3.3 审计警示与原文瑕疵

- **正文微差与排版注意**：(1) 正文第 7 页将 Equal Weighting 年化单边换手写成 `33%`，Exhibit 6 表格精确值为 **`32%`**；(2) Exhibit 4 中 Google/Alphabet 的 `Inverse Volatility Weighting` 权重标为 `0.01bp`（显著低于同级 Microsoft `7bp` 与 Amazon `6bp`，疑为原始数据或排版笔误，因仅比 Microsoft/Amazon 高一点波动不可能差 600 倍）；(3) 全部模拟均为零手续费毛收益，且未公开 Integrated Core 具体倍率矩阵；(4) Virtu ITG 实证冲击成本参考（2020 全球股票：参与率 >5% 平均冲击 **65bps**，参与率 <5% 平均 **31bps**）。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Ashare_LFT（A 股多因子 / 指增 / 微盘风控）** | `direct` | 全部八种加权规则与 `WR_i = w_i / w_i^mkt` 尾端监控公式完全闭式，仅需日频自由流通市值、成交额、$P/B$ 与营业盈利，**零数据障碍**。 | **极其关键的防踩坑指南**：(1) 国内众多回测“惊艳”的等权、Rank 加权、Z-score 加权及逆波动率低波策略，实质上都是在走**微盘股后门（backdoor to equal weighting）**；必须强制执行“剔除尾部流动性/微盘后 FF/Barra 回归”检验真实 Alpha；(2) 警惕 `Fundamental Weighting` 或静态低估值策略在 **ST/退市/财务暴雷股** 上因财报滞后而被动越跌越买（Sears 效应），务必叠加价格/动量/舆情风控断路器；(3) 在 A 股大容量策略中，将 `Rank` 或 `Z-score` 乘以流通市值（或采用 `Integrated Core` 分组市值锚定）可大幅降低小盘冲击与换手率，同时监控 `WR_i` 分布严禁突破 5–10x。 |
| **etf_lof（Smart Beta ETF 指数编制）** | `direct` | 直接指导指数编制规则对比（如基本面指数 vs 质量价值多因子指数）。 | 对标传统基本面指数（如中证基本面 50/120）与等权指数，核查其对尾部成分股与困境股的 `WR_i` 极端值与再平衡冲击。 |
| **Futures（股指期货 / 商品 CTA）** | `adapt_needed` | 股票“市值锚定”对应期货中的“**成交额/持仓量流动性锚定**”。 | 在商品多因子截面策略中，纯等权或纯 Z-score 赋权同样会把重仓押注在低流动性小品种上，引发类似 Exhibit 7 的极端滑点与无法平仓风险；建议以 $\mathrm{ADV}$ 或风险预算×流动性折扣替代纯非价格赋权。 |
