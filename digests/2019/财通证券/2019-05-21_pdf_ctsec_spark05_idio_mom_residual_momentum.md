---
schema_version: '2.0'
doc_id: pdf_ctsec_spark05_idio_mom
title: 源于动量，超越动量：特质动量因子全解析——“星火”多因子专题报告（五）
source_type: broker_pdf
institution: 财通证券
institution_type: sellside_broker
source_channel: Quant-Report
series: “星火”多因子专题报告（五）
authors:
- 陶勤英
- 张宇
report_date: '2019-05-21'
year: '2019'
publish_date: '2019-05-21'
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
  convertible_bond: adapt_needed
  options: unassessed
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- index_enhancement
economic_l1:
- momentum_trend
economic_l2:
- cs_momentum
- ts_momentum
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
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
digest_rel_path: digests/2019/财通证券/2019-05-21_pdf_ctsec_spark05_idio_mom_residual_momentum.md
abstract: 系统梳理财通金工多因子研究框架（数据预处理/8大检验法/Overlapping/情景分析）并全景解析 A 股特质动量因子（IMOM）。对比直接回归法（Chang 2018）与三步法（Gutierrez 2007 / Blitz 2011，无截距项），发现三步法因相邻期共用 11 期特质收益具有更高因子自稳定系数（覆盖率均值 95%）。2005.01–2019.04 全 A 实证中，原始 IMOM/MOM 均不显著（受 BP 负相关及市值/换手/波动强正相关拖累）；对 BP/Size/Turnover21/Vol21 横截面正交后，IMOM 的 RankIC 达 3.15%（t=4.98）、多空年化 12.8%、IR 1.42、最大回撤 16.3%，显著优于传统 12-1 动量 MOM（多空年化 11.35%、IR 1.01、最大回撤 37.2%）。Fama-Macbeth 月度溢价 0.19%（t=3.104 vs MOM 0.933），Spanning Test alpha 0.53%（t=4.285），沪深 300 内 RankIC 达 3.98%（t=3.88）；回撤更小主因多空组合 Beta 差值绝对值显著低于传统动量，缓解熊转牛“动量崩溃”。
---

# 源于动量，超越动量：特质动量因子全解析——“星火”多因子专题报告（五）

## 1. 元数据与来源说明

- **报告标题**：源于动量，超越动量：特质动量因子全解析——“星火”多因子专题报告（五）
- **作者**：陶勤英（S0160517100002）、张宇（研究助理）
- **发布机构**：财通证券研究所
- **发布日期**：`2019-05-21`
- **原始来源与核验路径**：
  - 仓库来源：`https://github.com/QuantNi/Quant-Report`
  - 本地 PDF：`/home/xav/project/Research_KB/raw_sources/github/track_b/Quant-Report/05-源于动量，超越动量，特质动量因子全解析.pdf`（共 32 页）
  - 核验方式：`pdftotext -layout` 全文提取 + p.18–19、p.25–26 图像核验（全部回归公式与情景分析表 4）
- **核心参考文献**：Gutierrez & Pirinsky (2007)、Blitz, Huij & Martens (2011)、Blitz et al. (2018)、Chang et al. (2018)、Daniel & Moskowitz (2016)、Jegadeesh & Titman (1993)

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 特质动量的两种构造公式（p.18–19）

**1）直接回归法（Chang 2018）**
在月末 $t$，取过去 36 个月（$t-35$ 至 $t$）个股月度收益率对 Fama-French 三因子做时间序列回归：
$$r_{i,t} = \alpha_i + m_i \text{MKT}_t + s_i \text{SMB}_t + h_i \text{HML}_t + \varepsilon_{i,t} \tag{1}$$
取剔除最近 1 个月后的特质收益窗口（正文表述 $t-12$ 至 $t-1$ 共 12 个月；原式印刷下标为 $t-11$ 至 $t-1$），计算均值/标准差：
$$\text{IMOM}_{i,t}^{\text{direct}} = \frac{\frac{1}{12}\sum_{\tau=t-11}^{t-1} \varepsilon_{i,\tau}}{\sqrt{\frac{\sum_{\tau=t-11}^{t-1}(\varepsilon_{i,\tau} - \bar{\varepsilon}_i)^2}{11}}} \tag{2}$$

**2）三步法（Gutierrez 2007 / Blitz 2011, 2018，财通最终采用不加截距项版本）**
- 第一步：用 $t-36$ 至 $t-1$（共 36 个月）月度收益率对 FF3 因子回归得暴露系数 $\hat{m}_i, \hat{s}_i, \hat{h}_i$：
  $$r_{i,\tau} = \alpha_i + m_i \text{MKT}_\tau + s_i \text{SMB}_\tau + h_i \text{HML}_\tau + \varepsilon_{i,\tau} \tag{3}$$
