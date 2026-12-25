---
schema_version: '2.0'
doc_id: aqr_ilmanen_2025_yield_curves_mean_rev
title: 'Bond Market Focus: Yield Curves and Mean Reverting Rate Expectations'
source_type: academic_paper
institution: AQR
institution_type: buy_side_quant
source_channel: AQR White Papers
series: Understanding Return Expectations, Part 9
authors:
- Antti Ilmanen
report_date: '2025-10-01'
year: '2025'
publish_date: '2025-10-01'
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
- valuation_carry_term
- macro_cross_asset
- behavioral_crowding
economic_l2:
- rates_yield_curve_carry
- liquidity_rates_fx
- crowding_bubble_risk
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- rates_macro_indicators
- analyst_consensus
reproducibility: needs_alt_or_external_data
methodology:
- closed_form_formula
- statistical_econometric
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- AQR:ILMANEN_2025_YIELD_CURVES
source_url: https://www.aqr.com/Insights/Research/White-Papers/Bond-Market-Focus-Yield-Curves-and-Mean-Reverting-Rate-Expectations
digest_rel_path: digests/2025/AQR/2025-10-01_aqr_ilmanen_2025_yield_curves_mean_rev.md
abstract: 论文（AQR《Understanding Return Expectations》第 9 篇）重新审视收益率曲线斜率（10Y-3M，过去百年均值 1.4%，周期波动于 -200bps 至 +400bps）的核心驱动因素：纯粹预期假说（PEH）与随机游走假说（时变期限溢价）之争。作者结合百年美债数据（1925–2025）、Gurkaynak-Sack-Wright（1961–2025）远期利率“毛发图（haircharts）”与调查数据，提出斜率的时间序列变化主要由“均值回归的利率预期”驱动——10Y-3M 斜率与“3M 短端利率减去其 10 年滚动均值”相关系数高达 -0.7（五分位从 -2.6% 到 +2.6% 对应的平均斜率依次为 2.7%、1.7%、1.6%、1.0%、0.2%），且实际利率预期的均值回归强于通胀预期。作者援引 Farmer-Nakamura-Steinsson（2024）的贝叶斯理性学习模型，指出 1980s–2021 间市场与经济学家持续“错估加息”源于对缓慢结构性利率中枢下移的学习滞后，而非非理性偏误；这种单向预测误差反而历史性地夸大了收益率曲线预测未来债券超额收益的能力。最后，作者对比债市（按收益率报价→前瞻逆向均值回归预期）与股市（按价格与过去收益报价→后视镜外推预期），提出债券 CMA 应从“100% 滚动收益率”角点解转向部分抵消 Carry/Rolldown，并指出剔除利率预期后的调查期限溢价（BRP）在未来或优于传统收益率曲线斜率作为债券短期超额收益预测因子。
---

# Bond Market Focus: Yield Curves and Mean Reverting Rate Expectations

## 1. 元数据与来源说明

- **标题**：Bond Market Focus: Yield Curves and Mean Reverting Rate Expectations（副标题：Understanding Return Expectations, Part 9）
- **作者**：Antti Ilmanen（Principal and Global Co-Head of Portfolio Solutions Group, AQR；致谢 Thomas Maloney 与 Mehul Sachdev）
- **机构归属**：`AQR`（`buy_side_quant`）
- **出版日期与版本核验**：PDF 首页落款 **October 2025**（无具体日号，故按规范取 `report_date: 2025-10-01`；PDF 元数据 `creationDate: 2025-09-30`，AQR 官网发布日期线索为 `2025-10-07`）。共 14 页（正文 + 附录 10 页，参考文献 + 披露 4 页）。
- **外部编号**：`AQR:ILMANEN_2025_YIELD_CURVES`（PDF 尾页 `Request ID: 392383`）
- **来源链接**：<https://www.aqr.com/Insights/Research/White-Papers/Bond-Market-Focus-Yield-Curves-and-Mean-Reverting-Rate-Expectations>
- **核验方式**：全文 14 页提取文本完整通读，视觉渲染核验 Page 4（Exhibit 1）、Page 6（Exhibit 2 文本核对）与 Page 7（Exhibit 3）。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 债券持有期收益与期限溢价恒等式（Appendix, pp. 9–10）

为简化表述（忽略凸性 convexity、滚降 rolldown 与信用风险效应），论文以 10 年期国债为长债、1 年期利率为短端无风险利率（采用 1 年期窗口从而省去年化项）：

1. **已实现 1 年期长债总收益**：
   $$H_{10} \approx Y_{10} - \mathrm{Duration}_{10} \cdot \Delta Y_{10}$$
