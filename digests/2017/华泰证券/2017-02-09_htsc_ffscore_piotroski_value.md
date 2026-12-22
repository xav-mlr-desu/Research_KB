---
schema_version: '2.0'
doc_id: gh_qp_htsc_ffscore_value_2017
title: 华泰价值选股之 FFScore 模型：比乔斯基选股模型 A 股实证研究
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: 华泰价值选股系列
authors:
- 林晓明
- 王湘
report_date: '2017-02-09'
year: '2017'
publish_date: '2017-02-09'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- convertible_bond
migration_matrix:
  cn_equity: native
  futures_commodity: not_applicable
  futures_index: adapt_needed
  futures_treasury: not_applicable
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- quant_fundamental
- cs_multifactor
- smart_beta_dividend
economic_l1:
- fundamental_quality_growth
- valuation_carry_term
economic_l2:
- profitability_quality
- investment_leverage_solvency
- equity_valuation_ep_bp
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- fundamental_pit
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
- statistical_econometric
- tree_boosting
kb_status: tier1_verified
external_report_ids:
- '3732699'
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2017/华泰证券/2017-02-09_htsc_ffscore_piotroski_value.md
abstract: 华泰证券实证检验 Piotroski (2000) 低市净率 9 指标 FScore 模型在 A 股的表现（2006-04-30 至 2016-04-30），发现其年化 31.57%（夏普 0.78）反而跑输前 20% 低 PB 基准（33.77% / 0.85）；通过剔除无效指标并结合 A 股特征，先后推出 5 指标 FScore（35.25% / 0.88）与华泰低市净率 FFScore 五指标模型（ROE + ΔROE + ΔCATURN + ΔTURN + ΔLEVER），总收益 3685.51%、年化 43.82%、波动 42.68%、夏普 1.03、最大回撤 66.27%，相对中证 500 月度超额年化 22.82%、夏普 1.86、胜率 65.29%。代码审计发现致命 Filter_Stocks 反转过滤（end_date!='2200-01-01'）、ROA2 运算优先级与分母错误、负基数同比除法符号反转、EQ_OFFER 方向错误、pd.cut 丢弃 0 分及笔记本文字与实跑输出严重矛盾等 Bug。
---

# 华泰价值选股之 FFScore 模型：比乔斯基选股模型 A 股实证研究

## 1. 元数据与来源说明

| 字段 | 内容 |
| :--- | :--- |
| 报告标题 | 华泰价值选股之 FFScore 模型：比乔斯基选股模型 A 股实证研究 |
| 作者 | 林晓明（S0570516010001）、王湘（S0570516100001） |
| 机构 | 华泰证券（研究所金工研究） |
| 发布日期 | 2017-02-09（研报回测区间：2006-04-30 至 2016-04-30，不计交易费用，等权配置） |
| 外部报告 ID | `3732699`（对应 `kb.sqlite` 既有记录 `rpt_3732699`，此前无挂载因子卡；相关扩展见广发证券 `rpt_4157757`） |
| 来源仓库 | `hugo2046/QuantsPlaybook`（`commit: 3906182`） |
| PDF 路径 | `track_b/QuantsPlaybook/A-量化基本面/华泰FFScore/20170209-华泰证券-华泰价值选股之FFScore模型：比乔斯基选股模型A股实证研究.pdf`（32 页） |
| 关联代码 | `FFScore.ipynb`（78 cells，额外含随机森林特征筛选与 `SFScore` 6 指标实验） |
| 核验状态 | `tier1_chart_verified`（完整提取 32 页 PDF 文本与图表 6–43，逐行审计 78 个 Notebook Cells 及 HTML 实跑表） |

## 2. 核心逻辑、精确公式与实现口径

### 2.1 Altman Z-Score 困境检验与低 PB 股票池（图表 6–15）

$$Z = 1.2 X_1 + 1.4 X_2 + 3.3 X_3 + 0.6 X_4 + 0.999 X_5$$

