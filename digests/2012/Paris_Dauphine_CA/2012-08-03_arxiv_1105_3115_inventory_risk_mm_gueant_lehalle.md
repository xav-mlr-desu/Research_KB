---
schema_version: '2.0'
doc_id: arxiv_1105_3115
title: 'Dealing with the Inventory Risk: A solution to the market making problem'
source_type: academic_paper
institution: Paris_Dauphine_CA
institution_type: academic
source_channel: arXiv
series: q-fin.TR
authors:
- Olivier Guéant
- Charles-Albert Lehalle
- Joaquin Fernandez-Tapia
report_date: '2012-08-03'
year: '2012'
publish_date: '2012-08-03'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
applicable_assets:
- equity
- futures_commodity
- futures_index
- futures_treasury
- etf_lof
- options_equity
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: direct
research_domain: microstructure_execution
strategy_tracks:
- hft_market_making_lob
- optimal_execution_tca
economic_l1:
- liquidity_microstructure
- momentum_trend
economic_l2:
- spread_impact_exec
- ts_momentum
input_freq: tick_l3
holding_horizon: ultra_hft_sec
data_tiers:
- l2_orderbook_snapshot
- l3_tick_order_trade
reproducibility: ready_formula
methodology:
- closed_form_formula
- pricing_arbitrage
kb_status: tier1_verified
external_report_ids:
- arXiv:1105.3115v5
source_url: https://arxiv.org/abs/1105.3115
digest_rel_path: digests/2012/Paris_Dauphine_CA/2012-08-03_arxiv_1105_3115_inventory_risk_mm_gueant_lehalle.md
abstract: 扩展 Avellaneda-Stoikov (2008) 做市随机控制模型并引入严格库存上下限 q∈{-Q,…,Q}（GLFT 模型）。通过指数型变量代换将非线性 HJB 偏微分方程组精确降维为 (2Q+1) 维线性常微分方程组 v(t)=exp(-M(T-t))1，首次给出验证定理与最优双边报价解析式；进而通过最小特征向量谱分析与 L^2(R) 高斯近似，导出几乎独立于剩余时间 T-t 的渐近闭式报价与价差公式，并推广至含价格漂移 μ 与逆向选择/市场冲击 ξ 的情形。France Telecom 单日回测图示策略收益平滑显著优于朴素最优档挂单。
---

# Dealing with the Inventory Risk: A solution to the market making problem

## 1. 元数据与来源说明

