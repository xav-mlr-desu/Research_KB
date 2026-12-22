---
schema_version: '2.0'
doc_id: pdf_htsc_ai19_bootstrap_2019
title: 人工智能 19：偶然中的必然：重采样技术检验过拟合
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券研究所
series: 华泰人工智能系列
authors:
- 林晓明
- 陈烨
- 李子钰
- 何康
report_date: '2019-04-22'
year: '2019'
publish_date: '2019-04-22'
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
  convertible_bond: direct
  options: direct
research_domain: ai_ml_infrastructure
strategy_tracks:
- cs_multifactor
- dl_rl_gp_mining
economic_l1:
- ml_composite_meta
economic_l2:
- multi_factor_combiner
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- fundamental_pit
reproducibility: ready_formula
methodology:
- tree_boosting
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- '3713163'
source_url: local://raw_sources/github/track_b/huatai-finengi-report/【华泰金工】人工智能19：偶然中的必然：重采样技术检验过拟合20190422.pdf
digest_rel_path: digests/2019/华泰证券/2019-04-22_htsc_ai19_bootstrap_overfit.md
abstract: 华泰人工智能系列第 19 篇（林晓明/陈烨/李子钰/何康，2019-04-22；全文完整涵盖并复测了 AI16 分组时序交叉验证核心结论）引入统计学三层级自助法（Bootstrap，构建 100 个“平行宇宙 A 股”）与单因素重复测量方差分析（One-Way Repeated Measures ANOVA），严格检验“样本外选优胜出究竟是必然规律还是单路径偶然”。首先复验 AI16：分组时序交叉验证（TSCV）选出浅树 max_depth=3–5（而非 K 折偏爱的深树 10），将真实全样本 RankIC 从 13.35% 提至 13.96%、多空年化从 34.64% 提至 37.98%（夏普 5.54）、Top 组合年化 17.83%。随后展开三层级 Bootstrap：(1) 样本内截面重采样：RankIC 标准差仅 0.08% 且均值微降（13.75%），说明训练噪音轻微损伤模型；(2) 样本外截面重采样：RankIC 标准差 0.18%（均值 13.88% 几乎无偏），但多空夏普左偏（5.54->5.16）；(3) 回测月份重采样：方差暴增一个数量级（RankIC 标准差 0.81%、Top 年化收益标准差高达 13.45%！）。ANOVA 检验表明：TSCV 相对 K 折在 RankIC 与多空收益上的胜出概率高达 0.98–1.00（统计必然），但在多空夏普上仅 0.42–0.65（难以确证必然）。【重大审计捕获】图表 55 在方案三（回测月份重采样）下将 Top 组合夏普比率算成 3.13±1.99，相对真实值 0.66 暴涨近 5 倍，系对重采样月度路径套用错误的年化/波动率计算所致（该 Bug 后被 AI20 图表 39 继承）！
---

# 人工智能 19：偶然中的必然：重采样技术检验过拟合

> 注：本篇完整复盘并扩展了华泰《人工智能 16：再论时序交叉验证对抗过拟合》的全部实验设定与真实基准数据（故本库归档精读本篇并收编 `AI16` 核心结论，避免重复冗余）。

## 1. 基准复验（收编 `AI16`）：分组时序交叉验证 vs 传统 K 折
在 70 因子 XGBoost 选股框架（2011–2019）中，对比**传统随机 K 折 CV** 与**按时间分组的时序交叉验证（Grouped TSCV，同月所有股票必落同一折，严防截面同日泄露）**：
- **超参选择差异**：传统 K 折因允许同月股票在训练/验证折间“串门”，过度偏爱极深过拟合树 **`max_depth = 10`**；而分组 TSCV 稳健选出浅树 **`max_depth = 3–5`**。
- **真实历史样本外绩效对比**：
  - `K-Fold CV`：月均 RankIC **`13.35%`**，十分组多空年化 **`34.64%`**；
  - `Grouped TSCV`：月均 RankIC **`13.96%`**（`+0.61pp`），十分组多空年化 **`37.98%`**（`+3.34pp`）、多空夏普 **`5.54`**，Top 组合年化 **`17.83%`**（真实夏普 **`0.66`**）。

