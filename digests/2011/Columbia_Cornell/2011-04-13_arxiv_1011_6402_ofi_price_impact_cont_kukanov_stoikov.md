---
schema_version: '2.0'
doc_id: arxiv_1011_6402
title: The price impact of order book events
source_type: academic_paper
institution: Columbia_Cornell
institution_type: academic
source_channel: arXiv
series: q-fin.TR
authors:
- Rama Cont
- Arseniy Kukanov
- Sasha Stoikov
report_date: '2011-04-13'
year: '2011'
publish_date: '2011-04-13'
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
migration_matrix:
  cn_equity: approx_500ms
  futures_commodity: approx_500ms
  futures_index: approx_500ms
  futures_treasury: approx_500ms
  etf_lof: approx_500ms
  convertible_bond: approx_500ms
  options: adapt_needed
research_domain: microstructure_execution
strategy_tracks:
- hft_market_making_lob
- optimal_execution_tca
economic_l1:
- liquidity_microstructure
economic_l2:
- order_flow_ofi_trade
- spread_impact_exec
input_freq: snapshot_500ms
holding_horizon: ultra_hft_sec
data_tiers:
- l2_orderbook_snapshot
- l3_tick_order_trade
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- arXiv:1011.6402v3
source_url: https://arxiv.org/abs/1011.6402
digest_rel_path: digests/2011/Columbia_Cornell/2011-04-13_arxiv_1011_6402_ofi_price_impact_cont_kukanov_stoikov.md
abstract: 基于 2010 年 4 月（21 个交易日）50 只随机抽取的标普 500 成分股 NYSE TAQ Level-1 报价与成交数据，提出最优买卖档订单流不平衡（OFI）指标，统一刻画限价单、市价单与撤单对买一/卖一队列净供给需求的边际贡献。10 秒网格半小时回归显示，中间价变动与同期 OFI 呈强线性关系，平均 R^2=65%、β 显著率 97%（平均 t=11.47），且明显优于成交不平衡 TI（R^2=32%）；同时证明价格冲击系数 β 与平均市场深度 AD 成反比（λ 均值 0.98，R^2=74%），并用中心极限定理缩放推导指出成交量“平方根冲击定律”在统计上可作为 OFI 聚合的噪声化副产品。
---

# The price impact of order book events

## 1. 元数据与来源说明

