---
schema_version: '2.0'
doc_id: gh_qp_hxzq_ind_volprice_rot_2022
title: 行业有效量价因子与行业轮动策略（含 QuantsPlaybook 复现及 ETF Qlib 实验审计）
source_type: broker_pdf
institution: 华西证券
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: 行业轮动系列
authors:
- 张立宁
- 杨国平
- 丁睿雯
report_date: '2022-08-22'
year: '2022'
publish_date: '2022-08-22'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
- etf_lof
applicable_assets:
- equity
- etf_lof
- futures_commodity
- futures_index
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: sector_style_rotation
strategy_tracks:
- industry_rotation
- etf_rotation_t0
- cta_trend_momentum
economic_l1:
- momentum_trend
- volatility_higher_moments
- liquidity_microstructure
- reversal_mean_reversion
economic_l2:
- cs_momentum
- turnover_amihud_illiq
- range_amplitude
- short_term_reversal
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
- tree_boosting
kb_status: tier1_verified
external_report_ids:
- '4960769'
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2022/华西证券/2022-08-22_hxzq_ind_volprice_rotation.md
abstract: 华西证券针对 28 个中信一级行业（剔除综合与综合金融，2010–2022-07），从动量、交易波动、换手率、多空对比、量价背离、量幅同向六大维度筛选出 11 个有效月频行业量价因子（含二阶动量、动量期限差、成交额/量波动、换手率变化、多空对比总量/变化、量价排序协方差/相关系数、一阶量价背离及量幅同向），构造月末等权 Top-5 行业轮动组合，报告累计收益 580.00%、相对全行业等权累计超额 484.16%、年度胜率 100%（连续 13 年正超额）、月胜率 64.90%、月均换手率 141.46%（每期约换 3.5 个行业）。QuantsPlaybook 逐行审计暴露：研报未披露全部窗口参数；`scr/factor_expr.py` 中 NetPosition 漏负号、VolumeAmplitudeCoMovement 多负号（2 项符号反转 Bug），`scr/core.py` 二阶动量公式写偏且多空总量遇涨停除零，且全 ETF 池 Qlib LightGBM 复现虽样本外 IC 达 +0.0349（Alpha158 达 +0.0974），但 Backtrader 实盘回测惨亏 -70.25%/-82.52%，凸显高频换手、全市场 ETF 混池与时间序列标准化错配的工程陷阱。
---

# 行业有效量价因子与行业轮动策略（含 QuantsPlaybook 复现及 ETF Qlib 实验审计）

## 1. 元数据与来源说明

- **报告标题**：行业有效量价因子与行业轮动策略（匹配库内外部报告 ID `rpt_4960769`）
- **作者与机构**：张立宁（S1120520070006）、杨国平（S1120520070002）、丁睿雯，华西证券研究所
- **发布日期**：`2022-08-22`
- **来源仓库**：`hugo2046/QuantsPlaybook`
- **本地路径**：
  - PDF：`raw_sources/github/track_b/QuantsPlaybook/B-因子构建类/行业有效量价因子与行业轮动策略/【华西证券】金融工程研究报告：行业有效量价因子与行业轮动策略【洞见研报DJyanbao.com】.pdf`（22 页）
  - 代码：`行业有效量价因子与行业轮动策略ETF.ipynb`（69 cells）及 `scr/{core,factor_expr,opt_func,data_service,plotting}.py`
- **核验口径**：通读全部 22 页 PDF，逐行审计 5 个 Python 模块与 69 个 Notebook Cells 及 Qlib/Backtrader 实跑输出。

---

## 2. 六大类 11 个行业量价因子精确公式（表 1）

研究标的为 **28 个中信一级行业**（剔除综合、综合金融），测试区间 **`2010-01 ~ 2022-07`**，月末截面排序调仓。研报正文**未公开各因子的精确回看窗口参数**（仅在多处注明 $w_1 > w_2$）：

