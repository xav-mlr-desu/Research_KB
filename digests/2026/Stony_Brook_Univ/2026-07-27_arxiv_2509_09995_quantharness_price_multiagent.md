---
schema_version: '2.0'
doc_id: arxiv_2509_09995
title: 'QuantHarness: Price-Driven Multi-Agent LLMs for High-Frequency Trading'
source_type: academic_paper
institution: Stony_Brook_Univ
institution_type: academic
source_channel: arxiv
series: arXiv Preprint
authors:
- Fei Xiong
- Xiang Zhang
- Aosong Feng
- Siqi Sun
- Chenyu You
report_date: '2026-07-27'
year: '2026'
publish_date: '2026-07-27'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
applicable_assets:
- futures_index
- futures_commodity
- etf_lof
- fx_crypto
- equity
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: ai_ml_infrastructure
strategy_tracks:
- technical_morphology
- cta_trend_momentum
- dl_rl_gp_mining
economic_l1:
- momentum_trend
- network_graph_alt
- ml_composite_meta
economic_l2:
- breakout_technical
- similarity_pattern
- ts_momentum
input_freq: intraday_multi_min
holding_horizon: intraday
data_tiers:
- price_intraday_1m
reproducibility: needs_feature_eng
methodology:
- nlp_llm
- time_series_signal
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- arXiv:2509.09995
source_url: https://arxiv.org/abs/2509.09995
digest_rel_path: digests/2026/Stony_Brook_Univ/2026-07-27_arxiv_2509_09995_quantharness_price_multiagent.md
abstract: QuantHarness（原文件名 QuantAgent，arXiv:2509.09995v4）提出完全基于 OHLC K 线的四智能体多模态框架（Indicator/Pattern/Trend/Risk+Decision），在无新闻/文本输入下于 1h/4h 周期跨越 BTC、原油 CL、股指期货 ES/NQ、ETF/指数 QQQ/SPX/DJI 及 VIX 上验证未来 3 根 K 线方向预测与止盈止损约束收益，并坦诚披露 1–15 分钟超短周期精度下降及 LLM 推理延迟难以真实现高频的局限。
---

# QuantHarness（原 QuantAgent）：纯价格驱动的多智能体短周期交易决策框架

## 1. 元数据与来源说明

