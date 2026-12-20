---
schema_version: '2.0'
doc_id: pdf_htsc_ai30_causal_inference
title: 从关联到逻辑：因果推断初探（华泰人工智能系列之三十）
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券金融工程研究
series: 华泰人工智能系列（第30篇）
authors:
- 林晓明
- 陈烨
- 李子钰
- 何康
- 王晨宇
report_date: '2020-04-24'
year: '2020'
publish_date: '2020-04-24'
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
- futures_commodity
- futures_index
migration_matrix:
  cn_equity: native
  futures_commodity: adapt_needed
  futures_index: adapt_needed
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: direct
  options: unassessed
research_domain: ai_ml_infrastructure
strategy_tracks:
- corporate_events
- cs_multifactor
- dl_rl_gp_mining
- earnings_pead_analyst
economic_l1:
- ml_composite_meta
- order_flow_positioning
- fundamental_quality_growth
economic_l2:
- multi_factor_combiner
- fund_institution_holdings
- investment_leverage_solvency
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- fundamental_pit
- holdings_flow_inst
- corporate_events_pit
reproducibility: needs_feature_eng
methodology:
- statistical_econometric
- event_study
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- '4223547'
source_url: https://github.com/industry-report/huatai-finengi-report
digest_rel_path: digests/2020/华泰证券/2020-04-24_htsc_ai30_causal_inference.md
abstract: 针对机器学习模型“关联驱动、混淆偏倚导致样本外失效”的痛点，华泰金工基于 Rubin 潜在结果模型（RCM）与微软 DoWhy 框架，归纳倾向性评分因果推断三步法：① 倾向性评分估计因果效应（PSM 匹配 / PSS 分层 / PSW 稳定化逆概率加权）；② 混淆变量标准化差 stddiff 均衡性检验；③ 100 次反驳测试（安慰剂处理 / 添加随机混淆变量 / 随机子集）。在经典 Lalonde（445 样本）验证后，将该框架用于 2016-01~2020-03 中证 800 成分股 4 个 Wind 概念对未来 1 个月收益截面排序值（0~1）的因果检验（控制 EP/BP/ROE_G_q/ROE_q/leverage/ln_capital/beta/return_1m/std_1m/turn_1m 等 10 个混淆变量）。PSW 均衡性与反驳表现最佳，估计结果为：基金重仓（季调）PSW=+0.0410（正向因果）、股票质押 PSW=-0.0169（反向因果）、预增 PSW=+0.0047 与护城河 PSW=+0.0048（反驳测试坍塌至 0 附近，因果效应存疑，因其信息大多被财务混淆变量吸收）。
---

# 从关联到逻辑：因果推断初探（华泰人工智能系列之三十）

## 1. 元数据与来源说明

- **报告标题**：从关联到逻辑：因果推断初探（华泰人工智能系列之三十）
- **作者**：林晓明（S0570516010001）、陈烨（S0570518080004）、李子钰（S0570519110003）、何康、王晨宇
- **机构**：华泰证券研究所（金工研究/深度研究）
- **报告日期**：2020-04-24（外部报告编号：`4223547`）
- **原始 PDF**：`track_b/huatai-finengi-report/【华泰金工】人工智能30：从关联到逻辑：因果推断初探.pdf`（共 24 页）
- **来源仓库**：`https://github.com/industry-report/huatai-finengi-report`
- **核验方式**：全文 `pdftotext -layout` 提取 + 第 8–9 页 PSW 权重与 `stddiff` 公式 `page_image` 视觉核验（涵盖图表 1–33 全部数值）。工具引用微软 `DoWhy`（`https://microsoft.github.io/dowhy/`）与 `EconML`（`https://econml.azurewebsites.net/`）。
- **核心参考文献**：Pearl (2009), *Causality*；Rosenbaum & Rubin (1984), *JASA* 79(387)；Robins, Hernán & Brumback (2000), *Epidemiology* 11:550–560；Austin (2009), *Statistics in Medicine*。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 三类关联来源与 RCM 潜在结果框架（第 5–6 页）

机器学习的统计关联包含三类来源：**因果关联（Causation，跨环境稳定）**、**选择性偏差（Selection bias）**与**混杂偏倚（Confounding bias）**。在 Rubin Causal Model（RCM）中，设二值处理变量 $T_i \in \{0,1\}$、潜在结果 $(Y_i(1), Y_i(0))$，在随机化独立假设 $T \perp (Y(1), Y(0))$ 下平均因果作用（ACE）可识别：
$$\mathrm{ACE}(T \to Y) = \mathbb{E}[Y_i(1) - Y_i(0)] = \mathbb{E}[Y_i \mid T_i=1] - \mathbb{E}[Y_i \mid T_i=0]$$
观测数据中存在同时影响 $T$ 与 $Y$ 的混淆变量 $W$，需通过**倾向性评分（Propensity Score）**将高维 $W$ 降维为标量 $PS_i = P(T_i=1 \mid W_i)$（由 Logistic 回归估计）。

