---
schema_version: '2.0'
doc_id: pdf_htsc_cyc11_turning_point_2018
title: 市场拐点的判断方法——华泰金工市场周期系列研究（十一）
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券研究所
series: 华泰周期系列研究
authors:
- 林晓明
- 黄晓彬
report_date: '2018-05-07'
year: '2018'
publish_date: '2018-05-07'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cross_border
primary_assets:
- equity
- multi_asset
applicable_assets:
- equity
- multi_asset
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
- macro_cycle_clock
- signal_processing_timing
economic_l1:
- macro_cross_asset
- momentum_trend
economic_l2:
- growth_inflation_credit
- ts_momentum
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- signal_processing
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: local://raw_sources/github/track_b/huatai-finengi-report/【华泰金工】周期系列11：市场拐点的判断方法20180507.pdf
digest_rel_path: digests/2018/华泰证券/2018-05-07_htsc_cyc11_turning_point_lead.md
abstract: 华泰周期系列第 11 篇（林晓明/黄晓彬，2018-05-07）严格从周期几何布朗运动出发，先通过 ADF 平稳性、QQ 正态性与 Ljung-Box 自相关检验确立“对数价格非平稳含趋势、对数环比近似白噪声（周期解释力 <10%）、对数同比是天然去趋势去噪滤波器（三周期拟合 R^2 达 40%–63%，且 42 个月基钦短周期能量最强）”，随后通过三角和差化积严格推导 n 期对数差分相对去趋势对数价格的精确相位领先定理：Delta_n = (T - 2n)/4（对 T=42 个月基钦周期，Delta_n = 10.5 - 0.5n -> 12 个月同比序列精准领先价格拐点 4.5 个月！1 个月环比领先 10.0 个月，环比领先同比 5.5 个月且与周期 T 无关）。利用 1995–2018 全球四大股指（上证/深成/恒指/标普 500）做 42m 高斯线谱滤波（同比领先均值 4.764m，正弦分量 4.789m）与全频段交叉谱分析（上证 4.510m/相干谱 0.827、深成 4.572m、恒指 4.468m、标普 3.879m），实测相位差相对理论值 4.5 个月偏离 <5%，并据此精准预警 2018 年 Q1 为全球股市本轮周期顶部拐点。【审计捕获】第 13 页正文出现低级算术笔误：刚推导完 Delta_n = 10.5 - 0.5n，紧接着代入 n=1 却算成“领先 9 个月”（正确值为 10.0 个月，与第 14–15 页表 22/27 所列理论值 10 自相矛盾！）；另高斯带通/全样本傅里叶在实盘右端点存在滤波滞后与端点重绘限制。
---

# 市场拐点的判断方法——华泰金工市场周期系列研究（十一）

## 1. 为何用“对数同比”而非价格或环比识别周期拐点
假设资产价格服从周期几何布朗运动：$\ln S(t) = C + \mu t + \sum_{i=1}^N A_i \sin(\omega_i t + \varphi_i) + \varepsilon(t)$。对 1995–2018 年上证综指、深证成指、恒生指数与标普 500 月频序列的系统统计检验表明：
1. **对数价格 $\ln S(t)$**：ADF 检验 $p \in [0.941, 0.996]$（强非平稳），受长期趋势项 $\mu t$ 主导，频谱能量被低频趋势掩盖；
2. **对数环比 $\ln(S_t/S_{t-1})$**：Ljung-Box 自相关检验在 1% 水平全不显著（恒指 $p=0.453$、标普 $p=0.541$），QQ 图近似正态白噪声，三周期回归拟合优度 $R^2$ 仅 **`4.6%–8.3%`**；
3. **对数同比 $\ln(S_t/S_{t-12})$**：既完全消除了线性趋势 $\mu t$（ADF $p \in [0.001, 0.012]$ 严格平稳），又滤除高频月度噪声（LBQ $p=0$ 强自相关），三周期回归 $R^2$ 高达 **`39.7%`（上证）/`42.1%`（深成）/`46.4%`（恒指）/`63.4%`（标普 500）**，其中 **42 个月基钦短周期** 单因子解释力达 `19.8%–38.0%`、能量最强且变化最快。

