---
schema_version: '2.0'
doc_id: verdad_countercyclical_allocation
title: 'Countercyclical Investing: Foundations of a Cycle-Driven Approach to Asset Allocation'
source_type: academic_paper
institution: Verdad
institution_type: buy_side_quant
source_channel: Verdad White Paper
series: White Paper
authors:
- Dan Rasmussen
- Graham Infinger
- Greg Obenshain
- Denis O'Leary
- Karl Schulz
- Igor Vasilachi
report_date: '2021-04-09'
year: '2021'
publish_date: '2021-04-09'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- equity
- rates_bond
- credit_bond
- futures_commodity
applicable_assets:
- multi_asset
- equity
- etf_lof
- rates_bond
- credit_bond
- futures_index
- futures_treasury
- futures_commodity
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: adapt_needed
  futures_index: adapt_needed
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: asset_allocation_fof
strategy_tracks:
- macro_cycle_clock
- cta_trend_momentum
- allweather_risk_parity
- cs_multifactor
economic_l1:
- macro_cross_asset
- momentum_trend
- valuation_carry_term
economic_l2:
- growth_inflation_credit
- rates_yield_curve_carry
- ts_momentum
- equity_valuation_ep_bp
input_freq: daily
holding_horizon: long_term
data_tiers:
- rates_macro_indicators
- price_daily_ohlcv
- fundamental_pit
reproducibility: ready_formula
methodology:
- time_series_signal
- closed_form_formula
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- VERDAD:COUNTERCYCLICAL_INVESTING
source_url: https://verdadcap.com/featured-thinking
digest_rel_path: digests/2021/Verdad/2021-04-09_verdad_countercyclical_allocation.md
abstract: 报告构建了一套极简可复现的“逆周期资产配置（Countercyclical Investing）”框架，融合三大支柱：（1）基于 10 年滚动中位数阈值的高收益债信用利差（区分危机/复苏增长期）与美债 10Y-1Y 收益率曲线斜率（在窄利差期区分通胀期与放缓期）的逆周期商业周期指标；（2）面向增长/通胀/放缓三类宏观状态的预设资产篮子（S&P 500、小盘价值、黄金、投资级债券与 10Y 美债）；（3）对 S&P 500 与黄金施加“连续 5 日低于 200 日均线则切换至 10Y 美债”的时序趋势过滤。在 1970–2020 年美国无成本季度再平衡回测中，策略实现年化收益 15.8%、夏普 0.82、最大回撤 -15%（对比 60/40 的 10.0% / 0.41 / -27% 与 S&P 500 的 10.7% / 0.36 / -46%），50 年内无“失落十年”；在 2020 年 COVID-19 样本外阶段实现 +26.2% / -18% 最大回撤；欧洲复制（1998–2020）亦录得 8.5% / 0.51 / -17%（对比 MSCI Europe 3.5% / 0.10 / -53%）。同时需高度警惕回测未扣交易成本、使用理论小盘价值因子及部分口径偏差。
---

# Countercyclical Investing: Foundations of a Cycle-Driven Approach to Asset Allocation

## 1. 元数据与来源说明

- **标题**：Countercyclical Investing: Foundations of a Cycle-Driven Approach to Asset Allocation
- **作者**：Dan Rasmussen（主笔），with Graham Infinger、Greg Obenshain、Denis O'Leary、Karl Schulz、Igor Vasilachi（p.1 封面核验）
- **机构归属**：`Verdad`（Verdad Advisers, LP, Boston，`buy_side_quant`）
- **版本与日期**：PDF 封面与文末免责声明均未印刷发布日期，PDF 元数据 `creationDate` / `modDate` 为 **`2021-04-09`**（共 50 页；`report_date` 按元数据核定为 `2021-04-09`）
- **来源链接**：<https://verdadcap.com/featured-thinking>
- **外部编号**：`VERDAD:COUNTERCYCLICAL_INVESTING`
- **核验方式**：由于该 PDF 系 PowerPoint 导出、常规文本提取每页仅 ~125 字符，本次已用 `fitz` 高清渲染关键页（pp. 1, 4, 12, 13, 16–22, 24–26, 30–31, 33–38, 42, 45）并逐页人工视觉读取全部核心规则、表格与图表数值。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 商业周期双指标与三状态判别规则（pp.16–18, 24–25）

借鉴 Fama & French (1992) 的债市风险因子（违约利差与期限斜率），构建两个因果滚动 **10 年（trailing 10-year）中位数**阈值的状态信号：

