---
schema_version: '2.0'
doc_id: gh_qp_cms_alligator_timing_rot
title: 基于鳄鱼线的指数择时及轮动策略——量化技术分析系列
source_type: broker_pdf
institution: 招商证券
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: 量化技术分析系列
authors:
- 任瞳
- 周靖明
- 罗星辰
report_date: '2024-05-07'
year: '2024'
publish_date: '2024-05-07'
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
- rates_bond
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
- industry_rotation
- etf_rotation_t0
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
- rates_macro_indicators
reproducibility: ready_formula
methodology:
- closed_form_formula
- time_series_signal
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/Hugo2046/QuantsPlaybook/tree/master/C-%E6%8B%A9%E6%97%B6%E7%B1%BB/%E5%9F%BA%E4%BA%8E%E9%B3%84%E9%B1%BC%E7%BA%BF%E7%9A%84%E6%8C%87%E6%95%B0%E6%8B%A9%E6%97%B6%E5%8F%8A%E8%BD%AE%E5%8A%A8%E7%AD%96%E7%95%A5
digest_rel_path: digests/2024/招商证券/2024-05-07_cms_alligator_index_timing_rotation.md
abstract: '招商证券复现 Bill Williams《证券混沌操作法》中的鳄鱼线（Alligator: 13/8/5 均线右移 8/5/3）并依次叠加三位“智者”辅助信号——动量震荡指标（AO）、分形突破（Fractal）与零轴分区 MACD（12/26/9），沿用原始斐波那契默认参数以防过拟合。在 2005-01-04 至 2024-04-16 沪深 300 指数（T 日信号、T+1 开盘价成交、不计费用）上，单鳄鱼线年化 10.58%/回撤 45.58%/夏普 0.54；叠加 AO+分形+MACD 后提升至年化 11.71%/回撤 15.96%/夏普 1.05/卡玛 0.73（空仓占比 79.25%）。空仓期切换中债-新综合财富指数（CBA00101.CS）后沪深 300 股债配置年化 15.96%/回撤 14.86%/夏普 1.43；四宽基（上证 50/沪深 300/中证 500/中证 1000）轮动加债券年化 21.01%/回撤 15.89%/夏普 1.32。审计发现 PDF 将经典 AO 中价 (H+L)/2 误写为 (H-L)/2，且 QuantsPlaybook 复现代码存在合成策略漏 shift(1) 前视偏差、3-bar 分型错配、MACD 缺零轴区及未实现股债/轮动策略等重大 bug。'
---

# 基于鳄鱼线的指数择时及轮动策略——量化技术分析系列

## 1. 元数据与来源说明

| 字段 | 内容 |
| --- | --- |
| 报告标题 | 基于鳄鱼线的指数择时及轮动策略——量化技术分析系列 |
| 机构 / 类型 | 招商证券（深度研究 · 金融工程） |
| 署名作者 | 任瞳（S1090519080004）、周靖明（S1090519080007）、罗星辰（S1090522070001） |
| 报告日期 | `2024-05-07` |
| 库内重叠核验 | `kb.sqlite` 无重叠记录（`external_report_ids: []`） |
| 理论来源 | Bill Williams (1995), *Trading Chaos*（《证券混沌操作法》） |
| 核验源文件路径 | `track_b/QuantsPlaybook/C-择时类/基于鳄鱼线的指数择时及轮动策略/参考/20240507-招商证券-金融工程：基于鳄鱼线的指数择时及轮动策略.pdf`（21 页） |
| 同目录代码审计 | `zs_timing_strategy.ipynb`、`src/SignalMaker.py`、`src/utils.py`、`src/plotting.py`、`data/daily.parquet`、`data/north_money.parquet` |

---

## 2. 核心逻辑、精确公式与实现口径

所有回测样本区间均为 **2005-01-04 至 2024-04-16**，交易执行口径为 **T 日收盘产生信号、T+1 日指数开盘价成交，暂不考虑交易费用**，参数全部沿用经典默认值以避免过拟合。

### 2.1 核心指标与信号合成规则

#### (1) 鳄鱼线（The Alligator）
三条基于斐波那契数列的移动平均线并向右（因果滞后，即取历史值 `t - lag` 绘制于 `t`）平移：
- 下颚线（蓝线）：$\text{Jaw}_t = \operatorname{MA}_{13}(P)_{t-8}$
- 牙齿线（红线）：$\text{Teeth}_t = \operatorname{MA}_{8}(P)_{t-5}$
- 上唇线（绿线）：$\text{Lips}_t = \operatorname{MA}_{5}(P)_{t-3}$