| 字段 | 内容 |
| :--- | :--- |
| **原文标题** | Dealing with the Inventory Risk: A solution to the market making problem |
| **作者** | Olivier Guéant, Charles-Albert Lehalle, Joaquin Fernandez-Tapia |
| **机构** | Université Paris-Diderot / Crédit Agricole Cheuvreux / UPMC（`Paris_Dauphine_CA`） |
| **版本与日期** | `arXiv:1105.3115v5 [q-fin.TR]`，2012-08-03（封面稿件日期 July 2012） |
| **原文链接** | [https://arxiv.org/abs/1105.3115](https://arxiv.org/abs/1105.3115) |
| **本地归档** | [1105.3115_Inventory_Risk_MM_Gueant_Lehalle_2011.pdf](file:///home/xav/project/Research_KB/raw_sources/github/arxiv_pdfs/1105.3115_Inventory_Risk_MM_Gueant_Lehalle_2011.pdf)（36 页） |
| **核验方式** | `pdftotext -layout` 全文提取 + 第 7、11、13、15、22 页核心方程与回测图视觉核验（`page_image`） |

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 模型设定与库存硬约束（Section 2）
- **参考价格与现金/库存动态**：参考价格（中间价/公平价）$dS_t = \sigma dW_t$；做市商持续双边报价 $S_t^b = S_t - \delta_t^b$、$S_t^a = S_t + \delta_t^a$；库存 $q_t = N_t^b - N_t^a \in \{-Q, \dots, Q\}$（到达上限 $Q$ 时停止买报价，到达 $-Q$ 时停止卖报价）；现金满足 $dX_t = (S_t + \delta_t^a)dN_t^a - (S_t - \delta_t^b)dN_t^b$。
- **指数成交强度**（每笔固定成交规模标准化为 1）：
  $$\lambda^b(\delta^b) = A e^{-k\delta^b}, \qquad \lambda^a(\delta^a) = A e^{-k\delta^a} \qquad (A > 0, k > 0)$$
- **CARA 效用目标**：
  $$\sup_{(\delta_t^a), (\delta_t^b) \in \mathcal{A}} \mathbb{E}\left[-\exp\left(-\gamma(X_T + q_T S_T)\right)\right]$$
  其中 $\gamma > 0$ 为绝对风险厌恶系数。

### 2.2 精确降维解：HJB $\to$ 线性 ODE 矩阵指数（Section 3, Prop. 1–2 & Thm. 1）
做变量代换 $u(t,x,q,s) = -\exp(-\gamma(x+qs))\,v_q(t)^{-\gamma/k}$，其中：

$$
\alpha = \frac{k}{2}\gamma\sigma^2, \qquad \eta = A\left(1 + \frac{\gamma}{k}\right)^{-\left(1+\frac{k}{\gamma}\right)}
$$

定义 $(2Q+1)\times(2Q+1)$ 三对角对称矩阵 $M$（对角线从 $-Q$ 到 $Q$ 为 $\alpha q^2$，上下次对角线恒为 $-\eta$）：

$$
v(t) = \big(v_{-Q}(t), \dots, v_Q(t)\big)^\top = \exp\big(-M(T-t)\big)\cdot (1, \dots, 1)^\top
$$

**Theorem 1（有限时域精确最优报价与价差）**：

$$
\delta^{b*}(t,q) = \frac{1}{k}\ln\!\left(\frac{v_q(t)}{v_{q+1}(t)}\right) + \frac{1}{\gamma}\ln\!\left(1 + \frac{\gamma}{k}\right) \quad (q \neq Q)
$$

$$
\delta^{a*}(t,q) = \frac{1}{k}\ln\!\left(\frac{v_q(t)}{v_{q-1}(t)}\right) + \frac{1}{\gamma}\ln\!\left(1 + \frac{\gamma}{k}\right) \quad (q \neq -Q)
$$

$$
\psi^*(t,q) = \delta^{b*}(t,q) + \delta^{a*}(t,q) = -\frac{1}{k}\ln\!\left(\frac{v_{q+1}(t)v_{q-1}(t)}{v_q(t)^2}\right) + \frac{2}{\gamma}\ln\!\left(1 + \frac{\gamma}{k}\right) \quad (|q| \neq Q)
$$

### 2.3 渐近稳态与闭式高斯近似（Section 4, Thm. 2 & Prop. 3）
数值模拟（Fig. 1–3）显示，只要远离终端时刻 $T$，最优报价几乎与剩余时间 $T-t$ 无关（这修正了 Avellaneda-Stoikov 原文小时间展开近似在长时域下的发散问题）。令 $T \to +\infty$，最优报价收敛至矩阵 $M$ 最小特征值对应的正特征向量 $f^0$ 之比（Theorem 2）：

$$
\delta_\infty^{b*}(q) = \frac{1}{\gamma}\ln\!\left(1+\frac{\gamma}{k}\right) + \frac{1}{k}\ln\!\left(\frac{f_q^0}{f_{q+1}^0}\right), \qquad \delta_\infty^{a*}(q) = \frac{1}{\gamma}\ln\!\left(1+\frac{\gamma}{k}\right) + \frac{1}{k}\ln\!\left(\frac{f_q^0}{f_{q-1}^0}\right)
$$

用连续 $L^2(\mathbb{R})$ 谐振子基态 $\tilde{f}^0(x) \propto \exp\!\left(-\frac{1}{2}\sqrt{\frac{\alpha}{\eta}}x^2\right)$（Proposition 3）近似 $f_q^0$，即得工程中最经典的 **GLFT 闭式近似报价与价差公式**：

$$
\delta_\infty^{b*}(q) \simeq \frac{1}{\gamma}\ln\!\left(1+\frac{\gamma}{k}\right) + \frac{2q+1}{2}\sqrt{\frac{\sigma^2\gamma}{2kA}\left(1+\frac{\gamma}{k}\right)^{1+\frac{k}{\gamma}}}
$$

$$
\delta_\infty^{a*}(q) \simeq \frac{1}{\gamma}\ln\!\left(1+\frac{\gamma}{k}\right) - \frac{2q-1}{2}\sqrt{\frac{\sigma^2\gamma}{2kA}\left(1+\frac{\gamma}{k}\right)^{1+\frac{k}{\gamma}}}
$$

$$
\psi_\infty^*(q) \simeq \frac{2}{\gamma}\ln\!\left(1+\frac{\gamma}{k}\right) + \sqrt{\frac{\sigma^2\gamma}{2kA}\left(1+\frac{\gamma}{k}\right)^{1+\frac{k}{\gamma}}}
$$

*(小 $q$ 处拟合极佳，详见 Fig. 4–5；库存逼近边界 $\pm Q$ 时建议直接计算特征向量 $f^0$ 精确比值。)*

### 2.4 两大核心扩展：价格漂移与逆向选择/市场冲击（Section 5）
1. **含漂移项（$dS_t = \mu dt + \sigma dW_t$，Prop. 4）**：令 $\beta = k\mu$，ODE 对角线变为 $\alpha q^2 - \beta q$。渐近闭式近似为：
   $$\delta_\infty^{b*}(q) \simeq \frac{1}{\gamma}\ln\!\left(1+\frac{\gamma}{k}\right) + \left[-\frac{\mu}{\gamma\sigma^2} + \frac{2q+1}{2}\right]\sqrt{\frac{\sigma^2\gamma}{2kA}\left(1+\frac{\gamma}{k}\right)^{1+\frac{k}{\gamma}}}$$
   $$\delta_\infty^{a*}(q) \simeq \frac{1}{\gamma}\ln\!\left(1+\frac{\gamma}{k}\right) + \left[+\frac{\mu}{\gamma\sigma^2} - \frac{2q-1}{2}\right]\sqrt{\frac{\sigma^2\gamma}{2kA}\left(1+\frac{\gamma}{k}\right)^{1+\frac{k}{\gamma}}}$$
   *(核验说明：原文第 13 页矩阵右下角误印为 $\alpha Q^2 - \beta Q$，根据第 12 页 Prop. 4 ODE，$\dot{v}_{-Q}$ 对角项正确为 $\alpha Q^2 + \beta Q$，矩阵索引对应 $q=-Q$ 到 $+Q$。)*
2. **含市场冲击/逆向选择（$dS_t = \sigma dW_t + \xi dN_t^a - \xi dN_t^b, \xi>0$，Prop. 5）**：成交触发后参考价向不利方向跳动 $\xi$，ODE 中非对角项改为 $-\eta e^{-\frac{k}{2}\xi}$，渐近闭式近似为：
   $$\delta_\infty^{b*}(q) \simeq \frac{1}{\gamma}\ln\!\left(1+\frac{\gamma}{k}\right) + \underbrace{\frac{\xi}{2}}_{\text{adverse selection}} + \frac{2q+1}{2}\underbrace{e^{\frac{k}{4}\xi}}_{\text{side-effect}}\sqrt{\frac{\sigma^2\gamma}{2kA}\left(1+\frac{\gamma}{k}\right)^{1+\frac{k}{\gamma}}}$$
   $$\delta_\infty^{a*}(q) \simeq \frac{1}{\gamma}\ln\!\left(1+\frac{\gamma}{k}\right) + \frac{\xi}{2} - \frac{2q-1}{2}e^{\frac{k}{4}\xi}\sqrt{\frac{\sigma^2\gamma}{2kA}\left(1+\frac{\gamma}{k}\right)^{1+\frac{k}{\gamma}}}$$
   $$\psi_\infty^*(q) \simeq \frac{2}{\gamma}\ln\!\left(1+\frac{\gamma}{k}\right) + \xi + e^{\frac{k}{4}\xi}\sqrt{\frac{\sigma^2\gamma}{2kA}\left(1+\frac{\gamma}{k}\right)^{1+\frac{k}{\gamma}}}$$
   *(注：第 15 页 `page_image` 复核确认指数放大项为 $e^{\frac{k}{4}\xi}$ 而非 $e^{\frac{k}{2}\xi}$。)*

### 2.5 比较静态与离散化回测（Section 6–7）
- **比较静态**：$\partial \psi_\infty^*/\partial \sigma^2 > 0$（波动增大拓宽价差）、$\partial \psi_\infty^*/\partial A < 0$（流动性增强收窄价差）、$\partial \psi_\infty^*/\partial k < 0$（订单衰减更快使无波动项主导收窄价差）；$\partial \delta_\infty^{b*}/\partial \mu < 0, \partial \delta_\infty^{a*}/\partial \mu > 0$；$\gamma$ 对价差存在“执行随机性 vs 价格波动”权衡（非单调，Fig. 6–7）。
- **实盘离散化规则与回测（Fig. 9–13）**：标的为法国电信（France Telecom），**2012-03-15** 10:00–16:00，单笔挂单量取平均成交量 **ATS = 1,105 股**，通过标定 $\gamma$ 将库存控制在 `[-10, 10]` ATS，报价四舍五入至最小 tick；订单在 $\Delta t$ 内不撤不改（保护排队优先级），仅当成交导致库存变化或超时后重报。**回测结果（未报告精确数值表格）**：图示 GLFT 策略累计 PnL 几乎单调上升至约 **1,200 EUR**（峰值近 1,250 EUR，Fig. 11），而仅挂最优档的朴素做市商日内剧烈回撤至约 **-450 EUR**、收盘约 **400 EUR**（Fig. 12）。

---

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)
- 本模型为高频连续双边做市随机控制，**不直接产生低频横截面选股 Alpha**；但其中**最优限价执行思想**（如库存偏斜报价转化为卖压/买压限价挂单偏移量）可用于 A 股中低频组合调仓的**执行算法（TWAP/IS Limit-Order 替代市价吃单）**。需注意 A 股 T+1 限制无法日内多空双向闭环库存均值回归，仅适合有底仓的 T0 增强或单边清仓/建仓执行。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)
- **可直接用于分钟/日频 CTA**：GLFT 模型本身非趋势策略，但其**核心状态变量与风控算子**可直接嵌入分钟级仓位执行器：用短期预测 $\mu_t$（如 CTA 动量或 OFI 信号）驱动 `Prop. 4` 的漂移偏斜 $-\frac{\mu}{\gamma\sigma^2}$，在流动性充裕时以被动限价挂单缓慢建仓/平仓，降低滑点。
- **可用 500ms 五档快照近似替代 L3**：波动率 $\sigma$ 可直接从 500ms 中间价高频估计；成交到达强度参数 $(A, k)$ 可通过快照间的累计成交量增量与挂单价位距离做**极大似然或指数曲线拟合近似标定**；但需注意实际成交量并非固定 1 手且受盘口当前价差影响（作者在 Section 7 亦明确指出实盘中 $A, k$ 必须建模为市场价差的函数）。
- **依赖逐笔委托无法直接复现**：精确估计己方挂单在队列中的**排队位置（Queue Position）成交概率**、真实撤单率及按每笔主动单精确归因的逆向选择跳幅 $\xi$（`Prop. 5`）需要 L3 逐笔数据或实盘撮合回报，仅凭 500ms 快照无法精确标定。