1. **第一层：高收益债信用利差（High-Yield Spread, $HY_t$）**  
   定义为低评级企业债收益率与同期限美国国债即期利率之差。当利差**高于**过去 10 年中位数 $\mathrm{Med}_{10\mathrm{Y}}(HY)$ 时，判定市场定价悲观/处于危机或衰退底部（逆周期加仓风险资产与小盘价值股）。
2. **第二层：收益率曲线斜率（Yield Curve Slope, $SL_t = y_{10\mathrm{Y},t} - y_{1\mathrm{Y},t}$）**  
   仅当信用利差**收窄（低于 10 年中位数）**时启用，用于区分“增长放缓+通胀上行（象限 3）”与“增长放缓+通胀下行（象限 4）”：
   - 曲线平坦（$SL_t < \mathrm{Med}_{10\mathrm{Y}}(SL)$）→ 预期通胀上升，利于黄金与商品；
   - 曲线陡峭（$SL_t \ge \mathrm{Med}_{10\mathrm{Y}}(SL)$）→ 预期通胀回落，利于固收债券。

$$\mathrm{State}_t = \begin{cases} \text{Growth}, & HY_t > \mathrm{Med}_{10\mathrm{Y}}(HY) \\ \text{Inflation}, & HY_t \le \mathrm{Med}_{10\mathrm{Y}}(HY) \;\land\; SL_t < \mathrm{Med}_{10\mathrm{Y}}(SL) \\ \text{Slowdown}, & HY_t \le \mathrm{Med}_{10\mathrm{Y}}(HY) \;\land\; SL_t \ge \mathrm{Med}_{10\mathrm{Y}}(SL) \end{cases}$$

### 2.2 三状态目标资产权重（pp.24–25, Fig. 15）

| 宏观状态 | 触发条件 | 基础目标权重 | 趋势过滤资产 |
|---|---|---|---|
| **Growth（增长/危机逆周期）** | `HY Spread > 10Y Median` | S&P 500 **50%** + Small Value **40%** + Gold **10%** | S&P 500、Gold |
| **Inflation（通胀期）** | `HY ≤ 10Y Median` 且 `10Y-1Y < 10Y Median` | S&P 500 **50%** + Gold **40%** + Small Value **10%** | S&P 500、Gold |
| **Slowdown（放缓期）** | `HY ≤ 10Y Median` 且 `10Y-1Y ≥ 10Y Median` | Dow Jones IG Bonds **50%** + 10Y US Treasuries **40%** + Small Value **10%** | 无 |

**历史平均实际持仓权重（1970–2020，经 200DMA 切换后，Fig. 16 p.26）**：S&P 500 **30%***、Small Value **25%**、10Y Treasuries **25%***、Dow Jones IG Bonds **10%**、Gold **10%***（*注：带星号项受趋势过滤影响*）。

### 2.3 200 日均线五日确认趋势过滤规则（pp.19, 25）

仅对目标组合中的 **S&P 500** 与 **Gold** 独立施加滞回趋势开关，防短期负向增长冲击与正向通胀冲击：

- 设 $P_{i,t}$ 为资产 $i \in \{\text{S\&P 500}, \text{Gold}\}$ 当日收盘价，$\mathrm{SMA}_{200}(P_i)_t = \frac{1}{200}\sum_{k=0}^{199} P_{i,t-k}$。
- **风险关闭（Risk-off）**：当 $P_{i,\tau} < \mathrm{SMA}_{200}(P_i)_\tau$ **连续 5 个交易日**成立时，卖出该资产权重并全额转投 **10Y US Treasuries**。
- **风险开启（Risk-on）**：当 $P_{i,\tau} > \mathrm{SMA}_{200}(P_i)_\tau$ **连续 5 个交易日**成立时，卖出对应 10Y US Treasuries 并恢复持有该资产。
- **再平衡频率**：宏观周期切换按**季度（quarterly）**再平衡，趋势过滤按**日频（daily）**执行。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 周期指标与趋势过滤的前瞻预测力（1970–2020，原文表格精确值）

**Figure 6（p.17）**：3 个月前瞻指标按 High-Yield Spread 分组：
- Wide（>10Y 中位数）：实际 GDP 增速变化 **+0.16%**，Small Value **+6.3%**，S&P 500 **+3.2%**。
- Tight（<10Y 中位数）：实际 GDP 增速变化 **-0.09%**，Small Value **+1.9%**，S&P 500 **+2.5%**。

