---
schema_version: '2.0'
doc_id: gh_fz_hf_group1_tide_venture_coin
title: 方正证券高频量价因子复现（一）：适度冒险、完整潮汐、勇攀高峰、球队硬币、云开雾散
source_type: broker_pdf
institution: 方正证券
institution_type: sellside_broker
source_channel: SellSide-Multifactor-Replication (GitHub)
series: 多因子选股系列研究（之一至之五，2022-04~2022-08）
authors:
- 曹春晓
report_date: '2022-08-04'
year: '2022'
publish_date: '2026-12-01'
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
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- index_enhancement
- cta_trend_momentum
economic_l1:
- volatility_higher_moments
- liquidity_microstructure
- reversal_mean_reversion
- behavioral_crowding
economic_l2:
- realized_vol_idiosyncratic
- smart_money_cutting
- short_term_reversal
- intraday_overnight_reversal
- herding_attention_noise
input_freq: intraday_1m
holding_horizon: medium_swing
data_tiers:
- price_intraday_1m
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/jianglang740/SellSide-Multifactor-Replication
digest_rel_path: digests/2026/方正证券/2026-12-01_gh_fz_hf_group1_tide_venture_coin.md
abstract: 对 SellSide-Multifactor-Replication 仓库独立复现的方正证券曹春晓团队《多因子选股系列研究》之·一至之·五（适度冒险、完整潮汐、勇攀高峰、球队硬币、云开雾散）进行源码级核验与公式梳理。在 2021-01-01~2026-01-01 全 A（含北交所、未做行业/市值中性化）月度调仓口径下，5 个合成因子全部完成复现：适度冒险 Rank IC -8.88%（研报 -8.89%）、完整潮汐 -7.30%（研报 -7.90%）、勇攀高峰 +5.19%（研报 +5.62%）、球队硬币 -8.26%（研报 -9.67%，日频数据构造）、云开雾散 -8.64%（研报 -9.81%）。本文详录精确公式、三层聚合实现细节、量纲/合成方向关键勘误及正交化诊断，并评估向商品/股指期货分钟频 CTA 与高频做市/执行模块的迁移路径。
---

# 方正证券高频量价因子复现（一）：适度冒险、完整潮汐、勇攀高峰、球队硬币、云开雾散

## 1. 元数据与来源说明

