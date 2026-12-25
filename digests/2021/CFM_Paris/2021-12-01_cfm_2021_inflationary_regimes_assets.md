---
schema_version: '2.0'
doc_id: cfm_2021_inflationary_regimes_assets
title: Inflationary Regimes and Asset Class Performance
source_type: academic_paper
institution: CFM_Paris
institution_type: buy_side_quant
source_channel: CFM Discussion Note
series: Discussion Note
authors:
- Capital Fund Management
report_date: '2021-12-01'
year: '2021'
publish_date: '2021-12-01'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- futures_commodity
- rates_bond
- equity
- fx_crypto
applicable_assets:
- multi_asset
- futures_commodity
- futures_index
- futures_treasury
- rates_bond
- equity
- etf_lof
- fx_crypto
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: adapt_needed
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- macro_cycle_clock
- cta_trend_momentum
- allweather_risk_parity
economic_l1:
- macro_cross_asset
- momentum_trend
economic_l2:
- growth_inflation_credit
- ts_momentum
- style_risk_beta
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- rates_macro_indicators
- price_daily_ohlcv
- etf_iopv_pcf_fund_nav
reproducibility: ready_formula
methodology:
- time_series_signal
- statistical_econometric
- event_study
kb_status: tier1_verified
external_report_ids:
- CFM:2021_INFLATIONARY_REGIMES
source_url: https://www.cfm.com/inflationary-regimes-and-asset-class-performance/
digest_rel_path: digests/2021/CFM_Paris/2021-12-01_cfm_2021_inflationary_regimes_assets.md
abstract: 报告针对后疫情时代美联储“暂时性通胀”叙事与长期通胀风险争论，提出两套无需主观事后划分的系统化通胀状态（Regime）识别指标：基于月度美国 Headline CPI（NSA）同比变化的 7 年滚动 Z-score（刻画通胀水平偏离）与同比变化一阶差分的 7 年滚动 Z-score（刻画通胀加速度/冲击），以 ±1.5σ 界定高/稳定/低三类状态，回溯检验 1900 年以来 14 类传统与另类资产基准的表现。结果显示：相比通胀绝对水平，通胀变化率（二阶导/冲击）对利率债（名义 10Y 美债随通胀加速呈近线性下滑）与商品（加速期大幅走强、减速期剧烈回撤）的区分度更为显著；TIPS 在高通胀与加速期发挥保护作用；而 CTA 趋势跟踪与系统化宏观对冲基金在各状态下保持稳健，且在通胀加速度的两个极端（急升与急降）呈现明显的“凸性（Convexity/微笑曲线）”收益特征。报告同时提示，随着通胀压力向全分项扩散及股债相关性再度转正，名义国债的传统避险属性可能被削弱。
---

# Inflationary Regimes and Asset Class Performance

## 1. 元数据与来源说明

- **标题**：Inflationary Regimes and Asset Class Performance
- **机构归属**：`CFM_Paris`（Capital Fund Management S.A.，`buy_side_quant`）
- **作者**：封面与正文未署名个人作者（机构署名 Discussion Note；注：PDF 元数据 `author` 字段记录为 `Gavin Matier`，仅作文件属性备注，不计入印刷作者）
- **版本与日期**：Discussion Note，封面印刷日期 **1st December 2021**（`2021-12-01`，共 14 页；PDF 元数据创建时间 `2021-12-02`）
- **来源链接**：<https://www.cfm.com/inflationary-regimes-and-asset-class-performance/>
- **外部编号**：`CFM:2021_INFLATIONARY_REGIMES`
- **核验方式**：全文 14 页提取文本逐页通读，并用视觉图像核验 Page 1（封面与日期）、Page 6（Figure 4 通胀水平 Z-score 资产收益柱状图）、Page 7（Figure 5 通胀加速度 Z-score 资产收益柱状图）与 Page 12（Exhibit 4 CPI 分项权重及 10 年 Z-score）。严格区分 Exhibit 3B 表格精确值与 Figure 4/5 柱状图视觉近似读数。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 三类通胀状态（Regime）识别方法对比

报告先批判了两种常见主观方法：
1. **事后宏观叙事划定法（Ex-post discretionary）**：依赖事后文献与主观阈值，具有强时间依赖性。
2. **波峰-波谷二元法（Peak-to-trough binary）**：仅将通胀序列划为上升期与下降期，忽视平台期、期中波动与通胀变化速率（Appendix Exhibit 3A/3B 作为对照基准保留）。