- 第二步：计算当期特质收益（比较加截距项 vs 不加截距项）：
  $$e_{i,t} = r_{i,t} - \hat{\alpha}_i - \hat{m}_i \text{MKT}_t - \hat{s}_i \text{SMB}_t - \hat{h}_i \text{HML}_t \tag{4.1}$$
  $$\epsilon_{i,t} = r_{i,t} - \hat{m}_i \text{MKT}_t - \hat{s}_i \text{SMB}_t - \hat{h}_i \text{HML}_t \tag{4.2}$$
  **舍弃 $\hat{\alpha}_i$ 的理由**：回归窗口中 2/3 数据（$t-36$ 至 $t-13$）不在动量窗口内，$\hat{\alpha}_i$ 反映的是长期异常收益而非中期动量，引入后反而混入长期反转噪声。
- 第三步：计算经波动调整的累计特质收益（原文下标印为 $t-11$ 至 $t-1$，图 14 与正文定义为 12 期 $t-12$ 至 $t-1$）：
  $$\text{IMOM}_{i,t} = \frac{\prod_{\tau=t-11}^{t-1}(1 + \epsilon_{i,\tau}) - 1}{\sqrt{12} \times \sqrt{\frac{\sum_{\tau=t-11}^{t-1}(\epsilon_{i,\tau} - \bar{\epsilon}_i)^2}{11}}} \tag{4.3}$$
- **稳定度对比（图 12）**：三步法相邻两期共用 11 期特质收益，因子自稳定相关系数 $\rho_{kt}$ 明显高于每次重回归残差的直接回归法（全样本平均覆盖率 **95%**）。

**3）传统 12-1 动量基准与风格正交化回归（p.21–22）**
$$\text{MOM}_{i,t} = \prod_{\tau=t-12}^{t-1} (1 + r_{i,\tau}) - 1$$
横截面正交剥离 BP、Size、Turnover21 与 Vol21（相对市场超额收益波动率）：
$$\text{IMOM}_i^{\perp} = \varepsilon_i \quad \text{from} \quad \text{IMOM}_i = \alpha + \beta_1 \text{BP}_i + \beta_2 \text{Size}_i + \beta_3 \text{Turnover21}_i + \beta_4 \text{Vol21}_i + \varepsilon_i$$

