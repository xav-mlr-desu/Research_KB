---
schema_version: '2.0'
doc_id: aqr_ilmanen_2025_diversifying_alts
title: Diversifying Alternatives and the Rearview Mirror
source_type: academic_paper
institution: AQR
institution_type: buy_side_quant
source_channel: AQR White Papers
series: Understanding Return Expectations, Part 10
authors:
- Antti Ilmanen
- Thomas Maloney
report_date: '2025-11-03'
year: '2025'
publish_date: '2025-11-03'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- futures_commodity
- futures_index
- equity
applicable_assets:
- multi_asset
- equity
- futures_commodity
- futures_index
- futures_treasury
- fund_public_private
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: adapt_needed
  convertible_bond: not_applicable
  options: not_applicable
research_domain: asset_allocation_fof
strategy_tracks:
- allweather_risk_parity
- cta_trend_momentum
- fof_fund_selection
- cs_multifactor
economic_l1:
- behavioral_crowding
- ml_composite_meta
- momentum_trend
economic_l2:
- crowding_bubble_risk
- multi_factor_combiner
- ts_momentum
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- price_daily_ohlcv
- fundamental_pit
- analyst_consensus
reproducibility: conceptual_only
methodology:
- statistical_econometric
- cross_sectional_sorting
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- AQR:ILMANEN_2025_DIVERSIFYING_ALTS
source_url: https://www.aqr.com/Insights/Research/White-Papers/Diversifying-Alternatives-and-the-Rearview-Mirror
digest_rel_path: digests/2025/AQR/2025-11-03_aqr_ilmanen_2025_diversifying_alts.md
abstract: 论文（AQR《Understanding Return Expectations》第 10 篇）剖析液态分散化另类策略（多空因子、趋势跟踪、股票市场中性与宏观对冲基金）的客观收益预期与投资者主观行为偏差之间的张力。在客观层面，1994–2025 年间 50% HFR 股票市场中性 + 50% HFR 宏观对冲基金的等权组合实现全样本夏普 0.79（净值费后），显著高于 S&P 500 的 0.59（毛收益），且与美股滚动 3 年平均相关性仅 0.36。但在主观层面，“小数定律（忽略抽样误差）”与“短视损失厌恶”叠加股票长牛短熊的不对称周期，导致后视镜思维（rearview mirror mindset）在核心 60/40 组合过去 10 年表现优异后系统性压低对分散化另类策略的配置——正如 1880–2025 滚动 10 年 60/40 夏普周期（全样本均值 0.4）反复上演的“牛市嫌弃拖累→危机追高分散”错位。论文提出四项克服机制（预期教育、以组合贡献替代单品考核、整合化/内生分散产品、渐进式分批建仓）及三类无需逆势做空牛市的落地架构（广谱选股 Alpha、便携式 Alpha/Return Stacking 叠加、以及可多空自适应的趋势跟踪）。附录揭示私募股权（PE）1986–2025 年相对 Russell 3000 的 3%/yr 超额收益几乎全部来自 2000–2008 年九年窗口，并详述 AQR 公开股、债券、PE 与现金的 CMA 计算口径。
---

# Diversifying Alternatives and the Rearview Mirror

## 1. 元数据与来源说明

- **标题**：Diversifying Alternatives and the Rearview Mirror（副标题：Understanding Return Expectations, Part 10）
- **作者**：Antti Ilmanen（Principal and Global Co-Head of Portfolio Solutions Group）、Thomas Maloney（Managing Director and European Head of Portfolio Solutions Group）
- **机构归属**：`AQR`（`buy_side_quant`）
- **出版日期与版本核验**：PDF 首页落款 **November 2025**，PDF 元数据 `creationDate: 2025-10-29`；具体发布日 **2025-11-03** 由同批 AQR 报告 *Hold the Dip* 第 18 页参考文献（`AQR whitepaper, November 3, 2025`）精确交叉核验，并与任务线索一致。共 13 页（正文 7 页，附录 2 页，参考文献与披露 4 页）。
- **利益冲突声明**：作者在首页 Footnote 1 明确披露，该文是本系列中最贴近 AQR 自身分散化另类策略商业利益的一篇。
- **外部编号**：`AQR:ILMANEN_2025_DIVERSIFYING_ALTS`（PDF 尾页 `Request ID: 399079`）
- **来源链接**：<https://www.aqr.com/Insights/Research/White-Papers/Diversifying-Alternatives-and-the-Rearview-Mirror>
- **核验方式**：全文 13 页提取文本完整通读，视觉渲染核验 Page 2（Exhibit 1）、Page 5（Exhibit 3）与 Page 6（Exhibit 4、Exhibit 5）。