为避免主观参数选择，报告提出两套**互补的系统化滚动 Z-score 指标**（以月度美国 Headline CPI, Not Seasonally Adjusted 为基础）：

#### （1）通胀水平偏离指标（Inflation Level Z-score, Sec. "Inflation Z-score", p.5）

设月度未季调 CPI 同比变化率为 $\pi_t^{\mathrm{YoY}} = \mathrm{CPI}_t / \mathrm{CPI}_{t-12} - 1$，取向后滚动 **7 年（84 个月）**窗口均值 $\mu_{t,84}$ 与标准差 $\sigma_{t,84}$：

$$Z_t^{\mathrm{level}} = \frac{\pi_t^{\mathrm{YoY}} - \mu_{t,84}(\pi^{\mathrm{YoY}})}{\sigma_{t,84}(\pi^{\mathrm{YoY}})}$$

#### （2）通胀加速度 / 冲击指标（Inflation Rate-of-Change Z-score, p.5）

对 CPI 同比变化率再取差分（报告原文称为 *"difference of YoY changes in inflation ... i.e. the rate of change in inflation (or second derivative)"*），计算滚动 7 年 Z-score（注：原文未写明差分步长 $\Delta t$ 是月度一阶差分还是年度差分，按惯例通常取月度差分或季度/12M 差分，复现时需明确并做敏感性测试）：

$$\Delta \pi_t^{\mathrm{YoY}} = \pi_t^{\mathrm{YoY}} - \pi_{t-1}^{\mathrm{YoY}}, \qquad Z_t^{\mathrm{RoC}} = \frac{\Delta \pi_t^{\mathrm{YoY}} - \mu_{t,84}(\Delta \pi^{\mathrm{YoY}})}{\sigma_{t,84}(\Delta \pi^{\mathrm{YoY}})}$$

#### （3）三状态离散映射（Threshold = ±1.5σ, p.5）

$$\mathrm{Regime}_t = \begin{cases} +1.5 \text{（高通胀 / 加速冲击期）}, & Z_t > +1.5 \\ 0 \text{（稳定期）}, & -1.5 \le Z_t \le +1.5 \\ -1.5 \text{（低通胀 / 减速期）}, & Z_t < -1.5 \end{cases}$$

### 2.2 CPI 分项广度扩散指标（Appendix Exhibit 4, p.12）

在结论与附录中，报告将同样的 Z-score 框架应用于 Headline CPI 各细分子项（Food、Energy、Gasoline、New/Used vehicles、Apparel、Shelter、Transportation/Medical services 等），但窗口改为 **10 年滚动窗口**，同时叠加各分项相对权重（Relative Importance, %），用于检验通胀压力是局部暂时性还是全面扩散。数据截至 2021 年 11 月（含 2021 年 10 月 CPI 读数），几乎所有分项均显著高于长期均值且仍在扩大偏离。

### 2.3 合成 10Y TIPS 总回报序列口径（p.9 脚注 6）

由于美国 TIPS 于 1990 年代末才上市交易，报告采用美联储回溯估算（backcasted）的盈亏平衡通胀率（breakeven rate），构造 1971-10 起的合成 10Y TIPS 收益率：

$$y_t^{\mathrm{TIPS}} = y_t^{\mathrm{Nominal}} - \mathrm{Breakeven}_t$$

再按 Swinkels et al. 的方法将收益率序列转换为总回报指数（Total Return）。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 资产代理池与样本起始日期（p.9 附录表格）

| 资产类别 | 代理代码 | 描述 | 起始观测 |
|---|---|---|---|
| S&P 500 | `_SPXTRD` | S&P 500 总回报指数（GFD 扩展） | 1900-02 |
| US 10Y Nominal TR | `TRUSG10M` | GFD 美国 10 年期国债总回报指数 | 1900-02 |
| Commodities (EW) | `_TRCCID` | TR Core Commodity 等权指数 | 1914-09 |
| DM / EM / AW Equities | `TRWLDM` / `TRGFDEM` / `TRWLDAM` | GFD 发达 / 新兴 / 全球股票总回报 | 1926-01 |
| Bloomberg Commodity | `BCOM Index` | 彭博商品指数 | 1960-02 |
| US Dollar | `XRNUSAM` | 美元名义有效汇率 | 1964-02 |
| US 10Y TIPS TR | `CFM` 合成 | 回溯 breakeven 合成 10Y TIPS TR | 1971-10 |
| US REITs | `USWILLREITIND` | Wilshire 美国 REIT 总市场指数 | 1978-01 |
| CTA (BarclayHedge) | `BARCCTA Index` | BarclayHedge CTA 趋势跟踪指数 | 1980-01 |
| Hedge Funds (Total / Macro / Sys.) | `HFRIFWI` / `HFRIMI` / `HFRIMTI` | HFRI 综合 / 宏观 / 系统化宏观多样化 | 1990-01 |

