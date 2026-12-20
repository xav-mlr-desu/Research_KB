---
schema_version: '2.0'
doc_id: gh_qp_guosen_tv_sharpe_timing
title: 时变夏普率的择时策略
source_type: broker_pdf
institution: 国信证券
institution_type: sellside_broker
source_channel: github_quantsplaybook
series: 金融工程专题研究
authors:
- 林晓明
- 戴军
- 吴子昱
report_date: '2012-07-26'
year: '2012'
publish_date: '2012-07-26'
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
  futures_commodity: adapt_needed
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- macro_cycle_clock
- cta_trend_momentum
economic_l1:
- macro_cross_asset
- momentum_trend
economic_l2:
- liquidity_rates_fx
- ts_momentum
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- rates_macro_indicators
- fundamental_pit
reproducibility: needs_feature_eng
methodology:
- statistical_econometric
- time_series_signal
- closed_form_formula
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook/tree/master/C-%E6%8B%A9%E6%97%B6%E7%B1%BB/%E6%97%B6%E5%8F%98%E5%A4%8F%E6%99%AE
digest_rel_path: digests/2012/国信证券/2012-07-26_guosen_time_varying_sharpe_timing.md
abstract: 国信证券经典时变夏普率（Time-Varying Sharpe Ratio）月度择时报告。移植 Whitelaw（1994, 1997）模型，以日频收益估计月度已实现波动率直接构造时变夏普率 S_{t+1}，并用中国化宏观变量（滞后一期 M1 同比、指数 PE、1 年期银行间国债即期收益率）滚动 40 期回归与 ARMA(10,5) 预测，结合双阈值迟滞规则对巨潮 1000、沪深 300 与中证 800 择时（2008-07 至 2012-05，零费用）。巨潮 1000 滚动回归/ARMA/混合累计收益分别为 98.9%、103%、106%（基准 6.06%）。审计 Tsharpe.ipynb 查出灾难性量纲错误（月收益减年化无风险利率 3%/4%）、反向前瞻对齐（x_df.shift(-1)）、OLS R²=-1695.134、阈值倒置 (-0.3, 0.3) 及全样本小波去噪前瞻偏差。
---

# 时变夏普率的择时策略

## 1. 元数据与来源说明

- **报告标题**：时变夏普率的择时策略（金融工程专题研究）
- **发布机构 / 类型**：国信证券经济研究所（`sellside_broker`）
- **作者**：林晓明（S0980512020001）、戴军（S0980510120064）、联系人吴子昱
- **报告日期**：2012-07-26（PDF 首页核验）
- **同目录参考文献/相关文件**：`varcov jf94-1994.pdf`（Whitelaw 1994 JF）、`sharpe2-1997.pdf` / `tvsharpe.pdf`（Whitelaw 1997 NYU）、`20101028-国海证券-新量化择时指标之二：时变夏普比率把握长中短趋势.pdf`、`The Applicability of Time-varying Sharpe Ratio to Chinese.pdf`
- **本地源路径**：`raw_sources/github/track_b/QuantsPlaybook/C-择时类/时变夏普/`
  - PDF：`20120726-国信证券-时变夏普率的择时策略.pdf`（23 页）
  - 配套代码：`py/Tsharpe.ipynb`（52 个单元；注：`WaveModel` 与 `EDC` 为未提交的外部依赖）
- **库内重叠检查**：SQLite `reports` 表中无国信证券 2012 年报告及同篇 `rpt_*` 重叠。
- **核验方式**：`pdftotext` 全文提取 + 第 4–6、9–11、17–18 页高分辨率渲染核验（补齐矢量公式与表 1–2）+ Notebook 全部代码单元逐行审计。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 Whitelaw (1994/1997) 模型演进（PDF 第 4–6 页，渲染核验）

1. **两步条件回归模型（Whitelaw 1994）**：
   $$R_{t+1} - R_{ft} = X_t \beta_1 + \varepsilon_{1,t+1}, \qquad \sqrt{\frac{\pi}{2}}\left|\varepsilon_{1,t+1}\right| = X_t \beta_2 + \varepsilon_{2,t+1}$$
   美国变量集 $X_t$ 为 Baa-Aaa 信用利差、股息率、1 年期国债利率与商业票据-国库券利差。
2. **精简解释变量两步模型（Whitelaw 1997）**：均值方程 $X_{1t}$ 保留前三者（剔除票据-国库券利差），波动方程 $X_{2t}$ 仅保留利率与票据-国库券利差，条件夏普估计 $\hat{S}_t = (X_{1t}\hat{\beta}_1) / (X_{2t}\hat{\beta}_2)$。
3. **直接高频波动率估计模型（PDF 第 6 页，本文实际主模型）**：
   $$S_{t+1} = \frac{R_{t+1} - R_{ft}}{\sigma_{t+1}}, \qquad \sigma_{t+1} = \sqrt{\sum_{n=1}^{N} R_{t+n}^2}$$
   其中 $R_{t+n}$ 为第 $t+1$ 月内第 $n$ 个交易日的日收益率（用日频平方和直接估计月度波动率）。
