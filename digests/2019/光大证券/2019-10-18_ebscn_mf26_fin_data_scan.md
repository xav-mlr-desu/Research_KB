---
schema_version: '2.0'
doc_id: pdf_ebscn_mf26_fin_scan_2019
title: 多因子系列报告之二十六：创新基本面因子，财务数据全扫描
source_type: broker_pdf
institution: 光大证券
institution_type: sellside_broker
source_channel: Quant-Report
series: 光大多因子系列报告
authors:
- 刘均伟
- 周萧潇
- 胡骥聪
report_date: '2019-10-18'
year: '2019'
publish_date: '2019-10-18'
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
- statistical_econometric
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- '3946053'
source_url: https://github.com/hanzixuan/Quant-Report
digest_rel_path: digests/2019/光大证券/2019-10-18_ebscn_mf26_fin_data_scan.md
abstract: 光大证券多因子系列之二十六（完全涵盖并延伸第 14/15/16 篇）建立“个股近 8 季度时序标准化 OLS 残差”通用框架：对任意两项财务科目做单股时序回归 FundaY = beta * FundaX + eps，取最新一期残差 eps_T 并做行业市值中性化，精准剥离科目间内生线性联动并提纯边际超预期。报告首先跟踪前期三大手工构造因子的 15 个月样本外（2018.07–2019.09）表现：RROC（营收~成本）IC 3.85%/IR 0.75（胜率 80%）、LPNP（净利~营业外+职工薪酬）IC 2.73%/IR 0.47（80%）、OCFA（成本~固定资产）IC 1.33%/IR 0.50（73%）；随后对 209 个财务科目实施 209×208=43,472 对穷举扫描（2009.02–2018.09），挖掘出营业利润~EBIT（IC 3.54%/IR 0.885）、营业利润~毛利（3.98%/0.88）、净利润~销售收现/营收（3.72%/0.848）、营业总成本/总收入~盈余公积金（-3.10%/-0.789）、ROE~盈余公积金（3.74%/0.773）及预收款项~存货周转天数（1.93%/0.627）等高信噪比候选，并警示小样本数据挖掘风险。
---

# 多因子系列报告之二十六：创新基本面因子，财务数据全扫描

> **去重整合说明**：本篇完整复现了光大多因子第 14 篇（`RROC`）、第 15 篇（`LPNP`）与第 16 篇（`OCFA`）的 8 季度时序回归残差框架，并给出 15 个月严格样本外跟踪结果及全量 43,472 对财务科目扫描结果，故完整取代 14/15 篇单独入库。

## 1. 通用数学框架：个股时序回归残差提纯
对任意个股 $i$ 及任意两个财务指标（因变量 $Y$、自变量 $X$）：
1. 取最近 **8 个季度** PIT 财报序列 $\{Y_{i,\tau}, X_{i,\tau}\}_{\tau=t-7}^{t}$。
2. 在个股自身时序内分别做 Z-score 标准化（消除量纲并自动隐含去截距）：$\tilde{Y}_{i,\tau}, \tilde{X}_{i,\tau}$。
3. 执行个股时序 OLS 回归：
   $$\tilde{Y}_{i,\tau} = \beta_i \tilde{X}_{i,\tau} + \varepsilon_{i,\tau}$$
4. 取最新一期残差 $\hat{\varepsilon}_{i,t}$ 作为原始因子值，随后在全 A 横截面执行去极值、标准化与**行业+市值中性化**。
- **经济学直觉**：若 $\tilde{Y}$ 相对其历史联动项 $\tilde{X}$ 出现正向残差 $\hat{\varepsilon}_{i,t}>0$，代表在不依赖传统驱动项（如成本扩张、资本开支、非经常性损益或规模扩张）条件下实现的“纯边际改善”。

## 2. 前期三大手工因子的 15 个月严格样本外验证（2018-07 至 2019-09）

| 因子简称 | 回归设定 ($Y \sim X$) | 样本外月均 IC | 样本外 ICIR | IC>0 胜率 | 核心逻辑 |
|---|---|---|---|---|---|
| **`RROC`**（第 14 篇） | 营业收入 $\sim$ 营业成本 | **3.85%** | **0.75** | **80%** | 剔除成本扩张驱动后的毛利/议价力边际提纯 |
| **`LPNP`**（第 15 篇） | 净利润 $\sim$ 营业外收入 + 支付职工现金 | **2.73%** | **0.47** | **80%** | 剔除非经常性损益与人工变动后的主业盈利提纯 |
| **`OCFA`**（第 16 篇） | 营业成本 $\sim$ 固定资产 | **1.33%** | **0.50** | **73%** | 剥离产能扩张影响后的成本边际控制力 |

## 3. 全量 `209 × 208 = 43,472` 对财务科目穷举扫描（2009-02 至 2018-09）

| 所属因变量类别 | 代表高 ICIR 因子对 ($Y \sim X$) | 全样本 IC | 全样本 ICIR | 经济解读与后续延伸 |
|---|---|---|---|---|
| **成长类因变量** | 营业利润 $\sim$ EBIT | **3.54%** | **0.885** | 剥离利息费用/息税前波动后的主营盈利改善 |
| 成长类因变量 | 营业利润 $\sim$ 毛利 | **3.98%** | **0.880** | 反映三费压缩带来的经营杠杆释放 |
| 成长类因变量 | 净利润 $\sim$ (销售商品收到现金 / 营业收入) | **3.72%** | **0.848** | 剥离回款周期波动后的盈利增长 |
| **盈利类因变量** | 营业总成本/总收入 $\sim$ 盈余公积金 | **-3.10%** | **-0.789** | 剥离企业体量扩张后的成本率下降 |
| 盈利类因变量 | **ROE $\sim$ 盈余公积金** | **3.74%** | **0.773** | **直接催生第 28 篇《规模调整盈利因子》深度机理解析** |
| **运营效率类** | 预收款项 $\sim$ 存货周转天数 | **1.93%** | **0.627** | 剔除存货积压周期的下游需求预付款超预期 |

## 4. 审计批判与过拟合防线
1. **多重检验灾难（43,472 次扫描）**：若仅按历史 ICIR 排名前列直接入库，必然包含大量假阳性（False Discovery）。报告本身亦明确警示**不足 100 期（约 8 年）季报窗口下存在显著数据挖掘风险**，严禁“黑箱拿来即用”。
2. **正确使用姿势**：全扫描仅作为**经济学假设生成器**（Hypothesis Generator），每一对高 ICIR 组合必须像后续第 28 篇剖析 `ROE ~ 盈余公积金` 那样，追溯其会计勾稽关系、检验缺失值/覆盖率与跨周期稳定性后方可进入实盘因子池。
3. **8 季度回归自由度偏低**：样本量 $n=8$ 拟合单斜率仅 6~7 自由度，遇单季大额商誉减值或疫情冲击极易产生极端斜率与残差反转，实盘应引入 Huber/Theil-Sen 稳健回归或截尾预处理。

## 5. 跨资产迁移评估
- **A 股基本面多因子（`native`）**：作为 `quant_fundamental` 系统性残差提纯模板价值极高，推荐优先实装经样本外验证的 `RROC`、`营业利润~毛利` 及经第 28 篇机理验证的规模调整 ROE。
- **商品期货（`not_applicable`）**：无季度三大表科目；但时序标准化 OLS 残差思想可迁移至**商品基本面双变量对**（如“显性库存 $\sim$ 开工率/表观消费”滚动残差刻画真实供需错配）。
