---
schema_version: '2.0'
doc_id: arxiv_2610_21510
title: How Much Screening Buys a Second? Speed, Selection, and the Maker's Spread
source_type: academic_paper
institution: nuconstruct
institution_type: independent_research
source_channel: arXiv
series: Preprint
authors:
- Aleksei Adadurov
- Eduard Airapetian
- Anton Chtepine
- Antero Eloranta
- Boris Pletenev
- Andrei Sebyakin
- Arsenii Valitov
report_date: '2026-10-15'
year: '2026'
publish_date: '2026-10-16'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: crypto_global
primary_assets:
- fx_crypto
applicable_assets:
- fx_crypto
- futures_commodity
- futures_index
- futures_treasury
- equity
- etf_lof
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: adapt_needed
  convertible_bond: unassessed
  options: adapt_needed
research_domain: microstructure_execution
strategy_tracks:
- hft_market_making_lob
- optimal_execution_tca
economic_l1:
- liquidity_microstructure
- volatility_higher_moments
economic_l2:
- spread_impact_exec
- order_flow_ofi_trade
- skewness_kurtosis_jump
input_freq: intraday_1m
holding_horizon: ultra_hft_sec
data_tiers:
- l2_orderbook_snapshot
- price_intraday_1m
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
- pricing_arbitrage
kb_status: tier1_verified
external_report_ids:
- arXiv:2610.21510v1
source_url: https://arxiv.org/abs/2610.21510
digest_rel_path: digests/2026/nuconstruct/2026-10-15_arxiv_2610_21510_speed_selection_makers_spread.md
abstract: 构建一般可积价格创新分布下（允许跳跃、零点质量与无穷方差）的做市商盈亏平衡半价差模型，将“缩短报价陈旧暴露时间（速度）”与“剔除知情订单流（筛选）”放在同一数学标尺下定量等价。定理 1 给出慢速做市商（暴露周期 h_P）匹敌快速无筛选市场（h_0）的精确临界筛选率 η_crit(h_P, θ) = 1 - A_{h_0}(s_0) / A_{h_P}(s_0)，且可预测漂移本质上是报价中心偏移问题（重新居中后额外价差完全消失）。在 2026 年 6–8 月四个 USDC-WETH 池（172.5 万笔 swap）对 Binance ETH-USDT 1s 中间价的实证中，1s 价格创新极端非高斯（73.4% 秒内零变动，超额峰度 154），导致 12s 池须筛选掉至少 84.5%（低毒性极限）至 87.8%（高毒性）的知情流才能匹敌 1s 市场，远高于高斯基准的 71.1%。在趋势市中，陈旧报价被顺势方精准“摘桃子”（pick-off），顺势成交的有效价差比逆势成交低 11.1 bps。
---

# How Much Screening Buys a Second? Speed, Selection, and the Maker's Spread

## 1. 元数据与来源说明

- **标题**：How Much Screening Buys a Second? Speed, Selection, and the Maker's Spread
- **作者**：Aleksei Adadurov¹、Eduard Airapetian²、Anton Chtepine¹、Antero Eloranta¹、Boris Pletenev¹、Andrei Sebyakin¹、Arsenii Valitov¹
- **机构归属**：¹ `nuconstruct`（`team@nuconstruct.xyz`，独立量化与市场结构研究团队）；² University of Wisconsin–Madison
- **发布日期**：`arXiv:2610.21510v1 [q-fin.TR] 15 Oct 2026`（文首日期 `October 16, 2026`，共 30 页）
- **来源链接**：https://arxiv.org/abs/2610.21510
- **本地核验文件**：`/home/xav/project/Research_KB/raw_sources/github/arxiv_pdfs/2610.21510_Speed_Selection_Makers_Spread_Adadurov2026.pdf`
- **核验方式**：全文提取文本通读 + p.19（Fig. 5 与 Fig. 6）图像复核。
- **研究对象与数据样本**：2026-06-01 至 2026-08-29（90 天，7,776,000 个 1 秒观测），以 **Binance ETH-USDT** 1s 最优买卖中间价为外生价格基准（中位报价价差 0.0538 bps，半价差 0.0269 bps，几乎恒为 1 tick；2.6 亿笔成交，33.4 笔/秒），对比以太坊链上四个 **USDC-WETH** 流动池（去除尘埃单后共 **1,725,539** 笔 swap，其中趋势秒成交 **318,822** 笔）：Uniswap v3 (1 bp, 1,290,417 笔, $2,809M)、Uniswap v3 (5 bps, 349,391 笔, $6,261M)、Uniswap v2 (30 bps, 56,378 笔, $57M)、Uniswap v3 (30 bps, 29,353 笔, $259M)。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 零漂移基准与盈亏平衡半价差（Section III）