4. **中国化宏观预测方程（PDF 第 6, 10 页）**：因国内信用利差与股息率不稳定，改用 **M1 同比增长率、标的指数市盈率（PE）、1 年期银行间国债即期收益率**。考虑宏观数据月度发布滞后（M1 常在次月中旬公布），回归进一步滞后一期：
   $$S^*_{t+1} = X_{t-1}\beta + \varepsilon_{t+1}$$

### 2.2 完整择时规则与参数

1. **滚动回归预测**：默认滚动窗 **40 个月**（对比 20/30/40/50 期），每月以历史回归预测下期 $\hat{S}_{t+1}$。
2. **ARMA(10, 5) 预测**：直接对时变夏普率序列拟合 ARMA(10, 5) 进行预测。
3. **双阈值迟滞规则** $(x, y)$（$x > y$）：
   - $\hat{S} > x$：全仓买入指数；
   - $\hat{S} < y$：全部卖出持有现金；
   - $y \le \hat{S} \le x$：维持原仓位不操作（简单直测版使用 $(-0.3, 0.3)$）。
4. **混合策略（PDF p.15）**：**双确认买入**（滚动回归与 ARMA 同时高于各自买入阈值），**任一触发卖出**（任一模型低于各自卖出阈值即空仓）。
5. **关键方法局限**：最优阈值 $(x, y)$ 均在测试期上以**样本内最大化累计收益**搜索确定（PDF 第 19 页承认滚动寻优阈值失败）；全文**未报告**交易成本与滑点；ARMA(10,5) 仅用 82 个月度样本却拟合 ≥15 个参数，严重过拟合。

### 2.3 PDF 实证指标汇总（月频，零费用）

**全样本 OLS 回归系数（巨潮 1000，PDF 第 11 页表 2，$R^2 = 0.18248$）**

| 解释变量 | M1 同比增长率 | 指数市盈率 | 1 年期银行间国债即期收益率 |
| --- | ---: | ---: | ---: |
| 回归系数 | -4.6658 | 0.020151 | -73.089 |
| p 值 | 0.013316 | 0.091867 | 7.7831e-05 |

**择时回测结果汇总（PDF p.9, 13, 15, 16, 17）**

| 标的与模型 | 测试区间 | 阈值 $(x, y)$ | 买入次数/胜率 | 卖出次数/胜率 | 累计收益 | 同期指数 |
| --- | --- | --- | --- | --- | ---: | ---: |
| 巨潮 1000 · 直接简单版 | 2005-04~2012-04 | (0.30, -0.30) | 44 / 75.0% | 26 / 42.3% | 499.5% | 249.2% |
| 巨潮 1000 · 40 期滚动回归 | 2008-07~2012-05 (47m) | (0.48, 0.24) | 16 / 93.8% | 20 / 70.0% | 98.9% | 6.06% |
| 巨潮 1000 · ARMA(10,5) | 2005-08~2012-05 (82m) | (-0.17, -0.28) | 58 / 77.6% | 15 / 80.0% | 1112% | 250% |
| 巨潮 1000 · ARMA(10,5) | 2008-07~2012-04 (46m) | (-0.17, -0.28) | 27 / 70.4% | 11 / 72.7% | 103% | 未单独报告 |
| **巨潮 1000 · 滚动+ARMA 混合** | 2008-07~2012-05 | 各自阈值 | **15 / 93.3%** | **22 / 68.2%** | **106%** | **6.06%** |
| 沪深 300 · 40 期滚动回归 | 2008-08~2012-05 (46m) | (0.32, 0.20) | 16 / 81.3% | 21 / 66.7% | 87.8% | 10.1% |
| 中证 800 · 40 期滚动回归 | 2008-07~2012-05 (47m) | (-0.34, -0.36) | 35 / 62.9% | 10 / 70.0% | 88.6% | 0.0674% |
| 中证 800 · 30 期滚动回归 | 2007-09~2012-05 (57m) | (0.35, 0.17) | 21 / 66.7% | 30 / 53.3% | 65.0%（2008-07起 **96.4%**） | -48.0% |

> **PDF 内部数字冲突**：首页摘要称中证 800 滚动回归获 96.4%，实际 96.4% 为 **30 期**滚动模型（2008-07 起）；**40 期**滚动模型为 **88.6%**（PDF 第 17 页）。另第 14 页将图 12 误写为图 11，第 16 页将图 14 误写为图 13。

### 2.4 QuantsPlaybook `Tsharpe.ipynb` 逐行审计（发现 8 处严重/灾难性缺陷）

