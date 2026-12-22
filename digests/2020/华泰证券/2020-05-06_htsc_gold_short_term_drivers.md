---
schema_version: '2.0'
doc_id: pdf_htsc_gold_short_term_2020
title: 黄金的短期价格影响因素与规律——美国实际利率、通胀、股市影响金价短期表现
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券金融工程研究
series: 华泰黄金专题研究
authors:
- 林晓明
- 黄晓彬
- 刘依苇
- 韩晳
report_date: '2020-05-06'
year: '2020'
publish_date: '2020-05-06'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- futures_commodity
- etf_lof
- multi_asset
applicable_assets:
- futures_commodity
- etf_lof
- multi_asset
- fx_crypto
- fund_public_private
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: native
  futures_index: adapt_needed
  futures_treasury: adapt_needed
  etf_lof: native
  convertible_bond: not_applicable
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- macro_cycle_clock
- cta_fundamental_inventory
- etf_rotation_t0
economic_l1:
- macro_cross_asset
- liquidity_microstructure
economic_l2:
- liquidity_rates_fx
- growth_inflation_credit
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- rates_macro_indicators
- etf_iopv_pcf_fund_nav
reproducibility: needs_feature_eng
methodology:
- statistical_econometric
- time_series_signal
- signal_processing
kb_status: tier1_verified
external_report_ids:
- '4236135'
source_url: https://github.com/industry-report/huatai-finengi-report
digest_rel_path: digests/2020/华泰证券/2020-05-06_htsc_gold_short_term_drivers.md
abstract: 华泰金工在前期“20年一轮回黄金大周期”研判（上海金目标420元/克）基础上，将黄金视为金融资产，采用月频VAR-格兰杰因果检验-正交化脉冲响应（IRF）定量检验伦敦金现的短期驱动因素：1) 美国实际利率（近似为10Y美债减月度CPI环比）与伦敦金月度水平相关系数-0.84，一阶差分VAR(1)显示两者互为格兰杰因果（p=0.041/0.049），正向1σ冲击压低金价持续1–3个月；2) 美国通胀率VAR(4)显示通胀是金价单向格兰杰原因（p=0.106，85%置信度），正冲击短期利多金价；3) 标普500 VAR(1)显示股指是金价单向格兰杰原因（p=0.036），正冲击压低金价持续0–4个月；石油、商品与不确定性指数短期不显著，美元同步反向无预示力。进一步以均值比较检验筛查238个美国指标（粗钢产量+3.36%正向、私人固定投资-3.45%反向等）与600余个中国指标（法定准备金率5.69%反向、活期利率4.56%反向等，揭示宽松货币经汇率贬值推升上海金）。同时剖析2008年与2020年3月VIX飙升期黄金因流动性危机遭错杀背离基本面的特征，并梳理黄金ETF（以华夏518850为例，Au99.99、黄金租赁上限30%、T+0实物申赎套利）配置工具。注：本文未构建交易回测净值/夏普，仅报告统计检验p值与条件月均超额收益。
---

# 黄金的短期价格影响因素与规律——美国实际利率、通胀、股市影响金价短期表现

## 1. 元数据与来源说明

- **报告标题**：黄金的短期价格影响因素与规律（副标题：美国实际利率、通胀、股市影响金价短期表现）
- **作者**：林晓明（S0570516010001）、黄晓彬（S0570516070001）、刘依苇、韩晳
- **机构**：华泰证券研究所（金工研究/深度研究）
- **报告日期**：`2020-05-06`（外部报告编号：`4236135`，与归档库 `rpt_4236135` 重叠）
- **原始 PDF**：`track_b/huatai-finengi-report/【华泰金工】黄金的短期价格影响因素与规律.pdf`（共 23 页）
- **来源仓库**：`https://github.com/industry-report/huatai-finengi-report`
- **核验方式**：全文 `pdftotext -layout` 提取 + 第 7/9/11 页（IRF 图表 6/8/12）与第 17 页（图表 20 逻辑框架）`page_image` 视觉核验；核对图表 1–24。
- **前置关联**：《大周期拐点的黄金中长线配置机会》（2019-05-17）、《二十年一轮回的黄金投资大周期》（2019-08-26）、《黄金定价基础：市场构成及参与者》（2020-04，发现纽约市场短期持仓波动主导者为非商业投机/基金而非矿企）。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 长周期定位锚定（p.4–5，图表 1–3）

- 长周期三锚：美元指数（货币属性，顶部区域）、CRB 综合商品指数（商品属性，中长周期上行）、10Y 美债收益率（金融属性）。
- 对伦敦金现同比序列做 **42/100/200 个月高斯滤波**，当前位置类比 1984 年（随后 2 年涨 >70%）与 2001 年（随后 10 年大牛市涨约 600%）。
- 2019-05-17 至 2020-04-24 期间，伦敦金现 +35.26%、上海金 +32.34%；维持上海金目标价 **420 元/克**（注：原文未给出具体定价公式）。

