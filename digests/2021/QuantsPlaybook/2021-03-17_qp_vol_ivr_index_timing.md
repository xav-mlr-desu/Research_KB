---
schema_version: '2.0'
doc_id: gh_qp_vol_ivr_timing_2021
title: 择时视角下的波动率因子（基于 FF3 特异度 IVR 截面分布剪刀差的沪深 300 择时及代码审计）
source_type: internal_synthesis
institution: QuantsPlaybook
institution_type: independent_research
source_channel: QuantsPlaybook
series: 宽基指数截面因子择时专题
authors:
- Hugo2046 (QuantsPlaybook)
report_date: '2021-03-17'
year: '2021'
publish_date: '2021-03-17'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
- futures_index
applicable_assets:
- equity
- futures_index
- etf_lof
- futures_commodity
migration_matrix:
  cn_equity: native
  futures_commodity: adapt_needed
  futures_index: direct
  futures_treasury: not_applicable
  etf_lof: direct
  convertible_bond: adapt_needed
  options: adapt_needed
research_domain: timing_regime
strategy_tracks:
- crowding_sentiment_timing
- signal_processing_timing
economic_l1:
- volatility_higher_moments
- behavioral_crowding
economic_l2:
- realized_vol_idiosyncratic
- crowding_bubble_risk
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
- fundamental_pit
reproducibility: needs_feature_eng
methodology:
- statistical_econometric
- time_series_signal
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2021/QuantsPlaybook/2021-03-17_qp_vol_ivr_index_timing.md
abstract: 本专题探索将传统横截面选股因子“Fama-French 三因子回归特异度 IVR = 1 - R^2”（过去 21 日个股收益对 MKT/SMB/HML 回归的未解释方差占比）升维聚合为沪深 300 宽基择时信号（2013-01-04 至 2021-03-17）。提出四类信号构造构思：(1) 每日将成分股 IVR 等宽分 5 组，构造头尾数量对数剪刀差 log(MA_N(G5)) - log(MA_N(G1)) 及其慢均线金叉（默认 N=30/M=10 报告年化 13.15%、夏普 0.96、回撤 -23.85%；随机搜索最优 N=31/M=44 年化 15.72%、夏普 1.10）；(2) 快慢双剪刀差交叉（最优年化 11.23%、夏普 0.81）；(3) 头部 G5 均值的 120 日标准分双阈值；(4) 上涨日掩码后 G5 均值 120 日滚动标准差的 15 日斜率择时。逐行代码审计揭露 7 项致命缺陷——包括半年度成分股取期末日造成 6 个月前视偏差、RandomizedSearchCV 默认非时序 3 折交叉验证+全样本内回测严重过拟合、构思二快慢线相减符号颠倒、构思三阈值倒挂 (h=-1, l=2) 且误用旧变量 flag 导致打印出的绩效表与构思一完全雷同！工程落地必须彻底重写。
---

# 择时视角下的波动率因子（基于 FF3 特异度 IVR 截面分布剪刀差的沪深 300 择时及代码审计）

## 1. 元数据与来源说明

- **专题标题**：择时视角下的波动率因子（从横截面选股因子到市场择时信号）
- **作者与来源**：`hugo2046/QuantsPlaybook`（独立量化研究 Notebook，结合聚宽 FF3 特异波动率与扩散指标思路）
- **实证截止日期**：`2021-03-17`（回测区间 `2013-01-04 ~ 2021-03-17`，标的为沪深 300 `000300.XSHG`）
- **本地路径**：`raw_sources/github/track_b/QuantsPlaybook/C-择时类/择时视角下的波动率因子.ipynb`（69 cells）
- **核验口径**：通读全部 69 个 Notebook Cells 代码、Markdown 与全部 HTML 绩效/回撤/交易明细输出表。

---

## 2. 核心思路与四类择时信号构造

### 2.1 底层横截面因子：FF3 特异度（IVR）

