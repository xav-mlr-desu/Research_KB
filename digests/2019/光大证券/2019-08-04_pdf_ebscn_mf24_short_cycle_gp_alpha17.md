---
schema_version: '2.0'
doc_id: pdf_ebscn_mf24_short_cycle
title: 短周期因子的挖掘与组合构建——多因子系列报告之二十四
source_type: broker_pdf
institution: 光大证券
institution_type: sellside_broker
source_channel: Quant-Report
series: 多因子系列报告之二十四
authors:
- 刘均伟
- 胡骥聪
report_date: '2019-08-04'
year: '2019'
publish_date: '2019-08-04'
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
- fx_crypto
migration_matrix:
  cn_equity: native
  futures_commodity: approx_500ms
  futures_index: approx_500ms
  futures_treasury: approx_500ms
  etf_lof: approx_500ms
  convertible_bond: approx_500ms
  options: unassessed
research_domain: alpha_factor
strategy_tracks:
- dl_rl_gp_mining
- cs_multifactor
- limit_up_intraday
economic_l1:
- ml_composite_meta
- liquidity_microstructure
- volatility_higher_moments
economic_l2:
- gp_symbolic_alpha
- order_flow_ofi_trade
- skewness_kurtosis_jump
input_freq: intraday_multi_min
holding_horizon: short_swing
data_tiers:
- price_intraday_1m
- l3_tick_order_trade
- order_flow_tiered
reproducibility: ready_formula
methodology:
- symbolic_gp_agent
- cross_sectional_sorting
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/QuantNi/Quant-Report
digest_rel_path: digests/2019/光大证券/2019-08-04_pdf_ebscn_mf24_short_cycle_gp_alpha17.md
abstract: 以 1 小时线 OHLCV/均价叠加 4 个逐笔成交派生特征（主买/主卖笔数比、成交量比、单笔成交量标准差比、单位标准差均值差），利用遗传规划（GP）以 |ICIR| 为适应度挖掘出 5000+ 短周期候选因子，经相关性筛选得到低相关的 17 个因子池“短周期 Alpha17”（附录完整披露全部 17 条精确公式）。2010–2018 全 A 单因子日度测试中，Alpha17 平均 |IC|=6.0%、ICIR=0.80（行业中性 ICIR 均值 0.89，最高 Alpha005 达 1.11），平均多空夏普 8.22（Alpha008 达 11.62）。信息衰减极快，半衰期集中在第 5 天左右；交易成本测试表明单边 0.05% 以下宜日调仓，0.1%–0.15% 宜 2 日调仓，0.2% 及以上不宜短周期交易。在双边 0.3%、2 日调仓下（2010.01–2019.06），Alpha17 等权 150 只股票组合年化收益 31.1%、相对中证 500 超额 30.8%、IR 3.01、年均双边换手 182 倍。
---

# 短周期因子的挖掘与组合构建——多因子系列报告之二十四

## 1. 元数据与来源说明

- **报告标题**：短周期因子的挖掘与组合构建——多因子系列报告之二十四
- **作者**：刘均伟（S0930517040001）、胡骥聪（S0930519060002）
- **发布机构**：光大证券研究所（金融工程深度）
- **发布日期**：`2019-08-04`
- **原始来源与核验路径**：
  - 仓库来源：`https://github.com/QuantNi/Quant-Report`
  - 本地 PDF：`/home/xav/project/Research_KB/raw_sources/github/track_b/Quant-Report/20190804-光大证券-多因子系列报告之二十四：短周期因子的挖掘与组合构建.pdf`（共 19 页）
  - 核验方式：`pdftotext -layout` 全文提取 + p.16–18 高清图像逐行核验（表 8–11 及全部 17 条 GP 表达式）

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 遗传规划（GP）框架、数据频率与算子库（p.6–8，表 1–2）

