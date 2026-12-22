---
schema_version: '2.0'
doc_id: pdf_htsc_ind01_pcr_rotation_2017
title: 基于通用回归模型的行业轮动策略——华泰行业轮动系列之一
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券研究所
series: 华泰行业轮动系列报告
authors:
- 林晓明
report_date: '2017-11-07'
year: '2017'
publish_date: '2017-11-07'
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
- etf_lof
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: not_applicable
  options: not_applicable
research_domain: sector_style_rotation
strategy_tracks:
- industry_rotation
- etf_rotation_t0
- cta_trend_momentum
economic_l1:
- momentum_trend
- network_graph_alt
economic_l2:
- lead_lag_spillover
- supply_chain_industry_graph
input_freq: weekly
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- statistical_econometric
- cross_sectional_sorting
- graph_network
kb_status: tier1_verified
external_report_ids:
- '3988611'
source_url: local://raw_sources/github/track_b/huatai-finengi-report/【华泰金工】行业轮动1：基于通用回归模型的行业轮动策略20171107.pdf
digest_rel_path: digests/2017/华泰证券/2017-11-07_htsc_ind01_pcr_sector_rotation.md
abstract: 华泰行业轮动系列开篇名作（林晓明，2017-11-07）跳出僵化经济周期划分与单一动量/反转范式，构建跨板块一阶滞后通用回归模型 r_{i,t+1} = alpha_i + sum_j beta_{ij} r_{j,t} 挖掘六大等权板块（周期上游/中游/下游、大金融、消费、成长）之间的周频交叉传导网络，并引入 Campbell-Thompson (2008) 统计量 CT = (R^2/(1-R^2))*(1+1/S^2) 证明低 R^2（0.85%–4.39%）仍能带来 89%–922% 的预期超额收益提升。核心实证：(1) 逐步回归有向板块动力图（2005–2017）揭示消费板块为全局负向防御节点（对全部 6 板块下周负相关 -0.25 至 -0.66），成长与周期下游为正向先导节点；(2) 为消除板块高达 0.95 的共线性（VIF 达 17.2）且统一预测基准，采用主成分回归（PCR：PC1=市场因子占比 86.8%、PC2=周期/非周期风格占比 7.5%）按周滚动训练（2010.01–2017.10，242 周窗、6 主成分，次周首日收盘调仓）：多空策略（多第 1 板块空第 6 板块）年化 28.68%、波动 19.04%、夏普 1.51、MDD -25.13%、周胜率 59.15%、盈亏比 1.67；纯多头（分 6 层第 1 组）年化 25.28%/超额 16.55%/IR 1.35（分 3 层第 1 组超额 9.25%/IR 1.28）；50–250 周参数扫描显示纳入 4–5 主成分时 100% 窗口为正（5 主成分 250w 峰值 29.02%）；(3) 正交化 5 因子（MKT/SMB/HML/REV/LIQO）归因证实多空年化纯 Alpha 达 17.32%（t=2.04，仅轻微 SMB 暴露 0.29）。【审计捕获】全篇周频换仓零手续费、行业多空在 A 股难以直接做空，且主成分个数取满 6 个等价于原始 OLS（失去降维意义）；另图 9/12/15/18/49 标题将显著性星号定义反写为 (*,** ,*** = 1%,5%,10%)（表中实按 10%/5%/1% 标注），p.29 正交公式存在 beta_0 重复与 SMA 错印。
---

# 基于通用回归模型的行业轮动策略——华泰行业轮动系列之一

## 1. 通用交叉预测回归与 Campbell-Thompson (CT) 经济显著性
将剔除军工与综合后的 27 个中信一级行业等权聚为 **6 大板块**（周期上游、周期中游、周期下游、大金融、消费、成长），构建一阶滞后周频对数收益（MAD 去极值 + 标准化）向量自回归模型：
$$r_{i,t+1} = \alpha_i + \sum_{j=1}^{6} \beta_{ij} r_{j,t} + \varepsilon_{i,t+1}$$
- **为何低 $R^2$ 仍具备巨大经济价值（Campbell & Thompson 2008）**：周频回归 $R^2$ 仅 `0.85%–4.39%`，但由附录严格推导的 CT 统计量：
  $$\text{CT}_i = \left(\frac{R_i^2}{1 - R_i^2}\right)\left(\frac{1 + S_i^2}{S_i^2}\right)$$
  （$S_i$ 为板块周夏普）显示，哪怕 $R^2$ 最低的大金融（`0.85%`）也能使均值方差最优组合的预期超额收益相对无模型基准提升 **`89%`**，周期中游（`3.61%`）更是高达 **`9.22` 倍**！