| 字段 | 内容 |
| --- | --- |
| 标题 | 方正证券高频量价因子复现（一）：适度冒险、完整潮汐、勇攀高峰、球队硬币、云开雾散 |
| 原始作者与机构 | 方正证券研究所 曹春晓（S1220522030005） |
| 复现仓库来源 | [jianglang740/SellSide-Multifactor-Replication](https://github.com/jianglang740/SellSide-Multifactor-Replication)（本地路径：`方正金工高频量价因子复现/因子资产/`） |
| 复现更新日期 | 2026-12-01（`report_date` 按本组最新原研报日期记 `2022-08-04`） |
| 复现样本与口径 | 2021-01-01 ~ 2026-01-01（实际交易日 2021-01-04 ~ 2025-12-31，1,212 日，60 个月末，5,658 只股票含北交所 `.BJ`）；月度调仓、`is_st == 0`、`listed_days >= 365`；**未做行业/市值中性化与正交化**；并列鲁棒化 `rank(method='first')` 10 等分；月频 `groupby(level='ts_code').ffill()` + `close_adj` 下移 1 月严格无前视 |
| 代码与核验凭据 | 逐因子读取 `code/factor_build_*.py`、`文档/*.md`、`文档/*.pdf` 首页日期与 `回测结果/月度回测结果汇总.csv` |

本组涵盖的 5 篇原研报信息如下：

| 序列 | 因子名 | 原研报标题 | 原发布日期 | 数据频率与字段 | 复现状态 |
| --- | --- | --- | --- | --- | --- |
| 之·一 | 适度冒险 `fct_sdmx` | 《成交量激增时刻蕴含的alpha信息》 | 2022-04-12 | 1min（238 档：`close`, `vol`） | ✅ 复现 |
| 之·二 | 完整潮汐 `fct_wqd` | 《个股成交量的潮汐变化及“潮汐”因子构建》 | 2022-05-08 | 1min（240 档：`close`, `vol`） | ✅ 复现 |
| 之·三 | 勇攀高峰 `fct_ypgf` | 《个股波动率的变动及“勇攀高峰”因子构建》 | 2022-05-30 | 1min（241 档→233 有效：`O/H/L/C`） | ✅ 复现 |
| 之·四 | 球队硬币 `fct_team_coin` | 《个股动量效应的识别及“球队硬币”因子构建》 | 2022-06-11 | **日频**（`open/close/adj_factor/turnover_rate`） | ✅ 复现 |
| 之·五 | 云开雾散 `fct_yun_kai_wu_san` | 《波动率的波动率与投资者模糊性厌恶》 | 2022-08-04 | 1min（240 档→231 有效：`close`, `vol`, `amount`） | ✅ 复现 |

> **统一数据与回测口径警示**：仓库主回测脚本（`backtest_*_月度.py`）使用 2021-01~2026-01 全 A（含北交所 `.BJ`）、月度调仓，**未执行**行业/市值中性化与风格正交化；而原研报主表多为 2013–2022 区间且经市值+行业正交化。此外，仓库 `ICIR` 为月频 `mean(IC)/std(IC)` 未年化值（乘 $\sqrt{12}$ 后方可与研报年化 ICIR 比较），“多空年化”由回测框架 `Q10 - Q1` 产出，负向因子多头为 `Q1`、空头为 `Q10`。

---

## 2. 核心逻辑、精确公式与实现口径

所有分钟频因子严格遵循「分钟层 → 日度层 → 月度层」三层聚合结构：日内相对量锁死当日边界、停牌日零量填充整行剔除、月度 20 日窗口按个股自身有效交易日序列滚动（`ddof=1`），不插入停牌日 NaN。日内计算统一使用未复权价格（同日复权因子为常数），回测收益端使用后复权 `close_adj`。

### 2.1 适度冒险（之·一，`fct_sdmx`）

- **核心逻辑**：成交量边际激增代表新信息到达，但反应不足（放量不动）与反应过度（放量暴涨暴跌）均不利于后续收益；以当日全市场截面均值代表“适度水平”，度量个股偏离该水平的绝对距离（负向因子）。
- **日内域与激增时刻**：剔除 09:30 竞价与首末分钟，取 09:32–14:59 共 238 根 1 分钟 bar。
  $$\Delta V_t = V_t - V_{t-1}, \quad \mathcal{E}_d = \{t : \Delta V_t > \mu_{\Delta V} + 1.0\,\sigma_{\Delta V}\}$$
  $\mu_{\Delta V}, \sigma_{\Delta V}$（`ddof=1`）锁死当日 238 根计算；因子对成交量单位不敏感。
- **日耀眼波动率与收益率**（窗口允许重叠）：
  - 耀眼 5 分钟 $[t, t+4]$（仅完整窗口 $t+4 \le 238$ 计入）：$\text{Vol}^{\text{dazzle}}_t = \operatorname{std}(r_t, \dots, r_{t+4};\, \text{ddof}=1)$，$r_t = C_t/C_{t-1}-1$。
  - 日均值适度化：
    $$\text{Daily\_vol}_d = \left|\overline{\text{Vol}^{\text{dazzle}}}_d - \overline{\text{DailyVol}^{\text{dazzle}}}_d^{\text{mkt}}\right|, \quad \text{Daily\_ret}_d = \left|\operatorname{mean}_{t \in \mathcal{E}_d}(r_t) - \overline{\text{DailyRet}^{\text{dazzle}}}_d^{\text{mkt}}\right|$$
- **月度合成**（个股自身过去 20 交易日）：
  $$\text{fct\_vol} = \frac{\operatorname{mean}_{20}(\text{Daily\_vol}) + \operatorname{std}_{20}(\text{Daily\_vol})}{2}, \quad \text{fct\_ret} = \frac{\operatorname{mean}_{20}(\text{Daily\_ret}) + \operatorname{std}_{20}(\text{Daily\_ret})}{2}$$
  $$\text{fct\_sdmx} = \frac{\text{fct\_vol} + \text{fct\_ret}}{2}$$
- **验证与敏感性**：
  - 合成 `fct_sdmx`（`月度回测结果汇总.csv`）：Rank IC **-8.88%**（研报 -8.89%），ICIR **-0.851**（年化约 -2.95，研报 -4.84），Q1 月均 1.84%、Q10 月均 0.18%，框架 Q10-Q1 多空年化 -19.06%（即 Q1-Q10 **+19.06%**，研报 +37.46%），月胜率 **71.9%**（研报 87.7%），Q1 年化 +21.91%、最大回撤 -20.35%。
  - 关键子因子：波动维度月稳更强（`fct_vol_s` -8.09% vs `fct_vol_m` -4.58%）；收益维度月均更强（`fct_ret_m` -9.68% vs `fct_ret_s` -8.53%），两项结构均与研报一致。
  - **正交化诊断**（文档 §5.3）：市值+行业正交化后 `fct_sdmx` Rank IC 为 -8.46%、ICIR 升至 -1.128（年化 -3.91），多空年化 19.86%（与原始 19.06% 基本一致），证明与研报 37.46% 的差距主因并非中性化而是样本期截面离散度差异（2013–2020 为 15.63% vs 2021–2025 为 13.21%）。风格暴露：20 日波动率相关 +61.3%、换手率 +53.5%；剥离波动+换手两风格后 IC 降至 -4.17%（研报 10 风格纯净版 -3.18%）。
  - 窗口敏感性（§7.1）：238 根 vs 240 根合成 IC 仅差 0.04pp（-8.88% vs -8.92%）。

### 2.2 完整潮汐（之·二，`fct_wqd`）

- **核心逻辑**：成交量如潮汐经历“低谷→顶峰→低谷”，推进过程的价格变动速率刻画买卖急迫程度，过快上涨或下跌均属过度反应（负向因子）。能量跨度更大（起点邻域量更低）的一段为“强势半潮汐”，另一段为“弱势半潮汐”。
- **分钟层与日度层**（09:31–15:00 共 240 根 bar）：
  - 居中 9 分钟邻域成交量（当日不跨日）：$\mathrm{NV}_t = \sum_{k=-4}^{4} V_{t+k}$。
  - 极值定位（1-based 索引；并列取最早/最左）：
    $$t = \arg\max_{u \in [6, 232]} \mathrm{NV}_u, \quad m = \arg\min_{u \in [5, t-1]} \mathrm{NV}_u, \quad n = \arg\min_{u \in [t+1, 233]} \mathrm{NV}_u$$
  - 若 $V_m < V_n$（注意实现比较的是端点 $V_m, V_n$，详见 `factor_build_完整潮汐.py`），涨潮 $[m, t]$ 为强势、退潮 $[t, n]$ 为弱势；反之互换。各段速率为 $(C_q - C_p)/[C_p(q - p)]$。
- **月度层与关键量纲勘误**（过去 20 交易日）：
  $$\text{fct\_tide\_strong} = \operatorname{mean}_{20}(\text{Daily\_strong}), \quad \text{fct\_tide\_weak\_std} = \operatorname{std}_{20}(\text{Daily\_weak};\, \text{ddof}=1)$$
  由于 `fct_tide_strong`（均值约 $3\times 10^{-5}$）与 `fct_tide_weak_std`（标准差约 $2.5\times 10^{-3}$）量纲相差约 **80 倍**，原始值等权会退化为稳定弱势单因子（截面相关 0.999）。故按当月截面 z 标准化后等权：
  $$\text{fct\_wqd} = \frac{z(\text{fct\_tide\_strong}) + z(\text{fct\_tide\_weak\_std})}{2}$$
- **验证与诊断**：
  - 合成 `fct_wqd`：Rank IC **-7.30%**（研报 -7.90%），ICIR **-0.618**（年化 -2.14，研报 -4.13），Q1 月均 1.48%、Q10 月均 0.41%，Q1-Q10 多空年化 **+13.32%**（研报 +27.09%），月胜率 **61.4%**（研报 83.96%），Q1 年化 +16.49%、最大回撤 -22.94%。
  - 细分列：`fct_tide_full` -4.72%（研报 -7.09%）、`fct_tide_strong` -2.70%（研报 -4.88%）、`fct_tide_weak_mean` -2.39%（研报 -2.69%）、`fct_tide_weak_std` **-8.28%**（研报 -6.97%，十分组秩相关 -0.806，Q1 年化 +19.18%）。两分量截面相关仅 0.068，z 等权后相关 0.686 / 0.703。
  - **正交化诊断**（§7.3）：与非流动性（+0.574）、换手（+0.520）、60 日波动（+0.499）高度相关；市值+行业中性化后 IC -6.27%，IC 标准差由 0.1160 降至 0.0660，年化 ICIR 升至 **-3.29**（研报 -4.13）。

### 2.3 勇攀高峰（之·三，`fct_ypgf`）

- **核心逻辑**：基于 Moreira & Muir (2017) 收益波动比，在当日**波动异常高**的分钟上，若收益波动比随波动率上升（风险补偿充足），未来收益更高（正向因子）。反面逻辑为全天协方差的“灾后重建”（负向因子）。
- **分钟层**（241 档含 09:30，默认 `edge` 口径取位置 4..236 共 233 根有效分钟）：
  $$v_t = \left[\frac{\operatorname{std}(P_t)}{\operatorname{mean}(P_t)}\right]^2, \quad P_t = \{O, H, L, C\}_{t-4..t}\ (\text{共 20 个价格}), \quad q_t = \frac{r_t}{v_t}, \quad r_t = \frac{C_t}{C_{t-1}}-1$$
  - **数值退化护栏**（文档 §7.5）：一字板/零量填充窗口中两遍求和会产生 $10^{-31}$ 浮点残差导致 $q_t$ 伪有效，必须同步追踪窗口极值，若 $\max(P_t) = \min(P_t)$ 则强制置 $v_t = 0$ 并剔除。
- **日度层与月度合成**：
  - 异常高波动子集：$\mathcal{S}_d = \{t : v_t \ge \bar{v}_d + s_{v,d}\}$，计算子集内样本协方差 $\text{Daily\_yp}_d = \operatorname{Cov}_{t \in \mathcal{S}_d}(v_t, q_t)$（$|\mathcal{S}_d| < 2$ 记空）。
  - 过去 20 交易日：`fct_yp_mean` $= \operatorname{mean}_{20}(\text{Daily\_yp})$（正向），`fct_yp_std` $= \operatorname{std}_{20}(\text{Daily\_yp};\, \text{ddof}=1)$（负向）。
  - **合成方向勘误**（§3.4）：研报仅言“等权合成”，但给出 IC 三元组（月均 +3.94%、月稳 -6.06%、合成 +5.62%），故必须按有效方向对齐：
    $$\text{fct\_ypgf} = 0.5 \times \text{fct\_yp\_mean} - 0.5 \times \text{fct\_yp\_std}$$
- **验证与局限**：
  - 合成 `fct_ypgf`：Rank IC **+5.19%**（研报 +5.62%），ICIR **+0.445**（年化 +1.54，研报 +4.47），Q1 月均 0.86%、Q10 月均 1.33%，Q10-Q1 多空年化 **+4.69%**（研报 +19.76%），月胜率 **57.9%**，Q10 年化 +15.22%、最大回撤 -19.22%。
  - **结构分化警示**：`fct_yp_mean` 仅 +1.25%（研报 +3.94%，2023 年翻负 -0.53%），而 `fct_yp_std` 达 **-5.68%**（研报 -6.06%），合成与月稳截面相关高达 **-0.948**（即本样本中主要由“月稳”驱动）。
  - **“更优波动率”对比收盘波动率**：同诊断口径下 +5.35% vs +5.12%，方向成立但差距仅 0.23pp，落在噪声内；市值+行业中性化诊断后 IC 为 +5.47%，年化 ICIR 升至 **+3.93**（研报 +4.47）。

### 2.4 球队硬币（之·四，`fct_team_coin`，日频）

- **核心逻辑**：借用 Moskowitz (2021) “抛硬币/猜冠军”隐喻——低波动、换手收敛的“硬币型”股票结果可知、呈动量；高波动、换手上升的“球队型”股票缺乏锚点、呈反转。用可知性状态对反转信号做**条件符号翻转**，跨日间/日内/隔夜三维度等权合成。
- **日频基础量**（无需分钟数据，使用复权价 `open_adj`, `close_adj` 与 `turnover_rate`）：
  $$R^{\text{inter}}_t = \frac{\text{close\_adj}_t}{\text{close\_adj}_{t-1}}-1, \quad R^{\text{intra}}_t = \frac{\text{close}_t}{\text{open}_t}-1, \quad R^{\text{ov}}_t = \frac{\text{open\_adj}_t}{\text{close\_adj}_{t-1}}-1$$
  隔夜维度先距离化：$D^{\text{ov}}_t = |R^{\text{ov}}_t - \overline{R^{\text{ov}}}_t|$；换手变化 $\Delta \text{TO}_t = \text{TO}_t - \text{TO}_{t-1}$，其距离 $D^{\text{TO}}_{t-1} = |\Delta\text{TO}_{t-1} - \overline{\Delta\text{TO}}_{t-1}|$（**滞后 1 日**严防前视）。
- **两类条件翻转与合成**（窗口 $W=20$）：
  - **波动翻转**（月底判定）：若 $\sigma_{20} < \bar{\sigma}_{20}^{\text{mkt}}$ 取 $-\mu_{20}$，否则取 $+\mu_{20}$。
  - **换手翻转**（逐日判定）：日间/日内若 $\Delta\text{TO}_t < \overline{\Delta\text{TO}}_t$ 翻转收益符号；隔夜若 $D^{\text{TO}}_{t-1} < \bar{D}^{\text{TO}}_{t-1}$ 翻转 $D^{\text{ov}}_t$ 符号；然后取 20 日均值。
  - 每维修正 $F^{\text{mod}} = (F^{\text{volflip}} + F^{\text{turnflip}})/2$，最终合成：
    $$F_{\text{team\_coin}} = \frac{F^{\text{mod}}_{\text{inter}} + F^{\text{mod}}_{\text{intra}} + F^{\text{mod}}_{\text{ov}}}{3}$$
- **验证**：
  - 13 列全部负向。合成 `fct_team_coin`：Rank IC **-8.26%**（研报 -9.67%），ICIR **-0.717**（年化约 -2.48），Q1 月均 1.65%、Q10 月均 0.04%，Q1-Q10 多空年化 **+19.03%**，多空夏普 1.024，月胜率 **66.7%**，Q1 年化 +18.37%、最大回撤 -26.19%。
  - 三维修正：日间 -7.68%（研报 -8.77%）、日内 -6.86%（研报 -7.50%）、隔夜 -5.93%（研报 -7.55%，**ICIR -0.775 为全表最高**）；裸隔夜距离 `fct_overnight_raw` IC 达 **-9.02%**（ICIR -0.640）。

### 2.5 云开雾散（之·五，`fct_yun_kai_wu_san`）

- **核心逻辑**：借鉴 Kostopoulos et al. (2021)，以“波动率的波动率”（Vol-of-Vol）度量投资者模糊性（ambiguity）。模糊性升高时投资者急于离场、挂低价换流动性，留下“模糊时刻成交额占比 < 成交量占比”的折让痕迹；仅“持续稳定的负价差”代表无基本面过度反应，雾散后补涨（负向因子）。
- **分钟层**（09:31–15:00 共 240 根未复权 close）：
  $$r_t = \frac{C_t}{C_{t-1}}-1\ (t\ge 2), \quad \text{Vol}_t = \operatorname{std}_5(r;\, \text{ddof}=1)\ (t\ge 6), \quad \text{Amb}_t = \operatorname{std}_5(\text{Vol};\, \text{ddof}=1)\ (t\ge 10)$$
  有效分钟集合 $V$ 共 **231 根**（第 10–240 分钟）。
- **日度层**（全部矩用总体矩 $1/n$；起雾时刻 $\text{Fog} = \{t \in V : \text{Amb}_t > \overline{\text{Amb}}_d\}$）：
  $$\text{Daily\_AmbCorr} = \operatorname{corr}_{\text{pop}}(\text{Amb}_t, A_t), \quad \text{Daily\_AmtRatio} = \frac{\operatorname{mean}_{t\in\text{Fog}}(A_t)}{\operatorname{mean}_{t\in V}(A_t)}, \quad \text{Daily\_VolRatio} = \frac{\operatorname{mean}_{t\in\text{Fog}}(V_t)}{\operatorname{mean}_{t\in V}(V_t)}$$
  $$\text{Daily\_Spread} = \text{Daily\_AmtRatio} - \text{Daily\_VolRatio}$$
- **修正模糊价差**（仅修正负值；$\sigma_{10}(t)$ 为个股自身过去 10 日 `Daily_Spread` 标准差）：
  $$\text{Temp}_t = \begin{cases} \text{Daily\_Spread}_t / \sigma_{10}(t), & \text{Daily\_Spread}_t < 0 \\ \text{Daily\_Spread}_t, & \ge 0 \end{cases}, \quad \text{Corrected\_Spread}_t = \begin{cases} \text{Temp}_t \cdot \frac{s_1}{s_2}, & \text{Temp}_t < 0 \\ \text{Temp}_t, & \ge 0 \end{cases}$$
  其中 $s_1 = \sum \min(\text{Daily\_Spread}, 0)$、$s_2 = \sum \min(\text{Temp}_t, 0)$ 为当日截面总量级复原系数。
- **月度合成**（过去 20 交易日）：关联度与金额比均取 $(\text{mean}_{20}+\text{std}_{20})/2$；修正价差取 $(\text{mean}_{20}(\text{Corrected}) + \text{std}_{20}(\text{Daily\_Spread}))/2$（注意“稳”分量仍用未修正序列）；最终等权：
  $$\text{fct\_yun\_kai\_wu\_san} = \frac{\text{fct\_ambcorr} + \text{fct\_amtratio} + \text{fct\_corrspread}}{3}$$
- **验证与发现**：
  - 15 列全部负向。合成 `fct_yun_kai_wu_san`：Rank IC **-8.64%**（研报 -9.81%），ICIR **-0.691**（年化 -2.39，研报 -4.48），Q1 月均 1.57%、Q10 月均 0.40%，Q1-Q10 多空年化 **+14.30%**，月胜率 **56.1%**（研报 82.46%），Q1 年化 +18.64%、最大回撤 -17.57%。
  - **最强子因子**：模糊关联度 `fct_ambcorr` Rank IC **-10.84%**（ICIR **-0.805**，其均值列 `fct_ambcorr_mean` 达 **-11.07%**、Q1-Q10 年化 **+23.08%**）；修正价差 `fct_corrspread` -9.04%（均值列由未修正 -5.79% 提升至 -8.19%，增幅 41%）；金额比 -6.98% ≈ 数量比 -6.97%。本样本中三因子等权合成弱于最强的 `fct_ambcorr`（研报中合成强于子因子）。

### 2.6 本组核心结果汇总表（2021-01 ~ 2026-01 月度未中性化）

| 因子列 | 方向 | Rank IC（本复现） | Rank IC（研报） | ICIR（月） | Q1 月均 | Q10 月均 | 有效方向多空年化 | 月胜率 | 目标组年化 | 目标组最大回撤 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `fct_sdmx`（适度冒险） | -1 | -8.88% | -8.89% | -0.851 | +1.84% | +0.18% | +19.06% | 71.9% | +21.91% | -20.35% |
| `fct_wqd`（完整潮汐） | -1 | -7.30% | -7.90% | -0.618 | +1.48% | +0.41% | +13.32% | 61.4% | +16.49% | -22.94% |
| `fct_ypgf`（勇攀高峰） | +1 | +5.19% | +5.62% | +0.445 | +0.86% | +1.33% | +4.69% | 57.9% | +15.22% | -19.22% |
| `fct_team_coin`（球队硬币） | -1 | -8.26% | -9.67% | -0.717 | +1.65% | +0.04% | +19.03% | 66.7% | +18.37% | -26.19% |
| `fct_yun_kai_wu_san`（云开雾散） | -1 | -8.64% | -9.81% | -0.691 | +1.57% | +0.40% | +14.30% | 56.1% | +18.64% | -17.57% |

---

## 3. 多资产迁移与落地评估

### 3.1 A 股低频 / 中频（`Ashare_LFT`）

- **风险与口径警示**：本仓库 5 因子主回测均**未做行业/市值中性化与正交化**，且包含北交所 `.BJ` 小微盘。风格暴露实测：`fct_sdmx` 与波动/换手相关达 0.61/0.54，`fct_wqd` 与非流动性/换手/波动相关 0.57/0.52/0.50，`fct_ypgf` 与非流动性/换手相关 -0.50/-0.46。实盘接入指数增强（300/500/1000）或全市场选股前，**必须**对对数市值、行业哑变量及波动/换手风格做回归残差化，或纳入组合优化器的风险约束中。
- **子因子优选建议**：云开雾散的 `fct_ambcorr`（-10.84%, ICIR -0.805）与 `fct_ambcorr_mean`（-11.07%）、完整潮汐的 `fct_tide_weak_std`（-8.28%, 单调性 -0.806）、适度冒险的 `fct_ret_m`（-9.68%）及球队硬币的 `fct_overnight_modified`（ICIR -0.775）在 2021–2025 均显著优于或互补于其等权合成列。勇攀高峰 `fct_yp_mean` 表现不稳定，建议单独审慎使用 `fct_yp_std` 或重估权重。
- **低成本先导**：球队硬币仅需日频 OHLC + 换手率，构建耗时仅 16 秒，可作为日频基准因子快速上线。

### 3.2 商品期货 / 股指期货 / 国债期货（`Futures`）

本组中 **4 个因子（适度冒险、完整潮汐、勇攀高峰、云开雾散）均只依赖 1 分钟 OHLCV/amount，1 个（球队硬币）仅依赖日频 OHLC 与换手率**，完全不依赖逐笔 L3 委托/成交。

- **可直接用于分钟/日频 CTA**：
  - **高流动性商品与股指期货**：4 个分钟因子可直接在主力合约（或连续主力）1 分钟线复现。需注意三处跨品种适配：① 商品期货有夜盘且交易时长不统一（非 240 根），应按**日内连续交易时段**切分（剔除开盘集合竞价与收盘前数分钟）；② 截面去均值/截面 z 化（适度冒险的截面均值距离、云开雾散的 $s_1/s_2$）在商品截面 $N \approx 40\sim 60$ 品种上噪声较大，需改用**同板块均值、活跃品种池或滚动历史分位（时序 z-score）**替代；③ 期货 `amount` 若缺失可用 `VWAP × vol` 代理，或改用成交量 `vol`（适度冒险、完整潮汐仅用 `vol` + `close`，勇攀高峰仅用 `OHLC`，完全免 `amount`）。
  - **球队硬币迁移**：期货用 **持仓量变化/成交持仓比（Vol/OI）** 替代股票换手率 `turnover_rate`，可构建多品种日频条件动量/反转信号，尤其适合股指与有色/黑色活跃合约。
  - **国债期货（TF/T/TL）**：因品种数仅 3–4 个无法做截面排序，需改为**单品种时序状态指标**（如 `Daily_AmbCorr` 高位时降低趋势仓位或收紧止损），适合 `adapt_needed`。
- **可用 500ms 五档快照近似替代 L3**：本组全部因子均**无需**升频至逐笔 L3；在 500ms 快照下可额外用盘口成交价差或买一/卖一量替代分钟 `amount/vol` 构造更高频的 `AmbCorr` 风险温度计。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市 / 执行（`hft_maker`）

- **状态变量映射**：
  - **云开雾散 `Amb_t`（Vol-of-Vol）** 与 **`Daily_AmbCorr`**：可直接转化为实时滚动窗口（如 1s/5s/1m）的**模糊性政体指标（Ambiguity Regime）**。当 `Amb_t` 陡升且与成交量正相关（起雾伴随恐慌放量）时，说明逆向选择与跳空风险激增，做市商应立即**加宽报价价差（Spread Widening）**、缩减挂单深度并收紧最大库存阈值。
  - **适度冒险激增事件 $\Delta V_t > \mu + \sigma$**：作为**事件驱动撤单/重定价触发器**，激增发生后 5 个 bar 内若价格无反应或剧烈跳动，调整公允价偏移（Skew）而非盲目被动承接。
  - **勇攀高峰 $q_t = r_t / v_t$ 异常高波动协方差**：评估盘中波动放大的“有效补偿度”——协方差转负时倾向于趋势延续防御，减少逆向做市库存暴露。
- **延迟与撤单/库存控制**：上述指标均可在微秒/毫秒级增量滚动更新（O(1) 递推），无需全市场同步排序（将截面均值替换为该标的过去 $K$ 日同日内时段的历史均值即可实时化）。

### 3.4 可直接落地的候选因子 / 信号表达式清单

1. **适度冒险（主因子）**：`sdmx = 0.5 * (0.5*(mean20(abs(d_vol - cs_mean(d_vol))) + std20(...)) + 0.5*(mean20(abs(d_ret - cs_mean(d_ret))) + std20(...)))`（负向）
2. **完整潮汐（稳定弱势高单调子因子）**：`tide_weak_std = std20((C_qw - C_pw) / (C_pw * (qw - pw)))`（负向；合成 `0.5*z(strong) + 0.5*z(weak_std)`）
3. **勇攀高峰（方向对齐合成）**：`ypgf = 0.5 * mean20(cov_highvol(v_t, r_t/v_t)) - 0.5 * std20(cov_highvol(v_t, r_t/v_t))`（正向）
4. **球队硬币（日频条件反转）**：`team_coin = (mod_inter + mod_intra + mod_ov) / 3`（负向；期货端用 `Δ(vol/OI)` 替 `Δturnover`）
5. **云开雾散（强 alpha 子因子 `ambcorr`）**：`ambcorr = 0.5 * (mean20(corr_pop(Amb_t, Amount_t)) + std20(corr_pop(Amb_t, Amount_t)))`（负向）
