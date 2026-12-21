---
schema_version: '2.0'
doc_id: gh_qp_guosen_sentiment_index_timing
title: 量化择时系列报告之二：国信投资者情绪指数择时模型
source_type: broker_pdf
institution: 国信证券
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: 量化择时系列报告之二
authors:
- 李忠谦
- 林晓明
report_date: '2014-08-04'
year: '2014'
publish_date: '2014-08-04'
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
migration_matrix:
  cn_equity: native
  futures_commodity: adapt_needed
  futures_index: direct
  futures_treasury: not_applicable
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- crowding_sentiment_timing
- industry_rotation
economic_l1:
- behavioral_crowding
economic_l2:
- herding_attention_noise
input_freq: weekly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
- time_series_signal
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/Hugo2046/QuantsPlaybook/tree/master/C-%E6%8B%A9%E6%97%B6%E7%B1%BB/%E6%8A%95%E8%B5%84%E8%80%85%E6%83%85%E7%BB%AA%E6%8C%87%E6%95%B0%E6%8B%A9%E6%97%B6%E6%A8%A1%E5%9E%8B
digest_rel_path: digests/2014/国信证券/2014-08-04_guosen_investor_sentiment_index_timing.md
abstract: 国信证券借鉴 A.D. Persaud 风险偏好指数（Risk Appetite Index），计算 28 个申万一级行业周收益率与其相对沪深 300 的 100 周滚动 Beta 系数的截面 Spearman 秩相关系数，经单侧显著性检验（n=28，α=0.05，临界值 0.317）构建国信投资者情绪指数 GSISI = 100·ρ_s^α。当高 Beta 行业领涨（GSISI ≥ 31.7）代表乐观情绪上扬，反之（GSISI ≤ -31.7）代表悲观蔓延。择时状态机要求连续两次同向显著信号确认翻转（中间中性周不打断，若出现反向显著信号则重置警示起点）。2004-12-10 至 2014-08-01 沪深 300 共发出 18 次多空信号（平均约 27 周一次），已闭合 17 笔中胜率 82.35%（14/17），最大单次亏损 -11.23%、最大单次盈利 +449.62%；但复算表 3 逐笔复利总收益为 2758.88%（年化 43.24%），低于正文宣称的 3536.14%。同目录代码审计发现严重偏差：calc_gsisi 将 pct_change(5) 喂入内部自带收益率差分的 talib.BETA 导致计算失真，且 bt_strategy.py 将状态机错写为“连续两交易日”并改为纯多头，BackTestTemplate 含 TradeRecord 奇偶反转与重复判空 bug。
---

# 量化择时系列报告之二：国信投资者情绪指数择时模型

## 1. 元数据与来源说明

| 字段 | 内容 |
| --- | --- |
| 报告标题 | 量化择时系列报告之二：国信投资者情绪指数择时模型 |
| 机构 / 类型 | 国信证券（深度报告 · 金融工程 · 数量化投资） |
| 署名作者 | 李忠谦（S0980514070001）、林晓明（S0980512020001） |
| 报告日期 | `2014-08-04`（PDF 共 13 页；第 4、5、7、8 页嵌入公式经 PNG 视觉核验） |
| 理论来源 | A. D. Persaud 货币市场风险偏好指数（Risk Appetite Index） |
| 库内重叠核验 | `kb.sqlite` 无重叠记录（`external_report_ids: []`） |
| 核验源文件路径 | `track_b/QuantsPlaybook/C-择时类/投资者情绪指数择时模型/20140804_国信证券_量化择时系列报告之二：国信投资者情绪指数择时模型.pdf` |
| 同目录代码审计 | `投资者情绪指数择时模型.ipynb`、`scr/LoadExcel.py`、`scr/__init__.py`、`data/data.xlsx`（申万 31 个一级行业与沪深 300 日频 `2014-01-02 至 2023-01-10`）、以及跨目录模板 `hugos_toolkit/BackTestTemplate/{bt_strategy.py, backtest_engine.py}` |

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 国信投资者情绪指数（GSISI）构建

1. **行业周度收益率与滚动 Beta**：
   - 标的池：28 个申万一级行业指数（2014 版分类，表 1）；基准：沪深 300 指数。
   - 移动时间窗：过去 **100 周**周收益率序列，按 CAPM（式 1.1，$E(R_i) - R_f = \beta_i(E(R_m) - R_f)$）逐步估计各行业周频滚动 $\beta_{i,t}$。
2. **截面 Spearman 秩相关系数（式 2.1–2.2）**：
   在每周 $t$，对 28 个行业的当周收益率 $R_t = \{r_{1,t}, \dots, r_{28,t}\}$ 与行业 Beta 向量 $\beta_t = \{\beta_{1,t}, \dots, \beta_{28,t}\}$ 计算截面 Spearman 秩相关系数：
   $$\rho_{s,t} = 1 - \frac{6\sum_{i=1}^{n} (R_{r_{i,t}} - R_{\beta_{i,t}})^2}{n(n^2 - 1)}, \qquad n = 28$$
