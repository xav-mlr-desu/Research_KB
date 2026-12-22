---
schema_version: '2.0'
doc_id: pdf_htsc_factor_cyc02_clock_2018
title: 周期视角下的因子投资时钟——华泰因子周期研究系列之二
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券金融工程研究
series: 华泰因子周期研究系列之二
authors:
- 林晓明
- 刘志成
report_date: '2018-10-11'
year: '2018'
publish_date: '2018-10-11'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
- multi_asset
applicable_assets:
- equity
- etf_lof
- futures_index
- fund_public_private
migration_matrix:
  cn_equity: native
  futures_commodity: not_applicable
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: sector_style_rotation
strategy_tracks:
- macro_cycle_clock
- cs_multifactor
- industry_rotation
economic_l1:
- macro_cross_asset
- fundamental_quality_growth
economic_l2:
- growth_inflation_credit
- style_risk_beta
- profitability_quality
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- price_daily_ohlcv
- fundamental_pit
- rates_macro_indicators
reproducibility: needs_feature_eng
methodology:
- statistical_econometric
- signal_processing
- cross_sectional_sorting
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- '2232037'
source_url: https://github.com/industry-report/huatai-finengi-report
digest_rel_path: digests/2018/华泰证券/2018-10-11_htsc_factor_cyc02_investment_clock.md
abstract: 华泰金工基于CRB综合商品指数抽取的基钦（42个月）、朱格拉（100个月）、库兹涅茨（200个月）三周期框架，考察A股多因子模型中70个因子的相关性距离结构（MDS降维筛选出23个核心因子）及各大类风格因子在不同宏观周期环境下的长周期表现。研究提出以库兹涅茨周期刻画经济增长（验证对象为万得全A除金融石化PB/PE估算的实时ROE与1年期国债利率）、以朱格拉周期辅助刻画流动性（验证对象为全市场PB中位数），构建“经济增长×流动性”四象限因子投资时钟：经济增长期偏好大市值与价值，经济衰退期偏好小市值、反转与杠杆，流动性趋紧期偏好成长，除衰退&宽松外其余三象限质量因子均占优，而换手率（turn_1m）与波动率（std_1m）穿越周期建议长期配置。报告同时给出2001-04至2018-10的7段A股历史时钟轮动划分，并判定2016-09至报告日处于第一象限（经济增长&流动性趋紧），附70因子完整计算公式表。注：本文以定性归因与周期图形对照为主，未报告风格轮动组合的回测年化收益/夏普/IC等量化业绩指标。
---

# 周期视角下的因子投资时钟——华泰因子周期研究系列之二

## 1. 元数据与来源说明

- **报告标题**：周期视角下的因子投资时钟（副标题：华泰因子周期研究系列之二）
- **作者**：林晓明（S0570516010001）、刘志成（S0570518080005）
- **机构**：华泰证券研究所（金工研究/深度研究）
- **报告日期**：`2018-10-11`（外部报告编号：`2232037`，与归档库 `rpt_2232037` 重叠）
- **原始 PDF**：`track_b/huatai-finengi-report/【华泰金工】因子周期2：周期视角下的因子投资时钟20181011.pdf`（共 24 页）
- **来源仓库**：`https://github.com/industry-report/huatai-finengi-report`
- **核验方式**：全文 `pdftotext -layout` 提取 + 第 20 页图表 28（四象限因子投资时钟）`page_image` 视觉核验；完整核对图表 1–30（含第 23 页因子计算表）。
- **前置关联**：系列之一《华泰因子周期系列研究之一——因子收益率的周期性初探》（去趋势后单因子累积收益率经 FFT/MUSIC 检出 80–90 个月与 ~200 个月周期）。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 系统三周期与宏观代理映射（p.5–6、p.10–12）

