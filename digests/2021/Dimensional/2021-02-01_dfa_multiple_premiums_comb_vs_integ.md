---
schema_version: '2.0'
doc_id: dfa_multiple_premiums_comb_vs_integ
title: 'Pursuing Multiple Premiums: Combination vs. Integration'
source_type: academic_paper
institution: Dimensional
institution_type: buy_side_quant
source_channel: Dimensional Research Insights
series: Dimensional Research Paper
authors:
- Wei Dai
- Namiko Saito
- Stephen Watson
report_date: '2021-02-01'
year: '2021'
publish_date: '2021-02-01'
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
- quant_fundamental
economic_l1:
- ml_composite_meta
- fundamental_quality_growth
- valuation_carry_term
economic_l2:
- multi_factor_combiner
- profitability_quality
- equity_valuation_ep_bp
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- price_daily_ohlcv
- fundamental_pit
reproducibility: ready_formula
methodology:
- cross_sectional_sorting
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- DFA:MULTIPLE_PREMIUMS_COMB_INTEG
source_url: https://www.dimensional.com/us-en/insights/d360-you-want-the-size-value-and-profitability-premiums-but-how-ce
digest_rel_path: digests/2021/Dimensional/2021-02-01_dfa_multiple_premiums_comb_vs_integ.md
abstract: 论文以美国股票市场（1974-07 至 2019-12，CRSP+Compustat）为样本，在严格对齐长期平均超额收益（月均 ~1.1% vs 市场 1.0%）的受控实验下，对比三种同时捕捉规模（Size）、价值（Value，P/B）与盈利能力（Profitability）溢价的组合架构：(1) 市场+单因子拼盘（25% 市场 + 25% 小盘 + 25% 价值 + 25% 高盈利）；(2) 市场+卫星拼盘（75% 市场 + 25% 小盘价值高盈利交集）；(3) 集成核心（Integrated Core，全市场三维独立排序交集按市值加权并施加渐进倍率倾斜）。研究揭示，单看汇总特征（均值市值 ~$200B、P/B 2.5–3.0、盈利能力 ~0.4）极易掩盖因子间的负向交互——小盘和深度价值股天然盈利偏弱，导致“单因子拼盘”在大盘股中出现价值高盈利权重比（0.82）反而低于成长高盈利（0.89）的荒谬抵消，且 31% 权重超配 3–5 倍；“市场+卫星”呈极端哑铃分布（72% 低于 1x、28% 高于 7x），并将小盘权重堆高至 32.3%（4.12x 市场）。相比之下，Integrated Core 在大/小盘内均实现均衡单调倾斜，全部持仓权重比均严格控制在 (0, 3] 内，年化跟踪误差最低（2.1% vs 3.0% / 2.6%），超额 t 值最高（3.5 vs 2.5 / 3.3），基于 10,000 次联合自助法的跑赢市场概率全期限领先（5 年期 84% vs 79% / 82%），且底层年化单边换手率最低（18% vs 26% / 21%，拼盘另增 5–7% 月度子组合再平衡换手）。
---

# Pursuing Multiple Premiums: Combination vs. Integration

## 1. 元数据与来源说明

- **标题**：Pursuing Multiple Premiums: Combination vs. Integration
- **作者**：Wei Dai、Namiko Saito、Stephen Watson（均隶属 Dimensional Fund Advisors；致谢 Marco Di Maggio, Robert Novy-Marx, Savina Rizova, Marlena Lee, Bhanu Singh）
- **机构归属**：`Dimensional`（`buy_side_quant`）
- **日期核验**：首页印刷日期为 **`February 2021`**（按规范取 `2021-02-01`），PDF 元数据 `creationDate` 为 `2021-03-04`（共 17 页，含 11 页正文与图表、2 页附录与文献、4 页合规披露）。
- **来源链接**：<https://www.dimensional.com/us-en/insights/d360-you-want-the-size-value-and-profitability-premiums-but-how-ce>
- **核验方式**：全文 17 页提取文本逐段精读，并高清渲染视觉核验 Page 10（Exhibit 3 细分象限权重矩阵 + Exhibit 4 个股权重比分布）和 Page 11（Exhibit 5 绩效汇总 + Exhibit 6 跑赢概率柱状图 + Exhibit 7 换手率表）。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 三大核心指标与样本口径（Appendix, PDF Page 12）

- **股票池**：美国全部普通股，剔除 REITs、tracking stocks 与 investment companies（Exhibit 3 分组展示中进一步剔除公用事业及缺少 P/B 或盈利数据标的）。
- **规模（Size）**：流通总市值；大盘定义约为前 92% 市值，小盘约为底部 8% 市值。
- **相对价格（Value）**：市净率 $P/B$（越小越偏向价值）。
- **盈利能力（Profitability）**：
  $$\mathrm{OP}_{i,t} = \frac{\mathrm{OIBDA}_{i,t} - \mathrm{InterestExpense}_{i,t}}{\mathrm{BE}_{i,t}} \tag{1}$$
  即折旧摊销前营业利润（Operating Income Before Depreciation and Amortization）扣除利息支出后除以账面净资产。