其中 $X_1$=营运资本/总资产、$X_2$=留存收益/总资产、$X_3$=EBIT/总资产、$X_4$=总市值/总负债、$X_5$=营收/总资产（$Z<1.81$ 财务困境，$Z>2.675$ 良好）。39 个季度财报（78,100 有效样本）显示：最低 20% PB 层财务困境占比高达 **43.58%**（前 10% 达 **53.85%**），而最高 20% PB 仅 10.59%。剔除负 PB 后五分组（2006-04 至 2016-04）：低 PB（前 20%）年化 **33.77%** / 夏普 **0.85**，次低 20% **33.92%** / 0.82，最高 20% 仅 **17.79%** / 0.44。

### 2.2 FScore（9 指标）→ 精简 5 指标 → 华泰 FFScore 模型演进

**1) 原始 Piotroski 9 指标 FScore**（0/1 二值打分求和，股票池 = 全 A 正 PB 最低 20%）：
$$\text{FScore} = \text{ROA} + \text{CFO} + \Delta\text{ROA} + \text{ACCRUAL} + \Delta\text{LEVER} + \Delta\text{LIQUID} + \text{EQ\_OFFER} + \Delta\text{MARGIN} + \Delta\text{TURN}$$
- 盈利：`ROA = EBIT/AvgAssets > 0`；`CFO = OCF/Assets > 0`；`ΔROA > 0`；`ACCRUAL = CFO - ROA > 0`；
- 杠杆/流动性：`ΔLEVER < 0`（非流动负债/非流动资产同比下降）；`ΔLIQUID > 0`（流动比率同比上升）；`EQ_OFFER`（p.1 摘要写“股本 ≤ 同比股本得 1”，p.12 正文误写“变化为正时得 1”）；
- 运营：`ΔMARGIN > 0`（毛利率同比上升）；`ΔTURN > 0`（总资产周转率同比上升）。

**2) 比乔斯基精简 5 指标 FScore**（剔除表现弱/共线性高的 CFO、ACCRUAL、ΔLIQUID、EQ_OFFER）：
$$\text{FScore}_5 = \text{ROA} + \Delta\text{ROA} + \Delta\text{LEVER} + \Delta\text{MARGIN} + \Delta\text{TURN}$$

**3) 华泰低市净率 FFScore（Five FScore）**：改用归母净利润口径的 ROE 与 ΔROE，并用 $\Delta\text{CATURN}$（流动资产周转率变化）替代与 ΔROE 高度相关的 $\Delta\text{MARGIN}$（相关性 0.649）：
$$\text{FFScore} = \mathbb{I}(\text{ROE}>0) + \mathbb{I}(\Delta\text{ROE}>0) + \mathbb{I}(\Delta\text{CATURN}>0) + \mathbb{I}(\Delta\text{TURN}>0) + \mathbb{I}(\Delta\text{LEVER}<0)$$
月度调仓买入低 PB（前 20%）中 **FFScore = 5** 的股票（每月约 30–50 只，平均月换手率 **31.38%**，前五大行业：房地产 11.07%、基础化工 10.38%、交通运输 10.02%、纺织服装 7.13%、汽车 6.80%）。

### 2.3 研报核心回测结果（2006-04-30 至 2016-04-30，等权、零费率）

| 策略（图表 18 / 30 / 34 / 39） | 总收益率 | 年化收益率 | 年化波动率 | 夏普比率 | 最大回撤 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| 比乔斯基 9 指标 FScore（9 分） | 1453.87% | 31.57% | 40.36% | 0.78 | 69.88% |
| 比乔斯基 5 指标 FScore（5 分） | 1948.57% | 35.25% | 40.05% | 0.88 | 65.53% |
| **华泰 FFScore 模型（5 分）** | **3685.51%** | **43.82%** | **42.68%** | **1.03** | **66.27%** |
| 市净率前 20% 基准 | 1734.82% | 33.77% | 39.96% | 0.85 | 65.44% |
| 沪深 300 指数 | 169.26% | 10.37% | 29.86% | 0.30 | 72.30% |
| **FFScore 相对中证 500 月超额** | **687.45%** | **22.82%** | **11.45%** | **1.86** | **12.09%** |

