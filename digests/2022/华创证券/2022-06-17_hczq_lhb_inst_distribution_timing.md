---
schema_version: '2.0'
doc_id: gh_qp_hczq_lhb_dist_timing01
title: 特征分布建模择时系列之一：物极必反，龙虎榜机构模型
source_type: broker_pdf
institution: 华创证券
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: 特征分布建模择时系列
authors:
- 王小川
report_date: '2022-06-17'
year: '2022'
publish_date: '2022-06-17'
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
migration_matrix:
  cn_equity: native
  futures_commodity: adapt_needed
  futures_index: direct
  futures_treasury: not_applicable
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- dragon_tiger_seats
- crowding_sentiment_timing
economic_l1:
- order_flow_positioning
- behavioral_crowding
economic_l2:
- fund_institution_holdings
- herding_attention_noise
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
- holdings_flow_inst
reproducibility: ready_formula
methodology:
- closed_form_formula
- time_series_signal
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/Hugo2046/QuantsPlaybook/tree/master/C-%E6%8B%A9%E6%97%B6%E7%B1%BB/%E7%89%B9%E5%BE%81%E5%88%86%E5%B8%83%E5%BB%BA%E6%A8%A1%E6%8B%A9%E6%97%B6
digest_rel_path: digests/2022/华创证券/2022-06-17_hczq_lhb_inst_distribution_timing.md
abstract: 华创证券从行为金融有限注意力理论出发，突破传统线性相关性检验，通过绘制龙虎榜全市场机构席位相对净流入强度 IS_NetBuy_S（机构席位净流入总额 / 沪深 300 当日成交额）对沪深 300 未来 10 日收益的期望分布图，发现显著的非线性 V 字型结构：两端极端净流入（动量脉冲）与极端净流出（物极必反超跌反弹）均对应正收益，中间常态区对应震荡下跌。据此以低滞后 HMA(30) 与 HMA(100) 构造“做多两端、做空中间”规则。在 2013-01-04 至 2022-02-22 沪深 300（次日开盘成交、双边万六费用）上，多空年化 21.06%、最大回撤 20.93%、夏普 0.938、胜率 61.40%、盈亏比 1.45；纯多头年化 17.58%、夏普 0.921。代码审计发现 QuantsPlaybook 复现存在龙虎榜双边上榜席位未去重（双重计数）、缺失空头腿、未设置佣金（0 手续费）及盈亏比错写为 profit factor 等缺陷。
---

# 特征分布建模择时系列之一：物极必反，龙虎榜机构模型

## 1. 元数据与来源说明

| 字段 | 内容 |
| --- | --- |
| 报告标题 | 特征分布建模择时系列之一：物极必反，龙虎榜机构模型 |
| 机构 / 类型 | 华创证券研究所 / 金融工程专题报告 |
| 署名作者 | 王小川（S0360517100001） |
| 报告日期 | `2022-06-17` |
| 库内重叠核验 | `kb.sqlite` 无重叠记录（`external_report_ids: []`） |
| 核验源文件路径 | `track_b/QuantsPlaybook/C-择时类/特征分布建模择时/参考/2022-06-17_华创证券_金融工程_特征分布建模择时系列之一：物极必反，龙虎榜机构模型.pdf`（15 页） |
| 同目录代码审计 | `特征分布择时.ipynb`、`scr/calc_func.py`、`scr/bt_func.py`、`scr/timeseries.py`、`data_service/get_data.py` |

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 指标定义与非线性特征分布

1. **全市场龙虎榜机构席位绝对净流入额**：选取沪深两市龙虎榜（盘后披露的 12 类异动证券）中**机构专用席位**，加总当日所有单个机构席位净流入：
   $$\text{IS\_NetBuy}_t = \sum_{s \in \text{Inst}(t)} (\text{Buy}_{s,t} - \text{Sell}_{s,t})$$
2. **相对净流入强度（成交额中性化）**：
   $$\text{IS\_NetBuy\_S}_t = \frac{\text{IS\_NetBuy}_t}{\text{Amount}^{\text{HS300}}_t}$$
   > 注意：PDF 文本称“两市成交额中性化”，但公式分母明确写作**沪深 300 指数当日成交金额**（分子为全市场龙虎榜机构席位净流入）。
