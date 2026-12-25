---
schema_version: '2.0'
doc_id: aqr_ilmanen_2025_treasury_yields_survey
title: 'Bond Market Focus: Understanding Treasury Yields with Survey Data'
source_type: academic_paper
institution: AQR
institution_type: buy_side_quant
source_channel: AQR White Papers
series: Understanding Return Expectations, Part 8
authors:
- Antti Ilmanen
- Thomas Maloney
report_date: '2025-09-01'
year: '2025'
publish_date: '2025-09-01'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- rates_bond
- futures_treasury
applicable_assets:
- rates_bond
- futures_treasury
- multi_asset
migration_matrix:
  cn_equity: not_applicable
  futures_commodity: not_applicable
  futures_index: not_applicable
  futures_treasury: direct
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- treasury_rates_curve
- macro_cycle_clock
economic_l1:
- macro_cross_asset
- valuation_carry_term
economic_l2:
- liquidity_rates_fx
- growth_inflation_credit
- rates_yield_curve_carry
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- rates_macro_indicators
- analyst_consensus
reproducibility: needs_alt_or_external_data
methodology:
- closed_form_formula
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- AQR:ILMANEN_2025_TREASURY_SURVEY
source_url: https://www.aqr.com/Insights/Research/White-Papers/Bond-Market-Focus-Understanding-Treasury-Yields-with-Survey-Data
digest_rel_path: digests/2025/AQR/2025-09-01_aqr_ilmanen_2025_treasury_yields_survey.md
abstract: 论文（AQR《Understanding Return Expectations》第 8 篇）利用 Blue Chip Economic Indicators 与 Consensus Economics 调查数据，将美国 10 年期国债收益率（1983 年 1 月–2025 年 8 月）及七大主要主权债市场（美、德、法、意、英、日、加）精确拆解为三部分：未来 10 年预期平均通胀、预期平均实际短端利率（R* 代理）与调查期限溢价（BRP）。截至 2025 年 8 月 29 日，美债 10Y 收益率 4.23% 拆解为 2.38% 预期通胀 + 0.97% 预期实际短端利率 + 0.88% BRP（亦等价于 4.05% 当前 3M 利率 - 0.70% 预期短率变化 + 0.88% BRP，近零斜率 0.18% 实为降息预期与正 BRP 对冲的结果）。三因子在 1980s 初至 2020–21 年先后大幅下行，但 2022–25 年间收益率从 0.7% 升至 4% 以上几乎完全由实际短率预期与 BRP 从负转正驱动，而非长期通胀预期上升（除日本外全球主要经济体亦然）。作者警示，在美联储独立性受挑战、财政宽松与关税冲击背景下，专业预测者与市场通胀预期（盈亏平衡约 2.4%）过于自满，而纽约联储消费者通胀不确定性仍居高位；一旦通胀预期失锚，长端美债将面临直接上行、通胀风险溢价走阔与股债相关性转正削弱避险属性的“三重打击（triple-whammy）”。
---

# Bond Market Focus: Understanding Treasury Yields with Survey Data

## 1. 元数据与来源说明

- **标题**：Bond Market Focus: Understanding Treasury Yields with Survey Data（副标题：Understanding Return Expectations, Part 8）
- **作者**：Antti Ilmanen（Principal and Global Co-Head of Portfolio Solutions Group）、Thomas Maloney（Managing Director and European Head of Portfolio Solutions Group）
- **机构归属**：`AQR`（`buy_side_quant`）
- **出版日期与版本核验**：PDF 首页落款 **September 2025**（无具体日号，按规范取 `report_date: 2025-09-01`；PDF 元数据 `creationDate: 2025-09-12`，AQR 官网发布日期线索为 `2025-09-17`）。正文数据截至 **2025 年 8 月 29 日**（Exhibit 5 截至 8 月 28 日）。共 9 页（正文 6 页，参考文献与披露 3 页）。
- **外部编号**：`AQR:ILMANEN_2025_TREASURY_SURVEY`（PDF 尾页 `Request ID: 398006`）
- **来源链接**：<https://www.aqr.com/Insights/Research/White-Papers/Bond-Market-Focus-Understanding-Treasury-Yields-with-Survey-Data>
- **核验方式**：全文 9 页提取文本完整通读，视觉渲染核验 Page 2（Exhibit 1 柱状拆解精确数值）、Page 3（Exhibit 2）与 Page 6（Exhibit 5 全球七国对比）。

## 2. 核心数学框架、精确公式与实现口径

忽略凸性（convexity）与信用风险效应，论文给出 10 年期主权债名义收益率的三种等价近似拆解（p. 2 & Footnote 1）：

1. **斜率拆分（现行短率 + 利差斜率）**：
   $$Y_{10} = r_{3\mathrm{M}} + \mathrm{Slope}, \qquad \mathrm{Slope} \approx \mathbb{E}(\Delta r_{10\mathrm{Y\text{-}avg}}) + \mathrm{BRP}$$
