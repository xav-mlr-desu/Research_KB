---
schema_version: '2.0'
doc_id: aqr_ilmanen_2025_objective_expected_returns
title: 'Equity Market Focus: Objective Expected Returns'
source_type: academic_paper
institution: AQR
institution_type: buy_side_quant
source_channel: AQR White Papers
series: Understanding Return Expectations, Part 6
authors:
- Antti Ilmanen
- Thomas Maloney
report_date: '2025-07-01'
year: '2025'
publish_date: '2025-07-01'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- futures_index
- multi_asset
migration_matrix:
  cn_equity: direct
  futures_commodity: not_applicable
  futures_index: direct
  futures_treasury: not_applicable
  etf_lof: direct
  convertible_bond: not_applicable
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- macro_cycle_clock
- quant_fundamental
- allweather_risk_parity
economic_l1:
- valuation_carry_term
- expectations_events
- behavioral_crowding
economic_l2:
- equity_valuation_ep_bp
- dividend_yield
- analyst_revision_target
- crowding_bubble_risk
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- price_daily_ohlcv
- fundamental_pit
- analyst_consensus
- rates_macro_indicators
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- AQR:ILMANEN_2025_OBJECTIVE_ER
source_url: https://www.aqr.com/Insights/Research/White-Papers/Equity-Market-Focus-Objective-Expected-Returns
digest_rel_path: digests/2025/AQR/2025-07-01_aqr_ilmanen_2025_objective_expected_returns.md
abstract: 本文为 AQR《Understanding Return Expectations》系列第 6 篇，系统检验美股长期“客观预期收益”（DDM 股息贴现与周期调整盈利收益率 CAEY = 1/CAPE）的预测能力与统计学陷阱。基于 Shiller 1871–2025 长史（S&P 500），文章揭示：（1）1925–1986 与 1987–2025 间存在显著结构性跃迁，CAEY 均值自 7.6% 骤降至 4.1%（平均 CAPE 由 15 升至 26），“D/P + 50y EPS 增速”与“0.5×CAEY + 2%”均值均由 5.8% 降至 4.1%；（2）全样本（1881–2015）CAPE 对未来 10 年实际收益相关性为 -0.51（R²=26%），1987–2015 子样本表面紧致（r=-0.92，R²=85%），但重叠 10 年滚动样本有效独立观测仅约 14–20 个（1987 后仅 4–5 个），且 CAEY 十年期预测 MAE 高达 3.5%/年（极端 ±10%/年）；（3）过去 10 年实际收益（r=-0.37）、CAPE 变化（r=-0.31）与实际 EPS 增速（r=-0.21）对未来 10 年实际收益均为负向预测，而 CAEY 呈 +0.52 正相关；（4）附录量化 IBES 分析师 3–5 年 EPS 增长预测（过去 40 年均值 12.8%）与 140 年实际复合增速（1.8%）之间的调节项，指出分析师乐观偏差约 4–5%/年，且存在系统性“逐季下修路径（walkdown）”及巨型权重股过度乐观现象，可作为逆向情绪指标。
---

# Equity Market Focus: Objective Expected Returns

## 1. 元数据与来源说明

- **标题**：Equity Market Focus: Objective Expected Returns（*Understanding Return Expectations*, Part 6）
- **作者**：Antti Ilmanen（Principal and Global Co-Head of Portfolio Solutions Group, AQR）、Thomas Maloney（Managing Director, European Head of Portfolio Solutions Group, AQR）
- **机构归属**：`AQR`（`buy_side_quant`）
- **出版与日期**：PDF 封面印刷日期 **July 2025**（页眉 `2Q 2025`，共 17 页；PDF 元数据 `creationDate: 2025-07-30`；外部索引提示 `2025-07-31`），Request ID `396387`
- **来源链接**：<https://www.aqr.com/Insights/Research/White-Papers/Equity-Market-Focus-Objective-Expected-Returns>
- **核验方式**：全文 17 页提取文本完整通读，并用视觉图像核验 Page 3（Exhibit 1）、Page 6（Exhibit 4）及 Page 7（Exhibit 5 相关性矩阵）。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 三类股票长期客观实际预期收益代理（Sec. "Popular Models and Components", Exhibit 1）