**Z-score 样本事件数（p.5 脚注 4 精确值）**：
- `Inflation Level Z-score`：`<-1.5` **109** 个月，`0` **1,041** 个月，`>1.5` **192** 个月（合计 1,342 个月）。
- `Rate-of-Change Z-score`：`<-1.5` **83** 个月，`0` **1,029** 个月，`>1.5` **89** 个月（合计 1,201 个月）。

### 3.2 核心实证结果对比

#### A. 波峰-波谷二元划定汇总（Appendix Exhibit 3B, p.11，**原文表格精确值**，年化收益率 %）

| 资产类别 | 上升期均值 (All obs.) | 下降期均值 (All obs.) | 最剧烈 Top 3 上升期 | 最剧烈 Top 3 下降期 |
|---|---:|---:|---:|---:|
| Bloomberg Commodity | 15.0% | -7.5% | 42.2% | -16.2% |
| Commodities (EW) | 14.6% | -6.9% | 16.1% | -14.6% |
| CTA (BarclayHedge) | 9.5% | 7.0% | 11.6% | 10.6% |
| Hedge Funds (HFRI) | 10.1% | 5.2% | 11.6% | 7.1% |
| Hedge Funds (Macro) | 8.4% | 6.8% | 9.5% | 9.6% |
| Hedge Funds (Macro Sys.) | 10.3% | 6.5% | 7.5% | 7.4% |
| US 10Y TIPS TR | 7.6% | 6.0% | 10.0% | 6.9% |
| US 10Y Nominal TR | 3.2% | 7.4% | 4.1% | 3.7% |
| DM Equities | 11.8% | 9.2% | 13.6% | 4.4% |
| S&P 500 | 11.1% | 10.9% | 13.5% | -2.7% |
| EM Equities | 17.0% | 5.1% | 19.1% | -3.6% |
| AW Equities | 12.0% | 8.9% | 14.0% | 4.0% |
| US Dollar | -2.3% | 1.4% | -2.5% | 4.8% |
| US REITs | 12.1% | 11.7% | 27.1% | 1.9% |

*(注：Exhibit 3B 中 2020-06 → 2021-10 段 ΔCPI=+5.6%，BCOM +41.0%、EW 商品 +25.9%、CTA +6.5%、US 10Y Nominal -4.6%、S&P 500 +36.0%、TIPS +6.2%。)*

#### B. 滚动 7 年 Z-score 状态下各资产年化收益率（Page 6 Fig. 4 与 Page 7 Fig. 5，**视觉柱状图近似读数，仅供量级参考，非原文表格精确值**）

| 资产类别 | Level `<-1.5` | Level `0` | Level `>1.5` | RoC `<-1.5` | RoC `0` | RoC `>1.5` |
|---|---:|---:|---:|---:|---:|---:|
| CTA (BarclayHedge) | ~+7.5% | ~+6% | **~+24.5%** | **~+23%** | ~+6% | **~+25%** |
| Hedge Funds (Macro Sys.) | ~+10% | ~+8% | ~+9.5% | **~+12%** | ~+7% | **~+19%** |
| Hedge Funds (Macro) | ~+3% | ~+8.5% | ~+6.5% | ~+7.5% | ~+9% | ~+12.5% |
| Hedge Funds (All) | ~+7.5% | ~+10% | ~+2% | ~-4% | ~+10.5% | ~+15% |
| Commodities (EW) | ~-3.5% | ~+1.5% | ~+7% | **~-13%** | ~0% | **~+50%** |
| Bloomberg Commodity | ~-1.5% | ~+2.5% | ~+8% | **~-28%** | ~+3.5% | **~+41.5%** |
| US 10Y TIPS TR | ~+5.5% | ~+5% | **~+14.5%** | ~+11% | ~+6.5% | ~+11% |
| US 10Y Nominal TR | ~+5% | ~+4.5% | ~+3% | **~+10.5%** | ~+5% | **~0%** |
| S&P 500 | ~+4% | ~+13% | ~-3% | ~+5% | ~+10% | ~+5% |
| EM Equities | ~+4% | ~+11% | ~+1.5% | ~+3.5% | ~+10% | ~+13.5% |
| US Dollar | ~-2.5% | ~+0% | ~+0% | ~+1.5% | ~-0.5% | ~-4% |

