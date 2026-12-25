---
schema_version: '2.0'
doc_id: cfai_ilmanen_2026_return_expectations
title: Understanding Return Expectations
source_type: academic_paper
institution: AQR
institution_type: buy_side_quant
source_channel: CFA Institute Research Foundation Monograph
series: CFA Institute Research Foundation Monographs
authors:
- Antti Ilmanen
- Thomas Maloney
report_date: '2026-11-12'
year: '2026'
publish_date: '2026-11-12'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- equity
- rates_bond
applicable_assets:
- equity
- rates_bond
- futures_commodity
- futures_index
- futures_treasury
- fx_crypto
- etf_lof
- multi_asset
migration_matrix:
  cn_equity: direct
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: asset_allocation_fof
strategy_tracks:
- macro_cycle_clock
- allweather_risk_parity
- treasury_rates_curve
- cta_term_structure_carry
- cta_trend_momentum
economic_l1:
- valuation_carry_term
- behavioral_crowding
- macro_cross_asset
- expectations_events
economic_l2:
- equity_valuation_ep_bp
- rates_yield_curve_carry
- futures_roll_basis_carry
- crowding_bubble_risk
- analyst_revision_target
input_freq: monthly_quarterly
holding_horizon: multi_horizon
data_tiers:
- price_daily_ohlcv
- fundamental_pit
- analyst_consensus
- rates_macro_indicators
- futures_oi_term_seats
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- CFAI:ILMANEN_2026_RETURN_EXP
source_url: https://rpc.cfainstitute.org/research/foundation/2026/understanding-return-expectations
digest_rel_path: digests/2026/AQR/2026-11-12_cfai_ilmanen_2026_return_expectations.md
abstract: 本书为 Antti Ilmanen 与 Thomas Maloney 联合撰写的 CFA Institute Research Foundation 140 页专著（整合 AQR 2025 系列研究并延伸数据至 2025-12-31，新增第 11 章总综合）。核心命题对比“客观预期收益”（基于收益率/估值的前瞻指标）与“主观预期收益”（基于调研的“后视镜”外推预期）。全书 11 章横跨美股 vs 非美股票回报分解、债市与股市预期形成机制反差（债券按收益率报价倾向均值回归/逆向，股票按价格报价倾向外推）、10 年美债收益率三因子调研分解（2025-12-31：4.16% = 预期通胀 2.36% + 预期实际短率 0.86% + 期限溢价 BRP 0.94%）、收益率曲线恒等式与贝叶斯学习解释、分散化另类策略（L/S 因子与趋势跟踪）与 10 年期 CMA 对比，并在第 11 章系统检验跨资产 Carry 可预测性衰减（Exhibit 11.1 美债曲线预测力 2021–2023 回落；Exhibit 11.2 股指 Carry 12 年滚动夏普由 +1.0 跌至约 -0.9，固定收益 Carry 相对韧性）。最后给出“客观最优 vs 主观典型历史观察权重”曲线：投资者普遍低估 1 年期动量权重、过度高估 3–10 年反转期权重并低估更远历史。
---

# Understanding Return Expectations

## 1. 元数据与来源说明

- **标题**：*Understanding Return Expectations*（CFA Institute Research Foundation Monograph，ISBN: `978-1-952927-86-7`，140 页）
- **作者**：Antti Ilmanen, PhD（Principal and Global Co-head of Portfolio Solutions, AQR）、Thomas Maloney（Managing Director, European Head of Portfolio Solutions, AQR）
- **机构归属**：`AQR`（`buy_side_quant`；由 CFA Institute Research Foundation 出版，Laurence B. Siegel 作序）
- **版本与日期**：版权页 **2026**，序言落款 **April 2026**，PDF 元数据 `creationDate: 2026-11-10`，在线发布日期 `2026-11-12`；实证数据大多延伸至 **2025-12-31**。
- **来源链接**：<https://rpc.cfainstitute.org/research/foundation/2026/understanding-return-expectations>
- **核验方式**：通读目录、序言、前言及第 1、2、8、9、10（含 Appendix B）、11 章全文，并视觉核验 PDF 第 113 页（Exhibit 10.4）与第 122 页（Exhibit 11.2）图表数值（原 PDF 内嵌字体使 Exhibit 11.2 坐标轴文本提取乱码，已通过高清渲染修正）。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 全书总纲：四类预期收益来源与总收益分解（Ch. 1 & Ch. 11）

专著在 Ch. 11 总结四大预期收益来源：（1）**历史平均收益**（适用于风险溢价恒定假设，但受样本内估值重估干扰）；（2）**市场前瞻收益率/估值**（最核心客观锚，具有逆向特征，但须判断初始收益率优势是否会被未来资本利损抵消）；（3）**调研预期**（直接刻画主观预期，可作逆向指标或剥离期限溢价）；（4）**理论预测**（多用于确定溢价符号而非精确量级）。