- **周期基元**：采用 **CRB 综合商品指数**分解出三个系统级别周期：基钦周期（**42 个月**）、朱格拉周期（**100 个月**）、库兹涅茨周期（**200 个月**）。*注：高斯滤波窗宽与相位边界处理未在本文列示。*
- **核心传导逻辑**：企业盈利（微观经营活动水平）是经济系统核心变量；盈利上升→信贷需求增加→资金从金融资产流向生产流通领域→利率与物价上行→金融资产必要回报率抬升、估值承压；反之盈利下行→利率下滑→估值扩张、风险偏好上升。
- **实时全市场 ROE 估算指标**（图表 9–10，p.10–11）：
  $$\widehat{\text{ROE}}_t = \frac{\text{PB}_t^{\text{WindAllA\_exFinPetro}}}{\text{PE}_t^{\text{WindAllA\_exFinPetro}}}$$
  剔除金融与石油石化以防止大体量权重掩盖实体盈利波动；相较于一年四次的财报更新，该指标随市场估值变化连续滚动。图表 9 显示估算 ROE 与 1 年期国债收益率同上同下（财报披露滞后使其视觉上略滞后利率）；图表 10 显示 2000 年后库兹涅茨周期上行对应 2002–2008 年 ROE 上行，2009 年后周期下行对应 ROE 下行，2015 年中周期转上后 2016-04 估算 ROE 止跌回升。
- **流动性/估值代理**（图表 11，p.11–12）：朱格拉周期（100 个月）与 **A 股全市场 PB 中位数**呈明显反向关系（上行杀估值、下行提估值，且存在滞后）：2003-07 朱格拉周期见顶下行后 2005-06 估值见底回升，2007-06 周期底部对应 2007-12 估值顶；2011-09 周期下行约 1 年后估值进入上升期，2015-05 估值见顶对应 2015-08 周期底部。

### 2.2 因子相关性 MDS 降维筛选（p.7–9，图表 5–7）

- 对华泰多因子模型 **70 个候选因子**的收益率相关性矩阵作为高维距离矩阵，使用流形学习算法**多维缩放（MDS）**投影至二维平面可视化，去除情绪类与技术指标类因子、合并同类相近及多期限冗余因子，保留 **23 个核心因子**：
  - **估值（5）**：`EP`, `BP`, `SP`, `DP`, `G_PE`
  - **成长（3）**：`Sales_G_q`, `Profit_G_q`, `ROE_G_q`
  - **质量（3）**：`ROE_q`, `assetturnover_q`, `operationcashflowratio_q`
  - **杠杆（4）**：`financial_leverage`, `debtequityratio`, `cashratio`, `currentratio`
  - **市值（1）**：`ln_capital`
  - **反转（4）**：`return_1m`, `return_3m`, `return_6m`, `return_12m`
  - **波动率（1）**：`std_1m`；**换手率（1）**：`turn_1m`；**贝塔（1）**：`beta`
- **关键结构发现**：
  - `ln_capital` 孤立位于左上角，与 `EP`、`DP` 明显负相关；
  - `BP`、`SP` 与杠杆类因子明显负相关，且估值内部差异最大（EP/DP/BP 彼此分散，不可简单视为同质因子）；
  - 成长类与质量类高度聚集（正相关），唯独 `operationcashflowratio_q` 独立位于中央；
  - `std_1m` 与 `turn_1m` 位于右下角，与大部分风格因子相关性低（仅与 `DP` 较近），是最接近“全天候 Alpha”的长期底仓因子。

### 2.3 因子投资时钟四象限与轮动路径（p.12–22，图表 28–29，p.20 已视觉核验）

以**库兹涅茨周期**（横轴对应纵向经济增长/衰退）与**朱格拉周期+估值+国债利率**（流动性趋于宽松/紧张）构建四象限因子投资时钟：

