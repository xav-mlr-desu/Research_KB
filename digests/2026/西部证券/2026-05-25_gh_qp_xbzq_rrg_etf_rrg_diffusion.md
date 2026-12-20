---
schema_version: '2.0'
doc_id: gh_qp_xbzq_rrg_etf
title: 相对旋转图 RRG 框架下的行业和 ETF 轮动策略——指数化配置系列研究（6）
source_type: broker_pdf
institution: 西部证券
institution_type: sellside_broker
source_channel: github_quantsplaybook
series: 指数化配置系列研究（6）
authors:
- 冯佳睿
- 陈曼莲
report_date: '2026-05-25'
year: '2026'
publish_date: '2026-05-25'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- etf_lof
- equity
applicable_assets:
- etf_lof
- equity
- futures_index
- futures_commodity
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: native
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: sector_style_rotation
strategy_tracks:
- industry_rotation
- etf_rotation_t0
- index_enhancement
economic_l1:
- momentum_trend
- behavioral_crowding
economic_l2:
- cs_momentum
- ts_momentum
- herding_attention_noise
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- etf_iopv_pcf_fund_nav
reproducibility: ready_formula
methodology:
- closed_form_formula
- convex_portfolio_opt
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook/tree/master/C-%E6%8B%A9%E6%97%B6%E7%B1%BB/%E7%9B%B8%E5%AF%B9%E6%97%8B%E8%BD%AC%E5%9B%BERRG%E8%A1%8C%E4%B8%9A%E8%BD%AE%E5%8A%A8
digest_rel_path: digests/2026/西部证券/2026-05-25_gh_qp_xbzq_rrg_etf_rrg_diffusion.md
abstract: 西部证券基于 Julius de Kempenaer 相对旋转图（RRG）构造 RS-Ratio(220,20) 与 RS-Momentum(60,20)，叠加成分股自由流通市值加权 220 日扩散指标（MA20 平滑）筛选领先/改善象限行业，并通过线性规划（LP）按 ETF 行业持仓暴露映射为行业 ETF 轮动与沪深 300 行业偏离增强组合。2018.12.28–2026.03.31 期间，中信一级扩散+RRG 行业轮动年化 20.60%（超额行业等权 +9.49%）；标准 ETF 轮动年化 21.51%（回撤 -34.98%，夏普 0.80）；放开行业权重上限变体年化 31.53%（夏普 0.92）；5% 行业偏离沪深 300 增强策略年化超额 8.42%、跟踪误差 7.22%、季度胜率 75.86%。QuantsPlaybook 离线复现（2022-09~2026-08）完整验证了信号与 LP 优化器。
---

# 相对旋转图 RRG 框架下的行业和 ETF 轮动策略——指数化配置系列研究（6）

## 1. 元数据与来源说明