3. **期望收益分布发现（PDF p. 8 图表 3）**：对 2013-01-04 至 2022-02-22 每日 `IS_NetBuy_S` 按从小到大分组（50 组），绘制对应**后 10 日沪深 300 涨跌幅**均值，呈显著非线性 **V 字型**：
   - **左端极端净流出**：机构大幅抛售后市场往往超跌，物极必反，未来 10 日倾向反弹；
   - **右端极端净流入**：有限注意力被极端机构行为吸引，市场延续向上脉冲；
   - **中间常态区**：机构方向不明或力量温和，后市倾向震荡下跌。

### 2.2 双 HMA “做多两边、做空中间”规则

采用低滞后赫尔移动平均（Hull Moving Average）对 `IS_NetBuy_S` 平滑：

$$\operatorname{HMA}(x, W) = \operatorname{WMA}\!\Big(2 \cdot \operatorname{WMA}\!\big(x, \lfloor W/2 \rfloor\big) - \operatorname{WMA}(x, W),\; \lfloor \sqrt{W} \rfloor\Big)$$

默认短期参数 $W_S = 30$（记作 `S = IS_NetBuy_S_S`），长期参数 $W_L = 100$（记作 `L = IS_NetBuy_S_L`）：
- **做多条件 1（大幅相对净流入）**：$S_t > L_t \;\land\; S_t > 0 \;\land\; L_t > 0$
- **做多条件 2（大幅相对净流出）**：$S_t < L_t \;\land\; S_t < 0 \;\land\; L_t < 0$
- **做空条件（中间震荡/穿轴过渡区）**：$(S_t > L_t \;\land\; S_t > 0 \;\land\; L_t < 0) \;\lor\; (S_t < L_t \;\land\; S_t < 0 \;\land\; L_t > 0)$
  > 逻辑注记：上述条件覆盖了全部 $S_t \neq L_t$ 且异号或与均值同向发散的象限；若 $S_t > 0, L_t > 0$ 但 $S_t \le L_t$（高位回落）或 $S_t < 0, L_t < 0$ 但 $S_t \ge L_t$（低位修复），PDF 未明确是平仓空仓还是维持前仓（QuantsPlaybook 纯多头版直接平仓）。

### 2.3 报告实证结果核验（2013-01-04 至 2022-02-22，沪深 300，次日开盘价成交，单边万三 / 双边万六）

| 策略方向（PDF 图表 4–6） | 年化收益 | 最大回撤 | 总交易次数 | 年均交易次数 | 夏普比率 | 胜率 | 盈亏比 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **多空组合** | **21.06%** | 20.93% | 158 | 18.7 | **0.938** | 61.40% | 1.45 |
| 纯多头 | 17.58% | 21.16% | 87 | 10.4 | 0.921 | **66.70%** | 1.37 |
| 纯空头 | 3.03% | 17.54% | 71 | 8.4 | 0.036 | 54.90% | 1.45 |

**参数稳定性检验（PDF 图表 9–12，短期 $W_S \in \{15,20,25,30\}$ × 长期 $W_L \in \{80,85,\dots,110\}$）**：
- 28 组参数年化收益全部处于 **16.05% ~ 32.86%**，夏普比率 **0.708 ~ 1.388**，胜率 **59.00% ~ 64.90%**，最大回撤 **20.91% ~ 37.80%**；
- 默认参数 `(30, 100)` 并非最优孤岛（最优为 `(20, 90)`：年化 `32.72%` / 夏普 `1.388`），显示出较稳健的参数高原。
- **未报告项**：同期沪深 300 基准对比表、平均持仓天数、样本外（2022-02 以后）表现。

> **PDF 勘误**：p. 9 正文将“图表 3”误写为“图表 4”；p. 11 表头/正文表述空仓或未显式说明部分边缘象限处理规则。

### 2.4 QuantsPlaybook 源码逐行审计

