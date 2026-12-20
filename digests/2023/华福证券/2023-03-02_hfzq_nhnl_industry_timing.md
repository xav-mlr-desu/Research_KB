---
schema_version: '2.0'
doc_id: gh_qp_hfzq_nhnl_sentiment
title: 市场情绪指标专题（五）：行业指数顶部和底部信号：净新高占比（(NH-NL)%）
source_type: broker_pdf
institution: 华福证券
institution_type: sellside_broker
source_channel: github_quantsplaybook
series: 市场情绪指标专题（五）
authors:
- 杨升松
report_date: '2023-03-02'
year: '2023'
publish_date: '2023-03-02'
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
- options_equity
migration_matrix:
  cn_equity: native
  futures_commodity: adapt_needed
  futures_index: direct
  futures_treasury: not_applicable
  etf_lof: native
  convertible_bond: adapt_needed
  options: direct
research_domain: timing_regime
strategy_tracks:
- crowding_sentiment_timing
- industry_rotation
- etf_rotation_t0
economic_l1:
- behavioral_crowding
- reversal_mean_reversion
economic_l2:
- crowding_bubble_risk
- extreme_return_reversal
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- time_series_signal
- event_study
kb_status: tier1_verified
external_report_ids:
- '5129367'
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2023/华福证券/2023-03-02_hfzq_nhnl_industry_timing.md
abstract: 华福证券基于锚定效应构建行业级净新高占比指标 (NH-NL)% = (创年度新高个股数 - 创年度新低个股数) / 行业内上市超过1年个股数，采用收盘价对比过去 52 周至 1 周前区间极值（避开最近一周噪音），按成分股数量设定 ±20%/±30%（N≥40）或 ±30%/±40%（N<40）四档情绪阈值，并设计低胜率高盈亏比反转策略（退出极值阈值后次日开盘反向入场，前 5 日极值止损，1 周后未止损上移至成本价，最长持有 30 日）。2010.06–2022.12 科技四行业实证：底部准确率 44%–57%、顶部准确率 23%–33%，但单笔 3% 止损口径下电子/通信/计算机/传媒累计收益分别为 77%/60%/88%/62%（持仓时间占比仅 9%/11%/17%/13%）；四行业复合 2020–2022 累计收益 +81.68%、最大回撤 -15.26%、盈亏比 6.82。逐行审计发现 QuantsPlaybook 代码存在 tradition 标志逻辑反转、上市满 1 年阈值误传 252 自然日、静态成分股前视偏差、plot_nhnl_signal 默认参数必崩 TypeError 及缺失策略回测等问题。
---

# 市场情绪指标专题（五）：行业指数顶部和底部信号：净新高占比（(NH-NL)%）

## 1. 元数据与原件/代码溯源

- **报告标题**：市场情绪指标专题（五）——行业指数顶部和底部信号：净新高占比（`(NH-NL)%`）
- **作者与执业编号**：杨升松（S0210520030001）
- **机构与类型**：华福证券（`sellside_broker`）
- **报告日期**：`2023-03-02`
- **知识库历史映射**：`external_report_ids: ["5129367"]`（对应 `kb.sqlite` 中 `rpt_5129367`，`tier2_structured_mined`）
- **原件 PDF 路径**：`raw_sources/github/track_b/QuantsPlaybook/C-择时类/行业指数顶部和底部信号/华福证券-市场情绪指标专题（五）：行业指数顶部和底部信号，净新高占比（（NH~NL）%）-230302.pdf`（共 35 页）
- **同目录代码文件**：`scr/core.py`（178 行）、`scr/load_data.py`（44 行）、`行业指数顶部和底部信号.ipynb`（20 cells）、`README.md`、`requirements.txt`
- **核验方式**：PDF 全文 `pdftotext` 提取 + 第 1、6–7、33–34 页（封面、公式阈值规则、科技四行业总表与说明）图像核验 + 全部 `.py`/`.ipynb` 逐行审计

