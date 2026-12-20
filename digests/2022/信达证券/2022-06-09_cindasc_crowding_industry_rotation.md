---
schema_version: '2.0'
doc_id: pdf_cindasc_crowd_ind_rot_2022
title: 基于拥挤度判断的行业轮动策略——资产配置研究系列之四
source_type: broker_pdf
institution: 信达证券
institution_type: sellside_broker
source_channel: 信达证券研发中心
series: 资产配置研究系列
authors:
- 于明明
report_date: '2022-06-09'
year: '2022'
publish_date: '2022-06-09'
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
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: adapt_needed
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: sector_style_rotation
strategy_tracks:
- industry_rotation
- crowding_sentiment_timing
economic_l1:
- momentum_trend
- behavioral_crowding
- liquidity_microstructure
economic_l2:
- cs_momentum
- crowding_bubble_risk
- turnover_amihud_illiq
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
- statistical_econometric
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- '4871239'
source_url: local://raw_sources/github/track_b/Quant-Report/拥挤度/行业拥挤度/20220609-信达证券-资产配置研究系列之四：基于拥挤度判断的行业轮动策略.pdf
digest_rel_path: digests/2022/信达证券/2022-06-09_cindasc_crowding_industry_rotation.md
abstract: 信达证券借鉴 Kinlaw, Kritzman & Turkington (2019) 构建“单行业+全市场”双拥挤度风控框架改进中信28个一级行业250日中期动量轮动：用PCA前2主成分吸收率加权的资产集中度 C_i 刻画单行业拥挤并剔除多头Top6中最拥挤行业（递补第7）；用拥挤度分散度相反数 SDC_t 与万得全A 60日均换手率 TurnOver 的滚动5年（1250日）95%分位构成全市场预警，触发时退回行业等权。2010.01-2022.05逐日无费回测下，多空年化收益从11.9%升至16.3%、收益波动比从0.71升至1.10，多头超额年化从7.2%升至10.0%、最大回撤从-20.0%降至-9.9%；月度调仓（单边年换手259%）多空年化12.1%、多头超额6.5%。
---

# 基于拥挤度判断的行业轮动策略——资产配置研究系列之四

## 1. 元数据与来源说明

- **报告标题**：基于拥挤度判断的行业轮动策略——资产配置研究系列之四（Page 1 核验）
- **作者**：于明明（SAC: S1500521070001）
- **机构**：信达证券（信达证券研发中心）
- **发布日期**：2022-06-09（25 页）
- **本地 PDF**：`raw_sources/github/track_b/Quant-Report/拥挤度/行业拥挤度/20220609-信达证券-资产配置研究系列之四：基于拥挤度判断的行业轮动策略.pdf`
- **库内重叠映射**：`external_report_ids: ["4871239"]`（对应 `kb.sqlite` 中 `rpt_4871239` / `doc_aliases.alias_id = 4871239`）。
- **核心参考文献**：Kinlaw, W., Kritzman, M., & Turkington, D. (2019). *Crowded trades: Implications for sector rotation and factor timing*. *The Journal of Portfolio Management*, 45(5), 46-57.
- **校验方式**：`pdftotext -layout` 全文提取 + `read_file` 图像核验 Page 12（PCA 资产集中度公式）与 Page 17（$SDC_t$ 公式与图 8）。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 标的池、基准与交易假设（p.5, p.8, p.20）

- **标的池**：28 个中信一级行业（剔除综合、综合金融）。
- **基准与组合定义**：
  - 多头：过去 250 个交易日累计涨幅前 6 个行业等权；
  - 空头：涨幅后 6 个行业等权；
  - 多空：多头减去空头；等权基准：28 个行业等权；
  - **多头超额**：多头组合相对等权基准的累计超额。
- **交易成本与成交假设**：p.8 明确假设**收盘价瞬时成交、暂不考虑交易成本**；第 3 节逐月调仓未声明扣费，但报告了年化单边换手率（多头 259%，空头 268%）。
- **样本区间**：逐日调仓 `2010/1/1 - 2022/5/27`；逐月调仓 `2010/1/1 - 2022/5/20`。

### 2.2 中期行业动量因子（p.6-7）

$$F_{i,t} = \frac{\text{ClosePrice}_{i,t}}{\text{ClosePrice}_{i,t-\text{win\_len}+1}} - 1, \qquad \text{win\_len} = 250$$

- 全区间（2010/1/1-2022/5/27，3254 个日样本）日度 RankIC 均值 `2.5%`，IR `7.5%`，t-stat `4.3`（表 3）；仅 2018 年 RankIC 均值为负（`-0.8%`）。
- 短期定义为 $\le 60$ 日（10/20/40/60），中期 120/250 日，长期 $> 250$ 日（500/750）。

