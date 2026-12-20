---
schema_version: '2.0'
doc_id: gh_qp_gfzq_llt
title: 低延迟趋势线（LLT）与交易性择时（广发证券 2013）
source_type: broker_pdf
institution: 广发证券
institution_type: sellside_broker
source_channel: github_quantsplaybook
series: 短线择时策略研究之三
authors:
- 安宁宁
- 张超
report_date: '2013-07-26'
year: '2013'
publish_date: '2013-07-26'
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
- futures_index
- futures_commodity
- futures_treasury
migration_matrix:
  cn_equity: direct
  futures_commodity: native
  futures_index: native
  futures_treasury: direct
  etf_lof: native
  convertible_bond: direct
  options: unassessed
research_domain: timing_regime
strategy_tracks:
- signal_processing_timing
- cta_trend_momentum
- technical_morphology
economic_l1:
- momentum_trend
economic_l2:
- ts_momentum
- breakout_technical
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- signal_processing
- time_series_signal
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2013/广发证券/2013-07-26_gh_qp_gfzq_llt_low_lag_trendline.md
abstract: 广发证券短线择时策略研究之三引入二阶低通滤波器构造低延迟趋势线 LLT，在保留平滑去噪的同时将极低频群延迟从一阶 EMA（α=0.05 时约 19 日）压降至接近 0。复现 Notebook 进一步对比并合成了分形自适应移动平均 FRAMA 与赫尔移动平均 HMA。经核验 PDF 原件实际发布日期为 2013-07-26（文件名误标为 20170303）。
---

# 低延迟趋势线（LLT）与交易性择时（广发证券 2013）

## 1. 元数据与来源说明

- **报告标题**：《低延迟趋势线与交易性择时——短线择时策略研究之三》
- **作者与机构**：广发证券发展研究中心 — 安宁宁（S0260512020003）、联系人张超
- **发布日期**：**2013-07-26**（20 页；*日期勘误*：文件夹内 PDF 文件名误标为 `20170303-广发证券-低延迟趋势线与交易择时.pdf`，经核验 PDF 封面与元信息实际创建/发布日期为 `2013 年 7 月 26 日`）
- **开源复现仓库**：`https://github.com/hugo2046/QuantsPlaybook`（路径：`C-择时类/低延迟趋势线与交易择时/`）
- **核验文件**：
  - PDF：`20170303-广发证券-低延迟趋势线与交易择时.pdf`
  - 代码：`py/低延迟趋势线与交易择时.ipynb`

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 二阶低通滤波低延迟趋势线（LLT）

传统 EMA 等价于一阶低通滤波器，在 $\alpha=0.05$ 时极低频处群延迟高达约 **19 个交易日**；过渡带过宽导致平滑与滞后不可兼得。广发借鉴信号处理理论设计二阶低通滤波器（原报告公式 (12)）：
$$H_5(z) = \frac{\text{LLT}(z)}{\text{price}(z)} = \frac{(\alpha - \alpha^2/4) + (\alpha^2/2)z^{-1} - (\alpha - 3\alpha^2/4)z^{-2}}{1 - 2(1-\alpha)z^{-1} + (1-\alpha)^2 z^{-2}}$$
展开为时域二阶递归差分方程（对应 `cal_LLT` 实现）：
$$\text{LLT}_t = \left(\alpha - \frac{\alpha^2}{4}\right) P_t + \frac{\alpha^2}{2} P_{t-1} - \left(\alpha - \frac{3\alpha^2}{4}\right) P_{t-2} + 2(1-\alpha)\,\text{LLT}_{t-1} - (1-\alpha)^2\,\text{LLT}_{t-2}$$
其中参数 $\alpha$ 与等效均线窗口 $d$ 的换算关系为：
$$\alpha = \frac{2}{d+1}$$
- **群延迟特性**：$\tau_5(\omega) = -\frac{d}{d\omega}\arg[H_5(e^{i\omega})]$，在极低频附近延迟**接近于 0**，且截止频率内全频段延迟显著低于 MA 和 EMA。
- **切线法交易规则**：计算一阶前向差分斜率 $k_t = \text{LLT}_t - \text{LLT}_{t-1}$；$k_t > 0$ 看多，$k_t < 0$ 看空，$k_t = 0$ 维持前仓位。拐点处斜率容易在零附近震荡形成高频反复试错，相当于内嵌了隐式止损机制（广发称之为“交易性择时”）。

### 2.2 Notebook 拓展：FRAMA 与 HMA 自适应/低滞后均线