## 2. 核心框架、CMA 计算口径与组合治理机制

### 2.1 AQR 资本市场假设（CMA）方法论（Appendix p. 9）

论文附录详列 Exhibit 4 中“未来 10 年 AQR CMA”的计算口径（数据截至 Sep 30, 2025）：

- **公开股票（Public Equity）**：预期实际收益为两种估计的等权平均：
  1. 经 10 年窗口盈利增长调整后的 `1 / CAPE × 0.5`（派息假设 50%）+ `1.8%` 假设实际 EPS 增速；
  2. 股息率 + 10 年平滑净回购率 + 估计总派息增速（30 年平滑盈利增速与预测 GDP 增速的均值）。
  再加上基于调查的长期预期通胀得到名义收益。
- **债券（Bonds）**：当前信用利差打 50% 折扣 + 久期匹配国债收益率 + 国债及利差滚降（rolldown）+ 凸性收益 − 方差拖累（variance drag）。
- **私募股权（Private Equity）**：无杠杆实际收益 = `(0.5 × EBITDA/EV) × 0.5`（假设派息率）+ `3%` 假设实际增速；加杠杆实际收益 = 无杠杆收益 + 杠杆率 × (无杠杆收益 − 债务成本) + 估值倍数扩张 − 预估费用；再加调查预期通胀。
- **分散化对冲基金（Diversifying Hedge Funds）**：假设在行业层面交付股票 Beta 与另类风险溢价（ARP）的组合。
- **现金（Cash）**：三项输入等权平均——当前现金利率、当前 10Y 债券收益率、以及调查估计的未来十年平均短期利率。

### 2.2 客观收益 vs 主观偏差框架

- **客观端**：多空策略无直接“收益率”锚，但夏普的“主动管理零和算术”仅约束全部主动管理人之和；基于风险补偿或行为偏差的规则化策略（Value、Momentum、Quality、Low Beta、Time Series Momentum）具有长期显著正溢价，即便扣除选择偏差、交易成本与拥挤衰减的“部分但非全部”后仍非零（p. 2–3）。
- **主观端两大行为偏差（p. 4）**：
  1. **小数定律（Law of Small Numbers，Kahneman & Tversky 1971）**：低估抽样波动（运气）与正常回撤分布宽度；
  2. **短视损失厌恶（Myopic Loss Aversion，Benartzi & Thaler 1995）**：在过短评估窗口内损失痛苦远大于盈利愉悦，叠加牛长熊短周期特征，诱发对分散化资产的追涨杀跌与过早清仓。

### 2.3 四项耐心投资治理方案与三类“不对抗牛市”的配置路径（p. 6–7）

- **治理四支柱**：(1) 事前预期教育（明确何为“正常”差月/差年）；(2) 更聪明的绩效归因（以**组合贡献**而非单品收益 line-item 评估，突出股权 Beta/相关性与更长滚动窗口）；(3) **整合化投资（Integrated Investments）**——将低相关另类策略与股票 Beta 或多策略打包为单一科目，内生消化波动痛苦；(4) 渐进式分批建仓（regret minimizer）。
- **三类无须大额逆势押注的实施路径**：(1) 在主动权益中采用广谱多因子 Alpha 收割，避免重仓押注/做空特定赛道或 AI 主题；(2) 将分散化另类策略作为叠加层（**Portable Alpha / Return Stacking**）而非取代股票 Beta；(3) 引入可多空双向跟随的动态策略（如**趋势跟踪**），在长熊市与通胀冲击中提供保护而不与牛市对抗。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 关键实证指标汇总（原文精确数值 + 视觉近似区分）

| 指标 / 资产组合 | 样本区间 | 精确数值（原文/图注） | 说明 |
|---|---|---:|---|
| 对冲基金分散组合（50% HFR EMN + 50% HFR Macro，净值）全样本夏普 | Jan 1994 – Sep 2025 | **0.79** | Exhibit 2A 图注 |
| S&P 500（毛收益）全样本夏普 | Jan 1994 – Sep 2025 | **0.59** | Exhibit 2A 图注 |
| 对冲基金组合 vs S&P 500 滚动 3 年平均相关性 | Jan 1994 – Sep 2025 | **0.36** | Exhibit 2B 图注 |
| 美国 60/40 组合全样本夏普（60%美股/40%美10Y，毛收益） | Jan 1880 – Sep 2025 | **0.4** | Exhibit 5 图内标注（视觉见 ~1950s/1990s/2010s 高点 1.2–1.5，~1920s/1970s/2008 低谷 -0.3 至 -0.4） |
| Cambridge Associates PE vs Russell 3000 年化超额收益 | 1986–2025（39 年） | **+3% p.a.** | 附录 p. 8：几乎全部来自 **2000–2008** 九年窗口，前后基本持平 |
| Horizon Actuarial 机构共识 PE 未来 10 年复合预期 | 2014–2025 逐年调查 | **9.7%–9.5%–9.6%–9.4%–8.9%–9.0%–9.2%–9.0%–9.1%–9.5%–9.2%–9.2%** | 附录 p. 9：波动极窄仅 **0.8%**，每年均比次高资产高 2–3% |

