---
schema_version: '2.0'
doc_id: pdf_ebscn_mf19_alpha3_2019
title: 多因子系列报告之十九：光大 Alpha3.0，基本面优选多因子组合
source_type: broker_pdf
institution: 光大证券
institution_type: sellside_broker
source_channel: Quant-Report
series: 光大多因子系列报告
authors:
- 周萧潇
- 刘均伟
report_date: '2019-04-04'
year: '2019'
publish_date: '2019-04-04'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
migration_matrix:
  cn_equity: native
  futures_commodity: not_applicable
  futures_index: adapt_needed
  futures_treasury: not_applicable
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: portfolio_risk
strategy_tracks:
- cs_multifactor
- index_enhancement
- quant_fundamental
economic_l1:
- ml_composite_meta
- fundamental_quality_growth
economic_l2:
- multi_factor_combiner
- profitability_quality
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- fundamental_pit
- price_daily_ohlcv
- analyst_consensus
reproducibility: needs_feature_eng
methodology:
- statistical_econometric
- convex_portfolio_opt
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- '3698466'
source_url: https://github.com/hanzixuan/Quant-Report
digest_rel_path: digests/2019/光大证券/2019-04-04_ebscn_mf19_alpha3_fund_pool.md
abstract: 光大证券多因子系列之十九发布 Alpha3.0 体系，核心范式由“全市场线性打分”转向“分行业基本面顺序筛选 50% 优质股票池 + 对称正交 + 24 个月滚动 Max-ICIR 合成 + 风险约束指增优化”。将全市场划分为 14 个行业板块执行差异化基本面预筛形成的 50% Ind_Funda 池（2010–2019.03）年化超额 8.2%、IR 1.87、换手 12.4%，全面优于统一质量打分池 EBQC（6.8%/IR 1.52）。在 2011.01–2019.03 实证中：Alpha3.0（15 因子 Top150 等权）年化超额 14.63%、IR 2.45、相对最大回撤 -10.79%（2017 年超额 -1.72% 远胜 Alpha1.0 的 -11.12%，2018 年 +18.16%）；全 A 50% 池约束下的中证 500 增强年化超额达 20.42%、IR 3.34、相对回撤 -7.61%；沪深 300 增强（11 因子、金融板块按基准配权）年化超额 6.98%、TE 3.98%、IR 1.75、相对回撤 -3.17%。
---

# 多因子系列报告之十九：光大 Alpha3.0，基本面优选多因子组合

## 1. 体系升级动机与核心架构
- **痛点诊断**：传统全市场线性打分（Alpha1.0）在 2017 年“价值重估 + 小盘垃圾股杀估值”行情中遭遇剧烈回撤（`-11.12%`），原因在于量价反转/换手等高权因子容易选入基本面恶化但短期超跌的尾部标的。
- **Alpha3.0 三阶段流水线**：
  1. **分板块基本面预筛（`Ind_Funda` 50% 优质池）**：将申万/中信一级行业归并为 **14 个基本面逻辑相近的板块**，各板块内部按适配该行业的基本面指标（如盈利、现金流、杠杆、周转、成长）顺序筛选剔除后 50% 标的，构筑高质量可行域；对比统一财务质量打分池 `EBQC`（50%）。
  2. **对称正交 + 动态加权**：对入选因子（全市场 15 因子 / 沪深 300 11 因子）做对称正交（Löwdin 正交，保留各因子原始经济含义最大化），以 **24 个月滚动窗口最大化 ICIR** 求解因子权重。
  3. **组合优化约束**：
     - **中证 500 增强**：选股空间为全 A 50% `Ind_Funda` 池，行业偏离 $\le 5\%$、市值暴露偏离 $\le 5\%$、个股偏离 $\le 2\%$。
     - **沪深 300 增强**：鉴于银行与非银金融基本面特殊且权重高，采用**金融板块维持基准权重**、其余行业偏离 $\le 3\%$、市值偏离 $\le 3\%$、个股偏离 $\le 5\%$ 的分层处理。

## 2. 实证结果对比（2010/2011 至 2019-03）

| 策略 / 股票池 | 区间与配置 | 年化超额 | 跟踪误差 (TE) | 信息比率 (IR) | 相对最大回撤 | 关键年份表现 |
|---|---|---|---|---|---|---|
| `EBQC` 50% 统一质量池 | 2010–2019.03 | +6.8% | 未报告 | 1.52 | 未报告 | — |
| **`Ind_Funda` 50% 分板块池** | 2010–2019.03，换手 12.4% | **+8.2%** | 未报告 | **1.87** | 未报告 | 全面胜过 `EBQC` |
| Alpha1.0（基准全市场 Top150） | 2011.01–2019.03 | +11.94% | 未报告 | 1.83 | 未报告 | 2017 `-11.12%`，2018 `+7.13%` |
| **Alpha3.0（15 因子 Top150 EW）** | 2011.01–2019.03 | **+14.63%** | 未报告 | **2.45** | **-10.79%** | 2017 **`-1.72%`**，2018 **`+18.16%`** |
| **中证 500 增强（全 A 50% 池）** | 2011.01–2019.03 | **+20.42%** | 未报告 | **3.34** | **-7.61%** | 2017 `+11.29%`，2018 `+26.27%` |
| **沪深 300 增强（11 因子）** | 2011.01–2019.03 | **+6.98%** | **3.98%** | **1.75** | **-3.17%** | 金融按基准配权稳健控回撤 |

## 3. 审计发现（PDF 内部勘误与偏差风险）
1. **三处 PDF 排版错漏（审慎核对）**：
   - **表 8 行标签错印**：实际对比的是“含估值因子 vs 剔除估值因子”的测试，但行名错误复用了 `EBQC` / `Ind_Funda`。
   - **表 14 与表 16 脚注复制错误**：在中证 500 增强与沪深 300 增强业绩表下方均误粘贴了“基准为全A等权指数”（正文及实际计算基准分别为中证 500 / 沪深 300）。
2. **中证 500 增强超额偏高来源**：允许从**全 A 50% 池跨成分股选股**且行业/市值偏离上限放宽至 `5%`，在 2011–2018 年易吃进大量成分外中小盘 Alpha 与风格偏离；2021 年后若放宽成分外限制在微盘流动性冲击下风险显著增大，实盘需设置成分股下限（如 ≥80%）与严格换手惩罚。
3. **14 板块筛选规则过拟合风险**：分板块手工挑选财务指标顺序筛选存在样本内择优倾向，需在 2019–2025 样本外检验池内超额是否衰减。

## 4. 跨资产与工程迁移
- **A 股量化多头/指增（`native`）**：“先硬排雷/基本面筛选优质可行域 + 再在池内跑高换手量价/综合多因子优化”是极成熟的工程范式，可作为 `Ashare_LFT` 股池过滤层与风险预算参考架构。
- **股指期货贴水对冲（`adapt_needed`）**：Alpha3.0 的中证 500 增强作为 IC/IM 对冲多头端时，须计入 2015–2016/2024 年贴水成本与跨成分基差偏离风险。
- **商品期货/HFT**：不直接适用基本面选池，但“先按流动性/持仓量/波动率状态筛出核心活跃品种池，再做对称正交 Max-IR 组合优化”的分层思想可迁移至多品种 CTA 组合构建。
