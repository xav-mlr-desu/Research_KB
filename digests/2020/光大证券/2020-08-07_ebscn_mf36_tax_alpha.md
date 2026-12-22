---
schema_version: '2.0'
doc_id: pdf_ebscn_mf36_tax_alpha_2020
title: 多因子系列报告之三十六：成长企业新视角，税收科目全解析
source_type: broker_pdf
institution: 光大证券
institution_type: sellside_broker
source_channel: Quant-Report
series: 光大多因子系列报告
authors:
- 古翔
- 周萧潇
- 刘均伟
report_date: '2020-08-07'
year: '2020'
publish_date: '2020-08-07'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- convertible_bond
migration_matrix:
  cn_equity: native
  futures_commodity: not_applicable
  futures_index: not_applicable
  futures_treasury: not_applicable
  etf_lof: not_applicable
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- quant_fundamental
- index_enhancement
economic_l1:
- fundamental_quality_growth
economic_l2:
- profitability_quality
- growth_acceleration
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
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hanzixuan/Quant-Report
digest_rel_path: digests/2020/光大证券/2020-08-07_ebscn_mf36_tax_alpha.md
abstract: 光大证券多因子系列之三十六（2010–2020.06）深度解构三大财报中的五大税收科目（递延所得税净资产 DT、应交税费 PT、营业税金及附加 OT、所得税费用 IT、支付各项税费现金流 PTCF，后者占经营现金流 OCF 约 50%），揭示税法口径与会计口径差异蕴含的盈利真实性与经营活跃度 Alpha。研究发现直接用 IT_qoq_Z（IC 2.61%/IR 0.687）与净利增速高度共线（IC 相关 0.85），而三项非共线税收因子与主流成长截面 Spearman 相关均 <= 0.20，具纯粹增量信息：（1）OT_qoq_Z（营业税金及附加环比标准分）：全 A 行业市值中性 IC 1.29%/IR 0.48，与全部主流因子 |IC 相关| < 0.3；（2）PT2NA_Z（应交税费/净资产标准分）：全 A 中性 IC 1.46%/IR 0.48，沪深 300 达 3.15%/IR 0.37；（3）PTCF_qoq_Z（付税现金流环比标准分）：全 A 中性 IC 1.26%/IR 0.46（完胜 OCF_qoq 的 0.317），沪深 300 达 2.66%/IR 0.32。并构建“高成长+健康现金流”主动选股组合（4/8/10 月调仓，单边 3‰，2009–2020.07），筛选净利环比前 10% + 偿债排雷 + DT/NA > 0.1% + DT 增速前 30 股，年化收益达 35.0%（2020 YTD 93.2%）。
---

# 多因子系列报告之三十六：成长企业新视角，税收科目全解析

## 1. 税收科目的会计-税法双轨逻辑
相较于易受会计估计（折旧、减值、收入确认弹性）粉饰的账面净利润，**税务机关刚性征管下的税法口径科目**（流转税、实际缴税现金流、应交税费）造假成本极高，构成盈利质量与真实景气度的“交叉验真器”：
- **`DT`（净递延所得税资产）** = 递延所得税资产 − 递延所得税负债（资产负债表，反映税会暂时性差异）；
- **`PT`（应交税费）**（资产负债表，严格按税法计提的未缴税负）；
- **`OT`（营业税金及附加）**（利润表，与实际经营流水/产销高度挂钩的流转附加税）；
- **`IT`（所得税费用）**（利润表，受会计利润主导）；
- **`PTCF`（支付的各项税费）**（现金流量表，实测体量约占经营性现金流 `OCF` 的 **50%**，体现真金白银现金流硬度）。

## 2. 单因子实证表现（2010 至 2020-06，行业+市值中性）

| 因子名称 | 构造逻辑 | 全 A 中性 IC / ICIR | 沪深 300 IC / ICIR | 与主流因子相关性定位 |
|---|---|---|---|---|
| `IT_qoq_Z`（对照淘汰） | 所得税费用环比时序 Z | 原始 `2.61% / 0.687` | 未报告 | 与 `NP_qoq_Z` IC 相关高达 **`0.85`**（冗余） |
| **`OT_qoq_Z`**（强烈推荐） | 营业税金及附加环比 8 季 Z | **`1.29% / 0.48`** | 未报告 | 与所有主流因子 `\|IC 相关\| < 0.3`，截面相关 `<=0.20`（**最纯增量**） |
| **`PT2NA_Z`**（强烈推荐） | 应交税费 / 净资产时序 Z | **`1.46% / 0.48`** | **`3.15% / 0.37`** | 截面相关 `<=0.20`，**大盘 300 选股极强** |
| **`PTCF_qoq_Z`**（强烈推荐） | 支付各项税费现金流环比 Z | **`1.26% / 0.46`** | **`2.66% / 0.32`** | 显著跑赢传统 `OCF_qoq`（IR `0.317`） |

## 3. 主动策略落地：“高成长 + 健康现金流”精选 30 组合（2009 至 2020-07）
- **调仓频率与成本**：每年 **4 月底、8 月底、10 月底**财报季后调仓（年仅 3 次极低换手），单边成本 **3‰**。
- **四步漏斗规则**：
  1. 选出全市场单季净利润环比增速前 **10%** 的高成长池；
  2. 剔除现金偿债（第 32 篇）与有息负债（第 30 篇）潜在财务暴雷标的；
  3. 要求 `DT / NA > 0.1%`（存在正向净递延所得税资产缓冲，排除激进确认账面利润延迟纳税的高风险公司）；
  4. 按 `DT` 增速选取 **Top 30** 等权持有。
- **业绩表现**：2009–2020.07 年化收益高达 **`35.0%`**（其中 2020 YTD `93.2%`）；除 2017 年相对偏股基金等权基准回撤 `-19.8%` 外其余年份全部跑赢，即便按 90% 仓位运行仍稳居偏股型基金前 30%。

## 4. 审计要点与适用风险
1. **税制改革断点（营改增 / 2022 留抵退税）**：2016 年全面“营改增”导致营业税退出 `OT`（改征增值税不进利润表 `OT` 仅留附加税），2022 年大规模增值税留抵退税大幅扰动 `PTCF` 与 `PT`；因此在实盘工程中，对 `OT_qoq_Z`、`PTCF_qoq_Z` 必须做**行业内截面标准化**以吸收行业税率与退税政策冲击，切忌跨行业直接比对绝对值。
2. **主动策略 2020 尾段放大效应**：2020 YTD `+93.2%` 拉高了全区间年化均值，且 2017 年超额 `-19.8%` 暴露其显著成长风格弹性，实盘宜与红利/低波底座搭配。
3. **跨资产迁移**：专属于 A 股财务基本面多因子库（`native`），可极低成本补充进 `Ashare_LFT` 盈利质量与现金流验真维度（尤其 `OT_qoq_Z` 与 `PT2NA_Z` 具备极高正交性）；不适用期货/HFT。
