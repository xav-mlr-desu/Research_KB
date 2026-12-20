---
schema_version: '2.0'
doc_id: pdf_ctsec_spark09_hf_idio_skew
title: 博彩偏好还是风险补偿？高频特质偏度因子全解析——“星火”多因子专题报告（九）
source_type: broker_pdf
institution: 财通证券
institution_type: sellside_broker
source_channel: Quant-Report
series: “星火”多因子专题报告（九）
authors:
- 陶勤英
- 张宇
report_date: '2019-12-10'
year: '2019'
publish_date: '2019-12-10'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- futures_commodity
- futures_index
- fx_crypto
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: direct
  options: direct
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- index_enhancement
economic_l1:
- volatility_higher_moments
- behavioral_crowding
economic_l2:
- skewness_kurtosis_jump
- disposition_cgo_salience
input_freq: intraday_multi_min
holding_horizon: medium_swing
data_tiers:
- price_intraday_1m
- price_daily_ohlcv
- fundamental_pit
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/QuantNi/Quant-Report
digest_rel_path: digests/2019/财通证券/2019-12-10_pdf_ctsec_spark09_hf_idio_skew_lottery_jump_crash.md
abstract: 针对 2019 年低估值/低波动/低换手因子多头集体回撤背景，基于日内 5 分钟高频数据与 FF3 回归残差对数化构造高频特质偏度因子 IdioSkew（过去 21 日均值）。在 2013.05–2019.11 Wind 全 A 月频回测中，市值正交后 RankIC 均值达 -9.50%（t=-11.68），多空月均 2.19%（胜率 82.05%），多头 2019 年至 11 月仍获 +4.90% 超额且基本面质地优良；剥离 Beta/BP/Size/Turnover21/Vol21/Ret21 后 RankIC 仍达 -4.40%（t=-7.65，多空月均 0.96%）。进一步将偏度正交拆解为“暴涨因子 Jump”（博彩偏好）与“暴跌因子 Crash”（风险补偿），实证确认 Jump 选股能力显著强于 Crash（正交后 RankIC -4.40% vs -2.30%，多空月均 1.20% vs 0.38%），且在无分析师覆盖、非股指期货成分股、非融券标的及高 Amihud 非流动性样本中溢价更强。
---

# 博彩偏好还是风险补偿？高频特质偏度因子全解析——“星火”多因子专题报告（九）

## 1. 元数据与来源说明

- **报告标题**：博彩偏好还是风险补偿？高频特质偏度因子全解析——“星火”多因子专题报告（九）
- **作者**：陶勤英（S0160517100002）、张宇（S0160519120001）
- **发布机构**：财通证券研究所
- **发布日期**：`2019-12-10`
- **原始来源与核验路径**：
  - 仓库来源：`https://github.com/QuantNi/Quant-Report`
  - 本地 PDF：`/home/xav/project/Research_KB/raw_sources/github/track_b/Quant-Report/09-博彩偏好还是风险补偿？高频特质偏度因子全解析.pdf`（共 18 页）
  - 核验方式：`pdftotext -layout` 全文提取 + p.9–11、p.14–16 图像核验（核心公式、图 6–7、表 4–9）
- **核心参考文献**：Gu, Kang & Xu (2018, *JBF*)；王少峰 (2017)

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 高频特质偏度因子定义（p.9）

为更快捕捉市场情绪同时避免微观结构噪音，选用**日内 5 分钟**收益率数据：
1. 每日对个股日内 5 分钟收益率对 Fama-French 三因子日内收益做时间序列回归：
   $$r_{i,t} = \alpha_i + \beta_{\text{mkt}} \text{MKT}_t + \beta_{\text{smb}} \text{SMB}_t + \beta_{\text{hml}} \text{HML}_t + \varepsilon_{i,t}$$
2. 对高度有偏的特质残差取对数：
   $$w_{i,t} = \ln(1 + \varepsilon_{i,t})$$
3. 计算日内特质偏度（$N(t)$ 为日内有效交易 5 分钟 bar 个数）：
   $$\text{ISKEW}_{i,t} = \frac{1}{N(t)} \times \frac{\sum w_{i,t}^3}{\left(\frac{\sum w_{i,t}^2}{N(t)}\right)^{3/2}}$$
   *注：原文此处直接用未去均值的 $w_{i,t}$ 替代中心矩（因回归含截距项，$\bar{\varepsilon} \approx 0$）。*
4. 取过去 21 个交易日均值平滑（原式求和下界印为 $t-21$ 至 $t$，正文说明为过去 21 天）：
   $$\text{IdioSkew}_i = \frac{1}{21} \sum_{\tau=t-21}^{t} \text{ISKEW}_{i,\tau}$$

### 2.2 暴涨因子（Jump）与暴跌因子（Crash）拆解（p.13–14）

1. 对当日对数残差 $w_{i,t}$ 做日内 Z-Score 标准化：
   $$\text{Level}_{i,t} = \frac{w_{i,t} - \mu_{i,t}}{\sigma_{i,t}}$$