设外部参考对数价格 $p_t = \log P_t$ 的基期增量为 i.i.d. $\varepsilon_t := p_{t+1} - p_t$，**仅要求 $\mathbb{E}[\varepsilon_t] = 0$ 与 $0 < \mathbb{E}[|\varepsilon_t|] < \infty$**（完全允许跳跃、零点原子质量与无穷方差，无需高斯或有限方差假设）。报价暴露期为 $h$ 期间的累计价格创新为 $Z_{t,h} := p_{t+h} - p_t = \sum_{k=0}^{h-1} \varepsilon_{t+k}$。

- **报价与 AMM 手续费映射**：对称对数半价差 $s \ge 0$，$P^{\text{bid}}_t = P_t e^{-s}$、$P^{\text{ask}}_t = P_t e^s$；对按输入扣费率 $f$ 的 AMM，边际半价差等价为 $s = -\log(1-f) \simeq f$。
- **一阶单位名义利润**：$\Pi_i = s - D_i Z_h$（$D_i \in \{-1, +1\}$ 为客户方向）。
- **两类订单流与筛选**：潜在知情流占比 $\theta \in (0,1)$，非知情流占比 $1-\theta$（方向独立于 $Z_h$ 且无弹性参与）。做市商以筛选率 $\eta \in [0,1]$ 无成本拒绝知情机会（不误伤非知情流，且拒绝与 $|Z_h|$ 大小独立）。知情者仅当 $|Z_h| > s$ 时以 $D_i = \text{sign}(Z_h)$ 触发交易，定义**截断超额损失函数**：
  $$A_h(s) := \mathbb{E}[(|Z_h| - s)_+]$$
- **竞争性零利润均衡条件（BE，Proposition 1 证明唯一解）**：
  $$(1-\theta)s^* = \theta(1-\eta)A_h(s^*) \iff s^*(h,\theta,\eta) = r(\theta,\eta) A_h(s^*(h,\theta,\eta)), \quad r(\theta,\eta) := \frac{\theta(1-\eta)}{1-\theta}$$
- **成交量与实际成交知情占比**：
  $$V(h,s,\theta,\eta) = (1-\theta) + \theta(1-\eta)\mathbb{P}(|Z_h| > s), \quad \theta_{\text{exec}} = \frac{\theta(1-\eta)\mathbb{P}(|Z_h|>s)}{V}$$

### 2.2 精确等价筛选阈值（Theorem 1 & Propositions 5–8）

比较快速无筛选参考市场（暴露期 $h_0$，均衡半价差 $s_0 := s^*(h_0, \theta, 0)$）与慢速可筛选做市商（暴露期 $h_P \ge h_0$，筛选率 $\eta$）：

$$\eta_{\text{crit}}(h_P, \theta) := 1 - \frac{A_{h_0}(s_0)}{A_{h_P}(s_0)} \in [0, 1) \tag{1}$$

- **充要排序**：$s^*(h_P, \theta, \eta) \lesseqgtr s_0 \iff \eta \gtreqless \eta_{\text{crit}}(h_P, \theta)$。
- **三大核心性质（Proposition 5）**：
  1. 暴露期 $h_P$ 越长，$\eta_{\text{crit}}$ 单调不减；
  2. **尺度不变性（scale-free）**：将全部价格创新乘以任意常数 $c>0$，所有价差等比放大 $c$ 倍，而 **$\eta_{\text{crit}}$ 完全不变**；
  3. **低毒性极限**：$\lim_{\theta\downarrow 0} \eta_{\text{crit}}(h_P,\theta) = 1 - \dfrac{\mathbb{E}|Z_{h_0}|}{\mathbb{E}|Z_{h_P}|} = 1 - \dfrac{\kappa(h_0)}{\kappa(h_P)}$。