| 字段 | 内容 |
| :--- | :--- |
| **原文标题** | The price impact of order book events |
| **作者** | Rama Cont, Arseniy Kukanov, Sasha Stoikov |
| **机构** | Columbia University / Cornell University（`Columbia_Cornell`） |
| **版本与日期** | `arXiv:1011.6402v3 [q-fin.TR]`，2011-04-13（封面日期 March 2011；首次提交 2010-11） |
| **原文链接** | [https://arxiv.org/abs/1011.6402](https://arxiv.org/abs/1011.6402) |
| **本地归档** | [1011.6402_OFI_Price_Impact_Cont_Kukanov_Stoikov_2010.pdf](file:///home/xav/project/Research_KB/raw_sources/github/arxiv_pdfs/1011.6402_OFI_Price_Impact_Cont_Kukanov_Stoikov_2010.pdf)（26 页） |
| **核验方式** | `pdftotext -layout` 全文提取 + 第 4 页公式视觉核验（`page_image`） |

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 数据预处理与样本口径（Section 3.1 & Appendix A）
- **标的与时间**：2010 年 4 月（21 个交易日），从 S&P 500 成分股中随机抽取 50 只美股（均值：股价 $51.75、日成交量 7,512,376 股、日最优报价更新 223,232 次、日成交 4,552 笔、价差 2 美分、最优档平均深度 227 股，见 Table 1）。报价更新次数与成交笔数之比约为 **40:1**。
- **NBBO 构建与过滤**：保留 `9:30 am – 4:00 pm` 记录；过滤非正价量、异常报价模式 `quote mode ∉ {4, 7, 9, 11, 13, 14, 15, 19, 20, 27, 28}`、成交修正标识 `≤ 2` 及异常成交条件 `∉ {"O","Z","B","T","L","G","W","J","K"}`；跨交易所聚合合成 NBBO；剔除每只股票价差高于自身 95% 分位数的 5% 极端报价。
- **买卖方向推断（Quote Test）**：仅匹配价差外成交（成交价 $\ge$ NBBO ask 判为主动买，成交价 $\le$ NBBO bid 判为主动卖），时间戳落在 `[quote timestamp, quote timestamp + 1s]` 内并匹配最早报价。
- **时间网格**：均匀网格 $\Delta t = t_k - t_{k-1} = 10$ 秒；按每半小时子样本 $[T_i, T_{i+1}]$ 独立估计回归参数（每只股票 273 个半小时子样本，每个子样本约 180 个 10 秒观测点）。采用 White 异方差一致标准误计算 $t$ 统计量，表 3 深度回归采用 Newey-West 标准误。

### 2.2 最优档订单流不平衡（OFI）定义（Section 2.1）
记第 $n$ 次最优档报价状态为 $(P_n^B, q_n^B, P_n^A, q_n^A)$，单次事件对买卖一队列净供需的贡献为：

$$
e_n = \mathbf{1}_{\{P_n^B \ge P_{n-1}^B\}} q_n^B - \mathbf{1}_{\{P_n^B \le P_{n-1}^B\}} q_{n-1}^B - \mathbf{1}_{\{P_n^A \le P_{n-1}^A\}} q_n^A + \mathbf{1}_{\{P_n^A \ge P_{n-1}^A\}} q_{n-1}^A
$$

> **核验说明**：原文第 4 页文字解释中写有“If $P^B$ decreases, we let $e_n = q_{n-1}^B$”（漏掉负号，属行文笔误），而上方展示公式（经第 4 页 `page_image` 复核）正确为 $-\mathbf{1}_{\{P_n^B \le P_{n-1}^B\}} q_{n-1}^B$，即 $-q_{n-1}^B$。

在时间区间 $[t_{k-1}, t_k]$ 内聚合事件贡献得到 OFI，并将中间价变动以最小变动价位 $\delta$（美股为 1 美分）标准化：

$$
\mathrm{OFI}_k = \sum_{n=N(t_{k-1})+1}^{N(t_k)} e_n, \qquad \Delta P_k = \frac{P_k - P_{k-1}}{\delta}
$$

在风格化订单簿模型（假设买一/卖一以外各价位深度恒为 $D$、限价单与撤单仅发生在最优档）下，按订单类型分组等价于 $\mathrm{OFI} = L^b - C^b - M^s - L^s + C^s + M^b$，从而给出无参数线性关系（Eq. 1）：

$$
\Delta P = \frac{\mathrm{OFI}}{2D} + \epsilon
$$

核心经济学含义：**同规模的主动卖单（$M^s$）与买单撤单（$C^b$）对最优买盘队列变动及瞬时价格冲击完全等价**。

### 2.3 实证价格冲击与深度反比模型（Section 2.3 & 3.2）
1. **线性与二次项冲击回归**（Eq. 4 & Table 2）：
   $$\Delta P_k = \hat{\alpha}_i + \hat{\beta}_i \mathrm{OFI}_k + \hat{\epsilon}_k, \qquad \Delta P_k = \hat{\alpha}_{Q,i} + \hat{\beta}_{Q,i} \mathrm{OFI}_k + \hat{\gamma}_{Q,i} \mathrm{OFI}_k |\mathrm{OFI}_k| + \hat{\epsilon}_{Q,k}$$
   - 50 只股票均值（Table 2）：$\bar{\hat{\alpha}} = 0.0002$（$t=-0.02$，显著率仅 6%）、$\bar{\hat{\beta}} = 0.0398$（$t=11.47$，显著率 **97%**）、平均 **$R^2 = 65\%$**（范围：CME 35% 至 BAC 79%）。
   - 加入非线性二次项后，平均 $R^2$ 仅从 65% 微升至 **68%**，$\hat{\gamma}_Q$ 显著率仅 9%（$t=-0.28$）。
   - **内生性稳健性检验（Footnote 3）**：剔除所有导致价格变动的事件后重新回归，$R^2$ 仍维持在 **35%–60%** 区间。
2. **价格冲击系数与市场深度关系**（Eq. 3, 5, 6 & Table 3）：
   定义半小时平均市场深度：
   $$AD_i = \frac{1}{2(N(T_i) - N(T_{i-1}) - 1)} \sum_{n=N(T_{i-1})+1}^{N(T_i)} (q_n^B + q_n^A)$$
   估计对数线性模型与幂律反比模型：
   $$\log \hat{\beta}_i = \hat{\alpha}_{L,i} - \hat{\lambda} \log AD_i + \hat{\epsilon}_{L,i}, \qquad \hat{\beta}_i = \hat{\alpha}_{M,i} + \frac{\hat{c}}{AD_i^{\hat{\lambda}}} + \hat{\epsilon}_{M,i}$$
   - 50 只股票均值（Table 3）：$\bar{\hat{c}} = 0.45$（$t=20.74$）、$\bar{\hat{\lambda}} = 0.98$（$t=29.53$，50 只股票中 **35 只无法拒绝 $\lambda=1$**）、对数线性 $R^2 = 74\%$、$\mathrm{corr}[\hat{\beta}, \hat{c}/AD^{\hat{\lambda}}]^2 = 75\%$、受限模型（$\lambda=1$）$\mathrm{corr}[\hat{\beta}, \hat{c}/AD]^2 = 75\%$。
   - **异常值**：价差宽、深度薄的 3 只股票拟合较差（APOL $R^2=2\%$、CME $R^2=2\%$、AZO $R^2=13\%$），作者归因于隐藏单及深档位深度主导冲击。
3. **日内季节性分解（Section 3.3, Eq. 7, Fig. 5–6）**：
   $$\mathrm{var}[\Delta P_k]_i = \beta_i^2 \mathrm{var}[\mathrm{OFI}_k]_i + \mathrm{var}[\epsilon_k]_i$$
   开盘附近深度约为全天均值的一半，导致冲击系数 $\hat{\beta}_i$ 约为全天均值的 2 倍（约是收盘时的 **5 倍**）；尾盘 $\mathrm{var}[\mathrm{OFI}_k]$ 飙升但被极低的 $\hat{\beta}_i$ 抵消，从而仅凭可观测的深度与 OFI 即可解释日内波动率“开盘高、尾盘低”形态。

### 2.4 OFI 对比成交不平衡（TI）与成交量平方根缩放推导（Section 4）
- **成交不平衡 TI**（Eq. 8a–8c & Table 4 Panel A，10s 中间价变动）：
  - 仅用 $\mathrm{OFI}_k$：平均 $R^2 = 65\%$，$t(\hat{\beta}) = 11.47$，显著率 97%，$F = 429$。
  - 仅用 $\mathrm{TI}_k = \sum (b_n - s_n)$：平均 $R^2 = 32\%$，$t(\hat{\beta}_T) = 4.18$，显著率 81%，$F = 103$。
  - 双变量联合回归 $\Delta P_k = \hat{\alpha}_{D,i} + \hat{\theta}_{O,i}\mathrm{OFI}_k + \hat{\theta}_{T,i}\mathrm{TI}_k + \hat{\epsilon}_{D,k}$：平均 $R^2 = 67\%$，$t(\hat{\theta}_O) = 8.49$（显著率 **95%**），而 $t(\hat{\theta}_T)$ 骤降至 **1.16**（显著率仅 **31%**）。
  - 成交价序列检验（Table 4 Panel B，按成交笔数 $L=2,5,10$）：OFI 的 $R^2$ 分别为 **14%、38%、51%**，TI 仅 **1%、8%、13%**；联合回归中 TI 几乎完全失去显著性（$L=5,10$ 时显著率均仅 9%）。
- **Proposition 1（平方根冲击定律推导，Eq. 9–14）**：假设事件到达率 $N(T)/T \to \Lambda$、$e_i$ 独立同分布且方差为 $\sigma^2$、成交量 $w_i$ 均值 $\mu\pi$（$\pi$ 为成交占比，$\mu$ 为平均单笔成交量），则随 $T \to \infty$：
  $$\frac{\sqrt{\mu\pi}\,\mathrm{OFI}(T)}{\sigma\sqrt{VOL(T)}} \Rightarrow \xi \sim \mathcal{N}(0,1) \implies \Delta P_k = \theta_k \sqrt{VOL_k} + \epsilon_k, \quad \theta_k = \beta_i \xi_k \frac{\sigma}{\sqrt{\mu\pi}}$$
  实证（Table 5，Eq. 17a–17c）：对数回归估计的经验指数 $\hat{H}_i$ 均值为 **0.18**（标准差 0.18，普遍小于 0.5）；单变量 $|OFI|$ 平均 $R^2 = 58\%$ vs $VOL^{\hat{H}_i}$ 仅 **23%**；双变量回归平均 $R^2 = 61\%$，$t(\hat{\phi}_O)=8.3$（97% 显著） vs $t(\hat{\phi}_V)=2.3$（67% 显著）。表明成交量本身并非价格波动的直接驱动力，其平方根关系是聚合噪声化的缩放假象。

---

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)
- 原模型面向 10 秒级瞬时价格解释（非直接跨日预测 Alpha），但可在日内聚合构造中频微结构因子：**日度/尾盘 OFI 累加值**、**深度归一化 OFI**（$\mathrm{OFI} / AD$）以及**单位 OFI 价格冲击斜率 $\hat{\beta}_{\text{daily}}$**（衡量知情交易与流动性脆弱性）。
- 受限于 A 股 T+1 与无融券对冲成本，直接使用 10 秒级同期关系无法作为独立选股 Alpha；适合作为日度换手率/Amihud 非流动性的高频替代因子或**执行时机过滤器**（如 TWAP/VWAP 拆单窗口内的短期逆向/顺向压力监控）。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)
- **可直接用于分钟/日频 CTA**：将单日或 1m/5m 周期的 $\mathrm{OFI}/AD$ 与 $\hat{\beta}_i$ 序列滚动聚合，构建趋势确认与拥挤度/流动性冲击状态变量；在国债期货（TF/T/TL）及高流动性股指期货（IF/IH/IC/IM）上，由于最优档挂单厚、价差多为 1 tick（符合本文“窄价差、大深度”假设，如 BAC/M/MRK），线性度预计极高。
- **可用 500ms 五档快照近似替代 L3**：**本文 OFI 公式本身仅依赖 Level-1 $(P_n^B, q_n^B, P_n^A, q_n^A)$ 快照差分！** 国内期货ctp 500ms 快照（及 A 股 L2 3s 快照）可**直接按 $e_n$ 公式近似计算**，无需逐笔委托明细。注意：两次 500ms 快照之间若发生多次价位跳动或“先撤后补”，会引入类似 TAQ 秒级对齐的离散化与净抵消误差，因此在高波动开盘段应缩短窗口聚合或结合成交量变化校验。
- **依赖逐笔委托无法直接复现**：若要严格拆解 $OFI = L^b - C^b - M^s - L^s + C^s + M^b$ 中的**纯限价新增 vs 撤单 vs 主动成交贡献**（如检验撤单与市价单冲击权重是否相等、识别幌骗撤单），则依赖逐笔委托/成交明细（L3），在仅提供快照的国内商品/股指期货上无法直接复现。