2. 取日内极值代理暴涨/暴跌效应，并做 21 日平滑：
   $$\text{DJump\_Level}_{i,t} = \max(\text{Level}_{i,t}), \qquad \text{DCrash\_Level}_{i,t} = \min(\text{Level}_{i,t})$$
   $$\text{Jump\_Level}_{i,t} = \frac{1}{21}\sum \text{DJump\_Level}_{i,\tau}, \qquad \text{Crash\_Level}_{i,t} = \frac{1}{21}\sum \text{DCrash\_Level}_{i,\tau}$$
3. 截面相互回归正交剥离对方影响（原 PDF 两处系数均印为 $\beta_0$，实际为截距+斜率项）：
   $$\text{Jump\_Level}_{i,t} = \beta_0 + \beta_1 \text{Crash\_Level}_{i,t} + \varepsilon_{i,t}$$
   $$\text{Crash\_Level}_{i,t} = \gamma_0 + \gamma_1 \text{Jump\_Level}_{i,t} + \epsilon_{i,t}$$
4. 定义 `Jump` 因子为 $\varepsilon_{i,t}$，`Crash` 因子为 $(-1) \times \epsilon_{i,t}$（使 `Crash` 越大代表左侧暴跌尾部越深）。

### 2.3 核验实证结果（2013.05.31–2019.11.29，Wind 全 A，月频十分组，D0 为多头、D9 为空头）

**1）高频特质偏度 & Jump/Crash 因子绩效汇总（图 6、图 10、表 6–7，p.10, 12, 14–15）**

| 因子 | 口径 | IC 均值 (t) | RankIC 均值 (t) | RankIC 月胜率 | 多头月均超额 (t) | 空头月均超额 (t) | 多空月收益差 (t) | 多空月胜率 |
|---|---|---|---|---:|---|---|---|---:|
| `IdioSkew` | 仅市值正交 | -7.40% (-9.21) | **-9.50% (-11.68)** | 10% | **0.66% (4.28)** | -1.71% (-8.99) | **2.19% (7.78)** | **82.05%** |
| `IdioSkew` | 全风格正交\* | -3.40% (-6.085) | **-4.40% (-7.65)** | 23% | 0.34% (2.78) | -0.67% (-4.53) | **0.96% (4.46)** | 72% |
| `Jump`（暴涨） | 仅市值正交 | -6.20% (-6.95) | **-8.70% (-8.86)** | 12% | **0.54% (2.707)** | -1.48% (-6.906) | **2.00% (5.871)** | 75.64% |
| `Jump`（暴涨） | 全风格正交\* | -3.60% (-6.42) | **-4.40% (-7.85)** | 21% | **0.45% (3.59)** | -0.78% (-4.87) | **1.20% (5.16)** | **78%** |
| `Crash`（暴跌） | 仅市值正交 | -3.30% (-4.03) | -4.10% (-4.53) | 28% | 0.39% (2.305) | -0.88% (-3.689) | 1.18% (3.217) | 74.36% |
| `Crash`（暴跌） | 全风格正交\* | -1.60% (-3.24) | -2.30% (-4.33) | 28% | -0.05% (-0.43) | -0.47% (-3.82) | 0.38% (1.96) | 65% |

\*注：全风格正交回归剔除 `Beta`、`BP`、`Size`、`Turnover21`、`Vol21`、`Ret21`。

- **十分组年化超额（图 7，p.10）**：D0（多头）**+6.00%**，D1 +4.64%，D2 +5.28%，D3 +2.32%，D4 +2.21%，D5 -0.14%，D6 -3.53%，D7 -7.75%，D8 -13.20%，D9（空头）**-22.84%**。
- **2019 年多头抗回撤验证（表 4，p.11）**：2014–2019 各年 D0 多头超额分别为 `-5.47%`、`+24.91%`、`+9.95%`、`+1.41%`、`+6.50%`、**`+4.90%`（2019.01–11）**，优于同期传统低波 `IVFF3_1M`（-0.52%）、`BP`（-2.06%）、`Turnover_1M`（+0.92%）（见表 3，p.6）。
- **Jump & Crash 对 IdioSkew 的解释度（表 5，p.14）**：联合回归中 `Jump` 系数 **0.89**（`t=747.49`，原表误印 `747..49`），`Crash` 系数 **-0.87**（`t=-469.96`），联合 **$R^2 = 0.77$**（单回归 `Jump` 0.53 vs `Crash` 0.16）。

**2）套利限制与信息不对称子样本分组（表 8–9，p.16）**