> 注：PDF 未明示使用收盘价还是中价 `(H+L)/2`，亦未明示 SMA 还是 Bill Williams 原著的 SMMA。

信号规则：
- 多头排列（饥饿）：$\text{Lips}_t > \text{Teeth}_t > \text{Jaw}_t \Rightarrow \text{Alligator}_t = +1$（满仓）
- 空头排列（吃饱）：$\text{Lips}_t < \text{Teeth}_t < \text{Jaw}_t \Rightarrow \text{Alligator}_t = -1$（空仓）
- 缠绕（沉睡）：维持前一日仓位。

#### (2) 第一位智者：动量震荡指标（Awesome Oscillator, AO）
- **原著 / TradingView 标准定义**：$AO_t = \operatorname{SMA}_5\!\left(\frac{H+L}{2}\right) - \operatorname{SMA}_{34}\!\left(\frac{H+L}{2}\right)$
- **【PDF 勘误】招商 PDF 第 9 页原文误写为**：$AO_t^{\text{PDF}} = \operatorname{SMA}_5\!\left(\frac{H-L}{2}\right) - \operatorname{SMA}_{34}\!\left(\frac{H-L}{2}\right)$（实际刻画的是**日内振幅加速度**而非价格动量！）
- 信号规则：连续 3 日严格上行 $\Rightarrow AO_t = +1$；连续 3 日严格下行 $\Rightarrow AO_t = -1$；否则维持/无信号。

#### (3) 第二位智者：分形突破（Fractal）
- **标准定义（PDF p. 11 图 9）**：至少 5 根连续 K 线构成上分形（中间第 3 根 `High` 严格高于左右各 2 根 `High`，兼容 6 根平顶形态）与下分形（中间第 3 根 `Low` 严格低于左右各 2 根 `Low`）。
- 信号规则：若 T 日收盘价向上突破最近已确认上分形的最高价 $\Rightarrow \text{Fractal}_t = +1$；向下跌破最近已确认下分形的最低价 $\Rightarrow \text{Fractal}_t = -1$；否则维持前一日信号。

#### (4) 第三位智者：MACD 零轴分区过滤
标准默认参数 `(12, 26, 9)`：$\text{DIF} = \operatorname{EMA}_{12}(C) - \operatorname{EMA}_{26}(C)$，$\text{DEA} = \operatorname{EMA}_{9}(\text{DIF})$，$\text{Hist} = 2(\text{DIF}-\text{DEA})$。
- 看多（$\text{MACD}_t = +1$）：$\text{DIF}$ 上穿 $\text{DEA}$ 且能量柱由绿转红，**且位于零轴上方或零轴附近**（剔除弱势水下金叉）；
- 看空（$\text{MACD}_t = -1$）：$\text{DIF}$ 下穿 $\text{DEA}$ 且能量柱由红转绿，**且位于零轴下方或零轴附近**（剔除强势水上死叉）。
> 注：PDF 未量化“零轴附近”的具体数值阈值。

#### (5) 多信号非对称组合规则（严进宽出）
- **鳄鱼线 + AO**：买 $\text{AND}(\text{Alligator}=1,\; \text{AO}=1)$；卖 $\text{OR}(\text{Alligator}=-1,\; \text{AO}=-1)$
- **鳄鱼线 + AO + 分形**：买 $\text{AND}(\text{Alligator}=1,\; \text{OR}(\text{AO}=1, \text{Fractal}=1))$；卖 $\text{OR}(\text{Alligator}=-1, \text{AO}=-1, \text{Fractal}=-1)$
- **完整版（鳄鱼线 + AO + 分形 + MACD）**：买 $\text{AND}(\text{Alligator}=1,\; \text{OR}(\text{Fractal}=1, \text{MACD}=1))$（**注意买条件移除了 AO=1**）；卖 $\text{OR}(\text{Alligator}=-1, \text{AO}=-1, \text{Fractal}=-1, \text{MACD}=-1)$；其余维持前一日仓位。

#### (6) 股债配置与四宽基轮动
- **股债配置**：权益空仓期（占比约 79.25%）切换配置**中债-新综合财富（总值）指数（`CBA00101.CS`）**。
- **指数轮动**：在 `{上证 50, 沪深 300, 中证 500, 中证 1000}` 上独立运行完整鳄鱼线择时信号；若四指数均看空，加债版切换配置 `CBA00101.CS`（注：PDF 未详述多指数同时看多时的具体等权或优选分配细则）。

### 2.2 报告实证结果核验（2005-01-04 至 2024-04-16，未扣费用）