### 3.3 高频做市/执行 (`hft_maker`)
- **状态变量**：即时累积 $\mathrm{OFI}(t-\Delta t, t)$、滚动平均深度 $AD_i$、瞬时冲击系数估计 $\hat{\beta}_i = \hat{c}/AD_i$。
- **报价与风控映射**：
  1. **微观公平价修正（Micro-price / Drift 注入）**：在库存优化框架中将期望短期漂移项设为 $\mu_t \propto \hat{\beta}_i \cdot \mathrm{OFI}_{\text{EWMA}}(t)$，当买盘 OFI 剧增（含卖一撤单激增）时提前上移挂单中枢，降低被扫单后的逆向选择损失。
  2. **撤单与延迟防逆向选择**：在 1 tick 价差合约上，一旦对手盘队列出现快速负向 $e_n$（买一队列骤减/卖一大幅增厚），即便尚未发生大额成交，也应立即触发己方被动买单撤单保护。
  3. **库存与日内深度自适应**：根据 $\hat{\beta}_i \approx \hat{c}/AD_i$ 在开盘低深度时段自动放大报价半价差或下调最大挂单量，规避 5 倍于尾盘的单位流量冲击风险。

### 3.4 可直接落地的候选因子/信号表达式清单
1. `ofi_l1_sum(w)`: $\sum_{n \in w} \left(\mathbf{1}_{P_n^B \ge P_{n-1}^B} q_n^B - \mathbf{1}_{P_n^B \le P_{n-1}^B} q_{n-1}^B - \mathbf{1}_{P_n^A \le P_{n-1}^A} q_n^A + \mathbf{1}_{P_n^A \ge P_{n-1}^A} q_{n-1}^A\right)$
2. `ofi_l1_norm(w)`: `ofi_l1_sum(w) / (0.5 * mean(q_n^B + q_n^A))`（消除日内与跨品种深度量纲差异）
3. `kyle_beta_ofi(T)`: $\mathrm{OLS\_slope}(\Delta P_k / \delta \sim \mathrm{OFI}_k)$（滚动半小时或日内估计的订单流价格弹性/非流动性因子）
4. `ti_baseline(w)`: $\sum_{n \in w} (b_n - s_n)$（用于与 OFI 残差正交，剥离纯被动挂撤单信息 $\mathrm{OFI}_{\perp} = \mathrm{OFI} - \hat{\gamma}\mathrm{TI}$）
