---
schema_version: '2.0'
doc_id: paper_nber_10595_comm_facts
title: Facts and Fantasies About Commodity Futures
source_type: academic_paper
institution: Wharton_Yale
institution_type: academic
source_channel: NBER Working Paper No. 10595
series: NBER Working Paper Series
authors:
- Gary Gorton
- K. Geert Rouwenhorst
report_date: '2006-03-01'
year: '2006'
publish_date: '2006-03-01'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- futures_commodity
applicable_assets:
- futures_commodity
- multi_asset
- equity
- rates_bond
- credit_bond
- etf_lof
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: native
  futures_index: adapt_needed
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: not_applicable
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cta_term_structure_carry
- allweather_risk_parity
- macro_cycle_clock
economic_l1:
- valuation_carry_term
- macro_cross_asset
economic_l2:
- futures_roll_basis_carry
- growth_inflation_credit
- commodity_equity_linkage
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- price_daily_ohlcv
- futures_oi_term_seats
- rates_macro_indicators
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- NBER_w10595
source_url: http://www.nber.org/papers/w10595
digest_rel_path: digests/2006/Wharton_Yale/2006-03-01_paper_nber_10595_comm_facts_facts_fantasies_commodity_futures.md
abstract: 基于 1959 年 7 月至 2004 年 12 月共 36 个商品期货品种构建月度等权全额抵押商品期货指数（EW Index），系统证实：（1）商品期货长期超额风险溢价为年化 5.23%（t=2.92，夏普 0.43），与标普 500 股票溢价（5.65%，夏普 0.38）相当且优于公司债（2.22%），与现货指数（买入持有几何年化 3.47%，跑输通胀 4.13%）存在巨大差异；（2）收益呈正偏度（0.71）与肥尾特征（峰度 4.53），在股市最差 5% 月份（平均 -8.98%）仍录得 +1.03% 正收益；（3）与股债在季度及更长周期呈显著负相关（5 年期与股票相关性 -0.42*），并对未预期通胀（+0.25*）及通胀预期变动（+0.22*）呈正暴露；（4）按年化基差（Basis）截面分组的多空组合年化收益达 10.04%（t=5.15，夏普 0.76）。
---

# Facts and Fantasies About Commodity Futures

## 1. 元数据与来源说明

- **论文标题**：Facts and Fantasies About Commodity Futures（《商品期货的事实与幻想》）
- **作者**：Gary Gorton（The Wharton School, University of Pennsylvania & NBER）、K. Geert Rouwenhorst（School of Management, Yale University）
- **机构**：`Wharton_Yale`（academic）
- **版本与日期**：NBER Working Paper No. 10595；初稿 **2004-06**，本 PDF 为 **2006-03 修订版**（正文图表与附录样本覆盖 **1959/07 – 2004/12**，摘要仍保留初稿时期描述的 `March of 2004`；JEL 分类：G13, G11）。注：论文后续正式发表于 *Financial Analysts Journal* (2006)。
- **原始链接**：`http://www.nber.org/papers/w10595`
- **本地核验来源**：`/home/xav/project/Research_KB/raw_sources/github/track_a/CTA-Quant-Papers/26_Facts_Fantasies_Commodity_Gorton2006.pdf`（共 41 页；已通过 `pdftotext -layout` 全文提取并结合 `read_file` 图像核验第 1 页封面元数据、Table 2 与 Table 8）。
- **数据来源与样本范围**：CRB（Commodities Research Bureau）日频期货合约数据叠加 LME（London Metals Exchange）金属数据（铝、镍、锌、铅、锡）；全样本共 36 个商品品种（Appendix 1 表格列出 1959/07/01 首批纳入 9 个品种：Copper、Cotton、Cocoa、Wheat、Corn、Soybeans、Soybean Oil、Soybean Meal、Oats；注：正文 Appendix 1 文字误写为 "first seven"），随后按品种上市时间在次月最后一个交易日动态纳入。基准对比采用 S&P 500 总收益指数、Ibbotson 公司债总收益指数、Ibbotson 30 天国库券（无风险抵押收益）及美国 CPI；第 10 节国际视角使用 MSCI 英国/日本总收益指数与 IMF 长期国债指数（GBP/JPY 计价并经本地 CPI 平减）。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 期货收益机制与正常现货溢价（Normal Backwardation）

1. **核心定价直觉**：期货合同签约时价值为零，期货价格 $F_t$ 反映市场对到期现货价的预期 $E_t[S_T]$ 与风险溢价之差；**可预见的现货价格趋势已计入期货价格，不构成期货投资者收益来源**。
2. **收益分解**：
   - 多头预期超额收益（风险溢价）$= E_t[S_T] - F_t$；
   - 多头已实现超额收益 $= (E_t[S_T] - F_t) + (S_T - E_t[S_T])$（即风险溢价 + 未预期现货变动）。
   - 只要期货定价低于预期未来现货价（Keynes/Hicks *Normal Backwardation*），即便现货价格下跌，期货多头仍可能获得正收益。
