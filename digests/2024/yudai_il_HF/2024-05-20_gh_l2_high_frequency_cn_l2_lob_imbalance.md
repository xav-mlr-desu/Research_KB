---
schema_version: '2.0'
doc_id: gh_l2_high_frequency
title: 基于 A 股 Level-2 十档限价订单簿的盘口失衡、买卖压力与回归实证研究
source_type: academic_paper
institution: yudai_il_HF
institution_type: independent_research
source_channel: GitHub_yudai-il
series: 2AMquant 高频系列研究 / Level-2 LOB & Trade Data
authors:
- Dai.yu (yudai-il)
report_date: '2024-05-20'
year: '2024'
publish_date: '2024-05-20'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- futures_commodity
- futures_index
- futures_treasury
- etf_lof
migration_matrix:
  cn_equity: native
  futures_commodity: approx_500ms
  futures_index: approx_500ms
  futures_treasury: approx_500ms
  etf_lof: direct
  convertible_bond: direct
  options: unassessed
research_domain: alpha_factor
strategy_tracks:
- hft_market_making_lob
- limit_up_intraday
- cta_trend_momentum
economic_l1:
- liquidity_microstructure
- order_flow_positioning
economic_l2:
- lob_imbalance_depth
- order_flow_ofi_trade
- spread_impact_exec
input_freq: snapshot_3s
holding_horizon: intraday
data_tiers:
- l2_orderbook_snapshot
- price_intraday_1m
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
- time_series_signal
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/yudai-il/High-Frequency
digest_rel_path: digests/2024/yudai_il_HF/2024-05-20_gh_l2_high_frequency_cn_l2_lob_imbalance.md
abstract: 系统梳理开源仓库 yudai-il/High-Frequency（A 股沪深 Level-2 十档盘口 3 秒快照研究，公众号 2AMquant）全部源码与图表。精确提取并核验 VOI 一档成交量订单不平衡（Shen 2015）、多档价格倒数距离加权对数买卖压力（Press，源自天风证券研报）、多档挂单量/深度失衡（QR_i）、多档价格步长/高度失衡（HR_i）、多档加权价格（WP）与相对/绝对价差 6 类特征公式，以及 5 分钟 AR(5) 收益残差回归、PCA(4) 高度失衡降维、VOI 绝对值决定因素回归与日内可交易时间撮合回测框架。
---

# 基于 A 股 Level-2 十档限价订单簿的盘口失衡、买卖压力与回归实证研究

## 1. 元数据与来源说明

| 字段 | 内容 |
|---|---|
| 仓库名称 | `yudai-il/High-Frequency` |
| 来源 URL | <https://github.com/yudai-il/High-Frequency> |
| 机构 / 作者 | `yudai_il_HF`（`independent_research`）；作者 `Dai.yu`（公众号：`2AMquant`） |
| 市场确认 | **中国 A 股（`cn_onshore`）**：经 `data_util.py` 源码核验，含上交所/深交所状态码 `status_mapping`（`SZ`: `S0/O0/B0/T0/C0/E0`；`SH`: `S 11/C111/T111/U111/E111`）、代码前缀 `_match`（`60`→`SH`，其余→`SZ`）、交易时段 `09:30–11:30` / `13:00–14:56:59` 及 10 档盘口字段 `askP1..10, bidP1..10, askV1..10, bidV1..10`；快照间隔约 3 秒（见 `analysis_unit.py` 第 88–98 行注释样例 `14:56:06, 09, 12, 15, 18`） |
| 时间与版本 | 项目始于 `Sep.2019`，`Dec.2019` 更新 Pyecharts 可视化；本地 HEAD commit `d5047fcf23df52916b308bb95a6f24ff29aff560`（`2024-05-20`，`Update README.md`） |
| 核心已读文件 | `README.md`、`data_util.py`、`analysis_unit.py`、`empirical_study.py`、`test_examples.py`、`plot.py`、`__init__.py`、`Results/README.md`、`Results/图片 3.png`、`Results/图片 4.png` |
| 数据与未包含模块 | 仓库**未附带**实盘 L2 数据文件（代码引用本地路径 `High_Frequency/example_data/xxxLevel-2.pkl`、`High_Frequency/L2测试数据/` 及 `tradingDates.pkl`），亦**未附带** `performance_analysis.py`（被 `empirical_study.py`/`plot.py` 导入）；因此除 `Results/` 图像可见形态外，仓库中无 OLS 系数/IC/夏普等文字数值表，本文如实标记为**未报告** |

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 数据预处理与时段过滤（`data_util.py`, `analysis_unit.py`）
- 仅保留连续竞价状态：深市 `deal_status.str.strip() == "T0"`、沪市 `deal_status.str.strip() == "T111"`。
- `format_times` 过滤时段为 `(09:30, 11:30)` 与 `(13:00, 14:57)`；`test_examples.py` 回归实验进一步收缩为 `10:00–11:30` 与 `13:00–15:00`。
- `data_util.py` 第 88–163 行保留了被注释掉的深市逐笔成交（`deal_type == "F"`, `deal_price/10000`）与逐笔委托（`buy_syh/sell_syh` 对齐 `xxjlh`）方向推断逻辑，用于重构主动买卖标志（`"B"`/`"S"`）。