**Figure 7（p.18）**：窄利差下，3 个月前瞻指标按 Yield Curve Slope 分组：
- Flat（<10Y 中位数）：通胀变化 **+0.14%**，Gold **+2.4%**，IG Bonds **+1.2%**。
- Steep（>10Y 中位数）：通胀变化 **-0.01%**，Gold **+0.7%**，IG Bonds **+2.3%**。

**Figure 8 & 12（pp.19, 21）**：3 个月前瞻表现按价格相对 200DMA 分组：
- S&P 500 > 200DMA：S&P 500 **+3.1%**，GDP **+0.8%**，10Y UST **+1.6%**（低于 200DMA：**+2.0%** / **+0.3%** / **+2.4%**）。
- Gold > 200DMA：Gold **+4.2%**，Inflation **+1.1%**，10Y UST **+1.2%**（低于 200DMA：**+0.0%** / **+0.8%** / **+2.6%**）。

**均线参数稳健性（S&P 500 单资产趋势过滤 1970–2020，Fig. 9 p.20）**：未过滤（10.7% / -55%）、60DMA（12.0% / -20%）、**120DMA（12.5% / -33%）**、200DMA（12.2% / -33%）、250DMA（12.1% / -33%）。黄金 200DMA（Fig. 13 p.22）将全周期年化自 **8.1%** 提升至 **12.7%**（+4.6%），最大回撤自 **-70%** 收窄至 **-43%**。

**危机期 S&P 500 趋势过滤回撤对比（Fig. 11 p.21）**：COVID-19（-34% → -22%）、2008 GFC（-55% → -18%）、Dot-Com（-47% → -17%）、1990s（-19% → -13%）、Black Monday（-33% → -33%，暴跌太快失效）、1970s（-45% → -20%）。

### 3.2 美国主回测、分年代对比与归因分解（1970–2020，原文表格精确值）

**Figure 1 / 19（pp.4, 31）全周期表现对比（季度再平衡，未扣交易成本）**：

| 指标 | Countercyclical Investing | 60/40 Portfolio | S&P 500 |
|---|---:|---:|---:|
| Total Period Return (年化) | **15.8%** | 10.0% | 10.7% |
| Sharpe Ratio | **0.82** | 0.41 | 0.36 |
| Max. Drawdown | **-15%** | -27% | -46% |
| $100 invested in 1970 | **$176,000** | $13,000 | $18,000 |

**分年代年化总收益（Fig. 18 p.30）**：1970s（16.4% vs 60/40 6.5% / S&P 5.8% / CPI 7.4%）、1980s（24.7% vs 16.2% / 17.5%）、1990s（12.6% vs 14.3% / 18.2%）、2000s（12.5% vs 2.7% / -0.9%）、2010s 含 2020（13.3% vs 10.8% / 13.9%）。

**上下行捕获与滚动胜率（Fig. 22–23 p.33）**：相对 S&P 500 上行捕获 **88%**、下行捕获仅 **22%**（相对 60/40 为 **119% / 43%**）；滚动跑赢 S&P 500 比例：1Y **55%**、3Y **65%**（注：正文写 67%，表格印 65%）、5Y **72%**、10Y **85%**。

**三支柱绩效归因（vs 60/40，Fig. 26 p.35）**：

| 叠加层 | 总年化收益 | 收益贡献 | 夏普比率 | 夏普贡献 | 最大回撤 | 回撤贡献 |
|---|---:|---:|---:|---:|---:|---:|
| 60/40 基准 | 10.0% | — | 0.41 | — | -27% | — |
| + 预设组合结构 (Portfolio) | 11.9% | +1.9% | 0.62 | +0.22 | -11% | +16% |
| + 商业周期切换 (Cycle Variables) | 13.9% | +2.0% | 0.58 | -0.04 | -41% | -29% |
| + 趋势过滤 (Trend-following) | **15.8%** | +1.9% | **0.82** | +0.23 | **-15%** | +26% |
| **合计 vs 60/40** | — | **+5.7%** | — | **+0.41** | — | **+13%** |

*(要点：纯商业周期逆周期切换单用会把最大回撤放大至 **-41%**，必须与趋势过滤结合才能把回撤压回 **-15%**！)*

### 3.3 容量替代、欧洲复制与 COVID-19 案例（pp.36–38, 42）