3. **存储成本无套利上界（Appendix 2, Eq. 1）**：因商品存在储藏成本与便利收益约束且现货难以卖空，持有成本模型仅提供单边不等式上界：
   $$F_{t,T} \le e^{r(T-t)}\left[S_t + w\right]$$
   其中 $w$ 为净存储成本（含保险等）。
4. **基差（Basis）与正常现货溢价的区别（Section 9）**：实务中“正向基差（backwardation）”定义为 $S_t - F_t > 0$，但理论上即使处于 contango（$F_t > S_t$），只要 $F_t < E_t[S_T]$，市场仍可能处于 Keynes 意义下的 normal backwardation。

### 2.2 全额抵押等权指数构造与展期口径（Section 3 & Appendix 1）

- **展期规则**：每日/每月持有**不在当月到期的最近月合约**；在合约到期前一个月的最后一个交易日展期至次近月合约。作者指出展期本身在每日盯市结算框架下不直接产生现金流收益。
- **现货近似序列**：因缺乏广泛可得的真实成交现货价，对非 LME 品种采用指数合约与次近月合约价格之间的**线性插值**构造日度现货代理价格；LME 品种采用官方 Cash 结算卖价（实质为 2 个工作日远期）。
- **全额抵押假设**：每投资 $1 名义商品期货合约，同步买入 $1 的 30 天美国 T-bill，月度盯市计息。
- **缺口处理**：对于 Pork Bellies（1962/08-09, 1963/08-09）、Feeder Cattle（1973/03）、Rough Rice（1987/11）、Milk（1997/07）、Butter（1998/10）共 8 个缺失月，当月超额收益设为 0（资金配置于 30 天国库券）；Lean Hogs 在 1996 年由 Live Hogs 变更合约规格，历史价格统一除以常数 `0.74`。
- **组合收益公式（Appendix 1, Eq. 1–4）**：令 $R_{it}$ 为品种 $i$ 在第 $t$ 月的全额抵押总收益倍数（1 + 收益率），共 $N$ 个品种、$T$ 个月，年化口径为 $(\text{月度值} - 1) \times 1200$：
  - 月度再平衡算术平均：$R_{AR} = \frac{1}{T}\sum_{t}\left[\frac{1}{N}\sum_{i} R_{it}\right]$
  - 月度再平衡几何平均：$R_{GR} = \left[\prod_{t}\left(\frac{1}{N}\sum_{i} R_{it}\right)\right]^{1/T}$
  - 买入持有（B&H）算术平均：$R_{ABH} = 1 + \frac{1}{T}\sum_{\tau}\left[\frac{\sum_i \prod_{t=1}^{\tau} R_{it}}{\sum_i \prod_{t=1}^{\tau-1} R_{it}} - 1\right]$
  - 买入持有几何平均：$R_{GBH} = \left[\frac{1}{N}\sum_i \left(\prod_t R_{it}\right)\right]^{1/T}$

### 2.3 核心实证结果与表格核验

#### （1）再平衡频率对期货 vs 现货收益的影响（Table 1, 1959/7–2004/12, % p.a.）

| 收益口径 | 指数 | 月度再平衡 | 年度再平衡 | 买入持有 (B&H) |
| :--- | :--- | ---: | ---: | ---: |
| 算术平均 | Futures | 10.69 | 11.97 | 11.46 |
| 算术平均 | Spot | 8.42 | 7.51 | 4.64 |
| 算术平均 | Inflation | 4.14 | — | — |
| 几何平均 | Futures | 9.98 | 11.18 | 10.31 |
| 几何平均 | Spot | 7.66 | 6.66 | 3.47 |
| 几何平均 | Inflation | 4.13 | — | — |

> 注：年度再平衡取 12 个不同再平衡起始月份组合的均值（Jegadeesh & Titman 1993 做法）。买入持有现货几何年化收益（3.47%）低于同期通胀（表列 4.13%，正文讨论处误引为 4.15%），而期货指数显著跑赢通胀与现货。

#### （2）风险溢价与收益分布对比（Table 2 & Table 3, 1959/7–2004/12）

