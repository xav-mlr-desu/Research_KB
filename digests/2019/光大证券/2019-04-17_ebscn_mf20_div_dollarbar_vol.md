---
schema_version: '2.0'
doc_id: pdf_ebscn_mf20_div_lowvol_2019
title: 多因子系列报告之二十：红利因子、低波因子的新构造
source_type: broker_pdf
institution: 光大证券
institution_type: sellside_broker
source_channel: Quant-Report
series: 光大多因子系列报告
authors:
- 周萧潇
- 刘均伟
report_date: '2019-04-17'
year: '2019'
publish_date: '2019-04-17'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- futures_commodity
- futures_index
- futures_treasury
- etf_lof
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: adapt_needed
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- smart_beta_dividend
- index_enhancement
- cta_trend_momentum
economic_l1:
- valuation_carry_term
- volatility_higher_moments
economic_l2:
- dividend_yield
- realized_vol_idiosyncratic
input_freq: intraday_1m
holding_horizon: medium_swing
data_tiers:
- fundamental_pit
- analyst_consensus
- price_intraday_1m
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- '3710078'
source_url: https://github.com/hanzixuan/Quant-Report
digest_rel_path: digests/2019/光大证券/2019-04-17_ebscn_mf20_div_dollarbar_vol.md
abstract: 光大证券多因子系列之二十对两大经典防御因子进行高质量重构：（1）预测股息率（预测 DP）：结合分析师一致预期净利润、过去 3 年平均分红率与分红公告日历构造分段切换机制（年初至预案前用上年预期、预案日至除息日用公告预案、除息后切当年预期；预案为 0 则维持 0 至 8 月底再切），在 2006–2019.03 将传统 DP_TTM 的 IC 由 3.00% 提至 3.29%、ICIR 由 0.49 提至 0.56（逼近全知未来分红上限 3.69%/0.61）；（2）等成交额 K 线（Dollar-Bar）波动率 Value_D_STD_60：按固定成交额阈值重采样（使总 bar 数约等于日频）计算 60 bar 收益标准差，大幅压低收益分布偏度/峰度与异方差（平安银行偏度 0.159/峰度 2.142 vs 时间线 1.640/16.367），在 2010–2019.03 将全 A 低波因子 ICIR 由 -0.52 暴增至 -0.74、多空年化由 12.3% 翻倍以上至 28.23%（中证 500 ICIR -0.66 vs -0.43，沪深 300 -0.43 vs -0.27），同时换手略降（30% vs 32%）。
---

# 多因子系列报告之二十：红利因子、低波因子的新构造

## 1. 重构一：预测股息率（`预测 DP`）
- **传统痛点**：`DP_TTM` 完全滞后于当前盈利周期，除息后与年报预案前存在信息断层；且高分红公司盈利骤降时易落入“股息陷阱”。
- **精确计算与分段日历状态机**：
  $$\text{Predicted\_DP}_{i,t} = \frac{\max(\widehat{NP}_{i,t}, 0) \times \overline{\text{Payout}}_{i,3Y}}{\text{MV}_{i,t}}$$
  其中 $\widehat{NP}_{i,t}$ 为一致预期净利润（若 $\le 0$ 则预测分红记为 0），$\overline{\text{Payout}}_{i,3Y}$ 为近 3 年平均现金分红比例。按时间节点严格无前视切换：
  1. **1 月初 — 上年分红预案公告前**：使用**上年度**一致预期净利润 × 近 3 年平均分红率。
  2. **分红预案公告日 — 除权除息日**：直接替换为**已公告每股现金分红预案** / 当前市值。
  3. **除权除息日之后**：切换为**当年度**一致预期净利润 × 近 3 年平均分红率。
  4. **零分红惩罚规则**：若当年分红预案明确为 0，则维持预测 DP = 0 直至当年 **8 月底**（中报季后 9 月初再切回当年预测），避免立刻回补高估分红预期。
