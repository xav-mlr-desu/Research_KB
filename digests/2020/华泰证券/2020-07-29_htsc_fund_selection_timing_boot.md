---
schema_version: '2.0'
doc_id: pdf_htsc_fund_ability_boot_2020
title: 基金选股择时能力的定量分析法——我国公募基金大多具有较强选股能力
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券研究所
series: 华泰金工基金研究系列
authors:
- 林晓明
- 黄晓彬
- 刘依苇
report_date: '2020-07-29'
year: '2020'
publish_date: '2020-07-29'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- fund_public_private
applicable_assets:
- fund_public_private
- equity
- multi_asset
migration_matrix:
  cn_equity: direct
  futures_commodity: adapt_needed
  futures_index: adapt_needed
  futures_treasury: not_applicable
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: asset_allocation_fof
strategy_tracks:
- fof_fund_selection
economic_l1:
- macro_cross_asset
- order_flow_positioning
economic_l2:
- style_risk_beta
- fund_institution_holdings
input_freq: daily
holding_horizon: long_term
data_tiers:
- etf_iopv_pcf_fund_nav
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- statistical_econometric
- closed_form_formula
kb_status: tier1_verified
external_report_ids:
- '4294691'
source_url: local://raw_sources/github/track_b/huatai-finengi-report/【华泰金工】基金选股择时能力的定量分析法.pdf
digest_rel_path: digests/2020/华泰证券/2020-07-29_htsc_fund_selection_timing_boot.md
abstract: 华泰金工基金能力定量评估专题（林晓明/黄晓彬/刘依苇，2020-07-29）分两大支柱系统检验中国公募权益基金的真实选股、择时能力及“实力 vs 运气”归因：(1) 选股择时分解：基于 T-M（二次连续时变 Beta）、H-M 与 C-L（分段二分 Beta）三模型及两套基准（宽基混合基准 vs 基金自身业绩比较基准），在 2014.03–2020.04 五段牛熊震荡市及全区间测试 3,054 只四类开放式基金周频收益，证实全区间四类基金选股为正占比高达 77.2%–96.0%（宽基基准 84.5%–96.0%），但除灵活配置型外其余三类因仓位/风格限制缺乏择时能力，且两轮熊市（2015–16、2018）全市场择时全面失效；2016–18 震荡市灵活配置基金突出选股红利部分源于高达 90% 仓位参与 IPO 打新。(2) 残差 Bootstrap 分离实力与运气：以 FF5（中位调整 R^2=0.93，年化 Alpha 中位数 2.2%，超 65% 为正）为主框架对 CSMAR 350 只主动股基（2010–2020.04 日频）执行 K=1000 次残差重采样，报告显示 60% 基金落入右侧拒绝域（正向选股实力）、33% 左侧拒绝域（负向）、仅 7% 落入接受域（纯运气）；分组 CDF 显示高 Alpha 组、小发行规模组、短存续期组（验证 Carhart 业绩收敛律）与成长/增值风格组实力占比更高。【审计捕获（重大方法与公式隐患）】(a) 图表 17/21/47“显著为正占比”实为条件概率 P(显著|系数>0) 而非全样本占比（如平衡混合择时为正仅 8.70%，显著为正却报 50.00%），正文误作无条件解读；(b) 图表 32 报告 FF5 日频回归 t(alpha) 中位数高达 8、90% 分位达 41、最大值达 98–113（对应不合常理的年化 IR>30），疑似误将年化 Alpha 除以日频残差标准差或标度错位；(c) 独立单基金残差 Bootstrap 未如 Fama-French(2010) 跨截面联合抽样日期 t，破坏了医药/消费抱团基金截面残差相关性，叠加幸存者偏差，系统性夸大了“60%靠实力、仅7%靠运气”的结论；(d) 多处公式印刷错误（第8页 C-L 牛熊 Beta 符号写反；图8 Jensen 误写双等号、H-M 误写 max(rf-rm,0)；图29
  FF5/Carhart4 漏写截距 alpha_i）。
---

# 基金选股择时能力的定量分析法

## 1. 选股与择时能力评价模型体系（正误勘校版）
设 $r_p$ 为基金收益率，$r_m$ 为市场组合收益率，$r_f$ 为无风险利率（采用各区间一年期定存利率均值：`2014.03–2015.05` 取 `2.75%`，其余区间取 `1.50%`）：
1. **Jensen 单因素模型（定值 Beta）**：$r_p - r_f = \alpha_p + \beta_p(r_m - r_f) + \varepsilon_p$（无法识别择时）。
2. **Treynor & Mazuy（T-M，1966，连续时变 Beta）**：假设 $\beta_p = \beta_{1,p} + \beta_{2,p}(r_m - r_f)$，特征线为二次曲线：
   $$r_p - r_f = \alpha_p + \beta_{1,p}(r_m - r_f) + \beta_{2,p}(r_m - r_f)^2 + \varepsilon_p$$
   $\alpha_p > 0$ 代表正向选股能力，$\beta_{2,p} > 0$ 代表正向择时能力（下凹特征线）。