## 2. 核心逻辑与精确数学公式

### 2.1 锚定效应与行业归一化指标 `(NH-NL)%`

2020 年以来 A 股 28 个中信一级行业 4 年滚动估值分位数的截面标准差显著抬升（图 1–2），行业分化加剧，急需跨规模可比的行业顶底情绪指标。定义：

$$(\mathrm{NH}-\mathrm{NL})\%_{k,t} = \frac{NH_{k,t} - NL_{k,t}}{N_{k,t}} \in [-1, 1]$$

- **创年度新高/新低口径（两个关键区别）**：
  1. 采用**收盘价 `close`**（而非日内 `high`/`low`）；
  2. 对比窗口为**过去 52 周至 1 周前**（$T_{1\text{--}52}$，即滞后 5 个交易日，剔除最近 1 周极值噪音）：
     $$NH_{k,t} = \sum_{i \in k,\ \text{listed}>1\text{y}} \mathbb{I}\!\left(C_{i,t} > \max_{\tau \in [t-260,\,t-5]} C_{i,\tau}\right)$$
     $$NL_{k,t} = \sum_{i \in k,\ \text{listed}>1\text{y}} \mathbb{I}\!\left(C_{i,t} < \min_{\tau \in [t-260,\,t-5]} C_{i,\tau}\right)$$
- **分母 $N_{k,t}$**：行业 $k$ 内部上市超过 1 年的个股数（剔除规模差异，如机械近 500 只 vs 煤炭仅 36 只）。

### 2.2 四档静态情绪阈值（未经参数优化）

| 情绪状态 | 常规行业（$N_{k,t} \ge 40$） | 小行业（$N_{k,t} < 40$） |
| :--- | :---: | :---: |
| 贪婪（顶部预警） | $\ge +30\%$ | $\ge +40\%$ |
| 乐观 | $[+20\%,\, +30\%)$ | $[+30\%,\, +40\%)$ |
| 正常区间 | $(-20\%,\, +20\%)$ | $(-30\%,\, +30\%)$ |
| 悲观 | $(-30\%,\, -20\%]$ | $(-40\%,\, -30\%]$ |
| 恐惧（底部预警） | $\le -30\%$ | $\le -40\%$ |

### 2.3 低胜率高盈亏比简单反转策略规则（第 2.3 节）

- **做空（顶部反转）**：指标触发“贪婪”后进入关注状态；**首次回归阈值内当日**发出信号，**下一交易日开盘做空**；初始止损设为**前一周（5 个交易日）区间最高点**；入场 1 周后若未止损则将止损位移至**成本价**（保本止损）；否则持有 **30 个交易日**后以收盘价平仓。
- **做多（底部反转）**：对称处理（触发“恐惧”后关注，首次回到阈值内次日开盘做多，初始止损为前 5 日区间最低点，1 周后保本移损，最长持有 30 日收盘平仓）。
- **止损口径提醒（第 8 节）**：报告使用**收盘价止损**而非盘中 one-touch 止损，因此单笔实际亏损偶有超过名义止损比例（如 1%/3%）。

## 3. 实证指标与复现代码逐行审计

### 3.1 原研报核验：科技板块四行业回测（`2010/06/29 – 2022/12/31`，中信一级）

#### （1）指标顶底提示准确率与单笔 3% 止损累计收益

| 中信一级行业（代码） | 恐慌提示次数 / 底部准确率 | 贪婪提示次数 / 顶部准确率 | 持仓时间占比 | 单笔 3% 止损全样本累计收益（最大回撤） | 单笔 1% 止损说明 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| 电子（`CI005025.WI`） | 18 次 / 8 次（**44%**） | 11 次 / 3 次（**27%**） | 9% | **77%**（-15.35%，23.19×/5×） | 24%（-5.32%） |
| 通信（`CI005026.WI`） | 21 次 / 12 次（**57%**） | 12 次 / 4 次（**33%**） | 11% | **60%**（-20.25%，20×/7×） | 20%（-7%） |
| 计算机（`CI005027.WI`） | 25 次 / 14 次（**56%**）\* | 21 次 / 7 次（**33%**） | 17% | **88%**（-23.29%，24×/8×） | 24%（-8%） |
| 传媒 | 28 次 / 13 次（**46%**） | 13 次 / 3 次（**23%**） | 13% | **62%**（-21%，20×/6.8×） | 未单独列示 |