- **再平衡频率**：各底层组合及 Integrated Core 均每半年再平衡一次（6 月末与 12 月末）；两类拼盘策略的子组合间目标权重**每月再平衡一次**。

### 2.2 三种多因子组合架构设计

| 策略架构 | 权重构建规则 |
|---|---|
| **Market-plus-Single-Factors Combination** | 25% 全市场 + 25% 小盘（底部 8% 市值加权） + 25% 全市场价值（P/B 最低 30% 市值加权） + 25% 全市场高盈利（OP 最高 30% 市值加权）。 |
| **Market-plus-Satellite Combination** | 75% 全市场 + 25% “小盘价值高盈利卫星”。卫星构造：小盘内按 P/B 与 OP 独立五分位排序交叉得 25 格（行从上至下 P/B 降序、列从左至右 OP 升序），取对角线以下 **10 个**“低 P/B + 高 OP”下三角格子按市值加权。 |
| **Integrated Core** | 全市场按市值、P/B、OP 进行**三维独立排序交集分组**；组内保持市值加权，组间乘以沿“小市值、低 P/B、高 OP”方向**渐进递增的倍率乘数**（multiplier），自然吸收因子交互并保留价格自适应再平衡效应。 |

*注：两类拼盘的配比参数均经选择，以保证三种策略在 1974-07 至 2019-12 实现相近的长期月均收益（~1.1%），形成“同收益目标、比风险/持仓/成本”的受控比较。*

### 2.3 跑赢概率联合自助法（Bootstrap, Exhibit 6）

采用 Fama & French (2018) 方法处理未知预期收益不确定性，对策略与市场月度收益序列进行 **10,000 次联合自助抽样**（joint bootstrap），统计在 1 年、3 年、5 年持有期内策略年化复合收益率严格高于市场的路径占比。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 汇总特征的“障眼法”（Exhibit 2，2019-12-31，原文精确表值）

| 指标 | Market | Single-Factors | Satellite | Integrated Core |
|---|---:|---:|---:|---:|
| 加权平均市值（$M） | 256,741 | 226,804 | 193,127 | 193,675 |
| 汇总 P/B | 3.6 | 2.7 | 2.5 | 3.0 |
| 加权平均盈利能力 | 0.42 | 0.41 | 0.39 | 0.41 |

*洞察：表面上看三者盈利能力均值均略低于市场（0.42），似乎“没有暴露盈利因子”，实则是因为小盘与深度价值股本身盈利偏弱，加入盈利因子实质是将原本更低的盈利均值抬升至接近市场水平。*

### 3.2 细分象限持仓与权重比（Exhibit 3 & 4，渲染核验自 PDF Page 10，精确图值）

**Exhibit 3（相对市场权重比 $w^{\mathrm{strat}} / w^{\mathrm{mkt}}$，2019-12-31）**：

| 象限 | 市场权重 | Single-Factors | Satellite | Integrated Core |
|---|---:|---:|---:|---:|
| **Large Cap（整体）** | 92.2% | 0.76x (69.8%) | 0.73x (67.7%) | **0.93x (85.5%)** |
| — LG / Low Prof | 10.7% | 0.24x (2.6%) | 0.73x (7.9%) | **0.61x (6.5%)** |
| — LG / High Prof | 35.5% | **0.89x** (31.7%) | 0.73x (26.1%) | **0.89x** (31.5%) |
| — LV / Low Prof | 36.6% | 0.76x (27.7%) | 0.73x (26.9%) | **0.94x** (34.3%) |
| — LV / High Prof | 9.4% | **0.82x** (7.7%) | 0.73x (6.9%) | **1.42x** (13.3%) |
| **Small Cap（整体）** | 7.8% | **3.86x** (30.2%) | **4.12x** (32.3%) | **1.85x** (14.5%) |
| — SG / Low Prof | 1.8% | 3.36x (6.0%) | 0.73x (1.3%) | 1.08x (1.9%) |
| — SG / High Prof | 2.1% | 3.70x (7.9%) | 3.74x (8.0%) | 1.87x (4.0%) |
| — SV / Low Prof | 2.1% | 4.14x (8.9%) | 4.55x (9.7%) | 2.12x (4.5%) |
| — SV / High Prof | 1.8% | 4.20x (7.4%) | **7.49x** (13.2%) | 2.26x (4.0%) |

