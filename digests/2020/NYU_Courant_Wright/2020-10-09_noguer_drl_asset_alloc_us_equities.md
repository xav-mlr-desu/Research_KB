---
schema_version: '2.0'
doc_id: paper_noguer_2020_drl_asset_alloc
title: Deep Reinforcement Learning for Asset Allocation in US Equities（深度强化学习在美股资产配置中的应用）
source_type: academic_paper
institution: NYU_Courant_Wright
institution_type: academic
source_channel: arXiv:2010.04404v1 [q-fin.PM]
series: arXiv Preprint
authors:
- Miquel Noguer i Alonso
- Sonam Srivastava
report_date: '2020-10-09'
year: '2020'
publish_date: '2020-10-09'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- futures_index
- futures_commodity
- multi_asset
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: adapt_needed
  futures_index: adapt_needed
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: ai_ml_infrastructure
strategy_tracks:
- dl_rl_gp_mining
- allweather_risk_parity
economic_l1:
- ml_composite_meta
economic_l2:
- rl_dynamic_weighting
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- reinforcement_learning
- deep_learning
kb_status: tier1_verified
external_report_ids: []
source_url: https://arxiv.org/abs/2010.04404
digest_rel_path: digests/2020/NYU_Courant_Wright/2020-10-09_noguer_drl_asset_alloc_us_equities.md
abstract: 论文将多期资产配置建模为近似无模型的深度强化学习（DRL）问题，借鉴 Jiang et al. (2017) 的组合向量记忆（PVM）机制，在状态张量（过去50日 HLC）输入下端到端输出日度再平衡权重，直接最大化扣除 5bp 线性交易成本后的平均对数累计收益。在美股大盘股（2008-01 至 2020-06，测试期 2017-03-24 至 2020-06-01）上对比 CNN、RNN、LSTM 与 EW/MV/RP/MinVar：LSTM（含换手控制）夏普比 0.63、总收益 55.76%、日换手 12.41%；无换手控制 CNN 总收益达 154.25%、夏普比 1.0，但日换手升至 23.67%。
---

# Deep Reinforcement Learning for Asset Allocation in US Equities（深度强化学习在美股资产配置中的应用）

## 1. 元数据与来源说明

