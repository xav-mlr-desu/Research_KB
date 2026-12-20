---
schema_version: '2.0'
doc_id: gh_qp_tfzq_adaptive_risk_enh
title: 基于自适应风险控制的指数增强策略
source_type: broker_pdf
institution: 天风证券
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: 金工专题报告
authors:
- 吴先兴
- 张欣慰
report_date: '2018-07-05'
year: '2018'
publish_date: '2018-07-05'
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
  futures_index: adapt_needed
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: portfolio_risk
strategy_tracks:
- index_enhancement
- cs_multifactor
economic_l1:
- ml_composite_meta
- volatility_higher_moments
economic_l2:
- multi_factor_combiner
- realized_vol_idiosyncratic
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- fundamental_pit
- analyst_consensus
reproducibility: ready_formula
methodology:
- convex_portfolio_opt
- cross_sectional_sorting
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: ''
digest_rel_path: digests/2018/天风证券/2018-07-05_tfzq_adaptive_risk_control_index_enh.md
abstract: 天风证券提出“对称正交+反向归零”收益预测模型与“无协方差矩阵线性个股偏离+自适应跟踪误差控制”指数增强框架。①对 25 个有效因子做 MAD 保序去极值、Z-Score 与市值行业中性化后，执行 Löwdin 对称正交消除多重共线性（复合因子 IC 从 0.1238 升至 0.1330，年化 ICIR 从 6.1065 升至 7.0424），并对滚动 12 期 IC 均值与先验逻辑反向的因子权重归零（ICIR 进一步升至 7.5281，胜率 96.08%）；②以线性个股权重偏离替代二次 TE 约束避免协方差矩阵估计误差，再基于滚动 3 个月各偏离档位实际 TE 单调性自适应选择下期满足 TE_k <= TE_target 的最大偏离度。2010.01-2018.06（双边 0.3%），自适应风控沪深 300/中证 500/中证 1000 年化超额 12.25%/17.57%/19.75%，信息比 3.88/4.77/5.19，相对最大回撤由静态的 3.02%/3.95%/4.41% 降至 2.28%/2.62%/2.71%。另附 QuantsPlaybook 配套 Notebook 与回测模块逐行代码审计（检出 7 处严重 Bug）。
---

# 基于自适应风险控制的指数增强策略

## 1. 元数据与来源说明

- **报告标题**：金融工程：基于自适应风险控制的指数增强策略
- **发布机构**：天风证券研究所（金融工程团队）
- **作者**：吴先兴（SAC: S1110516120001）、张欣慰（SAC: S1110517010003）
- **报告日期**：2018-07-05（20 页）
- **源文件**：`raw_sources/github/track_b/QuantsPlaybook/B-因子构建类/多因子指数增强/20180705-天风证券-金工专题报告：基于自适应风险控制的指数增强策略.pdf`
- **配套代码文件**：
  - `py/基于自适应风险控制的指数增强策略.ipynb`（聚宽平台复现，含 2010–2020.09 分层抽样与 SLSQP 静态指增尝试）
  - `回测模块.py`（读取 `result_df.csv` 执行月度调仓回测）
  - 同目录另存参考报告 `【华泰金工】指数增强方法汇总及实例20180531.pdf`（未在本摘要展开）
- **`kb.sqlite` 重合核验**：无 `rpt_*` 重复记录（`external_report_ids: []`）。
- **验证方式**：全文 `pdftotext` 提取、第 15–16 页原图核验，及两个配套代码文件逐行审查。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 因子库与预处理（表 1，25 个因子）
涵盖 8 大类 25 个有效因子：
- **规模**：`LNCAP`；**估值**：`BP`, `EPTTM`, `SPTTM`；**技术**：`REVERSE1M`(20日), `REVERSE3M`(60日)；
- **成长**：`NETPROFITINCYOY`, `OPERREVINCYOY`, `OPERPROFITINCYOY`, `SUE`, `SUR`；
- **盈利**：`ROE`, `ROA`, `DELTAROE`, `DELTAROA`；**一致预期**：`FEPTTM`, `CGBP`, `CGPEG`；
- **流动性**：`ILLIQ`(20日), `TURNOVER1M`(20日), `TURNOVER3M`(60日)；
- **波动**：`IVR`（$1-R^2_{FF3,20D}$）, `ATR1M`(20日), `ATR3M`(60日)；**分红**：`DIVIDENDRATE`（近12月股息率）。

