---
schema_version: '2.0'
doc_id: gh_qp_cms_firm_lifecycle_2022
title: 基于企业生命周期的因子有效性分析——“因时制宜”系列研究之二
source_type: broker_pdf
institution: 招商证券
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: “因时制宜”系列研究之二
authors:
- 任瞳
- 周靖明
report_date: '2022-02-25'
year: '2022'
publish_date: '2022-02-25'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
migration_matrix:
  cn_equity: native
  futures_commodity: not_applicable
  futures_index: adapt_needed
  futures_treasury: not_applicable
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- quant_fundamental
- earnings_pead_analyst
economic_l1:
- fundamental_quality_growth
- valuation_carry_term
- expectations_events
- liquidity_microstructure
- volatility_higher_moments
- ml_composite_meta
economic_l2:
- profitability_quality
- growth_acceleration
- equity_valuation_ep_bp
- dividend_yield
- analyst_revision_target
- turnover_amihud_illiq
- skewness_kurtosis_jump
- multi_factor_combiner
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- fundamental_pit
- analyst_consensus
reproducibility: needs_feature_eng
methodology:
- closed_form_formula
- cross_sectional_sorting
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2022/招商证券/2022-02-25_cms_firm_lifecycle_factor_strategy.md
abstract: 招商证券提出以 ROE_TTM 为横轴、三年复合营业收入增长率（回归法）为纵轴的正交象限法划分企业导入/成长/成熟/衰退四阶段，实证验证低 ROE 端量价因子更强（复合 IC 12.31% vs 6.88%）、高 ROE 端一致预期更强（4.36% vs 2.84%）、低增长端价值稳定更强（4.58% vs 1.99%）、高增长端成长质量更强（3.51% vs 1.49%）。据此构建生命周期加权动态多因子模型（w1=2, w2=1），多空年化 39.74%、夏普 3.54（优于等权 36.61% / 3.36）。代码审计发现 Sales2EV 加现金符号错误、Gross_profit_margin_chg 误用季度环比、Netprofit_chg 语义失真、PCA 方向未锁定及样本内选因子前视偏差。
---

# 基于企业生命周期的因子有效性分析——“因时制宜”系列研究之二

## 1. 元数据与来源说明

| 字段 | 内容 |
| :--- | :--- |
| 报告标题 | 基于企业生命周期的因子有效性分析——“因时制宜”系列研究之二 |
| 作者 | 任瞳（S1090519080004）、周靖明（S1090519080007） |
| 机构 | 招商证券（定量研究团队） |
| 发布日期 | 2022-02-25（研报实证区间：2010-01-31 至 2021-11-30；代码区间：2013-01-01 至 2022-02-28） |
| 来源仓库 | `hugo2046/QuantsPlaybook`（`commit: 3906182`） |
| PDF 路径 | `track_b/QuantsPlaybook/B-因子构建类/企业生命周期/20220225-招商证券-“因时制宜”系列研究之二：基于企业生命周期的因子有效性分析.pdf`（23 页） |
| 关联代码 | `企业生命周期测试.ipynb`（45 cells）、`scr/my_factor.py`、`scr/my_scr.py`、`scr/analyze_func.py`、`scr/get_dataset.py`、`scr/utils.py`、`factor_tools/composition_factor.py` |
| KB 重叠核验 | 检索 `kb.sqlite`：`招商证券` 在 2022-02 无既有 `rpt_*` 记录；同主题参考研报包括华安证券 `rpt_4677344`（2021-11-22）、东北证券 `rpt_4848307`（2022-05-15）、华创证券 `rpt_5663713`（2024-06-18）、国泰海通 `rpt_8522245`（2026-03-16） |
| 核验状态 | `tier1_chart_verified`（完整提取 23 页 PDF 正文与表格，逐行审计全部 `.py` 与 `.ipynb` 文件） |

## 2. 核心逻辑、精确公式与实现口径

