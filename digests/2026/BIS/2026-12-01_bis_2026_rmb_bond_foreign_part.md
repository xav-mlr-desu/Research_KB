---
schema_version: '2.0'
doc_id: bis_2026_rmb_bond_foreign_part
title: Foreign participation in the renminbi bond market
source_type: academic_paper
institution: BIS
institution_type: independent_research
source_channel: BIS Quarterly Review
series: BIS Quarterly Review, December 2026, pp. 49–62
authors:
- Jimmy Shek
- Andrew Wong
- Philip Wooldridge
- Sonya Zhu
report_date: '2026-12-01'
year: '2026'
publish_date: '2026-12-07'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cross_border
primary_assets:
- rates_bond
- credit_bond
applicable_assets:
- rates_bond
- credit_bond
- futures_treasury
- fx_crypto
- multi_asset
migration_matrix:
  cn_equity: not_applicable
  futures_commodity: not_applicable
  futures_index: not_applicable
  futures_treasury: direct
  etf_lof: adapt_needed
  convertible_bond: not_applicable
  options: not_applicable
research_domain: asset_allocation_fof
strategy_tracks:
- treasury_rates_curve
- hk_cross_border
- allweather_risk_parity
economic_l1:
- valuation_carry_term
- order_flow_positioning
- macro_cross_asset
economic_l2:
- rates_yield_curve_carry
- northbound_foreign_flow
- liquidity_rates_fx
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- rates_macro_indicators
- holdings_flow_inst
reproducibility: needs_alt_or_external_data
methodology:
- statistical_econometric
- pricing_arbitrage
- convex_portfolio_opt
kb_status: tier1_verified
external_report_ids:
- BIS:QR202612_RMB_BOND
source_url: https://www.bis.org/publications/qr-202612/foreign-participation-renminbi-bond-market
digest_rel_path: digests/2026/BIS/2026-12-01_bis_2026_rmb_bond_foreign_part.md
abstract: 本文刊于《BIS Quarterly Review》（2026年12月，pp.49–62），系统梳理人民币债券市场（截至2026年6月末存量30.9万亿美元，超越欧元债市30.4万亿美元跃居全球第二，仅次于美元债市76.3万亿美元）的外资发行与投资结构演变。研究发现，资本项目渐进开放、市场基础设施完善（2018年DVP与外资评级独资、2025年境外机构在岸回购、2026年央行储备管理人回购便利及境内外中国国债期货推出）以及跨境贸易与FDI人民币结算上升共同推动人民币国际化；但2022年后中美10年期国债利差倒挂导致外资角色明显向“融资货币”而非“投资货币”倾斜。截至2026年9月末，熊猫债与点心债（国际债口径）合计存量由2021年末的1,490亿美元增至4,430亿美元（其中点心债3,600亿美元），但非居民发行人占比仅1%（远低于美元19%、欧元18%），且中资境外关联机构仍为主力；截至2026年6月末，外资持债上限估算约6,150亿美元（占总存量2%），其中官方外汇储备管理人占45%、境外银行占29%、私募基金及其他机构占26%，外资持有CGB占比由2021年峰值11%回落至2025年末5%，2025年CGB现货年换手率仅2.6倍（美债为9.0倍）。Box A量化显示2023年6月–2026年6月CGB与美债周度收益率变动相关性转负，在汇率全对冲G7国债组合中按中国2025年GDP权重（27%）配置CGB可单调提升事后收益并降低波动率。此外，在/离岸交叉货币基差（XCCY basis）分化与信用利差错配创造了套利与融资节省空间：2023年末–2024年中离岸银行借在岸掉期套利推升持债创高，2023–2026年投资级发行人发5年期点心债并掉期为美元可较直发美元债节省10–30 bp。
---

# Foreign participation in the renminbi bond market

## 1. 元数据与来源说明

- **标题**：Foreign participation in the renminbi bond market
- **作者**：Jimmy Shek（BIS）、Andrew Wong（HKMA）、Philip Wooldridge（BIS）、Sonya Zhu（BIS）
- **机构归属**：`BIS`（`independent_research`）
- **刊物与日期**：*BIS Quarterly Review*, December 2026, pp. 49–62（共 14 页；PDF 内仅印月年 `December 2026`，故 `report_date` 取 `2026-12-01`；PDF 文件生成日期及 BIS 官网发布线索为 `2026-12-07`）
- **来源链接**：<https://www.bis.org/publications/qr-202612/foreign-participation-renminbi-bond-market>
- **核验方式**：全文 14 页提取文本完整通读，并用 `fitz` 渲染视觉核验 PDF 第 2、9、10、11 页（Graph 1、Graph A1、Graph 6、Graph 7），严格区分正文/尾注精确数值与图面近似读数。