预处理顺序：
1. **缺失值**：视情况补行业均值或 0；
2. **保序 MAD 去极值**：$MAD = \text{median}(|f - m_f|)$，保留 $[m_f - 3\cdot 1.483\cdot MAD,\; m_f + 3\cdot 1.483\cdot MAD]$ 不变，超界极值按排序**均匀压缩**至 $[3, 3.5]\cdot 1.483\cdot MAD$ 区间内（去极值且保序）；
3. **Z-Score 标准化**：$f' = (f - \text{mean}(f))/\text{std}(f)$；
4. **市值与行业中性化**：对 $f_i = \beta^{MV} MV_i + \sum_j \beta_j^{ind} X_{ij} + \varepsilon$ 取残差后**再次去极值、标准化**。

### 2.2 对称正交与“反向归零”（表 2–3）
- **Löwdin 对称正交**（Klein 2013 / Uchida 2014）：设截面标准化因子矩阵 $F_{N\times K}$（$\bar{f}_k=0, \|f_k\|=1$），记 $M = F^\top F = U D U^\top$，则正交旋转矩阵：
  $$S_{K\times K} = U_{K\times K} D_{K\times K}^{-1/2} U_{K\times K}^\top, \qquad \tilde{F}_{N\times K} = F_{N\times K} S_{K\times K}$$
  无序、参数无关、Frobenius 范数下修改最小（报告图 3–4 显示正交前后最低相关系数 **> 0.95**）。
- **滚动 12 期 ICIR 加权 + 反向归零**：若某因子过去 12 期滚动 IC 均值与先验经济逻辑方向相反，则当期**权重置零**（不反向配置）。报告统计 25 个因子平均每期有 **12.8%** 发生反向（图 7）。

| 复合因子方案（2009.12–2018.06） | 复合因子 IC 均值 | 年化 ICIR | IC 胜率 |
| :--- | :--- | :--- | :--- |
| 原始因子滚动 12 期 ICIR 加权 | 0.1238 | 6.1065 | 94.12% |
| 对称正交后滚动 12 期 ICIR 加权 | 0.1330 | 7.0424 | 96.08% |
| **对称正交 + 反向归零** | **0.1335** | **7.5281** | **96.08%** |

*(注：封面与总结处将 0.1335 四舍五入写为 `0.134`，96.08% 写为 `96.1%`。)*

### 2.3 线性风控优化模型与自适应跟踪误差控制
**线性优化形式（第 2 节）**：放弃依赖协方差矩阵估计的二次型跟踪误差约束（SOCP），改用线性个股权重偏离控制（LP，求解高效且传导直接）：
$$\max_{w}\; r^\top w \quad \text{s.t.}\quad s_l \le X(w - w_b) \le s_h,\;\; h_l \le H(w - w_b) \le h_h,\;\; w_l \le w - w_b \le w_h,\;\; b_l \le B_b w \le b_h,\;\; \mathbf{0} \le w \le l,\;\; \mathbf{1}^\top w = 1$$

**自适应跟踪误差控制算法（第 4.1 节，图 15–16）**：利用跟踪误差波动聚集效应：
1. 预先并行维护 $n$ 档备选个股权重最大偏离度约束 $\{w_1 < w_2 < \dots < w_n\}$（如中证 500/1000 取 `0.1%..0.5%` 共 5 档，沪深 300 取 `0.1%..2.0%` 共 20 档，间隔 `0.1%`）；
2. 在 $T$ 月末调仓时，计算过去 3 个月（$[T-2, T]$）各档位静态组合的实际年化跟踪误差 $TE_i$（单调递增于 $w_i$）；
3. 给定目标跟踪误差 $TE_{\text{target}}$（沪深 300 设 **3.0%**，中证 500/1000 设 **3.5%**），选取满足 $TE_k \le TE_{\text{target}}$ 的**最大**个股偏离度 $w_k$ 作为 $T$ 月末优化约束。

