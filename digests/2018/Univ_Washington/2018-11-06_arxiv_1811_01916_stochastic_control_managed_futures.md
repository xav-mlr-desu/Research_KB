---
schema_version: '2.0'
doc_id: arxiv_1811_01916
title: A Stochastic Control Approach to Managed Futures Portfolios
source_type: academic_paper
institution: Univ_Washington
institution_type: academic
source_channel: arXiv
series: q-fin.MF
authors:
- Tim Leung
- Raphael Yan
report_date: '2018-11-06'
year: '2018'
publish_date: '2018-11-05'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- futures_commodity
applicable_assets:
- futures_commodity
- futures_index
- futures_treasury
- multi_asset
migration_matrix:
  cn_equity: not_applicable
  futures_commodity: native
  futures_index: adapt_needed
  futures_treasury: adapt_needed
  etf_lof: not_applicable
  convertible_bond: not_applicable
  options: adapt_needed
research_domain: portfolio_risk
strategy_tracks:
- cta_term_structure_carry
- cta_trend_momentum
economic_l1:
- valuation_carry_term
- volatility_higher_moments
economic_l2:
- futures_roll_basis_carry
- realized_vol_idiosyncratic
input_freq: daily
holding_horizon: multi_horizon
data_tiers:
- price_daily_ohlcv
- futures_oi_term_seats
reproducibility: ready_formula
methodology:
- closed_form_formula
- pricing_arbitrage
- convex_portfolio_opt
kb_status: tier1_verified
external_report_ids:
- arXiv:1811.01916v1
source_url: https://arxiv.org/abs/1811.01916
digest_rel_path: digests/2018/Univ_Washington/2018-11-06_arxiv_1811_01916_stochastic_control_managed_futures.md
abstract: 基于 Schwartz (1997) 两因子随机便利收益商品定价模型，在有限时间域与指数效用（CARA）假设下构建单合约与双到期日期货组合的动态效用最大化随机控制问题，通过 HJB 方程求得闭式最优持仓、财富过程与确定性等价收益（CE）。最优策略完全无需观测现货价格与即时便利收益，且双合约对冲可消除便利收益随机性、使确定性等价收益从单合约 0.1418/0.1782 显著提升至 0.8962（WTI 校准参数下）。
---

# A Stochastic Control Approach to Managed Futures Portfolios

## 1. 元数据与来源说明