## 2. 核心数学框架、精确公式与实现口径

本文为政策与市场结构分析文章，核心量化口径集中在国际债与外资持债统计恒等式（Table 1、Annex A）、G7+CGB 跨国债分散化组合（Box A）以及在/离岸交叉货币基差与跨币种发债节省估算（Graph 6 尾注）。

### 2.1 在/离岸人民币债券分类与外资持债上限估算（Table 1, Annex A Table A.1）

BIS 以**注册域（ISIN）、上市地、适用法律**三项任一异于发行人居住地界定“国际债务证券”（IDS），并明确将**中国香港视为中国内地以外的非居民市场**：

- **Panda bonds（熊猫债）**：非居民（含中资境外关联方与外国发行人）在中国内地（在岸 CNY）发行的债券。
- **Dim Sum bonds（点心债）**：居民或非居民在中国内地以外（离岸 CNH）发行的债券。

由于南向债券通（Southbound Bond Connect）与 QDII 未披露币种拆分，作者采用**上限法（upper bound）**估算非居民持有人民币债券总额 $A$（Annex A Table A.1）：

$$A = B + C - D - E = F + G + H + I$$

- $B$：非居民持有在岸人民币债券（CEIC、PBC）；
- $C$：离岸人民币债券（点心债）存量（BIS IDS + Wind，较官方 BIS 统计额额外补齐了 Wind 口径熊猫债及央行在香港发行的离岸央票，但仍未完全涵盖离岸大额存单 NCD）；
- $D$：中国内地银行持有的离岸人民币债券（剔除内地存款类机构持有的熊猫债，BIS LBS / CEIC）；
- $E$：39 只无美元投资 mandate 的 QDII 债券基金资产（Wind，作为居民持有离岸人民币债的**下限**）；
- 持有人拆分：$F$（官方外汇储备，IMF COFER）+ $G$（境外银行，BIS LBS）+ $H$（境外投资基金，LSEG Lipper）+ $I$（残差未分配：险资、养老金、对冲基金、主权财富基金等）。

> 若极端假设南向债券通全部持仓均为人民币计价，则居民离岸持仓估计值将放大数倍（Graph 2.C），因此正文 $A$ 明确为**外资持债上限估算**。

### 2.2 在/离岸 1 年期交叉货币基差（Graph 6.A Endnote）

对在岸（USD/CNY）与离岸（USD/CNH）市场分别定义 1 年期 FX 远期隐含交叉货币基差掉期利差（周均值，单位 bp）：

$$\mathrm{Basis}^{\text{onshore/offshore}}_{1Y} = y^{\text{implied, FX fwd}}_{1Y}(\text{USD/CNY or USD/CNH}) - y^{\text{CGB}}_{1Y}$$

基差为负表示**通过 FX 掉期融入美元比直接在美元现货市场融资更昂贵**；反之，对持有美元的离岸机构而言，在在岸市场将美元掉期为人民币并配置同期限存单（CD）或短债，可获得相对离岸市场更高的无风险/低信用风险人民币收益。

### 2.3 点心债掉期美元融资成本节省（Graph 6.C Endnote）

文章用两种方法估算 5 年期投资级发行人“发点心债 + 掉期成美元”较“直发 5 年期美元债”的成本节省（正值代表发点心债更省钱，季度值取月度算术平均）：

1. **信用利差法（Credit spread approach）**：
   $$\mathrm{Saving}^{\text{CS}} = \left(\mathrm{CS}^{\text{USD}}_{\text{fin}} - \mathrm{CS}^{\text{DimSum}}_{\text{fin}}\right) + \left(y^{\text{UST}\to\text{RMB, offshore}}_{5Y} - y^{\text{CGB, offshore}}_{5Y}\right)$$
2. **收益率法（Yield approach，引自 Xu and Singh, 2026）**：比较离岸市场银行发行的 4–6 年期美元债与人民币债发行收益率，经 5 年期利率互换（IRS）与交叉货币互换（CCS）统一转换至浮动利率及人民币端后的利差。

### 2.4 CGB–G7 跨国国债分散化组合（Box A, Graph A1）