- **股票池**：全体 A 股，剔除 ST/PT、上市不满 1 年及停牌无法交易股票。
- **数据区间**：`2010/01/01–2018/12/31`（组合样本外延伸至 `2019/06/30`）；**数据频率：1 小时**。
- **适应度函数**：`|ICIR|`（遗传交叉/变异迭代生成约 5000 个有效因子，再经相关性矩阵阈值筛选保留 **17 个**低相关因子组成 `短周期 Alpha17`）。
- **基础特征（表 1）**：
  - 无需高频构建：`open`、`high`、`low`、`close`、`volume`、`value`（成交额）、`avg`（均价）
  - 需逐笔成交构建（4 项）：
    1. 买卖交易次数比（`bs_count_rate`）：主买交易笔数 / 主卖交易笔数
    2. 买卖成交量比（`bs_sum_rate`）：主买成交量总数 / 主卖成交量总数
    3. 单笔买卖成交量标准差比（`bs_std_ratio`）：主买成交量标准差 / 主卖成交量标准差
    4. 单位标准差下买卖成交量均值差值：平均每笔主买成交量/主买成交量标准差 − 平均每笔主卖成交量/主卖成交量标准差
- **函数算子库（表 2）**：`neg`、`abs`、`log`、`sqrt`、`add`、`sub`、`mul`、`div`、`bigger`、`smaller`、`ts_rank(X,d)`、`ts_mean`、`ts_median`、`ts_std`、`ts_skew`、`ts_kurt`、`ts_count`（表 9 记为 `ts_set_count`）、`ts_max`、`ts_min`、`ts_argmax`、`ts_argmin`、`ts_delay(X,l)`、`ts_pct(X,l)`、`ts_autocorr(X,d,l)`、`ts_corr(X,Y,d)`。
- **预处理与测试框架（p.9–10，表 3）**：MAD 绝对中位数法去极值 + 截面 z-score 标准化；日度调仓、等分 10 组，单因子测试不计交易费用。

### 2.2 短周期 Alpha17 全部精确公式（附录表 9，p.17）

> 核验说明：`Alpha004`、`Alpha012`、`Alpha016` **无需逐笔成交特征**，仅用小时线 `high`/`value` 即可直接计算；`Alpha013`、`Alpha016` 中出现 `ts_skew(..., 1)` 及 `Alpha012` 中 `ts_mean(..., 1)` 属原始报告 GP 挖掘产物原样保留，工程复现时需注意单期偏度的数值退化处理（原报告未披露其窗口边界处理细节）。