对沪深 300 成分股过去 **21 个交易日**日收益率做 Fama-French 三因子滚动 OLS 回归：
$$r_{i,\tau} = \alpha_i + \beta_{\text{MKT},i}\text{MKT}_\tau + \beta_{\text{SMB},i}\text{SMB}_\tau + \beta_{\text{HML},i}\text{HML}_\tau + \varepsilon_{i,\tau}$$
其中 $\text{MKT}$ 为成分股市值加权收益，$\text{SMB}$ 与 $\text{HML}$ 按市值与 $BM = 1/PB$ 的 10 分位首尾市值加权多空构造。定义个股**特异度因子（Idiosyncratic Variance Ratio, IVR）**：
$$\text{IVR}_{i,t} = 1 - R_{i,t}^2 = \frac{\text{SSR}_{i,t}}{\text{SST}_{i,t}} = \frac{\text{IVOL}_{i,t}^2}{\text{VOL}_{i,t}^2}$$
**经济学逻辑**：当全市场系统性恐慌或普跌共振时，个股涨跌高度受公共因子主导（$R^2 \uparrow \Rightarrow \text{IVR} \downarrow$，底部低 IVR 股数量激增）；当市场进入结构性活跃上涨或分化赚钱效应阶段，个股特异度抬升（顶部高 IVR 股占比扩张）。由此可将截面 IVR 分布形态转化为大盘宽基择时扩散信号。

### 2.2 四类择时信号设计（沪深 300，日频纯多/空仓，零费率）

1. **构思一（头尾数量对数剪刀差 + 自身慢均线）**：
   - 每日将成分股 IVR 用 `pd.cut(..., bins=5)` 等宽切为 `G1..G5`，统计最高档数量 $N_{\text{top},t}$ 与最低档数量 $N_{\text{bot},t}$；
   - 定义对数剪刀差 $D_t(N) = \ln(\text{MA}_N(N_{\text{top},t})) - \ln(\text{MA}_N(N_{\text{bot},t}))$，当 $D_t(N) > \text{MA}_M(D_t(N))$ 做多次日沪深 300，否则空仓。
2. **构思二（快慢双剪刀差交叉）**：分别计算周期 $N_{\text{long}}$ 与 $N_{\text{short}}$ 的 $D_t$ 并做差交叉（代码实际方向反写，见审计）。
3. **构思三（高 IVR 组均值 120 日标准分双阈值）**：取每日 G5 组平均 IVR 的 120 日滚动 Z-Score，设计上穿高阈值开仓、下穿低阈值平仓（代码阈值与状态变量均出错）。
4. **构思四（上涨日掩码波动率斜率）**：构造 $s_t = \operatorname{std}_{120}(\mathbb{I}(r_{\text{idx},t}>0)\cdot \overline{\text{IVR}}_{G5,t})$，取 15 日线性回归斜率 $< 0$ 时持仓（仅输出净值图，且作者指出 `2020-09` 后明显失效）。

### 2.3 Notebook 原始报告绩效汇总（2013-01-04 ~ 2021-03-17，含严重样本内偏差！）

| 方案 | 参数口径 | 年化收益率 | 年化波动 | 夏普比率 | 最大回撤 | 交易次数 | 持仓天数 | 次胜率 | 审计可信度 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| 构思一（默认） | `EMA(30)` / `EMA(10)` | `13.15%` | `13.94%` | `0.96` | `-23.85%` | `45` | `1,047` | `57.78%` | 中低（含成分股前视 & 零费率） |
| 构思一（寻优） | `SMA(31)` / `SMA(44)` | `15.72%` | `14.47%` | `1.10` | `-24.75%` | `28` | `1,068` | `60.71%` | **无效（非时序 CV + 样本内过拟合）** |
| 构思二（寻优） | `long=17` / `short=109` | `11.23%` | `14.68%` | `0.81` | `-23.19%` | `23` | `1,078` | `56.52%` | **无效（快慢名反置 + 样本内过拟合）** |
| 构思三（标准分） | `N=120, h=-1, l=2` | `未可靠报告`* | `未可靠报告`* | `未可靠报告`* | `-31.58%` (Cell 58) | `未可靠报告`* | `未可靠报告`* | `未可靠报告`* | **崩溃（阈值倒挂 + 旧变量串台）** |
| 构思四（单向斜率） | `N=120, slope=15` | `未报告` | `未报告` | `未报告` | `未报告` | `未报告` | `未报告` | `未报告` | 仅图展示且 2020-09 后失效 |

*\*注：Cell 57 与 Cell 59 打印出的 `13.15% / 45 次 / -23.85%` 实为构思一的旧变量残留输出，与 Cell 58 真实回撤表 `-31.58%` 矛盾！*

---

## 3. 逐行代码审计（揭露 7 项致命 Bug）

