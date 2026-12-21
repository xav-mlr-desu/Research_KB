---
schema_version: '2.0'
doc_id: gh_qp_dfzq_dfq2020_risk_model
title: 东方 A 股因子风险模型（DFQ-2020）
source_type: broker_pdf
institution: 东方证券
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: 金融工程专题报告（DFQ 风险模型系列）
authors:
- 朱剑涛
- 刘静涵
report_date: '2020-05-28'
year: '2020'
publish_date: '2020-05-28'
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
- convertible_bond
migration_matrix:
  cn_equity: native
  futures_commodity: adapt_needed
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: portfolio_risk
strategy_tracks:
- cs_multifactor
- index_enhancement
economic_l1:
- volatility_higher_moments
- macro_cross_asset
- momentum_trend
- fundamental_quality_growth
economic_l2:
- realized_vol_idiosyncratic
- style_risk_beta
- ts_momentum
- growth_acceleration
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- fundamental_pit
- analyst_consensus
- holdings_flow_inst
reproducibility: needs_feature_eng
methodology:
- statistical_econometric
- convex_portfolio_opt
- closed_form_formula
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/Hugo2046/QuantsPlaybook/tree/master/B-%E5%9B%A0%E5%AD%90%E6%9E%84%E5%BB%BA%E7%B1%BB/%E6%9D%A5%E8%87%AA%E4%BC%98%E7%A7%80%E5%9F%BA%E9%87%91%E7%BB%8F%E7%90%86%E7%9A%84%E8%B6%85%E9%A2%9D%E6%94%B6%E7%9B%8A
digest_rel_path: digests/2020/东方证券/2020-05-28_dfzq_dfq2020_equity_risk_model.md
abstract: 东方证券发布新一代 A 股结构化因子风险模型 DFQ-2020，包含 40 个风险因子（10 大风格 + 29 个中信一级行业 + 1 个市场因子）。相比 DFQ-2018，重点升级 Trend（EWMA 替代均线，截面自相关 0.75→0.95）、Growth（3 年复合增速替代 1 年）、SOE（国有持股比例替代 0-1 哑变量）三大因子，并将因子协方差矩阵与残差方差估计改为 ARMA-CCC-GARCH 时间序列模型（配合分组残差拟合、横截面贝叶斯压缩及考虑自相关的日转月方差转换）。2008-01 至 2020-03 横截面调整 R² 均值：沪深 300 达 35.4%、全市场 21.4%、中证 500 为 18.6%。在 2015-06-30 极端波动期，下月预测个股波动率 102.11%（真实 111.33%，旧版仅 65.53%）、平均相关系数 50.97%（真实 59.49%，旧版仅 34.75%）。月频指数增强（2009-12 至 2020-03，TE 约束 5%、双边千三）中，沪深 300 全市场增强信息比 1.61→1.86、最大回撤 -18.56%→-14.54%、跟踪误差 7.24%→6.45%。经核验，QuantsPlaybook 同目录 `.ipynb` 实为东方证券 2019-11-27《来自优秀基金经理的超额收益》代码，与 DFQ-2020 无任何重叠。
---

# 东方 A 股因子风险模型（DFQ-2020）

## 1. 元数据与来源说明

| 字段 | 内容 |
| --- | --- |
| 报告标题 | 东方 A 股因子风险模型（DFQ-2020） |
| 机构 / 类型 | 东方证券（金融工程专题报告） |
| 署名作者 | 朱剑涛（证券分析师，S0860515060001）；刘静涵（联系人） |
| 报告日期 | `2020-05-28`（PDF 共 18 页；封面与第 4 页风格因子图经 PNG 视觉核验） |
| 库内重叠核验 | `kb.sqlite` 无 DFQ-2020 重叠记录（`external_report_ids: []`；库内 `rpt_3546400` 为 DFQ-2018《绩效归因与基金投资分析工具》，非同篇报告） |
| 核验源文件路径 | `track_b/QuantsPlaybook/B-因子构建类/来自优秀基金经理的超额收益/20200528-东方证券-金融工程专题报告：东方A股因子风险模型（DFQ~2020）.pdf` |
| 同目录代码审计 | **错位归档确认**：同目录 `py/来自优秀基金经理的超额收益.ipynb`（41 个 cell）全部为东方证券 2019-11-27《因子选股系列研究之六十二：来自优秀基金经理的超额收益》的公募基金筛选/重仓超配代码，含 **0 个** DFQ-2020/GARCH/ARMA/CCC/Huber/GMVP 相关实现。 |

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 风险因子体系（共 40 个因子）

