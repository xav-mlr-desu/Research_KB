---
schema_version: '2.0'
doc_id: gh_htsc_6cat_daily_repro
title: 华泰证券多因子系列六大日频类因子全景复现汇编（估值/动量/换手率/波动率/技术/历史分位数）
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: github_sellside_multifactor_replication
series: 华泰多因子系列（2/4/5/6/11/13）
authors:
- 林晓明
- 陈烨
- 李子钰
report_date: '2019-10-15'
year: '2019'
publish_date: '2019-10-15'
content_genre: factor_compendium
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- futures_index
- futures_commodity
- convertible_bond
migration_matrix:
  cn_equity: native
  futures_commodity: adapt_needed
  futures_index: direct
  futures_treasury: not_applicable
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- index_enhancement
- smart_beta_dividend
economic_l1:
- valuation_carry_term
- momentum_trend
- liquidity_microstructure
- volatility_higher_moments
- reversal_mean_reversion
economic_l2:
- equity_valuation_ep_bp
- dividend_yield
- cs_momentum
- turnover_amihud_illiq
- realized_vol_idiosyncratic
- range_amplitude
- short_term_reversal
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- fundamental_pit
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/jianglang740/SellSide-Multifactor-Replication/tree/main/%E5%8D%8E%E6%B3%B0%E8%AF%81%E5%88%B8%E5%A4%A7%E7%B1%BB%E5%9B%A0%E5%AD%90%E5%A4%8D%E7%8E%B0
digest_rel_path: digests/2019/华泰证券/2019-10-15_gh_htsc_6cat_daily_repro_6cat_factors.md
abstract: 基于 SellSide-Multifactor-Replication 开源项目，统一在 2016-01-04 ~ 2025-12-31 全 A（含北交所）日频行情下，完整复现并月度调仓回测华泰证券《华泰多因子系列》6 个日频支撑大类（系列 2 估值 4 列、系列 4 动量 13 列、系列 5 换手率 12 列、系列 6 波动率 15 列、系列 11 Alpha101 技术 7 列、系列 13 估值历史分位数 16 列，合计 67 个因子）。全局 MAD 去极值/Z-score（未做行业/市值中性化）口径下，ICIR 最强分别为换手波动乖离 bias_std_turn_1m（-0.807）、技术量价 Alpha44（+0.820）、Alpha13（+0.777）、指数换手加权动量 exp_wgt_return_6m（-0.712）、特质波动不对称 id2_std_umd_3m（-0.696）、std_turn_1m（-0.697）与 SP 8 季分位 ts_rank_sp_8q（+0.523）。
---

# 华泰证券多因子系列六大日频类因子全景复现汇编

## 1. 元数据与来源说明

- **汇编范围**：华泰证券金工《华泰多因子系列》中可由日频量价与估值字段完整复现的 6 个大类（共 67 个因子；成长/财务质量/一致预期/资金流向因财报/预期/逐笔字段缺口暂未纳入）：
  1. 系列 2：《单因子测试之估值类因子》（`2016-09-29`，林晓明 S0570516010001 / 陈烨）
  2. 系列 4：《单因子测试之动量类因子》（`2016-12-20`，林晓明 / 陈烨）
  3. 系列 5：《单因子测试之换手率类因子》（`2017-01-09`，林晓明 / 陈烨）
  4. 系列 6：《单因子测试之波动率类因子》（`2017-03-27`，林晓明 / 陈烨）
  5. 系列 11：《单因子测试之海量技术因子》（`2019-05-21`，林晓明 / 陈烨 S0570518080004 / 李子钰）
  6. 系列 13：《单因子测试之历史分位数因子》（`2019-10-15`，林晓明 / 陈烨 / 李子钰）
