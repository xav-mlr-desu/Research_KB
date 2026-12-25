---
schema_version: '2.0'
doc_id: gh_hftbacktest_nkaz001
title: 'HftBacktest: High-Frequency Trading Backtesting Tool with Queue Position and Latency Simulation (v0.9.4)'
source_type: academic_paper
institution: nkaz001_hftbacktest
institution_type: independent_research
source_channel: GitHub Open Source
series: Engineering Code Audit
authors:
- nkaz001
report_date: '2025-12-23'
year: '2025'
publish_date: '2025-12-23'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: crypto_global
primary_assets:
- fx_crypto
- futures_index
- futures_commodity
applicable_assets:
- fx_crypto
- futures_index
- futures_commodity
- futures_treasury
- equity
- etf_lof
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: approx_500ms
  futures_index: approx_500ms
  futures_treasury: approx_500ms
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: adapt_needed
research_domain: microstructure_execution
strategy_tracks:
- hft_market_making_lob
- optimal_execution_tca
economic_l1:
- liquidity_microstructure
economic_l2:
- lob_imbalance_depth
- spread_impact_exec
- order_flow_ofi_trade
input_freq: tick_l3
holding_horizon: ultra_hft_sec
data_tiers:
- l2_orderbook_snapshot
- l3_tick_order_trade
reproducibility: needs_feature_eng
methodology:
- closed_form_formula
- time_series_signal
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- GH:nkaz001/hftbacktest
source_url: https://github.com/nkaz001/hftbacktest
digest_rel_path: digests/2025/nkaz001_hftbacktest/2025-12-23_gh_hftbacktest_nkaz001.md
abstract: 开源高频做市与微观结构回测框架 nkaz001/hftbacktest（Rust 核心 v0.9.4 + Numba JIT Python 绑定，commit 5f3ec40，2025-12-23）的逐行源码审计。框架以市场回放为基础，显式建模行情延迟（feed latency）、报单延迟（entry latency）与回报延迟（response latency），提供 ConstantLatency 与实盘插值 IntpOrderLatency（含负延迟表达交易所拥塞拒单）。订单成交仿真覆盖 NoPartialFillExchange 与 PartialFillExchange 两类撮合语义，以及 L2 MBP 下的 RiskAdverseQueueModel、ProbQueueModel（PowerProbQueueFunc/2/3 与 LogProbQueueFunc/2 五种概率核）与 L3 MBO 下的 L3FIFOQueueModel。示例 notebook 完整实现 GLFT 做市网格模型与深度盘口失衡（OBI）做市策略，并给出基于 Binance Futures 实盘延迟与 0.5bp maker 返佣的精确 Polars 绩效汇总（如 OBI BTCUSDT 在 2023-05 的 SR=10.83、2025-01~02 降至 SR=5.37、2025-05~07 进一步降至 SR=3.04）。审计同时揭示两处源码与示例细节：(1) PowerProbQueueFunc 在 front=back=0 时未对 NaN 防护（仅检查 is_infinite）；(2) 示例 measure_trading_intensity 存在已知的半 tick 单位偏移注记。
---

# HftBacktest: 高频做市回测框架源码审计（queue / latency / GLFT / OBI）

## 1. 元数据与来源说明

- **仓库**：`nkaz001/hftbacktest`（<https://github.com/nkaz001/hftbacktest>）
- **版本与提交**：`hftbacktest/Cargo.toml` 版本 `0.9.4`，`commit=5f3ec40b2afb764e0fea112f941ed85523ef4e88`（日期 **2025-12-23**）
- **作者**：`nkaz001`（Rust 核心库 + Python/Numba 绑定 + Binance/Bybit/Hyperliquid collector & connector）
- **机构归属**：`nkaz001_hftbacktest`（`independent_research`）
- **核验范围**：直接通读 `hftbacktest/src/backtest/models/queue.rs`、`latency.rs`、`README.rst`、`docs/order_fill.rst`、`docs/latency_models.rst`，以及示例 notebook `GLFT Market Making Model and Grid Trading.ipynb`、`Market Making with Alpha - Order Book Imbalance.ipynb`、`Impact of Order Latency.ipynb`、`Queue-Based Market Making in Large Tick Size Assets.ipynb` 的源码与输出汇总表。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 L2/L3 队列位置建模（`hftbacktest/src/backtest/models/queue.rs`）