**4）数据清洗细节（p.20–21）**：回测区间 `2005.01.31–2019.04.30`、Wind 全 A 样本；剔除上市不足 100 天、调仓日停牌/涨跌停、ST/*ST/PT；回归中单月交易天数少于 10 天则该月不纳入；回望 12 个月内有效数据少于 3 个月则不计算因子值；月度十分组（D9 多头、D0 空头，等权基准）。

### 2.2 核验实证结果

**表 2 & 表 3：原始值 vs 正交化后回测对比（2005.01–2019.04，月频，p.21 & p.23–24）**

| 因子 | IC 均值 (t) | RankIC 均值 (t) | RankIC 胜率 | 多头月均超额 (t) | 空头月均超额 (t) | 多空月收益差 (t) | 多空年化 / 波动 | 年化 IR | 最大回撤 | 月胜率 |
|---|---|---|---:|---|---|---|---:|---:|---:|---:|
| `IMOM` 原始 | -0.67% (-0.75) | -1.92% (-1.97) | 44% | -0.18% (-0.6) | 0.16% (1.11) | -0.43% (-0.88) | 未报告 | 未报告 | 未报告 | 50% |
| `MOM` 原始 | -1.81% (-1.57) | -2.12% (-1.71) | 43% | -0.68% (-2.03) | -0.20% (-0.74) | -0.62% (-0.97) | 未报告 | 未报告 | 未报告 | 46% |
| `IMOM` 正交 | **2.28% (3.91)** | **3.15% (4.98)** | **63%** | **0.30% (2.07)** | -0.61% (-4.88) | **0.87% (3.76)** | **12.8% / 9.05%** | **1.42** | **16.3%** | **64%** |
| `MOM` 正交 | 1.23% (1.73) | 3.28% (4.14) | 62% | -0.16% (-0.51) | -0.95% (-4.96) | 0.72% (2.5) | 11.35% / 11.19% | 1.01 | 37.2% | 56% |

**表 5 & 表 6：Fama-Macbeth 回归与 Spanning Test（p.28）**
- **Fama-Macbeth（控制 BP、Turnover21、Ret21、Size）**：`IMOM` 月度溢价 **0.19%**（**t = 3.104**，$R^2$ 从 9.04% 升至 9.49%）；`MOM` 月度溢价 **0.08%**（t = 0.933，不显著，$R^2$ 升至 10.02%），说明传统动量更多是风格因子而非纯 Alpha。
- **Spanning Test（对 FF3 回归）**：`IMOM` 截距项 **0.53%**（**t = 4.285**，SMB 暴露 -10.66%, t=-4.135）；`MOM` 截距项 **0.49%**（t = 2.633，SMB 暴露 -12.01%, t=-3.120）。

**表 4：六种市场状态下的多空收益与 RankIC（正交后，p.25）**

| 市场状态 | 样本月 | IMOM 多空均值 (IR) | IMOM RankIC (t) | MOM 多空均值 (IR) | MOM RankIC (t) |
|---|---:|---|---|---|---|
| Up（过去 1 年涨） | 94 | 1.16% (1.222) | 3.56% (4.299) | 1.14% (0.894) | 3.75% (3.904) |
| Down（过去 1 年跌） | 78 | 0.61% (0.692) | 2.64% (2.727) | 0.40% (0.274) | 2.72% (2.074) |
| UpMomentum | 59 | 0.62% (0.571) | 2.07% (2.012) | 1.02% (0.721) | 2.99% (2.453) |
| UpReverse（牛转熊） | 35 | **2.08% (2.775)** | **6.07% (4.655)** | 1.34% (1.285) | 5.04% (3.227) |
| DownMomentum（持续熊） | 37 | 1.00% (1.113) | 4.10% (2.844) | 1.27% (1.299) | 6.37% (4.274) |
| DownReverse（熊转牛） | 41 | **0.26% (0.292)** | **1.37% (1.058)** | -0.39% (-0.371) | -0.49% (-0.250) |

- **市值与行业衰减（p.26–27）**：最大市值十分组 D9 的 RankIC 仍达 **3.5%**；**沪深 300 成分股（2005.04–2019.04，5 分组）**内 `IMOM` 的 IC = **3.15%**（t=3.11）、**RankIC = 3.98%（t=3.88）**、多头月均超额 0.32%（t=2.14）、多空月均 0.89%（t=3.84）。29 个中信一级行业中 12 个显著（t>2，均值 4.53%），农林牧渔最高（6.5%），仅银行为负（-1.1%，不显著）。
- **Beta 暴露与动量崩溃机制（图 26，p.29）**：经过 2018 年持续下跌后，2019 年初传统动量多空 Beta 差值跌至约 **-0.3**，而特质动量仅约 **-0.1**，显著减弱了熊转牛反弹期的“高 Beta 空头轧空”回撤。
- **Overlapping 长期持续性（表 7，p.30）**：持有期 `K = 1, 3, 6, 9, 12` 月，`IMOM` 多空月均收益分别为 **0.87% / 0.47% / 0.25% / 0.16% / 0.10%**（夏普 **0.98 / 0.53 / 0.29 / 0.19 / 0.14**），均无中长期反转。

---

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：`native`。是大市值（沪深 300）指增与低波动/高质量组合的稀缺正向动量 Alpha 源，有效弥补传统量价因子在大盘股中失效与传统动量易发生“动量崩溃”的两大痛点。**落地关键**：必须执行 `BP + Size + Turnover21 + Vol21` 横截面正交，且优先使用**无截距项三步法**而非直接回归法。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - **可直接用于分钟/日频 CTA**：将 FF3 三因子替换为期货截面公共风险因子（如市场等权收益 `MKT`、持仓/流动性/波动率因子，或对品种主成分 PCA 回归），构造**商品截面残差动量（Residual Momentum）**！这能有效剔除宏观流动性/美元/商品指数共振 Beta 导致的“反弹踏空/动量崩溃”（例如 2020/2022 商品急反转阶段）。窗口可从月频（36M/12M）等比例缩放至日频（如 250D 估计 β，60D–120D 剔除近 5D 计算残差累计收益除以残差波动）。
  - **可用 500ms 五档快照近似替代 L3**：不适用（中低频特征）。
  - **依赖逐笔委托无法直接复现**：无。
  - **国债期货改造**：需剥离久期/水平因子（PC1），构造曲线中性残差动量以捕捉斜率/蝶式相对价值动量。
- **高频做市/执行（`hft_maker`）**：不直接用于微秒报价，但可将“无截距 Beta 残差化”思想映射至高频跨品种领先滞后（lead-lag）信号——用滚动估计的个股/期货对指数 Beta 实时剥离共同市场变动后，仅用特质残差收益衡量自身短期动能与均值回归偏离，大幅降低市场单边脉冲导致的库存误判。
- **可直接落地的候选因子/信号表达式清单**：
  1. `IMOM_3STEP_NOINT`: $\frac{\prod_{\tau=t-12}^{t-1}(1 + \epsilon_{i,\tau}) - 1}{\sqrt{12}\cdot\text{std}(\epsilon_{i,t-12:t-1})}$，其中 $\epsilon_{i,\tau} = r_{i,\tau} - \hat{\beta}_i^T f_\tau$（$\hat{\beta}_i$ 由滚动 36M 回归估计）
  2. `IMOM_DIRECT_REG`: $\frac{\text{mean}(\varepsilon_{i,t-12:t-1})}{\text{std}(\varepsilon_{i,t-12:t-1})}$（Chang 2018 同步回归版）
  3. `IMOM_ORTHO_RESID`: $\text{resid}(\text{IMOM}_i \sim 1 + \text{BP}_i + \text{Size}_i + \text{Turnover21}_i + \text{Vol21}_i)$（A 股截面必做正交）
  4. `MOM_12_1_ORTHO`: $\text{resid}(\prod_{\tau=t-12}^{t-1}(1 + r_{i,\tau}) - 1 \sim 1 + \text{BP}_i + \text{Size}_i + \text{Turnover21}_i + \text{Vol21}_i)$