### 2.2 六大核心 Level-2 限价订单簿特征（`analysis_unit.py` 源码逐行核验）

记 $t$ 时刻第 $i$ 档买价/卖价为 $P_{i,t}^B, P_{i,t}^A$，买量/卖量为 $V_{i,t}^B, V_{i,t}^A$，中间价为 $M_t = \frac{P_{1,t}^B + P_{1,t}^A}{2}$。

1. **一档成交量订单不平衡 $\text{VOI}_t$**（`volume_order_imbalance`，引自 Shen 2015 / Cont-Kukanov-Stoikov）：
   $$\Delta V_t^B = \begin{cases} 0, & P_{1,t}^B < P_{1,t-1}^B \\ V_{1,t}^B - V_{1,t-1}^B, & P_{1,t}^B = P_{1,t-1}^B \\ V_{1,t}^B, & P_{1,t}^B > P_{1,t-1}^B \end{cases}, \qquad \Delta V_t^A = \begin{cases} V_{1,t}^A, & P_{1,t}^A < P_{1,t-1}^A \\ V_{1,t}^A - V_{1,t-1}^A, & P_{1,t}^A = P_{1,t-1}^A \\ 0, & P_{1,t}^A > P_{1,t-1}^A \end{cases}$$
   $$\text{VOI}_t = \Delta V_t^B - \Delta V_t^A$$
   - *实现细节*：`drop_first=True` 将每日首条 snapshot 置为 `NaN`；`bidV1 == 0` 时刻（如跌停无买盘）置为 `NaN`。

2. **多档价格倒数距离加权买卖压力 $\text{Press}_t$**（`price_weighted_pressure`，默认 $n_1=1, n_2=10$，基准价 $P^*_t$ 默认为中间价 $M_t$，亦支持 `SPECIFIC` 自定义基准价）：
   $$d_{i,t}^B = \frac{P^*_t}{P^*_t - P_{i,t}^B}, \quad w_{i,t}^B = \frac{d_{i,t}^B}{\sum_{k=n_1}^{n_2} d_{k,t}^B}, \qquad \text{Press}_{\text{buy},t} = \sum_{i=n_1}^{n_2} V_{i,t}^B w_{i,t}^B$$
   $$d_{i,t}^A = \frac{P^*_t}{P_{i,t}^A - P^*_t}, \quad w_{i,t}^A = \frac{d_{i,t}^A}{\sum_{k=n_1}^{n_2} d_{k,t}^A}, \qquad \text{Press}_{\text{sell},t} = \sum_{i=n_1}^{n_2} V_{i,t}^A w_{i,t}^A$$
   $$\text{Press}_t = \ln(\text{Press}_{\text{buy},t}) - \ln(\text{Press}_{\text{sell},t})$$
   - *实现备注*：源码第 73 行 `data["bidV%s" % (i + 1)] * w` 从 `i+1=1` 开始索引；当自定义 `n1 > 1` 时会与 `bidP%s` 档位错位，复现时若 `n1 != 1` 须修正为 `data["bidV%s" % _[i]]`。源码中给出了一段示例输出（`2019-12-27 14:56:09–18`：`-1.419429, -2.546248, -2.998164, -3.316729`）。将 `±inf` 替换为 `NaN`。

3. **多档挂单量/深度失衡 $\text{QR}_{i,t}$**（`length_imbalance`，默认 $n=10$，每档独立输出）：
   $$\text{QR}_{i,t} = \frac{V_{i,t}^B - V_{i,t}^A}{V_{i,t}^B + V_{i,t}^A}, \qquad i = 1,2,\dots,n$$

