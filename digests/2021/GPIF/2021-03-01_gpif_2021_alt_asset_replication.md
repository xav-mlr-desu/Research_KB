---
schema_version: '2.0'
doc_id: gpif_2021_alt_asset_replication
title: Alternative Asset Replication Using Exchange-Traded Assets
source_type: academic_paper
institution: GPIF
institution_type: buy_side_quant
source_channel: GPIF Commissioned Research Report
series: Commissioned Research
authors:
- Nomura Research Institute, Ltd. (NRI)
report_date: '2021-03-01'
year: '2021'
publish_date: '2021-03-01'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- fund_public_private
- equity
- multi_asset
applicable_assets:
- fund_public_private
- equity
- etf_lof
- multi_asset
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: not_applicable
  futures_index: not_applicable
  futures_treasury: not_applicable
  etf_lof: adapt_needed
  convertible_bond: not_applicable
  options: not_applicable
research_domain: asset_allocation_fof
strategy_tracks:
- quant_fundamental
- fof_fund_selection
- cs_multifactor
economic_l1:
- valuation_carry_term
- volatility_higher_moments
- ml_composite_meta
economic_l2:
- equity_valuation_ep_bp
- realized_vol_idiosyncratic
- multi_factor_combiner
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- fundamental_pit
- price_daily_ohlcv
- etf_iopv_pcf_fund_nav
reproducibility: needs_feature_eng
methodology:
- cross_sectional_sorting
- statistical_econometric
- closed_form_formula
kb_status: tier1_verified
external_report_ids:
- GPIF:COMM_2021_ALT_REPLICATION
source_url: https://www.gpif.go.jp/en/investment/research/commission.html
digest_rel_path: digests/2021/GPIF/2021-03-01_gpif_2021_alt_asset_replication.md
abstract: 野村综合研究所（NRI）受 GPIF 委托完成另类资产（重点为私募股权 PE）上市资产复制、费用合理性与绩效去平滑/风险量化专题研究（共 50 页幻灯片报告）。核心结论：（1）行业调研显示仅 6.3% 受访者实盘采用 PE 复制，66.7% 认为可用于待缴资本（capital call）过渡期停泊与扩容；（2）实证模拟“美国上市、市值≥1500 万美元、流动性达标、EV/EBITDA 最低五分位、月度 200bps 定投”的复制组合（2000-03 至 2019-12/2020 初），年化均值 13.06%、波动率 21.30%、夏普 0.45，长期追踪经去平滑处理的 Cambridge Associates 美国并购 PE 指数（13.21%、17.60%、夏普 0.56）；（3）梳理 LN-PME、PME+、Modified PME 与 Direct Alpha 数学演进及典型算例；（4）去平滑修正自相关后，Cambridge Associates PE 年化波动率由 10.3% 上修至 17.6%（lag-3），Preqin 由 8.97% 上修至 15.7%（lag-4）；（5）PE 同年份基金横截面波动率（CSV）高达 17.4% p.a.（与指数时序波动相当），凸显管理人筛选 α 至关重要。报告同时提示无杠杆/无费用复制与费用比较口径偏差等局限。
---

# Alternative Asset Replication Using Exchange-Traded Assets

## 1. 元数据与来源说明

- **标题**：Alternative Asset Replication Using Exchange-Traded Assets
- **委托与承研方**：由 GPIF（日本政府养老投资基金）于 2020-03-19 委托 **Nomura Research Institute, Ltd. (NRI)**（Financial Technology Solution Division, Digital Financial Business Planning Department I）编写
- **机构归属**：`GPIF`（`buy_side_quant`）
- **版本与日期**：封面印刷日期 **March 2021**（`2021-03-01`，共 50 页幻灯片；注：PDF 元数据创建 `2021-04-02`、修改 `2021-04-15`，GPIF 官网上线参考日期 `2021-04-20`）
- **来源链接**：<https://www.gpif.go.jp/en/investment/research/commission.html>
- **外部编号**：`GPIF:COMM_2021_ALT_REPLICATION`
- **核验方式**：全文 50 页提取文本逐页通读，并用视觉图像核验关键图表页（p.1 封面、p.37 复制净值曲线区间、p.38–39 费用阶梯图、p.44–45 CSV 柱状图与年份曲线）。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 两类另类复制范式与低 EV/EBITDA 公司级复制流程（Slides 14–16, 35）

报告区分 **Top-down（收益复制，最小化跟踪误差）** 与 **Bottom-up（策略复制，模拟底层持仓特征）**，后者细分为 **Company-level（单股筛选，参考 Stafford 2017）** 与 **Index-weight（SMID 指数按规模/行业/Debt-to-EV 再加权，参考 L'Her et al. 2018）**。

**Analysis 1 公司级复制构造口径（Slide 35, p.36/50）**：
1. 数据源：Quandl（Sharadar 美股行情 + Core US Fundamentals 财务数据）。
2. CRSP 流动性与资格过滤：
   - 总部位于美国且在 NYSE / NASDAQ / NYSEMKT / NYSEARCA 上市；
   - 市值 $\ge \$15\text{mn}$；
   - 上季度无连续 $\ge 10$ 个无成交日；
   - 过去 125 日日均成交额 $> 0.008\% \times \text{流通市值}$。