遵循 Kroencke et al. (2014) 方法，使用 7–10 年期摩根大通政府债券指数（JPM GBI）月度总收益与 1 个月外汇远期全对冲至美元，构建“GDP 加权 G7 国债 + 权重为 $w \in [0, 1]$ 的 CGB”月度再平衡组合（G7 内部在扣除中国权重后按 GDP 再分配，2025 年中国 GDP 权重为 **27%**）。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 市场规模、结构与流动性精确指标（正文 + Graph 1/2/5/7 核验）

| 指标 | 时间点/区间 | 精确数值 | 数据口径/来源 |
|---|---|---:|---|
| 全球债市存量排名（USD / RMB / EUR / JPY / GBP） | 2026-06 末 | **76.3 / 30.9 / 30.4 / 10.2 / 4.7** 万亿美元 | Graph 1.A 图面直标精确值（国内+国际债，对数轴） |
| 国际 RMB 债（熊猫+点心）存量 | 2021 末 → 2026-09 末 | **1,490亿 → 4,430亿** 美元（点心债 **3,600亿** 美元） | 正文 p.51（含中资境外关联机构及境内居民离岸发行） |
| 非居民发行占该币种债市总存量比重 | 2026-09 末 | RMB **1%**；USD **19%**；EUR **18%** | 正文 p.51（注：Graph 1.B 脚注写截至 2026-06 末，图面 RMB 接近 ~1%） |
| 外资持有 RMB 债存量（上限估算） | 2021 峰值 → 2026-06 末 | 近 **8,000亿** → **6,150亿** 美元（占总存量 **2%**） | 正文 p.51（Annex A 上限法） |
| 外资持有人结构（占外资持债） | 2026-06 末 | 储备管理人 **45%**（2018年曾达 **68%**）；境外银行 **29%**；私募基金及其他 **26%** | 正文 pp.52–53 |
| 外资持债券种集中度 | 2026-06 末 | 国债（CGB）**48%**；政策性银行债 **17%** | 正文 p.56（与全球指数仅纳入这两类直接相关） |
| 外资持有 CGB 占存量比重 | 2021 峰值 → 2025 末 | **11% → 5%** | 正文 p.59（CCDC + SHCH 托管口径） |
| 2025 年现券年换手率（成交额/均值存量） | 2025 全年 | CGB **2.6 倍** vs US Treasuries **9.0 倍** | 正文 p.59（图面显示 CA >12.5、GB/DE 约 3.5–4.5、JP ~2.4、IN ~1.0） |
| RMB 外汇衍生品日均成交额 | 2019–2025 | **增至约 3 倍**（Graph 3.A 显示 2025 年 4 月 FX 约 800–900? *见下方注*） | 正文 p.53（BIS 三年调查，单位请以原图双轴核对） |

> *核验注*：Graph 3.A（文本轴标签显示左轴 IR 0–500 USD bn，右轴 FX 0–100? 原图未渲染，不作近似读数引述）；本文正文精确引用“tripled”。另：Graph 1.B 与正文时间截点差 1 个季度（正文 p.51 写 end-September 2026 的 1%/19%/18%，Graph 1.B 脚注写 end-June 2026），属原文轻微口径差。

### 3.2 关键制度时间表与开放里程碑（正文 pp.51–55）

- **发行端（熊猫债）**：2005 年 IFC/ADB 首单；**2023 年起允许募集资金汇出境外**（需在注册文件中明确用途并受监管）。
- **投资端**：2002 年 QFII → 2010 年 CIBM Direct → 2011 年 RQFII → **2017 年北向债券通** → 2019 年取消投资额度 → 2020 年合并为 QFI；**南向债券通 2021 年推出**，2026 年中最新扩容额度（仍保留额度限制）。
- **国际指数纳入**：2016-10 IMF SDR 篮子；2019-04 彭博全球综合指数（20 个月分步）；2020-02 摩根大通 GBI-EM（上限 10%，**2026 年上半年下调至 9%**）；2021-11 富时 WGBI（36 个月分步）。
- **市场基础设施与对冲工具**：2018 年跨境 DVP 结算与外资评级独资；2025 年开放境外机构参与在岸回购；**2026 年**人民银行推出储备管理人回购便利、**开放境外机构交易在岸国债期货（仅限套期保值）**、**推出离岸国债期货（无单边持仓限制，但多数境内机构无法接入）**。

### 3.3 Box A 跨国分散化与 Graph 6 价差套利核心发现