- **小盘价值容量替代（Fig. 27 p.37）**：将 40%/10% 小盘价值替换为中盘价值（Mid Value），年化 **15.7%**、夏普 **0.81**、回撤 **-13%**（几无损耗，极大扩容；大盘价值为 14.3% / 0.76 / -16%）。原报告提示小盘价值在美股约 **$200M** 以上即开始出现执行衰减。
- **欧洲复制（1998–2020，Fig. 29 p.38）**：EU 逆周期年化 **8.5%**、夏普 **0.51**、回撤 **-17%**（对比 60/40 的 4.4% / 0.15 / -34% 与 MSCI Europe 的 3.5% / 0.10 / -53%）。但 Fig. 28 承认 EU 与 US 指标高度相关（HY 利差 0.86，10Y 国债 0.97，股票 0.94–0.98），**并非完全独立的样本外验证**。
- **COVID-19（2019-12-31 至 2020-12-31，Fig. 31 p.42）**：策略 **+26.2%**、最大回撤 **-18%**（对比 S&P 500 +16.2% / -34%，60/40 +14.7% / -23%）；2020 年 3 月底 HY 利差飙至 8.7%（10 年中位数 4.7% 的近 2 倍），触发 Growth 组合，6 月 2 日 S&P 500 重新站上 200DMA 满 5 日回归 90% 权益。

### 3.4 审计警示与原文瑕疵

1. **零交易成本与高换手（pp.4, 31, 36）**：所有回测**未扣除任何交易成本/滑点/税费**。作者估算季度周期再平衡年化换手约 **50%**，叠加日频 200DMA 趋势开关后年化换手升至 **70%**（且遇到震荡市可能频繁“打脸”切换）。
2. **欧债夏普口径错误（p.38 Fig. 29 脚注）**：欧洲复制回报为 **EUR 计价且未做汇率对冲**，却采用 **10 年期美国国债收益率**作为无风险利率计算夏普比率，货币口径不匹配。
3. **小盘价值不可直接投资（p.36–37）**：历史回测使用学术 Fama-French Small Value 因子组合（不含交易冲击与借贷成本）；且 1970–2020 年美国 10Y 利率自 1981 年高点长期下行，赋予债券及 200DMA→10Y UST 避险切换显著的宏观顺风。
4. **文本-表格轻微矛盾**：p.33 正文写滚动 3 年胜率 **67%**，同页 Fig. 23 表格印 **65%**；Fig. 26 总超额贡献 `5.7%` 与 `15.8%-10.0%=5.8%` 存在 0.1% 四舍五入差异。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Ashare_LFT（A 股低频 / ETF 大类配置）** | `direct`（ETF 版） / `adapt_needed`（信用利差口径） | 股票宽基、黄金 ETF、国债 ETF、中证红利/小盘价值（或国证 2000/微盘价值代理）、国债期限利差（10Y-1Y）均可直接从日频公开行情与中债曲线获取；国内高收益信用利差可替代为 **AA-/AA 级产业债/中票信用利差**（但样本始于 ~2008 年，10 年滚动窗口前期数据不足，建议改用 5Y/扩张窗口中位数或历史分位数）。 | **高优先级宏观底仓框架**：(1) 本报告最重要的洞见在 **Fig. 26**：单靠逆周期抄底信用利差会把回撤放大到 **-41%**，必须绑定**股/金 200DMA 趋势过滤**作为止损闸门；(2) 在国内配置实盘中，用 `沪深300/中证500 + 黄金ETF + 国债/政金债ETF + 小盘价值/红利低波` 构建三状态 ETF 轮动底仓；(3) 对 5 日确认规则做 3–10 日滞回带与月频/双周频降频测试，严控实盘换手成本。 |
| **Futures（国债 / 股指 / 商品期货）** | `direct`（国债期货）/ `adapt_needed`（股指&商品） | 直接使用中债 `10Y-1Y` 利差、信用利差代理及股指/黄金主力连续合约收盘价；零高频依赖。 | 可直接将 **“信用利差 × 曲线斜率”三象限状态机**用作多策略组合（CTA / 宏观 / 股指期权）的顶层风险预算权重器，并将黄金（AU）与股指（IF/IC/IM）的 `200DMA ± 5日确认` 趋势开关作为慢速基准信号；需验证国内国债期货（T/TL）在 `2020–2025` 低利率环境下的避险弹性与贴水成本。 |
| **hft_maker（高频做市）** | `not_applicable` | 长周期宏观资产配置与高频做市无直接映射。 | 不适用。 |
