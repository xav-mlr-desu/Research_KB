---
schema_version: '2.0'
doc_id: gh_qp_xyzq_point_efficiency_timing
title: 花开股市、相似几何系列三：基于点位效率理论的量化择时体系搭建
source_type: broker_pdf
institution: 兴业证券
institution_type: sellside_broker
source_channel: github_quantsplaybook
series: 花开股市、相似几何系列三
authors:
- 郑兆磊
report_date: '2021-10-07'
year: '2021'
publish_date: '2021-10-07'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- futures_commodity
- futures_index
- futures_treasury
- fx_crypto
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- technical_morphology
- cta_trend_momentum
economic_l1:
- momentum_trend
- network_graph_alt
- ml_composite_meta
economic_l2:
- breakout_technical
- similarity_pattern
- ts_momentum
- multi_factor_combiner
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- closed_form_formula
- time_series_signal
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2021/兴业证券/2021-10-07_xyzq_point_efficiency_timing.md
abstract: 兴业证券基于系列二（2021-09-17，rpt_4621178）构建的改进 MACD+ATR(100) 同号积分自适应波段划分模型与二维点位效率向量 [relativeTime, relativePrice]，在本篇搭建“概率指标模式 + 动态单边趋势模式”双模量化择时体系，并引入前序波段绝对幅度均值 Avg_T 构造自适应阈值区间 [Avg_T, 1-Avg_T] 避免固定阈值 [0.15, 0.85] 过拟合。2007/01–2021/08 复合概率（未来 7 日上涨概率与叠加时间效率上涨概率）日度回测显示：沪深 300 多头年化 20.71%、夏普 1.30、最大回撤 18.60%、日胜率 58.49%（多空年化 30.63%、夏普 1.12）；中证 800 多头年化 19.66%、最大回撤仅 7.33%、夏普 1.27；2018–2021.08 样本内沪深 300 多头年化 21.62%、夏普 1.94、回撤 7.57%；29 个中信一级行业中有 22 个跑赢基准。逐行审计揭示社区代码实为系列二部分复现（未实现系列三复合概率与动态阈值择时），且存在事后高低点标记未来函数、Except_dir 拼写错误导致状态机失效、recover_approximation.py 多处逻辑 Bug 等严重问题。
---

# 花开股市、相似几何系列三：基于点位效率理论的量化择时体系搭建

## 1. 元数据与原件/代码溯源

- **报告标题**：花开股市、相似几何系列三——基于点位效率理论的量化择时体系搭建
- **作者与执业编号**：郑兆磊（S0190520080006）
- **机构与类型**：兴业证券（`sellside_broker`）
- **报告日期**：`2021-10-07`
- **知识库历史映射**：`external_report_ids: []`（经只读查询 `catalog/kb.sqlite` 核实，库内仅存系列二 `rpt_4621178`、系列四 `rpt_4632633`、系列五 `rpt_4884407`、系列六 `rpt_5059465`，**缺失系列三，无重叠ID**）。
- **原件 PDF 路径**：
  - 主报告（系列三）：`raw_sources/github/track_b/QuantsPlaybook/C-择时类/基于点位效率理论的个股趋势预测研究/20211007-兴业证券-花开股市、相似几何系列三：基于点位效率理论的量化择时体系搭建.pdf`（16 页）
  - 前序基础参考（系列二，`rpt_4621178`）：同目录 `20210917-兴业证券-花开股市，相似几何系列二：基于点位效率理论的个股趋势预测研究.pdf`（25 页，提供完整波段划分与异常修正公式）
- **同目录代码文件**：`py/Approximation.py`（810 行）、`py/recover_approximation.py`（704 行）、`py/performance.py`（195 行）、`py/基于点位效率理论的个股趋势预测研究.ipynb`（56 cells）
- **核验方式**：两份 PDF 全文 `pdftotext -layout` 提取 + 系列三第 15 页（表 6 图像）高分辨率复核 + 全部 `.py`/`.ipynb` 逐行审计

## 2. 核心逻辑与精确数学公式

### 2.1 前置底座：改进 MACD+ATR 自适应波段划分（系列二第 2 节）