论文在 Gordon 股息贴现模型（DDM）框架下定义股票长期客观预期实际收益：

$$E(R) \approx \frac{D}{P} + G + E(\Delta V)$$

其中 $D/P$ 为股息率，$G$ 为实际每股股息（DPS）或实际每股盈利（EPS）趋势增速，$E(\Delta V)$ 为估值倍数预期变动。由于事后估值变动主导收益但事前难以预测，基准口径令 $E(\Delta V)=0$，给出三条跨百年代理序列（Exhibit 1，Dec 1924–Jun 2025，S&P 500）：

1. **周期调整盈利收益率（CAEY）**：
   $$\mathrm{CAEY}_t = \frac{1}{\mathrm{CAPE}_t} = \frac{\overline{\mathrm{EPS}^{\mathrm{real}}_{t-10:t}}}{P^{\mathrm{real}}_t}$$
   假设留存收益以资本成本再投资时，$E(R) \approx \mathrm{CAEY}$。
2. **股息率 + 长窗口盈利增速（DDM 代理）**：
   $$E(R)_t^{\mathrm{DDM}} = \left(\frac{D}{P}\right)_t + G_{50\mathrm{y}, t}^{\mathrm{real\ EPS}}$$
   其中 $G_{50\mathrm{y}}$ 为滚动 50 年实际复合 EPS 增速（1925–2025 间大致位于 1%–2%，2024 年升至历史高点 **2.5%**）。
3. **半数 CAEY + 固定实际增速代理**：
   $$E(R)_t^{\mathrm{Hybrid}} = 0.5 \times \mathrm{CAEY}_t + 2.0\%$$

若引入估值均值回归项（如 Ma et al., 2024 最优样本外三段式 DDM），则可补充部分向**滚动历史均值**（而非固定百年均值）的回归项，以避免忽视 1980s 后估值中枢上移的结构性变化。

### 2.2 预测回归与统计检验口径（Exhibit 4）

对未来 10 年年化实际收益 $R^{\mathrm{real}}_{t \to t+10}$ 对当期 $\mathrm{CAPE}_t$ 进行月度重叠 OLS 回归（1881–2025，约 1600 个重叠月度观测）：

$$R^{\mathrm{real}}_{t \to t+10} = \alpha + \beta \cdot \mathrm{CAPE}_t + \varepsilon_t$$

### 2.3 回购调整与盈利口径修正清单（Sec. "Can We Do Better?" & Appendix）

原文汇总并比较了 8 类主流 CAPE 改良路径：
- **Siegel (2016)**：以国民经济账户（NIPA）企业利润替代 GAAP 盈利，缓解公允价值与商誉减值造成的会计保守偏差；
- **Shiller-Jivraj (2017)**：使用全收益指数构建 Total Return CAPE，消除回购替代分红对 EPS 增速与股息率的扭曲；
- **Straehl-Ibbotson (2017)**：直接采用总派付收益率（股息率 + 总回购或净回购率）；
- **Hillenbrand-McCarthy (2024)**：从 Compustat GAAP 盈利中剔除 special items 构造 Street/经营性盈利代理，仅需 **3 年均值**（替代 10 年）即可平滑危机极值；
- **Commins-Hsu-Kim (2025)**：使用**当前成分股**过去十年盈利重算 CAPE（Current Constituents CAPE）；
- **Rintamaki (2021)**：以股票在总组合中的市值占比（Equity Share）衡量跨资产相对吸引力；
- **Haghani-White (2024)**：P-CAPE，显式纳入股息派付率；
- **Ma et al. (2024)**：样本外最优的三段式 DDM（股息率 + 长期平均股息增速 + 基于 Total Return CAPE 的均值回归项）。