对于跨资产 Carry 信号，通用检验框架为“不变市场条件下预期收益”分解：

- **股票**：$E(R) \approx D/P + G + E(\Delta V)$（Ch. 6 为 `aqr_ilmanen_2025_objective_expected_returns` 扩展至 2025-12-31 版）
- **美股 vs 非美（Ch. 2, Exhibit 2.4）**：超额回报分解为股息率差 + 实际 EPS/DPS 增速差 + 估值变化差 +（对冲口径下的）实际利率差
- **跨市场 Carry 定义（Ch. 11, Exhibit 11.2）**：股指（股息率 − 短期利率）、债券（曲线陡峭度）、外汇（短率差）、商品（近次月展期收益率/贴水幅度）

### 2.2 债券收益率与收益率曲线精确分解恒等式（Ch. 8 & Ch. 9 Appendix, Eq. A9.1–A9.6）

令 $Y_{10}$ 为 10 年期国债收益率，$Y_1$ 为 1 年期短端利率，忽略凸性与滚降（rolldown）的一阶近似下：

1. **10 年国债 1 年期实现总回报**：
   $$H_{10} \approx Y_{10} - \mathrm{Duration}_{10} \times \Delta Y_{10} \tag{A9.1}$$
2. **基于持有期超额收益的债券风险溢价（$\mathrm{BRP}_H$）**：
   $$\mathrm{BRP}_H \equiv E(H_{10} - Y_1) \approx (Y_{10} - Y_1) - \mathrm{Duration}_{10} \times E(\Delta Y_{10}) \tag{A9.2}$$
3. **基于收益率与调研利率预期的三因子分解（Ch. 8 Exhibit 8.1 & Ch. 9 Eq. A9.3–A9.4）**：
   $$Y_{10} \approx E(\mathrm{avg}\,Y_1) + \mathrm{BRP}_Y \approx E(\mathrm{avg}\,\mathrm{Inf}) + E(\mathrm{avg}\,R_1) + \mathrm{BRP}_Y \tag{A9.3–A9.4}$$
   其中 $E(\mathrm{avg}\,R_1)$ 为未来十年中性实际政策利率 $R^*$ 代理。
4. **收益率曲线斜率（YC）双重分解**：
   $$\mathrm{YC} \equiv Y_{10} - Y_1 = E(\Delta \mathrm{avg}\,Y_1) + \mathrm{BRP}_Y \approx \mathrm{Duration}_{10} \times E(\Delta Y_{10}) + \mathrm{BRP}_H \tag{A9.5–A9.6}$$

### 2.3 AQR 2026 CMA 核心资产建模口径（Ch. 10 Appendix B）

- **公开股票（Public Equity）**：取以下两项均值再叠加长期通胀调研预期：（1）$0.5 \times \mathrm{CAEY}_{\text{adj}} + 1.8\%$ 实际 EPS 增速（CAEY 针对 10 年窗口内盈利增长陈旧性做了上调修正）；（2）股息率 + 10 年平滑净回购率 + 估计总派付增速（30 年平滑盈利增速与 GDP 预测均值）。
- **债券（Bonds）**：当期信用利差 × **0.5 折扣系数（haircut）** + 久期匹配国债收益率 + 国债与利差滚降收益 + 凸性收益 − 方差拖累（variance drag）。
- **私募股权（Private Equity）**：无杠杆实际收益 $= 0.5 \times (0.5 \times \mathrm{EBITDA/EV}) + 3\%$ 实际增速；杠杆后叠加杠杆倍增利差、估值倍数扩张并扣除估计费率。
- **现金（Cash）**：当前短率、当前 10 年国债收益率、未来十年平均短率调研预期三者等权均值。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 专著结构导览（11 章 + 序言/附录）

