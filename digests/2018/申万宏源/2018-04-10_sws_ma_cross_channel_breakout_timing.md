---
schema_version: '2.0'
doc_id: gh_qp_sws_ma_channel_timing
title: 技术择时系列报告之二：均线交叉结合通道突破择时研究
source_type: broker_pdf
institution: 申万宏源
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: 技术择时系列报告
authors:
- 丁一
- 宋施怡
report_date: '2018-04-10'
year: '2018'
publish_date: '2018-04-10'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- futures_index
- futures_commodity
- futures_treasury
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- technical_morphology
- cta_trend_momentum
economic_l1:
- momentum_trend
- volatility_higher_moments
economic_l2:
- breakout_technical
- ts_momentum
- range_amplitude
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- '2153325'
source_url: https://github.com/Hugo2046/QuantsPlaybook/tree/master/C-%E6%8B%A9%E6%97%B6%E7%B1%BB/%E5%9D%87%E7%BA%BF%E4%BA%A4%E5%8F%89%E7%BB%93%E5%90%88%E9%80%9A%E9%81%93%E7%AA%81%E7%A0%B4%E6%8B%A9%E6%97%B6%E7%A0%94%E7%A9%B6
digest_rel_path: digests/2018/申万宏源/2018-04-10_sws_ma_cross_channel_breakout_timing.md
abstract: 申万宏源将经典期货系统化趋势策略引入 A 股指数择时，构建“均线交叉识别 + 有限期通道突破确认 + 动态低点跟踪止损 + 止损后有限期高点再进场”完整规则，并将 7 个参数关联压缩至 2 个独立自由度（FastWindow, ExtraPct）。在 2005-01-04 至 2018-03-05 四大宽基（默认 9/3.0%，双边各 0.3% 高费率）上：沪深 300 净值 8.89/年化 17.78%/回撤 -10.39%/夏普 1.24；上证 50 净值 9.75/年化 18.58%/回撤 -9.42%/夏普 1.24；中证 500 净值 25.08/年化 26.59%/回撤 -16.72%/夏普 1.38；中证 1000 净值 54.07/年化 32.62%/回撤 -9.84%/夏普 1.79。统一参数高原（7, 1.0%）在四宽基均稳健。代码审计发现 QuantsPlaybook 复现存在 C_S 符号写反、止损用当日最高价判定、敏感性分析夏普漏乘 √250（放大 15.8 倍至 12.6）、KAMA 分子错用 1 日涨跌及多处参数错配等严重 bug。
---

# 技术择时系列报告之二：均线交叉结合通道突破择时研究

## 1. 元数据与来源说明

| 字段 | 内容 |
| --- | --- |
| 报告标题 | 均线交叉结合通道突破择时研究——技术择时系列报告之二 |
| 机构 / 类型 | 申万宏源证券研究所 / 权益量化 · 量化策略 |
| 署名作者 | 丁一（A0230514070006）；联系人：宋施怡 |
| 报告日期 | `2018-04-10` |
| 库内重叠核验 | 精确匹配 `kb.sqlite` 中 `rpt_2153325`（alias `2153325`，《技术择时系列报告之二：均线交叉结合通道突破择时研究》，2018） |
| 核验源文件路径 | `track_b/QuantsPlaybook/C-择时类/均线交叉结合通道突破择时研究/20180410-申万宏源-均线交叉结合通道突破择时研究.pdf`（38 页） |
| 同目录代码审计 | `20180410-申万宏源-均线交叉结合通道突破择时研究.ipynb`（JoinQuant `jqdata` 脚本，82 cells） |

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 四阶段状态机与双参数关联压缩（默认以多头策略为主）