### 2.2 VAR-格兰杰因果-IRF 短期驱动检验（p.6–12，图表 5–12，IRF 图已视觉核验）

所有模型均为**月频一阶差分**序列，通过 AIC/QIC/FPE 定阶并通过单位圆平稳性检验：

1. **美国实际利率模型（VAR(1)）**：
   $$\text{real\_rate}_t \approx y_{10Y,t}^{\text{US}} - \left(\frac{\text{CPI}_t}{\text{CPI}_{t-1}} - 1\right), \qquad \begin{bmatrix} d\_\text{interest}_t \\ d\_\text{gold}_t \end{bmatrix} = \mathbf{A}_0 + \mathbf{A}_1 \begin{bmatrix} d\_\text{interest}_{t-1} \\ d\_\text{gold}_{t-1} \end{bmatrix} + \boldsymbol{\varepsilon}_t$$
   - 水平月度相关系数：**-0.84**（2005-01~2020-03 区间图示）。
   - **重要口径警示**：公式中以月度 CPI 环比 $\text{CPI}_t/\text{CPI}_{t-1}-1$（未年化）直接从年化 10Y 名义收益率中扣减，存在量纲未年化误差（正确应使用同比通胀或 TIPS 10Y 盈亏平衡利率）。

2. **美国通胀率模型（VAR(4)）**：
   $$\begin{bmatrix} d\_\text{inflation}_t \\ d\_\text{gold}_t \end{bmatrix} = \mathbf{A}_0 + \sum_{k=1}^{4} \mathbf{A}_k \begin{bmatrix} d\_\text{inflation}_{t-k} \\ d\_\text{gold}_{t-k} \end{bmatrix} + \boldsymbol{\varepsilon}_t$$

3. **标普 500 指数模型（VAR(1)）**：
   $$\begin{bmatrix} d\_\text{index}_t \\ d\_\text{gold}_t \end{bmatrix} = \mathbf{A}_0 + \mathbf{A}_1 \begin{bmatrix} d\_\text{index}_{t-1} \\ d\_\text{gold}_{t-1} \end{bmatrix} + \boldsymbol{\varepsilon}_t$$

**格兰杰因果检验汇总**（图表 5、7、11）：

| 检验假设（Equation ← Excluded） | 模型阶数 | $\chi^2$ | df | Prob > $\chi^2$ | 结论 | IRF 视觉核验 vs 原文描述差异 |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| `D_实际利率 ← D_黄金价格` | VAR(1) | 3.873 | 1 | **0.049** | 互为因果 | 图表 6 裁剪单图从 **-3.5**（95% CI: -6~0）衰减至 0（持续 1–3 期）；原文误引“右上角” |
| `D_黄金价格 ← D_实际利率` | VAR(1) | 4.181 | 1 | **0.041** | 显著反向 | 同上 |
| `D_通胀率 ← D_黄金价格` | VAR(4) | 1.6868 | 1\* | 0.194 | 不显著 | 图表 8 裁剪单图第 0 期 **+7**、第 1 期 **-3**、第 2 期 +1 后归零；与原文“0–5 中值 2.5”不完全一致 |
| `D_黄金价格 ← D_通胀率` | VAR(4) | 2.6113 | 1\* | 0.106 | 85% 置信度 | 同上（注意 `df=1` 与正文 `VAR(4)` 表述不一致，疑似 Stata 表导出设定） |
| `D_标普500 ← D_黄金价格` | VAR(1) | 2.5611 | 1 | 0.110 | 不显著 | 图表 12 裁剪单图第 1 期约 **-3**、第 2 期 +0.7 后归零；与原文“下降 0–3 中值 1.5”基本吻合 |
| `D_黄金价格 ← D_标普500` | VAR(1) | 4.3873 | 1 | **0.036** | 显著反向 | 同上（p.9 正文笔误写“美国通胀率”实为标普 500） |

- **负检验结论**（p.12）：石油、大宗商品价格、经济不确定性指数在短期 VAR 检验下对金价**统计不显著**；美元指数与金价同步反向，**缺乏滞后预示力**。
- **报告方法局限**（p.12）：(1) 正交 IRF 依赖残差不变假设；(2) 仅指示数月方向；(3) 异常冲击期（如流动性危机）因果关系可能失效；(4) 全文未给出 VAR 样本起止年月及具体系数矩阵。

### 2.3 宏观指标均值比较检验（p.13–16，图表 14–18）

**筛选规则**：若 $T-1$ 月宏观指标当月同比相对 $T-2$ 月上行（或下行），记录 $T$ 月黄金收益率；以条件均值减全样本均值衡量领先超额收益（*注：原文未报告 t 统计量、样本起止日期及多重检验校正，且明确声明部分统计显著指标缺乏经济逻辑*）。