1. **标准参数**：`EMA(12)`, `EMA(26)`, `DEA = EMA(DIF, 9)`, `ATR(100)`；自适应阈值 $\delta_t = Rate_\delta \cdot ATR[t]$（默认 $Rate_\delta = 2$）。
2. **同号差异累计积分（方式 3）**：
   $$\mathrm{Integral}[t] = \begin{cases} 0, & DIF[t] = DEA[t] \\ \sum_{n=t-k}^{t} (DIF[n] - DEA[n]), & [t-k, t]\text{ 内 } DIF-DEA\text{ 持续同号} \end{cases}$$
   $$Dir[t] = \begin{cases} 1, & \mathrm{Integral}[t] \ge \delta_t \text{ 或 } (Dir[t-1]=1 \text{ 且 } \mathrm{Integral}[t] \ge -\delta_t) \\ -1, & \mathrm{Integral}[t] \le -\delta_t \text{ 或 } (Dir[t-1]=-1 \text{ 且 } \mathrm{Integral}[t] \le \delta_t) \end{cases}$$
3. **异常端点自动化修正（`Except[t]`）与最终状态**：
   - 当 `Except[t-1] = 1` 且 `Dir` 未翻转时：若 `Dir[t]=1` 且 $C_t \le \text{前低}$，或 `Dir[t]=-1` 且 $C_t \ge \text{前高}$，置 `Except[t] = -1`。
   - 当 `Except[t-1] = -1` 时：若 `Dir` 翻转，或 `Dir[t]=1` 且 $C_t \ge \text{前高}$，或 `Dir[t]=-1` 且 $C_t \le \text{前低}$，退出异常置 `Except[t] = 1`。
   - 合成状态：$Status[t] = Dir[t] \times \mathrm{Except}[t]$。在 $Status=1$ 区间找最高收盘价、$Status=-1$ 区间找最低收盘价并交替连成波段（2005–2021 沪深 300 共 3,875 交易日划分出 116 个波段，去 3σ 极值后上涨均值 +19.77%、下跌均值 -12.36%）。

### 2.2 二维点位效率向量与三种经验上涨概率

站在当前点 $P$（已知前两个波段端点，时间序必为 `H-L-P` 或 `L-H-P`），以 `H-L-P` 为例定义：
$$\text{relativeTime} = \frac{Time_P - Time_L}{Time_L - Time_H}, \qquad \text{relativePrice} = \frac{|close_P - close_L|}{|close_H - close_L|}$$
（时间差采用**自然日**；以 2021/09/15 沪深 300 为例：前高 2021/06/01=5341、前低 2021/07/27=4751、当前 4867，则 `relativeTime = 50/56 ≈ 0.892`, `relativePrice = 116/590 ≈ 0.196`。）

基于历史同类顺序样本统计三种经验条件概率：
- **上涨概率**（长期趋势判断，仅看价格效率分布）
- **叠加时间效率后的上涨概率** $P_{\text{mid}}$（中期趋势判断，叠加时间效率单调条件）
- **未来 7 个自然日上涨概率** $P_{\text{7d}}$（短期趋势判断）

### 2.3 系列三双模择时架构与动态单边趋势阈值

面对强单边行情（如 2015 上半年单边上涨），$P_{\text{7d}}$ 会因持续刷新新高而长期处于极低值，造成纯概率指标逆势踏空。因此设计双模切换机制：

1. **动态单边趋势阈值区间 $[Avg_T, 1-Avg_T]$**：
   - 在时刻 $T$，计算历史上所有已完成前序波段（`H-L` 或 `L-H`）涨跌幅绝对值的均值 $Avg_T$（若 $Avg_T > 1 - Avg_T$ 则取 $[1-Avg_T, Avg_T]$），替代固定 `[0.15, 0.85]` 避免过拟合。
   - 实证中沪深 300 阈值多在 `[0.15, 0.85]`，波动更大的中证 500 多在 `[0.20, 0.80]`。
2. **复合概率日度择时规则（最终主策略）**：
   - **若 $P_{\text{7d}} \notin [Avg_T, 1-Avg_T]$（进入单边趋势模式）**：`H-L-P` 顺序做多，`L-H-P` 顺序做空/平仓。
   - **若 $P_{\text{7d}} \in [Avg_T, 1-Avg_T]$（进入概率指标模式）**：
     - 当 $P_{\text{7d}} > 50\%$ 且 $P_{\text{mid}} > 50\%$ 且 $P_{\text{7d}} \ge P_{\text{mid}}$ 时，**做多/持有**；
     - 当 $P_{\text{7d}} \le 50\%$ 或 $P_{\text{mid}} \le 50\%$ 时，**做空/平仓**。