1. **`RiskAdverseQueueModel`（最保守 L2 队列模型）**：
   - 新单挂入时置于档位队尾：$q_{\mathrm{front}} = Q_{\mathrm{level}}$。
   - 发生同价成交量 $v$：$q_{\mathrm{front}} \leftarrow q_{\mathrm{front}} - v$（撤单仅假定发生在队尾，不推进自身排位）。
   - 档位深度更新至 $Q_{\mathrm{new}}$：$q_{\mathrm{front}} \leftarrow \min(q_{\mathrm{front}}, Q_{\mathrm{new}})$。
   - 成交量判定：$\mathrm{exec} = \mathrm{round}(-q_{\mathrm{front}} / \mathrm{lot\_size})$，若 $>0$ 则置 $q_{\mathrm{front}} = 0$。

2. **`ProbQueueModel<P, MD>`（概率推进 L2 队列模型）**：
   - 维护状态 `(front_q_qty, cum_trade_qty)`。同价成交时 `front_q_qty -= qty`、`cum_trade_qty += qty`；在随后深度变化时先扣减已计入成交的变化量以避免重复计算：
     $$\Delta_{\mathrm{chg}} = Q_{\mathrm{prev}} - Q_{\mathrm{new}} - Q_{\mathrm{cum\_trade}}, \qquad Q_{\mathrm{cum\_trade}} \leftarrow 0$$
   - 若 $\Delta_{\mathrm{chg}} < 0$（净挂单增加），队首排位仅按 $\min(q_{\mathrm{front}}, Q_{\mathrm{new}})$ 截断。
   - 若 $\Delta_{\mathrm{chg}} \ge 0$（净撤单减少），设 $f = q_{\mathrm{front}}$、$b = Q_{\mathrm{prev}} - f$，并令 $p = P(f, b)$ 表示“撤单发生在己方订单后方”的概率：
     $$q_{\mathrm{front}}^{\mathrm{new}} = \min\!\Big(f - (1 - p)\Delta_{\mathrm{chg}} + \min(b - p\,\Delta_{\mathrm{chg}},\,0),\; Q_{\mathrm{new}}\Big)$$
   - 内置 5 种概率核 `Probability`（均以 $f = \mathrm{front}, b = \mathrm{back}$ 为入参）：
     - `PowerProbQueueFunc(n)`: $p = \dfrac{b^n}{b^n + f^n}$
     - `PowerProbQueueFunc2(n)`: $p = \dfrac{b^n}{(b + f)^n}$
     - `PowerProbQueueFunc3(n)`: $p = 1 - \left(\dfrac{f}{f + b}\right)^n$
     - `LogProbQueueFunc`: $p = \dfrac{\ln(1+b)}{\ln(1+b) + \ln(1+f)}$
     - `LogProbQueueFunc2`: $p = \dfrac{\ln(1+b)}{\ln(1+b+f)}$

3. **`L3FIFOQueueModel`（逐笔 MBO FIFO 队列模型）**：
   - 基于 `bid_queue: HashMap<i64, VecDeque<Order>>` 与 `ask_queue` 严格维护市场委托（`L3OrderSource::MarketFeed`）与回测委托（`L3OrderSource::Backtest`）的价格-时间优先队列。
   - `modify_backtest_order` 遵循交易所规则：改价或增量（`leaves_qty < order.qty`）时出队重排至队尾，仅减量时保留原排位；收到 `clear_orders` 时清空回测挂单（源码注释明确提示这与部分交易所快照前清盘行为可能存在差异）。
   - `fill_market_feed_order<const DELETE: bool>` 支持“成交回报与删单回报分离/合并”两类交易所 feed 语义。

### 2.2 行情与报单延迟建模（`hftbacktest/src/backtest/models/latency.rs`）

- 三段延迟：行情延迟（`exch_ts -> local_ts` 双时间戳驱动）、报单入站延迟（`entry(ts, order)`）、回报延迟（`response(ts, order)`）。
- `ConstantLatency(entry_latency, response_latency)`：常数延迟（推荐纳秒，与 `LiveBot` 一致）。
- `IntpOrderLatency`：读取对齐 32 字节的 `OrderLatencyRow { req_ts, exch_ts, resp_ts, _padding }` 历史探针数据，采用分段线性插值：
  $$\mathrm{lat}(x) = \left\lfloor \frac{y_2 - y_1}{x_2 - x_1}(x - x_1) \right\rfloor + y_1$$
  - 若 `exch_ts <= 0 || next_exch_ts <= 0`（交易所过载/技术拒单标记），返回**负延迟** `-intp(...)`，通知本地拒单接收时刻。
  - `OrderLatencyAdjustment(offset)` 对 `exch_ts` 加 `offset`、对 `resp_ts` 加 `2 * offset`，实现入站与回报延迟对称平移。

### 2.3 GLFT 做市模型与网格报价（`GLFT Market Making Model and Grid Trading.ipynb`）