- **两类建模分支**：
  1. **逐步回归 + 板块动力图（结构洞察）**：全区间（2005–2017）显示**消费板块**对全部 6 板块下期显著负相关（`-0.25` 至 `-0.66`，防御避险信号），**成长板块**与**周期下游**正向传导中上游；不同牛熊阶段主导节点动态切换（2013–2015 成长主导、2015 股灾大金融企稳引领、2016–2017 周期上游驱动）。
  2. **滚动主成分回归 PCR（轮动交易策略）**：克服 `0.63–0.95` 强共线性（周期下游 VIF `17.21`、消费 `16.35`）并统一各板块预测基底——提取 6 板块正交主成分（**PC1** 贡献 `86.82%` = 市场因子；**PC2** 贡献 `7.48%` = 周期 vs 非周期风格因子），滚动训练后预测下周收益排名调仓。

## 2. 核心实证结果（2010-01-04 至 2017-10-27，周频调仓，242 周窗，基准 6 板块等权）

| 策略组合（默认 6 主成分, 242w） | 年化收益 | 年化波动 | 夏普比率 | 最大回撤 | 年化超额 | 信息比率 (IR) | 胜率 / 盈亏比 |
|---|---:|---:|---:|---:|---:|---:|---|
| 基准（6 板块等权） | `6.90%` | `27.30%` | `0.25` | `-52.42%` | — | — | — |
| 分 3 层多头（买前 2 板块） | `16.90%` | `27.91%` | `0.61` | `-48.62%` | `9.25%` | `1.28` | `59.25%`（月） |
| 分 6 层多头（买第 1 板块） | `25.28%` | `28.02%` | `0.90` | `-40.38%` | `16.55%` | `1.35` | `58.75%`（月） |
| **多空对冲（多第 1 空第 6）** | **`28.68%`** | **`19.04%`** | **`1.51`** | **`-25.13%`** | — | — | **周胜率 `59.15%` / 盈亏比 `1.67`** |

- **参数鲁棒性扫描（主成分数 `1..6` × 窗宽 `50..250` 周）**：仅用 1–2 个主成分基本无效（正收益比例 `51%–56%`）；纳入 **`4–5` 个主成分时 `100%` 的窗宽组合均获正收益**，且前 **5 个主成分**综合最优（均年化 `16.07%`/均夏普 `0.80`，250 周峰值 `29.02%`），第 6 主成分引入噪声略降均值（`14.97%`）。
- **5 因子归因（`MKT / SMB / HML / REV / 正交 LIQO`）**：多空组合年化纯 Alpha **`17.32%`**（`t=2.04`, $5\%$ 显著），`MKT/HML/REV/LIQO` 均不显著，仅轻微暴露 `SMB = 0.29`（`t=1.91`）；纯多头年化 Alpha `9.38%`（`t=1.65`），显著暴露 `MKT = 0.88`、`HML = 0.34`。

## 3. 审计发现与工程注意事项
1. **【零交易成本 + 满主成分退化】**：周频切换单板块换手极高且回测**未扣任何手续费与冲击成本**；此外主回测采用“全部 6 个主成分”，在代数上 **6 主成分 PCR 与原始 6 变量 OLS 完全等价**（并未降维，真正防共线性应按参数扫描结论锁定 **4–5 主成分或改用 Ridge/ElasticNet 收缩 VAR**！）。
2. **【图表星号定义全部反写 + 公式笔误】**：图表 9、12、15、18、49 标题均错写 `(*, **, *** 分别代表双边 1%, 5%, 10% 置信度)`，实际表内（如表 49 `t=18.48` 标 `***`、`t=2.04` 标 `**`、`t=1.65` 标 `*`）遵循国际标准 `*`=10%、`**`=5%、`***`=1%；另第 29 页正交回归公式错印为 `beta_0 + beta_0 RM + beta_1 SMA`（重复 `beta_0` 且 `SMB` 误拼 `SMA`）。

## 4. 跨资产 / 期货迁移评估
- **商品期货跨板块领先滞后传导（`direct`）**：商品期货天然具有更硬的物理产业链与跨品种周频/日频传导结构（如**原油/能化 -> 黑色炉料(铁矿/双焦) -> 螺纹/热卷 -> 有色金属 -> 油脂油料/软商品**，且**天然支持零摩擦双向做多做空！**）！直接用 **4–5 主成分 PCR 或 Ridge-VAR(1)** 建模 6–8 大商品期货板块的周频/日频交叉传导网络，并叠加热度/费率过滤，是 `Futures` 跨品种 CTA 极佳的统计学轮动框架。