## 3. 实证指标与复现代码逐行审计

### 3.1 原研报核验回测绩效（输入 `2005/01–2021/08`，回测 `2007/01/04–2021/08/31`）

#### （1）宽基指数复合概率 + 动态阈值日度回测（表 4）

| 指数 | 多头年化 | 多头夏普 | 多头回撤 | 日胜率 | 多空年化 | 多空夏普 | 多空回撤 | 基准年化 (回撤) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 上证综指 | 11.80% | 0.96 | 16.66% | 57.63% | 21.66% | 0.85 | 36.09% | 2.00% (71.98%) |
| 上证 50 | 12.91% | 0.79 | 23.05% | 54.51% | 16.93% | 0.61 | 51.67% | 3.88% (72.41%) |
| **沪深 300** | **20.71%** | **1.30** | **18.60%** | **58.49%** | **30.63%** | **1.12** | 35.78% | 6.23% (72.30%) |
| 中证 500 | 14.57% | 0.86 | 33.59% | 59.33% | 11.52% | 0.37 | 52.52% | 10.67% (65.20%) |
| **中证 800** | **19.66%** | **1.27** | **7.33%** | **58.55%** | **26.80%** | **0.97** | 28.19% | 7.20% (71.76%) |
| 中证 1000 | 12.14% | 0.68 | 27.06% | 60.72% | 4.32% | 0.14 | 59.23% | 12.35% (72.35%) |
| 万得全 A | 16.42% | 1.09 | 13.84% | 59.30% | 18.77% | 0.67 | 37.15% | 10.18% (55.99%) |

- **近端样本（2018–2021/08，表 5，沪深 300）**：多头年化 **21.62%**、夏普 **1.94**、最大回撤 **7.57%**、收益回撤比 **2.86**、日胜率 **59.00%**；多空年化 **37.42%**、夏普 **1.78**、回撤 **9.70%**、收益回撤比 **3.86**（注：PDF 正文误将收益回撤比写作 1.78，表 5 实为 3.86；表 4 上证综指多头 `11.80/16.66=0.71` 但表中印 0.83）。
- **中信一级行业（29 个不含综合金融，表 6）**：**22 个**跑赢基准，平均年化 **14.11%**、平均夏普 **0.70**；超额居前为房地产（+12.81%）、传媒（+12.61%）、非银金融（+10.49%）、电新（年化 24.82%、夏普 1.18、超额 +8.63%）；跑输集中在建材、家电、消费者服务、电子、计算机、食品饮料（-5.96%）、医药（-6.02%）。
- **原研报方法学重大警示**：PDF 未披露交易手续费/滑点，且**未明确确认概率回测中历史端点是否严格按 `Status` 翻转确认日而非事后真实高低点时间戳归档**；若使用未来确认的波段高低点构造特征，夏普 1.30–1.94 将面临极高虚高风险！

### 3.2 社区复现代码逐行审计

**范围说明**：同目录 `.ipynb`/`.py` 实为**系列二**的部分复现，**完全未实现系列三的 $P_{\text{7d}}$、$P_{\text{mid}}$、动态阈值 $[Avg_T,1-Avg_T]$ 与复合日度择时规则**（改用 KMeans+GaussianNB/LR 替代）。