包含 **10 大风格风险因子** + **29 个中信一级行业因子** + **1 个市场因子**。图 1 完整风格因子清单（标 ★ 为相对 DFQ-2018 改进项）：

| 大类风格 | 子因子与定义口径 |
| --- | --- |
| `Size` | 总市值对数 |
| `Beta` | 贝叶斯压缩后的市场 Beta |
| `Trend` ★ | `Trend_120 = EWMA(hl=20)/EWMA(hl=120)`；`Trend_240 = EWMA(hl=20)/EWMA(hl=240)`（以指数加权均线替代简单均线，前后两期截面自相关由 **0.75 → 0.95**） |
| `Liquidity` | `TO`（过去 243 日平均对数换手率）；`Liquidity beta`（过去 243 日个股对数换手率对市场对数换手率回归斜率） |
| `Volatility` | `Stdvol`（243 日标准波动率）；`Ivff`（243 日 FF3 特质波动率）；`Range`（243 日 `H/L - 1`）；`MaxRet_6` / `MinRet_6`（243 日最高/最低 6 日收益均值） |
| `Value` | `BP`（账面市值比）；`EP`（盈利收益率） |
| `Growth` ★ | `Delta ROE`（过去 3 年 ROE 变动均值）；`Sales_growth`（销售收入 TTM 的 3 年复合增速）；`Na_growth`（净资产 TTM 的 3 年复合增速）——替代旧版 1 年增速，避免将短期景气周期股误判为成长股 |
| `SOE` ★ | 连续型国有持股比例：`[限售股(国家持股+国有法人持股) + 非流通股(国家持股+国有法人持股)] / 总股本`（替代 0–1 虚拟变量） |
| `Cubic Size` | 市值幂次项（捕捉非线性市值风险） |
| `Certainty` | `Instholder Pct`（公募基金持仓比例）；`Cov`（分析师覆盖度，对市值正交化）；`Listdays`（上市天数） |

> **PDF 第 4 页公式排版小瑕疵**：原文写 `国有持股比例 = 限售股（国家持股+国有法人持股） + 非流通股（国家持股+国有法人持股）/总股本`，漏写分子外括号；逻辑上应将两项相加后再除以总股本。

### 2.2 协方差矩阵估计流程（$\Sigma = BFB' + S$）

1. **Step 1 风险因子暴露（$B$）**：在当日股票池内进行**市值加权标准化**，使市值加权市场组合（近似中证全指/Wind 全 A）的风格暴露等于 0。
2. **Step 2 纯因子收益率与残差收益率（日频）**：用 $t$ 日个股收益率对 $t-1$ 日风险因子暴露（29 个中信一级行业 + 10 个风格）执行**加权稳健回归**：
   - 样本权重：$\sqrt{\text{市值}}$（缓解残差异方差）；
   - 损失函数：**Huber 回归**（抑制异常值干扰）；
   - 市场因子分离：取 29 个行业因子收益率的市值加权均值作为市场因子收益率，并从各行业因子收益率中扣除该市场因子收益率。