1. **【严重数据 Bug — 龙虎榜双边席位双重计数】`scr/calc_func.py:86-88`**：`billboard.groupby('trade_date')['net_buy'].sum()` 未对同日、同股票、同席位（`exalter`）去重！直接检查 notebook Cell 6 输出即可证实：第 264 与 263 行完全相同（`2013-01-04`, `300262.SZ`, 同一营业部, 相同 `buy/sell/net_buy`），仅 `side` 分别为 `1` 和 `0`，导致同时出现在买五和卖五的席位金额被**精确加倍**。
2. **【策略失配 — 缺失空头腿与仓位偏差】`scr/bt_func.py:39-84`**：`netbuy_cross` 仅实现多头开仓（目标仓位 **`target=0.9`** 而非 `1.0`），其余时间一律空仓平仓，完全未实现 PDF 的“做空中间”。
3. **【成本失配 — 零手续费】`scr/bt_func.py:210-250`**：仅设滑点 `0.0001`，**未调用 `setcommission()`**，Cell 14 打印日志 `Comm 0.0000`（PDF 为单边万三/双边万六）。
4. **【指标计算与格式化 Bug】`scr/bt_func.py:165, 294, 378`**：
   - `calc_profit_coss` 计算的是总盈亏比（profit factor: $\sum W / |\sum L|$），而非单笔均值盈亏比（$\bar W / |\bar L|$）；
   - `analysis_rets` 将夏普/索提诺/Calmar 均以百分比 `{:.2%}` 错误格式化；
   - `trade_list` 计算 `pnl%` 时除以平仓时点权益而非入场时点权益；
   - `get_exchange_set()` 正则 `'营业?|分公司'` 过于宽泛（误匹配含“营”字的机构），且 `cond4` 遗漏 `'沪股通投资者'`。
5. **【执行时间正确性确认】**：龙虎榜数据盘后发布，Backtrader 默认当日收盘产生信号、次日开盘成交（`coc=False`），无前视偏差。

---

## 3. 多资产迁移与落地评估

### A 股低频/中频（`Ashare_LFT`）
- **定位**：高质量的**情绪/资金极值非线性择时因子**，尤其适合作为沪深 300 / 中证 500 宽基 ETF 或股票多空策略的补充信号（与传统价量动量低相关）。
- **落地注意**：报告纯空头腿夏普仅 **`0.036`**（年化 `3.03%`），**实质 Alpha 几乎全部来自纯多头腿**（年化 `17.58%` / 夏普 `0.921` / 胜率 `66.7%`）！在 A 股现货端融券成本高昂条件下，建议直接落地为**“两端满仓 / 中间空仓（或切债券）”纯多头择时**，而非强行做空中间；同时必须先在数据清洗中对 `top_inst` / `top_list` 执行 `(trade_date, ts_code, exalter)` 去重。

### 商品期货 / 股指期货 / 国债期货（`Futures`）
- **可直接用于分钟/日频 CTA**：
  - **股指期货（IF/IH/IC）**：**直接可用**。直接用全市场龙虎榜去重后 `IS_NetBuy_S` 驱动 IF 合约择时（成本仅约 0.2~0.3bp，优于报告双边万六假设）；鉴于空头腿独立夏普极弱（`0.036`），股指端更适合用作**多头增减仓 / 对冲比率调节器**。
  - **商品期货（`futures_commodity`）**：**需改造（`adapt_needed`）**。商品期货无“龙虎榜机构专用席位”，但可将该**“期望收益 V 型特征分布 + 双 HMA 捕捉两端极端值”**建模范式直接迁移至交易所每日盘后公布的**前 20 名会员净持仓变化强度**（`ΔNetOI / OI`），检验是否同样存在“两端多/空、中间震荡”的非线性结构。
  - **国债期货（`futures_treasury`）**：不适用（无对应异动席位榜单）。
- **可用 500ms 五档快照近似替代 L3**：无需 L3，日频盘后榜单驱动。
- **依赖逐笔委托无法直接复现**：无此依赖。

### 高频做市/执行（`hft_maker`）
- **状态变量映射**：不用于毫秒级信号；但龙虎榜为盘后公开事件，可构造 `T+1` 日开盘窗口的注意力/波动率 regime 标签：当 `|IS_NetBuy_S|` 处于极端分位时，次日相关风格指数与异动个股开盘波动率与散户注意力显著放大，可适当放宽开盘 15~30 分钟报价价差。
- **延迟/撤单/库存控制**：信号为日频低换手（年均 10~18 次），无高频撤单压力。

### 可直接落地的候选因子/信号表达式清单
1. `KB_gh_qp_hczq_lhb_dist_timing01_01_LHB_INST_NETBUY_S`：龙虎榜全市场机构席位相对净流入强度 `IS_NetBuy_S`（需去重与外部龙虎榜表）。
2. `KB_gh_qp_hczq_lhb_dist_timing01_02_LHB_V_HMA_TIMING`：V 型特征分布双 HMA(30/100) “做多两端、做空/空仓中间”择时规则。