2. **市场口径实际收益率拆分（基于 TIPS，1997 年后可用）**：
   $$Y_{10} \approx Y_{\mathrm{TIPS},10} + \mathrm{BreakevenInflation}_{10}$$
3. **调查口径三因子拆分（核心框架，1983 年后可用）**：
   $$Y_{10} \approx \underbrace{\mathbb{E}_{\mathrm{survey}}(\bar{\pi}_{10\mathrm{Y}})}_{\text{Expected Inflation}} + \underbrace{\mathbb{E}_{\mathrm{survey}}(\bar{r}^{\mathrm{real}}_{10\mathrm{Y}})}_{\text{Expected Real Short Rate }(R^*\text{ proxy})} + \underbrace{\mathrm{BRP}}_{\text{Survey-Based Term Premium}}$$
   其中：
   - 事前实际债券收益率 $\mathrm{ExAnteRealYield}_{10} = Y_{10} - \mathbb{E}_{\mathrm{survey}}(\bar{\pi}_{10\mathrm{Y}}) = \mathbb{E}_{\mathrm{survey}}(\bar{r}^{\mathrm{real}}_{10\mathrm{Y}}) + \mathrm{BRP}$。
   - 调查预期平均名义短端利率 $\mathbb{E}_{\mathrm{survey}}(\bar{r}_{10\mathrm{Y}}) = \mathbb{E}_{\mathrm{survey}}(\bar{\pi}_{10\mathrm{Y}}) + \mathbb{E}_{\mathrm{survey}}(\bar{r}^{\mathrm{real}}_{10\mathrm{Y}})$，因此 $\mathrm{BRP} = Y_{10} - \mathbb{E}_{\mathrm{survey}}(\bar{r}_{10\mathrm{Y}})$。

### 2.1 与美联储无套利期限结构模型的交叉验证（Footnote 2, p. 2）

针对“经济学家调查能否代表市场定价”的质疑，论文指出纽约联储自 2013/14 年起开展的投资者与一级交易商调查与经济学家预测无系统性偏差，且与经典无套利仿射模型结果高度同向（截至 2025 年 8 月）：
- **Kim-Wright (2005)** 三因子模型期限溢价：**0.47%**
- **Adrian-Crump-Moench (2013)** 线性回归期限结构模型期限溢价：**0.80%**
- **AQR 调查法（Exhibit 1）**：**0.88%**（模型法依赖均值回归假设，目标均值估计可能含事后视错觉/hindsight）。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 数据集口径（p. 2–5 & Footnote 3）

- **美国长历史调查数据**：`Blue Chip Economic Indicators` 与 `Consensus Economics`（十年期通胀预期自 1978 年起，十年期 T-bill 利率预期自 1983 年起；更早可参考 1950 年代中期起的 Livingston 短期调查）；通胀挂钩债券 `TIPS` 自 1997 年起发行。
- **通胀不确定性指标（Exhibit 4）**：
  - 专业预测者离散度：费城联储 **SPF**（Survey of Professional Forecasters，2006 年 1 月–2025 年 8 月）5Y 与 10Y 预测四分位距（IQR）。
  - 消费者通胀不确定性：纽约联储 **SCE**（Survey of Consumer Expectations，2013 年 6 月–2025 年 8 月）基于概率分布估计的 1Y 与 3Y 中位不确定性 IQR。
- **非美主要市场（Exhibit 5）**：美、德、法、意、英、日、加七国及全球均值；调查数据较短（通胀预期自 1990 年起，短率预期自 2016 年起）。

### 3.2 美国 10 年期国债收益率拆解精确数值（Exhibit 1，Page 2 视觉核验，截至 Aug 29, 2025）

| 口径 / 柱列 | 组成项 | 数值 |
|---|---|---:|
| **名义 10Y 收益率** | 10Y Nominal Bond Yield | **4.23%** |
| **斜率视角（市场）** | 当前 3M 利率 + 斜率 | `4.05% + 0.18%` |
| **斜率视角（调查）** | 当前 3M 利率 + 预期短率变动 + BRP | `4.05% + (-0.70%) + 0.88%` |
| **三因子拆解（核心）** | 预期 10Y 平均通胀 + 预期实际短率 + BRP | **`2.38% + 0.97% + 0.88%`** |
| **事前实际收益率（调查）** | Ex Ante Real Bond Yield + 预期通胀 | `1.85% + 2.38%` |
| **市场 TIPS 视角** | TIPS Yield + Breakeven Inflation | `1.79% + 2.44%` |

### 3.3 四十年演变节奏（1983–2025）与全球七国对比

1. **三因子分阶段下行（1983–2021，p. 3）**：
   - **预期通胀**：主要在前二十年下跌（1980s 初近 **5%** → 1998 年低于 **3%** → 此后长期锚定在 **2–3%**）。
   - **预期实际短率（$R^*$ 代理）**：主要在后二十年下跌（早期 **2–3%** → 2010 年低于 **1%** → 2020 年疫情期间跌破 **0%**）。
   - **调查 BRP**：下行最渐进（早期近 **3%** → 1990s 末低于 **1%** → 2010s 多数时间**为负**，反映通胀不确定性下降、2000 年后负股债相关性带来的避险价值与美联储 QE 购债）。