2. **持有期维度债券风险溢价（$\mathrm{BRPH}$，又称期限溢价）**：
   $$\mathrm{BRPH} \equiv \mathbb{E}(\text{excess bond return over 1Y riskless rate}) \approx (Y_{10} - Y_1) - \mathrm{Duration}_{10} \cdot \mathbb{E}(\Delta Y_{10})$$
   在收益率曲线陡峭时，长债相对于短端无风险资产的初始利差 $(Y_{10} - Y_1)$ 构成抵御利率上行资本损失的“正 Carry 缓冲垫”；当利率维持不变（随机游走假设）时，长债赚取该缓冲垫收益。
3. **到期收益率分解（与 Part 8 三因子分解衔接，Footnote 16）**：
   $$Y_{10} \approx \mathbb{E}(\mathrm{avg}\,Y_1) + \mathrm{BRPY} \approx \mathbb{E}(\mathrm{avg}\,\mathrm{Inf}) + \mathbb{E}(\mathrm{avg}\,R_1) + \mathrm{BRPY}$$
   其中 $\mathrm{BRPY}$ 是债券存续期内各年预期 $\mathrm{BRPH}$ 的平均值。
4. **收益率曲线斜率（YC）的双重恒等式**：
   $$\mathrm{YC} \equiv Y_{10} - Y_1 = \underbrace{[\mathbb{E}(\mathrm{avg}\,Y_1) - Y_1]}_{\mathbb{E}(\Delta\,\mathrm{avg}\,Y_1)} + \mathrm{BRPY} \approx \mathrm{Duration}_{10} \cdot \mathbb{E}(\Delta Y_{10}) + \mathrm{BRPH}$$

### 2.2 两大极端假说与均值回归预期代理变量

- **纯粹预期假说（PEH）**：假定 $\mathrm{BRP} \equiv 0$（投资者风险中性），陡峭曲线完全等价于市场预期短端利率大幅上行，以精确抵消长债的初始票息优势。
- **随机游走假说（Random Walk）**：假定 $\mathbb{E}(\Delta Y) \equiv 0$，陡峭曲线完全反映久期风险溢价补偿（即 Fama-Bliss 1987 之后的学术主流观点，也是 AQR 过去十年债券 CMA 采用“滚动收益率 / 100% Carry+Rolldown”角点解的理论依据）。
- **均值回归预期代理信号（Exhibit 3, p. 6–7 & Footnote 10）**：
  $$\mathrm{DetrendedShortRate}_t = r_{3\mathrm{M}, t} - \frac{1}{120}\sum_{k=0}^{119} r_{3\mathrm{M}, t-k}$$
  当短端利率显著高于其过去 10 年滚动均值时，市场预期利率向历史均值回落，收益率曲线趋于平坦乃至倒挂；反之亦然。

### 2.3 对资本市场假设（CMA）的修正含义（Footnote 5 & Footnote 14）

- **10Y 国债 CMA**：过去 AQR 基于 Fama-Bliss 证据假设曲线不变（角点解：赚取全部 Carry + Rolldown）；论文明确提出或将离开角点解，**给 PEH 赋予一定权重，仅计入部分 Rolldown 收益（partial rolldown）**。
- **现金利率 CMA（未来十年）**：综合三项输入——当前短端利率（随机游走）、当前长端利率（PEH）以及经济学家调查共识预期（Survey）。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 数据口径

- **美国长周期利率与衰退期（1925–2025）**：St. Louis Fed FRED 数据库、NBER 衰退定义、AQR。
- **远期利率“毛发图（Hairchart）”（June 30, 1961 – June 30, 2025）**：美联储 Gurkaynak-Sack-Wright（2007）每日即期利率与 5 年期盈亏平衡远期利率路径，每年 6 月 30 日（作者生日）截取一条曲线。
- **调查与模型参考文献**：Best-Byrne-Ilmanen (1998)、Kim-Wright (2005)、Farmer-Nakamura-Steinsson (2024) 贝叶斯理性学习模型。

### 3.2 关键实证指标（原文精确数值）

| 指标 / 统计口径 | 样本区间 | 精确数值 | 备注与来源 |
|---|---|---:|---|
| 美国收益率曲线（10Y-3M）历史均值 | 过去百年（约 1925–2025） | **1.4%** | p. 5 正文 |
| YC 斜率周期波动区间 | 1925–2025 | **-200 bps 至 +400 bps** | p. 5 正文，无长期趋势 |
| 上行利率年代 YC 均值 | 1945–1981 | **1.0%** | p. 5 正文 |
| 下行利率年代 YC 均值 | 1982–2021 | **1.8%** | p. 5 正文（与 PEH 方向相反） |
| `YC (10Y-3M)` vs `3M - 10Y滚动均值` 相关系数 | Jan 1925 – Jun 2025 | **-0.7** | Exhibit 3 图内标示及 Footnote 10 |
| 去趋势短端利率五分位（由低到高）对应平均 YC | Jan 1925 – Jun 2025 | **2.7% / 1.7% / 1.6% / 1.0% / 0.2%** | Footnote 10（分位极值 -2.6% 至 +2.6%） |

