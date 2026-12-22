---
schema_version: '2.0'
doc_id: pdf_ctsec_spark12_quality_growth_2020
title: 从质量到质量增长：挖掘公司基本面改善带来的 Alpha——“星火”多因子专题报告（十二）
source_type: broker_pdf
institution: 财通证券
institution_type: sellside_broker
source_channel: Quant-Report
series: “星火”多因子专题报告
authors:
- 陶勤英
- 张宇
report_date: '2020-03-10'
year: '2020'
publish_date: '2020-03-10'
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
  futures_index: adapt_needed
  futures_treasury: not_applicable
  etf_lof: adapt_needed
  convertible_bond: direct
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- index_enhancement
- smart_beta_dividend
economic_l1:
- fundamental_quality_growth
- valuation_carry_term
economic_l2:
- profitability_quality
- growth_acceleration
- dividend_yield
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- fundamental_pit
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- '4183996'
source_url: https://github.com/hanzixuan/Quant-Report
digest_rel_path: digests/2020/财通证券/2020-03-10_ctsec_spark12_quality_growth.md
abstract: 财通证券“星火”系列第 12 篇基于 Asness (2019) QMJ 框架，在 Wind 全 A（2005–2020.02，行业市值正交、月度调仓）逐项检验单季度盈利、单季度增量成长、安全性与分红偿付因子，进而借鉴 Yin & Liao (2019) 提出“质量增长（Quality Increase）”边际改善因子及其与综合质量因子的 RankICIR 复合模型（2009.12–2020.02）。核心发现：(1) 市场杠杆 MLEV RankIC=+1.45% 违背安全性直觉，应剔除安全性维度；(2) 单季度增量成长族（dGPOAQ RankIC 4.65%/L-S IR 1.94）全面优于盈利水平族（ROEQ RankIC 3.63%/IR 1.29）；(3) 9 因子综合质量 RankIC 5.5%/L-S IR 1.88，但 2014 年多头大回撤 -10.67%；(4) 质量增长因子（同比差值）收益略低但稳定性极强（RankICIR 2.95、L-S IR 2.54、最大回撤仅 4.07%、2010–2020 每年多头均为正）；(5) 两者复合达 RankIC 4.8%、RankICIR 2.61、L-S 年化 17.07%（IR 2.36，回撤 6.67%），多头年化超额 8.73% 且中证 500 优于沪深 300。审计指出公式下标 t-1 同比笔误、手续费 3% 笔误等 4 处细节瑕疵。
---

# 从质量到质量增长：挖掘公司基本面改善带来的 Alpha——“星火”多因子专题报告（十二）

## 1. 元数据与来源说明

- **报告标题**：从质量到质量增长：挖掘公司基本面改善带来的 Alpha——“星火”多因子专题报告（十二）
- **作者与机构**：陶勤英（S0160517100002）、张宇（S0160519120001），财通证券研究所
- **发布日期**：`2020-03-10`
- **关联索引**：升级覆盖既有 `rpt_4183996`
- **本地路径**：`raw_sources/github/track_b/Quant-Report/12-从质量到质量增长：挖掘公司基本面改善带来的Alpha.pdf`（22 页）
- **核验口径**：通读全部 22 页公式、北向/公募风格暴露、表 1–表 10 与图 15–图 32。

---

## 2. 机构持仓特征与 Asness QMJ 单季度重构

1. **北向与公募偏股持仓暴露**：均显著正向暴露于大市值、高动量、高估值（低 BP）以及 ROE、ROA、CFO、总资产周转率等基本面质量维度；同时剖析中证系列质量指数表现不佳系粗糙纳入低效规则（如 `MAccural`、`增速/PETTM`）。
2. **单季度化与稳健成长定义（避开负基数爆炸）**：
   - **盈利性（单季度流量 / 当季或期初期末均值存量）**：`ROEQ`、`ROAQ`、`GPOAQ`、`GMARQ`；
   - **成长性（Asness 2019 差值缩放法）**：以利润/毛利**单季度同比增量**除以**上年同期权益/总资产/营收**（避免传统同比增长率在负基数或微基数处爆炸），构建 `dROEQ`、`dROAQ`、`dGPOAQ`、`dGMARQ`；
   - **安全性剔除实证**：Beta/IVOL 属交易情绪非财务安全，而市场杠杆 `MLEV` 实证 `RankIC = +1.45%`（$t=2.59$，多空 IR `0.44`）——即高杠杆反而跑赢，违背安全溢价逻辑，故剔除安全性维度；
   - **偿付能力**：过去一年股息率 `DividendRatioTTM`。