### 2.2 倾向性评分法三步流程（图表 4、第 7–9 页，已视觉核验）

1. **估计因果效应**：
   - **PSM（倾向性评分匹配）**：最近邻匹配处理组与对照组中 $PS$ 最接近样本，未匹配样本丢弃；
   - **PSS（倾向性评分分层）**：按 $PS$ 分为 5–10 层（五等分可消除 >90% 特征偏差），层内估计后按样本量加权；
   - **PSW（倾向性评分加权，IPW）**：Robins 基础逆概率权重为 $W_t = \frac{1}{PS},\ W_c = \frac{1}{1-PS}$；为缓解两组样本量不均衡，报告采用 Hernán **稳定化权重**（$P_t$ 为全样本处理组占比）：
     $$W_t = \frac{P_t}{PS}, \qquad W_c = \frac{1 - P_t}{1 - PS}$$
2. **均衡性检验（Austin 2009 标准化差 `stddiff`）**：
   $$\mathrm{stddiff}(x) = \frac{|\mathrm{mean}(x_t) - \mathrm{mean}(x_c)|}{\sqrt{(\mathrm{var}(x_t) + \mathrm{var}(x_c))/2}}$$
   越小越均衡（PSS 按层评估，PSW 按加权后评估；通常以 $<0.1$ 作为经验良好阈值）。
3. **100 次反驳测试（Refutation）**：
   - **安慰剂数据法（Placebo Treatment）**：随机生成或无放回重抽样替换真实 $T$，期望新估计值趋近 `0`；
   - **添加随机混淆变量法（Random Common Cause）**：加入随机噪声混淆变量，期望估计值稳定；
   - **子集数据法（Data Subset）**：随机删除部分样本重估，期望估计值稳定。

### 2.3 A 股概念因果实验设置（图表 10–12）

- **样本**：中证 800 成分股，`2016-01` ~ `2020-03`（月度截面）；
- **处理变量 $T$**：是否属于该 Wind 概念指数成分股（`1` / `0`）；
- **结果变量 $Y$**：个股**未来 1 个月收益率截面排序分位值**（`0~1`，越大收益越高）；
- **10 个混淆变量 $W$（图表 12）**：`EP`（净利润 TTM/总市值）、`BP`（净资产/总市值）、`ROE_G_q`（最新 YTD ROE 同比增速）、`ROE_q`（最新 YTD ROE）、`financial_leverage`（总资产/净资产）、`ln_capital`（对数总市值）、`beta`（60 个月对上证综指回归 beta）、`return_1m`（过去 1 月收益）、`std_1m`（过去 1 月日收益标准差）、`turn_1m`（过去 1 月日均换手率，剔除停牌/涨跌停）。

### 2.4 核验注记与方法论边界

- **无策略净值回测**：本文测量的是**单月截面收益排名的因果效应差值（ATE/PSM/PSS/PSW）**，未报告多空组合年化收益、夏普比率、IC/IR 或换手率（均**未报告**）。
- **基金重仓市值混淆残留（图表 16）**：在“基金重仓(季调)”中，`ln_capital` 的 PSW `stddiff = 0.1022`（PSS 高达 `0.7814`），显示大市值偏倚仍有轻微残留，落地选股需叠加市值中性化或双重稳健（DR / DML）。
- **反驳测试数值漂移注记（图表 17、22）**：在“基金重仓”与“股票质押”中，添加随机混淆变量与子集法均值相比真实值分别出现一定幅度的同向放大（基金重仓 `0.0410 -> 0.0583/0.0515`；股票质押 `-0.0169 -> -0.0236/-0.0268`），原文仍判定通过反驳（显著异于安慰剂 `-0.0032/-0.0072`）；复现时应核查 `DoWhy` 版本对子集采样与随机混淆变量的默认实现及 PS 截断（clipping）。
- **未观察混淆变量风险**：倾向性评分法依赖“无未观测混淆（unconfoundedness）”假设；例如“基金重仓”可能还混杂分析师覆盖、基本面预期（未入 $W$）。

## 3. 实证指标与图表核验

### 3.1 基准验证：Lalonde 数据集（445 样本：处理 185 / 对照 260，图表 7–9）

| 方法 | 真实因果效应 ($) | 安慰剂均值 | 添加随机混淆变量均值 | 随机子集均值 | 6 混淆变量 `stddiff` 范围 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| PSM | `2196.61` | `-101.49` | `1652.11` | `1585.19` | `0.0455 ~ 0.0974` |
| PSS | `1630.92` | `92.80` | `1627.53` | `1681.75` | `0.0029 ~ 0.1317` |
| **PSW** | **`1618.33`** | `-84.82` | **`1617.47`** | **`1619.53`** | **`0.0054 ~ 0.0272`** |
| ATE（未控混淆） | `1794.34` | — | — | — | — |