2. **2022–2025 再定价（p. 4）**：10Y 美债从 2020 年 **0.7%** 低谷升至 2023–25 年多数时间 **4% 以上**；尽管 2022 年中 CPI 一度飙至 **9%** 后回落至近 **3%**，但长期通胀预期始终稳锚，收益率上行几乎全部来自**预期实际短率与 BRP 双双从负值升至 +1% 附近**（反映紧缩下无衰退推高 $R^*$，以及股债相关性转正与财政扩张推高 BRP）。
3. **全球七国 10Y 收益率与 2021 年底以来变化（Exhibit 5，Page 6 视觉核验精确标注总值，截至 Aug 28, 2025）**：

| 国家/地区 | 10Y 收益率（Aug 28, 2025） | 较 Dec 31, 2021 变化 | 视觉主导驱动因子（定性核验） |
|---|---:|---:|---|
| US | **4.2%** | **+2.7%** | 实际短率与 BRP 大升，预期通胀微降 |
| Germany | **2.7%** | **+2.9%** | 实际短率与 BRP 主导 |
| France | **3.5%** | **+3.3%** | BRP 与实际短率大幅上升 |
| Italy | **3.6%** | **+2.4%** | 实际短率与 BRP 主导 |
| UK | **4.7%** | **+3.7%** | 实际短率与 BRP 剧升（七国最高） |
| Japan | **1.6%** | **+1.5%** | **唯一预期通胀明显贡献上行的市场**（预期实际短率仍为负） |
| Canada | **3.4%** | **+2.0%** | 实际短率与 BRP 主导 |
| Global | **3.8%** | **+2.7%** | 实际短率与 BRP 主导 |

### 3.4 通胀失锚“三重打击（Triple-Whammy）”机制（p. 4–5）

若美联储独立性受损、宽松财政与史无前例关税政策导致长期通胀预期失锚，长端美债将遭受三重冲击：(1) 预期通胀对名义收益率的直接推升；(2) 与通胀水平正相关的通胀不确定性溢价上升；(3) 依据 Brixton et al. (2023/2024)，通胀不确定性推高股债相关性、削弱国债避险属性从而进一步推高 BRP。注意 Exhibit 4 揭示**预期分歧**：专业预测者 SPF 离散度在 2022 跳升后已于 2024 回落低位（仅 2025 夏略微抬头），但消费者 SCE 不确定性自 2022 后始终维持高位。

### 3.5 审计警示与原文瑕疵

- **日期差一日**：Exhibit 1 为 `Aug 29, 2025`（4.23%），Exhibit 5 为 `Aug 28, 2025`（4.2%），均属正常但交叉引用时需注意。
- **引用年份不一致**：Footnote 6 写 `Brixton et al. (2024)`，但 References 第 7 页对应条目为 `Brixton et al. (2023)`（JPM 49(4)）。
- **无策略回测与具体分量数值表**：Exhibit 5 未打印各堆叠色块（预期通胀/实际短率/BRP）的精确小数表，仅打印顶部总值；因此上表驱动因子仅做视觉定性归纳。
- **外部数据门槛**：本框架高度依赖长期连续的 10 年期经济学家利率/通胀调查数据（Blue Chip / Consensus Economics），并非纯行情指标。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Futures（国债期货 TS/TF/T/TL）** | `direct` | 市场口径（`Y10 = TIPS + Breakeven`）美债可直接获取；调查口径依赖长期 `10Y` 通胀与短端利率一致预期数据。国内迁移需用**国债名义收益率 + 央行/卖方宏观问卷调查 + 仿射期限结构模型（ACM/KW 本地化拟合）**近似替代，并配合通胀互换/CPI 预期指标。 | **利率宏观点位与风险监测核心框架**：(1) 避免仅凭“收益率曲线斜率接近 0”误判债市定价中性——须像 Exhibit 1 一样拆出降息预期与正 BRP 的对冲关系；(2) 建立“消费者/居民通胀预期 vs 专业机构一致预期”的分歧监控指标（类似 SCE-SPF 差值），作为警惕长端久期风险与股债相关性切换的预警器；(3) 关注中国国债长端定价中“实际利率下行”与“通胀预期/财政供给溢价”的归因分离。 |
| **Ashare_LFT（权益与大类配置）** | `not_applicable` | 论文属宏观固收定价分解框架，不直接产生个股截面因子。 | 核心宏观警示是“债市发生的事不会只留在债市”——一旦实际利率或 BRP 上行叠加通胀失锚导致股债相关性转正，依赖国债对冲的 60/40 与红利/长久期成长风格都将承压。 |
| **hft_maker（高频做市）** | `not_applicable` | 低频月度/季度宏观研究。 | 不适用。 |