---

## 3. 全样本回测对比

### 3.1 单项子因子表现（Wind 全 A，`2005-01-31 ~ 2020-02-28`，行业+市值中性，月末调仓，10 组）

| 维度 | 子因子 | RankIC 均值 | $t$ 值 | RankICIR | 对冲年化收益 | 对冲年化 IR | 最大回撤 | 多头年化超额 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 盈利 | `ROEQ` | `3.63%` | `4.53` | `1.26` | `14.19%` | `1.29` | `13.99%` | `8.18%` |
| 盈利 | `ROAQ` | `3.50%` | `4.26` | `1.10` | `11.99%` | `0.94` | `18.59%` | `6.68%` |
| 盈利 | `GPOAQ` | `3.36%` | `4.67` | `1.20` | `11.69%` | `1.02` | `21.87%` | `7.73%` |
| 盈利 | `GMARQ` | `1.57%` | `2.78` | `0.71` | `6.39%` | `0.72` | `12.63%` | `3.68%` |
| 成长 | `dROEQ` | `4.28%` | `6.82` | `1.77` | `15.15%` | `1.65` | `9.72%` | `7.40%` |
| 成长 | `dROAQ` | `4.25%` | `6.61` | `1.72` | `15.01%` | `1.63` | `8.16%` | `7.99%` |
| 成长 | **`dGPOAQ`** | **`4.65%`** | **`7.33`** | **`1.90`** | **`18.31%`** | **`1.94`** | `10.66%` | **`10.74%`** |
| 成长 | `dGMARQ` | `4.21%` | `7.31` | `1.90` | `15.30%` | `1.91` | `7.45%` | `7.87%` |
| 偿付 | `DividendRatioTTM` | `3.15%` | `5.71` | `1.58` | `9.02%` | `1.16` | `10.54%` | `5.75%` |

### 3.2 综合质量 vs 质量增长 vs 二者复合（`2009-12-31 ~ 2020-02-28`，RankICIR 加权，月净值口径）

$$\text{QualityIncrease}_t = \text{Quality}_t - \text{Quality}_{t-12\text{m}}$$

| 合成因子 | RankIC 均值 | RankIC 胜率 | $t$ 值 | **RankICIR** | 多空年化 | 多空波动 | **多空 IR** | **最大回撤** | 多头年化超额 | 2014 多头超额 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 综合质量（9 因子） | `5.5%` | `73.8%` | `6.79` | `2.13` | `18.57%` | `9.86%` | `1.88` | `12.25%` | `10.71%` | **`-10.67%`** |
| **质量增长（同比差分）** | `3.8%` | **`82.0%`** | **`9.39`** | **`2.95`** | `13.43%` | **`5.28%`** | **`2.54`** | **`4.07%`** | `5.98%` | **正收益（2010–2020 全正）** |
| **质量+质量增长复合** | `4.8%` | `75.4%` | `8.322` | `2.61` | `17.07%` | `7.23%` | `2.36` | `6.67%` | `8.73%` | `-5.08%` |

- **宽基分域（5 组，复合因子）**：中证 500 多头 `+7.85%` / 空头 `-9.06%`，显著优于沪深 300 多头 `+7.15%` / 空头 `-8.51%`；多头与空头月均单边换手约 `30%`。

---

## 4. PDF 内部勘误与落地迁移

- **PDF 内部勘误**：
  1. 表 4 将上年同期误记作 `t-1` 期（应为同比 `t-4` 季），第 17 页公式 $\text{Quality}_t - \text{Quality}_{t-1}$ 的中文解释也误写成“去年同期 t 月末的质量增长因子值”（实为去年同期综合质量因子值）；
  2. 第 10 页“手续费：单边 3%”系 `3‰` 笔误；图表目录图 12 误重复打印 `dROAQ`（实为 `dGMARQ`）。
- **落地与迁移**：
  - **A 股 (`native`)**：纯水平质量因子在投机牛市（2014–2015）回撤极大，加入**同比一阶差分（质量增长）**可使 IR 由 `1.88` 跃升至 `2.36–2.54` 且最大回撤腰斩；其中 `dGPOAQ`（单季毛利同比增量/上年同期总资产）是兼顾抗操纵与高 IR 的首选单因子；
  - **可转债 (`direct`)**：映射至正股基本面改善选券；**期货 (`not_applicable`)**。