1. **均线交叉识别（趋势预警）**：快均线 `MA(FastWindow)` 上穿慢均线 `MA(SlowWindow)` 记为金叉（预警上涨）；下穿记为死叉（预警下跌）。
2. **通道突破过滤（确认入场 / 反转出场）**：
   - **PDF 第 2.4 节正文口径**：金叉后 `ChLen` 个交易日内，若价格突破近 `ChLen` 日**最高价之最高者**则买入；死叉后 `ChLen` 日内跌破近 `ChLen` 日**最低价之最低者**则反手卖出；超时则交叉信号失效。
   - **【PDF 内在矛盾】表 5 参数口径**：买入突破价 $= P_{\text{金叉}} \times (1 + \text{ExtraPct})$，卖出突破价 $= P_{\text{死叉}} \times (1 - \text{ExtraPct})$（`ExtraPct=3.0` 实指 **`3.0% = 0.03`**）。
3. **动态跟踪止损（持仓保护）**：持多头时以最近 `TrailWindow` 根 K 线最低价之最低者作为跟踪止损触发价 $\text{TrailLow}_t = \min_{k=0..W-1}(\text{Low}_{t-k})$，跌破则暂时出场。
4. **止损后再进场（趋势延续挽回）**：出场时锁定近 `ReEntryChLen` 根 K 线高点作为再进场阻力位；若在出场后 `ReEntryWindow` 个交易日内向上突破该阻力位则重新买入，超时作废。

**参数关联表（7 参数压缩为 2 个独立参数 `FastWindow`, `ExtraPct`，PDF 表 5）**：

| 参数 | 关联公式 | 默认取值（期货常见） | 高原稳健取值（4.2 节） |
| --- | --- | ---: | ---: |
| `FastWindow` ($F$) | 独立参数 | 9 | 7 |
| `ExtraPct` | 独立参数（百分比） | 3.0% (`0.03`) | 1.0% (`0.01`) |
| `SlowWindow` | $2F$ | 18 | 14 |
| `ChLen` | $F + 3$ | 12 | 10 |
| `TrailWindow` | $F - 1$ | 8 | 6 |
| `ReEntryWindow` | $2F - 3$ | 15 | 11 |
| `ReEntryChLen` | $F + 1$ | 10 | 8 |

### 2.2 报告实证结果核验（2005-01-04 至 2018-03-05，双边各 `0.3%` 即往返 `0.6%` 高费率，$R_f = 4\%$）

#### 沪深 300 消融对比（PDF 表 1–4，`(9, 18)` 参数）
- **简单双均线交叉（无过滤）**：2006 `+103.5%`、2008 `-40.4%`（基准 `-65.9%`），2010–2013 连亏四年，无稳定超额。
- **均线交叉 + 通道过滤（无止损）**：2008 亏幅收窄至 `-5.98%`，2012/2013 转正，但 2016 仍亏 `-13.88%`。
- **均线交叉 + 通道突破 + 动态止损（完整版）**：2008 逆势 **`+3.07%`**，2014 **`+39.07%`**，2015 **`+31.93%`**，2016 仅 `-4.70%`，年度最大回撤均 `<12.5%`。

#### 四大宽基表现汇总（默认参数 `9 / 3.0%`，PDF 第 3 节 & 表 6/8/10/12）
| 指数 | 无费累计收益 | **含费累计收益** | 指数同期收益 | 含费年化 | 最大回撤 | 夏普($R_f=4\%$) | Calmar | 开仓次数 | 均持仓(天) | 按次胜率 | 单次均盈/均亏 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 沪深 300 | 1396.16% | **789.18%** | 306.67% | 17.78% | -10.39% | 1.24 | 1.71 | 93 | 8.8 | 62.30% | 5.40% / -1.33% |
| 上证 50 | 1480.38% | **875.68%** | 245.90% | 18.58% | -9.42% | 1.24 | 1.97 | 80 | 9.46 | 68.75% | 5.70% / -1.70% |
| 中证 500 | 3380.37% | **2408.00%** | 513.43% | 26.59% | -16.72% | 1.38 | 1.59 | 66 | 15.15 | 65.15% | 11.46% / -2.61% |
| **中证 1000** | 7439.76% | **5307.33%** | 570.20% | **32.62%** | **-9.84%** | **1.79** | **3.31** | 57 | 17.0 | **73.68%** | 12.92% / -2.35% |