### 2.1 企业生命周期象限划分法

报告对比了行业周期定位法、变量分析法、现金流组合法（Dickinson 2006：导入 `-/-/+`、成长 `+/-/+`、成熟 `+/-/-`、衰退 `+/+/-(+)`、其余为动荡期）及自创**象限划分法**（p.4–7）：

- 横轴：$x = \text{ROE\_TTM}$；
- 纵轴：$y = \text{三年复合营业收入增长率（回归法）}$，即对过去 3 年营收关于 $[0, 1, 2]$ 做 OLS 斜率并除以均值的绝对值：
  $$g_{\text{OLS}} = \frac{\hat{\beta}_{\text{OLS}}(\text{Rev}_{y-2}, \text{Rev}_{y-1}, \text{Rev}_y)}{\left|\overline{\text{Rev}}\right|}$$
- 未修正象限法：以两指标截面**中位数**为原点划分四象限；报告观测到两者横截面相关系数为 $0.3247$（截至 2021-11-30），故在**修正象限法**中将营收增长对 ROE 做回归正交化（残差作为纵轴，p.6 图 4）。
- 四阶段定义：导入期（低 ROE、高增长）、成长期（高 ROE、高增长）、成熟期（高 ROE、低增长）、衰退期（低 ROE、低增长）。
- ST 股检验（图 5，2021-11-30）：象限划分法将 **64.48%** 的 ST 个股归入衰退期（五阶段现金流组合法仅 27.47%、四阶段 39.56%），误判为成长期的比例显著最低。

### 2.2 四维候选因子与一维分组实证（表 3–10，2010-01-31 至 2021-11-30）

研报在每个月末按单维度将全 A 等分 3 组（`group1` 低、`group2` 中、`group3` 高），组内按因子前/后 20% 构造多空：

| 适用象限维度 | 因子类别 | 因子名（方向） | 研报精确定义 | `group1` IC / IR | `group2` IC / IR | `group3` IC / IR |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 低 ROE 端 | 量价指标 | `VolAvg_20D_240D` (-) | 过去20日均量 / 过去240日均量 | 8.48% / 0.70 | 6.76% / 0.51 | 4.92% / 0.36 |
| 低 ROE 端 | 量价指标 | `VolCV_20D` (-) | 过去20日成交量标准差 / 均值 | 5.95% / 0.77 | 5.44% / 0.72 | 3.56% / 0.41 |
| 低 ROE 端 | 量价指标 | `RealizedSkewness_240D` (-) | 过去240日日收益率偏度 | 5.67% / 0.62 | 4.43% / 0.50 | 2.35% / 0.23 |
| 低 ROE 端 | 量价指标 | `ILLIQ_20D` (+) | $\frac{1}{20}\sum |r_t| / \text{Amount}_t$ | 10.15% / 0.76 | 8.36% / 0.58 | 5.11% / 0.31 |
| 低 ROE 端 | 量价复合 | **复合量价指标** | 4 因子复合 | **12.31% / 1.05** (t=12.51) | 10.28% / 0.87 | 6.88% / 0.57 |
| 高 ROE 端 | 一致预期 | `EPS_FY1_R3M` (+) | 一致预期 EPS 相对 3 个月前变化 | 2.55% / 0.31 | 3.74% / 0.54 | 4.14% / 0.46 |
| 高 ROE 端 | 一致预期 | `Sales_FY1_R3M` (+) | 一致预期营收相对 3 个月前变化 | 1.66% / 0.23 | 2.39% / 0.42 | 3.63% / 0.49 |
| 高 ROE 端 | 一致预期 | `Operatingprofit_FY1_R3M` (+) | 一致预期营业利润相对 3 个月前变化 | 2.93% / 0.34 | 3.58% / 0.50 | 4.49% / 0.49 |
| 高 ROE 端 | 预期复合 | **复合一致预期指标** | 3 因子复合 | 2.84% / 0.36 | 3.12% / 0.49 | **4.36% / 0.51** (t=6.04) |
| 低增长端 | 价值稳定（行业中性） | `BP_LR` (+) | 归母净资产_最新 / 总市值 | 3.69% / 0.39 | 3.37% / 0.31 | 1.85% / 0.17 |
| 低增长端 | 价值稳定（行业中性） | `EP_Fwd12M` (+) | 未来12个月预测 EPS / 收盘价 | 4.97% / 0.43 | 3.24% / 0.26 | 2.21% / 0.21 |
| 低增长端 | 价值稳定（行业中性） | `Sales2EV` (+) | $\text{Rev\_TTM} / (\text{MCap} + \text{NCL} - \text{Cash})$ | 2.71% / 0.34 | 2.44% / 0.27 | 1.15% / 0.12 |
| 低增长端 | 价值稳定（行业中性） | `Div_TTM` (+) | 近12个月现金股利 / 市值 | 3.22% / 0.30 | 2.25% / 0.18 | 1.31% / 0.10 |
| 低增长端 | 价值复合 | **复合价值稳定指标** | 4 因子复合 | **4.58% / 0.46** (t=5.52) | 3.95% / 0.34 | 1.99% / 0.17 |
| 高增长端 | 成长质量 | `Gross profit margin chg` (+) | 销售毛利率同比变化 | 1.32% / 0.25 | 1.88% / 0.34 | 2.29% / 0.40 |
| 高增长端 | 成长质量 | `Netprofit_chg` (+) | 近半年利润增速变化 | 1.39% / 0.17 | 3.09% / 0.38 | 3.25% / 0.34 |
| 高增长端 | 成长质量 | `Expected_Profit_Growth` (+) | 预期未来两年复合利润增速 | 0.22% / 0.02 | 1.57% / 0.12 | 2.16% / 0.19 |
| 高增长端 | 质量复合 | **复合成长质量指标** | 3 因子复合 | 1.49% / 0.21 | 2.88% / 0.35 | **3.51% / 0.37** (t=4.46) |