### 3.3 核心实证结论

1. **斜率与长期 BRP 脱钩**：调查估计的 BRP 呈“山峰形”（1980s 初达峰、2010s 为负，与通胀不确定性相关），而 YC 斜率无长期趋势且在 1980s 初（BRP 最高时）深度倒挂、在 2010s（BRP 为负时）极度陡峭（p. 4–5）。
2. **均值回归预期与“谦卑效应”（Humbling Effect）**：Exhibit 2 显示，即便在 1981–82 双位数利率顶部，市场远期路径也仅温和看跌利率（1984 年甚至预期加息），因刚被 1970s 持续加息“打脸”；同理 2020–21 零利率底部，因长期预测加息失败，市场对均值回归的信心亦受压抑（p. 6）。进一步分析表明，**实际利率预期的均值回归强于通胀预期**（p. 7）。
3. **理性学习替代非理性指责**：传统 Fama-Bliss 回归隐含 FIRE（完全信息理性预期）假设，事后上帝视角赋予了计量经济学家当时无人知晓的长期利率中枢漂移信息；Farmer-Nakamura-Steinsson (2024) 证明，**贝叶斯理性学习者**在面临持续单向结构性意外时同样会犯下长达数十年的预测误差。因此，不能预期这种由“持续单向预测误差”带来的 YC 超额预测力在未来重演（p. 7–8）。
4. **跨资产预期形成机制不对称（p. 8–9）**：
   - **债券**：以收益率报价，天然前瞻且轻度逆向（均值回归），历史预测误差源于理性学习，**不应照搬为未来系统性错误**。
   - **股票**：以价格和过去收益率报价，受显著性（salience）驱动易陷入后视镜外推，分析师长期 EPS 增速预测具有负向择时能力，**应避免直接纳入客观 CMA**。

### 3.4 审计警示与原文瑕疵

- **图表标题明显笔误（已视觉核验 Page 4）**：Exhibit 1 的标题印刷为 `January 1983 – August 2025`，但横轴实际跨越 **1925–2025**（百年样本，与正文描述完全一致），系直接复制 Part 8 图表标题遗留的排版错误。
- **参考文献年份小出入**：正文第 8 页写作 `Farmer, Nakamura and Steinsson (2023)`，但 Footnote 11 与 References 第 11 页标注为 `2024`（JPE 132(10)）。
- **无直接量化回测表**：论文系理论综合与宏观预期框架白皮书，未给出具体可交易策略的夏普、换手率、交易成本或净值曲线；`BRP` 清理后的预测力改进方向属定性推断（Footnote 12）。
- **单国主导样本**：核心图 1–3 全部基于美国国债市场，未提供中国或新兴市场长端曲线的对应实证。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Futures（国债期货 TS/TF/T/TL）** | `direct` | 去趋势短端利率信号（`r_3M - mean_10Y(r_3M)` 或国内适配的 `DR007/R007/SHIBOR3M - 滚动均值`）与期限利差（`10Y-1Y`、`10Y-2Y`）仅需日/月频宏观利率数据（**无高频数据依赖**）；`survey-BRP` 需外部经济学家/机构利率调查数据（国内缺少长达数十年的 10Y 一致预期短率调查，可改用 Wind/彭博代理或货币政策中枢模型近似）。 | **用于国债期货曲线交易与久期预期过滤**：(1) 解读中国 10Y-1Y/10Y-3M 国债曲线陡平与倒挂时，切忌直接将全部斜率视为“风险溢价/Carry”，必须剥离短端利率相对滚动历史均值的偏离（均值回归预期成分）；(2) 若用于中长周期 Carry/Rolldown 策略，建议引入**部分 Rolldown 折扣系数**，避免在单向降息周期结束后过度高估静态骑乘收益；(3) 警惕国内利率中枢结构性下移阶段的“理性学习滞后”，不可简单照搬美债 1925–2025 的 1.4% 均值斜率锚。 |
| **Ashare_LFT（权益宏观择时/资产配置）** | `not_applicable` | 论文核心为债市定价与曲线预期分解；对股市仅提供“分析师 EPS 增长预测存在后视镜外推偏差，不应直接作为客观预期回报输入”的方法论警示。 | 可在权益大类配置模型中剔除卖方一致预期长期增速作为择时输入，并在利率择时模块引入 `3M - 滚动均值` 作为宏观点位参照。 |
| **hft_maker（高频做市）** | `not_applicable` | 低频月度/季度宏观框架，与微秒级/500ms 盘口做市无直接映射。 | 不适用。 |