| 象限 | 宏观状态（经济增长 × 流动性） | 推荐配置风格因子（图表 28 核验） | 经济学逻辑与例外提示 |
| :--- | :--- | :--- | :--- |
| **Ⅰ（右上）** | 经济增长 & 流动性趋于紧张 | **大市值、价值、成长、质量** | 盈利确定性增强资金拥抱大盘蓝筹与低估值；利率偏高缩短久期偏好已实现高成长与高 ROE |
| **Ⅱ（左上）** | 经济增长 & 流动性趋于宽松 | **大市值、价值、质量** | 经济长期上行支撑基本面因子；成长并非必然差（仅在长趋势尾声+宽松转折点易拥挤回撤） |
| **Ⅲ（左下）** | 经济衰退 & 流动性趋于宽松 | **小市值、反转、杠杆** | 大盘确定性转弱+充裕流动性压低折现率、拉长久期，资金追逐小盘与高弹性/反转 |
| **Ⅳ（右下）** | 经济衰退 & 流动性趋于紧张 | **小市值、反转、成长、质量、杠杆** | 弱经济+紧流动性下高 ROE 与已实现高成长具防御稀缺性（典型如 2010-03~2013-05） |

- **长期底仓（未放入时钟）**：`turn_1m`（低换手）与 `std_1m`（低波动）跨所有宏观环境回撤极小，建议**长期配置**。
- **理想轮动顺序**（图表 29，假设流动性周期为经济周期 1/3 长度，现实中朱格拉/库兹涅茨约为 1/2 且非对称）：
  $$(\mathrm{I}) \to (\mathrm{II}) \to (\mathrm{I}) \to (\mathrm{III}) \to (\mathrm{IV}) \to (\mathrm{III}) \to (\mathrm{I})$$
  象限 Ⅰ 与 Ⅲ 出现频率最高（经济增长主导流动性大方向）。
- **单类因子历史观察与数据口径**（图表 12–27，1998-04 至 2018-04 累计因子收益率）：
  - **市值（`ln_capital`）**：仅在库兹涅茨明显上行期（2001-07~2006-11、2016-09 至今）持续反转（大市值跑赢）。
  - **价值**：2009–2013（EP/DP 延长至 2008/2009–2014 年中）停滞；BP 弱势期短于 EP/DP。
  - **成长**：主要回撤发生于经济长趋势拐点+流动性由紧转松的拥挤退潮期（2007-11~2009-06、2013-07~2015-05）。
  - **质量（`ROE_q`）**：三段强势期分别为 2002-10~2006-11、2010-03~2013-05、2016-12 至今；去趋势后与 `EP` 高度同步（图表 21）。
  - **杠杆**：属风险因子而非长期收益因子；经济强加杠杆（高杠杆优）、经济弱去杠杆（低杠杆优）。
  - **反转**：`return_1m` 长期稳定；`return_12m` 周期性显著，去趋势后与市值因子高度同向（图表 24）。
  - **Beta**：2008-11~2009-06、2013-06~2014-10 两段显著回撤，长期趋势弱。
- **A 股历史时钟划分**（p.22）：
  - `2001-04 ~ 2004-12`：Ⅰ（增长&紧）
  - `2005-01 ~ 2006-03`：Ⅱ（增长&松）
  - `2006-04 ~ 2007-09`：Ⅰ（增长&紧）
  - `2007-10 ~ 2009-06`：Ⅲ（衰退&松）
  - `2009-07 ~ 2013-12`：Ⅳ（衰退&紧）
  - `2014-01 ~ 2016-08`：Ⅲ（衰退&松）
  - `2016-09 ~ 2018-10`：Ⅰ（增长&紧）
- **实证指标报告缺口**：本文为框架归纳报告，**未报告**因子投资时钟动态择时组合的年化收益、夏普比率、最大回撤、IC/IR 或交易费用/换手率假设；仅展示 1998–2018 单因子累积收益图形（图表 12–27）。图表 4 的“类投资时钟”另引自系列一。

### 2.4 附录因子计算公式表精选（p.23 图表 30）