注：研报中未报告交易费用假设，表 4/6/8/10 均基于月度 IC。

### 2.3 四象限强弱因子验证与动态多因子模型（表 11–15）

四象限强势/弱势因子映射（p.17 图 28）：
- **导入期**：强 = 量价 + 成长质量；弱 = 一致预期 + 价值稳定；
- **成长期**：强 = 一致预期 + 成长质量；弱 = 量价 + 价值稳定；
- **成熟期**：强 = 一致预期 + 价值稳定；弱 = 量价 + 成长质量；
- **衰退期**：强 = 量价 + 价值稳定；弱 = 一致预期 + 成长质量。

| 象限（基准=阶段等权） | 强势多头/基准年化 / IR | 强势多空年化 / 夏普 / 回撤 | 弱势多空年化 / 夏普 / 回撤 | 阶段结论 |
| :--- | :---: | :---: | :---: | :--- |
| 导入期（表 11） | 15.41% / 2.86 | 30.99% / 2.92 / 10.97% | 9.19% / 1.03 / 13.54% | 强势全面碾压弱势 |
| 成长期（表 12） | 9.08% / 1.48 | 19.17% / 1.86 / 7.42% | 15.36% / 1.30 / 22.46% | 强势更稳健 |
| 成熟期（表 13） | 4.07% / 0.56 | 13.05% / 1.13 / 8.48% | 22.32% / 2.10 / 17.37% | 全期弱势更强，但 2017 年后强势反超（图 35–36） |
| 衰退期（表 14） | 11.13% / 2.24 | 26.30% / 2.74 / 5.98% | 6.26% / 0.83 / 8.20% | 强势全面碾压弱势 |

**动态多因子合成公式**（p.21，原文排印笔误写为 `weight1=2，weight1=1`，实意 `weight2=1`）：
$$\text{Factor\_Smart} = w_1 \cdot (\text{factor\_strong}_1 + \text{factor\_strong}_2) + w_2 \cdot (\text{factor\_weak}_1 + \text{factor\_weak}_2), \quad w_1=2,\ w_2=1$$

