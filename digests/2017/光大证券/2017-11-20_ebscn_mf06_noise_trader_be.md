---
schema_version: '2.0'
doc_id: pdf_ebscn_mf06_noise_trader_2017
title: 多因子系列报告之六：行为金融因子，噪音交易者行为偏差
source_type: broker_pdf
institution: 光大证券
institution_type: sellside_broker
source_channel: Quant-Report
series: 光大多因子系列报告
authors:
- 刘均伟
- 周萧潇
report_date: '2017-11-20'
year: '2017'
publish_date: '2017-11-20'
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
- etf_lof
migration_matrix:
  cn_equity: native
  futures_commodity: adapt_needed
  futures_index: adapt_needed
  futures_treasury: not_applicable
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- index_enhancement
- crowding_sentiment_timing
economic_l1:
- behavioral_crowding
- macro_cross_asset
economic_l2:
- herding_attention_noise
- style_risk_beta
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- alt_text_nlp_graph
reproducibility: needs_alt_or_external_data
methodology:
- statistical_econometric
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hanzixuan/Quant-Report
digest_rel_path: digests/2017/光大证券/2017-11-20_ebscn_mf06_noise_trader_be.md
abstract: 光大证券多因子系列之六将 Shefrin-Statman 行为资产定价模型（BAPM）落地 A 股，基于雪球网每日讨论热度前 10 股票构造市值加权的噪音交易者偏好组合 MDI_v1，定义个股行为偏差 BE_i = beta_CAPM - beta_BAPM。实证发现 99% 情形下 beta_BAPM < beta_CAPM（印证 A 股非有效市场）。对 BE 序列取过去 6 个交易日标准差构造的 BE_std_6 在 2011.01–2017.11 全 A 五分组下呈稳定负向选股能力：原始 IC -3.2%、IR -0.54、IC<0 胜率 74%、多空年化 7.40%（夏普 0.82、最大回撤 24.9%）；熊市显著占优（IC -5.2%/IR -0.69）。经 STD_1M/BP_LR/Mom_1M/市值/行业中性化后仍存独立增量（IC -1.55%、IR -0.49、多空年化 6.0%、Top100 等权年化超额 6.39%），但在 2017 年白马趋势市明显回撤（-18.37%）。
---

# 多因子系列报告之六：行为金融因子，噪音交易者行为偏差

## 1. 核心思想与理论机制
- **理论来源**：Shefrin & Statman (1994) 行为资产定价模型（BAPM）认为市场由“信息交易者”与“噪音交易者”共同组成；由于噪音交易者系统性认知偏差，实际市场组合（均值-方差非有效）偏离理论有效前沿组合。
- **可操作化映射**：
  1. 用**雪球网每日讨论人数排名 Top 10** 的股票以流通市值加权构建“噪音交易者偏好组合”收益序列 $R_{\text{MDI\_v1},t}$（剔除新股/ST），表征高关注度散户情绪驱动的基准。
  2. 分别以传统市场指数（$R_{m,t}$）和噪音交易者组合（$R_{\text{MDI\_v1},t}$）对个股收益回归得到 $\beta_{\text{CAPM}}$ 与 $\beta_{\text{BAPM}}$，定义**行为偏差**：
     $$BE_{i,t} = \beta_{\text{CAPM},i,t} - \beta_{\text{BAPM},i,t}$$
  3. 实证统计显示全市场约 **99%** 的个股-交易日满足 $\beta_{\text{BAPM}} < \beta_{\text{CAPM}}$（$BE > 0$），说明传统市场组合在噪音交易者存在下确非有效组合；$BE$ 短期波动越大（`BE_std_6` 越高），个股越易受散户情绪非理性扰动并高估，未来收益越低。

## 2. 数学公式与构建细节
- **回归估计**：滚动窗口下分别做单变量 OLS 估计 $\beta_{\text{CAPM}}$ 与 $\beta_{\text{BAPM}}$。
- **核心因子**：
  - `BE_std_6`：过去 6 个交易日 $BE_{i,t}$ 的样本标准差（负向因子，取负后为正向 alpha）。
  - 对比测试：`BE_mean_30`（过去 30 日均值），在震荡/熊市有效，但在趋势行情显著失效（趋势市 IC `-0.3%`）。
- **中性化检验**：回归剔除行业哑变量、对数市值、1 月波动率 `STD_1M`、账面市值比 `BP_LR` 及 1 月动量 `Mom_1M`。

## 3. 实证表现（2011-01 至 2017-11，全 A）

| 测试维度 | 指标/组合 | 数值 | 备注 |
|---|---|---|---|
| **原始 `BE_std_6`（五分组）** | 月度 RankIC / IR | **-3.2% / -0.54** | `IC < 0` 胜率 **74%** |
| 原始多空组合 | 年化收益 / 夏普 / MDD | **7.40% / 0.82 / 24.9%** | 扣费口径未全列，单边 0.3% 用于 Top100 |
| **原始 Top100 等权（单边 0.3%）** | 年化收益 / 超额 / IR / MDD | **12.47% / +9.43% / 1.27 / -13.62%** | 相对全 A 基准（表 5） |
| 市场环境拆分（熊市） | IC / IR | **-5.2% / -0.69** | 情绪宣泄期负向区分度最强 |
| **多因子中性化后 `BE_std_6`** | 月度 IC / IR | **-1.55% / -0.49** | 剔除 STD_1M + BP_LR + Mom_1M + Size + Ind |
| 中性化后多空组合 | 年化收益 / 夏普 | **6.0% / 0.61** | 仍具增量选股能力 |
| 中性化后 Top100 等权 | 年化超额 / IR | **+6.39% / 0.54** | **2017 年超额 -18.37%**（极端大盘白马行情回撤） |

## 4. 审计发现与逻辑批判
1. **PDF 内部数字冲突（已核验）**：
   - 第 13 页正文文字称 `BE_std_6` IC 为 `-2.9%`，而表 3 与首页摘要均给出 `-3.2%`（以表 3 完整统计为准）。
   - Top100 组合正文叙述年化收益 `13.27%`，与表 5 实测 `12.47%` 存在 80bp 笔误差异。
2. **数据源脆弱性与风格暴露**：
   - 雪球讨论榜 Top10 仅 10 只股票，易受单只妖股涨跌停与热帖刷屏污染，且雪球用户结构在 2017 年后向价投/大V集中，需用东财股吧/同花顺热榜或成交笔数异常替代检验。
   - 中性化后 2017 年大幅回撤 `-18.37%`，说明 `BE_std_6` 仍隐含未完全剥离的小盘/题材弹性，须与基本面质量因子组合使用。

## 5. 跨资产 / 期货 / 高频迁移评估
- **商品/股指期货（`adapt_needed`）**：无法直接使用雪球个股榜，但可迁移“行为 beta 差”框架——构造由**高散户持仓占比/异常成交持仓比（日内短线炒作度 Top 品种）**等权或成交额加权组成的“噪音商品组合” $R_{\text{noise},t}$，计算品种相对商品总指数与噪音组合的滚动 $\beta$ 差值标准差，测试品种受游资/散户拥挤冲击后的均值回复。
- **高频/盘口**：日频 6 日窗口不直接适用秒级 HFT，但可将思路下沉至分钟级：计算个股收益对“全市场高换手涨停概念股指数”的日内滚动 beta 稳定性，作为短周期情绪污染度风控特征。