| 文件 / 位置 | Bug 严重度 | 代码实际行为 | 与 PDF 原文偏差 / 后果 |
| :--- | :---: | :--- | :--- |
| `Approximation.py` L163–195 `Mask_dir_peak_valley` | **致命（未来函数）** | 按整段 `dir` 分组后直接把 `idxmax()`/`idxmin()` 标在**极值发生当日**，随后 `Relative_values` `ffill` | 严重泄露未来信息！实际交易日并不知道某日是否是区间最高/最低点，直到后续 `Status` 翻转后才可确认 |
| `Approximation.py` L269 & `recover_approximation.py` L397 `Except_dir` | **致命（拼写死代码）** | 循环末尾写 `perivous_except = sign`（拼错变量名 `pervious_except`） | `pervious_except` 永久停留在初值 `1`，异常退出状态机 `_except_2` **永远不会被执行**！ |
| `Approximation.py` L55–68 `_approximation_method` | **严重** | 用 `estimate_sign(dif, dea)` 检查二者是否同号 + 固定 `rolling(12).sum()` + 返回 `intergral + atr*rate` | 与原文“$DIF-DEA$ 同号累计 + 迟滞状态机”完全不符（私自引入隐藏窗口 12） |
| `recover_approximation.py` L138 `get_integral` | **严重** | `ser.iloc[i] = v + previous_v` | 只加**上一根** `v` 而非累计值 `ser.iloc[i-1]`，退化为 2-bar 滞后和 |
| `recover_approximation.py` L179 `create_method_c` | **严重** | `elif (integral_v <= -delta) or ((previous_dir == -1) or (integral_v <= delta)):` | 误将 `and` 写成 **`or`**，导致几乎所有非多头状态被错误塌缩为 `-1` |
| `Notebook Cell 4` `get_clf_wave` | **严重** | Pipeline 顺序倒置：`Mask_status_peak_valley('dir')` 放在 `Except_dir` 前、`Mask_dir_peak_valley('status')` 放后 | 类职责调用错位 |
| `Notebook Cell 43 / 53–55` | **严重** | `KMeans` 在全样本 `2005–2021` 拟合；`TimeSeriesSplit` 循环覆盖 `lr`/`nb` 仅保留最后 180 天折训练结果 | 聚类样本外泄露 + 仅用 180 天预测 3.5 年测试集 + 特征本身已含未来端点泄露 |

## 4. 跨资产与商品/股指/国债期货及 HFT 迁移评估

- **A 股低频/中频（`Ashare_LFT`）**：
  - **可借鉴核心架构**：双模切换思想（震荡期走历史条件概率，强单边期切回结构顺序跟踪）极具实战价值。但在工程复现中**必须彻底重写为因果状态机**（仅在 $t$ 日 `Status` 正式确认拐点后才更新最近端点坐标，并按 `confirmed_date` 而非 `peak_date` 计算历史概率库），重新验证样本外真实夏普后再上线。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - **可直接用于分钟/日频 CTA**：**direct 级别**！仅需 OHLC 计算 `MACD + ATR(100)`。强烈推荐将 **“MACD 同号积分 + ATR 动态阈值 + 迟滞状态机”** 作为低频/中频趋势过滤底座（解决经典金叉死叉在震荡期反复打脸、在缓慢趋势中阈值过大踏空的两难），特别适合商品趋势与 **IF/IH/IC/IM** 指数择时。注意将 `自然日` 改为 `交易日/bar 根数` 避免节假日扭曲 `relativeTime`！
  - **500ms 快照 / L3 逐笔**：不依赖逐笔委托；若用于高频 bar（如 5s/1m），需将 `ATR(100)` 替换为同周期波动率。
- **高频做市/执行（`hft_maker`）**：
  - **动态阈值单边模式（Unilateral Mode）映射**：在日内做市/趋势跟踪切换器中，使用**同号盘口失衡/DIF 累计积分** $\mathrm{Integral}_t$ 对比动态阈值 $\delta_t = Rate \cdot \sigma_{\text{micro}}$，比瞬时阈值更能稳健捕捉“缓慢单边渗漏（slow drift / toxic bleed）”，触发及时减仓或报价单边偏移；而二维状态向量 `[relativeTime, relativePrice]` 则可在因果实现后用于刻画日内波段位置，动态调节止盈/挂单深度。

## 5. 衍生因子/模型卡片清单

已写入 `raw_sources/github/staging/wave_g8_d.jsonl`（共 **4 张**卡片）：

1. `KB_gh_qp_xyzq_point_efficiency_timing_01_MACD_ATR_WAVE`：改进 MACD 同号积分 + ATR 动态阈值自适应波段划分（`momentum_trend/breakout_technical`，`direction: 0`）
2. `KB_gh_qp_xyzq_point_efficiency_timing_02_POINT_EFF_VEC`：二维点位效率向量 `[relativeTime, relativePrice]`（`network_graph_alt/similarity_pattern`，`direction: 0`）
3. `KB_gh_qp_xyzq_point_efficiency_timing_03_DYN_TREND_THRESH`：基于前序波段幅度的动态单边趋势阈值区间 `[Avg_T, 1-Avg_T]`（`momentum_trend/ts_momentum`，`direction: 0`）
4. `KB_gh_qp_xyzq_point_efficiency_timing_04_COMP_PROB_TIMING`：复合点位效率上涨概率日度双模择时信号（`ml_composite_meta/multi_factor_combiner`，`direction: 1`）