### 2.4 分析师 3–5 年增长预期与实际复合增速调节公式（Appendix, p.12）

以过去 40 年 IBES 名义算术经营性 EPS 增长预测均值 **12.8%** 对账长期实际复合 GAAP EPS 增速 **1.8%**（140 年均值）：

$$1.8\%\;(\text{140年实际复合})\xrightarrow{\text{近40年良性环境}}3.6\%\xrightarrow{+2\%\;\text{波动率拖累}}5.5\%\;(\text{实际算术})\xrightarrow{+3\%\;\text{通胀}}8\%\text{--}9\%\xrightarrow{+4\%\text{--}5\%\;\text{分析师乐观偏差}}12.8\%$$

## 3. 实证数据口径、关键指标与审计警示

### 3.1 客观预期收益百年均值与结构跃迁（Exhibit 1 核验精确值）

| 指标（S&P 500，Dec 1924–Jun 2025） | 1925–1986 均值 | 1987–2025 均值 | 变化幅度与含义 |
|---|---:|---:|---|
| `CAEY (1/CAPE)` | **7.6%** | **4.1%** | 下降 3.5pp；对应平均 CAPE 由 15 升至 26（脚注 7） |
| `D/P + 50y EPS Growth` | **5.8%** | **4.1%** | 下降 1.7pp（增速代理由 1.3% 升至 2.0%，部分对冲股息率下行） |
| `CAEY × 0.5 + 2%` | **5.8%** | **4.1%** | 下降 1.7pp；2021 与 2024 再度逼近历史低位 |

*注*：Exhibit 1 图中 CAEY 历史极值区间约为 2%–18%（正文 p.4 明确给出 `2% and 18%`），低谷出现在 1929 与 1999，峰值出现在 1932 与 1982。

### 3.2 CAPE 预测未来 10 年实际收益回归（Exhibit 4 核验精确值）

| 样本窗口 | 回归方程 | 相关系数 r | R² | 正文说明 |
|---|---|---:|---:|---|
| 全样本（1881–2015 起点） | `y = -0.004x + 0.13` | **-0.51** | **26%** | 最低 CAPE 五分位对应后续 10 年实际收益 **11%**，最高五分位为 **3%**（p.5） |
| 早期子样本（1881–1986） | `y = -0.006x + 0.16` | 未单列 | **38%** | CAEY 预测斜率接近 **1.0**（脚注 10，纯 Carry/收入兑现） |
| 近期子样本（1987–2015） | `y = -0.007x + 0.23` | **-0.92** | **85%** | CAEY 预测斜率升至 **3.4**（收入+估值均值回归资本利得）；有效独立样本仅 **4–5 个** |

- **短期预测力微弱**：月度或季度 horizon 下 CAPE 预测相关性仅约 **-0.05**（而非 10 年期的 -0.5）。
- **预测误差巨大**：CAEY 预测未来 10 年年化实际收益的 **MAE 为 3.5%/年**，最差情形误差达 **±10%/年**（年化口径，p.5）。
- **有效样本量陷阱**：1881–2025 约 1600 个重叠月度观测仅对应约 **14 个**非重叠十年样本；按 Boudoukh et al. (2019) 对慢变因子的校正，重叠样本最多将有效样本量抬升至约 **20 个左右**。

### 3.3 驱动因子历史相关性矩阵（Exhibit 5 核验精确值，Jan 1871–May 2025）

| 行 \ 列 | 10y Real Return | 10y CAPE Change | 10y Real EPS Growth | Next 10y Real Return | Next 10y CAPE Change | Next 10y Real EPS Growth | CAEY |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Next 10y Real Return** | **-0.37** | **-0.31** | **-0.21** | 1.00 | — | — | — |
| **Next 10y CAPE Change** | -0.37 | -0.33 | -0.29 | **0.93** | 1.00 | — | — |
| **Next 10y Real EPS Growth** | -0.11 | -0.03 | -0.28 | **0.38** | 0.31 | 1.00 | — |
| **CAEY** | -0.62 | -0.65 | -0.39 | **+0.52** | **+0.60** | -0.05 | 1.00 |