- **论文标题**：*QuantHarness: Price-Driven Multi-Agent LLMs for High-Frequency Trading*（*注：本地 PDF 文件名为 `2509.09995_QuantAgent_SBU_2025.pdf`，但 v4 PDF 正文已更名为 **QuantHarness***）
- **作者与机构**：Fei Xiong†（SBU/CMU）, Xiang Zhang†（UBC）, Aosong Feng（Yale）, Siqi Sun（Fudan）, Chenyu You（Stony Brook University）
- **发表与日期**：arXiv:2509.09995v4 `[cs.CE]`（2026-07-27）
- **来源链接**：[arXiv:2509.09995](https://arxiv.org/abs/2509.09995)｜开源代码：`https://github.com/Y-Research-SBU/QuantHarness`
- **本地核验来源**：`raw_sources/github/arxiv_pdfs/2509.09995_QuantAgent_SBU_2025.pdf`（全 32 页文本提取核验）

## 2. 核心逻辑、精确公式与实现口径

### 2.1 四智能体 + 决策层架构（LangGraph 编排）

仅输入纯 OHLC K 线数据（不依赖新闻/财报/社媒文本），解耦为：
1. **IndicatorAgent（Section 3.1 & Appendix G）**：调用工具计算 5 个经典技术指标——RSI、MACD、ROC、Stochastic（%K/%D）、Williams %R。Appendix G 明确给出 MACD 公式与参数：
   $$E_t = \alpha P_t + (1 - \alpha) E_{t-1}, \quad \alpha = \frac{2}{N+1}$$
   $$M_t = E_t^{(f)} - E_t^{(s)} \;\; (N_f = 12, N_s = 26), \qquad S_t = E_{M_t} \;\; (N_{\text{sig}} = 9)$$
2. **PatternAgent（Section 3.2 & Appendix C.2）**：将原始 OHLC 渲染为简化 K 线图，由多模态 LLM 匹配 16 种经典形态库（Inverse H&S, Double Bottom, Rounded Bottom, Hidden Base, Falling/Rising Wedge, Ascending/Descending Triangle, Bullish/Bearish Flag, Rectangle, Island Reversal, V-shaped Reversal, Rounded Top/Bottom, Expanding/Symmetrical Triangle），输出结构、趋势偏向与对称性总结。
3. **TrendAgent（Section 3.3 & Algorithm 1）**：基于滚动局部高点与低点通过 OLS 拟合上阻力线 $R_t(x)=m_r x + b_r$ 与下支撑线 $S_t(x)=m_s x + b_s$，计算均值斜率：
   $$\kappa_t = \frac{m_r + m_s}{2}$$
   若 $\kappa_t > \tau$ 判为 `Uptrend`，$\kappa_t < -\tau$ 判为 `Downtrend`，否则 `Sideways`，并结合两线收敛/平行关系评估趋势稳定性。
4. **RiskAgent & DecisionAgent（Section 3.4 & Section 4）**：强制输出 `LONG` 或 `SHORT`（禁止 `HOLD`），预测未来 **3 根 K 线**方向，并给出止损止盈边界与风报比：
   $$\text{SL} = -\rho \;\; (\rho = 0.0005,\; \text{即 } 0.05\%), \qquad \text{TP} = R = r \cdot \rho, \qquad r \in [1.2, 1.8]$$
   （退出逻辑为未来 3 根 K 线内**最先触发**止损或止盈阈值的价格；*注：Section 4 原文有一处排版笔误写成 `−r is the maximum allowed loss`，上下文及 Eq. 定义实际均为 `ρ` 为止损、`r*ρ` 为止盈*）。

### 2.2 基准构建与核心实验结果

- **数据口径（Appendix E.2–E.3，Table 3–4）**：来源 YFinance / TradingView；每个品种采集 5,000 根历史 4h 和 1h K 线，随机抽取 100 段（每段 100 根连续 K 线，隐藏最后 3 根防泄漏）。覆盖 BTC/USD、CL（原油期货）、DJI、ES（标普500期货）、NQ（纳指100期货）、QQQ、SPX、VIX（4h）及 DAX（1h）。默认上下文窗口 40–50 根 K 线。
- **评估指标**：方向命中率 $\alpha = C/T$（每样本未来 3 根各计 1 次命中，最高 3 分折算百分比）；带止损止盈约束的收盘收益率 $R_{cc}$、最佳 $R_{\max}$、最差 $R_{\min}$。
- **4 小时周期核心结果（Table 2，报告未显式注明手续费扣减口径，且 LLM 具体版本号未在正文中固定披露）**：

| 品种 | Random α(%) | LR α(%) | XGBoost α(%) | **QuantHarness α(%)** | Δα vs Rand | **QH $R_{cc}$** | LR $R_{cc}$ | XGB $R_{cc}$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 45.0 | 46.0 | 45.3 | **50.7** | +12.7% | **0.089** | -0.066 | -0.050 |
| CL | 41.0 | 54.3 | 40.0 | **55.0** | +34.1% | **-0.008** | -0.114 | -0.056 |
| DJI | 47.0 | 52.0 | 47.3 | **52.3** | +11.3% | **0.163** | 0.149 | -0.020 |
| ES | 51.0 | 43.0 | 52.0 | **55.0** | +7.8% | **0.179** | 0.032 | -0.182 |
| VIX | 46.3 | 48.7 | 53.3 | **54.7** | +18.1% | **0.458** | -0.140 | 0.161 |
| NQ | 43.7 | 48.7 | 47.3 | **55.3** | +26.5% | **0.216** | 0.147 | -0.007 |
| QQQ | 47.3 | 56.0 | 52.7 | **59.7** | +26.2% | **0.211** | 0.175 | **0.210** |
| SPX | 47.3 | 59.7 | 60.0 | **63.7** | +34.6% | 0.341 | **0.377** | 0.050 |

- **风险收益指标警示（Table 1）**：论文 Table 1 另行报告了 `AAPL/AMZN/DJI/ES/QQQ/SPX/NQ/VIX` 的 Sharpe/Sortino/累计收益/回撤，可以看到**在绝大部分股指与个股上，简单 40-bar 线性回归（LR）基线的 Sharpe 和累计收益实际上显著高于 QuantHarness**（如 ES: LR Sharpe `0.430` / CumRet `74.50%` vs QH `0.339` / `25.43%`；SPX: LR `0.467` / `77.78%` vs QH `0.179` / `12.52%`；AAPL: QH `-0.155` / `-22.51%`）。且 Table 2 `R_cc` 的单位（% 或 bp）与交易成本未明确注明；1 小时周期仅以折线图（Fig. 5）展示，未附数值表。
- **SPX 连续短周期案例（Section 5.2, Fig. 6）**：10 个步长 5 根重叠窗口方向准确率 `8/10 (80%)`（样本极小，仅作定性参考）。
- **作者自述核心局限（Section 7）**：(1) **1–15 分钟超短周期准确率显著下降**（噪声主导）；(2) **并非真正高频实时**，多 LLM + 视觉工具调用延迟超过 1 分钟机会窗口，实际仅适配 **30min–4h** 级别。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：**需适配（`adapt_needed`）**。A 股存在 T+1 限制、涨跌停且单笔买卖成本约 0.1%–0.2%（远超论文 0.05% 固定止损阈值 `ρ=0.0005`！），直接按 4h 3 根 K 线强制多空且止损 5bp 在 A 股会频繁被噪音扫损并被手续费侵蚀。更合理用法是将 `TrendAgent` 的 OLS 通道斜率 $\kappa_t$ 与收敛度（上下轨斜率差 $m_r - m_s$）提炼为数值化**日频/60min 形态因子**供多因子选股或择时过滤使用。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - *可直接用于分钟/日频 CTA*：**结构直接适用（`direct`，但需重构止损参数与去 LLM 延迟）**。论文直接测试了 ES、NQ、CL 等高流动性期货的 1h/4h K 线，**IndicatorAgent（MACD/RSI/ROC/Stoch/WILLR）+ TrendAgent（OLS 支撑阻力通道斜率 $\kappa_t$）** 完全可**剥离 LLM**、以纯粹向量化代码直接用于商品/股指期货 30min–4h 波段 CTA，并将固定止损 $\rho=0.0005$ 替换为 **ATR 自适应止损**（国债期货基点波动小、跳动规律，适合较低 $\rho$ 或改用绝对 tick 阈值）。
  - *可用 500ms 五档快照近似替代 L3*：无需 L3；本文所有特征均基于 OHLC K 线。
  - *依赖逐笔委托无法直接复现*：无 L3 逐笔委托依赖。
- **高频做市/执行 (`hft_maker`)**：**严禁用于毫秒/秒级报价与下单路径**（论文已证实 1–15m 失效且 LLM 延迟过大）；唯一潜在映射是把 RiskAgent 的动态风报比（1.2–1.8）与 TrendAgent 的上下轨支撑阻力线斜率作为**宏观分钟级趋势开关/库存偏移先验**（离线每 15–60 分钟刷新一次状态机），辅助下层 C++ 做市引擎决定是否倾斜挂单或触发强平。
- **可直接落地的候选因子/信号表达式清单**：
  1. `KB_arxiv_2509_09995_01`：`TrendAgent` 双轨通道均值斜率 $\kappa_t = (m_r + m_s)/2$（纯数值化改造后可用于 CTA 择时与收敛形态识别）。
  2. `KB_arxiv_2509_09995_02`：`IndicatorAgent` MACD(12, 26, 9) 规范公式 $M_t = \text{EMA}_{12}(P) - \text{EMA}_{26}(P), S_t = \text{EMA}_9(M)$。
  3. `KB_arxiv_2509_09995_03`：`RiskAgent` 固定止损/动态风报比退出边界（`SL = ρ, TP = r*ρ, r∈[1.2, 1.8], H=3 bars`；实盘需把 `ρ=0.0005` 替换为波动率自适应值）。