各象限合成后取前/后 100 只构建多空（表 15，2010-01-31 至 2021-11-30，基准=等权万得全 A）：

| 策略 | 多头年化 / 夏普 | 多头/基准年化 / IR / 回撤 | 多空年化 / 夏普 / 最大回撤 / 收益回撤比 |
| :--- | :---: | :---: | :---: |
| **优化多因子（生命周期加权）** | **27.29% / 0.97** | **14.90% / 1.93 / 8.21%** | **39.74% / 3.54 / 5.97% / 6.65** |
| 等权多因子（对照） | 25.26% / 0.92 | 12.90% / 1.71 / 10.94% | 36.61% / 3.36 / 9.47% / 3.87 |
| 等权万得全 A 基准 | 10.73% / 0.39 | — | —（基准回撤 48.01%） |

### 2.4 QuantsPlaybook 代码逐行审计（发现多项严重 Bug 与策略偏离）

笔记本回测区间为 `2013-01-01` 至 `2022-02-28`（仅实现 10/14 个子因子，缺失 `EPS_FY1_R3M`、`Sales_FY1_R3M`、`Div_TTM`、`Expected_Profit_Growth`），输出为：全因子 PCA 合成（Cell 37）复合年化 `13.93%` / 夏普 `0.614` / 最大回撤 `-50.57%`；筛选 Top-2 强因子后 PCA 合成（Cell 43）复合年化 `20.05%` / 夏普 `0.764` / 最大回撤 `-44.81%`。**审计发现 10 项关键缺陷：**

1. **符号错误 (`Sales2EV`, `scr/my_factor.py:253-257`)**：代码计算 `ev = market_cap + total_non_current_liability + cash_equivalents`，**错误加上货币资金**（PDF 表 7 明确为减去货币资金）。且 `sales_ttm` 用 4 个季度 `.mean()` 而非 `.sum()`（数值缩为 1/4 且在缺失时扭曲截面）。
2. **滞后周期与比率失真 (`Gross_profit_margin_chg`, `scr/my_factor.py:273-274`)**：使用 `gross_profit_margin / gross_profit_margin_1 - 1`，既误将季度环比（`_1`）当作同比（`_4`），又在毛利率为负或近零时发生符号反转与发散。
3. **语义错误 (`Netprofit_chg`, `scr/my_factor.py:291-295`)**：计算 `(net_profit + net_profit_1) / sum(4Q)`，实质为“近两季利润占 TTM 比例”（分母 ≤ 0 时无意义），而非研报定义的“近半年利润增速变化”。
4. **窗口与字段偏离 (`Operatingprofit_FY1`, `scr/my_factor.py:206-215`)**：`max_window = 20`（注释 `# 时间长了超限....`），仅回溯 1 个月而非 3 个月；且字段取 `short_term_predicted_earnings_growth`（增速）而非营业利润预测值本身。
5. **象限划分缺失正交化与中位数 (`quadrant`, `scr/my_factor.py:77-97`)**：PDF 规定使用中位数原点并对 ROE 正交化；代码用**均值**且未正交化；`income_frame.fillna(0)` 将缺失历史营收补零，虚增次新股增速；`calc_growth` 用 `**(1/3)`（3 年仅 2 个间隔）且负值报错。
6. **样本内前视偏差（`企业生命周期测试.ipynb` Cell 39）**：`strong_factor` 直接读取全样本 `res2[name].ic_info_table` 的 `mean_ret` 挑出各象限前 2 强因子，再在同一区间重跑 `res3` 回测，将年化收益从 `13.93%` 虚增至 `20.05%`。
7. **PCA 符号翻转与忽略方向（Cell 24 & 40）**：传入 `comp_params={'method': 'pca', 'window': 5, 'is_rank': False}`，既未按因子先验方向乘 ±1，又因 `IncrementalPCA(n_components=1)` 特征向量符号任意翻转（见 Cell 30 成熟期输出：`复合因子` 在 group1 IC=+0.0585 而底层 `BP_LR`/`Sales2EV` 在 group3 为负）。
8. **未定义变量与截面 `shift` Bug（`factor_tools/composition_factor.py`）**：
   - `fac_ic_half`（line 325）：在 `ic` 定义之前执行 `if window > len(ic):`（必然 `UnboundLocalError`）。
   - `fac_ic_half` / `fac_maxicir_ledoit` / `fac_maxicir_cov` / `fac_maxic`：`groupby(level='date').transform(lambda x: x.shift(-1))` **在股票横截面上错位移动**而非沿时间轴移动；`fac_ret_half` 无分组直接 `shift(-1)`。
   - `calc_information_coefficient` / `calc_ols` 使用 `group.fillna(0)` 污染相关性与斜率；`fac_pca` 切片 `periods[window:]` 漏掉首期 `periods[window-1]`。
