---
schema_version: '2.0'
doc_id: gh_qp_zszq_de_opt
title: 次优理论下的组合配置与策略构建——差分进化算法下的 MD/CVaR 优化与偏债 FOF 实证
source_type: broker_pdf
institution: 浙商证券
institution_type: sellside_broker
source_channel: github_quantsplaybook
series: 人工智能系列（二）/ FOF组合系列（一）
authors:
- 包赞
report_date: '2019-10-18'
year: '2019'
publish_date: '2019-10-18'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- etf_lof
- fund_public_private
applicable_assets:
- etf_lof
- fund_public_private
- equity
- multi_asset
- futures_commodity
- futures_index
migration_matrix:
  cn_equity: direct
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: native
  convertible_bond: direct
  options: adapt_needed
research_domain: portfolio_risk
strategy_tracks:
- allweather_risk_parity
- fof_fund_selection
- fixed_income_plus
economic_l1:
- volatility_higher_moments
- ml_composite_meta
economic_l2:
- realized_vol_idiosyncratic
- multi_factor_combiner
input_freq: daily
holding_horizon: long_term
data_tiers:
- price_daily_ohlcv
- etf_iopv_pcf_fund_nav
reproducibility: ready_formula
methodology:
- convex_portfolio_opt
- time_series_signal
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook/tree/master/D-%E7%BB%84%E5%90%88%E4%BC%98%E5%8C%96/DE%E7%AE%97%E6%B3%95%E4%B8%8B%E7%9A%84%E7%BB%84%E5%90%88%E4%BC%98%E5%8C%96
digest_rel_path: digests/2019/浙商证券/2019-10-18_gh_qp_zszq_de_opt_de_md_cvar.md
abstract: 浙商证券基于金融「次优理论」（样本内次优解在样本外往往优于精确最优解）引入差分进化算法（DE），避开协方差矩阵估计与非凸不可导求解难题，直接求解最大回撤（MD）最小化与预期损失（CVaR）最小化组合权重，并在 ETF 基金池、货币增强组合及三档风险偏债 FOF 上完成实证。2014–2019 季度调仓下，基金池一 CVaR 组合年化 15.19%、IR 0.75（基准沪深 300 年化 9.64%），基金池二 MD 组合年化 16.25%、IR 0.78；2015–2019 半年度调仓下，低/中/高风险偏债 FOF 分别实现年化 3.29%/6.71%/9.41% 与最大回撤 0.16%/4.86%/14.63%。
---

# 次优理论下的组合配置与策略构建——差分进化算法下的 MD/CVaR 优化与偏债 FOF 实证

## 1. 元数据与来源说明