### 3.3 高频做市/执行 (`hft_maker`)
- **状态变量**：当前净库存 $q_t$（上限 $Q$）、参考价 $S_t$（可替换为 Micro-price 或集成 OFI 修正公平价）、瞬时波动率 $\sigma_t$、流动性强度参数 $(A_t, k_t)$、短期阿尔法漂移 $\mu_t$（对接论文 1–3/5 的 OFI 或 DeepLOB 输出）以及已实现逆向选择冲击 $\xi_t$。
- **排队位置、撤单与库存偏斜映射**：
  1. **库存偏斜与风险上限**：直接上线预计算的 $(2Q+1)$ 维特征向量 $f^0$ 查表（微秒级 $O(1)$），或使用小 $q$ 闭式公式；库存达到 $\pm Q$ 时硬性撤销同向挂单。
  2. **撤单频率与排队优先级保护**：严格复现 Section 7 的离散防抖规则——设置最小挂单存活时间 $\Delta t$ 及报价变动阈值（如仅当新理论最优价偏离现挂单 $\ge 1$ tick 或库存变化时改单），防止高频改单丢失时间优先权。
  3. **逆向选择自适应扩价差**：实时跟踪己方成交后 $1\text{s}/5\text{s}$ 的 markout（负向即 $\xi > 0$），通过 `Prop. 5` 将 $\frac{\xi}{2}$ 加至双边偏移量并乘以 $e^{\frac{k}{4}\xi}$ 放大库存风险厌恶度，在毒流量时段自动退后挂单。

