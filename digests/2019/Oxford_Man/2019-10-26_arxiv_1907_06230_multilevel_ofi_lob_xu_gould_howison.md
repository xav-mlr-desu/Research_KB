---
schema_version: '2.0'
doc_id: arxiv_1907_06230
title: Multi-Level Order-Flow Imbalance in a Limit Order Book
source_type: academic_paper
institution: Oxford_Man
institution_type: academic
source_channel: arXiv
series: q-fin.TR
authors:
- Ke Xu
- Martin D. Gould
- Sam D. Howison
report_date: '2019-10-26'
year: '2019'
publish_date: '2019-10-26'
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
- lob_imbalance_depth
input_freq: tick_l3
holding_horizon: ultra_hft_sec
data_tiers:
- l3_tick_order_trade
- l2_orderbook_snapshot
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- arXiv:1907.06230v2
source_url: https://arxiv.org/abs/1907.06230
digest_rel_path: digests/2019/Oxford_Man/2019-10-26_arxiv_1907_06230_multilevel_ofi_lob_xu_gould_howison.md
abstract: 基于 2016 年全年 Nasdaq LOBSTER 逐事件全深度数据（6 只代表大/小 tick 股票：AMZN、TSLA、NFLX、ORCL、CSCO、MU），将 Cont 等人（2014）的最优档 OFI 推广至前 M=10 个有效 occupied 价位的多档位订单流不平衡向量 MLOFI。揭示各档位 MLOFI 之间存在强多重共线性（大 tick 股全对相关系数 >0.7，小 tick 股亦 >0.5），导致多元 OLS 估计不稳定且在小 tick 股上 M>5 后过拟合；改用交叉验证 Ridge 回归后，几乎所有深档位 β^m 均强统计显著，且 5 折样本外 RMSE 较单档 OFI 在大 tick 股降低 64%–74%、小 tick 股降低 15%–31%。
---

# Multi-Level Order-Flow Imbalance in a Limit Order Book

## 1. 元数据与来源说明