#### 沪深 300 择时策略逐级消融（PDF 表 1–5）
| 策略 | 年化收益 | 最大回撤 | 夏普 | 卡玛 | 年换手次数 | 交易次数 | 平均持有(天) | 空仓占比 | 胜率 | 盈亏比 | 单次均收益 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 沪深 300 基准 | 6.85% | 72.46% | 0.25 | 0.09 | — | — | — | — | — | — | — |
| 鳄鱼线 | 10.58% | 45.58% | 0.54 | 0.23 | 12.12 | 117 | 22 | 45.98% | 48.72% | 2.27 | 2.31% |
| + AO | 9.29% | 18.85% | 0.82 | 0.49 | 13.77 | 133 | 8 | 78.34% | 48.12% | 2.70 | 1.44% |
| + AO + 分形 | 10.70% | 16.87% | 0.93 | 0.63 | 14.71 | 142 | 7 | 77.36% | 48.59% | 2.86 | 1.52% |
| + AO + 分形 + MACD | **11.71%** | **15.96%** | **1.05** | **0.73** | 12.12 | 117 | 8 | 79.25% | **52.14%** | **3.19** | **1.99%** |
| 股债配置（切中债新综指） | **15.96%** | **14.86%** | **1.43** | **1.07** | 未报告 | 未报告 | 未报告 | — | 未报告 | 未报告 | 未报告 |

> **PDF 文表不一致勘误**：p. 12 正文写“共交易 69 次”，但表 3 写 `交易次数 142`；p. 15 正文写“共交易 61 次，平均每次持有 16 天左右”，但表 4 写 `交易次数 117，平均持有天数 8`（恰好差约 2 倍，疑为单边/双边口径修改后未同步正文）。

#### 跨宽基股债配置与四指数轮动（PDF 表 6–7）
| 标的 / 策略 | 策略年化 | 基准年化 | 策略最大回撤 | 基准最大回撤 | 策略夏普 | 策略卡玛 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 上证指数（股债） | 12.59% | 4.74% | 12.27% | 72.41% | 1.19 | 1.03 |
| 上证 50（股债） | 12.47% | 5.73% | 11.79% | 73.03% | 1.12 | 1.06 |
| 中证 500（股债） | 14.41% | 9.05% | 17.34% | 72.30% | 1.01 | 0.83 |
| 中证 1000（股债） | 16.98% | 9.01% | 17.08% | 72.89% | 1.18 | 0.99 |
| 中证全指（股债） | 14.06% | 7.80% | 16.23% | 71.63% | 1.20 | 0.87 |
| 万得全 A（股债） | 13.38% | 9.41% | 16.00% | 70.59% | 1.14 | 0.84 |
| 四指数轮动（纯权益） | 17.14% | 5.70%~9.01% | 20.80% | 72.30%~73.03% | 1.08 | 0.82 |
| **四指数轮动（加债券）** | **21.01%** | 5.70%~9.01% | **15.89%** | 72.30%~73.03% | **1.32** | **1.32** |

（注：PDF 明确未报告交易成本扣减后的业绩，仅给出年换手 `12~15 次`；按双边 `0.15%` 估算纯权益成本拖累约 `1.8%~2.2%/年`。）

### 2.3 QuantsPlaybook 源码逐行审计（发现前视偏差与多处错配）

1. **【严重前视偏差】`zs_timing_strategy.ipynb` Cell 54 & Cell 58**：前文单模块回测（Cell 6/15/27/40/48）均执行了 `entries.shift(1)` 以实现 T 日信号 T+1 开盘成交；但最后合成策略（含叠加北向资金与研报合成版）**漏掉了 `.shift(1)`**，直接将 T 日收盘信号传入 `vbt.Portfolio.from_signals(price=open_df, entries=entries, exits=exits)`，造成 **T 日开盘价按 T 日收盘信号成交（1 日前视偏差）**。
2. **【公式错误 / 照抄 PDF 笔误】`src/SignalMaker.py:216-237`**：`calculate_ao()` 按 PDF 笔误计算 `median_price = (high_df - low_df) * 0.5`，而非标准 `(high + low) * 0.5`。因此该复现实际测试的是“振幅差均线”，需分别对比验证 `(H+L)/2` 与 `(H-L)/2` 两个版本。
3. **【定义错误】`src/SignalMaker.py:397-409` (`get_fractal_signal`)**：
   - 使用 **3-bar 分型**且同时校验 `high` 与 `low`（类缠论顶底分型），而非 Bill Williams 的 **5-bar 分型**；
   - 突破条件写成 `close_df > close_df.shift(3)`，而非突破最近确认上分形的最高价；
   - 信号数组全为整数 `{1, 0, -1}`（无 `NaN`），导致 `signal.ffill()` **完全失效**，无法维持前日状态。