原文图表 30 完整列出了华泰多因子选股模型所涉全部因子定义与方向（`+1` 多头取大值，`-1` 多头取小值）：
- **估值**：`EP = 净利润(TTM)/总市值`(+1)，`EPcut`(+1)，`BP = 净资产/总市值`(+1)，`SP`(+1)，`NCFP`(+1)，`OCFP`(+1)，`DP`(+1)，`G/PE = 净利润(TTM)同比/PE_TTM`(+1)。
- **成长/质量**：`Sales_G_q`(+1), `Profit_G_q`(+1), `OCF_G_q`(+1), `ROE_G_q`(+1), `ROE_q`/`ROE_ttm`(+1), `ROA_q`/`ROA_ttm`(+1), `grossprofitmargin_q`/`_ttm`(+1), `profitmargin_q`/`_ttm`(+1), `assetturnover_q`/`_ttm`(+1), `operationcashflowratio_q`/`_ttm`(+1)。
- **杠杆**：`financial_leverage = 总资产/净资产`(-1)，`debtequityratio = 非流动负债/净资产`(-1)，`cashratio`(+1)，`currentratio`(+1)。
- **量价与波动**：`ln_capital`(-1)，`ln_price`(-1)，`return_Nm`(-1)，`wgt_return_Nm = mean(turn_i * r_i)`(-1)，`exp_wgt_return_Nm = mean(turn_i * exp(-x_i / (4N)) * r_i)`(-1)，`IVR_FF3factor_Nm`(-1)，`std_Nm`(-1)，`beta`(-1, 60M 回归上证综指)，`HAlpha`(-1, 60M 回归截距)，`turn_Nm`(-1, 剔除停牌涨跌停)，`bias_turn_Nm = turn_Nm / turn_24m - 1`(-1)。
- **情绪/股东/技术**：`rating_average`(+1)，`rating_change = (上调-下调)/总数`(+1)，`rating_targetprice = 目标价/现价 - 1`(+1)，`holder_avgpctchange`(+1)，`MACD/DEA/DIF`(-1, 10/30/15 日)，`RSI/PSY/BIAS`(-1, 20 日)。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：**原生适用（`native`）**。四象限因子投资时钟可直接作为指数增强/多因子组合的**季度-半年度风格权重倾斜先验**（替代静态等权）。落地时必须补充：(1) 严格防前视的实时因果滤波/滚动回归（原图表 10–13 使用全样本高斯滤波，实盘存在端点漂移）；(2) 换手与波动率作为常驻核心权重，避免在时钟切换时大幅砍掉稳定 Alpha；(3) 对 `BP/EP/DP` 拆分定价，不可简单等权合为单一“价值”暴露。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：不可直接用于分钟频；仅 **股指期货（IF/IH/IC/IM）** 可作为中长周期风格多空对冲工具（如象限 Ⅰ/Ⅱ 做多 `IH/IF` 空 `IC/IM`，象限 Ⅲ/Ⅳ 反向，需月/季频调仓）。
  - **可用 500ms 五档快照近似替代 L3**：不适用（本报告输入为月频宏观周期与季报财务因子）。
  - **依赖逐笔委托无法直接复现**：无。
  - **国债期货（T/TF/TS）**：可利用“估算全市场 ROE vs 1Y 国债利率”联动规律作为利率方向辅助参考（`adapt_needed`），但不具截面选股结构。
- **高频做市/执行 (`hft_maker`)**：**不适用**。周期跨度为 42–200 个月，不映射任何盘口状态变量、延迟/撤单或库存控制逻辑；仅可在宏观风格拥挤退潮期（如经济拐点+流动性转松阶段）微调中低频策略风控预算。
- **可直接落地的候选因子/信号表达式清单**：
  1. `market_roe_proxy = WindAllA_exFinPetro_PB / WindAllA_exFinPetro_PE`（全市场实时盈利代理）
  2. `regime_quadrant = (sign(delta_kuznetsov) > 0, sign(delta_juglar_liq) < 0)`（四象限风格配置开关）
  3. `exp_wgt_return_Nm = -mean(turnover_i * exp(-x_i / (4 * N)) * ret_i)`（换手与衰减加权反转，N=1,3,6,12）
  4. `bias_turn_Nm = -(mean(turnover_Nm) / mean(turnover_24m) - 1)`（低异常换手长期底仓因子）
  5. `core_lowvol_lowturn = 0.5 * zscore(-std_1m) + 0.5 * zscore(-turn_1m)`（跨周期稳定 Alpha 锚定组合）