（注：PDF 表 12 将中证 1000 最大回撤漏印负号为 `9.84%`、表 10/12 平均亏损漏印负号；表 7 震荡期 `2009/8/4-2014/11/19` 区间收益 `40.74%` 对应的年化收益误印为 `70.00%`，实应约 **`6.7%~7.0%`**。）

#### 统一参数高原表现（`FastWindow=7, ExtraPct=1.0%`，PDF p. 25 & 表 14–21）
- 敏感性热力图稳定高原区间：$F \in [6, 12]$，$\text{ExtraPct} \in [1.0\%, 4.0\%]$；超过 `4.0%` 交易次数与夏普单调下降。
- 统一参数 `(7, 1.0%)`：沪深 300 年化 **`17.39%` / 回撤 `-9.6%`**；上证 50 年化 **`16.7%` / 回撤 `-16.6%`**；中证 500 年化 **`25.44%` / 回撤 `-11.62%`**；中证 1000 年化 **`29.99%` / 回撤 `-10.62%`**。

#### 28 个申万一级行业效果分化（PDF 第 6 节，按年化由高到低）
- **最优（趋势强、波动高）**：综合、有色金属、农林牧渔、纺织服装、轻工制造、化工、电子、家用电器。
- **居中**：休闲服务、公用事业、交通运输、传媒、通信、国防军工、计算机。
- **最差（基本面强/均值回归/震荡）**：钢铁、房地产、采掘、食品饮料、银行（几乎全程跑输指数）。

### 2.3 QuantsPlaybook 源码逐行审计（发现严重逻辑与统计 Bug）

1. **【严重 Bug — 出场条件符号写反】Cell 47 `Get_BollChannel_Singal`**：`df['C_S'] = (df['CLOSE'] >= df['LOW']) & df['LAG_CLOSE']` 将 **`<=`** 误写为 **`>=`**！由于收盘价恒 `>=` 滚动最低收盘价，导致死叉后无条件平仓，通道过滤完全失效；且使用 `close` 而非 `high/low` 并将 `N=3` 硬编码。
2. **【严重 Bug — 止损与开仓极值价反向】Cell 64 `Back_Testing.Get_Position`**：
   - 持仓检查止损/死叉突破时，竟取当日 **最高价** `iloc[-1].max()` 判断 `< Trail_Close`（要求**全天最高价都跌破止损线**才出场，严重低估日内下跌与回撤！）；
   - 空仓检查开仓/再进场时，取当日 **最低价** `iloc[-1].min()` 判断 `>= ChLen_Buy`（要求全天最低价都高于突破位）。
3. **【严重统计 Bug — 夏普漏乘 $\sqrt{250}$】Cell 72–73 `Sensitivity_analysis`**：`Sharpe = (Total_Annualized_Returns - 0.04) / np.std(ret.shift(-1) * position[begin_step:])` **漏乘 `np.sqrt(250)`**，输出 Cell 73 夏普高达 **`12.627`**（真实约 `0.80`），放大 `15.81` 倍！
4. **【多处参数/公式/代码缺陷】**：
   - Cell 62 & 72：`ReEntryWindow = 2 * FastWindow`（`=18`），而非 PDF 表 5 的 **`2 * FastWindow - 3`**（`=15`）；
   - Cell 64 `Cal_Fee`：平仓手续费被记在 **`fee_temp[-1]`（前一根 bar）** 上；
   - Cell 64 `Cal_FRAMA`：引用未定义全局变量 `clip`（调用必报 `NameError`）；
   - Cell 37 & 64 `risk_report`：`win_lose = win / lose`、`mean_wine_lose = win_count / lose_count` 计算的是**胜负次数比**而非**均值盈亏比**；`mean_win` 错误除以总交易次数而非盈利次数；
   - Cell 30 `Cal_Slope`：`position = (singal > 1) * 1.02` 异常含 `1.02` 杠杆；
   - Cell 77 `cal_jxbl`（KAMA 自适应均线）：效率系数分子错用 **1 日** `abs(diff)` 而非 **N 日** `abs(close - close.shift(N))`；
   - Notebook 依赖聚宽 `jqdata`，未复现 28 行业回测，末尾还拼接了截断的广发证券 `LLT` 笔记（Cells 78–80）。