| 因子大类 | 因子名称 | 研报表 1 精确公式 | 方向与经济逻辑 |
| :--- | :--- | :--- | :--- |
| **动量** | 二阶动量 | $\operatorname{EWMA}\!\left(D_t - \operatorname{delay}(D_t, w_2),\, w\right),\; D_t = \frac{C_t - \operatorname{mean}(C_{t-w_1:t})}{\operatorname{mean}(C_{t-w_1:t})}$ | 正向：价格偏离均线程度的加速度（二阶趋势强化） |
| **动量** | 动量期限差 | $\frac{C_t - C_{t-w_1}}{C_{t-w_1}} - \frac{C_t - C_{t-w_2}}{C_{t-w_2}}$（$w_1 > w_2$） | 正向：长动量减短动量，兼具长期趋势与短期反转去噪 |
| **交易波动** | 成交金额波动 | $-\operatorname{STD}(\text{Amount}_t, w)$ | 负向：成交额剧烈波动预示投机过热与筹码松动 |
| **交易波动** | 成交量波动 | $-\operatorname{STD}(\text{Volume}_t, w)$ | 负向：量能异常放大波动后易回撤 |
| **换手率** | 换手率变化 | $\frac{\operatorname{Mean}(\text{turnover}_{t-w_1:t})}{\operatorname{Mean}(\text{turnover}_{t-w_2:t})}$（$w_1 > w_2$） | 正向（长/短比值高 = 近期缩量企稳 / 筹码锁定） |
| **多空对比** | 多空对比总量 | $-\sum_{i=t-w}^{t} \frac{C_i - L_i}{H_i - C_i}$ | 负向：短期连续收于日内高位（买压过热）后呈行业反转 |
| **多空对比** | 多空对比变化 | $\operatorname{EWMA}\!\left(V \cdot \frac{(C-L)-(H-C)}{H-L}, w_1\right) - \operatorname{EWMA}\!\left(V \cdot \frac{(C-L)-(H-C)}{H-L}, w_2\right)$ | 正向（$w_1 > w_2$）：长周期资金流强于短周期（短线洗盘不改中期强趋势） |
| **量价背离** | 量价背离协方差（收盘价） | $-\operatorname{rank}\!\left\{\operatorname{cov}\!\left[\operatorname{rank}(C), \operatorname{rank}(V), w\right]\right\}$ | 负向：量价齐升/齐跌同向共振偏高后易反转，缩量上涨/放量止跌占优 |
| **量价背离** | 量价相关系数（收盘价） | $-\operatorname{corr}(C, V, w)$ | 负向：同上，经典量价相关性负向因子在行业层同样有效 |
| **量价背离** | 一阶量价背离 | $-\operatorname{corr}\!\left[\operatorname{Rank}\!\left(\frac{V_i}{V_{i-1}}-1\right), \operatorname{Rank}\!\left(\frac{C_i}{O_i}-1\right), w\right]$ | 负向：日内实体涨幅与量增同步率高预示拥挤过热 |
| **量幅同向** | 量幅同向 | $+\operatorname{corr}\!\left[\operatorname{Rank}\!\left(\frac{V_i}{V_{i-1}}-1\right), \operatorname{Rank}\!\left(\frac{H_i}{L_i}-1\right), w\right]$ | **正向**：放量对应振幅扩大、缩量对应振幅收敛（健康量幅共振），行业层为正向因子 |

---

## 3. 研报轮动回测绩效与 QuantsPlaybook 代码审计

### 3.1 华西证券行业轮动组合绩效（2010-01 ~ 2022-07）

- **组合规则**：每月月末依据 11 因子等权复合得分选取前 **5** 个中信一级行业等权持有（剔除综合、综合金融）。
- **核心指标**：累计收益 **`580.00%`**，相对全部行业等权基准累计超额 **`484.16%`**；**年度胜率 `100%`**（2010–2022.07 连续 13 年全部跑赢等权基准），**月胜率 `64.90%`**；月均换手率 **`141.46%`**（每期平均更换约 `3.5` 个行业）。
- **研报缺陷**：未公布全部 11 个因子的最优滚动窗口长度（存在隐性样本内寻参黑箱），且未披露交易冲击成本与 ETF 跟踪误差。

### 3.2 QuantsPlaybook 逐行代码审计（发现 7 项严重缺陷 + ETF 实验警示）