源自 Guéant–Lehalle–Fernandez-Tapia（arXiv:1605.01862 Eq. 4.6–4.7），假设订单到达强度 $\lambda(\delta) = A \exp(-k\delta)$，对数线性回归校准 $\ln\lambda = -k\delta + \ln A$（示例仅拟合近端 `ticks[:70]`）。核心系数函数 `compute_coeff(xi, gamma, delta, A, k)`（示例令 $\xi = \gamma$、$\Delta = 1$）：

$$c_1 = \frac{1}{\xi \Delta}\ln\!\left(1 + \frac{\xi \Delta}{k}\right), \qquad c_2 = \sqrt{\frac{\gamma}{2 A \Delta k}\left(1 + \frac{\xi \Delta}{k}\right)^{\frac{k}{\xi \Delta} + 1}}$$

引入经验调节因子 `adj1`、`adj2`（因原始 skew 过强，示例取 `adj1 = 1`、`adj2 = 0.05 = gamma`）与持仓 `position`：

$$\text{half\_spread\_tick} = \left(c_1 + \frac{\Delta}{2} c_2 \sigma\right)\cdot \mathrm{adj}_1, \qquad \mathrm{skew} = c_2 \sigma \cdot \mathrm{adj}_2$$
$$r_{\mathrm{tick}} = m_{\mathrm{tick}} - \mathrm{skew}\cdot q, \qquad b_{\mathrm{tick}} = \min\!\big(\mathrm{round}(r_{\mathrm{tick}} - \text{half\_spread\_tick}),\, b_1\big), \qquad a_{\mathrm{tick}} = \max\!\big(\mathrm{round}(r_{\mathrm{tick}} + \text{half\_spread\_tick}),\, a_1\big)$$

其中 $\sigma$ 为 10 分钟滚动窗口（每 100ms 采样 `6000` 个点，每 5s 更新一次）中价 tick 变动标准差乘 $\sqrt{10}$ 折算至 `tick / s^{1/2}`；采用 `GTX`（post-only 限价单）以价格 tick 作为 `order_id` 管理网格。

### 2.4 深度盘口失衡（OBI）做市策略（`Market Making with Alpha - Order Book Imbalance.ipynb`）

在 `[mid * (1 - looking_depth), mid * (1 + looking_depth)]` 相对深度窗口内聚合买卖挂单量（非固定档位数）：

$$I_t = \sum_{p \in [b_1,\, m(1-d)]} Q^{\mathrm{bid}}_p - \sum_{p \in [a_1,\, m(1+d)]} Q^{\mathrm{ask}}_p, \qquad \alpha_t = \frac{I_t - \mu_{W}(I)}{\sigma_{W}(I)}$$
$$\mathrm{fair\_price}_t = m_t + c_1 \alpha_t, \qquad r_t = \mathrm{fair\_price}_t - \mathrm{skew}\cdot \frac{q}{\mathrm{order\_qty}}$$

以 $r_t \pm \text{half\_spread}$ 并钳制在最优买卖价外侧（`min(round(...), best_bid)` / `max(round(...), best_ask)`）发 `GTX` 挂单。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 示例 notebook 精确回测汇总表（直接提取自 Polars 输出 HTML）

所有示例均基于 `trading_value_fee_model(-0.00005, 0.0007)`（**maker 返佣 -0.5bp，taker 手续费 7bp**，对应 Binance Futures 最高等级 VIP 做市返佣）、`no_partial_fill_exchange()`。

**GLFT 做市网格模型（`power_prob_queue_model(2.0)`，`feed_latency` 插值延迟）**：

| 合约与区间 | 配置说明 | SR | Sortino | Return | MaxDrawdown | DailyTrades | DailyTurnover | ReturnOverTrade |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| ETHUSDT 2022-10-03 | 原始 GLFT（`adj2=1`） | -246.38 | -264.13 | -2.06% | 2.06% | 13,579.6 | 590.2 | -0.35bp |
| ETHUSDT 2022-10-03 | 调整 `adj2=0.05` | 1.20 | 1.47 | 0.04% | 0.48% | 10,987.3 | 477.5 | 0.008bp |
| ETHUSDT 2022-10-03~07 | 5 日基础版（`adj2=0.05`） | 16.28 | 20.68 | 3.11% | 0.98% | 9,463.8 | 422.4 | 0.15bp |
| ETHUSDT 2022-10-03~07 | 5 日网格集成版 | 19.77 | 24.63 | 5.59% | 0.74% | 5,878.7 | 262.5 | 0.43bp |
| LTCUSDT 2023-07-01~05 | 5 日网格集成版 | 17.18 | 23.06 | 12.25% | 3.30% | 3,425.9 | 122.8 | 2.00bp |

