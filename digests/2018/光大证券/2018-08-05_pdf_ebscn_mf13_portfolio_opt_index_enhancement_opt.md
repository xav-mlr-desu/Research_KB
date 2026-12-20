---
schema_version: '2.0'
doc_id: pdf_ebscn_mf13_portfolio_opt
title: 组合优化算法探析及指数增强实证——多因子系列报告之十三
source_type: broker_pdf
institution: 光大证券
institution_type: sellside_broker
source_channel: Quant-Report
series: 多因子系列报告之十三
authors:
- 刘均伟
- 周萧潇
report_date: '2018-08-05'
year: '2018'
publish_date: '2018-08-05'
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
- futures_commodity
- convertible_bond
migration_matrix:
  cn_equity: native
  futures_commodity: adapt_needed
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: unassessed
research_domain: portfolio_risk
strategy_tracks:
- index_enhancement
- cs_multifactor
economic_l1:
- ml_composite_meta
- macro_cross_asset
economic_l2:
- multi_factor_combiner
- style_risk_beta
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- fundamental_pit
- analyst_consensus
reproducibility: ready_formula
methodology:
- convex_portfolio_opt
- statistical_econometric
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/QuantNi/Quant-Report
digest_rel_path: digests/2018/光大证券/2018-08-05_pdf_ebscn_mf13_portfolio_opt_index_enhancement_opt.md
abstract: 系统比较等权、市值加权、行业分层抽样与均值方差优化（MVO）及其衍生模型（目标风险、风险平价、跟踪误差约束、Augmented Black-Litterman）在光大 Alpha 多因子体系（14 因子滚动 24 期 IC_IR 最优赋权 + Barra CNE5 风险模型）下的表现（2008.01–2018.07）。全市场实证表明等权年化收益最高（39.5%、IR 3.8）但受小市值暴露影响回撤较大（-52.9% / 相对 -16.2%）；MVO 市值暴露约束信息比最高（3.7，相对回撤 -10.2%），风险平价基础约束绝对最大回撤最小（-45.8%）。在中证 500 成分股内（单边千三、月频调仓），Alpha1.0 跟踪误差约束增强组合年化超额 14.2%、IR 2.5、最大相对回撤 -5.6%；融合 SVM 因子择时观点的 Alpha2.0 ABL 模型（2009.01–2018.07）将年化超额提升至 17.5%、IR 升至 3.0，2017 年仍获 4.4% 正超额。
---

# 组合优化算法探析及指数增强实证——多因子系列报告之十三

## 1. 元数据与来源说明

- **报告标题**：组合优化算法探析及指数增强实证——多因子系列报告之十三
- **作者**：刘均伟（S0930517040001）、周萧潇（S0930518010005）
- **发布机构**：光大证券研究所（金融工程深度）
- **发布日期**：`2018-08-05`
- **原始来源与核验路径**：
  - 仓库来源：`https://github.com/QuantNi/Quant-Report`
  - 本地 PDF：`/home/xav/project/Research_KB/raw_sources/github/track_b/Quant-Report/20180805-光大证券-多因子系列报告之十三：组合优化算法探析及指数增强实证.pdf`（共 22 页）
  - 核验方式：`pdftotext -layout` 全文提取 + 关键公式/实证表格页图像核验（p.14–20，表 3–7 及附录 ABL 推导）
- **相关前置报告**：光大《多因子系列报告之一/二/三/十》《大类资产配置模型初探——资产配置系列报告之一》《溯本求源：基于风险模型精选优质基金》

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 组合优化目标函数与风险模型

1. **经典均值方差优化（MVO，p.6）**：
   $$\max_{w}\; F(w) = w^T \mu - \frac{\lambda}{2} w^T \Sigma w$$
   其中 $\lambda$ 为风险厌恶系数，$w$ 为标的权重向量，$\mu$ 为预期收益向量，$\Sigma$ 为收益率协方差矩阵。针对 $n > t$ 时样本协方差奇异问题，报告讨论 Ledoit-Wolf（2003）压缩估计及更主流的 **Barra CNE5** 基本面因子风险模型。

