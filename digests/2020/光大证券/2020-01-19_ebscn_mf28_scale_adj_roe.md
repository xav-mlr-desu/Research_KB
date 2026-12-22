---
schema_version: '2.0'
doc_id: pdf_ebscn_mf28_scale_roe_2020
title: 多因子系列报告之二十八：规模调整的盈利因子，从盈余公积谈起
source_type: broker_pdf
institution: 光大证券
institution_type: sellside_broker
source_channel: Quant-Report
series: 光大多因子系列报告
authors:
- 古翔
- 周萧潇
- 刘均伟
report_date: '2020-01-19'
year: '2020'
publish_date: '2020-01-19'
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
  etf_lof: adapt_needed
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
- statistical_econometric
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- '4145006'
source_url: https://github.com/hanzixuan/Quant-Report
digest_rel_path: digests/2020/光大证券/2020-01-19_ebscn_mf28_scale_adj_roe.md
abstract: 光大证券多因子系列之二十八深度揭秘第 26 篇全扫描中“ROE ~ 盈余公积”高 ICIR 之谜：超 60% A 股按公司法仅在年报计提 10% 法定盈余公积（达注册资本 50% 封顶），使其兼具（1）企业规模代理（超 70% A 股 ROE 与净资产存在强时序相关 |rho|>0.4，成长小盘多正相关 42%、成熟大盘多负相关 29%）与（2）低频年度阶梯平滑效应（与约 70% 公司 Q1–Q3 ROE 波动小于年报跃升的特征契合）。由此构建两项逻辑清晰、全覆盖的规模调整盈利因子：（a）ROE_equity_qoq（ROE 环比减去净资产同比）在 2010–2019.12 全 A IC 3.1%/ICIR 0.664（优于原始 ROE_qoq 的 0.531）、多空年化 11.1%（夏普 2.05/回撤 -9.0%）、多头超额 4.9%（IR 0.91/换手 22%），与成长/盈利相关性均 <0.3，在中证 500 增强中替换 ROED 将年化超额由 17.4% 升至 18.5%、IR 由 3.02 提至 3.24；（b）ROE_TA(adj)_reg（ROE 对仅年报更新总资产的 8 季回归残差）在沪深 300 达 IC 4.6%/ICIR 0.441、多空 11.5%（夏普 1.18）、多头超额 6.8%（IR 1.15）。
---

# 多因子系列报告之二十八：规模调整的盈利因子，从盈余公积谈起

## 1. “盈余公积之谜”的会计与经济解构
第 26 篇全扫描发现 `ROE ~ 盈余公积金` 的 8 季度回归残差 ICIR 高达 `0.773`，本篇拒绝盲从数据挖掘，从会计制度查明两大底层机理：
1. **规模代理与生命周期异质性**：《公司法》规定企业须按税后利润 10% 计提法定盈余公积直至累计达注册资本 50%（覆盖超 60% 企业），因此盈余公积实质是企业资产/净资产扩张的代理变量。统计发现超过 **70%** 的 A 股公司其时序 ROE 与净资产规模存在强相关性（$|\rho| > 0.4$）：
   - **成长期/中小盘公司（约 42%）**：呈现规模经济，规模扩大与 ROE 提升正相关；
   - **成熟期/沪深 300 大盘公司（约 29%）**：边际资本回报递减，规模扩大与 ROE 呈负相关。
2. **仅年报更新的频率滤波效应**：法定盈余公积仅在**年报**集中计提（Q1–Q3 保持不变），而 A 股约 **70%** 公司的 Q1–Q3 单季 ROE 变动幅度小于年报结算期的跃升；将自变量改为仅在年报更新的**总资产 `TA(adj)`** 即可完整复现甚至超越盈余公积的回归效果，同时消除 50% 封顶造成的缺失/常量退化问题。

## 2. 两项核心因子构造

### 2.1 `ROE_equity_qoq`（低相关增量盈利因子，适配全 A 与中证 500）
$$\text{ROE\_equity\_qoq}_{i,t} = \Delta \text{ROE}_{i,t}^{\text{qoq}} - \text{Equity}_{i,t}^{\text{yoy}}$$
- 经去极值、标准化后做行业+市值中性化。
- **直觉**：直接惩罚“靠再融资/高留存堆大净资产分母”的粗放扩张，奖励“未大幅扩张净资产而实现盈利能力边际跳升”的内生提效企业。

### 2.2 `ROE_TA(adj)_reg`（大盘替换型成长/盈利因子，适配沪深 300）
- 构造年度阶梯总资产序列 $\text{TA(adj)}$（仅在年报披露时更新数值，Q1–Q3 沿用上年年报值）。
- 对个股近 8 季度 $\text{ROE}$ 与 $\text{TA(adj)}$ 做时序标准化 OLS 回归，取最新一期残差并做行业+市值中性化。

## 3. 实证表现（2010 至 2019-12）

| 因子 / 组合 | 股票池 | IC / ICIR | 多空年化 / 夏普 / MDD | 多头超额 / IR / 换手 | 因子相关性与定位 |
|---|---|---|---|---|---|
| 原始 `ROE_qoq`（对比基准） | 全 A | ICIR `0.531` | 未报告 | 未报告 | — |
| **`ROE_equity_qoq`** | **全 A** | **3.1% / 0.664** | **11.1% / 2.05 / -9.0%** | **+4.9% / 0.91 / 22%** | 与成长/盈利因子相关 **`<0.3`**（纯增量） |
| `ROE_equity_qoq` | 中证 500 | ICIR **0.482** | 未报告 | 未报告 | 适合替换传统 ROE 变动 |
| **`ROE_TA(adj)_reg`** | **沪深 300** | **4.6% / 0.441** | **11.5% / 1.18 / 未报告** | **+6.8% / 1.15 / 未报告** | 与成长类相关 **`>0.7`**（替换成长因子） |
| 对比 `ROE_SR_reg`（盈余公积） | 沪深 300 | ICIR `0.450` | 未报告 | 未报告 | 覆盖率受 50% 封顶制约，不及 `TA(adj)` |

- **中证 500 指数增强实证（2011-07 至 2019-12，单边 3‰）**：将原模型中的 `ROED` 替换为 `ROE_equity_qoq` 后，年化超额收益由 **`17.4%` 提升至 `18.5%`**，信息比率由 **`3.02` 提升至 `3.24`**（其中 2018 年 IR `1.34 -> 1.88`，2019 年 IR `1.60 -> 1.92`）。

## 4. 审计亮点与局限
1. **方法论标杆**：本篇是卖方研报中极罕见的“反黑箱”典范——先用 4.3 万对扫描发现统计异常，再用会计规则彻底解剖并替换为无缺陷、全覆盖的简明闭式公式（`ROE_equity_qoq` 甚至无需做 8 季回归，彻底消除了小样本回归不稳定风险！）。
2. **量纲匹配细节**：`ROE_equity_qoq` 中两项相减前**必须各自横截面标准化**（否则 `ROE_qoq` 量纲约 ±0.02 而 `Equity_yoy` 量纲约 ±0.20，直接相减会被净资产同比完全主导！复现时切忌直接原始数值相减）。
3. **跨资产迁移**：专属于权益财务报表，不适用商品期货/HFT；可低成本部署至 A 股中低频基本面因子库（极低月换手 22%）。