**关键结构缺陷揭示**：
- Single-Factors 在大盘股中 **`LV / High Prof` 仅 0.82x，竟低于 `LG / High Prof` 的 0.89x**（因子相互抵消）；且将低预期收益的 `SG / Low Prof` 超配至 `3.36x`。
- Satellite 完全放弃大盘选股（四格全为 `0.73x`），被迫将全部 13.2%（`7.49x`）重注于仅占市场 1.8% 的 `SV / High Prof` 窄池，逼近 Integrated Core 全部小盘仓位（14.5%）。

**Exhibit 4（个股权重比分布，2019-12-31，精确图值）**：
- **Single-Factors**：`(0,1]` 10%、`(1,2]` 57%、`(2,3]` 1%、`(3,5]` **31%**、`(5,7]` **1%**、`(7,10]` 0%。
- **Satellite**（极端哑铃）：`(0,1]` **72%**、`(7,10]` **28%**，中间完全空白。
- **Integrated Core**（平滑可控）：`(0,1]` **40%**、`(1,2]` **45%**、`(2,3]` **15%**，没有任何个股超配超过 3 倍。

### 3.3 历史绩效、跑赢概率与换手率（Exhibits 5, 6, 7，精确表值/图值）

| 指标（1974-07 – 2019-12） | Market | Single-Factors | Satellite | Integrated Core |
|---|---:|---:|---:|---:|
| 年化复合收益（%） | 11.8 | 12.9 | 13.2 | 13.0 |
| 年化波动率（%） | 15.5 | 16.3 | 15.9 | **15.7** |
| 月均收益（%） | 1.0 | 1.1 | 1.1 | 1.1 |
| **vs Market t 统计量** | — | 2.5 | 3.3 | **3.5** |
| **年化跟踪误差（%）** | — | 3.0 | 2.6 | **2.1** |
| **跑赢市场概率：1 年（Exh. 6）** | — | 64% | 67% | **68%** |
| **跑赢市场概率：3 年（Exh. 6）** | — | 73% | 77% | **79%** |
| **跑赢市场概率：5 年（Exh. 6）** | — | 79% | 82% | **84%** |
| **底层年化单边换手率（Exh. 7）** | — | 26% | 21% | **18%** |
| **子组合间月度再平衡额外换手** | — | **+7%** | **+5%** | **0%** |

*注：Single-Factors 中小盘组件自身年化单边换手 31%（占总换手 30%）；Satellite 中小盘价值高盈利卫星自身年化单边换手高达 **64%**（贡献超 3/4 总换手）。*

### 3.4 审计警示

- **费前毛收益与隐藏参数**：全部模拟均为**零费用、零滑点毛收益**（gross returns），实际交易成本差异（尤其小盘 64% 换手 vs 大盘自然再平衡）会进一步扩大 Integrated Core 优势；但同时论文**未公开 Integrated Core 具体的三维排序格数（如 3×3×3 或 4×4×4）及倍率乘数矩阵数值**，复现时需按目标跟踪误差与因子暴露自行校准。
- **排版小笔误**：正文结论节序号误标为 `4. Conclusion`（紧接 `5. Real-World Considerations` 之后）。
- **利益披露**：Fama 与 French 为 Dimensional 董事会成员/顾问；本文结论亦天然支持 Dimensional 主打的 Core Equity 产品形态。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Ashare_LFT（A 股多因子 / 指增 / Smart Beta）** | `direct` | 仅需日频自由流通市值、账面净资产（B/M 或 P/B）、营业利润与利息支出（PIT 财报），**零数据障碍**；需自行校准分组倍率乘数。 | **极高参考价值**：(1) 对多风格 FOF 或券商常见的“小盘 ETF + 价值 ETF + 红利/质量 ETF”拼盘方案敲响警钟——直接拼盘会产生隐性因子抵消、30% 以上高额权重比及 5–7%/年的额外再平衡换手磨损；(2) 在 A 股低频多因子组合中，可优先采用“市值×价值×盈利三维分组 + 组内市值加权 + 渐进倍率乘数”作为透明且极低换手的 Smart Beta 基座，避免黑盒二次规划对小盘噪声过拟合；(3) 牢记汇总均值陷阱，归因必须下钻至二维/三维交叉象限。 |
| **etf_lof（ETF 组合与 Smart Beta 产品设计）** | `direct` | 适用于设计“集成式宽基增强 ETF”替代多只单因子 Smart Beta 组合。 | 在宽基基准（如中证800/中证A500）内部直接集成多溢价倾斜可显著降低跟踪误差与申赎冲击成本。 |
| **Futures（股指/商品期货）** | `adapt_needed` | 股票基本面三因子不直接用于商品，但“**多信号集成优于单信号子策略简单等权拼盘**”的思想通用。 | 在多因子 CTA 中检验截面动量、展期 Carry、库存三因子时，避免“先各跑 1/3 资金再相加”导致的反向对冲与重复交易手续费，优先在信号层/目标仓位层做净额集成并控制单品种权重倍率上限。 |