4. **多档价格步长/高度/宽度失衡 $\text{HR}_{i,t}$**（`height_imbalance`，默认 $n=10$，输出档位 $i=2,\dots,n$）：
   $$H_{i,t}^B = P_{i-1,t}^B - P_{i,t}^B, \qquad H_{i,t}^A = P_{i,t}^A - P_{i-1,t}^A$$
   $$\text{HR}_{i,t} = \frac{H_{i,t}^B - H_{i,t}^A}{H_{i,t}^B + H_{i,t}^A}, \qquad i = 2,3,\dots,n$$
   - 经济学含义：买侧档间跳空 $H^B$ 越大说明下方支撑稀疏，卖侧档间跳空 $H^A$ 越大说明上方阻力稀疏；源码另在 `test_examples.py` 对 `HR_2..HR_10` 做 `PCA(n_components=4)` 降维提取主成分。

5. **多档加权价格 $\text{WP}_{n_1,n_2,t}$**（`weighted_price`，`test_examples.py` 测试了 `(2,10)`, `(2,4)`, `(5,10)` 三组区间）：
   $$\text{WP}_{n_1,n_2,t} = \frac{\sum_{i=n_1}^{n_2} \left(V_{i,t}^B P_{i,t}^B + V_{i,t}^A P_{i,t}^A\right)}{\sum_{i=n_1}^{n_2} \left(V_{i,t}^B + V_{i,t}^A\right)}$$

6. **绝对价差与相对价差**（`spread`）：
   $$S_{\text{abs},t} = P_{1,t}^A - P_{1,t}^B, \qquad S_{\text{rel},t} = \frac{P_{1,t}^A - P_{1,t}^B}{\frac{1}{2}(P_{1,t}^A + P_{1,t}^B)}$$

### 2.3 计量检验与回测框架（`analysis_unit.py`, `test_examples.py`, `empirical_study.py`）
- **未来均值收益回归**（`indicator_reg_analysis`，默认 $k=20, m=5$）：
  $$\overline{r}_{t+1\to t+k} = c + \sum_{j=0}^{m} \beta_j X_{t-j} + \varepsilon_t$$
- **5 分钟收益新息冲击回归**（`test_examples.py`，`rule="5T"`）：先用 `mid` 收益对 `Lag_1..Lag_5` 做 OLS 得到残差新息 $e_t$，再将 $100 \cdot e_t$ 对前一期滞后的 `QR_1..10`、`HR_2..10`、`relative_spread`、`voi`（剔除多重共线性的 `abs_spread` 与 `press`）回归。
- **失衡绝对值驱动因素回归**：$|\text{VOI}_t| \sim c + \text{Lag\_rtns}_{t-1} + \text{volatility}_{t-1} + \overline{S}_{\text{rel},t-1}$。
- **降频买卖压力突破信号与图谱观察**（`README.md` 与 `Results/图片 3.png`, `Results/图片 4.png`）：
  - `图片 3.png`（2019-01-02 样本日，`Press` 降频至 1 分钟）显示压力序列显著正自相关：滞后 1 期 ACF 约 `0.41`，滞后 2–5 期约 `0.29→0.18`，滞后 10 期仍约 `0.16`（高于 95% 置信带），随后在 16 期后逐渐落入置信带内。
  - `图片 4.png`（2018-01-02 至 2019-12 期间，日频降频）参照天风证券报告，当 `Press` 突破过去 20 日均值 $+1.96\sigma$（文档简写为「1.96 倍」）时标记利好突破信号，并叠加一档深度不平衡与宽度不平衡移动平均以区分横盘震荡期假突破与趋势真突破。
- **日内执行回测约束**（`empirical_study.py`）：
  - 入场取信号触发后的**下一个可交易 snapshot**（过滤对手方挂单量 `askV1/bidV1 == 0` 涨跌停时刻）；
  - 出场含三重条件：目标止盈 `target_pnl`、最长等待秒数 `waiting_time`（默认 `26000s` 即强制日内 `14:56:59` 前清仓）、下向止损 `stop_threshold`；
  - *实证指标状态*：仓库无回测绩效输出表（IC、IR、年化收益、胜率、夏普均**未报告**）。源码 `intraday_strategy` 当前以 `close` 成交价替代已注释掉的 `askP1`/`bidP1` 对手价成交口径，复现时应恢复对手价并计入双边手续费。

---

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频（`Ashare_LFT`）
- **核心用法**：A 股 T+1 限制 3 秒快照高频回转，但**将 `Press`、`VOI`、`QR_1..10`、`HR_2..10` 日内聚合降频为日频指标**（均值、尾盘均值、偏度或突破过去 20 日均值 $+1.96\sigma$ 阈值信号，如 `README.md` 与 `图片 4.png` 所示），可直接纳入中低频多因子选股或打板/涨停封板强度监控（`limit_up_intraday`）。
- **需注意**：A 股涨跌停时 `bidV1 == 0` 或 `askV1 == 0` 会导致 `QR`/`Press` 退化或为 `NaN`，必须显式过滤并避免停牌/集合竞价脏数据。