## 2. 精确相位领先闭式定理（核心公式贡献！）
设去趋势对数价格的单一主周期为 $T$（角频率 $\omega = 360^\circ/T$），即 $x(t) = \cos(\omega t)$。对其作 $n$ 期差分 $\Delta_n x(t) = \cos(\omega t) - \cos(\omega(t-n))$，由三角和差化积严格推导：
$$\Delta_n x(t) = -2\sin\!\left(\frac{\omega n}{2}\right)\sin\!\left(\omega t - \frac{\omega n}{2}\right) = A\cos\!\left(\omega t - \frac{n}{T}\cdot 180^\circ + 90^\circ\right)$$
由此得 **$n$ 期差分相对价格序列的精确领先时间 $\Delta n$** 与 **任意两差分序列（$n_1$ vs $n_2$）之间的周期无关相位差**：
$$\Delta n(\text{ret}_n, \ln p) = \frac{T - 2n}{4}, \qquad \Delta n(\text{ret}_{n_1}, \text{ret}_{n_2}) = \frac{n_2 - n_1}{2}$$
代入基钦短周期 **$T = 42$ 个月**：
- **同比（$n = 12$）领先价格序列**：$\Delta n = (42 - 24)/4 = \mathbf{4.5\text{ 个月}}$；
- **环比（$n = 1$）领先价格序列**：$\Delta n = (42 - 2)/4 = \mathbf{10.0\text{ 个月}}$；
- **环比（$n = 1$）领先同比（$n = 12$）**：$\Delta n = (12 - 1)/2 = \mathbf{5.5\text{ 个月}}$（与周期长度 $T$ 完全无关！）。

## 3. 双重频域实证检验（1995–2018 全球四大股指）

| 实证方法 | 领先关系 | 上证综指 | 深证成指 | 恒生指数 | 标普 500 | 均值 / 特征 | 理论值 |
|---|---|---:|---:|---:|---:|---:|---:|
| **42m 高斯滤波** | 同比领先价格（月） | `5.155` | `5.436` | `4.509` | `3.966` | **`4.764`** | `4.5` |
| **42m 线谱正弦分量** | 同比领先价格（月） | `4.955` | `5.136` | `4.500` | `4.566` | **`4.789`** | `4.5` |
| **全频段交叉谱（短周期）** | 同比领先价格（月） | **`4.510`**（相干 `0.827`） | **`4.572`** | **`4.468`** | **`3.879`** | `4.357` | `4.5` |
| **全频段交叉谱（短周期）** | 环比领先同比（月） | `5.482` | `5.520` | `5.448` | `5.434` | **`5.471`** | `5.5` |
| **全频段交叉谱（中周期 ~100m）** | 同比领先价格（月） | `18.791` | `25.302` | `16.151` | `16.652` | 匹配 $(T-24)/4$ | `19.0`（$T=100$） |

- **实战择时检验（事后高光）**：2017 年底全球 13 个主要股指同比 42m 滤波全部拐头向下，叠加 4.5 个月相位差预判 2018 Q1–Q2 为本轮全球股市大顶、下一轮上行机会在 2019 年下半年——事后 2018 年全球股市单边大跌精准兑现。

## 4. 重大审计捕获与工程警示
1. **【第 13 页低级算术自相矛盾】**：公式刚推出 $\Delta n = 10.5 - 0.5n$，紧接着原文写“代入 $n=1$，环比序列比对数价格序列领先 **9 个月**”——显然错算（$10.5 - 0.5 = \mathbf{10.0}$），且第 14、15 页图表 22 与图表 27 表格理论列均写 **`10`**！另同页差分公式下标错写为 $\Delta\phi(\text{lnret}_{n1}, \text{lnret}_{n1})$（漏写 $n_2$）。
2. **【滤波端点重绘与“伪领先”陷阱】**：同比序列天然提前于价格 4.5 个月是**数学恒等式（差分求导把余弦相位前移）**，但**同比拐点本身在实时交易中无法零延迟确认**——使用双边高斯滤波或全样本 FFT 会引入未来信息，若改用因果单边滤波（如滑动均线/HP 单边）又会吃回数月相位滞后！实盘中该公式的真正价值在于**校准宏观/商品同比指标（如 PPI/CRB/库存同比）与资产价格拐点的正确时间对齐偏移量**。

## 5. 跨资产 / 期货迁移评估
- **商品期货 & 股指/国债宏观择时（`direct`）**：公式 $\Delta n = (T - 2n)/4$ 对所有存在库存周期的宏观与大宗商品价格序列（如 CRB、铜、螺纹钢、PPI 同比）**完全普适**！当宏观策略使用 `12 个月同比增速`（$n=12$）预测标的绝对价格拐点时，必须显式计入约 `3.5–5` 个月的数学相位超前（而非把同比见顶等同于现货价格立刻见顶，否则极易过早做空被主升浪尾段轧空！）。