3. **Henriksson & Merton（H-M，1981，二分 Beta 差值）**：
   $$r_p - r_f = \alpha_p + \beta_1(r_m - r_f) + \beta_2 \max(r_m - r_f,\ 0) + \varepsilon_p$$
   下跌时 Beta 为 $\beta_1$、上涨时为 $\beta_1+\beta_2$；$\beta_2 > 0$ 为正向择时。
4. **Chang & Lewellen（C-L，1984，分离牛熊 Beta）**：
   $$r_p - r_f = \alpha_p + \beta_1 \min(0,\ r_m - r_f) + \beta_2 \max(0,\ r_m - r_f) + \varepsilon_p$$
   熊市 Beta 为 $\beta_1$、牛市 Beta 为 $\beta_2$（原报告第 8 页正文将二者标注写反），$\beta_2 - \beta_1 > 0$ 为正向择时。

## 2. 四类公募基金分行情实证（2014.03–2020.04，周频）
样本涵盖 Wind 开放式基金 `3,054` 只（普通股票型 `438`、偏股混合 `1,133`、平衡混合 `83`、灵活配置 `1,400`），对照两套市场组合：① **宽基基准**（股基 `0.4×HS300 + 0.4×ZZ500 + 0.2×中债新综合`；混合基 `0.25×HS300 + 0.25×ZZ500 + 0.5×中债`）；② **基金自身业绩比较基准**。T-M 模型核心结果（H-M/C-L 结论一致，见附录 1）：

| 区间与行情（沪深300涨跌） | 基准 | 普通股基选股为正 | 普通股基择时为正 | 灵活配置选股为正 | 灵活配置择时为正 | 核心归因结论 |
|---|---|---:|---:|---:|---:|---|
| 14.03–15.05 牛市 (+125.5%) | 宽基 / 自基准 | 48.0% / 79.2% | 76.0% / 69.3% | 60.3% / 72.4% | 72.4% / 50.6% | 顺势择时强；相对自基准选股强 |
| 15.06–16.02 熊市 (-40.6%) | 宽基 / 自基准 | 81.1% / 81.1% | 39.6% / 27.7% | 79.8% / 65.8% | 53.3% / 52.0% | 急跌难减仓，择时全面失效；选股正但不显著 |
| 16.03–18.01 震荡牛 (+39.8%) | 宽基 / 自基准 | 56.5% / 48.8% | 82.6% / 77.7% | 72.8% / 54.9% | 39.0% / 62.1% | 漂亮50分化+IPO打新（灵活基最高90%打新仓位） |
| 18.02–18.12 熊市 (-29.6%) | 宽基 / 自基准 | 60.9% / 56.2% | 58.2% / 44.9% | 53.7% / 50.2% | 56.9% / 48.0% | 选股与择时统计显著性双弱（5%显著<10%） |
| 19.01–20.04 震荡牛 (+30.0%) | 宽基 / 自基准 | 93.4% / 91.2% | 20.8% / 29.4% | 90.0% / 85.3% | 28.8% / 32.6% | 选股极强（>90%为正），高频震荡下>70%负择时 |
| **全区间 14.03–20.04** | **宽基 / 自基准** | **96.0% / 89.9%** | **24.0% / 35.3%** | **84.5% / 77.2%** | **51.7% / 43.6%** | **长期普遍具正向选股；仅灵活配置具择时优势** |

## 3. 残差 Bootstrap 分离“实力 vs 运气”（CSMAR 350 只主动股基，2010–2020.04 日频）
1. **伪无能力序列构造（Zero-Alpha Null）**：先对基金 $i$ 拟合多因子回归得 $\hat{\alpha}_i, \hat{\beta}_i$ 及残差 $\{e_{i,t}\}$；有放回重采样残差得 $\{\hat{e}_{i,t}\}$，令伪超额收益为 $\hat{r}_{i,t} - r_f = \hat{\beta}_i' F_t + \hat{e}_{i,t}$（强设真实 $\alpha=0$），再回归得伪 $\hat{\alpha}_{i,k}$，重复 $K=1,000$ 次构建双侧拒绝域，并同时比较抗异方差统计量 $t(\alpha)$。
2. **四基准模型拟合对比（图表 32）**：
   - **FF5 模型拟合最优**：调整 $R^2$ 中位数 `0.93`（约 `85%` 基金 `>0.80`），年化 $\alpha$ 中位数 **`2.2%`**（65%+ 为正；10%–90% 分位 `-4.7%` 至 `+12.4%`）；对比 Jensen（$\alpha$ 中位 `3.7%`, $R^2=0.77$）、Carhart4（`2.8%`, `0.92`）、T-M（`3.0%`, `0.78`）。基金收益及回归残差普遍非正态（40% 负偏/60% 正偏，45% 尖峰/55% 低峰）。
