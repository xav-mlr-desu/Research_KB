---
schema_version: '2.0'
doc_id: arxiv_0904_0900
title: 'The price impact of order book events: market orders, limit orders and cancellations'
source_type: academic_paper
institution: CFM_Paris
institution_type: buy_side_quant
source_channel: arXiv q-fin.TR
series: CFM Microstructure
authors:
- Zoltán Eisler
- Jean-Philippe Bouchaud
- Julien Kockelkoren
report_date: '2009-04-06'
year: '2009'
publish_date: '2010-09-17'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
applicable_assets:
- equity
- futures_index
- futures_commodity
- futures_treasury
- etf_lof
migration_matrix:
  cn_equity: approx_500ms
  futures_commodity: approx_500ms
  futures_index: approx_500ms
  futures_treasury: approx_500ms
  etf_lof: approx_500ms
  convertible_bond: adapt_needed
  options: adapt_needed
research_domain: microstructure_execution
strategy_tracks:
- hft_market_making_lob
- optimal_execution_tca
economic_l1:
- liquidity_microstructure
economic_l2:
- order_flow_ofi_trade
- lob_imbalance_depth
- spread_impact_exec
input_freq: tick_l3
holding_horizon: ultra_hft_sec
data_tiers:
- l3_tick_order_trade
- l2_orderbook_snapshot
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- arXiv:0904.0900v3
source_url: https://arxiv.org/abs/0904.0900
digest_rel_path: digests/2009/CFM_Paris/2009-04-06_arxiv_0904_0900_price_impact_order_book_events.md
abstract: 基于NASDAQ 2008年53个交易日高频限价订单簿逐笔事件数据，将最优买卖价上的事件统一划分为6类（是否改价的市价单 MO^0/MO'、限价单 LO^0/LO'、撤单 CA^0/CA'），系统刻画事件符号与挂单侧的长短程相关性及响应函数，提出大价差（large tick）永久恒定冲击模型与小价差（small tick）历史依赖缺口波动VAR模型，将单事件价格冲击分解为直接跳跃、未来事件流诱导与未来盘口间隙压缩三部分，并扩展至买卖价差均值回归动力学。
---

# 订单簿事件的价格冲击：市价单、限价单与撤单

## 1. 元数据与来源说明