*示例（图 16，中证 500，$TE_{\text{target}}=3.5\%$）*：`20131231` 档位 `0.2%` TE=3.06%、`0.3%` TE=3.88% → 选 `0.2%`；`20150731` 档位 `0.1%` TE=3.76% → 紧缩至 `0.1%`；`20170630` 档位 `0.5%` TE=3.39% → 放宽至 `0.5%`。

### 2.4 静态 vs 自适应风控指数增强绩效对比（表 4–9）
- **回测口径**：2010-01 至 2018-06（中证 1000 自 2014-11 起，原文误印“中证 100 指数发布日期”）；全市场选股，剔除上市 < 6 个月、退市前 1 个月、ST/摘帽不足 3 个月、调仓日涨跌停/停牌（老持仓遇停牌/涨跌停维持不变）；月末调仓，双边费用 **0.3%**；行业与市值暴露严格中性于基准。

| 指数 | 模式（约束/目标 TE） | 年化超额 | 相对最大回撤 | 收益回撤比 | 信息比 | 跟踪误差 | 2015 年 TE | 月度胜率 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 沪深 300 | 静态（`±2%`） | 14.11% | -3.02% | 4.67 | 3.50 | 3.78% | 6.63% | 89.22% |
| 沪深 300 | **自适应（`TE=3.0%`）** | **12.25%** | **-2.28%** | **5.37** | **3.88** | **2.98%** | **3.18%** | 89.22% |
| 中证 500 | 静态（`±0.5%`） | 20.83% | -3.95% | 5.27 | 4.61 | 4.01% | 6.26% | 90.20% |
| 中证 500 | **自适应（`TE=3.5%`）** | **17.57%** | **-2.62%** | **6.71** | **4.77** | **3.31%** | **3.04%** | 90.20% |
| 中证 1000 | 静态（`±0.5%`） | 24.36% | -4.41% | 5.52 | 4.69 | 4.71% | 6.48% | 90.91% |
| 中证 1000 | **自适应（`TE=3.5%`）** | **19.75%** | **-2.71%** | **7.29** | **5.19** | **3.53%** | **3.90%** | 93.18% |

### 2.5 QuantsPlaybook 配套代码逐行审计（严重 Bug 清单）
`py/基于自适应风险控制的指数增强策略.ipynb` 与 `回测模块.py`（2010.01–2020.09，沪深 300 成分股内，缺一致预期与股息率共 20 因子）**不可直接信任其回测结果**，审计共检出 **7 处致命/重要 Bug**：

1. **【致命】Cell 31–35 `IR_weight` 严重未来函数 + 丢失方向 + 未做反向归零**：`calc_rank_IC` 用 `t` 期因子与 `t -> t+1` 收益 `NEXT_RET` 计算 `IC_t`，但 `IR_weight` 对 `abs_IC.rolling(12)` **未执行 `.shift(1)`**，直接在 `t` 期使用当期未来 IC 加权；且取 **`abs_IC` 抹掉了因子正负方向**，也未实现“反向归零”。
2. **【致命】Cell 49 `get_optimization_weight` 全部 129 期优化失败**：约束 `cons_1 = lambda w: f @ (index_weight - w)` 错误设为 `NonlinearConstraint(..., 0.95, 1.05)`（基准权重处该值为 `0`，不在 `[0.95, 1.05]` 内！）；同时 `cons_2 = w - index_weight` 下界错误设为 `0.`（禁止低配，叠加 `sum(w)=1` 数学上唯一可行解只能是 `w == index_weight`！），上界 bounds 误写 `(0, 1.5)`。stdout 打印了**全部 129 个调仓日**均优化失败，退回初始值 `index_weight`（故回测 `turnover_rate = 0.00079`、`avg_position_days = 1105.5` 天，纯粹持有被动指数却还标错标题“分层抽样指数增强策略”）。
3. **【严重】核心模块缺失**：Notebook **完全未实现**报告核心的“滚动 3M 实现 TE 自适应个股偏离控制”逻辑！仅跑了分层抽样（年化 10.04% vs 基准 2.83%，IR 1.26，超额最大回撤 6.62%，含未来函数污染）和上述报错的静态 SLSQP。
4. **【严重】Cell 4 `SUE0` / `SUR0` 与 `ILLIQ` 公式错误**：`Q = df.iloc[:, 4] + C + epsilon` 多加了一个标准差 `+ epsilon` 到预期值上，且 `fillna(0)` 污染均值与标准差；`ILLIQ` 使用 `close.pct_change().shift(1)` 除以未滞后的 `money`，收益与成交额错位 1 个交易日！
5. **【中等】Cell 14 / 19 预处理口径偏离**：`extreme_process_MAD` 用硬截断 `clip` 而非保序压缩；`neutralization` 未去掉一个行业哑变量、未对 `log(market_cap*1e8)` 去极值标准化、未在残差后重做去极值。
6. **【中等】`回测模块.py` 执行时点偏差**：`run_monthly(Trade, -1, time='open')` 在月末**开盘**买入依赖月末**收盘**算出的因子得分（轻微日内前视）。
7. **【轻微】Cell 0 公式错误**：Notebook Markdown 中 `TE` 公式漏写了平方根符号。