| 分组维度 | RankIC 均值 | RankIC t 值 | 多空年化收益 | 年化波动 | 年化 IR | 最大回撤 | 月度胜率 |
|---|---:|---:|---:|---:|---:|---:|---:|
| AmihudIlliqHigh（高冲击成本） | -8.4% | -11.3 | **35.70%** | 9.10% | **3.92** | 2.33% | 84.61% |
| AmihudIlliqLow | -10.1% | -9.2 | 24.26% | 11.09% | 2.19 | 7.80% | 75.60% |
| NoAnalystCoverage（无研报覆盖） | **-12.0%** | -13.4 | **44.40%** | 10.90% | **4.06** | 4.00% | 88.50% |
| AnalystCoverage | -8.7% | -10.7 | 28.90% | 10.20% | 2.83 | 613.00%\* | 82.10% |
| NotFutures（非股指期货成分） | -10.3% | 13.1\* | **38.10%** | 9.40% | **4.04** | 6.30% | 88.50% |
| Futures | -7.9% | -7.5 | 18.90% | 11.50% | 1.64 | 10.60% | 66.70% |
| NotShortSelling（非融券标的） | -10.0% | -12.9 | **38.00%** | 8.00% | **4.32** | 4.90% | 89.70% |
| ShortSelling | -8.2% | -7.6 | 18.00% | 12.00% | 1.47 | 15.80% | 70.50% |

\*注：原 PDF 两处明显印刷笔误——表 8 `NotFutures` RankIC t 值漏印负号（印作 `13.1`，均值 `-10.3%`、胜率 `5%`）；表 9 `AnalystCoverage` 最大回撤印作 `613.00%`（疑为 `6.13%` 小数点错位）。

**3）附：2019 年度多因子回顾要点（表 1–3，图 3，p.3–7）**
财通 20 因子复合（24M 滚动 RankICIR 加权）中证 500 增强对冲组合 2010–2019.11 年化超额 18.43%、IR 3.39、MDD 13.64%，但 2017 年 `-12.34%`、2019 年仅 `+1.61%`；原因在于 `Turnover_1M`、`BP`、`IVFF3_1M` 虽然 RankIC 仍显著，但其**多头端**大幅跑输（空头持续暴跌撑住 RankIC），提示监控体系必须拆分多头与空头超额归因。

---

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：`native`。只需要 5 分钟线 OHLCV 与日内市场/风格因子收益即可高效复现，无需逐笔委托。**核心 Alpha 洞察**：正交化后 `Jump`（日内极值暴涨）比对称的 `IdioSkew` 甚至更纯净（多头月均超额 `0.45%` vs `0.34%`，IR 更高且直接规避“彩票型高估”股票），且其收益在**无分析师覆盖、高非流动性、非融券、非股指期货成分股**中最强——适合作为中证 500/1000/国证 2000 指数增强核心量价因子，但需防范小票流动性冲击与拥挤度衰减。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - **可直接用于分钟/日频 CTA**：利用 5 分钟期货 bar 收益率直接计算**品种日内偏度（`Skew`）与标准化日内暴涨极值（`Jump = max(zscore(r_5m))`）**（或剥离文华/板块指数收益后计算特质偏度），非常适合做**商品截面多空因子**（如做空日内频繁出现极端急拉散户博弈的品种，做多分布平稳/温和负偏品种）。同时 `Jump` 在无机构定价、散户博弈剧烈的农副/黑色/小化工品种中往往更具博彩溢价。
  - **可用 500ms 五档快照近似替代 L3**：不需要，5 分钟聚合 bar 完全够用且抗微观噪音更佳。
  - **依赖逐笔委托无法直接复现**：无。
  - **期权（`options`）**：`direct`——高频偏度直接映射期权隐含偏度（Skew / Risk Reversal）及日内 Gamma 跳空风险，做空正偏高溢价“彩票股/品种”本质类似卖出虚值看涨期权（Short OTM Call）。
- **高频做市/执行（`hft_maker`）**：`DJump_Level = max((w_{i,t} - \mu)/\sigma)` 与 `DCrash_Level = min((w_{i,t} - \mu)/\sigma)` 是天然的日内尾跳异常度状态变量。做市系统可在滚动窗口监测 5 分钟（或 10 秒）标准化残差极值：若正/负向跳跃频发且绝对值持续突破 3σ，说明知情订单或散户情绪驱动单边失衡，应触发动态扩大报价价差、收紧单边库存上限及暂缓逆势挂单。
- **可直接落地的候选因子/信号表达式清单**：
  1. `HF_IDIOSKEW_5M`: $-\frac{1}{21}\sum_{d=t-20}^{t} \text{skew}(\ln(1 + \varepsilon_{i,d,\text{5m}}))$（$\varepsilon$ 为 5 分钟对 FF3 残差；A 股市值正交 RankIC=-9.50%）
  2. `HF_IDIOSKEW_ORTHO`: $-\text{resid}(\text{IdioSkew}_i \sim 1 + \text{Beta} + \text{BP} + \text{Size} + \text{Turnover21} + \text{Vol21} + \text{Ret21})$（RankIC=-4.40%）
  3. `HF_JUMP_LOTTERY`: $-\text{resid}(\overline{\max(\text{zscore}(\ln(1+\varepsilon_{5m})))}_{21d} \sim 1 + \text{Crash\_Level})$（剥离暴跌后的纯净博彩偏好因子，正交后 RankIC=-4.40%、多空月均 1.20%）
  4. `HF_CRASH_COMP`: $\text{resid}(\overline{\min(\text{zscore}(\ln(1+\varepsilon_{5m})))}_{21d} \sim 1 + \text{Jump\_Level})$（符号经原报告取反后对应风险补偿负向检验）
