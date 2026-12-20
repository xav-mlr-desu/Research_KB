---
schema_version: '2.0'
doc_id: pdf_htsc_ai26_gp_cta
title: 遗传规划在 CTA 信号挖掘中的应用（华泰人工智能系列之二十六）
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券金融工程研究
series: 华泰人工智能系列（第26篇）
authors:
- 林晓明
- 陈烨
- 李子钰
- 何康
report_date: '2019-11-25'
year: '2019'
publish_date: '2019-11-25'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- futures_commodity
applicable_assets:
- futures_commodity
- futures_index
- futures_treasury
- equity
- etf_lof
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: native
  futures_index: direct
  futures_treasury: direct
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- cta_trend_momentum
- cta_seat_oi_flow
- signal_processing_timing
- dl_rl_gp_mining
economic_l1:
- momentum_trend
- reversal_mean_reversion
- order_flow_positioning
- liquidity_microstructure
- ml_composite_meta
economic_l2:
- ts_momentum
- breakout_technical
- short_term_reversal
- futures_oi_seat_holdings
- turnover_amihud_illiq
- gp_symbolic_alpha
input_freq: intraday_1m
holding_horizon: short_swing
data_tiers:
- price_intraday_1m
- futures_oi_term_seats
reproducibility: needs_feature_eng
methodology:
- symbolic_gp_agent
- time_series_signal
- signal_processing
kb_status: tier1_verified
external_report_ids:
- '4026117'
source_url: https://github.com/industry-report/huatai-finengi-report
digest_rel_path: digests/2019/华泰证券/2019-11-25_pdf_htsc_ai26_gp_cta_遗传规划CTA信号挖掘.md
abstract: 基于开源 gplearn 进行两项面向商品期货 CTA 的定制改进：(1) 引入 12 个自定义时序算子及 16 个 TA-Lib 技术/统计/周期算子（含 DEMA、KAMA、ADX、MIDPOINT、LINEARREG_ANGLE、HT_DCPHASE 等）；(2) 以 Numba JIT 加速 1 分钟 K 线回测（单次近百万点耗时由 9.37s 降至 6.22s）并直接以训练/验证集夏普比率作为适应度。在三大交易所 40 个活跃商品期货上市以来 1 分钟主力拼接 K 线上挖掘（前 70% 训练、后 30% 验证，信号上穿过去 10000 根 K 线 80 分位做多/下穿 20 分位做空，5% 回撤止损，单边成本万分之三），精选出 9 个结构简洁且参数稳健的信号，涵盖趋势、反转、成交量、持仓量变化及希尔伯特相位周期类。2015-01-01 至 2019-10-31 无杠杆等权多策略组合年化收益 25.26%、夏普比率 2.25、最大回撤 10.51%（单边千分之一成本下仍达 21.70%、SR 1.99）。
---

# 遗传规划在 CTA 信号挖掘中的应用（华泰人工智能系列之二十六）

## 1. 元数据与来源说明

- **报告标题**：遗传规划在 CTA 信号挖掘中的应用（华泰人工智能系列之二十六）
- **作者**：林晓明、陈烨、李子钰、何康
- **机构**：华泰证券研究所（金工研究/深度研究）
- **报告日期**：2019-11-25（外部报告编号：`4026117`）
- **原始 PDF**：`【华泰金工】人工智能26：遗传规划在CTA信号挖掘中的应用.pdf`（共 22 页）
- **来源仓库**：`https://github.com/industry-report/huatai-finengi-report`
- **核验方式**：全文提取并逐项核对图表 2、3、4、5、6–36、39；发现原报告两处编辑笔误（图表 18 标题误将铝 AL 写为“聚乙烯”，第 18 页正文误将热轧卷板 HC 写为“铁矿石”，图表 32 说明误将 210 写为 180），本摘要均已按对应图表数据校正。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 `gplearn` 定制改进与算子库（图表 2）

