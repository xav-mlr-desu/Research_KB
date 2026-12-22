---
schema_version: '2.0'
doc_id: pdf_htsec_fintech03_factor_platform_2019
title: 金融科技（Fintech）和数据挖掘研究（三）——量化因子的批量生产与集中管理
source_type: broker_pdf
institution: 海通证券
institution_type: sellside_broker
source_channel: Quant-Report
series: 金融科技（Fintech）和数据挖掘研究
authors:
- 冯佳睿
- 余浩淼
report_date: '2019-06-17'
year: '2019'
publish_date: '2019-06-17'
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
- convertible_bond
- multi_asset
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
- index_enhancement
- dl_rl_gp_mining
economic_l1:
- order_flow_positioning
- ml_composite_meta
economic_l2:
- order_size_flow
- gp_symbolic_alpha
input_freq: tick_l3
holding_horizon: medium_swing
data_tiers:
- l3_tick_order_trade
- price_daily_ohlcv
- fundamental_pit
reproducibility: needs_feature_eng
methodology:
- symbolic_gp_agent
- closed_form_formula
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- '3783814'
source_url: https://github.com/hanzixuan/Quant-Report
digest_rel_path: digests/2019/海通证券/2019-06-17_htsec_fintech03_factor_platform.md
abstract: 海通证券金融科技系列第 3 篇从计算机递归函数与计算图视角，构建集“算子定义—批量因子生成—高频降频—自动化数据库维护”于一体的工业级量化因子生产管理框架，并给出日频暴力挖掘与逐笔高频大单两条实证管线。(1) 框架核心：将一切因子抽象为面板矩阵上的递归实体（初始数据源 + 时序/截面原子算子），复杂固定逻辑用自定义命令式 DSL（如 Barra 因子），批量网格挖掘用递归 XML 描述树；库中应存储“因子计算图脚本”而非仅存结果值，并自动生成 SQL DDL 在结构变更时删表重建。(2) 日频 226 个均值突破暴力因子（2010.01–2019.05）：原始 47/226 过 IC 阈值，与传统 9 因子正交后平均 IC 由 0.042 降至 0.024（L-S 7.6%/IR 1.568），将滚动 1 年筛选由 IC>0.02 升级为分位 >90% 使多空年化由 7.04% 升至 8.65%、回撤由 3.39% 降至 2.42%。(3) 逐笔高频大额买单占比 TotalBidAmount（vol > mean + l·std，2015.08–2019.05）：2_SD 正交 9 因子后 RIC 0.049（IR 3.543）、多空年化 14.0%（IR 3.141）、Fama-MacBeth 月溢价 +0.40%（t=6.093），等权多空组合年化 20.1%（回撤 1.31%）、多头超额 10.53%（回撤 0.78%）。审计指出表 4 Barra USE4 描述子存在若干分母简写笔误。
---

# 金融科技（Fintech）和数据挖掘研究（三）——量化因子的批量生产与集中管理

## 1. 元数据与来源说明

- **报告标题**：金融科技（Fintech）和数据挖掘研究（三）——量化因子的批量生产与集中管理
- **作者与机构**：冯佳睿（S0850512080006）、余浩淼（S0850516050004），海通证券研究所
- **发布日期**：`2019-06-17`
- **关联索引**：升级覆盖既有 `rpt_3783814`
- **本地路径**：`raw_sources/github/track_b/Quant-Report/量价_level2级别研报/海通证券/海通证券-金融科技（Fintech）和数据挖掘研究（三）：量化因子的批量生产与集中管理.pdf`（21 页）
- **核验口径**：完整精读全部 21 页工程架构、算子表、表 1–表 11。

---

## 2. 递归因子计算引擎与自动化数据库管理架构

1. **四要素递归抽象**：任意量化因子均等价于基于初等函数与一阶谓词逻辑的面板计算图递归过程（输入输出皆为 `code × dateTime` 面板矩阵）：
   - **初始计算过程**（日频行情/衍生估值/公告变动/财报期最近填充，或 L2 分钟/3s 快照/逐笔成交与深市逐笔委托）；
   - **常量参数**；
   - **原子算子库**：时序算子（`MAX/MIN/MEAN/SD/SKEWNESS/KURTOSIS/DECAY_LINEAR/DELAY/DELTA/PROD/SUM/ACC_MIN/ACC_MAX/IC/RANK_IC/COV/BETA`）与截面算子（`RANK/IF_ELSE/初等函数`）；
   - **双范式描述语言**：固定复杂迭代（如 Barra 风险因子）用**命令式 DSL**；批量组合遍历（$P$ 初始数据 $\times N$ 短窗 $\times M$ 长窗）用**递归 XML 配置树**（`BaseData` + `PeerNode[FuncStr/Operators/Periods]`）。