**OBI Alpha 做市策略（`live_order_latency` / `order_latency` 实盘探针延迟）**：

| 合约与区间 | 队列模型 / 参数 | SR | Sortino | Return | MaxDrawdown | DailyTrades | DailyTurnover | ReturnOverTrade |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| BTCUSDT 2023-05 | Power(2), 1s/1h, book=2.5M | 10.83 | 13.60 | 34.24% | 3.72% | 4,119.9 | 82.4 | 1.39bp |
| ETHUSDT 2023-05 | Power(2), 1s/1h, book=2.5M | 9.02 | 11.14 | 29.96% | 5.52% | 4,112.6 | 82.3 | 1.18bp |
| BTCUSDT 2023-05 | Power(2), 500ms/10m, book=1M | 14.01 | 17.37 | 12.99% | 0.93% | 8,368.1 | 209.2 | 0.21bp |
| BTCUSDT 2025-01~02 | Power(3), 1s/1h, book=2.5M | 5.37 | 7.20 | 45.96% | 9.79% | 4,533.7 | 90.7 | 0.86bp |
| BTCUSDT 2025-05~07 | Power(3), 1s/1h, book=2.5M | 3.04 | 4.13 | 25.03% | 11.57% | 3,095.9 | 61.9 | 0.44bp |

注意 OBI 在 BTCUSDT 上的单笔收益从 **2023-05 的 `1.39bp`（含 0.5bp 返佣）→ 2025-01~02 的 `0.86bp` → 2025-05~07 的 `0.44bp`**：若扣除 0.5bp 返佣假设，2025 年中策略已接近毛损益盈亏平衡！

### 3.2 源码级审计发现与警示

1. **无市场冲击假设（Market Replay 固有边界）**：`docs/order_fill.rst` 明确指出回测不能改变重放的盘口深度与成交，大单 taker 或被动挂单改变他人行为的反馈均未建模。
2. **`measure_trading_intensity` 半 tick 单位注记（GLFT notebook Cell 5）**：作者官方标注 `out` 数组索引实际上以 **0.5 tick** 为步长而非 1 tick（`tick = round(depth / 0.5) - 1`），校准出的 `k` 偏小一倍、为保留历史结果未修改。
3. **`ProbQueueModel::depth` 对 `NaN` 未防护（`queue.rs`）**：源码第 192 行仅判断 `if prob.is_infinite() { prob = 1.0; }`，若档位出现 `front == 0 && back == 0`，`PowerProbQueueFunc` / `PowerProbQueueFunc2` / `PowerProbQueueFunc3` 会计算 `0.0 / 0.0 = NaN` 并污染 `front_q_qty`。
4. **返佣依赖极端敏感**：GLFT 5 日 ETHUSDT 单笔收益仅 `0.15bp–0.43bp`，完全低于 `0.5bp` maker 返佣本身——**离开返佣/手续费优势直接亏损**。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **hft_maker（高频做市 / Crypto / 期货做市）** | `direct` | Crypto 与具备 L3/逐笔委托数据的市场可直接运行；国内期货仅 500ms 5 档快照，需用 `ProbQueueModel`（推荐 `PowerProbQueueFunc(2..3)` 与 `RiskAdverseQueueModel` 上下界对照）。 | 将 **双边延迟探针 `IntpOrderLatency` + `ProbQueueModel` 队列敏感性扫描** 作为 `hft_maker` 回测准入门槛；对单笔利润低于返佣/交易所手续费梯度的参数组合一票否决；修复 `prob.is_nan()` 边界防护后再移植队列核。 |
| **Futures（商品 / 股指 / 国债期货）** | `approx_500ms` | 500ms 快照可近似 `OBI z-score` 相对深度失衡信号与 `mid + c1*alpha - skew*pos` 报单偏斜；但缺少逐笔委托与同档位成交拆分，精确排队位置不可复现。 | 用于日内主动/被动执行择时（挂单成交概率估计与逆向选择回避）及 500ms 级别短期 fair value 信号；严禁将 Crypto 负 maker 返佣假设直接搬到国内期货（需按真实手续费/申报费结构重测）。 |
| **Ashare_LFT（A 股低频 / ETF）** | `adapt_needed` | A 股股票 T+1 不适合高频双边做市；ETF 具备做市商制度与较高流动性，但 L2 为 3s 快照（深市/沪市逐笔仅限授权通道）。 | 可将 OBI 的“固定相对深度窗口失衡”概念降频聚合至分钟/日频作为流动性失衡特征，或在 ETF 做市仿真中借鉴 `RiskAdverse` / `ProbQueue` 的悲观-中性区间估价法。 |