- **原始输入特征**（图表 4，1 分钟频）：`open`、`close`、`high`、`low`、`volume`、`open_interest`、`delta_open_interest`（每分钟持仓量变化率）。
- **自定义时序函数（12 个）**：`neg(X)`、`delay(X, d)`、`delta(X, d)`、`ts_min(X, d)`、`ts_max(X, d)`、`ts_argmin(X, d)`、`ts_argmax(X, d)`、`ts_rank(X, d)`、`ts_sum(X, d)`、`ts_stddev(X, d)`、`ts_corr(X, Y, d)`、`ts_mean_return(X, d)`。
- **TA-Lib 函数（16 个）**：`DEMA`、`KAMA`、`MA`、`MIDPOINT`、`MIDPRICE`、`AROONOSC`、`WILLR`、`CCI`、`ADX`、`MFI`、`NATR`、`BETA`、`LINEARREG_ANGLE`（原文拼作 `LINEARREG_ANGEL`）、`LINEARREG_INTERCEPT`、`LINEARREG_SLOPE`、`HT_DCPHASE`（希尔伯特变换-主导循环相位）。
- **适应度函数与加速**：使用 `@nb.njit`（Numba）加速单品种百万级 1m bar 回测循环，耗时从 `7.86~10.55s`（均值 `9.37s`）缩短至 `5.67~6.67s`（均值 `6.22s`），以训练集与验证集夏普比率为适应度函数。

### 2.2 数据拼接、开平仓规则与回测假设

- **标的池**：上期所 14 + 大商所 14 + 郑商所 12 = 40 个活跃商品期货品种（注：图表 3 中郑商所 `RS` 重复列入一次）。
- **主力换月处理**：按主力合约拼接，**换合约时若持仓则强行平仓**，下次开仓切换至新主力合约（不使用复权连续合约）。
- **样本划分**：各品种上市以来 1 分钟 K 线前 `70%` 训练集、后 `30%` 验证集。
- **统一开平仓规则**：
  - 当信号 $S_t$ 向上突破滚动窗口 $[S_{t-10000}, S_t]$ 的 **80 分位数** 时，延迟 1 分钟开多单并持有；策略净值回撤超过 **5%** 时止盈/止损。
  - 当 $S_t$ 向下突破 $[S_{t-10000}, S_t]$ 的 **20 分位数** 时，延迟 1 分钟开空单并持有；同样设 5% 回撤止盈/止损。
  - **无杠杆**，基准单边交易成本 **万分之三**（0.03%）。

### 2.3 9 个精选品种信号回测结果（图表 5–35）

| 品种 | 信号表达式 | 信号类型 | 年化收益 | 夏普比率 | 最大回撤 | 胜率 | 持仓次数 | 均持仓分钟 | 平今次数 |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| PTA (`TA`) | `LINEARREG_ANGLE(high, 210)` | 趋势 | 24.58% | 1.12 | 33.51% | 51.12% | 178 | 4635.49 | 1 |
| 螺纹钢 (`RB`) | `MIDPOINT(neg(low), 450)` | 反转 | 12.76% | 0.95 | 22.72% | 45.16% | 62 | 5761.35 | 1 |
| 聚乙烯 (`L`) | `neg(DEMA(close, 630))` | 反转 | 7.96% | 0.55 | 33.48% | 39.05% | 105 | 3995.52 | 3 |
| 铝 (`AL`) | `delta(ADX(high, low, close, 330), 630)` | 类趋势 | 11.49% | 0.79 | 29.04% | 55.00% | 220 | 4556.94 | 5 |
| 天然橡胶 (`RU`) | `neg(delta(volume, 60))` | 成交量变化 | 12.43% | 0.76 | 30.45% | 39.68% | 126 | 3026.71 | 2 |
| 菜籽粕 (`RM`) | `MA(volume, 180)` | 成交量均值 | 13.77% | 0.74 | 20.89% | 52.08% | 96 | 5318.20 | 1 |
| 焦炭 (`J`) | `MIDPOINT(DEMA(delta_open_interest, 440), 450)` | 持仓量变化 | 28.80% | 1.16 | 35.79% | 44.30% | 149 | 3687.56 | 5 |
| 铁矿石 (`I`) | `HT_DCPHASE(ADX(high, low, close, 210))` | 周期×趋势 | 30.91% | 0.96 | 43.65% | 42.08% | 202 | 2350.56 | 7 |
| 热轧卷板 (`HC`) | `HT_DCPHASE(ts_rank(high, 210))` | 周期×位置 | 31.41% | **1.17** | 23.60% | 43.40% | 106 | 4254.81 | 3 |