| 章节 | 核心主题与关键实证锚点 |
|---|---|
| Ch. 1 | 客观 vs 主观预期收益总览（Exhibit 1.1：2000/2021/2025 主观预期高企而客观 CAEY 处于低位；2009 相反） |
| Ch. 2 | 美股 vs 非美股票百年回报分解（Exhibit 2.4，详下表） |
| Ch. 3 | 债券投资者逆向 vs 股票投资者外推的行为差异（归因于报价显著性：债市报收益率、股市报价格与历史收益） |
| Ch. 4 | 预期收益形成史（1980s 后机构实践与学术范式钟摆） |
| Ch. 5 | 股票历史数据拷问（盈利增速、利率与税率红利不可持续性） |
| Ch. 6 | 股票客观预期收益（AQR 2025 Part 6 更新至 2025-12-31 版） |
| Ch. 7 | 股票主观预期收益（散户/CFO/分析师/机构调研差异与外推模式） |
| Ch. 8 | 调研数据分解 10 年美债收益率（Exhibit 8.1，详下表） |
| Ch. 9 | 收益率曲线与均值回归利率预期（Farmer et al. 2024 贝叶斯学习替代非理性假说） |
| Ch. 10 | 分散化另类策略（EMN+Global Macro、Trend）与后视镜偏见（Exhibit 10.4） |
| Ch. 11 | 全书综合：四源预期、Carry 衰减（Exhibit 11.1–11.2）、客观 vs 主观历史权重曲线（Exhibit 11.3） |

### 3.2 美股 vs 非美超额收益分解（Ch. 2, Exhibit 2.4 Panel A，精确表格数值，终点 2025-12-31）

**MSCI 盈利口径（货币对冲后实际回报差，年化）**：

| 起点年份 | 样本年数 | 相对收益(对冲) | 股息率差 | 实际 EPS 增速差 | 估值变化影响 | 实际利率差 |
|---:|---:|---:|---:|---:|---:|---:|
| 1981 | 45 | **+2.2%** | -0.1% | +0.8% | **+1.7%** | -0.1% |
| 1991 | 35 | **+3.5%** | -0.7% | +1.4% | **+2.6%** | +0.2% |
| 2001 | 25 | **+2.6%** | -1.0% | +1.0% | **+2.5%** | +0.2% |
| 2011 | 15 | **+4.0%** | -1.2% | +2.5% | **+2.9%** | -0.2% |
| 2016 | 10 | **+3.5%** | -1.3% | +3.1% | **+2.4%** | -0.6% |

**DMS 股息口径（未对冲实际回报差，含 89 国非美市场）**：1900 起（126 年）+2.1%（估值 +0.5%，实际股息增速 +1.6%）；1991 起（35 年）+3.8%（估值 **+3.7%**，股息增速 +0.8%，股息率 -0.6%）；2016 起（10 年）+4.7%（估值 **+5.7%**，股息增速 +0.1%，股息率 -1.1%）。**核心推论**：2025-12 基准下 AQR 给出美股实际预期收益 **3.9%** vs 美元对冲非美股市 **5.7%**（差值 **1.8%**，已假设美股 0.2% 增速优势）；若估值维持极高分化不变，美股需持续实现 **2.0%/年** 的超额增速方能与非美回报持平（脚注 21）。

### 3.3 10 年美债收益率调研分解（Ch. 8, Exhibit 8.1，精确数值，2025-12-31）

| 分解维度 | 组成项 | 数值 |
|---|---|---:|
| 总体水平 | 名义 10 年美债收益率 | **4.16%** |
| 曲线斜率视角 | 3M 短率 `3.63%` + 期限斜率 `+0.54%`（= 预期降息 `-0.41%` + 债券风险溢价 BRP **`+0.94%`**） | `4.16%` |
| **三因子调研视角** | 预期通胀 **`2.36%`** + 预期实际短率 **`0.86%`** + 债券风险溢价 BRP **`0.94%`** | `4.16%` |
| 市场隐含对比 | 盈亏平衡通胀 Breakeven `2.23%` + TIPS 实际收益率 `1.93%` | `4.16%` |
| Fed 模型交叉验证 | Kim-Wright (2005) 期限溢价 **`0.57%`**；ACM (Adrian et al., 2013) 期限溢价 **`0.77%`**（脚注 104） | — |

### 3.4 后视镜偏差与跨资产 Carry 衰减（视觉核验 Exhibit 10.4 & Exhibit 11.2）

- **Exhibit 10.4（2016–2025 过去 10 年实现年化总收益 vs 2025-12 前瞻 10 年 CMA，图中视觉近似读数）**：
  - 美股大盘（S&P 500）：过去 10 年实现约 **~14.8%**，机构共识 CMA 约 **~6.5%**，AQR CMA 约 **~6.4%**；
  - 私募股权（Cambridge US PE，滞后 6 月）：实现约 **~13.8%**，共识约 **~9.2%**，AQR 约 **~6.6%**；
  - 分散化对冲基金（50% HFR EMN + 50% HFR Macro，扣费后）：实现约 **~4.2%**，共识/AQR 均约 **~6.0%**；
  - 趋势跟踪（SG Trend，扣费后）：实现约 **~3.7%**，共识为 NA，AQR 约 **~5.7%**；
  - 美国投资级债券（Bloomberg US Agg）：实现约 **~2.0%**，共识约 **~5.0%**，AQR 约 **~5.3%**；
  - 大宗商品（Bloomberg Commodities）：实现约 **~5.8%**，共识约 **~4.7%**，AQR 约 **~6.8%**。