\* **PDF 内部勘误**：计算机 P21 写 `14/25 = 56%`，P22 总结段误写 `63%`；电子 P08 误将“阶段性顶部”印作“阶段性底部”；计算机 P26 写 `24 倍` 单笔止损却同时写 3% 止损累计收益 `88%`（复利口径差异）。另注：2015 大牛市顶部与 2018 大熊市底部均易偏早触发，但 2018 以来通信 9 次恐慌中 8 次为阶段性底部（最大回撤仅 3%）。

#### （2）分时间段策略复合表现（图 36，多空单笔 3% 止损口径）

| 统计区间 | 电子 | 通信 | 计算机 | 传媒 | 科技四行业复合收益（回撤） | 盈亏比 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `2010.6.29–2015.12.31` | +17.18% (-15.35%) | +21.97% (-20.25%) | +11.38% (-23.29%) | +55.86% (-18.93%) | **+109.31%** (-40.46%) | 3.97 |
| `2016.1.1–2019.12.31` | +28.13% (-9.18%) | +14.81% (-6.46%) | +29.51% (-5.01%) | +3.63% (-19.82%) | **+90.09%** (-20.66%) | 3.67 |
| `2020.1.1–2022.12.31` | +17.68% (-4.94%) | +14.44% (-0.29%) | +30.31% (-7.15%) | +6.35% (-3.98%) | **+81.68%** (-15.26%) | **6.82** |

（资金占用仅 9%–17%，定位为**指数增强叠加工具**或**期权买方信号**——报告第 8 节特别指出：用同等止损金额买 1M/3M 看跌期权可把部分“提前摸顶”的失败空单转为盈利。）

### 3.2 社区复现代码逐行审计（`scr/core.py`、`load_data.py` & `.ipynb`）

| 文件 / 位置 | Bug 严重度 | 代码实际行为 | 与 PDF 原文偏差 / 后果 |
| :--- | :---: | :--- | :--- |
| `scr/core.py` L80–83 `calc_industry_nhnl` | **致命（布尔反转）** | `if tradition: h_field, l_field = "close", "close"` | 与 docstring 完全相反！Notebook 传 `tradition=False` 时实际跑的是传统 **`high`/`low`** 而非研报要求的 `close` |
| `scr/load_data.py` L26–28 | **严重** | `values=["low", "high"]` 未加载 `close` | 即使修正 `tradition=True`，调用 `pivot_price["close"]` 也会立即抛 `KeyError` |
| `Notebook Cell 4 & Cell 14` | **严重（量纲混用）** | `get_ind_overthreshold_num(..., limit=252)` | 函数按 `(period - ipo_date).days` 计算**自然日**，却传入交易日常数 `252` 而非 **`365`**，将上市仅约 8.3 个月的新股误计入分母！ |
| `scr/core.py` L138 `plot_nhnl_signal` | **致命（必崩）** | `if cons_num > 40 or cons_num is None:` | 顺序错误！使用默认值 `cons_num=None` 调用时必崩 `TypeError`；且 `cons_num == 40` 落入 `"other"` 分支（原文为 `< 40`） |
| `scr/core.py` L36 `find_stage_stock` | 中等 | 使用 `ge`/`le`（$\ge / \le$）且 `rolling(260)` 无 `min_periods` | 涨跌停横盘持平前高会被误计；滚动窗口遇停牌 `NaN` 整窗缺失（未作停牌前填充或 `min_periods`） |
| `Notebook Cell 6` & 整体范围 | 中等 | 固定 `2023-03-03` **申万一级**静态成分股回溯 2013–2023；未实现策略回测 | 存在幸存者与行业变更前视偏差（作者已作文字提示），且行业口径与原文（中信一级）不一致，未含 5 日止损/保本/30 日平仓回测 |