- **CGB–UST 收益率相关性反转（Box A, Graph A1.A）**：7–10 年期周度收益率变动相关系数由 2016–19 年的约 **0.4**（与日债相近）降至 **2023 年 6 月–2026 年 6 月的负值区间**（图面视觉近似读数约 **-0.1 至 -0.15**，而多数发达/新兴经济体升至 0.4–0.85），主因中国低通胀与货币宽松周期与欧美分化。
- **G7+CGB 组合（Box A, Graph A1.B）**：2007-01 至 2026-06 全样本中，纯 G7（$w=0$）事后年化收益 **3.4%**、波动率 **24%**（原文直述；*图面视觉注：红色点簇横轴 Standard deviation 位于约 12%–22%，而正文写 24%，疑似笔误或图轴/全对冲口径差异，审计时须警惕！*）；CGB 权重由 0% 增至 **27%**（2025 中国 GDP 权重）时，收益单调上升、波动率单调下降。2023-06 至 2026-06 期间 7–10 年期 CGB 收益率由约 **2.7% 下行至 1.7%**，显著抬高组合夏普。
- **在/离岸基差与发债套利（Graph 6.A & 6.C，图面近似读数）**：
  - 2023 年末–2024 年中，在岸 1 年期 XCCY basis 跌至约 **-75 至 -100 bp**，显著低于离岸（约 **-10 至 +20 bp**），境外银行通过“在岸掉期美元→人民币 + 买 CD/短债”套利，推升境外银行持有人民币债至 2024 年峰值约 **1,400–1,600 亿美元**（银行+非银合计峰值超 2,000 亿美元，视觉近似）。
  - 2023–2026 年间投资级发行人发 5 年期点心债并掉期为美元，**较直发美元债节省 10–30 bp**（正文精确值；Graph 6.C 显示 2023–2024 峰值一度接近 +50 bp）。

### 3.4 审计警示与原文瑕疵

1. **Box A 的“事后回测”局限与 24% 波动率疑点**：作者明确提示 CGB 高夏普与负相关系事后（ex post）2023–2026 利率单边下行期驱动，**未必能外推未来**；且正文写 G7 组合波动率为 “24%”，而视觉核验 Graph A1.B（PDF p.9）红点起点横轴位于 **~21%–22%**（远高于一般对冲主权债 5–8% 的年化波动率，可能为单位口径/杠杆或作者计算未标明的特殊定义），引用时必须注明存疑。
2. **外资持债统计偏差**：Annex A 明确 $A$ 为上限估算（南向通币种未拆），且未完整覆盖离岸 NCD；同时表 1 口径中香港属于非居民，在解读“外资参与度”时需剥离中资企业境外子公司（Graph 4.B，2026 年中国科技公司成为重要发行人）。
3. **跨月/跨季度截点差**：Graph 1.B 脚注写 end-June 2026，正文写 end-September 2026；非居民占总存量约 1%。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Futures（国债期货 T/TL/TF/TS）** | `direct` | 境内国债期货、CGB 现券收益率、UST 7–10Y 收益率、离岸 CNH/在岸 CNY 远期与掉期点（Wind/Bloomberg/CFETS 日频可得），**无需 L3/高频盘口**。 | (1) 密切跟踪 **2026 年境外机构获批交易在岸国债期货（仅限套保）及离岸国债期货上市**带来的期现基差与跨市场套利机会；(2) 构建 **1Y 在/离岸 XCCY basis 利差监控**，捕捉离岸银行套利流对境内短端 NCD/国债利率的边际冲击（2024 年已实证主导境外银行加仓）；(3) 在利率趋势/跨市场配置模型中将 `corr(Δy_CGB, Δy_UST)` 作为宏观周期解耦/耦合状态指标。 |
| **Ashare_LFT（A 股低频/ETF/跨境配置）** | `adapt_needed` | 跨境利率差与汇率远期隐含成本（日频），结合港股/跨境债 ETF 与中资科技股离岸点心债发行数据。 | 关注低 RMB 利率环境下的“境内融资→境外投资/对冲”资金流效应，尤其 2026 年中国科技企业增发离岸点心债对相关标的融资成本与股债替代关系的映射；不直接用于 A 股个股日频 alpha。 |
| **hft_maker（高频做市）** | `not_applicable` | 本文为月/季/年度宏观市场结构研究，无微观盘口/成交订单流信号。 | 无直接高频做市策略映射，仅作为离岸/在岸国债期货新合约上市初期的流动性生态背景参考。 |