| # | Cell / 函数 | 缺陷等级 | 具体描述与影响 |
| --- | --- | --- | --- |
| 1 | Cell 7 (`EstimatingSharpeRatiosDirectly`), Cell 30, 40 | **灾难性量纲错误** | `r_e = m_r - 0.03` / `r_f = log_ret - 0.04`，直接从**月度对数收益率**中减去**年化无风险利率 3%/4%**（应除以 12），导致月度超额收益整体下移约 2.75%–3.7%（年化偏差超 33%！）；且列名 `'r_f'` 实为超额收益。 |
| 2 | Cell 24 (`conditioning_variables`) | **方向错误 + 前瞻偏差** | PDF 要求用滞后一期 $X_{t-1}$ 预测 $S_{t+1}$；代码执行 `pd.concat([x_df.shift(-1), ESRD], axis=1)`，反向将**未来一期宏观变量 $X_{t+1}$** 与当期 `ESRD` 对齐！ |
| 3 | Cell 26 (OLS Summary) | **灾难性拟合崩溃** | Notebook 实际输出 **`R-squared: -1695.134`, `F-statistic: -54.63`, `DW: 0.013`, `Cond. No.: 4.62e+03`**，系数 p 值全部在 `0.966–0.997`（不可用）。 |
| 4 | Cell 21 (`Add_Flag`) | **阈值倒置/死代码** | `Add_Flag(t_esrd, (-0.3, 0.3))` 把 `-0.3` 传给开仓阈值 `a`、`0.3` 传给平仓阈值 `b`，`b <= e <= a` 恒为 `False`，迟滞缓冲带彻底失效！ |
| 5 | Cell 19 (`wave_transform`) | **全样本前瞻偏差** | 对 2006–2020 整段 `ESRD` 一次性做 `db4` 小波去噪，严重泄露未来信息；且 `WaveModel`/`EDC` 外部模块缺失无法复现。 |
| 6 | Cell 4 (`GetInterestRate`) | **代理概念错误** | 函数实际返回未来 200–366 天到期国债的**平均票面利率（COUPON）**，而非 1 年期即期收益率（YTM）；Cell 26 用 `COUPON`，Cell 31 改用 `Bond_yield_1y`。 |
| 7 | Cell 4 (`GetMacro_M1`), Cell 28 (`rolling_apply`, `CalTsharpe_1/2`) | 工程/统计缺陷 | ① `GetMacro_M1` 强行覆写 `stat_month` 未对齐校验；② `rolling_apply` 使用 `writeable=True` 的 `as_strided` 共享视图（危险）；③ `CalTsharpe_1/2` 用 `fillna(0)` 填充缺失宏观变量，且未防止分母预测波动率 $\le 0$ 爆炸。 |
| 8 | 整体缺失 | 未实现 | PDF 核心对比项 ARMA(10,5) 与混合策略在 Notebook 中完全未实现。 |

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：
  - 原生适用（`native`）宽基指数与股债资产配置宏观择时。但必须彻底重构工程实现：① 严格对齐月频无风险利率（$R_{ft}/12$）；② 按宏观指标真实公告日（PIT）对齐 $X_{t-1}$ 或 $X_{t-2}$；③ 用**扩大窗口正则化回归（Ridge/ElasticNet）**替代高维 ARMA(10,5) 和仅 40 期的无约束 OLS；④ 禁用样本内最大化收益寻优阈值，改用历史分位数（如滚动 5 年 30%/70% 分位）动态设定迟滞带。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - **可直接用于分钟/日频 CTA**：股指期货（`direct`）可用沪深 300/中证 800 滚动预测的条件夏普率作为仓位系数（如线性映射至 $[0, 1]$ 而非 0/1 开关）；商品期货（`adapt_needed`）须替换宏观因子为**库存/基差/期限结构 Carry、工业增加值/PPI 与美元指数**；国债期货（`adapt_needed`）可将 1 年期国债收益率替换为**期限利差（10Y-1Y）、Shibor/DR007 资金利差及社融-M2 剪刀差**预测月度国债条件夏普率。
  - **可用 500ms 五档快照近似替代 L3**：不适用（月频宏观预测模型）。
  - **依赖逐笔委托无法直接复现**：不适用。
- **高频做市 / 执行（`hft_maker`）**：
  - 不适用（`not_applicable`）。日频/月频条件夏普率无法直接映射高频做市撤单控制；仅在宏观组合层可将其思路改造成“**滚动预测的日内/小时级已实现夏普率**”作为多策略资金分配权重。
- **可直接落地的候选因子/信号表达式清单**：
  1. `tv_sharpe_direct_m = (log_ret_m - rf_annual / 12) / sqrt(sum_daily_in_month(log_ret_d ** 2))`
  2. `tv_sharpe_macro_hat = rolling_ridge_predict(target=tv_sharpe_direct_m, X=[m1_yoy_pit, idx_pe_ttm, cgb_1y_ytm], lag=1, window=60)`（严格 PIT 公告日滞后）
  3. `tv_sharpe_signal = hysteresis_flag(tv_sharpe_macro_hat, enter_q=0.70, exit_q=0.30, lookback=60)`（以滚动分位数替代样本内最优常数）