*(原报告亦存在“实盘参考偏差”提示：静态 20% 以上超高超额依赖 2010–2018 年全市场选股、无换手惩罚、无成分股权重下限与 2017 前小市值/反转红利；实盘需叠加换手率约束与更保守费用假设。)*

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)
- **适用性**：`native`（经典工程模板）。
- **最高价值模块**：
  1. **Löwdin 对称正交 + 反向归零**可直接作为 `Ashare_LFT` 截面因子合成底座（*务必修正 QuantsPlaybook 中的 `.shift(1)` 未来函数与符号问题，并使用 `scipy.linalg.eigh` 替代 `np.linalg.eig` 以保证特征值实数对称稳定性！*）；
  2. **无协方差自适应个股偏离控制**极其适合不想依赖不稳定 Barra 协方差矩阵的中小规模指数增强产品，工程上用 **LP (`scipy.optimize.linprog` / `HiGHS` 或 `cvxpy`)** 求解远快于 `SLSQP`。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)
- **可直接用于分钟/日频 CTA**：不适用选股，但 **Löwdin 对称正交 + 反向归零** 可直接 (`adapt_needed`) 用于多因子截面商品 CTA（如将动量、展期 Carry、基差、库存、仓单、波动率等高共线因子对称正交后再做滚动 ICIR 合成，防止展期与库存双重押注同一风格）。
- **自适应风险控制迁移**：将“个股权重偏离基准档位 $\{w_k\}$”替换为“**单品种风险预算/仓位上限档位 $\{c_k\}$**”，基于滚动实现组合波动率或跟踪误差动态切换上限档位，比依赖短期协方差估计更稳健。
- **股指期货 / 国债期货**：`adapt_needed`（国债可映射到久期偏离上限档位自适应；股指可作为现货指增组合的 Beta 对冲端）。
- **500ms 快照近似 L3 / 逐笔阻塞**：不适用。

### 3.3 高频做市/执行 (`hft_maker`)
- **适用性**：`not_applicable`（月频组合优化）。仅 **自适应风控反馈环思想**（根据滚动实现追踪误差/库存波动在离散档位间自动紧缩或放宽单标的偏离上限，而不依赖瞬时协方差逆矩阵）可类比用于多合约做市的 `max_pos_limit` 动态调节器。

### 3.4 可直接落地的候选因子/信号表达式清单
1. `F_lowdin = F @ (U @ diag(eigvals**(-0.5)) @ U.T)`（其中 `eigvals, U = eigh(F.T @ F)`，确保实数与最小特征值截断保护）
2. `w_icir_revzero(k, t) = max(0, sign_prior_k * ICIR_12m(k, t-1)) / sum_j(...)`（**严格滞后 1 期**；先验反向则权重置零）
3. `w_dev_adaptive(T) = max { w_k in Grid : realized_TE_3m(portfolio(w_k), [T-2, T]) <= TE_target }`
4. `LinearIdxEnh_LP`: `max r.T @ w`, s.t. `|X(w-wb)| <= s`, `|H(w-wb)| <= h`, `|w-wb| <= w_dev_adaptive(T)`, `0 <= w <= l`, `sum(w) == 1`