- **核心结论**：`Next 10y Real Return` 与当期 `CAEY` 相关 **+0.52**（与未来 10 年估值变化相关 **+0.60**），而“后视镜”指标全部呈负相关：`10y Real Return`（**-0.37**）、`10y CAPE Change`（**-0.31**）、`10y Real EPS Growth`（**-0.21**）。
- **当期估值错位**：2025 年初 S&P 500 的 Shiller CAPE 为 **38**，而前瞻经营性/Street P/E 仅 **23**（p.13），差异源于（1）约 6 年盈利增长的时间错配，（2）GAAP 盈利保守性与分析师乐观偏差，（3）通胀调整差异。同时，尽管 10 年期 TIPS 实际利率自 -1% 升至 +2%，2024 年底美股估值仍重返 2021 年水平（CAPE 处于 30s 高位）。

### 3.4 审计警示

- **样本内前视偏差**：全样本分位数（最便宜 11% vs 最贵 3%）隐含未来 CAPE 分布信息；实时扩展窗口下，1990 年代起市场长期处于历史高分位，机械逆向择时会导致长期低配股市。
- **结构性均值漂移**：估值中枢从 15 抬升至 26（更低交易成本、指数基金普及、风险容忍度提升）及近 30 年利率/税率下降（Smolyansky, 2023，EBIT 增速明显慢于 EPS 增速）均不可简单外推。
- **原文细节瑕疵**：Exhibit 5 图注起点为 `Jan 1871 – May 2025`（而 10y 预测回归实际有效终点受未来 10 年收益约束止于 ~2015）；正文 p.14 参考文献误将 Asness (2012) *"An Old Friend"* 写作 `2022`。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Ashare_LFT（A 股权益 / 多因子 / 择时）** | `direct` | 仅需沪深 300/中证 800 成分股历史价格、CPI 与 PIT 归母净利润/股息率/回购额（`price_daily_ohlcv`、`fundamental_pit`），完全可复现。 | （1）为 A 股大盘宽基构建 **Total-Payout-Yield + 10y/3y Street-CAEY** 长期预期收益锚，替代单年静态 PE/PB（后者受周期股波动干扰大）；（2）**严禁使用卖方一致预期 3–5 年利润增速直接作为长期收益锚**，可仿照 Appendix 建立“分析师长期增速乐观度（加权 vs 中位数差）”作为拥挤度与逆向风险指标；（3）注意 A 股历史较短（有效独立 10 年样本 <3 个），需用**滚动均值**与相对利率溢价（ERP）防结构性漂移。 |
| **Futures（股指期货 IF/IH/IC/IM）** | `direct` | 可直接引用宽基 CAEY / 股债性价比作为股指期货多空战略仓位调节锚（低频风险预算）。 | 原文明确警示 CAPE 在月度/季度相关性仅 **-0.05**，**严禁用作短期期货择时信号**；仅适用于 3–10 年资产配置/风险预算倾斜，或与短期动量/货币政策指标（p.8）配合构建复合择时。 |
| **ETF / LOF（宽基配置）** | `direct` | 沪深 300、中证红利、标普 500、恒生等宽基总收益指数与估值数据即可计算。 | 可直接用于跨市场/跨宽基战略配置（如 A 股 vs 港股 vs 美股客观预期收益对比），并以 3.5%/年 MAE 设定置信区间“whiskers”进行仓位平滑，避免全仓追高后视镜标的。 |
| **hft_maker（高频做市）** | `not_applicable` | — | 本文研究十年期宏观预期收益，与微秒/秒级做市无直接关系。 |