| 编号 | 原始 GP 计算公式（表 9 原样核验） | 需逐笔特征? |
|---|---|---|
| `Alpha001` | `add(multiply(log(value),multiply(bs_sum_rate,add(smaller(low,add(log(ts_std(sqrt(sqrt(value)),20)),bs_sum_rate)),smaller(sqrt(ts_skew(avg,4)),bs_sum_rate)))),ts_skew(volume,20))` | 是 (`bs_sum_rate`) |
| `Alpha002` | `add(ts_skew(bs_count_rate,20),ts_skew(avg,4))` | 是 (`bs_count_rate`) |
| `Alpha003` | `divide(divide(multiply(bs_sum_rate,subtract(ts_std(value,4),ts_rank(ts_kurt(ts_median(ts_set_count(high,4),4),20),80))),divide(avg,low)),divide(avg,low))` | 是 (`bs_sum_rate`) |
| `Alpha004` | `multiply(ts_std(log(high),4),ts_std(sqrt(value),4))` | **否（纯量价）** |
| `Alpha005` | `add(log(sqrt(value)),add(add(ts_skew(volume,20),smaller(sqrt(value),add(log(ts_std(log(value),20)),bs_sum_rate))),ts_skew(avg,4)))` | 是 (`bs_sum_rate`) |
| `Alpha006` | `ts_max(ts_std(add(bs_sum_rate,sqrt(sqrt(sqrt(add(bs_std_ratio,value))))),4),4)` | 是 (`bs_sum_rate`, `bs_std_ratio`) |
| `Alpha007` | `ts_correlation(ts_set_count(add(divide(ts_std(ts_correlation(ts_set_count(add(ts_std(ts_max(ts_mean(delay(low,4),4),80),4),multiply(volume,multiply(low,bs_sum_rate))),1),volume,4),4),delay(low,4)),multiply(volume,multiply(low,bs_sum_rate))),1),volume,4)` | 是 (`bs_sum_rate`) |
| `Alpha008` | `smaller(ts_std(log(multiply(high,value)),4),multiply(bs_sum_rate,open))` | 是 (`bs_sum_rate`) |
| `Alpha009` | `multiply(absolute(multiply(bs_sum_rate,ts_max(ts_std(sqrt(ts_std(log(high),4)),4),4))),ts_skew(value,20))` | 是 (`bs_sum_rate`) |
| `Alpha010` | `divide(multiply(bs_sum_rate,ts_std(sqrt(value),4)),bigger(high,ts_argmax(high,80)))` | 是 (`bs_sum_rate`) |
| `Alpha011` | `divide(multiply(ts_std(high,4),ts_kurt(volume,40)),ts_mean(absolute(ts_std(smaller(ts_std(volume,40),multiply(close,bs_sum_rate)),80)),4))` | 是 (`bs_sum_rate`) |
| `Alpha012` | `multiply(ts_mean(ts_std(log(high),4),1),ts_skew(sqrt(sqrt(value)),20))` | **否（纯量价）** |
| `Alpha013` | `divide(divide(multiply(bs_sum_rate,ts_std(multiply(ts_kurt(add(avg,volume),40),value),4)),ts_skew(value,1)),ts_median(bs_sum_rate,20))` | 是 (`bs_sum_rate`) |
| `Alpha014` | `add(add(ts_skew(volume,20),smaller(sqrt(value),smaller(close,bs_sum_rate))),ts_skew(open,4))` | 是 (`bs_sum_rate`) |
| `Alpha015` | `add(ts_skew(volume,40),smaller(low,add(log(absolute(ts_std(sqrt(absolute(value)),20))),smaller(sqrt(value),ts_skew(bs_count_rate,4)))))` | 是 (`bs_count_rate`) |
| `Alpha016` | `multiply(ts_skew(ts_std(log(high),4),1),ts_skew(ts_std(negative(sqrt(value)),4),20))` | **否（纯量价）** |
| `Alpha017` | `add(log(smaller(close,bs_sum_rate)),smaller(close,smaller(sqrt(value),add(ts_std(ts_max(multiply(log(value),smaller(ts_skew(volume,20),open)),4),20),ts_skew(avg,4)))))` | 是 (`bs_sum_rate`) |

### 2.3 核验单因子表现（表 4 / 表 10 / 表 11，2010–2018 全 A 日度调仓、不计费）

所有 17 个因子的日度 IC 均值均为负值（负向因子）。整体均值（表 4）：非行业中性 `|IC|=6.0%`、`ICIR=0.80`；行业中性 `|IC|=5.5%`、`ICIR=0.89`；平均多空夏普 `8.22`（最大值：`9.8%` / `0.97` / `8.4%` / `1.11` / `11.62`）。