### 3.4 可直接落地的候选因子/信号表达式清单
1. `glft_exact_skew(q, t)`: $\delta^{b*}(t,q) = \frac{1}{k}\ln(v_q/v_{q+1}) + \frac{1}{\gamma}\ln(1+\gamma/k)$，其中 $v(t) = \exp(-M(T-t))\mathbf{1}$
2. `glft_closed_spread`: $\psi_\infty^* = \frac{2}{\gamma}\ln(1+\frac{\gamma}{k}) + \sqrt{\frac{\sigma^2\gamma}{2kA}(1+\frac{\gamma}{k})^{1+\frac{k}{\gamma}}}$
3. `glft_reservation_price_drift(q, mu)`: $r(q, \mu) = S_t - q\sqrt{\frac{\sigma^2\gamma}{2kA}(1+\frac{\gamma}{k})^{1+\frac{k}{\gamma}}} + \frac{\mu}{\gamma\sigma^2}\sqrt{\frac{\sigma^2\gamma}{2kA}(1+\frac{\gamma}{k})^{1+\frac{k}{\gamma}}}$
4. `glft_as_adjusted_delta(q, xi)`: $\delta_\infty^{b*}(q, \xi) = \frac{1}{\gamma}\ln(1+\frac{\gamma}{k}) + \frac{\xi}{2} + \frac{2q+1}{2}e^{\frac{k}{4}\xi}\sqrt{\frac{\sigma^2\gamma}{2kA}(1+\frac{\gamma}{k})^{1+\frac{k}{\gamma}}}$