*(观察要点：Fig 4 中 CTA `>1.5` 柱条的误差棒极宽，约 16%–32%；Fig 5 中 CTA 与系统化宏观呈显著双翼“微笑/凸性”，而名义 10Y 美债从减速期 ~+10.5% 近线性跌至加速期 ~0%，EW 商品跨度高达约 63 个百分点。)*

### 3.3 股债相关性与消费减速线索

- **股债相关性翻转（p.3–4, Fig. 2）**：引用 CFM 2020 年前作，指出美国股（mini-S&P）债（10Y Note）价格相关性在 1990 年代末前长期为正，之后因市场信任美联储抗通胀信誉而转负；截至 2021 年末已再度回升至正值区间（接近 GFC 水平），暗示通胀预期升温可能破坏名义债券的危机避险地位。
- **消费者支出放缓（p.8 & p.13 Exhibit 5）**：Facteus 高频消费指数显示 2021 年 7–11 月多数行业同比增速放缓，但折扣零售商（Discount Retailers）逆势走强。

### 3.4 审计警示与原文瑕疵

1. **原文笔误与口径缺失**：(a) p.5 正文写 *"greater than 1.5/smaller than 1.5"*，漏掉负号 `-1.5`（脚注 4 与图注正确）；(b) p.5 未显式写出 `rate of change` 的精确差分阶数/滞后步长 $\Delta t$；(c) Exhibit 4（p.12）改用 **10 年**滚动窗口，与正文 **7 年**窗口不一致。
2. **样本区间未对齐（严重可比性警示）**：p.9 表显示股票/名义国债起始于 1900 年、商品 1914/1960 年、TIPS 1971 年、CTA 1980 年、HFRI 1990 年。**因此 Fig. 4 与 Fig. 5 中不同资产条柱覆盖的历史通胀样本完全不同**，例如 CTA 的 `>1.5` 区间样本数远少于 192 个月（极大拉宽误差棒，且不含 1970 年代石油危机）。
3. **发布时滞与非可交易性（Look-ahead bias）**：CPI 月度数据通常在次月中旬才发布，而报告统计的是**同期（contemporaneous）**收益率，故 Fig. 4/5 属于**状态条件归因**而非可直接落地的无前瞻择时回测。
4. **图表读数精度边界**：报告未对 Figure 4 / Figure 5 给出配套数值表，上文第二张表格全部为高分辨率图像人工近似读数，仅可用于方向与相对量级比较。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Futures（商品 / 股指 / 国债期货）** | `direct` | 仅需月度宏观通胀序列（国内 CPI / PPI 同比）与各品种日频/月频连续合约收益；公式完全透明。实盘时需严格按**公布日期（PIT）**对齐并滞后处理，避免前瞻偏差。 | **高价值状态标签与风控器**：(1) 将 `Z^{level}` 与 `Z^{RoC}`（建议同时监控 PPI，因国内工业品/商品期货对 PPI 敏感度高于 CPI）纳入 CTA 与宏观配置看板；(2) 验证国内商品板块（能化/黑色/有色）在通胀加速冲击期的多头弹性及减速期的急跌风险，配合国债期货（T/TL）在加速期防空、减速期增配；(3) 记住本文核心实证是**趋势跟踪 CTA 在双向通胀冲击下的凸性保护**，不可机械用滞后的 CPI Z-score 替代价格趋势信号。 |
| **Ashare_LFT（A 股低频 / 多因子 / ETF）** | `adapt_needed` | 仅需宏观 CPI/PPI 月度公布值与股债/行业 ETF 收益，无高频数据障碍。 | 可迁移为**大类配置与股债相关性监控指标**：(1) 在权益-债券（300ETF/国债ETF）风险平价模型中跟踪滚动股债相关性是否因通胀预期抬升由负转正；(2) 结合中国 PPI-CPI 剪刀差与 7Y 滚动 Z-score，辅助周期/资源股与利率敏感型成长股的风格暴露调节；(3) 注意 A 股通胀定价受信用周期与内需政策主导，须在本地样本独立 OOS 检验，切忌照搬美国 1970s 结论。 |
| **hft_maker（高频做市）** | `not_applicable` | 宏观月频状态与微秒/毫秒级盘口做市无直接信号映射。 | 不适用。仅可在宏观 CPI 公布日（参考 GPIF 2025 宏观新闻研究）控制发布前后窗口的盘口挂单暴露与波动率参数。 |
