---
schema_version: '2.0'
doc_id: pdf_htsc_ind05_val_rotation_2018
title: 估值因子在行业配置中的应用——华泰行业轮动系列报告之五
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券研究所
series: 华泰行业轮动系列报告
authors:
- 林晓明
- 李聪
report_date: '2018-11-29'
year: '2018'
publish_date: '2018-11-29'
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
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: sector_style_rotation
strategy_tracks:
- industry_rotation
- quant_fundamental
- etf_rotation_t0
economic_l1:
- valuation_carry_term
- fundamental_quality_growth
economic_l2:
- equity_valuation_ep_bp
- growth_acceleration
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- fundamental_pit
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- cross_sectional_sorting
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- '3524334'
source_url: local://raw_sources/github/track_b/huatai-finengi-report/【华泰金工】行业轮动5：估值因子在行业配置中的应用20181129.pdf
digest_rel_path: digests/2018/华泰证券/2018-11-29_htsc_ind05_valuation_rotation.md
abstract: 华泰行业轮动系列第 5 篇（林晓明/李聪，2018-11-29）对行业估值轮动做出极度诚实的“先证伪、再定制、后复合”三步实证（2010.01–2018.10，29 中信一级行业，850 日基钦滚动窗时序分位数/Z-score，月频买前 5 行业，不计费）：(1) 彻底证伪通用单一行业估值与热门复合指标：现金净流量 PCF（近半行业负值）与 PEG（负号翻转）不可用，PB-ROE 行业截面回归均衡线在 59.87% 的截面斜率竟向下（逻辑崩塌）；即便对 EP/EP_cut/BP/SP/OCFP 五大指标做 850 日滚动时序标准化，10 组单因子有 9 组跑输等权基准（BP 更是年化超额 -5.60% 至 -6.35%），仅 zscore_ocfp_ttm 微赚 +0.44%——根源在于行业层面动量远强于反转，单买低估极易左侧接飞刀且行业间估值指标不通用；(2) 三维分行业定制估值锚（规则一业绩稳健性 / 规则二行业择时收益，19/29 行业优选经营现金流 OCFP / 规则三成分股选股多空）：规则二多头年化超额提至 +1.18%（多空差 3.53%），仍难单独成策；(3) 与财务/动量复合（表 32）：估值拖累所有已成熟的双因子复合模型（-4.07% 至 -11.26%！），仅在单因子层面与营收增速排序相乘表现亮眼（规则二估值 × 营收增速：年化 11.04%/超额 7.35%/IR 1.15/胜率 57.1%）。【重大审计拦截】规则二与规则三为每个行业挑选最优估值指标的统计期（2010.01–2018.10）与后续行业轮动回测期（2010.01–2018.10）完全重叠，存在严重全样本前视偏差（Lookahead Bias）！复现时必须改为严格滚动历史样本外筛选；另第 21 页正文将 11.04% 年化总收益错写成“11.04% 年化超额收益”。
---

# 估值因子在行业配置中的应用——华泰行业轮动系列报告之五

## 1. 行业估值的三大“避坑证伪”（极高反面参考价值）
1. **剔除三大看似经典实则失真的行业估值指标**：
   - **`PCF`（现金净流量）**：所有行业均有大量负值（非银接近 50%），必须改用**经营现金流 `OCFP`**（仅 6 行业含负值）；
   - **`PEG`**：`PE` 与增速 `G` 频繁为负导致“负负得正”逻辑错乱；
   - **`PB-ROE` 行业截面回归**：2010–2018 年竟有 **`59.87%` 的截面回归斜率为负**（盈利越高估值反而越低），无法在行业层面充当均衡定价线！