- **主报告**：《人工智能系列（二）：人工智能再出发，次优理论下的组合配置与策略构建》（`2019-10-18`，22 页）
- **关联配套报告**：《FOF 组合系列（一）：回撤最小目标下的偏债 FOF 组合构建——以一家公募产品为例》（`2019-11-01`，9 页；以广发基金产品为例）
- **机构与类型**：浙商证券（`sellside_broker`）
- **作者**：包赞（S1230518090006）
- **源代码仓与路径**：[QuantsPlaybook](https://github.com/hugo2046/QuantsPlaybook) → `D-组合优化/DE算法下的组合优化/`
- **核验依据**：两份 bundled PDF（含表 3/5/7 与低中高风险 FOF 表 3/6/9）、`py/DE_algorithm.py`（源自 `scikit-opt`）、`py/差分进化算法.ipynb`（47 cells，含 HTML 实跑绩效表）。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 金融次优理论与差分进化算法（DE）

传统均值-方差优化（MVO）高度依赖协方差矩阵估计，且实际业务目标（最大回撤、带基数/换手约束的尾部损失）常呈非凸、不连续、不可导。作者借用经济学概念提出「金融次优理论」：样本内精确最优解易过拟合历史噪声，而启发式随机搜索得到的**次优解在样本外往往更具稳健性**。

`py/DE_algorithm.py` 实现标准 `DE/rand/1/bin` 算法（Storn & Price, 1995），通过实数编码种群迭代寻优：

1. **变异（Mutation）**：对每个个体随机抽取互异索引 $r_1, r_2, r_3$，按缩放因子 $F$（Notebook 默认 `F=0.5`）生成变异向量并重采样边界越界分量：
   $$V_i = X_{r_1} + F\cdot(X_{r_2} - X_{r_3})$$
2. **交叉（Crossover）**：以交叉/变异概率 $p_{\text{mut}}$（Notebook 设 `prob_mut=1.0`）构造试验向量：
   $$U_{i,j} = \begin{cases} V_{i,j}, & u_{i,j} < p_{\text{mut}} \\ X_{i,j}, & \text{otherwise} \end{cases}$$
3. **贪婪选择（Selection）**：含等式/不等式罚项 $10^5\bigl(\sum |c_{\text{eq}}(x)| + \sum \max(0, c_{\text{ueq}}(x))\bigr)$ 后执行一对一竞争：
   $$X_i^{(g+1)} = \arg\min_{x \in \{X_i^{(g)}, U_i^{(g)}\}} \tilde{f}(x)$$

*工程审计注记*：`DE_algorithm.py` 中 `@staticmethod def _check_r(random_idx)` 的 `while` 分支内误引用了 `self.size_pop`（若极端情况触发所有索引完全相等将抛 `NameError`）；实盘建议直接调用标准 `scipy.optimize.differential_evolution` 或修正为 `len(random_idx)` 并按 `all` 逐行重采样。

### 2.2 两大目标函数与优化参数

在单纯形约束 $\sum_{i=1}^{n} w_i = 1, \; 0 \le w_i \le 1$ 下：

1. **最大回撤（MD）最小化**：
   $$\min_w \; \mathrm{MDD}\!\left(\sum_{i=1}^n w_i r_i\right), \qquad \text{代码实现：}-\text{ep.max\_drawdown}(R w)$$
2. **预期损失（CVaR）最小化**：
   - 研报参数化正态 CVaR 表达式：$\mathrm{CVaR}_\alpha(w) = -w^\top\mu + \sqrt{w^\top\Sigma w}\,\frac{\phi(Z_\alpha)}{\alpha}$
   - Notebook 代码实现（`calcCVaR`, `alpha=0.05`）：
     $$\mathrm{CVaR} = \alpha^{-1}\phi\!\bigl(\Phi^{-1}(\alpha)\bigr)\cdot \sigma_p\sqrt{N/252} - \bar{r}_p$$
     *口径注记*：代码中将日波动率 $\sigma_p$ 乘以 $\sqrt{N/252}$ 而 $\bar{r}_p$ 保持日均收益未年化缩放；复现生产使用建议统一至日频或年化量纲，或直接采用非参数历史模拟 $\mathrm{ES}_\alpha$。
3. **滚动配置参数**：
   - `2019-10-18` ETF 组合：回看窗口 `125` 个交易日（代码 `count=126`，向后移 2 日避免前视）、季度调仓（`size_pop=150, max_iter=200, F=0.5, prob_mut=1`）。
   - `2019-10-18` 货币基金增强：年度调仓、回看 `250` 个交易日。
   - `2019-11-01` 偏债 FOF（三档风险）：半年度调仓、回看 `125` 个交易日。

### 2.3 已核验实证结果

**表 A：2014–2019 ETF 组合表现（研报 `2019-10-18` 表 3 & 表 5，季度调仓，回看 125 日）**

| 标的池 / 策略 | 累计收益 | 年化收益 | 年化夏普 | 最大回撤 | 超额收益 | 信息比率 | 月度胜率 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 沪深 300 基准 | 67.14% | 9.64% | 0.40 | 46.70% | — | — | — |
| 基金池一（7 只宽基 ETF）MD_pool1 | 100.26% | 13.25% | 0.51 | 46.01% | 3.61% | 0.46 | 53.52% |
| 基金池一 CVaR_pool1 | 120.09% | 15.19% | 0.61 | 47.86% | 5.54% | 0.75 | 54.93% |
| 基金池二（15 只宽基/行业 ETF）MD_pool2 | 131.67% | 16.25% | 0.67 | 46.21% | 6.61% | 0.78 | 61.97% |
| 基金池二 CVaR_pool2 | 118.22% | 15.01% | 0.64 | 46.10% | 5.37% | 0.56 | 61.97% |

**表 B：2015–2019 货币增强与三档偏债 FOF 实证（`2019-10-18` 表 7 & `2019-11-01` 表 3/6/9）**

| 组合 | 调仓频率 / 窗口 | 累计收益 | 年化收益 | 最大回撤 | 备注 |
| --- | --- | ---: | ---: | ---: | --- |
| 货币基金收益增强（货基+短债+一级债基） | 年度 / 250 日 | 27.47% | 4.44% | 2.22% | 2018 回撤 0.27%、2019 截至 0930 回撤 0.49% |
| 低风险偏债 FOF（货基+一级债基） | 半年度 / 125 日 | 19.99% | 3.29% | 0.16% | 2018 回撤 0.00%、2019 截至 1029 回撤 0.03% |
| 中风险偏债 FOF（一级+二级债基） | 半年度 / 125 日 | 35.40% | 6.71% | 4.86% | 2018 回撤 0.53%、2019 截至 1029 回撤 1.47% |
| 高风险偏债 FOF（债基+灵活配置+平衡混合） | 半年度 / 125 日 | 52.12% | 9.41% | 14.63% | 2018 回撤 1.03%、2019 截至 1029 回撤 1.48% |

**表 C：QuantsPlaybook Notebook 复现回测（2014–2019 季度调仓，`差分进化算法.ipynb` Cell 29/34/40/44）**

| 实验 | 策略年化 / 波动 / 夏普 / 回撤 | 等权年化 / 波动 / 夏普 / 回撤 | 沪深 300 基准年化 / 波动 / 夏普 / 回撤 |
| --- | --- | --- | --- |
| MD ETF Pool 1（Cell 29） | 12.57% / 25.81% / 58.89% / -48.25% | 12.33% / 26.57% / 57.14% / -49.96% | 12.22% / 23.90% / 60.30% / -46.70% |
| MD ETF Pool 2（Cell 34） | 17.01% / 34.83% / 62.69% / -60.17% | 16.06% / 25.42% / 71.41% / -44.79% | 12.22% / 23.90% / 60.30% / -46.70% |
| CVaR ETF Pool 1（Cell 40） | 15.87% / 25.00% / 71.49% / -48.20% | 12.33% / 26.57% / 57.14% / -49.96% | 12.22% / 23.90% / 60.30% / -46.70% |
| CVaR ETF Pool 2（Cell 44） | 11.60% / 33.01% / 49.92% / -58.03% | 16.06% / 25.42% / 71.41% / -44.79% | 12.22% / 23.90% / 60.30% / -46.70% |

> *关键发现*：Notebook 在 15 维基金池二上的 CVaR 实验未跑赢等权（Cell 45 诊断图证实 `max_iter=200` 在高维下仍未收敛），提示 DE 算子在维度 $>10$ 时需同步提高种群规模或改用凸规划（CVaR 实际可通过 Rockafellar-Uryasev 线性规划精确求解）。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：
  - 核心价值在于为「固收+/FOF/大类资产配置」提供非凸目标（最大回撤、Calmar、换手惩罚、基数约束）的通用权重求解器，尤其适用于底层基金数 $\le 10$、调仓低频（半年/季度）的产品。注意基金池一（7 只纯权益 ETF）在 2015 股灾中仍承受 -46%~-48% 回撤，纯风险控制须引入低相关性债券/黄金/货基资产。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：作为**多策略/多品种子组合权重分配器**直接迁移至 CTA 组合层（如对 5–12 个低相关趋势/套利子策略或股指+国债+商品大类袖套做最小回撤 / 最小 CVaR 配置），仅需子策略日收益矩阵。
  - **可用 500ms 五档快照近似替代 L3**：不适用。
  - **依赖逐笔委托无法直接复现**：无。
- **高频做市/执行 (`hft_maker`)**：
  - 在线计算耗时过高（单次迭代约数秒至数十秒），**不适用于日内或毫秒级实时优化**；但可离线用于日频/周频参数寻优（如非平滑盈亏目标下的止损阈值、库存惩罚系数 $\gamma$ 与挂单偏移超参搜索），并借助「次优理论」选取平坦高原区域参数而非孤立极值。
- **可直接落地的候选因子/信号表达式清单**：
  1. `w_DE_MD = argmin_{w>=0, sum(w)=1} MDD(R[t-125:t] @ w)`（DE 启发式求解）
  2. `w_DE_CVaR = argmin_{w>=0, sum(w)=1} (phi(Phi^-1(alpha))/alpha * std(R@w) - mean(R@w))`（建议生产统一量纲或改用历史模拟 ES）
  3. `DE_Subopt_FOF_Weight = DE_MD(bond_fund_pool, lookback=125, rebal='6M', risk_tier='low|mid|high')`