### 3.2 商品期货 / 股指期货 / 国债期货（`Futures`）

| 特征 / 模块 | 数据层级判定 | 落地与替代口径 |
|---|---|---|
| 日频化 `Press` 突破信号 / 日内聚合 `VOI` 趋势过滤 | **可直接用于分钟/日频 CTA** | 将 1m/日内切片累加或均值化后的 `VOI`/`Press` 作为动量突破的真假过滤因子，直接嵌入日内/波段 CTA |
| `VOI`、`QR_1..5`、`HR_2..5`、`Press(1..5)`、`WP(2..5)`、`spread` | **可用 500ms 五档快照近似替代 L3** | 国内期货主流 500ms 五档行情（含 `bidP1..5, askP1..5, bidV1..5, askV1..5`）原生包含本仓库全部 6 类状态特征的计算字段！将默认 `n2=10` 收敛为 **`n2=5`** 即可直接上线，无需逐笔委托数据 |
| `data_util.py` 注释段中的深市逐笔委托/成交方向精确对齐 | **依赖逐笔委托无法直接复现** | 期货交易所不提供 `buy_syh/sell_syh` 委托序号匹配；须改用 Lee-Ready 规则或 500ms 盘口增量/成交量差分近似识别主动成交方向 |

> **关键差异提醒**：A 股快照为 3 秒十档，期货快照为 **500ms 五档**——期货时间分辨率高 6 倍，但深度少一半；因此 `price_weighted_pressure` 权重分母需改为 1–5 档，且对大跳动价位品种（如国债期货、螺纹钢），各档价格步长常恒等于 1 tick，导致 `HR_2..5` 退化为常值 `0`（仅在跳空薄盘口品种或开盘冲击时刻有效）。

### 3.3 高频做市 / 执行（`hft_maker`）
- **核心状态变量**：`VOI_t`（短期订单流冲击）、`Press_{1..5,t}`（加权挂单压力）、`QR_{1,t}` 与 `QR_{2..5,t}`（浅层与深层支撑阻力失衡）、`HR_{2..5,t}`（档间流动性空洞指标）、`S_{rel,t}`（相对价差）。
- **延迟 / 撤单 / 库存控制映射**：
  - `VOI_t` 与 `Press_t` 具显著正自相关（`图片 3.png` 滞后 1–10 分钟 ACF > 0），可用作做市商**短期公允价漂移预测项**与**防被逆向打单撤单触发器**（例如 `VOI_t` 持续多帧显著为负时立即撤销买一被动挂单）；
  - 当 `HR_2` 显著偏大（如卖二远高于卖一、买二紧贴买一），表明上方薄弱易被扫单，主动卖单吃单成本与做市逆向选择风险不对称，需同步倾斜双边报价并控制库存敞口；
  - 实盘回测务必将源码中的 `close` 成交替换为 `askP1/bidP1`（吃单）或基于排队位置估计的被动成交，避免高估收益。

### 3.4 可直接落地的候选因子 / 信号表达式清单
1. `voi_l1 = where(bidP1 > lag(bidP1), bidV1, where(bidP1 < lag(bidP1), 0, bidV1 - lag(bidV1))) - where(askP1 < lag(askP1), askV1, where(askP1 > lag(askP1), 0, askV1 - lag(askP1)))`
2. `press_1_N = log(sum_{i=1..N}(bidV_i * wB_i)) - log(sum_{i=1..N}(askV_i * wA_i))`（其中 `wB_i ∝ mid / (mid - bidP_i)`，`wA_i ∝ mid / (askP_i - mid)`；期货取 `N=5`、A 股取 `N=10`）
3. `qr_i = (bidV_i - askV_i) / (bidV_i + askV_i)`（`i = 1..N`）
4. `hr_i = ((bidP_{i-1} - bidP_i) - (askP_i - askP_{i-1})) / ((bidP_{i-1} - bidP_i) + (askP_i - askP_{i-1}))`（`i = 2..N`）
5. `wp_k1_k2 = sum_{i=k1..k2}(bidV_i * bidP_i + askV_i * askP_i) / sum_{i=k1..k2}(bidV_i + askV_i)`
6. `rel_spread = (askP1 - bidP1) / (0.5 * (askP1 + bidP1))`
7. `press_breakout_20d = press_daily > (ma20(press_daily) + 1.96 * std20(press_daily))`