| 编号 | IC 均值 | ICIR | IC>0 占比 | 行业中性 IC | 行业中性 ICIR | 多头超额年化 | 空头超额年化 | 单调性 | 多空年化 | 多空夏普 | 多空最大回撤 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Alpha001` | -7.1% | 0.76 | 20.1% | -7.0% | 0.85 | 82.2% | -40.8% | 0.53 | 204.6% | 10.03 | 5.5% |
| `Alpha002` | -2.2% | 0.33 | 36.3% | -2.2% | 0.40 | 40.7% | -24.9% | 0.60 | 86.6% | 7.35 | 3.3% |
| `Alpha003` | **-9.8%** | 0.78 | 21.2% | **-8.4%** | 0.81 | 43.8% | -38.2% | 0.79 | 133.0% | 6.68 | 11.5% |
| `Alpha004` | -9.4% | 0.95 | 16.3% | -8.3% | 1.07 | 66.3% | -45.9% | 0.61 | 203.6% | 9.64 | 2.9% |
| `Alpha005` | -7.5% | **0.97** | 14.4% | -7.0% | **1.11** | 55.9% | -42.5% | 0.62 | 169.0% | 10.76 | 2.9% |
| `Alpha006` | -7.2% | 0.80 | 20.6% | -6.7% | 0.85 | 22.0% | -28.1% | 0.92 | 68.7% | 5.68 | 9.9% |
| `Alpha007` | -6.9% | 0.78 | 20.7% | -6.2% | 0.83 | 28.9% | -27.5% | 0.84 | 76.6% | 6.46 | 10.6% |
| `Alpha008` | -6.3% | 0.86 | 16.7% | -6.1% | 0.95 | **107.4%** | -47.0% | 0.53 | **286.9%** | **11.62** | 2.5% |
| `Alpha009` | -6.0% | 0.86 | 18.7% | -5.7% | 0.97 | 55.4% | -36.6% | 0.57 | 143.8% | 10.95 | 3.1% |
| `Alpha010` | -5.8% | 0.75 | 21.0% | -5.4% | 0.91 | 50.4% | -37.2% | 0.59 | 137.7% | 9.85 | 2.6% |
| `Alpha011` | -5.7% | 0.94 | 16.3% | -5.1% | 1.03 | 18.5% | -33.1% | **0.96** | 76.5% | 8.32 | 3.8% |
| `Alpha012` | -5.3% | 0.84 | 17.1% | -4.7% | 0.92 | 1.6% | -32.4% | 0.72 | 49.8% | 5.72 | 25.3% |
| `Alpha013` | -5.3% | 0.86 | 17.7% | -4.6% | 0.94 | 30.7% | -36.5% | 0.81 | 104.6% | 9.37 | 3.3% |
| `Alpha014` | -4.6% | 0.76 | 19.0% | -4.1% | 0.87 | 38.0% | -31.4% | 0.69 | 100.6% | 10.29 | 2.4% |
| `Alpha015` | -4.4% | 0.75 | 20.3% | -4.1% | 0.82 | 19.6% | -15.7% | 0.89 | 41.5% | 4.95 | 13.6% |
| `Alpha016` | -4.2% | 0.88 | 16.9% | -3.8% | 0.91 | -2.8% | -30.8% | 0.63 | 40.0% | 5.61 | 5.9% |
| `Alpha017` | -3.7% | 0.76 | 20.2% | -3.5% | 0.83 | 15.7% | -21.1% | 0.92 | 46.2% | 6.53 | 4.9% |

### 2.4 信息衰减、成本敏感性与组合绩效（p.11–16，表 6 & 表 8）

- **半衰期**：绝大部分因子 IR 半衰期集中在第 **5 天**左右，最慢在第 9 日损失一半以上信息；月度（20 日）调仓下仍有 7 个因子有效。
- **最优调仓周期与成本阈值**：无交易成本日频调仓年化收益可达 **89.7%**；单边 **0.05%** 及以下宜每日调仓；单边 **0.10%–0.15%** 宜 **2 日调仓**；单边 **0.20%** 及以上（双边 0.4%+）短周期组合收益降至零下或不具优势。
- **短周期 Alpha17 等权 150 只组合表现**（2010.01.14–2019.06.30，双边 0.3%、2 日调仓，年均双边换手 **182 倍**，每次调仓约换 3/4 仓位）：
  - 年化收益 **31.1%**、年化波动 **30.8%**、夏普 **1.04**、最大回撤 **45.1%**
  - 相对中证 500：年化超额 **30.8%**、相对波动 **9.1%**、信息比率 **3.01**、最大相对回撤 **18.7%**
  - 2017 年大幅回撤：绝对收益 -14.6%、超额 -14.7%、IR -2.08；2018 年超额 +25.6%、IR 2.87；2019H1 超额 +44.0%、IR 4.82。
  - **对比月频量价组合（表 8）**：月频年化收益 **22.2%**、年化波动 **29.1%**、最大回撤 **52.5%**（短周期多赚 9 个百分点、回撤少 7 个百分点）。*注：表 8 `全样本` 行印刷的 IR 为短周期 `2.39` / 月频 `3.01`，与表 6（短周期 `3.01`）及 p.15 正文（“相对中证 500 指数信息比率增加 0.6”）方向相反，系原 PDF 汇总行对调笔误，此处据实标注。*

---

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：`native`。纯量价子集（`Alpha004`、`Alpha012`、`Alpha016`）仅需分钟/小时线即可复现；其余 14 条因子需主买/主卖方向标注（Wind/聚源/通联 Level-2 或逐笔成交）。**实盘避坑**：（1）2017 年短周期量价集体大幅回撤（-14.7%），必须配合市值/行业中性与基本面复合；（2）GP 公式含大量嵌套 `smaller`/`log`/`sqrt`，量纲不一致（如价格与 `bs_sum_rate` 比值直接取 `smaller`）存在样本外过拟合与价格水平漂移风险（除权复权敏感），实盘前应做无量纲化与滚动样本外重检；（3）年均 182 倍双边换手，必须接入算法交易降低冲击成本至双边 0.3% 以内。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - **可直接用于分钟/日频 CTA**：`Alpha004`（`ts_std(log(high),4) * ts_std(sqrt(value),4)`）等纯 OHLCV 因子可直接移植至期货 1 小时/15 分钟/日频截面或时序信号；需将 `value` 统一为成交额（考虑乘数与主力连续换月平滑）。
  - **可用 500ms 五档快照近似替代 L3**：其余 14 条含 `bs_sum_rate`/`bs_count_rate`/`bs_std_ratio` 的因子，在国内期货缺乏 L3 逐笔委托下，**可利用 500ms 快照增量成交量 + Lee-Ready / 盘口最优价主动成交方向推断算法**近似构造主买/主卖成交量与笔数比，用于日内或隔日 1–2 日短周期信号。
  - **依赖逐笔委托无法直接复现**：精确单笔主买/主卖成交量标准差比（`bs_std_ratio`）高度依赖逐笔成交切片，500ms 快照聚合会抹平大单拆单与极小单统计差异。
- **高频做市/执行（`hft_maker`）**：`bs_sum_rate`、`bs_count_rate` 与 `ts_std(log(high), 4)` 可直接重映射为高频状态变量——分别表征短期订单流失衡（买方侵略性）、成交频率偏斜与短期上行波动冲击。注意原报告所有 17 个因子均呈**负向 IC**（高波动/高放量/极端主买冲击后次日回归），在做市场景下可作为逆向选择风险过滤器：当短期成交额标准差与主买偏度同向飙升时，主动撤单或放大买卖价差以避免被知情流击穿。
- **可直接落地的候选因子/信号表达式清单**：
  1. `ALPHA004`: `-ts_std(log(high), 4) * ts_std(sqrt(value), 4)`（纯 1h 量价，IC=-9.4%, 行业中性 ICIR=1.07）
  2. `ALPHA005`: `-(log(sqrt(value)) + ts_skew(volume, 20) + min(sqrt(value), log(ts_std(log(value), 20)) + bs_sum_rate) + ts_skew(avg, 4))`（行业中性 ICIR=1.11）
  3. `ALPHA008`: `-min(ts_std(log(high * value), 4), bs_sum_rate * open)`（多空夏普 11.62）
  4. `ALPHA003`: `-(bs_sum_rate * (ts_std(value, 4) - ts_rank(ts_kurt(ts_median(ts_set_count(high, 4), 4), 20), 80))) / (avg / low)^2`（|IC|=9.8%）
  5. `ALPHA011`: `-(ts_std(high, 4) * ts_kurt(volume, 40)) / ts_mean(abs(ts_std(min(ts_std(volume, 40), close * bs_sum_rate), 80)), 4)`（单调性 0.96）