9. **死分支 Bug (`scr/analyze_func.py:447`)**：`get_factor_target_group_returns` 中 `desc=False` 分支先取 `[factor_name]` Series 再用 `x[factor_name]` 索引，必然触发 `KeyError`；`perf_stats` 将月度 VaR 误标为 `'Daily value at risk'`。
10. **策略结构偏离**：PDF 构造 `Factor_Smart = 2*strong + 1*weak`、前后 100 只；笔记本改为四象限各取 PCA 前 30 只等权拼合，且 `res3` 完全丢弃弱势因子。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：核心“状态依赖因子加权”框架（regime-conditional multi-factor weighting）高度适合接入 `Ashare_LFT` 月度截面选股框架。落地时务必修复代码中的 5 个底层因子口径（`Sales2EV` 减现金与 TTM 求和、`GPM_chg` 同比差值、PIT 营收正交化、严格 `t-1` 可得性），并剔除样本内选因子；同时用 IC/IR 滚动加权或先验方向固定替代无符号约束的 PCA。2017 年后 A 股机构化加深，高 ROE 端预期因子与成熟期价值+预期组合更具持久性。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：不适用（企业财务生命周期无商品/国债对应物）。
  - **可用 500ms 五档快照近似替代 L3**：不适用。
  - **依赖逐笔委托无法直接复现**：无；但**思维范式可迁移至股指期货（`futures_index`）**——按成分股或宏观盈利周期对指数做“高/低盈利 × 高/低增速”状态切分，动态调整量价（成交量比率/偏度）与估值/盈利预期权重；**`etf_lof` / `convertible_bond`** 可通过正股或成分股的生命周期象限暴露实现风格因子动态配权。
- **高频做市/执行 (`hft_maker`)**：不直接适用。但低 ROE 象限股票高波动、低机构覆盖、高量价敏感度的实证结论（图 8 与表 4）可作为做市风控与执行滑点分层参考：低 ROE 池需放宽库存风险厌恶与报价价差，高 ROE/成熟期机构重仓池可收紧价差并利用更深盘口。
- **可直接落地的候选因子/信号表达式清单**：
  1. `quadrant_id = orthogonal_quadrant(roe_ttm, ols_rev_growth_3y)`（2×2 象限标签）
  2. `pv_comp = z(-mean20(vol)/mean240(vol)) + z(-std20(vol)/mean20(vol)) + z(-skew240(ret)) + z(mean20(abs(ret)/amount))`
  3. `val_comp = ind_neu(z(bp_lr)) + ind_neu(z(ep_fwd12m)) + ind_neu(z(rev_ttm / (mcap + ncl - cash))) + ind_neu(z(div_ttm))`
  4. `factor_smart = 2 * (strong_1 + strong_2) + 1 * (weak_1 + weak_2)`（按个股当期象限赋权）