3. **单基金与分组检验结果（图表 35–46）**：
   - **单基金 FF5 Bootstrap（图表 45）**：`211/350 (60%)` 落入右侧拒绝域（正向实力；$t(\alpha)$ `61%`），`115/350 (33%)` 落入左侧拒绝域（负向选股；$t(\alpha)$ `33%`），仅 `24/350 (7%)` 落入接受域（纯运气；$t(\alpha)$ `6%`）。Jensen / Carhart4 / T-M 右侧占比 `66%–67%`、接受域 `5%–8%`。
   - **四维分组规律**：① **Alpha 十组**：高 $\alpha$ 组原始 CDF 与 Bootstrap CDF 偏离越远，头部 Top10%（35 只）实力因素全部大于运气；② **发行规模五组**：中小规模基金选股实力更强（大基金受调仓冲击成本拖累）；③ **存续期五组**：较短存续期基金选股实力比例更高（印证 Carhart 基金长期业绩收敛律）；④ **风格八组**：成长型与增值型选股实力最强，平衡型最弱。

## 4. 关键审计捕获（必看风控项）
1. **“显著为正占比”分母陷阱（图表 11–22 & 47–52）**：多个单元格出现 `显著为正占比 > 为正占比`（如全区间图 21 平衡混合择时为正 `8.70%`，显著为正竟达 `50.00%`；灵活配置为正 `51.72%`，显著为正 `66.67%`；图 17 灵活配置 `39.04%` vs `48.09%`），确凿证明表格中显著列实为**条件占比** $P(\text{sig}\mid\hat{\beta}>0)$ 而非全池占比！正文却将其直接按全样本比例叙述（如“50%左右显著为正”），显著夸大择时与选股显著率。
2. **极其异常的 `t(alpha)` 量级 Bug（图表 32）**：FF5 中位 `t(alpha)=8`、90% 分位 `41`、最大值 **`98`**（Carhart4 最大 **`113`**）！10 年期日频基金即使年化信息比高达 `2.0`，真实 OLS $t(\alpha) \approx \text{IR}\sqrt{10} \approx 6.3$；结合第 20 页定义“alpha 除以残差标准差”推断，脚本极可能未对年化 $\alpha$ 与日频残差标准误做统一量纲换算（放大约 10–15 倍），导致图 32 的 `t(alpha)` 与 `p值`（疑似残差正态性检验 p 值）不可直接采信。
3. **跨截面相关性与幸存者偏差**：单基金独立重采样残差未采用 Fama & French (2010) 的**跨截面同步日期重采样（Joint Time-Index Bootstrap）**，忽略了医药/消费行业基金的强截面残差协同（见图表 46 Top10% 大量集中于 2015–2018 成立的医药/消费/科技主题基金！），人为收窄零假设分布并大幅低估“运气占比”（`7%` 远低于 Fama-French 美股实证）。
4. **多处正文与表格印刷错误**：第 8 页 C-L 牛熊 Beta 符号写反；第 9 页图 8 Jensen 公式误印 `rp = rf = ...`、H-M 误印 `max(rf - rm, 0)`；第 10 页正文写全区间至 `2020.02.28`（与附录 1 一致）而图 19–22 写 `2020.04.30`；第 15 页图 24 末列表头复制粘贴错误；第 18 页图 29 FF5 与 Carhart4 公式漏印截距项 $\alpha_i$。

## 5. 跨资产与策略迁移评估
- **A 股 FOF 选基（`direct`，须修偏）**：可复用 FF5 残差剥离 + `t(alpha)` 评估框架，但工程落地必须改为 **Fama-French (2010) 跨截面日期联合块状 Bootstrap（Block Bootstrap on dates $t$）** 以保留截面相关性与时序自相关，并强制对齐 `t(alpha)` 标度、补入已清盘基金去幸存者偏差。
- **CTA / 宏观管理人筛选（`adapt_needed`）**：将 FF5 替换为 CTA 基准因子（趋势/展期/波动率/商品市场），同样可用 Joint Block Bootstrap 与 T-M 二次凸性检验区分私募 CTA 真实 Alpha 与趋势 Beta 运气。
- **国债期货与期权（`not_applicable`）**：针对权益主动管理人归因。