- 胜率（p.27–28）：相对中证 500 月胜率 **65.29%**（六个牛熊阶段分别为 57.89%、69.23%、71.43%、61.11%、75.00%、80.00%）；日胜率 55.02%、周胜率 61.57%、绝对月胜率 66.12%。
- 市值分层（图表 27）：小市值 Low→High 收益差显著（+0.32%/月），大市值反而为负（-0.18%/月）。
- **PDF 内部勘误**：(a) p.13 正文写 9 指标 FScore `31.85%/40.10%/0.79/66.01%`，与表 18 `31.57%/40.36%/0.78/69.88%` 不一致；(b) p.18 表 24 把 `1 个月` 与 `2 个月` 持有期数据块对调（对比表 21 `All Firms` 即可发现）；(c) p.12 `EQ_OFFER` 符号与 p.1 矛盾；(d) p.20 正文写 `0.006`（表 26 为 `0.0006`）；(e) p.24 条目 2/4 笔误写为 `ΔROA` / `资产周转率`。

### 2.4 QuantsPlaybook 代码逐行审计（发现 10 项致命/严重 Bug）

笔记本将区间改为 `2014-01-01` 至 `2020-12-31`（Cell 20 Markdown 误写 `2012-11-01` 至 `2021-01-31`），并额外用 2010–2013 随机森林选出 6 指标 `SFScore`。HTML 实跑输出（Cell 29 / 43 / 73 / 77）：`FScore(8-9分)+低PB` 年化 **24.70%**（IR 0.116 未年化）、`FFScore(4-5分)+低PB` 年化 **24.42%**、`SFScore(5-6分)+低PB` 年化 **24.80%**（Cell 77 为 **25.13%**），PB 前 20% 基准 **21.88%**（HS300 **10.15%**）。**审计缺陷清单：**

1. **股票池过滤器完全反转（Cell 02 `Filter_Stocks.get_index_component_stocks`）**：`wd.query('end_date != "2200-01-01"')`！聚宽中存续上市股票 `end_date == "2200-01-01"`，用 `!=` 反而**只保留了已退市/终止上市股票**（致命 Bug）。
2. **`ROA2` 运算优先级与分母双重错误（Cell 50 `F13_Score`）**：
   `roa2 = data['total_profit'] + data['financial_expense'] / (data['total_current_assets'] + data['total_current_assets_1']).mean()`
   缺少分子括号（直接把百亿级 `total_profit` 加到比率上！），且分母误用**流动资产 `total_current_assets`** 而非**总资产 `total_assets`**！`SFScore` 直接继承了这个损坏特征。