3. **显著性检验与指数定义（式 2.3，表 2）**：
   单侧显著性水平 $\alpha = 0.05$，自由度 $n = 28$ 查表得临界值 $c_{0.05} = 0.317$（若升级至 2021 版申万 $n=31$ 一级行业，查表 2 得临界值 **`0.301`**）。仅保留显著观测值构造情绪指数：
   $$\text{GSISI}_t = \begin{cases} 100 \cdot \rho_{s,t}, & |\rho_{s,t}| \ge 0.317 \\ 0, & |\rho_{s,t}| < 0.317 \end{cases}$$
   - $\text{GSISI}_t \ge 31.7$：高风险（高 Beta）行业领涨，投资者乐观情绪上扬；
   - $\text{GSISI}_t \le -31.7$：低风险（低 Beta）行业抗跌、高 Beta 行业领跌，悲观情绪蔓延。

### 2.2 双次显著确认状态机（GSISI 择时模型）

为过滤单周噪声，报告设计了**带警示重置机制的有限状态机**：
1. 维护一个“待确认警示信号” `pending ∈ {-1, 0, +1}` 和“当前持仓观点” `pos ∈ {-1, +1}`：
   - 若本周 $\text{GSISI}_t \ge 31.7$（显著多头信号）：
     - 若 `pending == +1`（连续第二次显著多头），则正式确认 `pos = +1` 并保持，直到出现相反确认；
     - 否则设 `pending = +1`（此前若为 `-1` 的空头警示自动作废，以本次为新起点）。
   - 若本周 $\text{GSISI}_t \le -31.7$（显著空头信号）：对称处理，连续两次显著空头则确认 `pos = -1`。
   - 若本周 $|\text{GSISI}_t| < 31.7$（中性周）：**不改变 `pending` 也不改变 `pos`**（持续等待下一次显著信号）。

### 2.3 报告实证结果与复算核验（2004-12-10 至 2014-08-01）

以沪深 300 指数为交易标的，1 倍杠杆多空双向交易（无手续费/滑点说明）：
- 共发出 **18 次**多空信号（平均约每 **27 周**一次），其中截至 2014-08-01 已闭合 17 笔：
  - 盈利 **14 笔**、亏损 **3 笔**，胜率 **82.35%**；
  - 最大单次盈利 **+449.62%**（2005-08-05 至 2008-01-25 做多：`923.80 -> 5077.43`）；次大盈利 **+61.72%**（2008-01-25 至 2008-11-14 做空：`5077.43 -> 1943.65`）；
  - 最大单次亏损 **-11.23%**（2010-12-24 至 2011-08-19 做多：`3162.96 -> 2807.66`）；其余两笔亏损为 `-7.47%`（2008-12-19 做空）与 `-6.40%`（2009-08-28 做空）。
  - 最新信号：2014-07-25（沪深 300 点位 `2260.45`）看多。

> **独立复算勘误（两项关键疑点）**：
> 1. **累计收益率不一致**：逐笔校验表 3 全部 17 笔单次盈亏 $s_k(P_{k+1}/P_k - 1)$ 均在 ±0.05% 内准确；但将 17 笔连乘复利得到累计收益率 **2,758.88%**（区间 9.33 年，复合年化 **43.24%**），与正文第 9 页宣称的 **3,536.14%**（年化 ~45%）存在明显缺口（可能包含最后一笔未闭合多单至 2014-08-01 或计算口径差异）。
> 2. **冷启动历史数据未说明**：样本称自 `2004-12-10` 起算，但若滚动 Beta 使用 100 周历史，首个信号 `2005-03-25` 前必须回溯使用约 2003 年行业数据（PDF 未披露；且沪深 300 正式发布日为 2005-04-08，此前点位为追溯模拟值）。

### 2.4 同目录代码审计（`投资者情绪指数择时模型.ipynb` + `hugos_toolkit/BackTestTemplate`）