- **原始标题**：*Deep Reinforcement Learning for Asset Allocation in US Equities*
- **作者与机构**：Dr Miquel Noguer i Alonso（Artificial Intelligence in Finance Institute, NYU Courant）、Sonam Srivastava（Wright Research）。
- **发表/上传日期**：2020-10-09（`arXiv:2010.04404v1 [q-fin.PM] 9 Oct 2020`；文内标明 October 2020）。
- **来源链接**：[arXiv:2010.04404](https://arxiv.org/abs/2010.04404) / 原始 PDF：`raw_sources/github/track_a/CTA-Quant-Papers/64_Deep_RL_Asset_Allocation_Equities_Noguer2020.pdf`（29 页）。
- **校验口径**：通过 `pdftotext -layout` 完整提取 29 页并核对首页图像、全部网络配置表（Tables 1–4）及结果表（Tables 5–9）。

> **核验勘误备注（原文内部不一致处）**：
> 1. 正文及摘要称使用美股市值前 **24** 只股票（张量维度 `3×50×24`），但 Table 1 实际列出了 **25** 只美股代码（AAPL, AMZN, BAC, BRK A, CVX, DIS, FB, GOOG, HD, INTC, JNJ, JPM, KO, MA, MRK, MSFT, PFE, PG, T, UNH, V, VZ, WFC, WMT, XOM）。
> 2. 第 6.1 节正文误写为 *"two years between Tuesday 1st January, 2008 to Monday 1st June, 2020"*，按起止日期实为约 **12.4 年**。
> 3. Tables 2–4 均标注 `Samples: 4535` 与 `Epochs: 50000`、`Batch Size: 109`；2008-01 至 2020-06 正常美股交易日约 3,125 天，原文未解释 4,535 样本的统计口径（可能含日历日填充或重采样，复现时需注意）。

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 框架设计：MDP 与组合向量记忆（PVM）

- **状态空间（State）**：过去 $50$ 个交易日的最高价、最低价、收盘价（HLC），构成三维输入张量 $X_t \in \mathbb{R}^{3 \times 50 \times N}$（原文写作 $3\times 50\times 24$）。
- **动作空间（Action）**：当期目标资产权重向量 $w_t$，由网络末层经 Softmax 输出（纯多头、权重和为 1）。
- **交易成本与净值递推**（Section 6.5）：不考虑市场冲击，假设单边线性交易成本 $\mu = 5\text{ bp}$：

$$V_{t+1} = V_t \cdot \left(w_t^\top r_{t+1} - \mu \left\| w_t - w_{\text{rolled}}^{t-1} \right\|_1\right)$$

（注：原文排版为 `V^{t+1} = V^t * [[w_t . r_{t+1}] - \mu * |w_t - w_{rolled}^{t-1}|]`，未显式写出价格漂移权重 $w_{\text{rolled}}^{t-1}$ 的归一化表达式及粗总收益 $1+r$ 记法。）

- **组合向量记忆（PVM）**：借鉴 Jiang et al. (2017)，保存过去 **20 期**历史权重矩阵，与当前网络预测特征拼接后经单层卷积与 Softmax 输出最终权重 $w_t$，使网络在优化奖励时内生地抑制高频换手与交易损耗。
- **奖励函数（Reward Function）**（Section 6.6）：平均对数累计收益（不含显式风险惩罚项）：

$$R_T = \frac{1}{T}\log\!\left(\frac{V_T}{V_0}\right) = \frac{1}{T}\sum_{t=0}^T r_t$$

- **策略更新**：采用顺序小批量训练（Sequential Mini-Batch），按时间顺序取窗口（批次大小 109，原文第 6.4 节正文另述 $n=50$），通过梯度上升更新参数 $\theta \leftarrow \theta + \lambda \nabla_\theta J_{[t_0, t_f]}(\pi_\theta)$，优化器统一使用 **Adam**。

### 2.2 三种网络架构与超参数（Tables 2–4）

训练集为 **2008-01-01 至 2017-03-23**，测试集为 **2017-03-24 至 2020-06-01**（约 75%/25% 切分），每日调仓。

| 模型 | 核心层结构 | 学习率 | Epochs | Batch Size | 优化器 |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **CNN** | `1×2` Conv + `1×24` Conv + PVM（正文另述 `1×3` Conv 产生 2 个 `24×48` 特征图） | `0.028` | `50000` | `109` | Adam |
| **RNN** | 20 units Simple RNN（50 步，Dropout `0.1`）+ PVM | `0.00028` | `50000` | `109` | Adam |
| **LSTM** | 20 units LSTM（50 步，Dropout `0.1`）+ PVM | `0.0028` | `50000` | `109` | Adam |

### 2.3 传统对比基准（回看窗口统一为 50 日，Section 6.8）

1. **Equal Weight (EW)**：每日等权再平衡。
2. **Mean Variance (MV)**：$\arg\min_w \frac{1}{2}w^\top \Omega w$ s.t. $\mu^\top w \ge \mu_b$。
3. **Risk Parity (RP)**：$\arg\min_w \sum_{i=1}^N \left(w_i - \frac{\sigma(w)^2}{(\Omega w)_i N}\right)^2$。
4. **Minimum Variance (MinVar)**：$\arg\min_w w^\top \Omega w$（原文 Fig. 13 注明极端风险如 2020-03 时去配置至现金）。

### 2.4 样本外实证绩效汇总（Table 9，2017-03-24 至 2020-06-01，单边成本 5bp）

| 策略 | 总收益（%） | 夏普比（Sharpe） | 最大回撤（%） | 日均换手（%） |
| :--- | :---: | :---: | :---: | :---: |
| Equal Weight Portfolio | 38.09 | 0.52 | 30.65 | 4.02 |
| Mean Variance Optimization | 37.74 | 0.51 | 30.43 | 2.98 |
| Risk Parity | 34.51 | 0.49 | 30.88 | 2.00 |
| Minimum Variance | 28.10 | 0.59 | **14.14** | 23.22 |
| CNN（含 PVM 换手控制） | 39.56 | 0.52 | 31.79 | 6.69 |
| **CNN No Weight Control** | **154.25** | **1.00** | 34.10 | 23.67 |
| RNN（含 PVM 换手控制） | 53.92 | 0.53 | 30.87 | 23.16 |
| **LSTM（含 PVM 换手控制）** | 55.76 | **0.63** | 29.10 | 12.41 |

**关键结论与局限**：
1. 在包含 PVM 换手控制的模型中，**LSTM** 取得最佳风险调整收益（夏普比 0.63、总收益 55.76%、日换手 12.41%），优于 EW/MV/RP；CNN 含换手控制后表现接近传统基准（39.56%、夏普 0.52），但换手由 23.67% 大幅降至 6.69%。
2. **集中度风险警示**：无换手控制 CNN（154.25%、夏普 1.00）从 Fig. 16 权重分布可见几乎在个股间剧烈切换并全仓押注近期表现最佳单票，未报告行业/特质风险调整指标及不同交易成本敏感性；且在 A 股 T+1 与更高印花税/滑点（单边 10–15bp）下，23.67% 日换手会严重侵蚀超额收益。
3. **奖励函数缺失风险项**：作者在结论中明确指出当前奖励函数仅含对数收益与 5bp 线性费率，未包含方差/回撤惩罚及非线性市场冲击；且 2008–2020 仅用单一 `75%/25%` 切分，未做滚动 Walk-Forward 或多随机种子显著性检验。

---

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：
  - *需改造后适用*：直接复现原文日频 HLC 张量 + 5bp 成本存在过拟合与高换手风险（尤其美股无涨跌停与 T+0，A 股为 T+1 且卖出印花税/冲击成本更高）。更有价值的迁移方式是将 **PVM（历史权重记忆）层** 移植为多因子/行业轮动组合的「端到端换手感知权重映射器」，并将奖励函数升级为扣费后微分夏普比（Differential Sharpe Ratio）或带回撤惩罚的效用函数，同时补充流动性/成交额/基本面特征并采用严格滚动 Walk-Forward 训练。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - *可直接用于分钟/日频 CTA*：该框架仅依赖 OHLC/HLC 价量序列，无 L3 依赖；用于少数高流动性期货主力合约（如 10–25 个跨板块品种，或 ETF 池）时维度与原文完全匹配（`3×50×N`），且期货交易成本更低（约 1–3bp）、支持多空（将 Softmax 改为 `tanh` 或长短双 Softmax 并归一化总杠杆）。
  - *可用 500ms 五档快照近似替代 L3*：若将日频 HLC 替换为 5 分钟/15 分钟 bar 或 500ms 快照聚合波动特征，可直接迁移状态张量结构。
  - *依赖逐笔委托无法直接复现*：无。
- **高频做市/执行（`hft_maker`）**：
  - PVM 记忆层（记录过去 $K$ 步持仓权重并经卷积参与当期决策）在数学上等价于带有库存衰减记忆的控制器，可类比用于低延迟库存倾斜（inventory skew）策略；但原文未建模盘口队列、撤单率与成交概率，无法直接用于做市撮合执行。
- **可直接落地的候选因子/信号表达式清单**：
  1. `PVM 扣费净值递推`: $V_{t+1}=V_t \cdot (w_t^\top r_{t+1} - \mu \|w_t - w_{\text{rolled}}^{t-1}\|_1)$
  2. `DRL 对数累计奖励`: $R_T = \frac{1}{T}\sum_{t=0}^T \log(V_{t+1}/V_t)$
  3. `LSTM-PVM 动态权重`: $w_t = \text{Softmax}(\text{Conv}([h_t^{\text{LSTM}}(X_{t-49:t}),\ W_{t-20:t-1}]))$
  4. `CNN-PVM 动态权重`: $w_t = \text{Softmax}(\text{Conv}([h_t^{\text{CNN}}(X_{t-49:t}),\ W_{t-20:t-1}]))$