2. **因子自动化管理三原则（第 5 章）**：
   - 统一主键结构 `(code, dateTime)`；
   - **存储计算过程（DSL/XML）而非只存储因子值**，确保口径一致与全量可复现；
   - **自构建 SQL DDL 引擎**：因关系库 `DROP + CREATE` 速度远快于 `ALTER TABLE`，检测到因子结构变更时自动删表重建。
3. **高频算子工程警示（第 4.2 节）**：海量 L2 数据须按标的/时间窗分块并行计算；对不均匀逐笔时间轴优先统计抽样降频而非空白前向填充（避免放大噪声）；**计算窗口严格禁止跨交易日**并单列集合竞价，以防隔夜跳空扭曲日内统计过程。

---

## 3. 两条实证管线结果

### 3.1 日频自动暴力因子生成器：226 个均值突破因子（`2010.01–2019.05`）
以日收益、换手、自由流通换手、PB、PE 批量生成 `(短周期均值 - 长周期均值) / 长周期标准差` 共 226 个因子（有效阈值：`|IC| 或 |RIC| > 0.02` 且 `IR > 1.5`）：

| 测试口径 | 有效因子数 | 有效因子 IC/RIC 均值 | 胜率 | 多空年化 | 多空波动 | 多空 IR |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 原始 — IC 标准 | `47 / 226` | `0.042` | `76.3%` | `13.0%` | `7.89%` | `1.634` |
| 原始 — RIC 标准 | `81 / 226` | `0.048` | `73.8%` | `11.9%` | `8.29%` | `1.441` |
| 正交 9 因子 — IC 标准 | `66 / 226` | `0.024` | `71.1%` | `7.6%` | `4.93%` | `1.568` |
| 正交 9 因子 — RIC 标准 | `95 / 226` | `0.026` | `73.2%` | `7.1%` | `4.68%` | `1.527` |

- **动态筛选组合**：以 1 年滚动窗等权合成，由“IC>0.02 & IR>1.5”升级为“**IC 截面分位 >90% & IR>1.5**”，多空年化由 `7.04%`（回撤 `3.39%`）提升至 **`8.65%`**（回撤降至 **`2.42%`**）。但同源暴力因子正交后衰减明显，高维筛选（防 OLS 失效）是瓶颈。

### 3.2 逐笔高频成交因子：`TotalBidAmount`（大额买单成交金额占比，`2015.08–2019.05`）
按委托单汇总单日订单成交量 $V_i$，定义大单为 $V_i - \bar V > l \cdot \sigma_V$（$l \in \{1, 2, 3\}$），汇总全部大额**买单**成交额除以当日总成交额，再按月取均值：

| 阈值 $l$ | 原始 RIC / IR | 原始多空 / IR | **正交 9 因子 RIC / IR** | **正交多空 / IR** | 正交 F-M 月溢价 ($t$ / 胜率) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `1_SD` | `0.072` / `2.804` | `22.0%` / `2.435` | `0.048` / `3.320` | `14.3%` / `3.225` | `+0.40%` (`5.892` / `80.0%`) |
| **`2_SD`** | `0.066` / `3.245` | `19.1%` / `3.035` | **`0.049` / `3.543`** | **`14.0%` / `3.141`** | **`+0.40%` (`6.093` / `80.0%`)** |
| `3_SD` | `0.053` / `2.793` | `14.1%` / `2.827` | `0.043` / `3.240` | `12.5%` / `3.135` | `+0.36%` (`5.620` / `80.0%`) |

- 正交后等权多空组合年化 **`20.1%`**、最大回撤 **`1.31%`**；相对全市场等权多头年化超额 **`10.53%`**、最大回撤 **`0.78%`**（样本仅 3.8 年，需持续跟踪）。

---

## 4. PDF 勘误与跨资产迁移

- **PDF 表 4 勘误**：第 9 页 Barra USE4 因子表中将 `EPFWD`/`CETOP`/`ETOP` 分母均误写为“总资产”（实际应为总市值 `MV`），将 `DTOA` 写为“总资产/总负债”（实际应为总负债/总资产），切勿直接照搬表 4 口径实现 Barra 因子（请以 `paper_msci_cne5_descriptor_details_2013` 为准）。
- **跨资产迁移 (`direct`)**：递归计算图 DSL + 表达式版本化存储 + 高频禁止跨日窗原则完全适用于多资产（股/债/商品/期权）因子工程底座；`TotalBidAmount` 在商品期货可迁移为“主动大单成交量占当日成交量比”（按单笔成交量 `> mean + 2*std` 近似）。