- **毒性导数取决于单笔条件严重度（Proposition 6）**：$\partial \eta_{\text{crit}} / \partial \theta > 0$ 当且仅当慢速层在 $s_0$ 处的单笔知情期望亏损 $A_{h_P}(s_0)/\mathbb{P}(|Z_{h_P}|>s_0)$ 大于快速层；在非高斯/离散分布下 $\eta_{\text{crit}}$ **不一定随 $\theta$ 单调上升**（Appendix A 构造反例）。
- **高斯扩散基准（Proposition 7，$d p_t = \sigma d W_t$）**：
  $$A_h(s) = 2\left[\sigma\sqrt{h}\phi\!\left(\frac{s}{\sigma\sqrt{h}}\right) - s\left(1 - \Phi\!\left(\frac{s}{\sigma\sqrt{h}}\right)\right)\right], \quad s^*(h,\theta,\eta) = \sqrt{\frac{h}{h_0}}\,s^*(h_0,\theta,\eta)$$
  $$\lim_{\theta\downarrow 0} \eta_{\text{crit}}(h_P,\theta) = 1 - \sqrt{\frac{h_0}{h_P}} \quad (\text{12s}\to\text{1s 时为 } 1 - 1/\sqrt{12} \approx 71.1\%)$$
- **同速价差溢价（Proposition 8）**：$\Delta s(\theta,\eta) := s_0 - s^*(h_0,\theta,\eta) < \eta s_0$（严格小于线性比例，因价差变窄会放行更多边际知情单！）。

### 2.3 可预测漂移 = 报价中心偏移问题（Section IV, Proposition 14–16）

设 $\varepsilon_t = \mu + \xi_t$（已知漂移 $\mu$，中心化对称扰动 $\xi_t$）：
- 若报价**锁死在当前现货价格 $p_t$**：漂移增大均衡半价差（高斯下近零点呈二阶效应 $\propto \mu^2$，Proposition 14）；当随机扰动趋近于零时，所需价差线性正比于暴露期 $s^* \to \frac{\theta(1-\eta)}{1-\theta\eta}|\mu|h$，筛选阈值趋近 $\frac{h_P - h_0}{h_P - \theta h_0}$（Proposition 15）。
- **Proposition 16（核心洞见）**：若做市商将初始报价中心前瞻偏移至 $p_t + \mu h$，则漂移造成的全部额外逆向选择价差**精确归零**：$s^*_{\text{adj}}(h,\theta,\eta;\mu) = s^*(h,\theta,\eta;0)$（且无需对称分布假设）。

### 2.4 实证测度与毒性上界（Section V.A）

- **签名 markout（bp）与有效价差（bp）**：
  $$MO_j(\tau) = q_j \frac{m_{t_j+\tau} - m_{t_j}}{m_{t_j}}\times 10^4, \quad ES_j = 2 q_j \frac{p^{\text{ex}}_j - m_{t_j}}{m_{t_j}}\times 10^4, \quad a_j = t_j - t^{\text{last-upd}}_v \tag{25–27}$$
  注：链上 pool 价差先减去自身 **300s 滚动中位数基差**以剔除 USDC/USDT 慢变脱锚（未经调整前中位 ES 为 7.7–29.7 bp，调整后降至 1.0–10.2 bp）。
- **批次净额残差毒性上界 $\nu(h)$**：将 Binance 成交流按 $h$ 秒打包，计算未抵消成交量占比减去符号随机化零假设。因母单拆单使良性流亦同向持续，实证将 $\nu(h)$ 严格作为 $\theta$ 的**上界**（而非点估计）：$\nu(1\text{s}) = 0.706$、$\nu(12\text{s}) = 0.402$、$\nu(60\text{s}) = 0.257$。
- **陈旧度弹性工具变量（IV）回归**：$\log D_j = \alpha_v + \beta \log a_j + u_j$，以 **missed proposer slot** 导致的区块间隔跳跃（12s → 24s/36s，占 0.38% 区块）作为外生 IV，消除套利者择时更新的内生偏误。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 极端非高斯 1s 价格创新与预期冲击（Table II）

