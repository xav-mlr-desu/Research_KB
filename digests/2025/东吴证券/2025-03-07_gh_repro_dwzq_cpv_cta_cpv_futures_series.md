---
schema_version: '2.0'
doc_id: gh_repro_dwzq_cpv_cta
title: 东吴证券 CPV 因子期货版系列（1.0/2.0/3.0）与 vnpy-cpv-cta 开源复现核验
source_type: broker_pdf
institution: 东吴证券
institution_type: sellside_broker
source_channel: GitHub Reproduction + Original Broker PDFs
series: “高频价量相关性拥抱 CTA”系列研究（一）（二）（四）
authors:
- 高子剑
- 沈芷琦
- jinwukong (GitHub复现作者)
report_date: '2025-03-07'
year: '2025'
publish_date: '2024-09-02'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- futures_index
- futures_commodity
applicable_assets:
- futures_index
- futures_commodity
- futures_treasury
- equity
migration_matrix:
  cn_equity: direct
  futures_commodity: adapt_needed
  futures_index: native
  futures_treasury: direct
  etf_lof: not_applicable
  convertible_bond: not_applicable
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cta_seat_oi_flow
- cta_trend_momentum
- crowding_sentiment_timing
economic_l1:
- order_flow_positioning
- liquidity_microstructure
- behavioral_crowding
- reversal_mean_reversion
- volatility_higher_moments
economic_l2:
- futures_oi_seat_holdings
- order_flow_ofi_trade
- crowding_bubble_risk
- short_term_reversal
- realized_vol_idiosyncratic
input_freq: intraday_1m
holding_horizon: short_swing
data_tiers:
- price_intraday_1m
- futures_oi_term_seats
reproducibility: needs_feature_eng
methodology:
- closed_form_formula
- time_series_signal
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- 20200223-东吴证券-CPV股票版
- 20200618-东吴证券-CPV期货版1.0
- 20230213-东吴证券-CPV期货版2.0
- 20240902-东吴证券-CPV期货版3.0
source_url: https://github.com/jinwukong/vnpy-cpv-cta
digest_rel_path: digests/2025/东吴证券/2025-03-07_gh_repro_dwzq_cpv_cta_cpv_futures_series.md
abstract: 综合核验开源仓库 jinwukong/vnpy-cpv-cta（Cpv4Cta.py）与其内附的 4 篇东吴证券金工原版 PDF（2020-02-23 股票版 CPV、2020-06-18 期货版 1.0、2023-02-13 期货版 2.0、2024-09-02 期货版 3.0 测谎机）。核心创新在于针对 2015 年 9 月平今仓手续费骤升后期货日内持仓量“化峰为谷”的现象，提出保边界的 T+0/T+1 持仓拆分“退谷还峰”修正算法，并基于修正 OI 与分钟价格相关性构造 PV 信号；针对 CPV1.0 在 2020-07-01 后由动量反转为失效的现象，CPV2.0 引入基于 T+0 收盘价的 7% 止损与剔除周五规则（年化 17.79%→20.91%，收益波动比 0.920→1.216），CPV3.0 则构造分钟/日频 DOV（|ΔOI|/ΔV 或 ΔOI/V）刻画机构与散户结构充当“测谎机”触发信号反转（2017/11/20–2023/09/13 全周期回测：IF 合约年化收益 11.15%→29.20%，收益波动比 0.55→1.58，最大回撤 37.20%→24.10%，胜率 53.18%→55.09%）。同时逐行审计发现 Cpv4Cta.py 存在 bar.volume 累计/增量混用、entry_price 未初始化、mean_standard 参数未生效、固定 14:58 收盘触发未兼容夜盘等 4 处工程缺陷，且仓库本身未提供独立复现回测绩效。
---

# 东吴证券 CPV 因子期货版系列（1.0/2.0/3.0）与 vnpy-cpv-cta 开源复现核验

## 1. 元数据与来源说明