- **报告标题**：相对旋转图 RRG 框架下的行业和 ETF 轮动策略——指数化配置系列研究(6)
- **机构与类型**：西部证券（`sellside_broker`）
- **作者**：冯佳睿（S0800524040008）、陈曼莲（S0800525070005）
- **报告日期**：`2026-05-25`
- **源代码仓与路径**：[QuantsPlaybook](https://github.com/hugo2046/QuantsPlaybook) → `C-择时类/相对旋转图RRG行业轮动/`
- **核验依据**：
  - 研报完整 Markdown 原件：`docs/20260525-西部证券-指数化配置系列研究（6）：相对旋转图RRG框架下的行业研究/20260525-西部证券-指数化配置系列研究（6）：相对旋转图RRG框架下的行业.md`（表 1–24 完整）
  - 源码：`src/factor_algo.py`、`src/optimizer.py`（CVXPY LP，含 CLARABEL 残渣截断 `residue_tol=1e-6`）
  - 复现 Notebook：`notebook/etf_rrg.ipynb`（2022-09~2026-08 样本外双体系申万/中信验证，无日内前视：月末收盘出信号、次日开盘成交）

## 2. 核心逻辑、精确公式与实现口径

### 2.1 相对旋转图（RRG）指标体系（`src/factor_algo.py`）

以剔除综合、综合金融后的 28 个中信一级行业为样本，行业等权组合净值为基准 $B_t$（各行业日收益等权复合成 NAV）：

$$\mathrm{RS}_{i,t} = 100 \times \frac{P_{i,t}}{B_t}$$

$$\mathrm{RS\text{-}Ratio}_{i,t} = \mathrm{MA}_{S}\!\left(100 \times \frac{\mathrm{RS}_{i,t}}{\mathrm{RS}_{i,t-T_1}}\right), \qquad \mathrm{RS\text{-}Mom}_{i,t} = \mathrm{MA}_{S}\!\left(100 \times \frac{\mathrm{RS\text{-}Ratio}_{i,t}}{\mathrm{RS\text{-}Ratio}_{i,t-T_2}}\right)$$

默认参数：$T_1 = 220$（回看约 1 年）、$T_2 = 60$（回看约 1 季）、平滑窗口 $S = 20$（warm-up 长度 $220+60+2(20-1)=318$ 行）。按 `(RS-Ratio, RS-Mom)` 相对 100 划分四象限：

- **象限 1（领先，+/+）**：趋势强且仍在加速；
- **象限 2（改善，-/+）**：长期趋势偏弱但短期边际拐头改善；
- **象限 3（滞后，-/-）**：弱势且继续走弱；
- **象限 4（疲软，+/-）**：长期高位但短期动能衰减。

### 2.2 自由流通市值加权扩散指标（Diffusion）

定义成分股上涨标识 $\mathbb{I}(C_{s,t} > C_{s,t-L})$（默认 $L=220$），行业 $i$ 的自由流通市值加权扩散指标经 MA20 平滑：

$$\mathrm{Diff}_{i,t} = \mathrm{MA}_{20}\!\left(\frac{\sum_{s \in i} \mathrm{FFMV}_{s,t}\cdot \mathbb{I}(C_{s,t} > C_{s,t-220})}{\sum_{s \in i} \mathrm{FFMV}_{s,t}}\right)$$

**扩散指标 + RRG 组合打分**：每月末选出扩散指标最高的 6 个中信一级行业（中信二级为 Top 20），**剔除处于第 3、4 象限的行业**，记保留行业数为 $k$，赋予 $\mathrm{Score}_i = 1$，其余行业为 $0$。

### 2.3 ETF 持仓暴露线性规划映射（`src/optimizer.py`）

候选池取所有上市行业/主题 ETF（跟踪同一指数仅留过去 20 日日均成交额最大者），记 $w_{f,i}$ 为 ETF $f$ 对行业 $i$ 的持仓暴露权重，统一求解线性规划目标 $\max_w \sum_f w_f \sum_{i} w_{f,i} \mathrm{Score}_i$，四类预设约束如下：

- **§3.1 基础版 `base`**：$0 \le w_f \le 1,\; \sum w_f = 1,\; \sum_f w_f w_{f,i} \le 1/k\;(i \in \text{selected})$
- **§3.2 单 ETF 上限版 `etf_capped`**：$0 \le w_f \le 0.2,\; \sum w_f = \min(1, 0.2k),\; \sum_f w_f w_{f,i} \le 1/k$（允许不满仓防御）
- **§3.3 无行业上限版 `unconstrained`**：$0 \le w_f \le 1,\; \sum w_f \le 1$（线性目标必落顶点，多数时期集中于 1–2 只 ETF）
- **§3.4 沪深 300 增强版 `hs300_enhanced`**：$0 \le w_f \le 1,\; \sum w_f = 1,\; \left|\sum_f w_f w_{f,i} - w_{\text{HS300},i}\right| \le \delta$（$\delta \in \{3\%, 5\%\}$）

*工程实现细节*：内点法求解器 CLARABEL 易返回近零残渣导致成交笔数爆炸，`optimize_etf_weights` 对 $|w_f| < 10^{-6}$ 直接截断置零且不重归一化；`active_band=None` 时先剔除目标系数 $a_f=0$ 的零价值 ETF 以防多余仓位被摊散。

### 2.4 已核验实证结果

**表 A：西部证券研报回测汇总（2018.12.28–2026.03.31，单边万 3 费率，原文表 1/3/5/7/11/13/18/20/22）**

| 策略 | 累计收益 | 年化收益 | 最大回撤 | 年化波动 | 夏普比率 | Calmar | 年化双边换手 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 中信一级行业等权 | 96.95% | 10.22% | -31.61% | 19.41% | 0.45 | 0.32 | — |
| 沪深 300 | 47.81% | 5.77% | -45.60% | 18.98% | 0.22 | 0.13 | — |
| RRG 仅第 1 象限（表 1） | 223.23% | 18.34% | -36.67% | 23.35% | 0.72 | 0.50 | 8.01 |
| RRG 第 1+2 象限（表 3） | 231.02% | 18.74% | -32.82% | 23.30% | 0.74 | 0.57 | 7.78 |
| 单纯扩散指标（表 5） | 196.38% | 16.87% | -36.63% | 22.08% | 0.70 | 0.46 | 5.56 |
| 扩散+RRG 中信一级（表 7） | 268.82% | 20.60% | -29.82% | 24.17% | 0.79 | 0.69 | 9.36 |
| 扩散+RRG 中信二级（表 11） | 266.58% | 20.49% | -32.13% | 23.25% | 0.82 | 0.64 | 9.67 |
| ETF 轮动基础版 `base`（表 13） | 288.77% | 21.51% | -34.98% | 24.93% | 0.80 | 0.62 | 13.26 |
| ETF 轮动单只 ≤20%（表 18） | 226.64% | 18.51% | -29.09% | 19.89% | 0.86 | 0.64 | 11.26 |
| ETF 轮动无行业上限（表 20） | 575.21% | 31.53% | -33.33% | 32.81% | 0.92 | 0.95 | 10.65 |
| HS300 增强 3% 偏离（表 22，绝对/超额） | 124.71% / 52.51% | 12.32% / 6.24% | -38.34% / -8.76% | 20.11% / 6.06% | 0.54 / 0.78 | 0.32 / 0.71 | 11.77 |
| HS300 增强 5% 偏离（表 22，绝对/超额） | 158.83% / 75.64% | 14.62% / 8.42% | -32.62% / -7.94% | 20.48% / 7.22% | 0.64 / 0.96 | 0.45 / 1.06 | 11.64 |

> 换仓频率敏感性（表 16）：周频/双周频/月频 ETF 轮动年化分别为 21.85%/22.82%/21.01%，但双边换手从 13.26 升至 22.37 倍，增量收益基本被交易费用侵蚀。5% 偏离增强相对沪深 300 季度胜率 75.86%、年度胜率 100%（表 24）。

**表 B：QuantsPlaybook 离线复现结果（2022-09 ~ 2026-08，`etf_rrg.ipynb` Cell 24/27）**

| 变体 | 累计收益 | 年化收益 | 最大回撤 | 年化波动 | 夏普比率 | Calmar | 总成交笔数 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SW_申万 · `base` | 38.03% | 8.75% | -18.74% | 19.28% | 0.53 | 0.47 | 216 |
| SW_申万 · `unconstrained` | 100.79% | 19.90% | -21.98% | 28.05% | 0.79 | 0.91 | 61 |
| ZX_中信 · `base` | 57.67% | 12.58% | -17.75% | 21.06% | 0.67 | 0.71 | 214 |
| ZX_中信 · `unconstrained` | 114.27% | 21.94% | -34.94% | 32.20% | 0.78 | 0.63 | 65 |
| 沪深 300 ETF (`510300.SH`) 基准 | 24.16% | — | — | — | — | — | — |

**复现局限审计（`README.md`）**：① 快照起点 2019-11、回测自 2022-09 起，缺失 2019–2020 牛市两年；② 快照仅含流通市值而非自由流通市值，导致银行/石化/煤炭受大票主导；③ `fund_portfolio` 在 Q1/Q3 仅披露前十大重仓（暴露行和约 0.5），实盘须换用每日 PCF 申赎清单全持仓；④ `only_listed=True` 存在轻微退市生存偏差。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：
  - 极度适合公募/私募 FOF、券商自营及宽基指增的**行业与主题 ETF 轮动底座**；5% 行业偏离增强每年正超额且季度负超额极值仅 -2.29%，可与股息/微盘/质量因子叠加。实盘强烈建议升级为 **每日 PCF 全持仓暴露矩阵** + **自由流通市值**，并关注震荡市热点快切期（如 2023.04–2024.09）的回撤控制。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：`RS-Ratio` 与 `RS-Momentum` 纯基于价格与等权板块基准计算，**可直接平移至商品期货板块轮动**（如黑色、有色、能化、农产品、贵金属板块等权基准，筛选第 1+2 象限品种构建多空截面动量 CTA），亦可应用于宽基股指期货风格轮动（IH/IF/IC/IM 相对四指数等权基准）；扩散指标则需板块内成分合约/产业链标的支撑（无个股映射时可用多品种同板块占比替代）。
  - **可用 500ms 五档快照近似替代 L3**：不适用。
  - **依赖逐笔委托无法直接复现**：无。
- **高频做市/执行 (`hft_maker`)**：
  - 不用于微观报价；但可将日内 5m/15m 级别跨品种相对 RRG 象限作为 ETF 组合调仓与大宗执行（TWAP/VWAP）的**择时优先级开关**——优先买入进入第 2 象限（改善）且流动性充裕的代表性 ETF，减少追高第 4 象限（疲软）标的对盘口冲击。
- **可直接落地的候选因子/信号表达式清单**：
  1. `RS_Ratio = MA(100 * (P / B) / shift(P / B, 220), 20)`
  2. `RS_Momentum = MA(100 * RS_Ratio / shift(RS_Ratio, 60), 20)`
  3. `FFMV_Diffusion_220 = MA(sum_ind(FFMV * I(close > shift(close, 220))) / sum_ind(FFMV), 20)`
  4. `ETF_LP_Score = argmax_w (Score^T @ E^T @ w) s.t. sum(w)=1, 0<=w<=w_max, |E^T w - b| <= band`