### 2.3 单行业拥挤度：PCA 资产集中度（Asset Centrality, p.12）

对 $N=28$ 个行业收益率去中心化后做 PCA，取特征值降序排列的前 $n$ 个特征向量（报告取 **$n = 2$**）：

1. **吸收率（Absorption Ratio）**：
   $$AR = \frac{\sum_{j=1}^{n} \sigma_{E_j}^2}{\sum_{i=1}^{N} \sigma_{A_i}^2}, \qquad AR^j = \frac{\sigma_{E_j}^2}{\sum_{i=1}^{N} \sigma_{A_i}^2}$$
   其中 $\sigma_{E_j}^2$ 为第 $j$ 主成分方差，$\sigma_{A_i}^2$ 为第 $i$ 行业收益率方差。
2. **行业 $i$ 的资产集中度 $C_i$**：
   $$C_i = \frac{\sum_{j=1}^{n} \left( AR^j \cdot \dfrac{|EV_i^j|}{\sum_{k=1}^{N} |EV_k^j|} \right)}{\sum_{j=1}^{n} AR^j}$$
   其中 $EV_i^j$ 为第 $i$ 行业在第 $j$ 个特征向量上的载荷。
3. **剔除规则**（p.15）：若当前动量 Top 6 包含截面上 $C_i$ 最高的**单个最拥挤行业**，则将其剔除并递补涨幅排名第 7 的行业；空头组合不变。
- **未报告参数（严格标注）**：原报告 p.12 **未明确报告** PCA 滚动协方差/去中心化窗口长度（复现时需以 60/120/250 日做样本外敏感性检验，推荐先与动量回看期区分，用 60-250 日区间验证）。

### 2.4 全市场拥挤度：双因子 95% 分位预警（p.17）

1. **行业拥挤度分散度因子 $SDC_t$**（资产集中度截面标准差的相反数；行业拥挤越趋同，市场越拥挤）：
   $$SDC_t = -\sqrt{\frac{1}{N-1}\sum_{i=1}^{N}\left(C_{i,t} - \operatorname{mean}(C_{i,t})\right)^2}$$
2. **换手率因子 $\text{TurnOver}_t$**：万得全 A（`881001`）每日换手率的 **60 日移动平均**。
3. **预警阈值**：分别计算 $SDC_t$ 与 $\text{TurnOver}_t$ 在**过去 5 年（1250 个交易日）滚动分位值**。若**至少有一个因子分位值上穿 95%**，发出动量失效预警信号——此时多头切换为 28 行业等权配置（多空收益与多头超额均为 0）。

### 2.5 已核验实证结果

**表 1：逐步叠加拥挤度信号的绩效对比（逐日调仓 2010/1/1-2022/5/27，无交易成本；p.9 表 4、p.16 表 8、p.18 表 9）**

| 策略阶段 | 多头年化 | 多头波动 | 多头 MDD | 多空年化 | 多空波动 | 多空收波比 | 多空 MDD | 多头超额年化 | 超额波动 | 超额收波比 | 超额 MDD |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 基准：纯 250 日动量（表 4） | 12.6% | 28.8% | -59.9% | 11.9% | 16.7% | 0.71 | -34.6% | 7.2% | 9.8% | 0.73 | -20.0% |
| + 单行业 PCA 剔除（表 8） | 14.2% | 28.2% | -57.0% | 13.4% | 15.9% | 0.84 | -29.5% | 8.6% | 9.2% | 0.94 | -15.9% |
| + 市场双拥挤预警（表 9） | **15.8%** | **27.6%** | **-53.3%** | **16.3%** | **14.8%** | **1.10** | **-21.4%** | **10.0%** | **8.3%** | **1.20** | **-9.9%** |
| （等权基准） | 5.4% | 25.8% | -58.1% | — | — | — | — | — | — | — | — |

> 注：原表 9 中 MDD 未加负号（印刷为 `53.3% / 64.8% / 58.1% / 21.4% / 9.9%`），与表 10/11 核对确认为回撤幅度。

**表 2：逐月调仓双拥挤动量策略（2010/1/1-2022/5/20；p.20 表 12）**