`低延迟趋势线与交易择时.ipynb` 在复现 LLT 外，额外引入两种业界经典低滞后均线并与 LLT 等权合成：

1. **分形自适应移动平均（FRAMA）**（窗口 $2T$，拆为近段 $W_1=[t-T+1, t]$ 与远段 $W_2=[t-2T+1, t-T]$）：
   $$N_1 = \frac{\max_{W_1} P - \min_{W_1} P}{T}, \quad N_2 = \frac{\max_{W_2} P - \min_{W_2} P}{T}, \quad N_3 = \frac{\max_{W_1\cup W_2} P - \min_{W_1\cup W_2} P}{2T}$$
   $$D_t = \frac{\log(N_1 + N_2) - \log(N_3)}{\log 2}, \qquad \alpha_t = \text{clip}\!\left(\exp[-4.6(D_t - 1)],\; 0.01,\; 0.2\right)$$
   $$\text{FRAMA}_t = \alpha_t P_t + (1 - \alpha_t)\text{FRAMA}_{t-1}$$
   > *实现注记*：标准 FRAMA 定义使用区间最高价 `high` 和最低价 `low`；Notebook 实现直接对 `close` 序列求 `max/min`，且将 $\alpha$ 上限截断在 `0.2` 以抑制高频扰动。

2. **赫尔移动平均（HMA）**（Alan Hull）：
   $$\text{HMA}_t(T) = \text{WMA}\!\left(2\cdot\text{WMA}(P_t, \lfloor T/2\rfloor) - \text{WMA}(P_t, T),\; \lfloor\sqrt{T}\rfloor\right)$$

3. **三滤波器等权趋势合成因子**（Notebook Cell 40–42）：
   $$X_t = \frac{1}{3}\Big(\Delta \text{LLT}_{t-1}(d) + \Delta \text{FRAMA}_{t-1}(d+60) + \Delta \text{HMA}_{t-1}(d+60)\Big)$$

### 2.3 报告实证结果核验（2013 PDF 原文，2005/9/6–2013/6/28）

**表 1：MA 均线择时（上证指数，多空双向，零成本）**

| 参数 | 择时次数 | 累积收益率 | 收益率标准差 | 盈利比率 | 最大回撤 | 盈利/亏损次数 |
|---|---:|---:|---:|---:|---:|---|
| MA20 | 136 | 348.84% | 8.97% | 36.76% | -30.88% | 50 / 86 |
| MA30 | 118 | 324.21% | 8.97%~10.55% | 33.90% | -33.45% | 40 / 78 |
| MA60 | 50 | 669.69% | 28.29% | 36.00% | -15.90% | 18 / 32 |
| MA90 | 58 | 1143.20% | 47.21% | 46.55% | -13.92% | 27 / 31 |

*(注：PDF 表格列对对齐核验自 `gf_llt_2013.txt` L800–878，MA30 收益标准差原文为 10.55%，MA60 为 28.29%，MA90 为 47.21%。)*

**表 2：LLT 趋势线择时（上证指数，多空双向，零成本）**

| 参数 | 择时次数 | 累积收益率 | 收益率标准差 | 盈利比率 | 最大回撤 | 盈利/亏损次数 |
|---|---:|---:|---:|---:|---:|---|
| d=20 | 182 | 528.27% | 8.29% | 36.81% | -26.96% | 67 / 115 |
| d=30 | 130 | 1076.47% | 9.67% | 41.54% | -21.35% | 54 / 76 |
| d=60 | 96 | 683.55% | 10.51% | 37.50% | -29.80% | 36 / 60 |
| d=90 | 81 | 407.27% | 17.80% | 27.16% | -26.94% | 22 / 59 |

**表 3：LLT 趋势线 ETF 实盘模拟（双边 0.2% 成本 + 融券年化 8.6%）**

| ETF | 样本天数 | 交易次数 | 平均周期(天) | 累积收益 | 年化收益 | 盈利比率 | 最大回撤 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 50ETF | 1932 | 98 | 19.71 | 6266.64% | 68.98% | 59.18% | -5.21% |
| 100ETF | 1646 | 91 | 18.09 | 5060.42% | 79.43% | 52.75% | -12.26% |
| 180ETF | 1633 | 80 | 20.41 | 1748.85% | 54.63% | 67.50% | -13.26% |
| 300ETF | 165 | 14 | 11.79 | 19.55% | 30.22% | 64.29% | -7.21% |