1. **半年度成分股期末前视泄漏（Cell 9 `prepare_data`）**：对每个半年度调仓区间 `[beginDt, endDt]`，调用 `get_index_stocks(symbol, date=endDt)` 使用**期末日期**获取成分股名单再回算整个半年的 `IVR`，引入长达 6 个月的幸存者/新进成分股未来函数！
2. **`RandomizedSearchCV` 非时序交叉验证 + 样本内全量回测（Cells 28 & 39）**：使用默认 `cv=None`（3 折普通 KFold 切分打乱时序验证，甚至用未来样本评估过去），对 100 组参数直接最大化 `calmar + sharpe`，随后在**完全相同的 `2013–2021` 样本上评估 `best_estimator_`**，样本外有效性完全未证！
3. **构思三阈值倒挂 + 旧变量 `flag` 串台（Cells 55–59 & Cell 68）**：
   - Cell 56 调用 `get_pos(signal, -1, 2)` 将开仓高阈值 `h` 设为 `-1`、平仓低阈值 `l` 设为 `2`（$h < l$ 逻辑彻底倒挂！）；
   - Cell 56 与 Cell 68 均误将构思一/二的旧变量 `flag` 传入 `tradeAnalyze(flag, next_ret)`，导致交易明细与回测图买卖点完全张冠李戴；Cell 57 绩效表更因 Cell 乱序执行打印了构思一的 `13.15% / -23.85%` 过期数值。
4. **构思二符号反写与参数约束缺失（Cells 37/40/45）**：代码写 `signal = ((long - short) > 0) * 1` 且未约束 `longperiod > shortperiod`，结果搜出 `longperiod=17, shortperiod=109`（实质把 `long` 当成了快线！），而 Cell 45 画图又把剪刀差反写成 `log_bottom - log_top`。
5. **等宽分箱受单股极值压缩（Cell 13）**：每日对 `[min, max]` 做 `pd.cut(..., bins=5)` 等宽分箱，单日若有 1 只股票 $R^2$ 极端偏低/偏高，会扭曲整截面落入 G1/G5 的股票计数；改为固定绝对阈值（如 `IVR > 0.7` vs `IVR < 0.3`）或截面均值/偏度稳健得多。
6. **交易统计函数两处逻辑错误（Cell 3）**：`get_order_position` 写 `if last_pos:` 把 `0` 当作 `False`，导致所有 `0 → 1` 开仓信号跳过常规分支进入 `else`；`CalcHoldRatio` 对单笔持仓期日收益直接 `.sum()` 而非复利计算；Cell 50 还引用了未定义的 `signal_df['signal']`。
7. **公式笔误与自相矛盾（Cell 0 Markdown）**：先定义特异度为 $1 - R^2$，两段后却错写成“以 $R^2$ 为特异度因子”，且 $SSR = \sum(r_i - \hat{r}_i)$、$SST = \sum(r_i - \bar{r}_i)$ 均遗漏了平方项 $^2$。

---

## 4. 跨资产迁移与工程化改造价值

- **核心思想仍有研究价值，但代码不可直接复用**：横截面个体特异度 $1 - R^2$（等价于市场“去相关性 / 分散度 Dispersion / 吸收比率 Absorption Ratio 的补数”）在量化择时与系统性风险预警中具有扎实经济学根基——系统性崩盘前相关系数飙升导致全市场平均 $1 - R^2$ 骤降（即 Kritzman 吸收比率上升）。
- **面向 `Ashare_LFT` / 股指期货 (`futures_index`: `direct`) 的清洁改造方案**：
  1. 严格使用 `tradeDate` 当日点时成分股计算滚动 21 日平均特异度 $\overline{\text{IVR}}_t = 1 - \overline{R^2}_t$（或基于固定阈值 `IVR > 0.6` 与 `IVR < 0.3` 计数差），弃用脆弱的动态 `pd.cut` 与样本内 `RandomizedSearchCV`；
  2. 改用 **Walk-Forward 样本外滚动验证**并计入股指期货双边费率/滑点，检验其作为**系统性去相关性风险开关（Risk-On / Risk-Off 降仓器）**而非高频全仓择时的真实增量。
- **商品期货 (`futures_commodity`: `adapt_needed`)**：可把全商品池各品种收益对“商品等权总指数 + 板块指数”回归的横截面平均 $1 - R^2$ 用作商品宏观系统性共振度指标，衡量 CTA 品种分散度是否恶化。