| 字段 | 内容 |
|---|---|
| **开源复现仓库** | [github.com/jinwukong/vnpy-cpv-cta](https://github.com/jinwukong/vnpy-cpv-cta)（最新提交 `2025-03-07`, commit `358bd4a8b77f2136a849d86524e89648eaa765cd`） |
| **内含核心代码** | `Cpv4Cta.py`（410 行，基于 VeighNa/vnpy `CtaTemplate`），`README.md` |
| **内含原始券商 PDF（4 篇）** | ① `20200223`《“技术分析拥抱选股因子”系列研究（一）：高频价量相关性，意想不到的选股因子》（19 页，高子剑、沈芷琦）<br>② `20200618`《“高频价量相关性拥抱 CTA”系列研究（一）：CPV 因子期货版》（13 页，高子剑、沈芷琦）<br>③ `20230213`《“高频价量相关性拥抱 CTA”系列研究（二）：CPV 因子期货版 2.0——样本内外的动量反转》（17 页，高子剑）<br>④ `20240902`《“高频价量相关性拥抱 CTA”系列研究（四）：CPV 因子期货版 3.0——CPV 测谎机》（24 页，高子剑） |
| **机构** | 东吴证券研究所（`sellside_broker`） |
| **市场与资产** | 中国境内（`cn_onshore`）；期货系列实证标的为**沪深 300 股指期货（IF 当月/次月连续）**，股票版为全 A 股。 |
| **核验方式** | `pdf_code_verified` — 逐行审阅 `Cpv4Cta.py` 与 `README.md`，`pdftotext -layout` 提取全部 4 篇 PDF 正文并用页面图像复核关键公式与绩效表（`20200618` 第 7–8 页、`20240902` 第 11–12、18–19 页）。 |
| **仓库自身回测指标** | **未报告**（仓库无回测脚本/日志/CSV 净值；下述全部绩效数字均核验自仓库内附东吴证券原版 PDF）。 |

> 注：原系列第（三）篇 PDF 未收录于该仓库中；本文仅基于实际可读文件编写，绝不臆造未收录报告内容。

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 日内持仓量“退谷还峰”修正算法（T+0 / T+1 拆分）

**制度背景**：2015 年 9 月后，中金所大幅提高“平今仓”手续费（2020 年研报称非平今仓的 **15 倍**，2024 年研报更新表述为 **19.2 倍**）。T+0 日内交易者改为在收盘前**锁仓留 1 手多单 + 1 手空单**；次日盘中进场时先“平掉反向老仓”（双边持仓量 OI 下降），尾盘离场时再“开回反向仓位”（OI 回升），导致日内分时 OI 曲线由“山峰”反转为“山谷”。

**四步精确修正公式**（来源：`20200618` 第 2.3 节、`20230213` 第 3.2 节、`20240902` 第 2.2 节、`Cpv4Cta.py::calculate_oi_adjusted_sequence`）：
1. 计算每分钟持仓增量 $\Delta OI_i = OI_i - OI_{i-1}$ 与成交量增量 $\Delta V_i$（当日总持仓变化 $\Delta OI = \sum_i \Delta OI_i$，当日总成交量 $\Delta V = \sum_i \Delta V_i$）。
2. 按成交量占比将日度总持仓变化分配给 T+1 趋势交易者：
   $$\Delta OI(T+1)_i = \frac{\Delta V_i}{\Delta V} \cdot \Delta OI$$
3. 残差乘以 `-1` 将 T+0 的“平仓进场/开仓离场”还原为真实进出场方向：
   $$\Delta OI(T+0)_i = -\left[\Delta OI_i - \Delta OI(T+1)_i\right]$$
4. 递推构造修正后持仓量序列：
   $$OI^{\text{adj}}_i = OI^{\text{adj}}_{i-1} + \Delta OI(T+0)_i + \Delta OI(T+1)_i$$

**代数恒等式验证**（与 `20200618` 表 3 完全一致）：
$$\Delta OI^{\text{adj}}_i = 2\,\Delta OI(T+1)_i - \Delta OI_i, \quad \sum_i \Delta OI(T+0)_i = 0 \implies OI^{\text{adj}}_{\text{end}} = OI_{\text{end}}$$
即该变换严格保持日终持仓量边界不变（如表 3 算例：`20 -> 28.6 -> 39.6 -> 30.6 -> 30`）。

### 2.2 期货版 CPV 1.0 信号（PV 值）与执行规则

- **PV 信号计算**：
  - `20230213`、`20240902` 与 `Cpv4Cta.py` 实现口径为当日分钟收盘价序列与修正持仓量序列的 Pearson 相关系数：
    $$PV_t = \text{Corr}\!\left(\{P_{t,i}\}_{i=1}^{N},\; \{OI^{\text{adj}}_{t,i}\}_{i=1}^{N}\right)$$
    （注：`20200618` 第 3 节文字曾写为“用 $\Delta P$ 序列和 $\Delta OI$ 序列构造相关系数”，但 2.0/3.0 原文与 `Cpv4Cta.py` 第 199 行均为水平序列 `np.corrcoef(close_list, oi_adj_value)[0, 1]`，差异应予注意。）
- **方向与换仓**：$PV_t > 0$ 次日看多，$PV_t < 0$ 次日看空；`T+1` 开盘建仓，连续两日信号同向则持仓不动，反向则平仓反手。
- **交割周规则**（`20200618` 第 4.1 节）：剔除**交割当日**信号；交割周其余 4 个交易日，仅在**当月合约与次月合约 PV 信号同向**时交易（表 5：51 天同向胜率 `68.63%`、年化 `8.00%`；93 天反向按当月仅 `0.05%`、按次月 `-0.58%`）。
- **长假规则**（`20200618` 第 4.2 节）：剔除距下一交易日**日历间隔 > 3 天**的盘后信号（表 6：间隔 3 天均值 `+0.68%`、胜率 `75.00%`；间隔 >3 天均值 `-0.50%`、胜率 `45.45%`）。
- **对比基准**：2.0 研报证实日频 $\text{Sign}(\Delta P \times \Delta OI)$（年化 `-6.18%`，胜率 `50.47%`）与日频追涨杀跌 $\text{Sign}(\Delta P)$（年化 `-0.43%`，胜率 `48.40%`）均无效；且“价格涨但 PV 负”象限（表 11，176 日）年化高达 `58.80%`、收益波动比 `3.15`，证伪了 PV 等同于简单追涨杀跌。

### 2.3 CPV 2.0：样本内外动量/反转切换、日历效应与止损

- **核心发现**：以 `2020-07-01` 为界，“今 PV 投今”（时光机）与“今 PV 投明”（真实交易）在样本内同向（动量效应，2017/11/20–2020/06/30 同向占比 `52.09%`，249/478 天），样本外反向（反转效应，2020/07/01–2022/04/12 同向占比 `44.72%`，144/322 天）。
- **日历效应**（`20230213` 表 14）：周一至周四信号收益波动比分别为 `0.373`、`0.632`、`3.310`（年化 `77.38%`）、`2.049`（年化 `44.54%`），而**周五信号跨周末年化 `-18.91%`（收益波动比 `-0.913`、胜率 `46.41%`）**，故剔除周五信号。
- **以 $T+0$ 收盘价为基准的止损机制**（`20230213` 第 6.2 节）：多头止损价 $= C_{T+0} \times (1 - \theta)$（空头对称），若 $O_{T+1}$ 已越过止损价则当日不开仓；网格检验 `1.5%–9.0%` 中取最优 $\theta = 7.0\%$。

### 2.4 CPV 3.0（测谎机）：DOV 投资者结构指标与信号反转

- **DOV（the net change of OI standardized by Volume）**：
  - **日频 DOV**（`20240902` 第 4.1 节正文记作 $\Delta OI / V$，取值描述为 `[0, 1]`，实证即隐含取绝对值）：刻画单位成交量留存的净持仓变化。机构方向明确不日内反复，DOV 趋近 `1`；散户反复加减仓，DOV 趋近 `0`。样本内均值 `0.0459`，样本外升至 `0.0652`（图 5）。
  - **分钟频 DOV**（`20240902` 研究结论与 `Cpv4Cta.py::calculate_intraday_dov`）：
    $$\text{DOV}_{t,i} = \frac{|\Delta OI_{t,i}|}{\Delta V_{t,i}} \quad (\Delta V_{t,i} = 0 \text{ 时取 } 0)$$
    日内 240 分钟序列求均值 $\text{DOV\_mean}_t$（样本内 `0.265` → 样本外 `0.275`）与标准差 $\text{DOV\_std}_t$。与次日 PV 信号调整收益相关系数分别为 **`-0.024`**（`DOV_mean`）与 **`-0.059`**（`DOV_std`）（表 9）。
- **测谎机反转触发条件**（`20240902` 第 5.1–5.3 节，`Cpv4Cta.py` 默认参数一致）：
  - `DOV_mean` 反转：$\text{DOV\_mean}_t > Q_{0.85}(\text{DOV\_mean}_{t-30:t-1})$ **且** $\text{DOV\_mean}_t > \text{Mean}_5(\text{DOV\_mean}_{t-5:t-1})$（回看 `30` 日，分位 `85%`）。
  - `DOV_std` 反转：$\text{DOV\_std}_t > Q_{0.80}(\text{DOV\_std}_{t-50:t-1})$ **且** $\text{DOV\_std}_t > \text{Mean}_5(\text{DOV\_std}_{t-5:t-1})$（回看 `50` 日，分位 `80%`）。
  - **CPV 3.0 合成信号**：上述**任一条件触发即对当日 PV 信号取反**（`S_cpv3 = -sign(PV)`），否则保持原方向（`S_cpv3 = sign(PV)`）。表 11 四象限统计：双不反转 `776` 天（`72.66%`）年化 `36.85%`（收益波动比 `1.60`），其余三象限全部显著为负（`-24.00%` / `-42.14%` / `-15.33%`）。
- **日度 DOV 替代版本**（`20240902` 第 5.4 节）：若 $\text{Std}_{20}(\text{DOV}^{\text{daily}}) > \text{Std}_{50}(\text{DOV}^{\text{daily}})$，则反转 PV 信号。
- **附录衍生指标**（`20240902` 第 7 节）：用当日分钟 $\Delta OI(T+0)_i$ 累计曲线最大值 $\max_k \sum_{i=1}^k \Delta OI(T+0)_i$ 衡量 T+0 交易者当日力量强度，并与日频 $\Delta OI$（T+1 力量）对比。

### 2.5 股票版 CPV 原型（`20200223` PDF 附注参考）

针对全 A 股（剔除 ST/停牌/上市<60 日），回溯 20 日每日分钟收盘价与成交量相关系数 $\rho_t$：
- `PV_corr_avg` = $\text{Mean}_{20}(\rho_t)$ 截面市值中性化（IC 负向，放量上涨次月易反转、缩量上涨延续）。
- `PV_corr_std` = $\text{Std}_{20}(\rho_t)$ 截面市值中性化（IC 负向，价量形态稳定者收益高）。
- `PV_corr_trend` = 20 日 $\rho_t = \beta t + \varepsilon_t$ 斜率 $\beta$ 剔除市值、20 日反转/换手/波动率（IC `-0.042`，RankIC `-0.057`，年化 RankICIR `-3.97`）。
- 最终 `CPV` 合成（`2014/01/01–2020/01/31`）：月度 IC `-0.053`、年化 ICIR `-3.77`、5 分组多空年化 `19.29%`、IR `3.03`、月度胜率 `87.32%`、最大回撤 `2.90%`（纯净版 IR `3.43`）。

### 2.6 原版券商回测绩效汇总表（IF 沪深 300 股指期货，100% 保证金不带杠杆）

| 版本与来源 | 回测区间 | 年化收益 | 年化波动 | 收益波动比 | 最大回撤 | 日度胜率 | 备注 |
|---|---|---:|---:|---:|---:|---:|---|
| CPV 1.0（`20200618` 表 7） | 2017/04/17–2020/04/14 | `44.48%` | `19.84%` | `2.24` | `10.34%` | `57.27%` | 样本内，635 有效日/283 换仓，单边万 0.23 总费率 `1.30%`；MA60 基准 `-13.30%` |
| CPV 1.0 非交割周（`20200618` 表 4） | 2017/04–2020/04 | `30.71%` | `19.46%` | `1.58` | `11.49%` | `55.60%` | 剔除全部交割周 |
| CPV 1.0 全样本（`20230213` 表 2） | 2017/11/20–2022/04/12 | `17.79%` | `19.34%` | `0.92` | `38.94%` | `52.68%` | 样本外失效拖累 |
| CPV 2.0 止损 7%（`20230213` 表 15） | 2017/11/20–2022/04/12 | `18.28%` | `19.20%` | `0.952` | `37.89%` | `52.68%` | 止损基准为 $T+0$ 收盘价 |
| CPV 2.0 终版（`20230213` 表 15） | 2017/11/20–2022/04/12 | `20.91%` | `17.20%` | `1.216` | `37.89%` | `53.86%` | 止损 7% + 剔除周五 + 剔除间隔 >1 日 |
| “时光机”今 PV 今交易（`20240902` 表 8） | 2017/11/20–2023/09/13 | `54.70%` | `17.92%` | `3.05` | 未报告 | `58.14%` | 含未来信息，仅作诊断上界 |
| CPV 1.0 对照（`20240902` 表 12） | 2017/11/20–2023/09/13 | `11.15%` | `20.18%` | `0.55` | `37.20%` | `53.18%` | 非交割周 |
| CPV 1.0_mean 反转（`20240902` 表 12） | 2017/11/20–2023/09/13 | `17.72%` | `20.15%` | `0.88` | `28.59%` | `54.96%` | `(30天, 85%)` |
| CPV 1.0_std 反转（`20240902` 表 12） | 2017/11/20–2023/09/13 | `21.52%` | `20.13%` | `1.07` | `17.43%` | `55.24%` | `(50天, 80%)` |
| CPV 3.0 非交割周（`20240902` 表 12） | 2017/11/20–2023/09/13 | `26.07%` | `20.10%` | `1.30` | `19.57%` | `56.37%` | 任一 DOV 触发即反转 |
| CPV 3.0 日度反转（`20240902` 表 13） | 2017/11/20–2023/09/13 | `17.73%` | `20.15%` | `0.88` | `17.24%` | `55.05%` | `DOV_dStd20 > DOV_dStd50` |
| **CPV 3.0 全周期**（`20240902` 表 14） | 2017/11/20–2023/09/13 | **`29.20%`** | `18.54%` | **`1.58`** | `24.10%` | `55.09%` | 含交割周同向过滤 |

> **参数过拟合风险提示**：`20240902` 图 8–9/11–12 展示了 `lookback × percentile` 网格，但 `(30, 85%)` 与 `(50, 80%)` 为全样本事后挑出之最优格点；迁移实盘前须做滚动走前（walk-forward）检验。此外 2.0 表 15 写收益波动比 `0.952`，3.0 总结无单独净值扣除手续费与冲击滑点说明。

### 2.7 `Cpv4Cta.py` 代码审计发现（4 处工程缺陷）

1. **`bar.volume` 口径自相矛盾**（第 142 行 vs 第 183 行）：第 142 行计算 `vol_min_change = bar.volume - self.last_bar.volume`（把 `bar.volume` 当作日内**累计**成交量），但第 183 行又直接用 `w_array = np.array(self.volume_list) / sum` 计算权重（当作分钟**增量**成交量）。实盘/回测前必须统一为单一数据源口径！
2. **未初始化 `self.entry_price`**：`__init__` 中未声明 `entry_price`，仅在 `on_trade` 中赋值；重启恢复持仓时 `check_exit_conditions` 会触发 `AttributeError`。
3. **死参数与硬编码**：声明参数 `mean_standard = 5` 未在 `compare_with_his_percentile_mean` 中引用（硬编码 `data_list[-6:-1]`）；交易日历路径硬编码为 `/Users/YourName/Desktop/ReportReplication/local_trading_days_1924.csv`；收盘判断写死 `hour == 14 and minute == 58`（仅适配日盘股指期货，不兼容带夜盘的商品期货）；且未实现交割周当月/次月信号同向过滤，亦未将止损基准设为原研报的 $T+0$ 收盘价（代码用 `self.entry_price`）。
4. **止盈参数差异**：代码内置 `take_profit_pct = 0.1`（10% 止盈），为仓库作者自行添加，东吴原版 1.0/2.0/3.0 均无止盈设定。

---

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频（`Ashare_LFT`）
- **股票版原生直接可用**：`20200223` 的 `PV_corr_avg`、`PV_corr_std`、`PV_corr_trend` 合成的 `CPV` 因子在 A 股为经典 Tier-1 高频价量截面选股因子（需 1 分钟 K 线与市值/行业/反转/波动率/换手率中性化）。
- **期货版 OI 概念迁移**：A 股无持仓量 `OI`，但可用“分钟成交额/净主动买入额累计曲线”或融资融券日变化近似替代 `DOV` 思想，构造 `|净买入|/成交额` 衡量单边机构流 vs 散户日内反复换手，作为分钟动量/反转信号的机制切换过滤器。

### 3.2 商品期货 / 股指期货 / 国债期货（`Futures`）
- **可直接用于分钟/日频 CTA**：
  - **全部 8 个期货核心指标/信号**均仅依赖 **1 分钟 OHLCV + Open Interest（`OI`）**，可直接用于股指期货（原生）、国债期货（`T/TF/TS/TL`，需剔除临近交割月移仓期，且注意国债平今仓费率与股指不同，需先验检验日内 OI 曲线是“山峰”还是“山谷”！）及中国商品期货 CTA。
  - **商品期货适配要点**：① 许多商品期货有夜盘（`21:00–23:00/01:00/02:30`），一个完整交易日应从夜盘开盘聚合至次日 `15:00`；② 各品种平今仓手续费制度差异极大（高平今费率如螺纹/焦炭/沪深 300 易呈“山谷”，低平今费率品种可能仍呈“山峰”），**不可无脑套用“退谷还峰”修正**，须先统计各品种日内 OI 分时均值形态再开关该修正！③ `DOV_dStd20 > DOV_dStd50` 仅需日频 OHLCV+OI，可直接无痛纳入商品期货截面/时序框架。
- **可用 500ms 五档快照近似替代 L3**：无需 L3，直接用 500ms 快照（或国内期货标准 500ms 切片）重采样为 1 分钟 bar 的 `close`、`volume`、`open_interest` 即可完整复现。
- **依赖逐笔委托无法直接复现**：**无**（0 个因子依赖 L3 逐笔委托/撤单）。

### 3.3 高频做市/执行（`hft_maker`）
- **可迁移的状态变量**：
  - **实时 `DOV_i = |ΔOI_i| / ΔV_i`（微观留存率 / 净开仓效率）**：可直接下沉至秒级/500ms 切片，作为**信息流/毒性流识别器**。当滚动 `DOV` 飙升（接近 1）时，说明大单在建立单边真实仓位（高逆向选择风险，机构进场），做市商应立即**放大报价价差、减小挂单量、关闭被动逆势抄底**；当 `DOV` 极低（接近 0）时，说明成交多为 T+0 换手平仓/锁仓对倒（低毒性），可适当收紧价差赚取买卖价差。
  - **T+0 累计持仓强度**：实时追踪日内 $\sum \Delta OI(T+0)_i$ 可估计场内日内短线对手盘的拥挤程度与日终被迫“平/锁回仓位”的尾盘均值回归压力，优化尾盘库存出清与执行时机。

### 3.4 可直接落地的候选因子/信号表达式清单

```text
# 期货分钟频核心（先检验日内 OI 是否呈“山谷”形态再决定是否启用退谷还峰）
1. dOI_t1[i]      = (dV[i] / sum(dV)) * sum(dOI)
2. dOI_t0[i]      = -(dOI[i] - dOI_t1[i])
3. OI_adj[i]      = OI[0] + cumsum(dOI_t0 + dOI_t1)[i]   # 等价于 OI[0] + cumsum(2*dOI_t1 - dOI)
4. PV_1m          = corr(close_1m, OI_adj_1m)            # CPV1.0 信号（建议同步对比 corr(dP, dOI_adj)）
5. DOV_daily      = abs(OI_close - OI_open) / Volume_day # 日频净持仓效率
6. DOV_mean_1m    = mean(abs(dOI_1m) / dV_1m)            # 分钟频 DOV 均值（过滤 dV==0）
7. DOV_std_1m     = std(abs(dOI_1m) / dV_1m)             # 分钟频 DOV 标准差
8. flip_flag      = (DOV_mean > ts_quantile(delay(DOV_mean,1), 30, 0.85) and DOV_mean > ts_mean(delay(DOV_mean,1), 5))
                  | (DOV_std  > ts_quantile(delay(DOV_std,1),  50, 0.80) and DOV_std  > ts_mean(delay(DOV_std,1),  5))
9. CPV3_signal    = -sign(PV_1m) if flip_flag else sign(PV_1m)
10. CPV3_d_signal = -sign(PV_1m) if (ts_std(DOV_daily, 20) > ts_std(DOV_daily, 50)) else sign(PV_1m)
11. T0_power_max  = max(cumsum(dOI_t0))

# A 股分钟频截面子因子（2020-02-23 原版参考，均需中性化）
12. PV_corr_avg   = neut_mcap(ts_mean(corr_1m(close, vol), 20))
13. PV_corr_std   = neut_mcap(ts_std(corr_1m(close, vol), 20))
14. PV_corr_trend = neut_all(ts_ols_slope(corr_1m(close, vol), 20))
```