- **美国 9 大类 238 个指标 → 伦敦金现（月均超额 >2%，图表 16）**：
  - 正向指示：`美国:粗钢产量:当周同比` (**+3.36%**)、`政府消费支出和投资总额:同比` (**+2.09%**)
  - 反向指示（即下行预示金价上行）：`国内私人投资总额:同比` (**+3.45%**)、`商品和服务进口:同比` (**+3.20%**)、`固定投资:同比` (**+2.75%**)、`耐用品个人消费支出:同比` (**+2.68%**)、`个人消费支出:同比` (**+2.48%**)、`非耐用品PCE:同比` (**+2.30%**)、`服务PCE:同比` (**+2.26%**)。
- **中国 10 大类 600 余个指标 → 上海金（月均超额 >2.5%，图表 18）**：
  - 正向指示：`社融规模占比:新增人民币贷款` (**+3.53%**)、`1Y/3Y 定期存款利率` (**+2.79%**)、`工业企业主营活动利润:当月同比` (**+3.85%**)
  - 反向指示：`央行法定准备金存款利率` (**+5.69%**)、`活期存款利率` (**+4.56%**)、`政府支持债券发行量` (**+4.34%**)、`租赁和商务服务业生产指数` (**+3.26%**)、`社会融资规模` (**+2.95%**)。
  - **机制解释**：中国缺乏国际黄金定价权，国内宽松货币/财政政策主要通过**人民币兑美元贬值渠道**放大上海金相对伦敦金的涨幅（如 2020-01-21 至 3 月底）。

### 2.4 流动性危机错杀与逻辑框架（p.16–17，图表 19–20；p.17 已视觉核验）

- **VIX 飙升错杀规律**：2008 年流动性危机期黄金因抛售换现金从 2008-03 至 2008-11 下跌 **>25%**，随后 QE 落地、流动性恢复驱动金价快速回升；2020 年 3 月上旬暴跌机制相同。
- **图表 20 四维逻辑框架（视觉核验补充）**：除基本面（实际利率/通胀/美股/美国经济）、汇率（人民币贬值）、流动性（VIX 危机缓解）外，新增 **交易者角度：COMEX 黄金管理基金头寸与金价高度相关（当时空头持仓处于历史低位）**。

### 2.5 黄金配置工具对比与 ETF 套利规则（p.18–21，图表 21–24）

- **国内 6 类黄金工具对比**：实物金（变现成本 >30%）、纸黄金（0.25%）、**黄金期货**（上期所，双边万二、带杠杆可做空）、**Au99.99 现货**（0.06%）、Au(T+D)（约万十五、可做空）、**黄金 ETF**（申赎费 0、交易同股票、管理费 0.50%+托管费 0.10%，以华夏 `518850` 为例：≥90% 投资现货合约，黄金租赁出借上限 30%/单对手上限 10%，支持 **T+0 交易与实物申赎折溢价套利**；日均跟踪偏离度目标 ≤0.2%，年化跟踪误差 ≤2%）。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：**需适配（`adapt_needed`）**。可用于有色金属/贵金属板块（黄金股）的月度宏观景气过滤；不可直接用于个股截面 Alpha 选股。注意若以人民币计价黄金股做多，需同时纳入“美元实际利率 + USD/CNY 汇率”双因子。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：**原生适用于日频/月频贵金属 CTA（`native`）**：沪金（AU）与 COMEX 黄金（GC）实盘建议直接用 **10Y TIPS 实际利率**（修复原文未年化 CPI 减法瑕疵）叠加 **SPX 避险回撤**与 **CFTC 非商业净多头拥挤度**；同时在 **VIX 脉冲飙升至极端阈值（如 >35–40）** 时加入去杠杆降仓/流动性恢复反手规则，防止 2008/2020 式错杀爆仓。
  - **可用 500ms 五档快照近似替代 L3**：不适用（宏观驱动）。另注：黄金 ETF（`518850`/`518880`）与 `AU` / `Au99.99` 的 **T+0 实物申赎折溢价套利**本身则可用 500ms/3s 盘口快照实时监控执行。
  - **依赖逐笔委托无法直接复现**：无。
- **高频做市/执行 (`hft_maker`)**：**不适用**。仅可引用报告对 **夜盘流动性与 VIX 极端冲击** 的提示：在美股暴跌/美元流动性挤兑期，黄金失去避险负相关而变为同向抛售，跨资产库存对冲模型（以金对冲股指风险）必须动态下调相关假设或暂停对冲。
- **可直接落地的候选因子/信号表达式清单**：
  1. `gold_real_rate_chg = -(us_tips_10y_t - us_tips_10y_t1)`（修复原报告未年化 CPI 瑕疵后的实际利率驱动信号）
  2. `gold_us_cpi_shock = +(us_cpi_yoy_t - us_cpi_yoy_t1)`（通胀正向短期驱动，滞后 0–2 月）
  3. `gold_spx_hedge = -(spx_ret_1m)`（标普 500 负向避险驱动，滞后 0–4 月）
  4. `shgold_fx_basis = (au_shanghai_ret - london_gold_ret) ~ delta_usdcny`（上海金相对伦敦金的汇率溢价因子）
  5. `gold_vix_crisis_filter = 1 if (vix_level > 35 and delta_vix > 0) else 0`（流动性危机错杀暂停/降杠杆风控闸门）