## 2. 三层级 Bootstrap（100 个“平行宇宙”）与重复测量 ANOVA
仅靠单条历史路径比较模型 A 与 B，无法区分“真实方法论优势”与“运气噪音”。报告设计三层有放回重采样（各 `N = 100` 次）：

| 重采样层级（方案） | 重采样对象 | `Grouped TSCV` RankIC 均值 ± 标准差 | 关键统计与分布特征 | `TSCV` 胜过 `K-Fold` 概率 $P(\text{best})$ |
|---|---|---:|---|---:|
| 真实历史样本（基准） | 无重采样 | `13.96%`（多空 `37.98%`, SR `5.54`） | 单路径点估计 | — |
| **方案 1：样本内截面 Bootstrap** | 每月训练集股票有放回抽样 | `13.75% ± 0.08%` | 方差极窄，均值略左移（重复抽样等价于引入训练噪音） | RankIC / 多空收益 **`0.98–1.00`** |
| **方案 2：样本外截面 Bootstrap** | 每月测试集股票有放回抽样 | `13.88% ± 0.18%` | RankIC 近无偏，但多空夏普明显左偏（`5.54 -> 5.16`） | RankIC / 多空收益 **`0.98–1.00`** |
| **方案 3：回测月份 Bootstrap** | 全部回测月份有放回抽样 | `13.96% ± 0.81%` | **方差骤增！Top 年化收益标准差高达 `13.45%`** | RankIC / 多空收益 **`0.98–1.00`**；多空夏普仅 **`0.42–0.65`** |

- **单因素重复测量方差分析（One-Way Repeated Measures ANOVA）**：因每个平行宇宙中不同模型共享同一批重采样市场，需用配对/重复测量检验消除市场主效应后再评估模型间显著性。结果证实：分组 TSCV 在 **RankIC 与多空收益率** 上战胜 K-Fold 具有高度统计必然性（`P = 0.98–1.00`），但**多空夏普指标受月度波动结构扰动极大，单靠回测夏普差值极难证伪过拟合**。

## 3. 重大审计捕获（复现必避坑！）
1. **【图表 55 重大计算 Bug（夏普放大近 5 倍！）】**：在方案 3（回测月份重采样）的汇总结果中，图表 55 报出 `Top 组合夏普比率 = 3.13 ± 1.99`，而真实历史 `Top 组合夏普比率` 仅为 **`0.66`**（暴涨近 5 倍！）。该异常在逻辑上完全不可能由月度有放回重采样引起（月份打乱不改变月收益一二阶矩期望），显然是代码在计算重采样路径夏普时误将年化因子/无风险利率或波动率分母写错（例如把月度收益直接累计为年化却未正确按 $\sqrt{12}$ 缩放波动率）。**且该错误数值被下周发布的《人工智能 20》图表 39 原封不动引用！**
2. **月份独立重采样的时序破坏**：方案 3 假设各月独立同分布（i.i.d.），破坏了动量/风格周期的跨月自相关性，实际工程检验有持续性的策略（尤其是 CTA 趋势策略）应改用 **Stationary Block Bootstrap（平稳分块自助法）** 保留时序自相关结构。

## 4. 跨资产 / 期货迁移评估
- **全资产回测审计基础工具（`direct`）**：期货 CTA 样本长度有限且多为单条宏观周期路径，最容易陷入“样本外跑赢只是撞上了一段大行情”的幸存者幻觉。**务必将 `Grouped TSCV`（防同日跨品种泄露）+ `Block Bootstrap + 配对检验` 纳入回测框架标配**；同时谨记本篇最锋利的实证教训——**回测时间区间选取带来的方差（`Top std 13.45%`）比训练样本扰动大两个数量级**，切勿仅凭 2–3 年高夏普就宣称模型显著优于基线。