- Binance ETH-USDT 1s 波动率 $\hat{\sigma} = 0.85\text{ bps}/\sqrt{\text{s}}$（年化 47.8%）；趋势态（$|{\hat\mu}_t| > 10\text{ bps}$，占 11.1% 时间）$\hat{\sigma}_{\text{trend}} = 1.82\text{ bps}/\sqrt{\text{s}}$ vs 震荡态 $\hat{\sigma}_{\text{range}} = 0.63\text{ bps}/\sqrt{\text{s}}$（2.9 倍）。
- **极端非高斯特征**：**73.4%** 的秒内中间价完全不变（即使剔除 4.5% 无报价更新秒仍达 71.4%），1s 超额峰度高达 **154**！实测 $\kappa(1\text{s}) = 0.292\text{ bps}$（仅高斯理论值的 0.43 倍），$\kappa(12\text{s}) = 1.880\text{ bps}$（比值升至 0.80）。

| 市场状态 | $\kappa(1\text{s})$ (bps) | $\kappa(4\text{s})$ (bps) | $\kappa(12\text{s})$ (bps) | 12s→1s 降幅 |
| :--- | ---: | ---: | ---: | ---: |
| Range-bound（高斯分态校准） | 0.504 | 1.009 | 1.748 | −71.1% |
| Trending（高斯分态校准） | 1.455 | 2.910 | 5.041 | −71.1% |
| **经验分布实测（Pooled Empirical）** | **0.292** | 未报告 | **1.880** | **−84.5%** |

### 3.2 盈亏平衡半价差（Table IV, $h=12\text{s}$, $\eta=0$, bps）与临界筛选率

| 知情占比 $\theta$ | 朴素法则 $\frac{\theta}{1-\theta}\sigma\sqrt{12}$ | 参与约束高斯解 | 参与约束经验分布解 | 12s→1s 经验半价差降幅 (震荡态) |
| ---: | ---: | ---: | ---: | ---: |
| 0.10 | 0.33 | 0.24 | 0.19 | ~85% |
| 0.25 | 0.98 | 0.60 | 0.51 | 未单独报告 |
| 0.50 | 2.95 | 1.29 | 1.15 | 0.922 → 0.180 bps（趋势 2.747→0.593） |
| 0.75 | 8.84 | 2.26 | 2.24 | 未单独报告 |
| 0.90 | 26.53 | 3.36 | 3.82 | ~73% |

**核心定量结论**：
1. 朴素线性法则高估所需半价差 **1.7 倍**（$\theta=0.10$）至 **7 倍**（$\theta=0.90$），因为忽略了知情者在 $|Z_h| \le s$ 时的参与截断。
2. **12s 匹敌 1s 的临界筛选率**：低毒性极限下经验分布要求 **$\eta_{\text{crit}} = 84.5\%$**（比高斯基准 71.1% 高 **13.3 个百分点**，其中 3 pp 来自 1s 正自相关、10 pp 来自零点原子与肥尾形状！）；在 $\theta \le \nu(60\text{s}) = 0.257$ 区间内稳定在 **84.5%–85.2%**，在 $\theta = \nu(1\text{s}) = 0.706$ 处达 **87.8%**（与高斯曲线在 $\theta \approx 0.78$ 交叉）。
3. **同速筛选溢价**：在 $\theta = \nu(1\text{s})$ 时，1s 无筛选半价差为 **0.454 bps**（仍为 Binance 0.027 bps 的 10 倍以上）；筛选 25% 知情流可收窄 **0.084 bps**，筛选 75% 可收窄 **0.302 bps**。

### 3.3 陈旧度弹性 IV 回归与趋势市单边摘桃子（Table III & Table V）