3. 基本面价值筛选：**EV/EBITDA 处于全样本最低五分位（bottom quintile）**。
4. 建仓执行：**月度定投 200bps 增量**，按市值加权合成组合净值，对标去平滑后的 Cambridge Associates PE Index (US Buyout)。

### 2.2 私募股权绝对与相对绩效度量：IRR → LN-PME → Direct Alpha（Slides 22–28）

1. **IRR（GIPS 2010 标准，Slide 24）**：求解贴现率 $r$ 使现金流与期末残值匹配：
   $$NAV = \sum_{i=0}^{N-1} \frac{C_i}{(1+r)^i}$$
   缺陷：隐含按 IRR 再投资假设，且混淆“年份效应（vintage effect / 市场 Beta）”与真实 Alpha。
2. **LN-PME（Long-Nickels, 1996，Slides 25–26）**：将基金出资/分配按同期基准点位 $I(t)$ 折算为基准份额买卖，比较期末残值 IRR 差。**算术缺陷**：当 PE 基金大幅跑赢下跌基准时，假设基准份额可跌为负数，导致假设残值 $NAV_{\text{hyp}} < 0$ 而无法求 IRR（如 Slide 26 算例中残值 `-330`）。后续 PME+（Rouvinez 2003）与 Modified PME（Cambridge Associates 2013）通过调整分配系数消除负残值。
3. **Direct Alpha 法（Gredil et al., 2014，Slides 27–28）**：设总瞬时收益 $r(t) = \beta(t) + \alpha$，用基准指数累计涨幅 $I(t_n)/I(t_i) = \exp(\int_{t_i}^{t_n}\beta(t)dt)$ 直接折现各笔现金流，求解方程中的等价 IRR $a$：
   $$NAV_{t_n} = \sum_{i=0}^{n} c_{t_i}\frac{I(t_n)}{I(t_i)}(1+a)^{t_n - t_i}, \qquad \alpha = \ln(1+a)$$
   *(注：按 Slide 25/27 同一现金流算例，LN-PME 给出超额收益 **3.84%**，Direct Alpha 给出精准连续复合超额 **3.87%**。)*

### 2.3 估值平滑修正（Unsmoothing）与横截面波动率（CSV）（Slides 39–43）

- **去平滑（Okunev-White 滞后 $\tau$ 阶自相关剔除，Slide 39）**：常规 Geltner-Ross-Zisler 仅剔除 1 季自相关（lag-1），但实测 PE 指数在多季均存在显著正自相关，因此采用 Okunev-White 多阶自相关去除法（注：原文幻灯片未印出具体迭代公式，仅给出实测自相关系数与参考引文 SSRN:460641）。
- **横截面波动率（Cross-Sectional Volatility, CSV，Slides 42–43）**：度量同年份（same-vintage）PE 基金群体内部回报离散度（排除 `IRR > 200%` 或 `IRR < -33%` 离群值），刻画管理人筛选风险（manager-selection risk）。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 外部专家访谈核心统计（Slides 11–31）

样本结构：资产所有者 : 传统资管 : 学者与数据商 ≈ 20:40:40；日本 : 海外 ≈ 35:65。
- **Q1 实盘是否使用复制方法**：Yes **6.3%** / No **93.8%**（反对原因：回测波动过大、难以区别于普通股票）。
- **Q2 复制方法潜在用途**：应积极使用 **66.7%**（主要为待缴资本停泊与扩容）/ 实际不可用 **33.3%**。
- **Q3 管理费问题**：GP 供不应求导致 LP 缺乏议价权 **50.0%**、费率不随 AUM 递减 **25.0%**、绩效费对 Beta 同样收费 **25.0%**。
- **Q4 常用绩效指标**：IRR/TVPI **51.6%** / PME 及其衍生模型 **48.4%**。
- **Q5 常用 PE 指数**：Cambridge Associates **42.9%**、Burgiss **19.0%**、Preqin **19.0%**、State Street **14.3%**、PitchBook **4.8%**。
- **Q6 日本 PE 市场短板**：规模过小（2015–20 年份约 ¥3.1tn，不足全球 1%）**44.4%**、数据匮乏 **33.3%**、公允价值会计（FVA）普及缓慢 **22.2%**。

### 3.2 四项定量分析核心结果（Slides 35–44，**原文表格与高清图表精确值**）

**Analysis 1 — 复制组合 vs 去平滑 PE 指数（视觉核验曲线跨度：2000-03 至 2019-12/2020 初，Slide 36）**：

| 组合 | 平均年化收益 | 年化波动率 | 无风险利率 (10Y UST) | 夏普比率 |
|---|---:|---:|---:|---:|
| 低 EV/EBITDA 复制组合 | **13.06%** | **21.30%** | 3.39% | **0.45** |
| Cambridge Associates PE (US Buyout, 去平滑) | **13.21%** | **17.60%** | 3.39% | **0.56** |

*(曲线在 2003–2006 年显著偏离指数，反映公开市场高波动特性。)*