| 字段 | 内容 |
| :--- | :--- |
| **原文标题** | Multi-Level Order-Flow Imbalance in a Limit Order Book |
| **作者** | Ke Xu, Martin D. Gould, Sam D. Howison |
| **机构** | Mathematical Institute, University of Oxford（`Oxford_Man`） |
| **版本与日期** | `arXiv:1907.06230v2 [q-fin.TR]`，2019-10-26（封面日期 October 29, 2019） |
| **原文链接** | [https://arxiv.org/abs/1907.06230](https://arxiv.org/abs/1907.06230) |
| **本地归档** | [1907.06230_MultiLevel_OFI_LOB_Xu_Gould_Howison_2019.pdf](file:///home/xav/project/Research_KB/raw_sources/github/arxiv_pdfs/1907.06230_MultiLevel_OFI_LOB_Xu_Gould_Howison_2019.pdf)（32 页） |
| **核验方式** | `pdftotext -layout` 全文提取 + 第 14、20 页 Table 3 / Table 8 视觉核验（`page_image`） |

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 数据集与大小 Tick 特征（Section 4）
- **数据源**：LOBSTER Nasdaq 全年逐事件订单簿（2016-01-04 至 2016-12-30，252 个交易日），剔除开盘与收盘各 30 分钟，仅研究 `10:00–15:30`，并**剔除所有隐藏限价单（hidden limit orders）相关活动**。
- **采样网格**：与 Cont et al. (2014) 一致，每日切分 $I=11$ 个 30 分钟窗口（$\Delta T=30\text{ min}$），每个窗口内切分 $K=180$ 个 10 秒区间（$\Delta t=10\text{ s}$），每只股票共计 $252 \times 11 = 2,772$ 次回归。
- **6 只样本股票微结构差异（Table 1 & Table 2）**：
  - **小 tick（宽价差）组**：AMZN（均价 $699.22，均价差 $0.367，L1 深度 ~131/135 股，53.10% 订单数位于深档）、TSLA（$209.81，$0.192，49.61% 深档）、NFLX（$101.98，$0.040，53.42% 深档）。
  - **大 tick（窄价差）组**：ORCL（$39.22，$0.012，69.05% 订单数在 L1、29.75% 深档）、CSCO（$28.78，$0.011，68.72% L1）、MU（$14.16，$0.011，70.21% L1）。

### 2.2 多档位订单流不平衡向量（MLOFI）精确定义（Section 3.1, Eq. 9–12）
对于第 $m$ 个**有挂单占据的价格档位**（populated price level，$m = 1, 2, \dots, M$），记事件 $\tau_n$ 执行后的买/卖 $m$ 档价格与挂单量为 $b_m(\tau_n), r_m(\tau_n), a_m(\tau_n), q_m(\tau_n)$，则：

$$
\Delta W^m(\tau_n) = \begin{cases}
r^m(\tau_n), & \text{if } b^m(\tau_n) > b^m(\tau_{n-1}), \\
r^m(\tau_n) - r^m(\tau_{n-1}), & \text{if } b^m(\tau_n) = b^m(\tau_{n-1}), \\
-r^m(\tau_{n-1}), & \text{if } b^m(\tau_n) < b^m(\tau_{n-1}),
\end{cases}
$$

$$
\Delta V^m(\tau_n) = \begin{cases}
-q^m(\tau_{n-1}), & \text{if } a^m(\tau_n) > a^m(\tau_{n-1}), \\
q^m(\tau_n) - q^m(\tau_{n-1}), & \text{if } a^m(\tau_n) = a^m(\tau_{n-1}), \\
q^m(\tau_n), & \text{if } a^m(\tau_n) < a^m(\tau_{n-1}),
\end{cases}
$$

$$
e^m(\tau_n) = \Delta W^m(\tau_n) - \Delta V^m(\tau_n), \qquad \mathrm{MLOFI}^m(t_{k-1}, t_k) = \sum_{\{n \mid t_{k-1} < \tau_n \le t_k\}} e^m(\tau_n)
$$

> **档位连锁移位机制（Section 3.2 示例）**：当买一价上移（如新限价买单以 $1.41、量 7 插入价差内），旧买一（$1.40，量 10）变成新买二，旧买二（$1.39，量 10）变成新买三，因此单个事件会**同时冲击所有 $m=1,2,3,\dots$ 档位**（该例得到 $\mathrm{MLOFI}=(7, 10, 10)$）。这直接从机制上解释了为何不同档位 MLOFI 高度共线性。

### 2.3 多元线性回归、多重共线性与 Ridge 正则化（Section 5）
设定 $M=10$ 的多元线性冲击模型（Eq. 16）：

$$
\Delta P(t_{i,k-1}, t_{i,k}) = \alpha + \sum_{m=1}^{M} \beta^m \mathrm{MLOFI}^m(t_{i,k-1}, t_{i,k}) + \varepsilon
$$

- **多重共线性诊断（Section 5.3, Fig. 1–2）**：大 tick 股（ORCL, CSCO, MU）任意两档 MLOFI 样本相关系数均 **$>0.7$**；小 tick 股（AMZN, TSLA, NFLX）即使 L1 与 L10 之间相关系数仍 **$>0.5$**。所有股票相关矩阵的第 2 至第 10 特征值相对第 1 特征值均接近 0，导致 OLS 参数估计高度不稳定。
- **Ridge 回归目标（Eq. 18）**：
  $$\mathcal{C}(\beta, \lambda) = \|y - X\beta\|_2^2 + \lambda \|\beta\|_2^2$$
  通过 5 折交叉验证在 $[10^{-5}, 10^5]$ 的 50 个对数等距网格点中选取最优 $\hat{\lambda}$（Table 7）：AMZN **139.0**、TSLA **54.3**、NFLX **33.9**、ORCL **3.2**、CSCO **1.3**、MU **2.0**（可见小 tick 股需要更强正则化）。
- **核心回归结果（Table 3, 4, 8, 9）**：
  - 单档 OFI 基线（OLS，Table 3–4）：$\beta$ 显著率均为 **100%**（$t$ 值从 TSLA 11.86 到 MU 30.08）；点估计均值：AMZN **11.00** (0.92)、TSLA **5.82** (0.51)、NFLX **3.11** (0.17)、ORCL **0.63** (0.02)、CSCO **0.49** (0.02)、MU **0.56** (0.02)。*(注：原文未在正文明确声明回归前 $\mathrm{MLOFI}$ 的量纲缩放单位，忠实引用 Table 3/8 原值，Table 10 的 RMSE 明确标注单位为 ticks。)*
  - Ridge $M=10$ 系数分布（Table 8–9）：
    - **小 tick 股**随档位加深大致递减：AMZN $\beta^1=2.17 \to \beta^9=0.89, \beta^{10}=1.01$（显著率 93%→64%）；TSLA $\beta^1=1.28 \to \beta^{10}=0.60$（94%→68%）；NFLX $\beta^1=0.46 \to \beta^{10}=0.46$（79%→78%）。
    - **大 tick 股**深档位系数甚至略高于最优档且极其显著：ORCL $\beta^1=0.05$（89%）$\to \beta^7=0.09$（97%）$\to \beta^{10}=0.09$（97%）；CSCO $\beta^1=0.03$（80%）$\to \beta^7=0.08$（98%）$\to \beta^{10}=0.06$（92%）；MU $\beta^1=0.04$（83%）$\to \beta^6=0.09$（97%）$\to \beta^{10}=0.07$（94%）。
  - *(注：原文 Table 6 表格左上角列标题误印为 "Ridge"，其表注及正文明确该表为 OLS 显著性检验。)*

### 2.4 样本外 RMSE 对比（Table 10，5 折交叉验证，单位：ticks）

| 模型 / 指标 | AMZN | TSLA | NFLX | ORCL | CSCO | MU |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **OFI ($M=1$)** | 9.72 | 5.35 | 2.03 | 0.25 | 0.19 | 0.22 |
| **MLOFI, OLS ($M=10$)** | 8.53 | 4.97 | 1.49 | 0.09 | 0.06 | 0.09 |
| **MLOFI, Ridge ($M=10$)** | **8.05** | **4.53** | **1.41** | **0.08** | **0.05** | **0.08** |
| **OLS 相对 OFI 改善** | 12% | 7% | 27% | 64% | 68% | 59% |
| **Ridge 相对 OFI 改善** | **17%** | **15%** | **31%** | **68%** | **74%** | **64%** |

- **过拟合证据（Fig. 5）**：在 AMZN 与 TSLA 上，OLS 的样本外 RMSE 在 $M>5$ 后反而上升，而 Ridge 的样本外 RMSE 在所有 6 只股票上均随 $M$ 单调下降。
- **日内季节性（Appendix A, Fig. 7）**：仅两个最大 tick 股票（CSCO、MU）的 $\beta^1$ 在日内呈明显下降，其余股票及 $\beta^2\text{–}\beta^{10}$ 无系统性日内下降趋势。

### 2.5 为什么 Cont et al. (2014) 低估了深档位作用？（Section 6.1）
1. 原文 Appendix B3 直接使用多元 **OLS**，共线性导致深档位参数方差膨胀、误判为不显著；
2. 原文仅看样本内调整 $R^2$ 而未评估具有价格量纲意义的样本外 RMSE。

---

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)
- A 股 Level-2 提供十档盘口快照（3 秒一帧），可逐帧近似计算 10 档 $\mathrm{MLOFI}$ 向量并经 Ridge 回归（或 PCA 降维）合成为综合资金流强度因子。
- 在日频/周频维度，**深档位 MLOFI 相对 L1 的增量斜率比**（$\sum_{m=2}^{10} \beta^m / \beta^1$）可用于刻画机构隐藏意图的“冰山/深挂单”吸筹与派发行为，作为纯主动成交因子的正交补充。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)
- **可直接用于分钟/日频 CTA**：滚动统计 1m/5m 周期的 Ridge 加权 $\mathrm{MLOFI}$ 累积值，以及按小 tick/大 tick 分类自适应调整权重衰减结构。由于股指期货（IF/IH/IC/IM）和国债期货（T/TL）价差极窄、深度厚，类似文中大 tick 股（ORCL/CSCO/MU），**深档位（L2–L5）订单流贡献甚至可能高于 L1**。
- **可用 500ms 五档快照近似替代 L3**：国内期货ctp（及部分交易所五档行情）提供 500ms 间隔的 L1–L5 快照，可直接套用 Eq. 9–12 取 $M=5$ 构造 5 档 $\mathrm{MLOFI}_5$，并配合 Ridge 正则化避免 5 档间的强烈共线性。**重要工程陷阱**：由于 500ms 快照仅含前 5 档，当买一/卖一发生跳价时，第 5 档移位会引入边界截断误差；同时，若 500ms 内发生多次档位移动，快照差分无法像 LOBSTER 逐事件流那样精准追踪每一跳的 $\Delta W^m, \Delta V^m$，需对跳价 $\ge 2$ ticks 的异常帧进行截断或按价格对齐重算。
- **依赖逐笔委托无法直接复现**：本文精确剥离隐藏限价单（hidden orders）、追踪第 6–10 档以及逐事件级的档位连锁移位记账，完全依赖 **L3 逐事件全深度数据（如 Nasdaq ITCH / LOBSTER）**；在仅提供 5 档 500ms 快照的国内期货市场，L6–L10 的信息与隐藏单识别无法直接复现。