- **论文标题**：A Stochastic Control Approach to Managed Futures Portfolios
- **作者**：Tim Leung（University of Washington，通讯作者）、Raphael Yan（McMaster University）
- **机构**：University of Washington（`Univ_Washington`），联合 McMaster University
- **日期**：论文标注日期 2018-11-06；arXiv 提交日期 2018-11-05（`arXiv:1811.01916v1 [q-fin.MF]`）
- **来源链接**：[https://arxiv.org/abs/1811.01916](https://arxiv.org/abs/1811.01916)
- **本地源与核验口径**：`/home/xav/project/Research_KB/raw_sources/github/track_a/CTA-Quant-Papers/09_Stochastic_Control_Managed_Futures_Leung2018.pdf`（20 页）；已通过 `pdftotext -layout` 全文提取并结合第 1、10、11、16 页图像逐式核验公式与 Table 2 数值。
- **关键词 / JEL**：commodity futures, dynamic portfolios, trading strategies, utility maximization；JEL: C61, D53, G11, G13。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 Schwartz (1997) 两因子随机便利收益模型与期货定价（Section 2）

在物理测度 $\mathbb{P}$ 下，对数现货价格 $X_t = \log(S_t)$ 与瞬时便利收益 $\delta_t$ 满足如下耦合 SDE（Eq. 1–3）：

$$
dX_t = \left(\mu - \frac{\eta^2}{2} - \delta_t\right) dt + \eta\, dZ_t^s
$$

$$
d\delta_t = \kappa(\alpha - \delta_t)\, dt + \bar{\eta}\, dZ_t^\delta
$$

其中 $Z_t^s, Z_t^\delta$ 为瞬时相关系数 $\rho \in (-1, 1)$ 的标准布朗运动，$\kappa, \eta, \bar{\eta} > 0$，$\mu, \alpha \in \mathbb{R}$。设无风险利率 $r \ge 0$ 与便利收益市场风险价格 $\lambda$ 为常数，通过 Girsanov 测度变换 $d\tilde{Z}_t^s = \frac{\mu-r}{\eta}dt + dZ_t^s$、$d\tilde{Z}_t^\delta = \frac{\lambda}{\bar{\eta}}dt + dZ_t^\delta$ 转至风险中性测度 $\mathbb{Q}$，风险中性便利收益均值变为 $\tilde{\alpha} \equiv \alpha - \lambda/\kappa$。

到期日为 $T_i$ 的期货价格具有指数仿射闭式解（Eq. 7, 10, 11）：

$$
F_t^{(i)} = \exp\bigl(X_t + A_i(t) + B_i(t)\delta_t\bigr)
$$

$$
B_i(t) = -\frac{1 - e^{-\kappa(T_i - t)}}{\kappa}
$$

$$
A_i(t) = \left(r - \tilde{\alpha} + \frac{\bar{\eta}^2}{2\kappa^2} - \frac{\eta\bar{\eta}\rho}{\kappa}\right)(T_i - t) + \frac{\bar{\eta}^2}{4}\frac{1 - e^{-2\kappa(T_i - t)}}{\kappa^3} + \left(\tilde{\alpha}\kappa + \eta\bar{\eta}\rho - \frac{\bar{\eta}^2}{\kappa}\right)\frac{1 - e^{-\kappa(T_i - t)}}{\kappa^2}
$$

由 Itô 引理得 $\mathbb{P}$ 测度下期货价格动力学（Eq. 12, 14, 15, 17）：

$$
\frac{dF_t^{(i)}}{F_t^{(i)}} = \mu_i(t)\,dt + \sigma_i(t)\,dZ_t^{(i)}
$$

$$
\mu_i(t) = \mu - r - \frac{\lambda\bigl(1 - e^{-\kappa(T_i - t)}\bigr)}{\kappa}
$$

$$
\sigma_i(t)^2 = \eta^2 + 2\rho\eta\bar{\eta} B_i(t) + \bar{\eta}^2 B_i(t)^2
$$

$$
\rho_{12}(t) = \frac{\bar{\eta}^2 B_1(t) B_2(t) + \bigl(B_1(t)+B_2(t)\bigr)\rho\eta\bar{\eta} + \eta^2}{\sigma_1(t)\sigma_2(t)}
$$

关键结构性质：期货漂移率 $\mu_i(t)$ 与波动率 $\sigma_i(t)$ 均**不依赖状态变量** $(X_t, \delta_t)$，这使得 HJB 方程的值函数完全独立于现货与便利收益。

### 2.2 指数效用最大化与闭式最优策略（Section 3）

投资者具有 CARA 指数效用 $U(w) = -e^{-\gamma w}$（$\gamma > 0$），在 $[0, T]$（$T \le \min_i T_i$）内进行自融资连续交易。

1. **单合约情形（$T_1$-futures，Eq. 18, 26–29）**
   自融资财富方程 $d\tilde{W}_t = \tilde{\pi}_1(t, F_1)\, dF_t^{(1)}$，假设值函数 $\tilde{u}(t, w) = -e^{-\gamma w - \tilde{\Phi}(t)}$，则：

   $$
   \tilde{\Phi}(t) = \int_t^T \frac{\mu_1(t')^2}{2\sigma_1(t')^2}\,dt'
   $$

   最优持有手数（Eq. 28）：

   $$
   \tilde{\pi}_1^*(t, F_1) = \frac{\mu_1(t)}{\gamma F_1 \sigma_1(t)^2} = \frac{\kappa\bigl[\kappa(\mu - r) - \lambda\bigl(1 - e^{-\kappa(T_1 - t)}\bigr)\bigr]}{\gamma F_1 \bigl[\bigl(1 - e^{-\kappa(T_1 - t)}\bigr)^2 \bar{\eta}^2 - 2\bigl(1 - e^{-\kappa(T_1 - t)}\bigr)\kappa\rho\eta\bar{\eta} + \kappa^2 \eta^2\bigr]}
   $$

   > **严谨勘误**：原文 Eq. (24) 分母漏负号、第 7 页终端条件误写为 $e^{-\gamma w}$（正确应为 $-e^{-\gamma w}$），且 Eq. (29) 分子写成 $\kappa(\lambda(1-e^{-\kappa(T_1-t)}) - \kappa(\mu-r))$，与 Eq. (14) 及 Eq. (28) 相差一个负号。上式已依据 Eq. (14)+(15)+(28) 严格校验修正；原文 Eq. (40)–(41) 双合约闭式解经核验无误。

2. **双到期日合约组合（$T_1, T_2$-futures，Eq. 30–41）**
   自融资财富方程 $dW_t = \pi_1\,dF_t^{(1)} + \pi_2\,dF_t^{(2)}$。值函数为 $u(t, w) = -e^{-\gamma w - \Phi(t)}$，其中（Eq. 36）：

   $$
   \Phi(t) = \frac{(T - t)\bigl[(r - \mu)^2 \bar{\eta}^2 + 2\lambda(r - \mu)\rho\bar{\eta}\eta + \lambda^2 \eta^2\bigr]}{2(1 - \rho^2)\bar{\eta}^2 \eta^2}
   $$

   最优合约手数为（Eq. 38–39）：

   $$
   \pi_1^*(t, F_1, F_2) = \frac{1}{\gamma(1 - \rho_{12}(t)^2)\sigma_1(t) F_1}\left(\frac{\mu_1(t)}{\sigma_1(t)} - \rho_{12}(t)\frac{\mu_2(t)}{\sigma_2(t)}\right)
   $$

   $$
   \pi_2^*(t, F_1, F_2) = \frac{1}{\gamma(1 - \rho_{12}(t)^2)\sigma_2(t) F_2}\left(\frac{\mu_2(t)}{\sigma_2(t)} - \rho_{12}(t)\frac{\mu_1(t)}{\sigma_1(t)}\right)
   $$

   展开为模型原始参数（Eq. 40–41）：

   $$
   \pi_1^* = -\frac{e^{\kappa(T_1 - t)}\bigl[(e^{t\kappa} - e^{\kappa T_2})(r - \mu)\bar{\eta}^2 + (e^{t\kappa}\lambda + e^{\kappa T_2}(r\kappa - \lambda - \kappa\mu))\rho\bar{\eta}\eta + e^{\kappa T_2}\kappa\lambda\eta^2\bigr]}{F_1(e^{\kappa T_1} - e^{\kappa T_2})\gamma(1 - \rho^2)\bar{\eta}^2 \eta^2}
   $$

   $$
   \pi_2^* = \frac{e^{\kappa(T_2 - t)}\bigl[(e^{t\kappa} - e^{\kappa T_1})(r - \mu)\bar{\eta}^2 + (e^{t\kappa}\lambda + e^{\kappa T_1}(r\kappa - \lambda - \kappa\mu))\rho\bar{\eta}\eta + e^{\kappa T_1}\kappa\lambda\eta^2\bigr]}{F_2(e^{\kappa T_1} - e^{\kappa T_2})\gamma(1 - \rho^2)\bar{\eta}^2 \eta^2}
   $$

   - **核心实践优势**：$\pi_i^*$ 仅依赖自身合约价格 $F_i$ 与剩余期限 $T_i - t$（以及模型参数 $\mu, r, \kappa, \eta, \bar{\eta}, \rho, \lambda$），**完全不需要观测或估计现货价 $S_t$、瞬时便利收益 $\delta_t$ 或其均衡水平 $\alpha$**。
   - **名义金额确定性**：最优名义头寸 $\pi_i^* F_i$ 为纯时间确定性函数，手数与价格 $F_i$ 和风险厌恶系数 $\gamma$ 成反比。
   - **冗余性结论（Remark 1 & Appendix A.1）**：在两因子 Schwartz 模型下，引入第 3 个及以上不同到期日期货会导致 HJB 一阶条件协方差矩阵奇异（存在无穷多等价解），额外合约冗余。

3. **最优财富过程与确定性等价收益（Section 3.2.2 & 3.3）**
   代入最优策略后财富服从常系数算术布朗运动 $dW_t = \mu_W dt + \sigma_W dZ_t^W$（Eq. 42–43）：

   $$
   \mu_W = \frac{(r - \mu)^2 \bar{\eta}^2 + 2\lambda(r - \mu)\rho\bar{\eta}\eta + \lambda^2 \eta^2}{\gamma(1 - \rho^2)\bar{\eta}^2 \eta^2}, \qquad \sigma_W^2 = \frac{\mu_W}{\gamma}
   $$

   零初始财富确定性等价收益（Eq. 44–45）：单合约 $\tilde{C}_0^{(i)}(t) = \tilde{\Phi}^{(i)}(t)/\gamma$，双合约 $C_0(t) = \Phi(t)/\gamma$。

### 2.3 参数校准与实证/数值验证（Section 4）

采用 Ewald et al. (2018) 对 WTI 原油期权与扩展卡尔曼滤波校准的 Schwartz 两因子参数（Table 1；其中 $\mu$ 原文献未给出而设为 1%，$r$ 取同期联邦基金利率 0.1%，默认 $\gamma = 1\%$）：

| 参数 | $\mu$ | $\kappa$ | $\eta$ | $\bar{\eta}$ | $\rho$ | $\lambda$ | $r$ | $\gamma$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 取值 | 0.010 | 0.800 | 0.450 | 0.500 | 0.750 | 0.050 | 0.001 | 0.010 |

- **确定性等价收益对比（Table 2，p.16）**：$t = 0, w = 0, T = 1, T_1 = 13/12, T_2 = 14/12, F_1 = F_2 = 100$：
  - 双合约组合 $C_0(0) = \mathbf{0.8962}$
  - 单近月合约 $\tilde{C}_0^{(1)}(0) = \mathbf{0.1418}$
  - 单远月合约 $\tilde{C}_0^{(2)}(0) = \mathbf{0.1782}$
  - 双合约组合 CE 为单合约之和（0.3200）的 **2.80 倍**，体现联合交易近远月消除便利收益波动风险的显著福利增益。
- **WTI 历史样本演示（Figure 5，2014-03 至 2014-06）**：使用 2014 年 6 月与 7 月 WTI 原油期货每日结算价，$\pi_1^*$ 持续为正（约 +4.2 ~ +4.7 手做多近月），$\pi_2^*$ 持续为负（约 -4.3 ~ -4.8 手做空远月），净头寸 $\pi_1^* + \pi_2^*$ 维持在约 -0.2 ~ -0.4 手（接近市场中性跨期展期结构）；对期限 $T_i - t$ 敏感度很低，但随 $\bar{\eta}$ 升高两侧头寸绝对值均显著收缩（Figure 1）。
- **未报告指标**：论文未报告历史样本的回测收益率、夏普比率、最大回撤、IC/IR 或交易成本敏感性（聚焦闭式随机控制解与确定性等价分析）。

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：`not_applicable`。模型依赖同一标的资产的连续到期日期货期限结构与随机便利收益，无法直接应用于无交割期限结构的个股截面选股。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - **可直接用于分钟/日频 CTA**：**商品期货**（尤其是原油、有色、贵金属、农产品等具明显便利收益与近远月期限结构的品种）为原生适用域（`native`）。实盘需注意三点：① 原文忽略了保证金杠杆、交易手续费、滑点与换月移仓；② 实务中应结合滚动卡尔曼滤波或期权隐含曲面重估 $(\kappa, \eta, \bar{\eta}, \rho, \lambda)$ 与 $\mu$，否则固定参数下仓位几乎恒定（如 Figure 5）；③ 可将 $\pi_1^* F_1$ 与 $\pi_2^* F_2$ 视为跨期 Carry 对冲的理论风险预算权重，并叠加保证金上限约束。**股指期货**与**国债期货**无实物便利收益，需将 $\delta_t$ 替换为随机股息率/资金利率或基差贴水率（`adapt_needed`）。
  - **可用 500ms 五档快照近似替代 L3**：不需要 L3 数据；日频或分钟频结算价/中间价即可实时计算闭合仓位。
  - **依赖逐笔委托无法直接复现**：无此依赖。
- **高频做市/执行（`hft_maker`）**：不直接生成盘口做市报价，但闭式解 Eq. (38)–(39) 给出了跨期套利/做市台账的**理论库存对冲比率**（两腿按 $(F_1 \pi_1^*, F_2 \pi_2^*)$ 对冲 $\delta_t$ 因子风险）；在低延迟场景下若要实盘化，需在 HJB 目标中加入二次执行冲击成本与库存惩罚项，且须处理两腿异步成交（legging risk）。
- **可直接落地的候选因子/信号表达式清单**：
  1. `KB_arxiv_1811_01916_01_SINGLE_FUT_OPT_POS`：单合约闭式最优持仓比例 $\tilde{\pi}_1^*(t, F_1)$（可直接作为单腿头寸缩放基准）。
  2. `KB_arxiv_1811_01916_02_TWO_FUT_TERM_OPT_POS`：双到期日跨期最优持仓向量 $(\pi_1^*, \pi_2^*)$（天然近远月对冲权重）。
  3. `KB_arxiv_1811_01916_03_CONV_YIELD_HEDGE_VOL`：两因子对冲后瞬时夏普平方率 $\theta_{CY}^2 = \frac{(r-\mu)^2\bar{\eta}^2 + 2\lambda(r-\mu)\rho\bar{\eta}\eta + \lambda^2\eta^2}{(1-\rho^2)\bar{\eta}^2\eta^2}$（跨品种配置预算信号）。
  4. `KB_arxiv_1811_01916_04_FUTURES_CERTAINTY_EQUIV`：跨期组合相对单合约的确定性等价增益 $C_0(t) - \max_i \tilde{C}_0^{(i)}(t)$（衡量跨期展期结构收益/风险比）。