- **论文标题**: *The price impact of order book events: market orders, limit orders and cancellations*
- **作者**: Zoltán Eisler, Jean-Philippe Bouchaud, Julien Kockelkoren（Capital Fund Management, Paris, France）
- **机构**: `CFM_Paris`（买方量化研究机构 `buy_side_quant`）
- **日期口径说明**: PDF 首页标注 `arXiv:0904.0900v3 [q-fin.TR] 17 Sep 2010`，PDF 元数据 `CreationDate` 为 `2009-04-06`（对应 v1 首次提交月份 2009-04）；首页抬头 `(Dated: October 23, 2018)` 及 `ModDate: 2018-10-24` 系 arXiv 重新编译 LaTeX 生成。本卡片取 `report_date: "2009-04-06"`、`year: "2009"`、`publish_date: "2010-09-17"`。
- **来源链接**: [https://arxiv.org/abs/0904.0900](https://arxiv.org/abs/0904.0900)
- **原始文件与验证**: `Research_KB/raw_sources/github/arxiv_pdfs/0904.0900_Price_Impact_Order_Book_Events_Eisler_Bouchaud_2009.pdf`（31 页）；全文经 `pdftotext -layout` 提取并针对关键公式与表格页（pp. 15, 18, 21–22）逐页图像核验。
- **数据样本核验备注**: 正文 Sec. 3 称“随机选取 14 只 NASDAQ 流动股票，区间 03/03/2008 – 19/05/2008，共 53 个交易日，仅取常规时段 9:30–16:00，最小报价单位 tick = 0.01 USD”；但 **Table II 实际列出 13 只股票**（大价差组 7 只：AMAT, CMCSA, CSCO, DELL, INTC, MSFT, ORCL；小价差组 6 只：AAPL, AMZN, APOL, COST, ESRX, GILD）。此外，Table II 图注末句误称“最后一列为总事件数”，实际表格最后一列为平均事件间隔 `time/event (sec)`。正文亦声明主要结论在 CME 期货、美国国债与伦交所股票上得到验证（但未展示对应图表）。

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 六类事件定义、双符号系统与间隙（Table I & Eq. 11）

论文以**事件时间**（最优买/卖价或对应挂单量发生的每次变化）为单位，将同一方向、1 毫秒内成交的多笔交易合并为同一笔市价单，并移除约 0.3% 的可成交限价单（crossing limit orders）。事件按类型 $\pi_t$ 划分为 6 类（上标 $'$ 表示改变最优报价，上标 $0$ 表示未改变最优报价）：

| 类型 $\pi$ | 定义 | 事件符号 $\epsilon_t$ | 间隙 $\Delta_{\pi,\epsilon}$ |
| :--- | :--- | :--- | :--- |
| $\text{MO}^0$ | 市价单，成交量 $<$ 最优档挂单量 | 买 $+1$ / 卖 $-1$ | $0$ |
| $\text{MO}'$ | 市价单，成交量 $\ge$ 最优档挂单量（吃光档位） | 买 $+1$ / 卖 $-1$ | 卖一后首档间隙一半（$\epsilon=1$）或买一后首档间隙一半（$\epsilon=-1$） |
| $\text{CA}^0$ | 最优档部分撤单 | 买侧撤单 $-1$ / 卖侧撤单 $+1$ | $0$ |
| $\text{LO}^0$ | 当前买一/卖一处新增限价单 | 买 $+1$ / 卖 $-1$ | $0$ |
| $\text{CA}'$ | 最优档全部撤空 | 买侧撤单 $-1$ / 卖侧撤单 $+1$ | 卖一后首档间隙一半（$\epsilon=1$）或买一后首档间隙一半（$\epsilon=-1$） |
| $\text{LO}'$ | 价差内新增改价限价单 | 买 $+1$ / 卖 $-1$ | 新挂单与此前同侧最优报价距离的一半 |

同时定义事件所在盘口侧别 $s_t \in \{-1, +1\}$（买侧 $-1$，卖侧 $+1$，Eq. 11）：

$$
s_t = \begin{cases} \epsilon_t, & \pi_t \in \{\text{MO}^0, \text{MO}', \text{CA}^0, \text{CA}'\} \\ -\epsilon_t, & \pi_t \in \{\text{LO}^0, \text{LO}'\} \end{cases}
$$

**核心经验事实（Fig. 2, Sec. 4.1）**：
- 全体事件的符号自相关 $\langle \epsilon_{t+\ell}\epsilon_t \rangle$ 是**短记忆**的（在 10–100 个事件，约 10 秒内衰减为零），原因在于同侧限价单与市价单/撤单的长期相关性相互抵消，从而维持价格弱可预测性与统计效率。
- 挂单侧自相关 $\langle s_{t+\ell} s_t \rangle$ 呈**长记忆幂律衰减** $\ell^{-\gamma}$，图中参考斜率为 $\gamma \approx 0.7$。这表明买方拆单不仅吸引同向市价单，也吸引买侧的补偿性限价单挂入与撤单。

### 2.2 仅市价单瞬态冲击回顾与 Hasbrouck VAR 关系（Sec. 2）

若仅观察市价单（$\xi_t = \epsilon_t v_t^\theta$），瞬态冲击传播子（propagator）模型为（Eq. 1–3）：

$$
p_t = \sum_{t'<t} G(t-t')\epsilon_{t'}v_{t'}^\theta + n_{t'} + p_{-\infty}, \qquad R(\ell) = \langle (p_{t+\ell}-p_t)\xi_t \rangle
$$

$$
R(\ell) = \sum_{0<n\le \ell} G(n)C(\ell-n) + \sum_{n>\ell} G(n)C(n-\ell) - \sum_{n>0} G(n)C(n)
$$

若符号自相关 $C(\ell)\sim \ell^{-\gamma}$（$\gamma < 1$），则使价格长期扩散必需 $G(\ell)\sim \ell^{-\beta}$ 且 $\beta = (1-\gamma)/2$。但仅含交易的定常 $G(\ell)$ 存在两大缺陷：一是忽略冲击波动，在无外生噪声 $n_t=0$ 时仅能解释约 $2/3$ 的长期价格方差 $D(\ell)/\ell$（Fig. 1）；二是未观测的限价单/撤单会通过线性滤波 $\Xi$ “修饰”（dress）有效传播子 $G(\ell)=G_1(\ell)+\sum_{0<\ell'\le\ell}G_2(\ell')\Xi(\ell-\ell')$（Eq. 9）。其与 Hasbrouck (1991) VAR（Eq. 10）的关系在于因果设定 $B_{rr}(\ell)\equiv 0$ 且 $G(\ell)=\sum_{0\le\ell'<\ell}B_{xr}(\ell')$。

### 2.3 多事件相关函数、响应函数与临时冲击模型（Sec. 4–5）

定义归一化有符号互相关函数 $C_{\pi_1,\pi_2}(\ell)$、无符号超额概率 $\Pi_{\pi_1,\pi_2}(\ell)$ 与条件价格响应函数 $R_\pi(\ell)$（Eq. 13–15）：

$$
C_{\pi_1,\pi_2}(\ell) = \frac{\langle I(\pi_t=\pi_1)\epsilon_t I(\pi_{t+\ell}=\pi_2)\epsilon_{t+\ell} \rangle}{P(\pi_1)P(\pi_2)}
$$

$$
\Pi_{\pi_1,\pi_2}(\ell) = \frac{P(\pi_{t+\ell}=\pi_2 \mid \pi_t=\pi_1)}{P(\pi_2)} - 1 = \frac{\langle I(\pi_t=\pi_1)I(\pi_{t+\ell}=\pi_2)\rangle}{P(\pi_1)P(\pi_2)} - 1
$$

$$
R_\pi(\ell) = \langle (p_{t+\ell}-p_t)\epsilon_t \mid \pi_t=\pi \rangle
$$

在扩展的多事件瞬态冲击模型 $p_t = \sum_{t'<t} G_{\pi_{t'}}(t-t')\epsilon_{t'} + p_{-\infty}$（Eq. 16）下，可通过矩阵求逆（截断长度 $L=1000$，精确至 $\ell \sim 300$）反解各事件裸传播子 $G_\pi(\ell)$（Eq. 17–19）：

$$
R_{\pi_1}(\ell) = \sum_{\pi_2}\sum_{n=0}^{\infty} A_{\ell,n}^{\pi_1,\pi_2} G_{\pi_2}(n), \qquad A_{\ell,n}^{\pi_1,\pi_2} = P(\pi_2)\begin{cases} C_{\pi_1,\pi_2}(\ell-n) - C_{\pi_2,\pi_1}(n), & 0 < n \le \ell \le L \\ C_{\pi_2,\pi_1}(n-\ell) - C_{\pi_2,\pi_1}(n), & 0 < \ell < n \le L \end{cases}
$$

**经验发现（Fig. 8 & Fig. 9）**：
- 即使纳入全部 6 类最优档事件，硬求逆得到的 $G_\pi(\ell)$ 仍显式依赖滞后 $\ell$（尤其对小价差股），且不立即改价的 $\text{MO}^0$ 在更长滞后仍推升价格。
- 用反解的 $G_\pi$ 计算价格扩散方差 $D(\ell)=\langle(p_{t+\ell}-p_t)^2\rangle$（Eq. 20）时，小价差股吻合尚可，但**大价差股拟合极差**——根源在于 Eq. (20) 的无穷正项求和放大了 $G_\pi$ 反演中的微弱数值伪影。

### 2.4 恒定永久冲击模型（Sec. 6，适用大价差股）

中间价变动具有精确恒等式 $p_{t+\ell} = p_t + \sum_{t\le t'<t+\ell}\epsilon_{t'}\Delta_{\pi_{t'},\epsilon_{t'},t'}$（Eq. 21）。定义条件实现平均缺口（mean realized gap，Eq. 22）：

$$
\Delta_\pi^{\mathrm{R}} = \langle \Delta_{\pi_t,\epsilon_t,t} \mid \pi_t = \pi \rangle
$$

用 $\Delta_\pi^{\mathrm{R}}$ 替换时变缺口得到恒定永久冲击近似（Eq. 23–24, 26）：

$$
p_{t+\ell} = p_t + \sum_{t\le t'<t+\ell} \Delta_{\pi_{t'}}^{\mathrm{R}}\epsilon_{t'}, \qquad R_\pi(\ell) = \sum_{0\le t'<\ell}\sum_{\pi_1} \Delta_{\pi_1}^{\mathrm{R}} P(\pi_1) C_{\pi,\pi_1}(t')
$$

$$
D(\ell) \approx \sum_{0\le t',t''<\ell}\sum_{\pi_1,\pi_2} P(\pi_1)P(\pi_2)C_{\pi_1,\pi_2}(t'-t'')\Delta_{\pi_1}^{\mathrm{R}}\Delta_{\pi_2}^{\mathrm{R}}
$$

**核心发现（Table III, Figs. 9–11）**：
- 对**大价差股**（平均价差 1.08–1.12 ticks，改价事件总概率约 3%），恒定缺口模型对 $R_\pi(\ell)$（$\text{CA}'$ 因占比 $<0.2\%$ 外几乎全吻合）和 $D(\ell)/\ell$ 的拟合**视觉上近乎完美**。
- 对**小价差股**，条件实现缺口 $2\Delta_{\text{MO}'}^{\mathrm{R}}$ 显著大于无条件盘口平均首档缺口 $2\langle\Delta_{\text{MO}'}\rangle$（例如 AAPL 1.31 vs 1.14；AMZN 1.51 vs 1.17；APOL 1.76 vs 1.42；COST 1.35 vs 1.15；ESRX 1.85 vs 1.45 ticks），反映出后档大缺口会**诱导**市价单加速吃单或卖方抢先撤单。

### 2.5 小价差股核心模型：历史依赖缺口波动 VAR（Sec. 7）

为刻画小价差股的缺口波动与历史依赖，作者建立两组 $3\times 6$ 矩阵核的线性 VAR 回归（Eq. 27–28），目标仅针对改价事件 $\pi \in \{\text{MO}', \text{CA}', \text{LO}'\}$：

$$
\Delta_{\pi,\epsilon_t,t} I(\pi_t=\pi)\epsilon_t = \sum_{t'<t}\sum_{\pi_1} K_{\pi_1,\pi}(t-t') I(\pi_{t'}=\pi_1)\epsilon_{t'} + \eta_{\pi_1,t}
$$

$$
\Delta_\pi^{\mathrm{R}} I(\pi_t=\pi)\epsilon_t = \sum_{t'<t}\sum_{\pi_1} \tilde{K}_{\pi_1,\pi}(t-t') I(\pi_{t'}=\pi_1)\epsilon_{t'} + \tilde{\eta}_{\pi_1,t}
$$

（注：原文 Eq. (27)–(28) 噪声项下标印刷作 $\pi_1$。）通过与有符号事件相关函数内积求解线性方程组标定 $K$ 与 $\tilde{K}$（Eq. 29）。**论文中心公式 Eq. (30) 与 Eq. (32)** 为：

$$
p_{t+\ell} = p_t + \sum_{t\le t'<t+\ell}\left[\Delta_{\pi_{t'}}^{\mathrm{R}} + \sum_{t''<t'} \kappa_{\pi_{t''},\pi_{t'}}(t'-t'')\epsilon_{t'}\epsilon_{t''}\right]\epsilon_{t'}, \qquad \kappa_{\pi,\pi_2}(\ell) = K_{\pi,\pi_2}(\ell) - \tilde{K}_{\pi,\pi_2}(\ell)
$$

（镜像对称性要求历史项含偶数个符号因子 $\epsilon_{t'}\epsilon_{t''}$；高阶立方项如 Eq. 31 留待后续研究。）

**直接冲击 vs 诱导冲击分解（Sec. 7.4, Eq. 36–43）**：
定义单事件对未来价格的**全导数** $G_\pi^*(\ell)$ 与**偏导数**（固定未来事件流）裸传播子 $G_\pi(\ell)$：

$$
G_\pi^*(\ell) = \left\langle \frac{dp_{t+\ell}}{d\xi_t^\pi} \right\rangle = \Delta_\pi^{\mathrm{R}} + \sum_{0<t'<\ell}\sum_{\pi_1} K_{\pi,\pi_1}(t')
$$

$$
G_\pi(\ell) = \left\langle \frac{\partial p_{t+\ell}}{\partial \xi_t^\pi} \right\rangle = \Delta_\pi^{\mathrm{R}} + \delta G_\pi^*(\ell), \qquad \delta G_\pi^*(\ell) = \sum_{0<t<\ell}\sum_{\pi_1}\left[K_{\pi,\pi_1}(t) - \tilde{K}_{\pi,\pi_1}(t)\right]
$$

- 三重机制分解：直接瞬时跳跃（$\Delta_\pi^{\mathrm{R}}$）+ 诱导未来事件发生率变化（$\tilde{K}$）+ 压力传导至后档间隙使其“软化/硬化”（$\delta G_\pi^*$）。
- Fig. 17（右）显示小价差股中：非改价市价单 $\text{MO}^0$ 使盘口“软化”（$\delta G_{\text{MO}^0}^* > 0$，后档间隙平均扩大）；而改价事件 $\text{MO}'/\text{CA}'/\text{LO}'$ 与队列波动 $\text{CA}^0/\text{LO}^0$ 使盘口“硬化”（$\delta G^* < 0$）；大价差股中 $|\delta G^*|$ 小约两个数量级。
- Fig. 13 验证 Eq. (27) 对下一事件期望价格变动的线性预测与实现值呈斜率为 1 的单调关系（仅尾部微弱三次非线性）；Fig. 16 叠加高频数据白噪声常数 $D_0 = 0.04\text{ ticks}^2$ 后显著改善短时扩散曲线 $D(\ell)/\ell$ 拟合。

### 2.6 买卖价差均值回归扩展（Appendix A）

令价差 $S_{t+1}-S_t = \Delta_{\text{MO}',\epsilon_t,t}I(\pi_t=\text{MO}') + \Delta_{\text{CA}',\epsilon_t,t}I(\pi_t=\text{CA}') - \Delta_{\text{LO}',\epsilon_t,t}I(\pi_t=\text{LO}')$（Eq. A3，此处 $\Delta_\pi$ 记为全价差变化 $2|\Delta|$），引入均值回归适应项（Eq. A4–A6）：

$$
\Delta_{\pi,t',\epsilon_{t'}} = \Delta_\pi^{\mathrm{R}} + \alpha\left(\langle S \rangle_\pi - S_{t'}\right)
$$

可得价差响应函数 $R_{\pi_1}^S(\ell)$ 取决于**无符号**事件自相关 $\Pi_{\pi_1,\pi_2}$ 及均值回归强度 $\alpha$（AAPL 测试取 $\alpha=10^{-2}$，Fig. 21；但指数衰减无法刻画价差自相关的长记忆尾部，Fig. 22）。

### 2.7 原文核验实证汇总（Table II & Table III）

| 组别 | 股票代码 | $P(\text{MO}^0)$ | $P(\text{MO}')$ | $P(\text{CA}^0)$ | $P(\text{LO}^0)$ | $P(\text{CA}')$ | $P(\text{LO}')$ | 平均价差 (ticks) | 平均间隔 (sec) | $2\Delta_{\text{MO}'}^{\mathrm{R}}$ | $2\Delta_{\text{CA}'}^{\mathrm{R}}$ | $2\Delta_{\text{LO}'}^{\mathrm{R}}$ | $2\langle\Delta_{\text{MO}'}\rangle$ |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Large tick | AMAT | 0.042 | 0.011 | 0.39 | 0.54 | 0.0018 | 0.013 | 1.11 | 0.16 | 1.02 | 1.04 | 1.02 | 1.00 |
| Large tick | CSCO | 0.051 | 0.0085 | 0.40 | 0.53 | 0.0010 | 0.0096 | 1.08 | 0.10 | 1.01 | 1.02 | 1.01 | 1.00 |
| Large tick | INTC | 0.052 | 0.0073 | 0.40 | 0.54 | 0.00080 | 0.0081 | 1.08 | 0.12 | 1.00 | 1.01 | 1.01 | 1.00 |
| Large tick | MSFT | 0.054 | 0.0087 | 0.40 | 0.53 | 0.0012 | 0.010 | 1.09 | 0.098 | 1.01 | 1.02 | 1.01 | 1.00 |
| Small tick | AAPL | 0.043 | 0.076 | 0.32 | 0.33 | 0.077 | 0.16 | 3.35 | 0.068 | 1.31 | 1.27 | 1.27 | 1.14 |
| Small tick | AMZN | 0.038 | 0.077 | 0.26 | 0.31 | 0.12 | 0.20 | 3.70 | 0.21 | 1.51 | 1.22 | 1.30 | 1.17 |
| Small tick | APOL | 0.042 | 0.080 | 0.24 | 0.33 | 0.11 | 0.20 | 3.78 | 0.40 | 1.76 | 1.50 | 1.52 | 1.42 |
| Small tick | ESRX | 0.042 | 0.074 | 0.24 | 0.32 | 0.12 | 0.20 | 4.12 | 0.63 | 1.85 | 1.54 | 1.60 | 1.45 |
| Small tick | GILD | 0.052 | 0.043 | 0.34 | 0.46 | 0.032 | 0.077 | 1.64 | 0.23 | 1.11 | 1.13 | 1.11 | 1.03 |

*(注：完整 13 只股票统计见原文 PDF Table II p.8 与 Table III p.15；原文未报告传统截面 IC/IR/Sharpe 指标。)*

---

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)

- **迁移判断**: `approx_500ms`（仅限盘口/逐笔特征日内聚合后降频至日频 Alpha 或执行成本归因）。
- **落地方式**: A 股多数低价主板股呈 **large tick** 特征（最小价差 0.01 元相对股价偏大，价差常驻 1 tick），恒定永久冲击模型（Eq. 23）可直接成立，核心 Alpha 在于统计日内改价市价单/撤单比例、以及 $\text{MO}'$ 与 $\text{LO}'$ 的不对称回补速度，聚合为日频“订单簿弹性/流动性吸收因子”。高价科创/创业板股接近 **small tick**，可计算日内条件实现缺口与无条件缺口之比 $\Delta_{\text{MO}'}^{\mathrm{R}}/\langle\Delta_{\text{MO}'}\rangle$，刻画知情交易者抢跑程度（Table III 现象）。
- **约束**: 依赖 Level-2 逐笔委托+成交还原 6 类事件（上交所/深交所均可）；若仅用 3s 快照，则同间隔内多笔撤单与挂单混叠，仅能近似构建 $\text{OFI}$ 替代项，无法区分 $\text{CA}'$ 与 $\text{MO}'$ 的精确因果滞后。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)

- **可直接用于分钟/日频 CTA**: 仅“条件实现冲击相对平均档位间距之比”及“改价事件聚类度（$\Pi_{\pi_1,\pi_2}$ 聚合）”可降频为分钟/日频流动性脆弱度状态标签，用于 CTA 仓位缩放或突破滤波，**不可直接作为方向性日频信号**。
- **可用 500ms 五档快照近似替代 L3**: **适用（核心落地路径）**。国内商品/股指/国债期货无 L3 逐笔委托流，但主力合约 500ms 五档快照下（尤其螺纹钢、热卷、国债 TF/T 等大价差品种，价差常驻 1 tick），利用相邻快照最优价变化 + 成交量差分 + 盘口挂单量变动，可构造近似事件分类 $\widetilde{\text{MO}}^0, \widetilde{\text{MO}}', \widetilde{\text{LO}}^0, \widetilde{\text{LO}}', \widetilde{\text{CA}}^0, \widetilde{\text{CA}}'$ 与近似实现缺口 $\tilde{\Delta}_\pi^{\mathrm{R}}$；对于股指/黄金/铜/原油等相对小价差（相对波动较大或存在跳档间隙）品种，可用快照五档深度间隙估计 VAR 核 $\tilde{K}$ 与 $\tilde{\kappa}$。
- **依赖逐笔委托无法直接复现**: 精确的毫秒级同侧合并（1ms 窗口）、亚 500ms 滞后 $\ell \in [1, 10]$ 事件转移不对称（如 Fig. 4–5 中 $\text{LO}'$ 被反向 $\text{MO}'$ 瞬时击穿的时间反演破缺）以及单一委托触发的 $\text{CA}'$ vs $\text{MO}'$ 精确拆分（若 500ms 内同时发生部分成交与全部撤单）。

### 3.3 高频做市/执行 (`hft_maker`)

- **核心状态变量映射**:
  - 实时滚动维护 6 类事件流指标 $I(\pi_t=\pi)\epsilon_t$ 与挂单侧状态 $s_t$，用指数衰减滤波器近似历史依赖线性预测 $\hat{r}_{t+1} = \sum_{\pi \in \{\text{MO}',\text{CA}',\text{LO}'\}} \sum_{t'<t}\sum_{\pi_1} K_{\pi_1,\pi}(t-t') I(\pi_{t'}=\pi_1)\epsilon_{t'}$ 作为超短期 Fair Price 偏移（micro-price drift）。
  - 用后档间隙比 $\Delta_{\text{MO}',\epsilon,t} / \langle\Delta_{\text{MO}'}\rangle$ 作为**逆向选择预警信号**：当卖一后档间隙突然扩大时，知情市价买单与卖侧撤单概率显著上升（Table III），做市商应立即上移或撤回卖一挂单。
- **延迟/撤单/库存控制映射**:
  - 在 large tick 品种上，排队位置与 $\text{CA}^0/\text{LO}^0$ 队列失衡为主导；非改价市价单 $\text{MO}^0$ 对 small tick 品种引发“盘口软化”（$\delta G_{\text{MO}^0}^* > 0$），执行算法应避免在连续小单消耗同档时盲目挂激进被动单，而需防范间隙拉宽引发的跳跃风险。
  - 利用 Appendix A 价差自适应项 $\alpha(\langle S\rangle_\pi - S_t)$ 调节被动报价侵占度：价差高于均值时 $\text{LO}'$ 补单加速、市价单成交率下降，适当缩小报价间距抢占队列头部。

### 3.4 可直接落地的候选因子/信号表达式清单

1. `EVENT_SIDE_PERSISTENCE`: $\text{corr}_\ell(s_t, s_{t+\ell})$ 对比 $\text{corr}_\ell(\epsilon_t, \epsilon_{t+\ell})$，刻画盘口补偿回补效率与短期趋势可预测窗口。
2. `REALIZED_GAP_RATIO`: $\Delta_{\text{MO}'}^{\mathrm{R}} / \langle \Delta_{\text{MO}'} \rangle - 1$，衡量吃单前的间隙选择偏差与知情抢跑强度（$>0$ 预警薄盘口跳跃）。
3. `VAR_NEXT_EVENT_DRIFT`: $\sum_{\pi\in\{\text{MO}',\text{CA}',\text{LO}'\}} \sum_{\tau=1}^{L}\sum_{\pi_1} K_{\pi_1,\pi}(\tau) I(\pi_{t-\tau}=\pi_1)\epsilon_{t-\tau}$，小价差品种超短期价格变动预测器。
4. `GAP_COMPRESSIBILITY_DELTA`: $\delta G_\pi^*(\ell) = \sum_{\tau=1}^{\ell}\sum_{\pi_1}[K_{\pi,\pi_1}(\tau)-\tilde{K}_{\pi,\pi_1}(\tau)]$，区分事件导致的盘口软化（$>0$）与硬化（$<0$）。
5. `SPREAD_REVERSION_PRESSURE`: $\alpha(\langle S\rangle_\pi - S_t)$，价差回归速度与被动补单时机信号。