| 组合 | 年化收益率 | 年化波动率 | 收益波动比 | 最大回撤 | 单边换手率 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 多头组合 | 12.2% | 27.6% | 0.44 | -54.1% | 259% |
| 空头组合 | -0.5% | 25.9% | -0.02 | -65.3% | 268% |
| 等权组合 | 5.5% | 25.8% | 0.21 | -58.2% | — |
| 多空组合 | **12.1%** | 14.9% | **0.81** | -27.4% | — |
| 多头超额 | **6.5%** | 8.4% | **0.77** | -17.0%（表 12 漏负号，表 14 记 -17.0%） | — |

**表 3：关键动量崩溃年份对比（逐日调仓，p.9-10 表 5-6 vs p.19 表 10-11）**

- **2015 年**：纯动量多空 `-11.2%`（MDD `-29.9%`）$\to$ 双拥挤多空 **`+15.3%`**（MDD **`-2.6%`**）；多头超额 `-11.2%` $\to$ `+3.4%`。
- **2021 年**：纯动量多空 `+13.2%`（MDD `-20.4%`）$\to$ 双拥挤多空 **`+24.0%`**（MDD **`-16.8%`**）；多头超额 `+7.9%` $\to$ `+15.5%`。
- **整体年度胜率**：双拥挤逐日多头超额在 2010-2021 共 12 个完整年度中 10 年为正（**83%**），仅 2016（`-6.9%`）为负（2022M1-5 为 `-0.7%`）；月度调仓 2010-2021 多头超额 2011/2016/2018 为负，2021 持平（`0.0%`）。
- **关键预警触发区间**（p.18）：主要集中在 `2014 年 12 月中旬 - 2015 年中` 及 `2021 年 9 月初 - 12 月底`。

**方法学局限提示**：
1. 全样本中 95% 分位阈值与 $n=2$ 未做参数敏感性矩阵展示；
2. PCA 窗口长度未在正文中披露；
3. 逐日与逐月收益差距显著（多头超额年化从 `10.0%` 降至 `6.5%`，2021 年更是从 `15.5%` 降至 `0.0%`），表明信号对调仓时点与交易摩擦高度敏感，而回测均未扣费。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：
  - `native`：中信一级/申万一级行业轮动或主题 ETF 轮动均直接可用；`C_i` 仅依赖日频收益率矩阵，无基本面滞后、无前视风险；在 `Ashare_LFT` 中可把 `C_i` 作为行业风险暴露惩罚项或剔除单行业泡沫，同时用 `(SDC_t, TurnOver_60d)` 的滚动 5 年 95% 分位作为**组合动量因子仓位开关**（或因子拥挤度择时输入）。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA（`direct`）**：$C_i$ 与 $SDC_t$ **纯由收益率协方差矩阵导出**，在 30-50 个活跃商品期货合约（或黑色/有色/化工/农产板块）上可直接复现！全市场换手率可用全品种成交额/持仓量（名义换手）60 日均替代。当 `C_i` 极高的领涨品种出现时从截面动量多头剔除，当 $SDC_t$ 上穿 95% 分位时将截面动量敞口退回等权或降杠杆。
  - **股指期货 / 国债期货**：跨品种数量少（IF/IH/IC/IM 或 T/TF/TS/TL），更适合将 A 股行业 `SDC_t` 与 `TurnOver_60d` 作为股指期货择时/风格对冲的外部拥挤风险因子（`adapt_needed`）。
  - **L2/L3 依赖**：无，纯日频/分钟频收盘价+成交量/持仓量。
- **高频做市/执行 (`hft_maker`)**：
  - PCA 吸收率 $AR$ 与资产集中度 $C_i$ 可迁移至**多合约篮子短周期收益率（如 1s/5s 滚动 5 分钟协方差矩阵）**：当 $AR$ 与 $SDC$ 同步飙升时，意味着板块共振与系统性流动性抽干风险上升，做市商应同步收紧多品种合计净敞口限额（cross-asset inventory correlation penalty）。
- **可直接落地的候选因子/信号表达式清单**：
  1. `ind_mom_250d`: `close / delay(close, 249) - 1`（28 行业或商品截面，Top 6 等权）。
  2. `pca_asset_centrality_n2`: 滚动协方差窗口 $L$（建议测试 60/120/250）做 PCA 取前 2 特征向量，$C_i = \sum_{j=1}^2 AR^j \frac{|EV_i^j|}{\sum_k |EV_k^j|} / \sum_{j=1}^2 AR^j$。
  3. `market_sdc_pct95`: `SDC_t = -std_cs(C_i, ddof=1)`，滚动 1250 日分位 `pct_rank(SDC_t, 1250) > 0.95`。
  4. `market_turnover_60d_pct95`: `pct_rank(ma(market_turnover, 60), 1250) > 0.95`（与 `market_sdc_pct95` 取 OR 逻辑退回等权）。