3. **负基数同比除法符号反转（Cell 03 `FScore` / `FFScore` / `F13_Score`）**：所有增量（`ΔROA`、`ΔROE`、`ΔLEVER`、`ΔLIQUID`、`ΔMARGIN`）都写成 `x / x_4 - 1`！当去年同期 `x_4 < 0` 时（例如扭亏 `-5% → +2%`），算得 `-1.4` 被判为 `0` 分，**恶化 `-2% → -10%` 反而算得 `+4.0` 得 `1` 分！** 必须改用差值 `x - x_4`。
4. **`EQ_OFFER` 符号反向（Cell 03 `FScore`）**：`paidin_capital / paidin_capital_4 - 1` 后接 `sign(x > 0)`，导致**增发扩股反而得 1 分**（照搬了 PDF p.12 笔误，违背 Piotroski 原意与 p.1 摘要）。
5. **`.mean()` 单行轴操作语义混乱（Cell 03 & 50）**：`(data['total_assets'] + data['total_assets_1']).mean()` 对单行 DataFrame 按默认 `axis=0` 求均值，实际结果仍是 **2×资产之和**（而非除以 2），虽在同比比值中约消，但作为水平值或遇 NaN 即出错。
6. **`pd.cut` 左开区间丢弃 0 分与高分放宽（Cells 21, 36, 68）**：`alphalens` 使用左开右闭 `bins=[0,1,7,9]` / `[0,3,5]` / `[0,4,6]`，导致 **得分 = 0 的股票全部变成 NaN 被丢弃**（输出分别丢弃 `0.6%`/`3.6%`/`4.2%`），且 FFScore 高组实际为 `4–5 分`（PDF 为仅取 `5 分`）。
7. **信息比率未年化 + 百分比错标（Cell 02 `information_ratio` & 多处 `.style.format`）**：`np.mean / np.std` 未乘 $\sqrt{12}$；表格把 Sharpe、IR 全以 `{:.2%}` 格式化。
8. **字段与频率不一致（Cell 03）**：`FFScore` 中 `caturn` 使用 `operating_revenue` 而 `turn` 使用 `total_operating_revenue`；`FScore` 中 `CFO` 使用未年化单季经营现金流除以总资产，存在显著季节性偏差。
9. **Markdown 文字与实跑表严重矛盾**：Cell 27 文字称 `FScore 14.65% vs 低PB 14.69%`，Cell 29 表格实为 `24.70% vs 21.88%`；Cell 41 文字称 `18.09%`，Cell 43 实为 `24.42%`；Cell 75 文字称 FFScore 优于 FScore，而 Cell 77 表格实为 `24.42% < 24.70%`！
10. **PDF 未纳入交易成本且无退市真实损失建模**：退市股收益设为 `0`，且 2006–2016 小市值低 PB 顺风极强（详见图表 27）。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：FFScore 五指标是极其经典的**价值陷阱过滤器（Value-Trap Filter）**，可直接作为低估值/红利策略或中证 500/1000 指增中的 PIT 基本面质量打分。落地前必须修复 4 项关键口径：(1) 使用 `report_type` 严格按公告日 PIT 的 **TTM 流量数据**（消除单季现金流季节性）并保持活跃股池 `end_date == "2200-01-01"`；(2) 所有同比变化改用**差值** `x_t - x_{t-4}`（防止负基数翻转）；(3) 若保留 `EQ_OFFER`，修正为 $\mathbb{I}(\text{shares}_t \le \text{shares}_{t-4})$；(4) 增加行业中性化（原始组合高度集中于地产/化工/交运等重资产低 PB 行业，2021–2024 地产下行周期暴露极高）并纳入双边交易成本（月均换手 31%）。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：不适用（公司财报质量评分无商品/国债对应物）。
  - **可用 500ms 五档快照近似替代 L3**：不适用。
  - **依赖逐笔委托无法直接复现**：无；可向 **`convertible_bond`**（低价偏债转债信用违约陷阱排雷）与 **`futures_index` / `etf_lof`**（红利/低波价值 ETF 成分股加权质量得分）迁移。
- **高频做市/执行 (`hft_maker`)**：不适用。
- **可直接落地的候选因子/信号表达式清单**：
  1. `ffscore_pit = (roe_ttm > 0) + (roe_ttm - lag4(roe_ttm) > 0) + (caturn_ttm - lag4(caturn_ttm) > 0) + (turn_ttm - lag4(turn_ttm) > 0) + (lt_lever - lag4(lt_lever) < 0)`（修正差值与 TTM 口径）
  2. `low_pb_ffscore_sig = (pb > 0) & (rank_pct(pb) <= 0.20) & (ffscore_pit == 5)`
  3. `fscore_9_pit = ffscore_fix_9`（修复 `EQ_OFFER = (shares <= lag4(shares))` 与全差值同比后）
  4. `altman_z = 1.2*(wc/ta) + 1.4*(re/ta) + 3.3*(ebit/ta) + 0.6*(mcap/tl) + 0.999*(rev/ta)`（财务困境排雷底线）