1. **符号反转 Bug #1（`scr/factor_expr.py` `NetPosition`）**：研报“多空对比总量”为明确**负向因子**（带 `-1 *`），但 Qlib 表达式 `NetPosition` **遗漏了 `-1 *`**，方向完全相反！
2. **符号反转 Bug #2（`scr/factor_expr.py` `VolumeAmplitudeCoMovement`）**：研报“量幅同向”为**正向因子**，但代码却错误添加了 `-1 *`，同样把方向写反！
3. **二阶动量公式偏离（`scr/core.py` `second_order_mom`）**：代码分母误除以 `self.close_df` 而非 `mean(close, window1)`，且将均线提前 `shift(1)`；此外 `factor_expr.py` 存在拼写错误 `SencondMomentum`。
4. **涨停除零无穷大（`scr/core.py` `long_short`）**：`(close - low) / (high - close)` 分母无 epsilon 保护，行业/ETF 收于最高价时直接产出 `inf`。
5. **协方差嵌套双窗口且漏截面秩（`scr/core.py` `price_vol_rank_cov`）**：在 `rolling(window).cov` 内部套用时序滚动 `rank`，且丢失了研报最外层的横截面 `rank(...)`。
6. **单调性打分器奇异爆炸 + 全样本 ES 过拟合（`core.py` / `opt_func.py`）**：`calc_mono_score` 除以 `(ret[4] - ret[2])`，当中间组非单调接近相等时数值爆炸/变号；`EvolutionStrategyOptimizer` 在全样本上直接优化窗口参数，样本内过拟合严重。
7. **ETF Qlib LightGBM 复现反证（`行业有效量价因子与行业轮动策略ETF.ipynb`）**：
   - 将 11 因子按窗口 `{5, 10, 20, 60, 120, 180}` 扩展为 **192 维特征** (`VolumePriceFactor192`)，在全市场 ETF/LOF 池（含 `SH501000` 等，2014–2017 训练 / 2018–2020 验证 / `2021-01-04 ~ 2023-02-17` 测试）训练 LightGBM 预测次日开盘到 T+2 开盘收益 `Ref($open,-2)/Ref($open,-1)-1`：
     - `VolumePriceFactor192` 测试集信号：**IC `0.0349`、ICIR `0.3005`、RankIC `0.0281`、RankICIR `0.2155`**；但 Backtrader 日频 Top-5（`selnum=5, pre=0.05`）回测**年化 `-44.81%`、累计 `-70.25%`、夏普 `-2.80`、最大回撤 `-70.95%`**（同期沪深 300 年化 `-12.26%`、回撤 `-39.59%`）！
     - 换用 Qlib 官方 `Alpha158`（2014–2019 训练 / 2020 验证 / 2021–2023.2 测试）：测试集 **IC 高达 `0.0974`、ICIR `0.5745`、RankIC `0.0418`**，Backtrader Top-5 却亏得更惨（**年化 `-57.48%`、累计 `-82.52%`、最大回撤 `-82.70%`**）！
   - **归因诊断**：正 IC（`+0.035 / +0.097`）对应惨烈负实盘收益（`-70% / -82%`），直指三大工程灾难：(a) 日频全 ETF Top-5 极高换手叠加佣金滑点吞噬微弱日间 Alpha；(b) 全市场混入债券/货币/商品/股票等异质 ETF 且 `VolumePriceFactor192` 误用时间序列 `ZScoreNorm`（而非截面 `CSZScoreNorm`），导致模型靠量级区分资产类别而非选股排序；(c) Backtrader `StockSelectStrategy` 交易执行/排序参数与信号标签（`open[t+2]/open[t+1]-1`）存在严重错配。

---

## 4. 跨资产迁移与工程化建议

- **行业 ETF 轮动 (`etf_lof`: `direct`) & A 股行业配置 (`cn_equity`: `native`)**：严禁套用日频调仓与全品类混池；应在**月频/双周频**、**纯股票行业 ETF 池**（按申万/中信一级行业每类精选 1 只高流动性代表 ETF）上独立使用 11 个修正公式后的因子（修复符号与涨停除零保护），并用截面秩均值复合 + 换手缓冲带（如进入 Top-3 买入、跌出 Top-8 卖出）压降 141% 的月均换手。
- **商品期货截面 CTA (`futures_commodity`: `direct`) & 股指期货 (`futures_index`: `direct`)**：全部 11 因子仅依赖 OHLCV + 换手（期货可用 `volume / open_interest` 替代换手率），其中“二阶动量”“动量期限差”“量价背离”“量幅同向”均是商品截面多空天然候选因子，建议在 `Futures` 引擎按 20/60 日窗口实测其与传统趋势/展期因子的残差正交性。