**Analysis 2 — 标准 2/20（8% hurdle + catch-up）费用对比（Slides 37–38）**：
- 历史 PE 并购基金平均年化总费用约 **5.7%**（引自 McKinsey 2017），对应约 ~13% 长期平均回报处于模拟净收益折线上；对比公募主动管理基金平均信托费：日本债 0.34%（预期净收益 0.26%）、日本股 1.68%（3.92%）、海外债 1.07%（1.53%）、海外股 1.82%（5.38%）、全球基建 1.88%（3.61%）、美国 REIT 1.62%（4.1%）、全球 REIT 1.62%（5.26%）、商品 1.93%（1.18%）。

**Analysis 3 — PE 指数自相关系数与去平滑修正（Slides 39–40）**：

| 指数 | Lag 1 | Lag 2 | Lag 3 | Lag 4 | Lag 5 | 原始几何收益 (波动率) | 去平滑修正收益 (波动率) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Cambridge Associates (US Buyout)** | 0.342\* | 0.287\* | 0.124\* | 0.063 | 0.002 | 13.6% (**10.3%**) | (13.2%) (**17.6%**, lag-3) |
| **Preqin Quarterly (Buyout)** | 0.490\* | 0.387\* | 0.091\* | 0.129\* | -0.045 | 11.2% (**8.97%**) | (10.7%) (**15.7%**, lag-4) |

*(对照 GPIF 同期传统资产已实现波动率：日本债 2.56%、海外债 11.87%、日本股 23.14%、海外股 24.85%。修正后 PE 真实波动率与公募股票量级接近，破除“低波动幻觉”！)*

**Analysis 4 — 横截面波动率 CSV（1993–2017 年份，Slides 43–44）**：
- 北美并购 PE 基金同年份 CSV 均值高达 **17.4% p.a.**（意味着 ±1σ 区间覆盖约 ±17.4%，与 PE 指数本身 ~18% 的时序波动几乎持平！）。
- Slide 44 图表（Cambridge Associates, Jul 2008–Jun 2018）显示中位数至前 5% 分位离散度：传统主动多头均值仅 **3.3%**（如美大盘价值 2.8%、美小盘价值 3.4%、核心债 1.8%），而另类资产均值高达 **16.5%**（全球 PE **21.2%**, n=547；全球 VC **33.3%**, n=337；全球地产 **15.2%**, n=261；对冲基金 **7.5%**, n=467）。

### 3.3 审计警示与原文瑕疵

1. **复制回测缺失关键摩擦与杠杆差异**：与 Stafford (2017) 原论文加入“自制杠杆（homemade leverage）”与“持有至到期会计”不同，NRI 的 Analysis 1 **未加杠杆、未扣交易成本/管理费/冲击成本**，且未明确展示 `2000–2020` 样本内外是否含幸存者偏差（依赖 Sharadar 美股库）。
2. **费率合理性对比存在“苹果比橘子”偏差（Slide 38）**：横向对比的其他资产采用**前瞻预期净收益（GPIF/JPMorgan）与公募基金信托费**，而 PE 采用**1993–2017 历史实现收益（Preqin）与 McKinsey 估算费率 5.7%**，时间与预期口径均不一致，直接得出“PE 费率合理”结论偏草率。
3. **方法细节缺省**：幻灯片报告未印出 Okunev-White 多阶去平滑矩阵方程、未披露 Analysis 1 月度 200bps 定投满仓后的再平衡与现金管理规则、亦未披露受访者总样本量 $N$（`6.3% / 93.8%` 暗示 $N \approx 16$ 人，样本较小！）。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Ashare_LFT（A 股低频 / FOF / 基金评价）** | `adapt_needed` | 低 `EV/EBITDA` 价值选股仅需 A 股 PIT 财报（EBITDA、总市值、净负债）与日频流动性指标，**完全可行**；FOF 去平滑分析仅需季度/月度私募或固收+产品净值序列，无需高频数据。 | **两大可落地模块**：(1) **低波幻觉修正（Okunev-White 去平滑）**：直接应用于评估 A 股私募量化/固收+/非标估值型产品时，严禁直接用原始低波动率计算夏普或风险平价权重，务必先测算 lag 1–4 阶自相关并去平滑上修波动率；(2) **Direct Alpha 与 CSV 风险监控**：在 FOF 选基与私募池管理中，用 `Direct Alpha` 替代简单 IRR 剔除市场年份 Beta，用同策略 `CSV` 量化管理人筛选风险。 |
| **etf_lof（指数复制 / 风格 Smart Beta）** | `adapt_needed` | 可借鉴“流动小中盘 + 低 EV/EBITDA + 规模/行业/Debt-to-EV 再加权”框架构建可交易现金替代池。 | 国内无成熟 PE 指数供直接跟踪，但“低 EV/EBITDA + 流动性过滤”可作为深度价值风格 Smart Beta 备选因子与传统 PB/PE 因子正交对比。 |
| **Futures / hft_maker** | `not_applicable` | 私募股权复制与另类费用/估值去平滑研究与期货 CTA 或高频做市无直接映射。 | 不适用。 |