- **Exhibit 11.1 & 11.2（Carry 策略预测力与 12 年滚动夏普）**：
  - 美债 `10Y-3M` 期限利差对次年 10Y 美债超额收益的 12 年滚动相关性在 1970–2020 间稳定位于 **+0.2 至 +0.5**，但在 **2021–2023** 大幅回落（正文 p.109–110；图面未单独标极值）；
  - 跨市场 Carry 12 年滚动夏普（1970–2024，*Exhibit 11.2 视觉近似读数*）：全宏观 Carry（`All Macro Carry`）由 1970s 的 ~1.6–1.7、2007 的 ~1.5 降至 2024 底的约 **-0.15**；股指 Carry（`Equity Indices Carry`）崩塌最深，自 2000 前 ~0.7–1.1 跌至 2024 底的约 **-0.88**；商品 Carry 由 2007–2012 的 ~1.0 降至 ~0.1–0.2；外汇 Carry 降至 ~0.15；固定收益 Carry 相对最具韧性（2024 仍维持约 **+0.35 至 +0.55**）。

### 3.5 审计警示

- **全书性质**：Ch. 1–10 整合自 AQR 2025 年白皮书系列并延展至 2025-12-31，存在部分内容重述（如 Ch. 6 与 Part 6）；Ch. 10 明确披露作者所在机构 AQR 管理分散化另类产品，阅读时须保持利益相关审慎。
- **数据局限**：Exhibit 10.4 中私募股权、对冲基金与趋势跟踪为净费率，其余指数为毛收益；Exhibit 11.2 原文 PDF 字体编码导致文本提取数字乱码，所有读数均为渲染图像人工近似核验。
- **结构性变更警示**：债券近 40 年收益率下行趋势与股票估值中枢上移使“事后回归”包含大量后视镜偏差（FIRE 假设失效）；纯逆向策略在长期结构性趋势（如 1981–2021 通缩、GFC 后美国科技数字化）中可能遭遇长达十余年的失效。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Futures（国债/商品/股指期货）** | `direct` | 国债期货（T/TF/TS）直接对应 `YC ≡ Y10 − Y1` 与 BRP 分解框架（需中债收益率曲线 + 一致预期宏观调研/政策利率预期）；商品期货直接对应近次月展期 Carry（`futures_oi_term_seats`）。 | （1）**国债期货**：警惕机械使用期限斜率做久期择时（参考美债 2021–2023 失效），优先分离出**“洁净期限溢价 BRP”**（剔除市场均值回归降息/加息预期）作为长端信号；（2）**跨品种 Carry 组合**：在低利率/宽流动性环境下单一商品或股指 Carry 夏普大幅衰减，务必与 **1 年期时间序列动量（Exhibit 11.3 最被低估时段）** 组合以对冲长期结构性趋势风险。 |
| **Ashare_LFT（A 股权益与风格）** | `direct` | 需股息率、净回购率、10y/3y 盈利增速、一致预期调研与宏观利率（`fundamental_pit`、`analyst_consensus`、`rates_macro_indicators`）。 | （1）将 Exhibit 11.3 的经验权重原则工程化：**压低 3–10 年“后视镜外推窗口”权重**，同时保留 6–12 个月动量与长周期估值锚；（2）跨国/跨指数比较时（如 A 股 vs 港股 vs 美股），严格按 Ch. 2 四项分解剥离“估值重估贡献”，防止将过去十年估值扩张误读为内生盈利增速差。 |
| **ETF / LOF（多资产 FOF / 全天候）** | `direct` | 宽基、国债、商品、QDII 指数总收益与 AQR CMA 输入字段即可构建前瞻收益与协方差估计。 | 落地 Ch. 10 的**“反后视镜”资产配置治理**：用前瞻 CMA（替代过去 10 年实现收益）作为策略评审与风险预算基准，并按 Ch. 11 结合四源预期（历史均值+估值+调研+理论），提高对低相关分散化工具（CTA、市场中性、债券）在权益牛市中的持仓容忍度。 |
| **convertible_bond（可转债）** | `adapt_needed` | 需融合股票估值锚、信用利差 0.5 haircut 与债底收益率曲线分解。 | 可借鉴 Ch. 10 Appendix B 对信用利差施加 0.5 折扣系数及方差拖累扣除的做法，改进转债长期预期收益测算。 |
| **hft_maker（高频做市）** | `not_applicable` | — | 本专著聚焦月度至十年期跨资产预期收益与行为偏见，不适用于高频做市盘口策略。 |