2. **Barra CNE5 因子风险分解（p.7）**：
   $$r_i = \sum_{k=1}^{K} x_{ik} f_k + \varepsilon_i, \qquad R_p = \sum_{i=1}^{n} w_i \left(\sum_{k=1}^{K} x_{ik} f_k + u_i\right)$$
   在公共因子收益与特质收益正交、跨股票特质收益不相关的假设下，组合风险为：
   $$\sigma_p = \sqrt{w^T (X \Sigma X^T + \Delta) w}$$
   其中 $\Sigma$ 为 $K \times K$ 因子收益协方差矩阵，$\Delta$ 为 $n \times n$ 特质收益对角协方差矩阵。

3. **目标风险模型（Target Risk，p.7）**：
   $$\max_{w}\; w^T \mu \quad \text{s.t.}\quad w' \Sigma w \le \text{Target\_Risk}$$
   注：原文说明实际实现年化波动率往往略高于设定的 `Target_Risk`。

4. **风险平价模型（Risk Parity，p.8）**：使组合内各持仓标的的风险贡献度一致，旨在降低尾部风险爆发时的冲击。

5. **跟踪误差约束模型（TE Model，p.10 & p.16）**：去掉目标函数中二次风险项以避免与跟踪误差约束重复，构建光大 Alpha1.0 中证 500 增强优化问题：
   $$\max_{w}\; F(w) = w^T \mu_{\text{active}}$$
   $$\text{s.t.}\quad \sqrt{(w - w_{\text{bench}})' \Sigma (w - w_{\text{bench}})} \le \text{target\_TE}$$
   $$|M(w - w_{\text{bench}})| \le \text{Mcap\_exp}, \quad |H(w - w_{\text{bench}})| \le \text{Ind\_exp}$$
   $$0 < w \le \text{Max\_weight}, \quad \mathbf{1}^T w = 1$$
   其中 $\mu_{\text{active}}$ 为相对基准的超额收益向量，$M$ 为市值因子暴露矩阵，$H$ 为中信一级行业哑变量矩阵。注：原文 p.16 下界写为 `0 < w <= Max_weight`（实际实证中选股 150 只，未入选股票权重为 0）。

6. **Augmented Black-Litterman（ABL）模型（Wing Cheung 2009，附录 p.19–20）**：
   - 步骤 1：对 $N$ 个资产与 $L$ 个因子建立线性模型 $r = \alpha + B \cdot r_L + \xi$（$B \in \mathbb{R}^{N \times L}$），得资产协方差 $\Sigma_r = B \Sigma_L B^T + \Sigma_\xi$。
   - 步骤 2：将变量扩充至 $N+L$ 维，构造联合协方差矩阵与市场隐含均衡收益：
     $$\Sigma = \begin{pmatrix} \Sigma_r & B\Sigma_L \\ \Sigma_L B^T & \Sigma_L \end{pmatrix}, \qquad \Pi = \begin{pmatrix} \Pi_r \\ \Pi_L \end{pmatrix} = \lambda \begin{pmatrix} \Sigma_r \\ \Sigma_L B^T \end{pmatrix} \omega_m$$
   - 步骤 3：设对资产有 $p_1$ 个观点、对因子有 $p_2$ 个观点，观点选择矩阵 $P$、收益向量 $Q$ 与观点协方差矩阵 $\Omega$ 分别为分块对角/列向量：
     $$P = \begin{pmatrix} P_{p_1 \times N} & 0 \\ 0 & P_{p_2 \times L} \end{pmatrix}, \quad Q = \begin{pmatrix} Q_{p_1 \times 1} \\ Q_{p_2 \times 1} \end{pmatrix}, \quad \Omega = \begin{pmatrix} \Omega_{p_1 \times p_1} & 0 \\ 0 & \Omega_{p_2 \times p_2} \end{pmatrix}$$
   - 步骤 4：求后验预期收益并截取前 $N$ 维代入 MVO/TE 优化器：
     $$E(R) = \big((\tau \Sigma)^{-1} + P^T \Omega^{-1} P\big)^{-1} \big((\tau \Sigma)^{-1} \Pi + P^T \Omega^{-1} Q\big)$$
   - 在 Alpha2.0 中，报告将光大《多因子系列报告之十》的 **SVM 分类因子择时模型** 输出的因子收益方向预测直接作为因子观点向量 $Q_{p_2}$ 输入 ABL（BL 信心值 `Conf_level = 0.5`）。

### 2.2 底层 Alpha 因子池与回测设定

- **测试因子池（表 1，p.11–12，共 14 个常用因子）**：`BP_LR`、`EP_TTM`、`Ln_MC`、`Momentum_1M`、`Momentum_24M`、`STD_1M`、`TURNOVER_1M`、`VSTD_3M`、`DP_TTM`、`EEP`、`EEChange_3M`、`TAG_TTM`、`ROE_TTM`、`Debt_Asset`；截面**对称正交**处理，滚动 **24 期**最优化 `IC_IR` 赋权。
- **行业分类与基准**：中信一级行业及其在中证 500 指数内的权重分布。
- **增强组合约束参数（表 4 / 表 6，p.16 & p.18）**：组合个股数 `N = 150`、`Max_weight = 3%`、`Ind_exp = 1%`、`Mcap_exp = 0.5%`、`TE = 5%`；Alpha2.0 额外设置 `Conf_level = 0.5`。交易成本：单边 **0.3%**，调仓频率：**月频**。

### 2.3 核验实证结果

**表 2：全市场基础组合构建方法对比（相对中证 500，2008-01-01 至 2018-07-31，p.12）**

| 指标 | 等权 | 市值加权 | 行业中性（分层抽样） | MVO 基础约束 |
|---|---:|---:|---:|---:|
| 月度胜率 | 79% | 73% | 76% | 76% |
| 年化收益 | 39.5% | 26.7% | 31.1% | 32.9% |
| 年化波动 | 30.1% | 28.5% | 28.7% | 29.8% |
| 年化超额收益 | 27.0% | 16.5% | 19.6% | 20.9% |
| 相对收益波动 | 7.0% | 8.9% | 6.8% | 5.9% |
| 信息比 | 3.8 | 1.9 | 2.9 | 3.5 |
| 最大回撤 | -52.9% | -49.0% | -51.2% | -48.9% |
| 最大相对回撤 | -16.2% | -15.4% | -15.8% | -12.4% |
| 夏普比 | 1.31 | 0.94 | 1.08 | 1.10 |

**表 3：不同约束下 MVO 及衍生模型对比（全市场选股，2008-01-01 至 2018-07-31，p.14）**

| 指标 | MVO 基础约束 | MVO 行业中性 | MVO 市值暴露 | MVO 换手率 | RP 基础约束 | TE 基础约束 |
|---|---:|---:|---:|---:|---:|---:|
| 月度胜率 | 76% | 72% | 77% | 74% | 72% | 77% |
| 年化收益 | 32.9% | 29.8% | 30.4% | 27.7% | 23.6% | 29.9% |
| 年化波动 | 29.8% | 28.9% | 27.0% | 29.7% | 24.1% | 30.4% |
| 年化超额收益 | 20.9% | 16.9% | 17.6% | 14.2% | 10.3% | 16.8% |
| 相对收益波动 | 5.9% | 5.7% | 4.8% | 6.1% | 5.2% | 5.8% |
| 信息比 | 3.5 | 3.0 | **3.7** | 2.3 | 2.0 | 2.9 |
| 最大回撤 | -48.9% | -50.1% | -46.7% | -48.3% | **-45.8%** | -50.4% |
| 最大相对回撤 | -12.4% | -12.3% | **-10.2%** | -13.4% | -10.3% | -11.4% |
| 夏普比 | 1.10 | 1.03 | **1.13** | 0.93 | 0.98 | 0.92 |

注：表 3 单项约束设定为：行业偏离度 $\le 1\%$、市值因子得分偏离度 $\le 1\%$、每期单边换手率 $\le 15\%$、目标年化跟踪误差 $5\%$。

**表 5 & 表 7：中证 500 成分股内增强组合汇总（单边 0.3%、月频调仓，p.16–18）**

| 组合 | 回测区间 | 月度胜率 | 年化收益 | 年化波动 | 年化超额 | 相对波动 | 信息比 | 最大回撤 | 最大相对回撤 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Alpha1.0（TE MVO） | 2008.01–2018.07 | 82% | 26.2% | 30.1% | 14.2% | 5.7% | 2.5 | -56.2% | -5.6% |
| Alpha1.0（2017 / 2018 截至 7 月） | 2017 / 2018 | 75% / 66% | -0.5% / -26.9% | 14.9% / 23.0% | 0.5% / 10.1% | 4.5% / 3.8% | 0.1 / 2.7 | -16.6% / -18.6% | -3.7% / -1.9% |
| Alpha2.0（ABL + SVM 择时） | 2009.01–2018.07 | 81% | 29.3% | 29.4% | 17.5% | 5.9% | **3.0** | -51.5% | -3.9%\* |
| Alpha2.0（2017 / 2018 截至 7 月） | 2017 / 2018 | 75% / 50% | 3.3% / -23.6% | 15.0% / 23.0% | 4.4% / 12.9% | 4.7% / 4.6% | 0.9 / 2.8 | -16.6% / -17.8% | -4.1% / -2.7% |

\*注：原文 p.1、p.18 正文及 p.19 结论均写作 Alpha2.0“最大相对回撤为 4.1%”（对应表 7 中 2017 年最大相对回撤 `-4.1%`），而表 7 `Summary` 行印刷值为 `-3.9%`；此处据实并列说明。

---

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：`native`。本报告给出的 TE 约束 MVO 与 ABL 扩展架构是 A 股 300/500/1000 指增实盘的标准底盘；核心工程要点包括：（1）严格控制市值暴露（如 `0.5%` 或 `0.2σ`）可显著提升信息比与跨风格稳健性；（2）因子端换用更强短周期/高频量价与基本面因子后，可将单边换手率惩罚项写入目标函数替代硬约束 `<= 15%`（避免强信号期因硬约束损失超额）；（3）ABL 的观点信心矩阵 $\Omega$ 存在误差累积与黑箱性，实盘建议结合因子归因监控后验权重偏移。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - **可直接用于分钟/日频 CTA**：ABL 模型与目标风险/风险平价优化框架可直接用于跨品种期货组合权重配置（以 `B` 为 carry/动量/波动等风格暴露，以因子择时观点输入 $Q_{p_2}$），以及 ETF/股指期货宽基风格增强组合。
  - **可用 500ms 五档快照近似替代 L3**：不适用（本报告为月频组合优化，不依赖盘口逐笔数据）。
  - **依赖逐笔委托无法直接复现**：无。
  - **改造要点**：期货多空双向交易且具备杠杆特性，应将 `0 <= w <= Max_weight` 与 `sum(w)=1` 替换为总名义杠杆/保证金占用上限约束及品种流动性容量上限；国债期货不同期限合约相关性极高，直接做样本协方差 MVO 易出现极端多空对冲权重，必须采用 Shrinkage 或久期/曲线斜率/曲率主成分因子风险模型。
- **高频做市/执行（`hft_maker`）**：不直接用于微秒级报价生成，但可将 MVO/风险平价的二次风险惩罚思想映射至多品种库存风险控制（$\max\; w^T \alpha - \frac{\lambda}{2} w^T \Sigma w - c^T |w - w_0|$），其中状态变量 $w_0$ 为当前实时库存、$\Sigma$ 为盘口短期协方差矩阵、$c$ 为滑点/冲击成本向量；通过调整 $\lambda$ 与换手惩罚平衡库存偏离与撤挂单摩擦。
- **可直接落地的候选因子/信号表达式清单**：
  1. `MVO_UTILITY`: $\max_w\; w^T \mu - \frac{\lambda}{2} w^T (X \Sigma_f X^T + \Delta) w$（需二次规划求解器如 `cvxpy`/`OSQP`）
  2. `TE_MVO_ENH`: $\max_w\; w^T \mu_{\text{active}}$ s.t. $\|(w-w_b)\|_{\Sigma} \le TE,\; |M(w-w_b)| \le \epsilon_m,\; |H(w-w_b)| \le \epsilon_h$
  3. `ABL_POSTERIOR`: $E(R) = ((\tau \Sigma)^{-1} + P^T \Omega^{-1} P)^{-1}((\tau \Sigma)^{-1} \Pi + P^T \Omega^{-1} Q)$
  4. `TARGET_RISK_MVO`: $\max_w\; w^T \mu$ s.t. $w^T \Sigma w \le \sigma_{\text{target}}^2$