- **Table III 陈旧度弹性**：基准价格偏移 IV 弹性 $\beta = \mathbf{0.448}^{***}$（SE 0.054，F = 3,046；OLS 低估为 0.219）；趋势态 **0.595** vs 震荡态 **0.408**（接近纯扩散理论值 0.50）。v3 池交易前偏离 IV 弹性 **0.318**（OLS 甚至因内生性偏误呈负值 **−0.059**！）。
- **Table V 趋势市方向性回归（318,822 笔趋势成交，$w_j = q_j \text{sign}(\hat\mu_{t_j})$）**：
  - **有效价差缺口 $2\lambda$** = **−11.09 bps**（SE 0.203, $t = -27.3$, 循环平移安慰剂检验 $p < 0.002$）；四池符号完全一致：v3 1bp **−7.6 bps**、v3 5bp **−11.3 bps**、v2 30bp **−60.9 bps**、v3 30bp **−69.4 bps**。
  - 成交前 12s 基准顺向变动缺口 **+7.19 bps**，而成交后 5s markout 缺口仅 **−0.06 bps（不显著）**——证实**陈旧报价亏损在成交瞬间的执行价格中一次性兑现**，而非后续延续！
- **Lead-Lag 因果验证**：v3 1bp 池在同一 12s slot 内吸收 Binance 涨跌幅的 **60%**、1 分钟内吸收 **96%**，反向领先系数仅 **0.007**（SE 0.006，不显著）。

### 3.4 审计警示与模型边界

1. **毒性参数 $\theta$ 不可点识别**：保留游程的循环旋转零假设下，12s 批次净额残差超额值仅为 **−0.007**（几乎完全被订单拆分自相关解释！），因此切勿把 VPIN 或短期成交流失衡直接当作 $\theta$ 的无偏估计。
2. **静态外生流量与零重置假设**：模型固定潜在流量到达率、假设每次成交后报价无成本瞬间重置至最新参考价、且忽略 AMM 曲率与有限订单规模冲击（LVR 差异）。
3. **非链上迁移提示**：实证基于以太坊 12s 出块 vs Binance 1s 快照；在连续撮合 LOB 交易所中，“暴露期 $h$”对应的是**撤单/改价端到端延迟 + 交易所撮合批处理窗口**。
4. **Markout 符号检验失真警告（Fig. 1B）**：论文证实“正 5s markout 成交占比”在所有池中恒居 0.34–0.40（因 19–34% 恰好为 0），完全受对称扩散主导，**不能用作订单流毒性指标**。

## 4. 跨交易台迁移与落地评估

- **`hft_maker`（原生极高价值，定价与风控框架）**：
  - 直接提供做市商**报价宽度下界与延迟 ROI 定量公式**：若做市系统往返延迟降低使报价暴露期从 $h_P$ 压缩至 $h_0$，则提速的等价价值就是能用 $\eta_{\text{crit}} = 1 - A_{h_0}(s_0)/A_{h_P}(s_0)$ 的知情流筛选率换算；在非高斯高零点原子、肥尾市场（国内期货主力合约、加密永续）中，**绝对不能用 $\sigma\sqrt{h}$ 高斯公式估价延迟价值**，必须使用实盘经验 $A_h(s)$ 截断分布！
  - **Proposition 16 工程铁律**：做市定价的 alpha 信号（可预测短期漂移）应优先**用于平移报价中心（reservation price recentering）**，而不是对称加宽报价（对称加宽会错失双边良性成交）。
- **`Futures`（国内期货市场，可直接用于分钟/日内策略与执行风控）**：
  - **可直接使用（`direct`）**：① **实盘 500ms 快照/1s 价差校准**：直接用国内期货外生参照（如外盘伦铜/美原油/SGX A50 或主力合约引领次主力/期权定价）计算经验截断损失 $A_h(s)$，为做市/挂单执行设定动态价差与跨市场陈旧报价撤单阈值；② **日频/分钟级执行 TCA 审计**：抛弃被扩散淹没的“markout 符号占比”，改用**顺势 vs 逆势有效价差缺口（`ES` gap）**审计被动挂单是否遭遇跨期/跨品种陈旧定价 pick-off。
  - **无需 L3 逐笔**：全部测度仅需 1s/500ms 最优买卖中间价与成交价即可完整复现。
- **`Ashare_LFT`（A 股权益与 ETF）**：
  - 虽不做链上/超高频做市，但在 **ETF 做市、IOPV 折溢价套利报价、以及大单被动挂单执行**中高度适用：当板块指数/期货领先成分股变动时，成分股静态限价单等价于“暴露期 $h$ 的陈旧期权”，必须按 Proposition 16 根据指数领先信号及时平移挂单价（或撤单），防止趋势市被量化 taker 顺势摘桃子。