2. **必须用 850 日（一轮 42m 基钦周期）滚动窗而非全历史扩展窗**：避免 2006–2007 周期股泡沫极值导致煤炭/石化此后十年永远“看似低估”。
3. **统一单一估值指标全军覆没（2010-01 至 2018-10，月频买最低估 5 行业，基准 `3.24%`）**：
   - `quantile/zscore_ep_ttm`：超额 `-0.52% / -2.01%`；
   - `quantile/zscore_epcut_ttm`：超额 `-0.10% / -1.34%`；
   - **`quantile/zscore_bp_lf`**：超额惨跌 **`-5.60% / -6.35%`**（IR `-0.50 / -0.57`，买破净低 PB 行业长期深陷价值陷阱！）；
   - `quantile/zscore_sp_ttm`：超额 `-3.92% / -3.55%`；
   - 仅 **`zscore_ocfp_ttm`** 微弱跑赢（`+0.44%`, IR `0.06`），全部 10 组胜率均 `< 46%`。
   - **经济学真相**：行业维度**动量远强于反转**，低估值绝非上涨充分条件，月频单买低估极易在景气下行通道左侧接飞刀。

## 2. 分行业定制估值锚（Rule 1 / 2 / 3）与跨大类复合测试
按三类维度为 29 个行业分别指派专属估值指标（三套结果无一行业完全一致）：
- **`Rule 1`（业绩分母环比波动最小最稳健）**：周期上游多选 `bp_lf`，医药/消费/金融多选 `epcut_ttm`/`ocfp_ttm` -> 多头年化 `4.63%`（超额 `+0.47%`, IR `0.05`）；
- **`Rule 2`（行业自身 850d 90%/10% 3 日估值择时年化最高，其中 19/29 行业最优为 `ocfp_ttm`！）** -> 多头 `5.13%`（超额 `+1.18%`, IR `0.14`），空头 `0.31%`（超额 `-2.35%`）；
- **`Rule 3`（行业成分股内 10% 多空年化最高）** -> 多头超额 `-0.16%`，空头反而 `+1.04%`（反向失效！）。
- **与财务质量/动量排序相乘复合（表 32 诚实边界）**：
  - **重要负面结论**：向已有的双因子财务复合 1/2（超额 `11.63%/7.83%`）或动量复合 1/2（超额 `9.73%/6.74%`）中再硬塞任何估值因子，**几乎全部显著拖累收益（`-2.4%` 至 `-11.3%`！）**；
  - 仅对**单因子**有效：最优组合为 **`Rule 2 估值 × 营收同比加速度`**（将单营收因子年化提升 `+5.41%` 至总年化 **`11.04%`**、年化超额 **`7.35%`**、IR **`1.15`**、超额 MDD `-10.47%`、胜率 `57.14%`）。

## 3. 重大审计拦截（复现必修正！）
1. **【严重全样本前视偏差（Lookahead Bias）！】**：`Rule 2`（图表 16，统计 2010-01-01 至 2018-10-31 行业择时收益挑各行业最佳估值）与 `Rule 3`（图表 17，统计同一区间选股收益）均**偷看了全部 8.8 年未来价格收益来确定行业估值映射表**，然后再用这张映射表在同一 `2010–2018` 区间内回测行业轮动与估值-营收复合！因此 `Rule 2` 胜过 `Rule 1` 以及 `+7.35%` 复合超额含有显著样本内前视水分，实盘必须改为**严格滚动历史窗口（如过去 3–5 年）动态确定各行业锚定指标**，或直接使用无前视的 `Rule 1` / 全行业通用 `ocfp_ttm` 检验。
2. **【原文文字笔误】**：第 21 页正文连写两次“达到 `11.04%` 的年化超额收益率、`7.35%` 的年化超额收益率”（前者实为**年化总收益率**）。

## 4. 跨资产 / ETF 迁移评估
- **行业 ETF 轮动（`direct`，但须去前视改造）**：本篇最核心的实战价值是**“估值防踩坑铁律”**——绝不可用单一 PB/PE 在行业间横向裸买低估（会长期重仓低估值价值陷阱），估值仅可作为**左侧安全边际滤网**与单维度景气/营收加速度结合，且优先选用经营现金流 `OCFP` 替代失真的 `PE/PB/PCF`。