| 文件 / 位置 | 问题类型 | 具体缺陷描述 |
| --- | --- | --- |
| `ipynb` Cell 1 `calc_gsisi` | **严重 API 误用** | 先计算 5 日滚动收益率 `sw_pct = pivot_swprice.pct_change(5)` 与 `index_pct`，再直接调用 **`talib.BETA(x, index_pct, window)`**！而 TA-Lib C 源码 `ta_BETA.c` 内部会对输入序列再做一次 `R[i] = (in[i] - in[i-1]) / in[i-1]` 百分比差分！喂入可正可负/近零的收益率会导致分母爆炸、符号完全失真，算出的并非行业收益对指数收益的 CAPM Beta！ |
| `ipynb` Cell 1 `calc_gsisi` | 频率与 PDF 不符 | 采用日频滚动 5 日重叠收益率，而非 PDF 的非重叠周频（周五对周五）收益率 |
| `ipynb` Cell 4 | 死代码 + 维度错乱 | `sw_spearman = sw_roll5_beta_rank.rolling(window2).corr(sw_roll5_pct_rank)` 计算的是单行业**时序**滚动相关（未用于后续），并非截面上 28/31 行业间的 Spearman 相关 |
| `ipynb` Cell 11 | 全样本过拟合 | 使用 `EvolutionStrategyOptimizer`（200 次迭代）在 `window ∈ [5,99]`, `pct_window ∈ {5,10,15,20}` 上直接最大化全样本 `_Returns` |
| `bt_strategy.py` L69–91 | **状态机严重失真** | 仅检测**连续两个交易日** `self.signal[0] >= 0.301 and self.signal[-1] >= 0.301`，完全丢失了 PDF“跨中性周保留警示状态、仅反向显著信号重置”的状态机；且改为**纯多头**（`target=0.95 / 0.0`），非 PDF 的 1 倍多空双向 |
| `backtest_engine.py` L50–53 | 奇偶判断反转 | `is_close = size % 2` 注释写“0表示偶数闭合 1表示奇数未闭合”，但紧接 `if is_close:` 却执行了闭合交易分支 |
| `backtest_engine.py` L179 | 重复判空笔误 | `if (commission is not None) and (commission is not None):` 漏检 `stamp_duty` |

*(注：代码中临界值 `0.301` 正确对应 `data.xlsx` 内 2021 版申万 31 个一级行业、$\alpha(1)=0.05$；但因未乘 100 且 `BETA` 输入错误，实际触发信号与 PDF 逻辑完全不同。)*

---

## 3. 多资产迁移与落地评估

### 3.1 A 股低频 / 中频（`Ashare_LFT`）
- **迁移结论**：`native`（周频宽基择时原生适用，计算成本极低，需修复 `talib.BETA` bug）。
- **实盘注意点**：
  - 2005–2008 年大牛熊贡献了绝大部分历史超额收益（单笔 `+449.62%` 与 `+61.72%`）；近年市场结构化抱团（如高估值成长 vs 低估值价值交替）与行业轮动加快，Beta 排序的周期属性时有切换，需在 2014–2026 样本外重新检验稳定性；
  - 实盘可将 28 行业升级为 31 行业（申万 2021），阈值同步调整为 `0.301`（或改用滚动经验分位数/动态显著性）；亦可将“双次显著确认”状态机作为宽基 ETF 仓位中枢信号（低换手、大资金容量友好）。

### 3.2 期货（商品 / 股指 / 国债）
- **可直接用于分钟 / 日频 CTA**：
  - 股指期货（IF/IH/IC/IM）：`direct`（天然对应沪深 300 多空双向 1× 杠杆表达，T+0 极低交易成本，无融券限制）。
  - 商品期货：`adapt_needed`（将 28/31 个申万行业替换为活跃商品板块/品种指数，基准替换为南华商品综合指数，构造跨品种“高 Beta 领涨 vs 低 Beta 抗跌”的 **Risk-On / Risk-Off 情绪指数**；需剔除跨品种相关性结构随宏观通胀/滞胀剧烈漂移的影响）。
  - 国债期货：`not_applicable`（无等权高/低 Beta 多行业截面；但可用“商品/股票 GSISI 情绪极端悲观”作为宏观风险偏好的跨资产避险输入）。
- **可用 500ms 五档快照近似替代 L3**：无需盘口数据。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市 / 执行（`hft_maker`）
- **映射结论**：`not_applicable`（周频低频情绪择时）。但 Persaud 的“截面 Beta–收益秩相关”框架本身可扩展至股指成分股日内 5m/15m 维度，刻画盘中风险偏好突发切换（risk-off 踩踏预警），用于动态调整做市库存上限。

### 3.4 可直接落地的候选因子 / 信号表达式清单

```text
# 1. 修正后的行业滚动 Beta（严禁直接把 pct_change 喂给 talib.BETA！）
#    使用非重叠周频（周五收盘）收益率 r_ind_w, r_hs300_w：
beta_i_t = ts_cov(r_ind_w_i, r_hs300_w, 100) / ts_var(r_hs300_w, 100)

# 2. 国信投资者情绪指数 GSISI（申万 2014 n=28 -> crit=0.317; 申万 2021 n=31 -> crit=0.301）
rho_s_t = cs_spearman_corr(r_ind_w_t, beta_t)
gsisi_t = 100 * rho_s_t if abs(rho_s_t) >= crit else 0

# 3. 双次显著确认有限状态机（跨中性周保留 pending，反向显著信号重置）
if gsisi_t >= 100 * crit:
    if pending == 1: pos = 1
    pending = 1
elif gsisi_t <= -100 * crit:
    if pending == -1: pos = -1
    pending = -1
# 中性周 (gsisi_t == 0) 保持 pending 与 pos 不变；T 周末信号 -> T+1 周初开盘调仓
```