3. **Step 3 时间序列风险预测（DFQ-2020 核心升级）**：
   - **因子协方差矩阵 $F$（ARMA + CCC-GARCH）**：对各纯因子收益率建立带 ARMA 的一维 GARCH 模型预测条件方差 $\hat{\sigma}_{k,t+1}^2$，再与历史相关系数矩阵 $R$ 组合（常条件相关 CCC-GARCH）：$\hat{F}_{t+1} = D_{t+1} R D_{t+1}$，其中 $D_{t+1} = \operatorname{diag}(\hat{\sigma}_{1,t+1}, \dots, \hat{\sigma}_{K,t+1})$。
   - **残差方差矩阵 $S$（分组 ARMA-GARCH + 相对波动调整 + 贝叶斯压缩）**：对个股分组后拟合组合残差 ARMA-GARCH 得到组合预测方差，再按个股历史波动率相对大小缩放（计算历史波动率亦需拟合 ARMA 以处理自相关），最后进行横截面贝叶斯压缩以刻画波动率均值回复。
   - **日度方差 → 月度方差**：因收益率存在自相关性，不可直接乘 21，需基于 ARMA 自相关结构完成日转月聚合。
   > **参数披露边界**：PDF **未披露** ARMA/GARCH 具体阶数 $(p,q)$、相关系数估计窗口、残差个股分组数量及贝叶斯压缩强度系数。

### 2.3 实证验证结果（PDF 第 5–14 页）

#### (1) 横截面回归解释度（2008-01-31 至 2020-03-31，12 个月滚动 Adjusted $R^2$ 均值）
- 沪深 300 成分股：**35.4%**
- 全市场：**21.4%**
- 中证 500 成分股：**18.6%**

#### (2) 极端市场环境风险预测准确度（2015-06-30，图 4）

| 模型 | 预测下月个股年化波动率 | 预测下月个股平均相关系数 |
| --- | --- | --- |
| DFQ-2018 | 65.53% | 34.75% |
| **DFQ-2020** | **102.11%** | **50.97%** |
| **真实值** | **111.33%** | **59.49%** |

#### (3) 全局最小方差组合（GMVP，2009-12 至 2020-03，图 6）
- 全市场：年化调整波动率 DFQ-2018 `17.44%` vs DFQ-2020 `17.33%`（日频），年单边换手由 **`3.42` → `2.80`**（降幅 **18.1%**）；
- 沪深 300：年单边换手 `2.68` → **`2.51`**；中证 500：`3.16` → **`3.08`**；
- 整体区间 Fligner-Killeen (FK) 波动差异不显著，但 **2019 年以来 DFQ-2020 波动率显著低于 DFQ-2018（FK 检验 $p = 0.07$）**。

#### (4) 月频指数增强组合表现（2009-12-31 至 2020-03-31，TE 约束 5%，双边千三，图 7–10）

| 增强范围 | 模型 | 年化对冲收益 | 跟踪误差（未调/调整） | 信息比（未调/调整） | 最大回撤 | 年单边换手 | 平均持股 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 沪深 300 全市场（放开行业市值） | DFQ-2018 | 12.07% | 7.24% / 8.09% | 1.61 / 1.44 | -18.56% | 4.53 | 61.31 |
| 沪深 300 全市场（放开行业市值） | **DFQ-2020** | **12.51%** | **6.45% / 7.18%** | **1.86 / 1.67** | **-14.54%** | **4.48** | 64.71 |
| 中证 500 全市场（放开行业市值） | DFQ-2018 | 17.44% | 5.88% / 6.83% | 2.76 / 2.38 | -9.26% | 4.45 | 97.72 |
| 中证 500 全市场（放开行业市值） | **DFQ-2020** | **17.57%** | **5.82% / 6.77%** | **2.81 / 2.42** | -9.28% | 4.45 | 97.86 |
| 沪深 300 成分内 | DFQ-2018 | 7.41% | 4.94% / 5.42% | 1.47 / 1.34 | -5.51% | 3.41 | 58.99 |
| 沪深 300 成分内 | **DFQ-2020** | **7.66%** | **4.82% / 5.27%** | **1.56 / 1.42** | -6.31% | 3.45 | 59.50 |
| 中证 500 成分内 | DFQ-2018 | 10.62% | 4.70% / 5.41% | 2.17 / 1.89 | -7.01% | 3.36 | 102.85 |
| 中证 500 成分内 | **DFQ-2020** | **10.88%** | **4.69% / 5.39%** | **2.23 / 1.94** | -7.06% | 3.41 | 103.15 |

> **PDF 排版勘误**：图 6–10 标题括号错写为 `2019.12.31-2020.03.31`，表内实际起止日期均为 **`2009.12.31-2020.03.31`**；正文 3.2 节多处将 `GMVP` 误拼为 `GWVP`；目录中连续出现两个 `2.1` 小节编号。