**Exhibit 4 视觉近似读数（Page 6，非原文表格精确值，仅供量级对照，截至 Sep 30, 2025）**：
- **U.S. LC Equity**：过去 10Y 实际年化 **≈15%** vs 机构共识 CMA **≈6.4%** / AQR CMA **≈6.3%**（剧烈负落差）。
- **Private Equity**（滞后 6 个月）：过去 10Y **≈13.7%** vs 机构共识 **≈9.2%** / AQR CMA **≈5.8%**。
- **Commodities**：过去 10Y **≈3.9%** vs 机构共识 **≈4.7%** / AQR CMA **≈6.8%**。
- **Diversifying HFs**：过去 10Y **≈3.9%** vs 机构共识 **≈5.9%** / AQR CMA **≈5.9%**。
- **Trend (SG Trend)**：过去 10Y **≈3.0%** vs 机构共识 **NA** / AQR CMA **≈5.7%**。
- **U.S. IG Bonds**：过去 10Y **≈1.8%** vs 机构共识 **≈5.0%** / AQR CMA **≈4.9%**。

**Exhibit 1 视觉核验（Page 2，1927–2025 美股五分位）**：
- Value（BM）与 Momentum（12M）的 1→5 分位超额年化收益呈清晰单调阶梯（Value Q1 ≈12.5% → Q5 ≈8%，Momentum Q1 ≈12.6% → Q5 ≈3.4%）；Quality 与 Low Beta（1957–2025）的 Q1→Q5 夏普比率同样单调下降（Quality ≈0.57→0.17，Low Beta ≈0.63→0.29）；Trend（1985–2025）累计曲线 2015 年后陷入长达约十年的横盘（~450%–500% 区间），印证正文所述“后视镜窗口恰逢分散化策略低谷”。

### 3.2 审计警示与原文瑕疵

- **口径非对称**：Exhibit 2 比较中对冲基金指数为**费后净值**而 S&P 500 为**费前毛值**（相对保守地利好 S&P 500），但 HFR 指数仍可能存在幸存者偏差与回填偏差（作者在 Footnote 4 承认）；Exhibit 3 同样是 Global 60/40 毛值 vs SG Trend 净值。
- **私募股权不含在“分散化另类”中**：作者在 Footnote 3 明确排除私募资产（高股票/信用 Beta，仅靠估值平滑伪造低波动）。
- **无精确表格与策略代码**：Exhibit 4 的各资产 CMA 与过去 10 年收益仅以柱状图呈现，附录只列出代理指数与公式文字，未提供 Exact Numeric Table。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Futures（商品/股指/国债期货 CTA）** | `direct` | 依赖多策略与基础资产月频净值序列计算滚动相关性、夏普与收益贡献；CMA 估值差指标在权益端需 `CAPE/股息率/回购`，期货端可参考远期贴水与宏观利率。 | **组合架构与客户沟通模板**：(1) 对内部 CTA / 另类多空子策略考核**必须切换到组合增量贡献（边际夏普/危机期回撤缓释）**而非独立月度 PnL，防止在权益牛市末尾砍掉危机保护仓位；(2) 利用股指期货低资金占用优势搭建 **Portable Alpha / Return Stacking**（如沪深 300/中证 500/中证 1000 股指贴水多头叠加商品 CTA 多空 Alpha），化解“持有分散化策略踏空牛市”的治理痛点。 |
| **Ashare_LFT（权益多因子/FOF）** | `adapt_needed` | 需多因子/量化选股与沪深 300/中证全指基准的净值、以及国内市场 `EP/BP/股息率/回购` 等估值数据。 | 借鉴两项实操准则：(1) 量化多因子产品应控制行业/主题暴露，避免演化为对“AI/小盘”的单边押注；(2) 引入类似 Exhibit 4 的“过去 5–10 年已实现收益 vs 估值隐含预期收益（Rearview Mirror Gap）”监测仪表盘，防范资金在红利/成长风格拥挤高点追高。 |
| **hft_maker（高频做市）** | `not_applicable` | 长期资产配置与行为金融治理报告。 | 仅在多策略资金分配委员会层面参考：高频做市与趋势策略均具备低股债相关性，但需防范在短暂平静期因单月收益下滑而盲目收缩风控预算。 |
