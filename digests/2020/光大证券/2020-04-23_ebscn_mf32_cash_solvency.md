---
schema_version: '2.0'
doc_id: pdf_ebscn_mf32_cash_solvency_2020
title: 多因子系列报告之三十二：现金偿债因子，规避企业潜在财务风险
source_type: broker_pdf
institution: 光大证券
institution_type: sellside_broker
source_channel: Quant-Report
series: 光大多因子系列报告
authors:
- 古翔
- 周萧潇
- 刘均伟
report_date: '2020-04-23'
year: '2020'
publish_date: '2020-04-23'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- convertible_bond
- etf_lof
migration_matrix:
  cn_equity: native
  futures_commodity: not_applicable
  futures_index: not_applicable
  futures_treasury: not_applicable
  etf_lof: adapt_needed
  convertible_bond: direct
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- quant_fundamental
- industry_rotation
- cbond_multifactor_doublelow
economic_l1:
- fundamental_quality_growth
economic_l2:
- investment_leverage_solvency
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- fundamental_pit
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- '4222560'
source_url: https://github.com/hanzixuan/Quant-Report
digest_rel_path: digests/2020/光大证券/2020-04-23_ebscn_mf32_cash_solvency.md
abstract: 光大证券多因子系列之三十二（非金融企业，2010–2019.12）针对短期偿债危机（如康得新/康美事件）构建三大现金偿债指标：M1 = (广义现金 + OCF_TTM) / 短期有息负债、M2 = (广义现金 + OCF_TTM - 短期有息负债) / 总资产、M3 = (广义现金 - 短期有息负债) / 总资产（其中短期有息负债 = 短期借款 + 应付短期债券 + 一年内到期非流动负债）。发现绝对水平 IC 偏弱（M2 IC 1.43%/IR 0.14），但 8 季度波动稳定性（Stability 2 = -std_8q(M2)）与传统因子低相关且中性化后稳健有效（IC 0.7%/IR 0.30，建材 IR 0.28/交运 0.22）。两类核心落地：（1）行业轮动（市值加权 Stability 1 = -|qoq|，选前 10% 非金融中信一级行业，2010.02–2019.12 零费）：年化 13.59%、超额 +7.8%（IR 0.75/相对回撤 -13.9%，长期重仓食品饮料）；（2）个股底部排雷（行业内 M1 后 10%，2009–2019.12）：年化跑输 -3.2%（IR -0.66），2016 年信用去杠杆后持续年均跑输超 4%（-3.5%/-6.7%/-4.8%/-9.0%），仅在 2009/2014/2015 宽松牛市失效；并给出轻/重资产硬性风险警戒线。
---

# 多因子系列报告之三十二：现金偿债因子，规避企业潜在财务风险

## 1. 指标定义（非金融行业，PIT 财报）
- **广义现金**：$\text{Cash} = \text{货币资金} + \text{交易性金融资产}$
- **短期有息负债**：$\text{ST\_Debt} = \text{短期借款} + \text{应付短期债券} + \text{一年内到期的非流动负债}$
- **三类偿债水平指标**：
  1. $M_1 = \frac{\text{Cash} + \text{OCF}_{\text{TTM}}}{\text{ST\_Debt}}$（现金覆盖倍数，零短债需设上限截断）；
  2. $M_2 = \frac{\text{Cash} + \text{OCF}_{\text{TTM}} - \text{ST\_Debt}}{\text{TotalAssets}}$（净现金覆盖总资产比，天然无零分母问题）；
  3. $M_3 = \frac{\text{Cash} - \text{ST\_Debt}}{\text{TotalAssets}}$（静态存量现金缺口比）。
- **两类稳定性衍生因子**：
  - `Stability 1`：$-|\Delta_{\text{qoq}} M|$（短期偿债能力环比变动绝对值的负值）；
  - `Stability 2`：$-\text{std}_{8q}(M_2)$（近 8 季度 $M_2$ 波动率的负值）。

## 2. 核心实证结果（2009/2010 至 2019-12）

| 应用场景 | 核心因子与规则 | 实证指标 | 边界条件与特征 |
|---|---|---|---|
| 个股水平排序 | `M2`（全 A 非金融） | IC `1.43%` / IR `0.14` | 线性选股能力弱 |
| **个股稳定性排序** | **`Stability 2 = -std_8q(M2)`** | 原始 IC `1.27%`/IR `0.26`；**行业市值中性 IC `0.7%`/IR `0.30`** | 与主流因子相关性极低；**建材（IC 3.6%/IR 0.28）、交运（2.5%/0.22）**最强 |
| **行业轮动（零费）** | 市值加权 `Stability 1`，选前 10% 非金融中信一级（2010.02–2019.12） | **年化 `13.59%`、超额 `+7.8%`、IR `0.75`、相对回撤 `-13.9%`** | 组合高度偏好稳定现金牛板块（如**食品饮料**） |
| **个股信用排雷** | 行业内 `M1` 后 10%（2009–2019.12） | 全期年化跑输 **`-3.2%`**（IR `-0.66`）；**2016–2019 连续跑输 `-3.5% / -6.7% / -4.8% / -9.0%`** | 在宽松 M1 / 牛市大潮（**2009、2014、2015**）中失效 |

- **实操财务警戒红线（报告推荐阈值）**：
  - **轻资产行业**：现金短债覆盖率 $M_1 < 40\%$ 或净现金缺口占总资产 $> 10\%$（$M_2 < -10\%$）；
  - **重资产行业**：现金短债覆盖率 $M_1 < 30\%$ 或净现金缺口占总资产 $> 20\%$（$M_2 < -20\%$）。

## 3. 审计发现（PDF 笔误与逻辑核验）
1. **两处 PDF 内部排版错误**：
   - 第 12 页正文写道“其 IC、IR 为负数”，而紧随其后的表 4 显示均为正值（因报告在制表前已对标准差取了负号翻转方向，正文未同步更新）。
   - 表 6 标题/标注写“股票等分为 10 组”，但正文描述为行业 5 分组 / 取前 10% 行业（约 2–3 个非金融一级行业），行业集中度极高且单靠 2016–2019 食品饮料超级周期拉升明显，**该行业轮动策略外推须高度谨慎**。
2. **存贷双高盲区**：康得新/康美药业案中账面“货币资金”存在大额受限资金或虚增存款，`M1/M2` 仅用账面未扣除“受限货币资金”的口径无法单靠自身识别财务造假，实盘必须联合**受限资金占比 + 利息收入/平均货币资金收益率异常低**两项反舞弊指标。

## 4. 跨资产迁移评估
- **可转债与信用债（`direct`）**：`M1/M2` 警戒红线及 `Stability 2` 可直接接入可转债正股信用防雷库，结合第 30 篇 `ILR > 50%` 构成完整的“杠杆 + 短期流动性偿债”双维度排雷防线。
- **A 股指增（`native`）**：用于全 A / 中证 500 底部 10% 负面剔除（在信用偏紧周期贡献显著避雷超额，宽松牛市则适当放松约束）。
- **期货 / HFT**：不适用。