- **复现代码仓**：[SellSide-Multifactor-Replication](https://github.com/jianglang740/SellSide-Multifactor-Replication) → `华泰证券大类因子复现/`
- **统一回测口径**（`README.md` 及各 `factor_build_*.py` / `月度回测结果汇总.csv`）：
  - **样本区间**：`2016-01-04 ~ 2025-12-31`（10 年全 A 含北交所），月度调仓（月底截面计算、次月持有，ffill 至日频且月末行恢复当月值）。
  - **预处理口径**：统一框架、全局 MAD 去极值 + Z-score 标准化，**未做行业/市值中性化**（注意：未中性化时估值/波动率/换手率因子同时携带部分风格暴露）。
  - **数据代理说明**：`HAlpha` 与 `id1/id2` 中的市场收益采用全 A 流通市值加权日/月收益代理；`size`、`bp` 因子收益采用每日 top/bottom 20% 等权多空收益代理；技术因子 `VWAP = amount*10/vol * adj_factor`。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 六大类因子精确公式汇总（核验自 `factor_build_*.py`）

1. **估值因子（4 列，系列 2）**：分母为 0/缺失置 NaN，负值保留。
   $$\mathrm{EP} = \frac{1}{\mathrm{pe\_ttm}}, \quad \mathrm{BP} = \frac{1}{\mathrm{pb}}, \quad \mathrm{SP} = \frac{1}{\mathrm{ps\_ttm}}, \quad \mathrm{DP} = \mathrm{dv\_ttm}$$
2. **动量因子（13 列，系列 4）**：$N \in \{21, 63, 126, 252\}$（1m/3m/6m/12m），$r_d$ 为后复权 `close_adj` 日收益，$\mathrm{tr}_d$ 为自由流通换手率 `turnover_rate_f`。
   $$\mathrm{return}_{N} = \frac{C_t}{C_{t-N}} - 1, \qquad \mathrm{wgt\_return}_{N} = \frac{\sum_{d=t-N+1}^t r_d \cdot \mathrm{tr}_d}{\sum_{d=t-N+1}^t \mathrm{tr}_d}$$
   $$\mathrm{exp\_wgt\_return}_{N} = \frac{\sum_{d=t-N+1}^t r_d \cdot \mathrm{tr}_d \cdot e^{-(t-d)/(N/4)}}{\sum_{d=t-N+1}^t \mathrm{tr}_d \cdot e^{-(t-d)/(N/4)}}, \qquad \mathrm{HAlpha} = \hat{\alpha}_{60\mathrm{m}}(r_{i,m} \sim r_{\text{mkt},m})$$
3. **换手率因子（12 列，系列 5）**：$N \in \{21, 63, 126\}$，长期基准窗口 `24m = 504` 日（要求完整窗口）。
   $$\mathrm{turn}_N = \overline{\mathrm{tr}}_N, \quad \mathrm{bias\_turn}_N = \frac{\overline{\mathrm{tr}}_N}{\overline{\mathrm{tr}}_{504}} - 1, \quad \mathrm{std\_turn}_N = \sigma(\mathrm{tr}_N), \quad \mathrm{bias\_std\_turn}_N = \frac{\sigma(\mathrm{tr}_N)}{\sigma(\mathrm{tr}_{504})} - 1$$
4. **波动率因子（15 列，系列 6）**：$r_{\text{high}} = \mathrm{high}/\mathrm{pre\_close} - 1,\; r_{\text{low}} = \mathrm{low}/\mathrm{pre\_close} - 1$。
   - 收益率标准差：`std_1m/3m/4m/5m/6m`；日内极值收益波动：`high_r_std_4m`、`low_r_std_4m`、`hml_r_std_5m = σ(r_high,105) - σ(r_low,105)`、`hpl_r_std_5m = σ(r_high,105) + σ(r_low,105)`。
   - 63 日特质波动率：`id1_std_3m`（对市场收益一元回归残差标准差）；`id2_std_3m`（对市场+规模+BP 三元回归残差标准差），并按残差正负拆分为 `up`、`down`、`umd = up - down`、`upd = up + down`。
5. **技术因子 Alpha101 精选（7 列，系列 11）**：`O/H/L/C/W` 后复权，`V` 原始成交量，`rank` 为截面百分比秩：
   - `Alpha3` $= -\mathrm{corr}_{10}(\mathrm{rank}(O), \mathrm{rank}(V))$
   - `Alpha13` $= -\mathrm{rank}(\mathrm{cov}_5(\mathrm{rank}(C), \mathrm{rank}(V)))$
   - `Alpha15` $= -\mathrm{sum}_3(\mathrm{rank}(\mathrm{corr}_3(\mathrm{rank}(H), \mathrm{rank}(V))))$
   - `Alpha16` $= -\mathrm{rank}(\mathrm{cov}_5(\mathrm{rank}(H), \mathrm{rank}(V)))$
   - `Alpha44` $= -\mathrm{corr}_5(H, \mathrm{rank}(V))$
   - `Alpha50` $= -\max_5(\mathrm{rank}(\mathrm{corr}_5(\mathrm{rank}(V), \mathrm{rank}(W))))$
   - `Alpha55` $= -\mathrm{corr}_6\!\left(\mathrm{rank}\!\left(\frac{C - \min_{12}(L)}{\max_{12}(H) - \min_{12}(L)}\right), \mathrm{rank}(V)\right)$
6. **历史分位数因子（16 列，系列 13）**：基础因子 $F \in \{\mathrm{EP}, \mathrm{BP}, \mathrm{SP}, \mathrm{DP}\}$，回看季数 $n \in \{2, 4, 8, 12\}$（窗口 $W=63n$ 日，要求完整无缺失）：
   $$\mathrm{ts\_rank}(F, n)_t = \frac{\#\{d \in [t-W+1, t] : F_d \le F_t\}}{W}$$

### 2.2 全 67 因子实测核验（截取自各 `月度回测结果汇总.csv` 全部代表项，2016–2025）

> 注：负向因子的「多空年化」在框架内按 `Q10 - Q1` 报告为负值，实盘有效多空方向为 `Q1 - Q10`。

**表 A：各大类 Top 2–3 核心代表因子（100% 源自 CSV 实测）**

| 大类 | 因子名 | 方向 | Rank IC | ICIR | 多空年化 (Q10-Q1) | 多空夏普 | 月胜率 |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 估值 | `fct_bp` | +1 | +5.75% | +0.365 | +9.43% | +0.51 | 55.6% |
| 估值 | `fct_sp` | +1 | +4.13% | +0.309 | +8.82% | +0.58 | 54.7% |
| 估值 | `fct_dp` | +1 | +3.93% | +0.340 | +2.40% | +0.21 | 54.7% |
| 估值 | `fct_ep` | +1 | +4.00% | +0.273 | -1.10% | -0.07 | 53.0% |
| 动量 | `fct_exp_wgt_return_6m` | -1 | -9.09% | -0.712 | -21.33% | -1.33 | 64.1% |
| 动量 | `fct_exp_wgt_return_3m` | -1 | -8.34% | -0.680 | -19.49% | -1.31 | 67.5% |
| 动量 | `fct_wgt_return_3m` | -1 | -8.02% | -0.667 | -17.02% | -0.96 | 65.0% |
| 动量 | `fct_return_1m` | -1 | -5.59% | -0.403 | -16.04% | -0.93 | 62.4% |
| 换手率 | `fct_std_turn_1m` | -1 | -9.96% | -0.697 | -20.61% | -1.16 | 69.2% |
| 换手率 | `fct_bias_std_turn_1m` | -1 | -7.84% | -0.807 | -18.46% | -1.53 | 70.1% |
| 换手率 | `fct_turn_1m` | -1 | -9.44% | -0.589 | -20.36% | -1.08 | 66.7% |
| 换手率 | `fct_bias_std_turn_3m` | -1 | -6.91% | -0.726 | -17.23% | -1.46 | 68.4% |
| 波动率 | `fct_high_r_std_4m` | -1 | -9.41% | -0.553 | -15.83% | -0.72 | 60.7% |
| 波动率 | `fct_std_1m` | -1 | -9.17% | -0.541 | -15.52% | -0.72 | 59.0% |
| 波动率 | `fct_id2_std_umd_3m` | -1 | -5.77% | -0.696 | -12.03% | -1.00 | 72.6% |
| 波动率 | `fct_id2_std_up_3m` | -1 | -8.54% | -0.694 | -14.52% | -0.91 | 66.7% |
| 技术 | `fct_alpha44` | +1 | +4.90% | +0.820 | +11.13% | +1.63 | 72.6% |
| 技术 | `fct_alpha13` | +1 | +5.13% | +0.777 | +11.93% | +1.37 | 65.0% |
| 技术 | `fct_alpha16` | +1 | +5.21% | +0.727 | +11.70% | +1.34 | 70.1% |
| 技术 | `fct_alpha3` | +1 | +4.33% | +0.764 | +11.13% | +1.51 | 72.6% |
| 历史分位数 | `fct_ts_rank_sp_8q` | +1 | +5.43% | +0.523 | +10.02% | +0.75 | 64.1% |
| 历史分位数 | `fct_ts_rank_sp_2q` | +1 | +5.42% | +0.462 | +8.90% | +0.63 | 58.1% |
| 历史分位数 | `fct_ts_rank_bp_8q` | +1 | +5.43% | +0.445 | +4.48% | +0.29 | 53.8% |
| 历史分位数 | `fct_ts_rank_ep_2q` | +1 | +4.35% | +0.416 | +1.27% | +0.11 | 53.0% |

**核心经验洞察**：
1. 2016–2025 全 A 口径下，传统估值 `EP` 多空失效（`-1.10%`），而 `BP`（`+9.43%`）、`SP`（`+8.82%`）及估值自身时序分位数 `ts_rank_sp_8q`（ICIR 从 `+0.309` 跃升至 **`+0.523`**、月胜率 `64.1%`）显著增强了价值因子的跨行业可比性。
2. 动量类全部 13 列在 A 股月度截面上均呈现显著**反转**（负向）；引入换手率与指数衰减加权后（`exp_wgt_return_6m`），ICIR 从原始 `return_6m` 的 `-0.304` 翻倍强化至 **`-0.712`**，多空年化收益达 **`21.33%`**。
3. 换手率与波动率的「乖离/非对称化」大幅提升夏普：`bias_std_turn_1m` 夏普 **`1.53`**（vs `turn_1m` `1.08`），`id2_std_umd_3m`（上行残差波动减下行残差波动）月胜率高达 **`72.6%`**。
4. WorldQuant Alpha101 精选量价负相关因子在 2016–2025 样本外依然极为稳健，全部 7 列 ICIR 均超 `+0.71`，其中 `Alpha44` ICIR `+0.820`、多空夏普 `+1.63`。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：
  - 67 个日频因子均为标准截面 Alpha 底座，建议实盘叠加**申万/中信一级行业中性化 + 流通市值中性化**后复核纯 Alpha 留存率（尤其 `BP`/`SP`/`std_turn`/`high_r_std`），并将 `ts_rank_sp_8q`、`exp_wgt_return_6m`、`bias_std_turn_1m`、`id2_std_umd_3m`、`Alpha44`/`Alpha16` 作为指数增强（300/500/1000）的基准因子池。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：量价类子集（`return_Nm`、`std_Nm`、`high_r_std`/`low_r_std`、`turn_Nm`/`bias_std_turn_Nm` 改用成交量或 OI 换手率、以及 Alpha3/13/15/16/44/50/55 的截面量价负相关算子）**零财报依赖**，可直接用于商品期货横截面多空轮动（但需重测方向——商品中动量常为正向而非反转，且量价相关性在日内 5m/15m 需重新标定）；估值与历史估值分位数类因子**不适用于商品/国债期货**（仅可用基差/展期率的历史分位数 `ts_rank(basis, n)` 迁移思想）。
  - **可用 500ms 五档快照近似替代 L3**：不适用。
  - **依赖逐笔委托无法直接复现**：无。
- **高频做市/执行 (`hft_maker`)**：
  - `Alpha44`/`Alpha16`/`Alpha55` 刻画的「量价正相关→见顶回落 / 量价负相关→蓄势上涨」微观结构逻辑，可降维至 1s/5s K 线或滚动成交量分桶（volume bar）上，作为高频做市商短期 mid-price 偏移与主动吃单方向预警特征。
- **可直接落地的候选因子/信号表达式清单**（12 项 Top 代表，完整公式见 §2.1）：
  1. `fct_bp = 1 / pb`、`fct_sp = 1 / ps_ttm`
  2. `fct_exp_wgt_return_6m = sum_126(r_d * turn_f_d * exp(-x/31.5)) / sum_126(turn_f_d * exp(-x/31.5))`
  3. `fct_wgt_return_3m = sum_63(r_d * turn_f_d) / sum_63(turn_f_d)`
  4. `fct_std_turn_1m = ts_std(turnover_rate_f, 21)`、`fct_bias_std_turn_1m = ts_std(turnover_rate_f, 21) / ts_std(turnover_rate_f, 504) - 1`
  5. `fct_high_r_std_4m = ts_std(high / pre_close - 1, 84)`、`fct_id2_std_umd_3m = std(eps_pos, 63) - std(eps_neg, 63)`
  6. `fct_alpha44 = -corr(high, rank(vol), 5)`、`fct_alpha16 = -rank(cov(rank(high), rank(vol), 5))`
  7. `fct_ts_rank_sp_8q = ts_rank(1 / ps_ttm, 504)`、`fct_ts_rank_bp_8q = ts_rank(1 / pb, 504)`