## 4. 跨资产与商品/股指/国债期货及 HFT 迁移评估

- **A 股低频/中频 & 行业 ETF（`Ashare_LFT`）**：
  - **native 级别极佳情绪择时叠加器**：可直接在全市场与各申万/中信一级行业（以及对应行业 ETF：芯片、5G、计算机、传媒）上部署，**必须使用 PIT 历史行业成分股**、修正 `close` 口径与 `365` 自然日上市过滤，并可进一步结合 4 年滚动估值分位数（>50% 仅做空，<50% 仅做多）过滤 2015/2018 单边行情里的早发假信号。
- **期权与股指期货（`Options` / `Futures`）**：
  - **股指期货（`direct`）**：将宽基成分股（沪深 300 / 中证 500 / 中证 1000）实时 `(NH-NL)%` 映射到 `IF`/`IC`/`IM` 极值反转，低资金占用（<17%）非常适宜叠加主趋势 CTA。
  - **期权（`direct`，强烈推荐）**：正如报告第 8 节所强调，该信号呈典型**“低胜率（23%–44% 摸顶）+ 高盈亏比（3.67–6.82）”**特征——天然匹配**买方期权结构**（在 `(NH-NL)%` 退出 ±30% 时以固定风险预算买入 1M–3M 虚值看跌/看涨期权，彻底避免收盘价止损跳空穿仓及双顶提前扫损）。
- **商品期货（`Futures Commodity`）**：
  - **需改造（`adapt_needed`）**：单一商品无成分股集合，无法直接算“个股占比”；但可迁移为 **① 板块级宽度 `(NH-NL)%`**（如黑色系、有色金属、能化、农产品板块内主力合约创 250 日新高/新低净占比）；或 **② 单品种跨合约/多周期宽度**（同一品种 15m/60m/日线/不同交割月创新高比例），用于识别板块拥挤过热顶部与恐慌出清底部。**国债期货（`not_applicable`）**横截面极小，不适用。
- **高频做市/执行（`hft_maker`）**：
  - **无逐笔依赖，但逻辑可抽象为“横截面市场宽度拥挤度（Intraday Breadth Thrust）”**：在指数 ETF/股指期货做市中，用 500ms/1m 实时统计成分股创日内（或滚动 60m）新高减新低占比。当盘中 `(NH-NL)%` 跌破 `-50%` 随后快速回抽时，预示恐慌抛压短期衰竭、可能引发指数快速反抽，此时做市商应提前降低主动卖空偏置、适度保护空头库存；反之若处于 `+50%` 以上高温钝化，警惕突然跳水穿价。

## 5. 衍生因子/模型卡片清单

已写入 `raw_sources/github/staging/wave_g8_d.jsonl`（共 **3 张**卡片）：

1. `KB_gh_qp_hfzq_nhnl_sentiment_01_IND_NHNL_PCT`：行业净新高占比 `(NH-NL)%` 原始情绪指标（`behavioral_crowding/crowding_bubble_risk`，`direction: 0`）
2. `KB_gh_qp_hfzq_nhnl_sentiment_02_NHNL_REV_SIGNAL`：净新高占比极值回归反转择时信号（`reversal_mean_reversion/extreme_return_reversal`，`direction: -1`）
3. `KB_gh_qp_hfzq_nhnl_sentiment_03_NHNL_STOP_BREAKEVEN`：5 日极值初始止损 + 一周保本移损 + 30 日退出风控规则（`reversal_mean_reversion/extreme_return_reversal`，`direction: 0`）