---

## 3. 多资产迁移与落地评估

### 3.1 A 股低频 / 中频（`Ashare_LFT`）
- **迁移结论**：`native`（可直接替代或对标 Barra CNE5/CNE6 作为本土化风险模型与归因底座）。
- **核心工程启示**：
  - 将 `Trend` 替换为 EWMA 比值可显著降低优化器因风险暴露跳变引发的无效换手；
  - 将传统指数衰减样本协方差替换为 **ARMA-CCC-GARCH** 显著改善波动突变期（如 2015Q2–Q3、2020Q1、2024Q1 微盘流动性冲击）的风险预警与事前 TE 控制；
  - 注意：`CCC` 假设相关系数矩阵恒定，**极端踩踏期相关性骤升**（如 2015-06-30 DFQ-2020 预测相关系数 50.97% 仍低于真实 59.49%），可进一步升级至 **DCC-GARCH** 或 Shrinkage + Regime-Switching 相关阵。
  - **可复现性限制**：PDF 仅给出方法论框架，未给出 ARMA/GARCH 阶数与压缩权重超参，需在本地数据上自行标定。

### 3.2 期货（商品 / 股指 / 国债）
- **可直接用于分钟 / 日频 CTA**：
  - 股指期货（IF/IH/IC/IM）：`direct`（成分股权重聚合后可直接监控指增组合对 DFQ 十大风格及行业暴露，用于基差对冲端风险归因）。
  - 商品期货：`adapt_needed`（将 A 股 10 风格 + 29 行业替换为商品公共因子如市场、板块、动量、Carry、波动、流动性，保留 **ARMA-CCC-GARCH 因子协方差 + 考虑自相关的多期方差聚合** 框架，直接赋能商品多品种波动率目标与风险平价组合）。
  - 国债期货：`adapt_needed`（可将 ARMA-GARCH 方差预测与自相关调整年化波动率方法迁移至 Level/Slope/Curvature 主成分风险因子阵）。
- **可用 500ms 五档快照近似替代 L3**：无需 L3。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市 / 执行（`hft_maker`）
- **映射结论**：`not_applicable`（日/月频风险模型）。但 **Huber 稳健回归估计实时 Beta/暴露 + GARCH/ARMA 条件方差突变响应** 的思想可下沉至 1m–5m 多资产篮子风险管理（如期指/ETF 组合 Delta/风格风险实时限额）。

### 3.4 可直接落地的候选因子 / 模块表达式清单

```text
# 1. DFQ-2020 改进 Trend 风格因子（风险暴露方向 0）
trend_120 = ewma(close, halflife=20) / ewma(close, halflife=120)
trend_240 = ewma(close, halflife=20) / ewma(close, halflife=240)

# 2. DFQ-2020 改进 3 年 Growth 风格因子（PIT 季报）
delta_roe_3y = mean_3y(roe_ttm - roe_ttm.shift_4q)
sales_cagr_3y = (revenue_ttm / revenue_ttm.shift_12q) ** (1/3) - 1
na_cagr_3y = (equity_ttm / equity_ttm.shift_12q) ** (1/3) - 1

# 3. DFQ-2020 改进 SOE 连续型国有持股比例（修正分子括号）
soe_ratio = (restricted_state_shares + restricted_soe_legal_shares
           + non_tradable_state_shares + non_tradable_soe_legal_shares) / total_shares

# 4. 结构化因子风险模型与 ARMA-CCC-GARCH 协方差估计
r_t = B_{t-1} @ f_t + eps_t      # WLS-Huber 回归, 权重 w_i = sqrt(mkt_cap_i)
D_{t+1} = diag(sqrt(GARCH_var(ARMA_resid(f_k))))
F_{t+1} = D_{t+1} @ corr_hist(f) @ D_{t+1}
Sigma_{t+1} = B_t @ F_{t+1} @ B_t.T + bayes_shrink(S_{t+1})

# 5. Certainty 风格因子子项
cov_orth = residual(ols(analyst_cov_180d ~ log_mkt_cap))
```