- **实证提升（2006 至 2019-03，全 A）**：
  - 传统 `DP_TTM`：IC `3.00%`、ICIR `0.49`、IC>0 胜率 `74.68%`。
  - **预测 DP**：IC **`3.29%`**、ICIR **`0.56`**、胜率 **`75.72%`**（已逼近上帝视角“事后已知分红 DP”的 `3.69%` / `0.61`）。
  - 截面相关性：与 `DP_TTM` 相关 `0.83`，与 `ROE` 相关 `0.63`（天然带盈利质量属性）。

## 2. 重构二：等成交额 K 线（Dollar-Bar）低波因子（`Value_D_STD_60`）
- **理论灵感（Marcos López de Prado, *AFML* 信息时钟）**：固定时间间隔（Time-Bar）在冷清时段过度采样、在信息爆发时段采样不足，导致收益呈强尖峰厚尾、自相关与异方差；改用**等成交额采样（Dollar-Bar）**按信息到达速率同步时钟。
- **工程构造**：
  1. 对每只股票设定成交额阈值（使样本内总 Bar 数与日频时间 K 线数量大致等量，或滚动设定日均成交额作为动态阈值以防前视）。
  2. 按分钟线/逐笔累计成交额达阈值即切出一根 K 线，计算相邻 Dollar-Bar 收益率。
  3. 取最近 **60 根 Dollar-Bar** 的收益率标准差，记为 `Value_D_STD_60`（低波取负向）。
- **统计性质剧变（以平安银行为例）**：
  - 时间 K 线收益：偏度 `1.640`、峰度 `16.367`（严重右偏厚尾、强异方差）。
  - **Dollar-Bar 收益**：偏度 **`0.159`**、峰度 **`2.142`**（高度近似高斯正态分布，自相关与异方差显著收敛）。

## 3. 低波重构实证对比（2010 至 2019-03）

| 样本池 | 传统时间线 `Time_D_STD_60` | 等成交额 `Value_D_STD_60` | 核心改善 |
|---|---|---|---|
| **全 A** | ICIR `-0.52` / 多空年化 `12.3%` / 月换手 `32%` | **IC `-4.96%` / ICIR `-0.74` / 多空年化 `28.23%`** / 月换手 **`30%`** | 多空收益翻倍以上且换手更低 |
| **中证 500** | ICIR `-0.43` | **ICIR `-0.66`** | 显著增厚 |
| **沪深 300** | ICIR `-0.27` | **ICIR `-0.43`** | 大盘低波同样大幅提效 |

## 4. 审计要点与关键风控
1. **Dollar-Bar 阈值前视偏差警惕**：若直接用“全区间总成交额 / 总交易日数”设定每只股票固定 Dollar-Bar 阈值，会引入轻微全样本前视信息（未来放量股前期 Bar 变少、隐含低频化）。实盘工程**必须改为滚动过去 60/120 日日均成交额**动态锚定单根 Bar 阈值，并检验是否保留同样的 ICIR 跃升（这同时部分解释了为什么固定阈值下放量滞涨股在近期积累更多 Bar、波动估计更敏感）。
2. **预测 DP 覆盖度**：小微盘股缺乏卖方一致预期净利润覆盖，实盘需回退至 TTM 盈利或仅用于中大盘红利/沪深 300 增强。

## 5. 跨资产 / 期货 / 高频迁移评估（极高价值！）
- **商品期货 / 股指期货 / 国债期货（`direct`）**：`Dollar-Bar`（等成交额 K 线）完全不依赖财务字段，可直接迁移至 `Futures` 与 `hft_maker`！在主力合约分钟/Tick 数据上按滚动日均成交额构造等额 K 线，计算 `Value_D_STD` 用于：
  1. 跨品种波动率倒数定权 / CTA 波动率目标缩放（更贴近高斯分布，大幅降低跳空与夜盘冷清时段对波动估计的扭曲）；
  2. 高频做市 `hft_maker` 的信息到达率估计与动态价差调节（Dollar-Bar 切分速度即隐含知情交易流强度 VPIN 代理）。