> **关键观察**：虽然特征输入为 1 分钟 K 线，但所有精选信号的平均持仓时长均在 **2,350 ~ 5,761 分钟**（约 6~15 个交易日级别），平今次数极少（1~7 次），天然规避了国内商品交易所高昂的平今惩罚手续费！参数遍历测试（如 TA `[160,260]`、RB `[400,500]`、RU `[10,110]`、RM `[130,230]`）中全部邻域参数均获正收益。

### 2.4 多策略等权组合表现（2015-01-01 ~ 2019-10-31，图表 36）

| 组合 / 单边交易成本 | 年化收益率 | 夏普比率 | 最大回撤 |
| :--- | :---: | :---: | :---: |
| 9 种标的等权买入持有基准 | 11.34% | 0.66 | 25.90% |
| 多策略组合（万分之二） | 25.79% | 2.29 | 10.30% |
| **多策略组合（万分之三）** | **25.26%** | **2.25** | **10.51%** |
| 多策略组合（万分之五） | 24.22% | 2.18 | 10.92% |
| 多策略组合（千分之一） | 21.70% | 1.99 | 11.92% |

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：需适配（`adapt_needed`）。商品期货持仓量 `delta_open_interest` 在 A 股无对应字段（可用融资融券余额变化或成交额变化近似）；其余价格/成交量/希尔伯特相位类算子可直接改造成个股择时特征或横截面排序因子（注意 A 股 T+1 限制，但本报告均持仓 6~15 天不受影响）。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - **可直接用于分钟/日频 CTA**：原生适配（`native`）。全部 9 个信号仅需 1 分钟 OHLCV + 持仓量，持仓跨多日且平今极低，**强烈建议跨品种泛化检验（警惕单品种过拟合——GP 挖掘后必须做邻域参数平台与跨品种 OOS 测试，以及考虑本报告未做严格的样本外滚动防前视检验，如 10000 bar 分位数阈值虽无前视，但信号公式本身是在全样本 70/30 训练验证选出）**。
  - **可用 500ms 五档快照近似替代 L3**：无需。
  - **依赖逐笔委托无法直接复现**：无。
- **高频做市/执行（`hft_maker`）**：不用于秒级报价，但 `delta_open_interest` 经 `DEMA` 平滑后的情绪状态与 `neg(delta(volume, 60))` 量能萎缩信号适合作为盘中短波段（1~4 小时）库存偏向或趋势开关（trend filter）。
- **可直接落地的候选因子/信号表达式清单**：
  1. `LINEARREG_ANGLE(high, 210)`（TA 趋势，1m bar，年化 24.58%、SR 1.12）
  2. `MIDPOINT(neg(low), 450)`（RB 反转，1m bar，年化 12.76%、SR 0.95）
  3. `MIDPOINT(DEMA(delta_open_interest, 440), 450)`（J 持仓情绪，1m bar，年化 28.80%、SR 1.16）
  4. `MA(volume, 180)`（RM 放量趋势，1m bar，年化 13.77%、SR 0.74）
  5. `HT_DCPHASE(ts_rank(high, 210))`（HC 周期×相对高位，1m bar，年化 31.41%、SR 1.17）
  - 另附备选：`neg(delta(volume, 60))`（RU）、`delta(ADX(high,low,close,330), 630)`（AL）、`HT_DCPHASE(ADX(high,low,close,210))`（I）、`neg(DEMA(close, 630))`（L）。