4. **【逻辑与规则失配】**：
   - `src/SignalMaker.py:452-490` (`macd_classify_cols`)：严格限定 `dif >= 0 & dea >= 0 & hist >= 0`（看多）与 `< 0`（看空），遗漏“零轴附近”容忍区间；
   - `zs_timing_strategy.ipynb` Cell 37：`exits` **漏掉 `fractal_signal == -1`**；
   - `src/SignalMaker.py:139-169`：因 `alligator_signal` 等被 `ffill` 为持续状态，造成 115 个同时触发 `entry` 与 `exit` 的冲突日（Cell 28）。
5. **【代码瑕疵与缺漏】**：
   - `src/utils.py:67-86` (`get_shift`)：非 0 轴分支 `filler = np.nan * np.ones((periods, arr.shape[1]))` 形状转置错误；
   - 笔记本未实现 PDF 中的**股债配置**与**四宽基指数轮动**策略，且新增了 PDF 中不存在的**北向资金分位择时模块**（Cell 44–55）。

---

## 3. 多资产迁移与落地评估

### A 股低频/中频（`Ashare_LFT`）
- **适用场景**：宽基指数 / ETF 日频择时与“固收+”股债动态仓位切换（空仓期切短融 ETF / 国债 ETF，避免 79% 空仓时间的现金拖累）。
- **落地注意**：报告假设零交易成本，实盘需补扣双边印花税/佣金/ETF 冲击成本（宽基 ETF 约单边 2~3bp），并重点测试将 PDF 的 `(H-L)/2` 改为标准 `(H+L)/2` 及严格补齐 5-bar 分型后的样本外表现。注意空仓占比极高（约 79%），收益对少数大趋势波段高度敏感。

### 商品期货 / 股指期货 / 国债期货（`Futures`）
- **可直接用于分钟/日频 CTA**：**是（极佳契合）**。Bill Williams 的鳄鱼线本就源于美国 CTA 商品期货与外汇交易，参数 `(13, 8, 5, 3)`、`(5, 34)`、`(12, 26, 9)` 完全通用且无需复杂特征工程，可直接迁移至股指期货（IF/IH/IC/IM）、国债期货（T/TF/TL）与高趋势性商品板块（黑色/有色/能化）的多空趋势择时（原 A 股仅做多/空仓，期货可对称开启做空腿或按“严进宽出”改写）。
- **可用 500ms 五档快照近似替代 L3**：不需要 L3 数据，纯 OHLCV 即可驱动。
- **依赖逐笔委托无法直接复现**：无此依赖。

### 高频做市/执行（`hft_maker`）
- **状态变量映射**：不直接用于毫秒级报价预测，但可将“沉睡（缠绕）/ 饥饿（多头张口）/ 吃饱（空头张口）”三态鳄鱼线应用于 1m/5m 中低频 regime 过滤——当鳄鱼线处于**沉睡期**时收窄价差积极做市赚取买卖价差，当张口发散进入**趋势期**时拉宽单边报价、收紧库存暴露上限，防止逆势库存积累被趋势单边打穿。
- **延迟/撤单/库存控制**：鳄鱼线滞后平移参数天然具有滤波平滑特性，信号翻转频率极低（日频年换手 12 次），不易引发撤单风暴。

### 可直接落地的候选因子/信号表达式清单
1. `KB_gh_qp_cms_alligator_timing_rot_01_ALLIGATOR_ALIGN`：鳄鱼线三线多空排列信号（13/8/5, shift 8/5/3）。
2. `KB_gh_qp_cms_alligator_timing_rot_02_AO_3D_ACCEL`：AO 动量震荡指标连续 3 日同向信号（同时记录标准 `(H+L)/2` 与 PDF 笔误 `(H-L)/2`）。
3. `KB_gh_qp_cms_alligator_timing_rot_03_FRACTAL_BREAKOUT`：Bill Williams 5-bar 分形高低点突破信号。
4. `KB_gh_qp_cms_alligator_timing_rot_04_MACD_ZONE_FILTER`：MACD (12/26/9) 零轴分区过滤多空信号。
5. `KB_gh_qp_cms_alligator_timing_rot_05_COMBINED_EQ_BOND`：鳄鱼线 + 三智者复合择时与股债切换策略。
6. `KB_gh_qp_cms_alligator_timing_rot_06_MULTI_INDEX_ROT`：四宽基指数鳄鱼线轮动策略（含债券兜底）。