| 资产类别 | 年化超额均值 (%) | 年化波动率 (%) | t-stat | Sharpe | 正收益月占比 (%) | 月均总收益 (%) | 月波动率 (%) | 偏度 | 峰度 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Commodity Futures (EW) | **5.23** | **12.10** | **2.92** | **0.43** | 55 | 0.89 | 3.47 | **0.71** | **4.53** |
| Stocks (S&P 500) | 5.65 | 14.85 | 2.57 | 0.38 | 57 | 0.93 | 4.27 | -0.34 | 1.81 |
| Bonds (Ibbotson Corp) | 2.22 | 8.47 | 1.77 | 0.26 | 54 | 0.64 | 2.45 | 0.37 | 3.56 |

- *注：Appendix 3 对单品种统计中 EW Index（546 月）年化标准差列为 12.04%、峰度 4.54，与 Table 2/3 的微小舍入差异源于口径/截断。*
- **尾部风险（Section 5, p.14）**：经验分布 5% 左尾分位数——股票为 **-6.34%**，商品期货仅为 **-4.10%**。
- **危机分散化（Figure 5, p.16–17）**：
  - 股市最差 **5%** 月份（股票均值 **-8.98%**）：商品期货平均收益 **+1.03%**；
  - 股市最差 **1%** 月份（股票均值 **-13.87%**）：商品期货平均收益 **+2.36%**（注：Figure 5 图内标注为 2.38%，正文 p.17 写为 2.36%；该 1% 尾部仅约 6 个观测值）；
  - 对称检验：商品最差 5%（1%）月份，股票平均收益为 **-0.99%**（**-4.10%**）。

#### （3）跨资产相关性与通胀对冲（Table 4, 5, 6；Newey-West `*` 表示 5% 显著）

| 周期 | 与股票相关性 | 与债券相关性 | 与通胀相关性 (Table 4/5) | 股票 vs 通胀 | 债券 vs 通胀 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 月度 (Monthly) | 0.05 | -0.14* | 0.01 | -0.15* | -0.12* |
| 季度 (Quarterly) | -0.06 | -0.27* | 0.14 | -0.19* | -0.22* |
| 1 年 (1-year) | -0.10 | -0.30* | 0.29* | -0.19 | -0.32* |
| 5 年 (5-year) | **-0.42*** | **-0.25*** | **0.45*** | -0.25 | -0.22 |

**季度通胀分解（Table 6, 1959/7–2004/12）**：以 90 天国库券收益率作为预期通胀代理，定义：
- $\text{Unexpected Inflation}_q = \pi_q - r_{\text{tbill},q-1}$
- $\Delta \text{Expected Inflation}_q = r_{\text{tbill},q} - r_{\text{tbill},q-1}$

| 资产 | 通胀 | 预期通胀变动 | 未预期通胀 |
| :--- | ---: | ---: | ---: |
| Stocks | -0.19* | -0.10* | -0.23* |
| Bonds | -0.22* | -0.51* | -0.35* |
| Commodity Futures | 0.14 | **+0.22*** | **+0.25*** |

*残差检验（p.19）*：剔除未预期通胀影响后，商品期货与股票的季度残差相关性从 `-0.06` 升至 `0.00`，与债券从 `-0.27` 升至 `-0.20`，说明除通胀外仍存在独立驱动（即商业周期错位）。

#### （4）NBER 商业周期阶段收益（Table 7，年化均值，ex-post 描述性统计）

| 商业周期阶段 | Stocks | Bonds | Commodity Futures |
| :--- | ---: | ---: | ---: |
| 扩张期（Expansion） | 13.29% | 6.74% | 11.84% |
| — 扩张早期（Early） | 16.30% | 9.98% | 6.76% |
| — 扩张晚期（Late） | 10.40% | 3.63% | **16.71%** |
| 衰退期（Recession） | 0.51% | 12.59% | 1.05% |
| — 衰退早期（Early） | **-18.64%** | **-3.88%** | **+3.74%** |
| — 衰退晚期（Late） | 19.69% | 29.07% | -1.63% |

#### （5）基差排序组合（Table 8, 1959/7–2004/12，年化相对 EW 指数偏离）

在每月末计算各品种年化展期基差（Footnote 24）：
$$\text{Basis}_{i,t} = \frac{F_1 - F_2}{F_1} \times \frac{365}{T_2 - T_1}$$
其中 $F_1$ 为指数当前持有合约价格，$F_2$ 为次近月合约价格，$T_1, T_2$ 为两合约距到期剩余天数。按基差中位数等分 High Basis 与 Low Basis 组合，月度再平衡：

| 指标 | High Basis - EW | Low Basis - EW | High - Low |
| :--- | ---: | ---: | ---: |
| 年化平均收益 (%) | **4.87** | **-5.17** | **10.04** |
| 年化标准差 (%) | 6.64 | 6.64 | 13.16 |
| t-stat | **4.94** | -5.26 | **5.15** |
| Sharpe | **0.73** | -0.78 | **0.76** |
| 胜率 (% > 0) | 59% | 39% | 60% |