---

## 3. 多资产迁移与落地评估

### A 股低频/中频（`Ashare_LFT`）
- **定位**：极为经典的**低换手、小回撤右侧趋势择时系统**，在中小盘（中证 500/1000）与高弹性制造/周期行业表现显著优于银行/食品饮料等稳健消费板块。
- **落地注意**：报告假设双边各 `0.3%`（合计 `0.6%`）极保守费率下仍达 `17%~33%` 年化，迁移至宽基 ETF 时实际成本低一个量级；但**2018 年后样本外需严防结构性震荡磨损**（2016–2017 年在沪深 300 仅 `+2.2%/+2.5%`、中证 500 2017 年 `-1.29%`）。须分别对比“表 5 百分比突破”与“第 2.4 节 ChLen 高低点突破”两种口径，并用 **真实收盘确认（避免盘中极值偷价或滞后）** 重新实现无 bug 回测。

### 商品期货 / 股指期货 / 国债期货（`Futures`）
- **可直接用于分钟/日频 CTA**：**是（原生 CTA 架构）**。报告明确指出本策略脱胎于期货市场经典系统交易方法（默认参数 `9/3%` 即期货常用参数），且仅需 OHLC 日频/分钟频 K 线即可**双向独立运行多空腿**（趋势反转时先平后反手，双边费率仅约 0.5~2bp）。特别适合有色、化工、农产品、黑色等高趋势性商品，以及中证 500/1000 股指期货（IC/IM）与国债期货（T/TL）。
- **可用 500ms 五档快照近似替代 L3**：无需 L3，纯 K 线驱动；实盘中若将止损改为条件触发单，需防范跳空低开滑点。
- **依赖逐笔委托无法直接复现**：无此依赖。

### 高频做市/执行（`hft_maker`）
- **状态变量映射**：`FastWindow=7~9` 日的交叉与通道突破属中低频趋势信号，不适合做毫秒级报价；但可将四态状态机（`空仓观望 / 突破入场持多 / 跟踪止损离场 / 观察再进场`）压缩至 **1m/5m bar**，作为日内趋势检测器与动态止损护栏，在突破确认期暂停逆势做市挂单、触发 `TrailLow` 止损后限时冷却。
- **延迟/撤单/库存控制**：通道确认 + 超时失效机制天然大幅降低假突破导致的频繁反手与撤单率；再进场机制避免震荡洗盘后错失主趋势。

### 可直接落地的候选因子/信号表达式清单
1. `KB_gh_qp_sws_ma_channel_timing_01_MA_CROSS_CHANNEL`：均线交叉 + 限时通道突破确认信号（`Fast=9/7, Slow=2F, ChLen=F+3`）。
2. `KB_gh_qp_sws_ma_channel_timing_02_TRAIL_STOP_LOW`：动态窗口最低价跟踪止损信号（`TrailWindow=F-1`）。
3. `KB_gh_qp_sws_ma_channel_timing_03_REENTRY_BREAKOUT`：止损后限时高点突破再进场信号（`ReEntryChLen=F+1, ReEntryWindow=2F-3`）。
4. `KB_gh_qp_sws_ma_channel_timing_04_FULL_TIMING_SYSTEM`：申万双参数关联完整多头择时状态机系统（推荐 `(7, 1.0%)` 高原参数）。