> **关键警告与复现说明**：表 3 的 50ETF/100ETF/180ETF 高年化收益极大程度受 2006–2008 年单边牛熊及融券成本固定假设驱动，不可直接外推为近年实盘期望收益。此外 `低延迟趋势线与交易择时.ipynb` 作者明确注记：复现使用 **沪深 300**（而非上证指数）且采用 `diff().shift(1)`，导致净值曲线与 2013 研报存在较大差异（Notebook 无数值表输出）。

---

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)
- 宽基 ETF 及行业 ETF 的中短线趋势过滤（如 `d=30` 或 `d=40` 的 LLT 斜率）可直接作为动量/轮动组合的止损或趋势状态开关；在股票截面选股上可将 `LLT_slope / close` 作为低延迟短周期动量因子使用。
- 鉴于 2013 年后 A 股震荡与高频均值回归特征增强，单一 `LLT_slope > 0` 切换易产生拐点磨损（交易次数多、胜率约 37%~42%），建议结合 **ATR 死区过滤** 或 **FRAMA 分形维数 $D$** 动态降频。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)
- **可直接用于分钟/日频 CTA**：**原生适用！** LLT 是经典 CTA 时序趋势追踪中 EMA/双均线的直接升级替代品（二阶 IIR 滤波器），仅依赖收盘价序列，内存状态仅需 4 个标量 $(P_{t-1}, P_{t-2}, \text{LLT}_{t-1}, \text{LLT}_{t-2})$。
  - **推荐落地形态**：
    1. 将硬切换 `sign(diff(LLT))` 改为 **波动率归一化连续动量得分** `z = (LLT_t - LLT_{t-1}) / ATR_N`，以消除拐点频繁反手的滑点成本；
    2. 在趋势型商品（铜、原油、铁矿、黄金、甲醇）及股指期货（IF/IM/IC）上多周期（`d=20, 40, 60`）与 **FRAMA 分形维数** 联合做 regime 切换：低 $D$（趋势市）提高 LLT 仓位权重，高 $D$（震荡市）降仓或切换均值回归；
    3. 国债期货（T/TF/TL）在长趋势行情中噪音低，二阶低通滤波几乎零延迟特性优势显著。
- **可用 500ms 五档快照近似替代 L3**：不需要逐笔委托；在高频 CTA 中可直接将 **500ms 中间价 (midprice) 或微价格 (microprice)** 送入递归 LLT 滤波器获取零相位漂移的短时趋势估计。
- **依赖逐笔委托无法直接复现**：**无**。

### 3.3 高频做市/执行 (`hft_maker`)
- **极佳的低延迟微价格趋势器**：LLT 的二阶差分方程每 tick 仅需 **5 次乘法 + 4 次加法**、零循环、零历史窗口缓存，极其适合在 C++/Rust 行情线程实时运行于 `microprice` 或 `midprice` 上。
- **状态变量与控制映射**：
  - 将 $\Delta \text{LLT}_t(\alpha_{\text{fast}})$ 作为 **短时公平价漂移项 (drift/alpha)** 叠加至做市商公允价 $S^* = \text{mid} + \kappa \cdot \Delta \text{LLT}_t$；
  - 将 $\text{LLT}_{\text{fast}} - \text{LLT}_{\text{slow}}$ 的过零点或斜率符号反转作为 **主动撤单 / 重报价触发条件**（相较于传统 EMA 交叉可抢先数个 tick 规避趋势突破引起的逆向选择）；
  - 当 **FRAMA 估得 $D_t > 1.6$**（强噪声震荡）时，说明价格近似布朗运动/均值回归，可收窄价差并增大双边挂单量赚取买卖价差；当 $D_t < 1.3$（单边分形趋势）时，收紧库存上限并单边扩大逆势侧价差。

### 3.4 可直接落地的候选因子/信号表达式清单
1. `KB_gh_qp_gfzq_llt_01_LLT_SLOPE`：`diff(llt(close, alpha=2/(d+1)), 1) / close`（典型 $d=30$）
2. `KB_gh_qp_gfzq_llt_02_FRAMA_SLOPE`：`diff(frama(close, 2*T, clip_max=0.2), 1) / close`（典型 $2T=40$）
3. `KB_gh_qp_gfzq_llt_03_HMA_SLOPE`：`diff(wma(2*wma(close, T/2) - wma(close, T), sqrt(T)), 1) / close`
4. `KB_gh_qp_gfzq_llt_04_LLT_FRAMA_HMA_COMP`：`(diff(llt(close, d)) + diff(frama(close, d+60)) + diff(hma(close, d+60))) / 3`