#### （6）商品期货 vs 商品生产商股票（Section 11, 1962/7–2003/12）

按 4 位 SIC 行业代码将 17 个商品与 CRSP 上市公司等权股票指数匹配，结果发现：**商品期货与对应商品生产商股票的月度相关性仅为 0.40**，而后者与 S&P 500 的相关性高达 **0.57**，且累计收益显著落后于商品期货。结论：资源股无法替代商品期货。

### 2.4 局限性与实施假设警示

- **幸存者与选择偏差**：CRB 数据库仅保留仍存续的品种（因流动性枯竭下市的品种未纳入），且多交易所品种仅选流动性最佳交易所，作者认为与股票退市破产偏差性质不同，但仍需在回测中注意。
- **商业周期事后划分**：Table 7 基于 NBER 事后拐点划分，仅具资产配置解释力，不构成可直接交易的实时择时信号。
- **样本期与费用**：全额抵押指数与基差组合均未计入交易滑点与手续费；且样本截止 2004 年底，后续商品金融化（2004–2020s）对相关性与风险溢价的衰减需另行样本外验证。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频（`Ashare_LFT`）
- **迁移判定**：`adapt_needed`（无法直接将商品展期基差公式应用于个股）。
- **核心启示**：论文第 11 节证实 A 股/美股资源板块股票与底层商品相关性仅约 0.40，与大盘相关性更高（0.57），因此以煤炭/有色/化工股替代商品期货对冲通胀效率有限。不过可将本文的**未预期通胀敏感度（PPI/CPI 减短端利率代理）**与**商业周期四阶段状态变量**作为股票行业轮动/风格暴露（如周期 vs 成长）的宏观状态因子。

### 3.2 商品期货 / 股指期货 / 国债期货（`Futures`）
- **迁移分类**：**可直接用于分钟/日频 CTA（及周/月频截面多因子）**；不涉及 L3 逐笔或 500ms 盘口近似问题。
- **商品期货（`native`）**：中国商品期货（SHFE/DCE/CZCE/INE/GFEX）原生具备连续多期限合约，年化展期基差（Carry/Roll Yield）`((F1 - F2)/F1) * (365/(T2 - T1))` 是截面 CTA 最核心的基础因子之一。实盘改造要点：
  1. 替换“最近月”为“主力合约 + 次主力合约”（规避中国市场非主力合约流动性匮乏与交割月限仓）；
  2. 处理品种季节性（农产品、油脂油料、天然气/燃油）及仓单/库存对基差风险溢价的扰动；
  3. 增加成交成本、移仓滑点与波动率倒数加权（替代纯等权）。
- **股指期货（`adapt_needed`）**：IF/IC/IM/IH 的展期基差主要反映分红预期与市场情绪/贴水对冲成本，可参考基差年化公式构造贴水率因子，但需剥离预期成分红（`basis_adj`）。
- **国债期货（`adapt_needed`）**：T/TF/TL/TS 的跨期价差受 CTD 券转换期权与回购利率主导，需结合现券收益率曲线斜率与 carry/roll-down 定义。

### 3.3 高频做市/执行（`hft_maker`）
- 本论文聚焦月度/季度/年际风险溢价与大类资产配置，**不直接提供毫秒级状态变量、撤单或库存控制公式**。仅在大资金跨期移仓执行层面提示：全额抵押组合在月末固定日期展期容易产生可预见的移仓冲击，执行层应分散移仓窗口并结合跨期价差盘口深度控制滑点。

### 3.4 可直接落地的候选因子/信号表达式清单

1. **年化跨期展期基差（Carry / Basis Factor）**：
   `((F1 - F2) / F1) * (365 / (T2 - T1))`（方向 `+1`，做多高基差/深度贴水品种，做空低基差/深度升水品种）。
2. **全额抵押等权商品风险溢价基准（Benchmark EW Excess/Total Return）**：
   `mean_i((F_{i,t}/F_{i,t-1} - 1) + r_{f,t})`（月度再平衡等权组合，作为商品截面策略 Alpha 剥离基准）。
3. **未预期通胀代理暴露（Unexpected Inflation Beta）**：
   `corr_rolling(R_{asset,q}, pi_q - r_{short,q-1})`（跨资产宏观对冲筛选与风险平价通胀维度代理）。
4. **周期阶段条件配置权重（Macro Phase Conditional Weight，仅作概念研究/需实时代理替换）**：
   使用 PMI/工业增加值/信贷脉冲等实时指标近似替换 NBER 事后拐点，识别扩张晚期与衰退早期的商品相对优势区间。