### 3.3 高频做市/执行 (`hft_maker`)
- **状态变量**：实时维护 5/10 档 $\mathrm{MLOFI}$ 向量与在线更新的 Ridge 权重 $\hat{\beta}_{\text{Ridge}}$（按日或半小时重估，避免盘中矩阵求逆过拟合）。
- **排队位置/撤单/逆向选择映射**：
  1. **提前预警穿档扫单**：正如作者 Section 6.3 所述，当最优档尚厚但 L2–L5 出现集中撤单（深档 $\mathrm{MLOFI}^m$ 骤降）时，一旦 L1 被击穿将导致价格连续跳跃多 tick，做市商应立即收紧挂单量或后移报价。
  2. **隐含知情订单流捕捉**：机构为减少信息泄露常在深档挂限价单，相比仅看 L1 盘口不平衡，L1–L10 Ridge 合成信号可将预测 RMSE 再降 15%–74%，显著提升报价偏移（skew）精度。
  3. **跨合约大小 tick 参数分治**：对窄价差大 tick 品种，不可只盯 L1 而忽略 L2–L5 队列消耗；对宽价差小 tick 品种，应额外加入“价差内新挂单距离”特征，弥补 MLOFI 无法区分价差内不同插入深度的缺陷（Section 6.4）。

### 3.4 可直接落地的候选因子/信号表达式清单
1. `mlofi_m(m, w)`: $\sum_{n \in w} (\Delta W^m(\tau_n) - \Delta V^m(\tau_n)), \quad m=1,\dots,M$
2. `mlofi_ridge_pred(M=10)`: $\hat{\alpha} + \sum_{m=1}^{M} \hat{\beta}_{\text{Ridge}}^m(\hat{\lambda}) \cdot \mathrm{MLOFI}^m$（$\hat{\lambda}$ 通过滚动交叉验证选取）
3. `mlofi_deep_ratio`: $\sum_{m=2}^{M} \mathrm{MLOFI}^m / (|\mathrm{MLOFI}^1| + \varepsilon)$（深档与最优档挂撤单背离度）
4. `mlofi_5l_snap(w)`: 基于 500ms 五档快照的 $M=5$ 截断版 Ridge 合成 OFI 预测值