### 3.2 中证 800 四大概念因果效应与反驳测试汇总（2016-01~2020-03，图表 14–33）

| 概念（定义摘要） | ATE | PSM | PSS | **PSW** | PSW `stddiff` 区间 | 安慰剂 (PSW) | 随机混淆 (PSW) | 子集 (PSW) | 结论 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **基金重仓（季调）**（累计持仓前 80%，4/30、8/31、10/31 调仓） | `0.0373` | `0.0388` | `0.0365` | **`0.0410`** | `0.0083~0.1022` | `-0.0032` | `0.0583` | `0.0515` | **正向因果效应** |
| **股票质押**（累计质押市值前 70%） | `-0.0153` | `-0.0118` | `-0.0082` | **`-0.0169`** | `0.0120~0.0258` | `-0.0072` | `-0.0236` | `-0.0268` | **反向因果效应** |
| 预增（预告盈利增幅 >100% 等） | `0.0149` | `0.0138` | `0.0093` | **`0.0047`** | `0.0062~0.0160` | `-0.0045` | `0.0008` | `-0.0002` | 因果效应存疑 |
| 护城河（行业累计利润前 70% 且连续 3 年） | `0.0298` | `0.0205` | `0.0143` | **`0.0048`** | `0.0145~0.0299` | `-0.0069` | `-0.0068` | `-0.0077` | 因果效应存疑 |

- **经济解释（第 20 页）**：“预增”和“护城河”的定义与 `ROE/成长/规模` 等混淆变量高度重合，控制混淆后效应骤降（如护城河从 ATE `0.0298` 降至 PSW `0.0048`）且反驳失败；“基金重仓”与“股票质押”包含了传统 10 因子未解释的增量机构/融资约束信息，因而保留了稳健的正/负因果效应。

## 4. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：
  - **直接可用（因子与事件准入质检）**：PSW + `stddiff` + 3 类反驳测试可作为**多因子库入库前的“因果去混淆审核器”**，检验任意概念/事件/另类标签在剥离 Barra 10 风格后是否仍具真实增量效应，避免把“护城河=高 ROE 大盘”这类冗余标签误作独立 Alpha。
  - **可直接落地标签**：关注“基金重仓（季调）”的正向增量与“高股票质押”的负面排雷过滤；注意使用 PIT 披露日（4/30、8/31、10/31 后首个交易日）防前视偏差，并进一步控制行业哑变量与分析师预期。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **需改造适配（adapt_needed）**：报告原生对象为 A 股截面概念，不可直接照搬“股票质押/基金重仓”；但 **PSW 因果去混淆方法论**可改造用于检验期货事件/品种特征（如：进入低库存状态、交易所提保/限仓、显著仓单注销、席位大幅增仓），将趋势动量、波动率、基差/Carry、流动性作为混淆变量 $W$，识别剥离传统因子后的纯事件因果效应。
  - **可用 500ms 五档快照近似替代 L3**：无需 L3。
  - **依赖逐笔委托无法直接复现**：无 L3 依赖（不适用）。
- **高频做市/执行 (`hft_maker`)**：
  - 不直接用于实时报价循环（离线推断工具）。离线 TCA 研究中，可用 PSW/EconML 的 **Double Machine Learning（DML）** 评估“改用主动吃单 vs 被动挂单”“新撤单阈值”对滑点与成交率的真实因果影响（控制波动率、价差、深度等混淆变量），消除选择性偏差。
- **可直接落地的候选因子/信号表达式清单**：
  - `fund_heavy_flag`: 最新季报披露完毕后，基金持仓市值累计占比前 80% 哑变量（direction `+1`，注意搭配 `ln_capital` 中性化）
  - `high_pledge_flag`: 最新质押市值累计占比前 70%（或改善为质押比例 `pledged_shares / total_shares`）负面风险过滤标签（direction `-1`）
  - `psw_causal_effect(T, Y, W)`: 通用截面去混淆检验函数（输入处理变量 `T`、下期收益排位 `Y`、风格混淆矩阵 `W`）

## 5. 衍生因子/模型卡片清单

已写入 [wave_g8_b.jsonl](file:///home/xav/project/Research_KB/raw_sources/github/staging/wave_g8_b.jsonl)（共 3 张）：

1. `KB_pdf_htsc_ai30_causal_inference_01_PSW_IPW_EST` — 稳定化倾向性评分加权（PSW/IPW）因果效应估计与反驳框架
2. `KB_pdf_htsc_ai30_causal_inference_02_FUND_HEAVY_CONCEPT` — 基金重仓（季调，累计市值前 80%）正向因果标签
3. `KB_pdf_htsc_ai30_causal_inference_03_STOCK_PLEDGE_CONCEPT` — 股票质押（累计市值前 70%）负面因果排雷标签
