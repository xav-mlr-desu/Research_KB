---
schema_version: '2.0'
doc_id: arxiv_2612_31148
title: 'Beyond DeepLOB: Novel Deep Learning Architectures for Mid-Price Prediction of Limit Order Book'
source_type: academic_paper
institution: Wells_Fargo
institution_type: unknown
source_channel: arXiv cs.LG
series: arXiv Preprint
authors:
- Sreraman Muralidharan
report_date: '2026-12-18'
year: '2026'
publish_date: '2026-12-18'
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
- fx_crypto
migration_matrix:
  cn_equity: approx_500ms
  futures_commodity: approx_500ms
  futures_index: approx_500ms
  futures_treasury: approx_500ms
  etf_lof: approx_500ms
  convertible_bond: not_applicable
  options: not_applicable
research_domain: ai_ml_infrastructure
strategy_tracks:
- hft_market_making_lob
- dl_rl_gp_mining
- optimal_execution_tca
economic_l1:
- ml_composite_meta
- liquidity_microstructure
economic_l2:
- dl_sequence_embedding
- lob_imbalance_depth
input_freq: snapshot_500ms
holding_horizon: ultra_hft_sec
data_tiers:
- l2_orderbook_snapshot
reproducibility: needs_feature_eng
methodology:
- deep_learning
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- arXiv:2612.31148
source_url: https://arxiv.org/abs/2612.31148
digest_rel_path: digests/2026/Wells_Fargo/2026-12-18_arxiv_2612_31148_beyond_deeplob_pvslob_vglob_sal.md
abstract: 论文针对经典 DeepLOB 三大结构缺陷——价量混同归一化、缺乏显式瞬时盘口状态条件化、仅靠循环层聚合时序——提出三套改进架构并在公开基准 FI-2010 NoAuction（100 快照×144 特征，7 日训练/3 日测试共 139,290 测试窗，100 窗 embargo 防泄露切分，3 随机种子）上进行统一协议对比：PVSLOB 将输入拆分为价格（20 维）、挂单量（20 维）与衍生特征（104 维）三独立流并分别施加双线性归一化（BiN），后接时空交替注意力 Transformer 主干；VGLOB 保留 DeepLOB 主干但用 DecPre 原始尺度计算的窗均买卖价差与一档盘口失衡（OBI）经 FiLM 仿射调制 H'=(1+γ)⊙H+β 注入状态信息；SAL 在 CNN-Inception 主干与 LSTM 之间插入 2 层非因果 4 头 top-k=20 稀疏自注意力。实证表明所有改进在 k∈{10,50,100} 事件预测期均全面优于基准（DeepLOB Macro-F1 为 77.74 / 87.43 / 89.18%）：短周期 k=10 下 VGLOB（81.38±0.52%，+3.64 pp）与 PVSLOB（81.35±0.21%，+3.61 pp）并列最优；中周期 k=50 下 VGLOB 居首（90.91±0.19%，+3.48 pp）；长周期 k=100 下 PVSLOB 夺冠（92.41±0.12%，+3.23 pp，方向反转错误较基准 5,890 降至 2,468，锐减 58%）。此外报告一项重要负面发现：显式双向价量交叉注意力融合版 PVSLOB（91.57%）在全部预测期均劣于简单拼接版（92.41%，低 0.79–1.23 pp）。重大审计局限：各模型沿用不同训练超参配方、未做隔离消融、仅在单一老旧小样本 FI-2010 上评测且未进行扣费实盘/模拟交易回测。
---

# Beyond DeepLOB: Novel Deep Learning Architectures for Mid-Price Prediction of Limit Order Book

## 1. 元数据与来源说明

- **标题**：Beyond DeepLOB: Novel Deep Learning Architectures for Mid-Price Prediction of Limit Order Book
- **作者**：Sreraman Muralidharan（Wells Fargo, New York, NY, USA）
- **机构归属**：`Wells_Fargo`（`sellside_broker`）
- **版本与日期**：`arXiv:2612.31148v1 [cs.LG]`，arXiv 提交日期 **2026-12-18**（共 11 页）
- **来源链接**：<https://arxiv.org/abs/2612.31148>
- **代码开源**：<https://github.com/SreramanM/paper_beyond_deeplob>
- **核验方式**：全文 11 页提取文本逐字精读，并用视觉图像核验 Page 7（Table 3 与 Figure 5）；核对全部架构维度、防泄露协议、训练超参（Table 2）及作者自述局限性。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 预测任务定义与 DeepLOB 基准改造（Sec. 1.2, 2.1）

输入窗口为连续 $T=100$ 个 LOB 快照（40 维十档盘口原始价量 + 104 维衍生特征 = **144 维**）。中间价 $m_t = (p_{t}^{\mathrm{ask},1}+p_{t}^{\mathrm{bid},1})/2$，事件视界 $k\in\{10,50,100\}$ 的相对涨跌幅定义与三分类标签：

$$l = \frac{m_+(t,k) - m_-(t,k)}{m_-(t,k)}, \qquad y = \begin{cases}\mathrm{Up}, & l \ge 0.002 \\ \mathrm{Down}, & l \le -0.002 \\ \mathrm{Stationary}, & \text{otherwise}\end{cases}$$

其中 $m_-(t,k)$ 与 $m_+(t,k)$ 分别为窗口末端前后 $k$ 个事件的平均中间价。

**改造后基准 DeepLOB**：为适配 144 维输入，卷积滤波器宽翻倍为 **32**；3 块时空卷积降维 `(100, 144) → (94, 72) → (88, 36) → (82, 1)`，经 Inception 3 分支（`(3,1)`, `(5,1)`, `MaxPool`，各 64 通道）拼接为 `(82, 192)`，接单层 LSTM（64 隐单元）与线性分类头（64 → 3）。

### 2.2 PVSLOB：价量衍生特征三流分离与 BiN 归一化（Sec. 2.2, Fig. 2, Table 1）

针对价格（相对平滑）与挂单量（脉冲剧烈、异方差）统计特性迥异的问题，将 144 维输入拆分为三流并**分别独立应用双线性归一化层（BiN，Tran et al. 2021）**（沿时间轴与特征轴双向自适应标准化）：
- **价格流**（20 维，原始 40 列偶数列）→ 独立 BiN；
- **挂单量流**（20 维，原始 40 列奇数列）→ 独立 BiN；
- **衍生特征流**（104 维）→ 独立 BiN。

**两个变体对比（Table 1）**：
- **标准拼接版 PVSLOB**：三流 BiN 输出直接按特征维拼接回 `(100, 144)` → 线性映射 `144→144` + 可学习位置编码 → **4 头时空交替注意力 Transformer 主干**（Pair 1 时间注意力↔特征注意力；Pair 2 瓶颈降维 `144→36` 通道、`100→25` 位置）→ 展平 `900 → 225 → 56 → 3`。固定训练 100 epochs，无权重平均。
- **交叉注意力融合版 PVSLOB (cross-attention)**：将价格/挂单量各投影至 72 维、衍生流投影至 144 维，先在价格与挂单量间施加双向交叉注意力（含残差与 LayerNorm）再拼衍生流；同时使用 **EMA 权重平均（衰减 0.999）** 与早停（patience=20）。

### 2.3 VGLOB：价差与失衡 FiLM 市场状态条件调制（Sec. 2.3, Fig. 3）

在保留 DeepLOB 卷积-Inception 主干输出 $H \in \mathbb{R}^{82\times 192}$ 的基础上，通过 **FiLM（Feature-wise Linear Modulation）** 显式注入瞬时盘口状态：

$$\bar{s} = \frac{1}{100}\sum_{t} (p_{t}^{\mathrm{ask},1} - p_{t}^{\mathrm{bid},1}), \qquad \bar{o} = \frac{1}{100}\sum_{t} \frac{v_{t}^{\mathrm{bid},1} - v_{t}^{\mathrm{ask},1}}{v_{t}^{\mathrm{bid},1} + v_{t}^{\mathrm{ask},1}}$$

**关键工程防错细节**：上述 $\bar{s}$ 与 $\bar{o}$ **必须从保留原始物理尺度与正挂单量的 `DecPre` 表示计算**（若直接从 ZScore 标准化输入计算，负值/近零挂单量会彻底扭曲 OBI 分母与价差物理量纲！）。两项统计量分别按训练集均值/标准差独立标准化（避免联合归一化淹没幅值），经线性层 `2 → 384` 输出通道级缩放与平移参数 $\gamma, \beta \in \mathbb{R}^{192}$，在所有 82 个时间步施加统一残差仿射调制：

$$H' = (1 + \gamma)\odot H + \beta$$

残差参数化 $1+\gamma$ 确保初始化接近恒等映射。随后接原 LSTM（64 单元）与线性分类头。

### 2.4 SAL：Top-k 稀疏自注意力混合架构（Sec. 2.4, Fig. 4）

在 DeepLOB 卷积-Inception 输出 `(82, 192)` 与 LSTM 之间插入 **2 层多头稀疏自注意力**（每层 **4 头**，残差 + LayerNorm，无 FFN 与额外位置编码）：每个查询位置仅保留最大的 **`top-k = 20`** 个注意力得分（其余置 $-\infty$ 后 softmax，覆盖 82 步中最关键的 ~24% 时刻）。**注意：注意力未加因果掩码**（在整个 100 快照历史输入窗内部双向交互，但严格不跨入未来标签区）。输出序列完整送入 LSTM（64 单元）接 `dropout=0.1` 与分类头。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 防泄露评估协议与类别不平衡（Sec. 3.1–3.2, Table 2）

- **基准数据**：FI-2010 NoAuction（5 只芬兰股票，10 个交易日）。前 7 日训练文件按顺序 **80% 训练 / 20% 验证**，中间设置 **100 窗口 embargo 隔离带**（PVSLOB 因切窗差 1 为 99 窗口）防标签泄露。测试集为第 8–10 日，**按日独立切窗**（禁止跨日），每个视界均含 **139,290** 个测试窗。
- **类别极度随视界变化**：`k=10` 时 Stationary 占 **71%**（Up 21,054 / Stationary 98,534 / Down 19,702）；`k=50` 为 `38,324 / 65,969 / 34,997`；`k=100` 近乎均衡（`47,835 / 48,023 / 43,432`）。因短周期 Accuracy 被 Stationary 主导失真，统一以 **Macro-F1**（三类非加权均值）做检查点选择与评测指标，跑 3 个随机种子（42, 1, 2）。
- **模型特定训练超参（Table 2，均使用 Adam $\epsilon=10^{-8}$, wd $10^{-4}$, grad clip 1.0）**：DeepLOB（lr `1e-2`, bs 64, Cosine, patience 10）、VGLOB（lr `1e-2`, bs 64, Cosine, patience 100）、SAL（lr `3e-3`, bs 64, Cosine, patience 10）、PVSLOB（lr `1e-4`, bs 256, 无调度, 无早停）、PVSLOB cross-attn（lr `1e-4`, bs 256, 无调度, patience 20, EMA 0.999）。

### 3.2 完整实验结果（Table 3, Page 7 视觉核验精确值）

| 视界 | 模型 | Accuracy (%) | Macro-F1 (%) | ΔF1 vs Baseline (pp) |
|---|---|---:|---:|---:|
| `k = 10` | DeepLOB (baseline) | 87.03 ± 1.20 | 77.74 ± 1.36 | – |
| `k = 10` | **VGLOB** | **88.51 ± 0.45** | **81.38 ± 0.52** | **+3.64** |
| `k = 10` | SAL | 87.89 ± 0.28 | 79.74 ± 0.39 | +2.00 |
| `k = 10` | PVSLOB | 88.31 ± 0.27 | 81.35 ± 0.21 | +3.61 |
| `k = 10` | PVSLOB (cross-attention) | 87.56 ± 0.38 | 80.56 ± 0.44 | +2.82 |
| `k = 50` | DeepLOB (baseline) | 88.47 ± 0.62 | 87.43 ± 0.71 | – |
| `k = 50` | **VGLOB** | **91.51 ± 0.24** | **90.91 ± 0.19** | **+3.48** |
| `k = 50` | SAL | 90.70 ± 0.64 | 90.00 ± 0.88 | +2.57 |
| `k = 50` | PVSLOB | 89.88 ± 0.13 | 89.38 ± 0.15 | +1.95 |
| `k = 50` | PVSLOB (cross-attention) | 88.64 ± 0.29 | 88.15 ± 0.34 | +0.72 |
| `k = 100` | DeepLOB (baseline) | 89.21 ± 0.80 | 89.18 ± 0.94 | – |
| `k = 100` | VGLOB | 91.16 ± 0.23 | 91.14 ± 0.27 | +1.96 |
| `k = 100` | SAL | 90.50 ± 0.75 | 90.48 ± 0.90 | +1.30 |
| `k = 100` | **PVSLOB** | **92.40 ± 0.11** | **92.41 ± 0.12** | **+3.23** |
| `k = 100` | PVSLOB (cross-attention) | 91.56 ± 0.11 | 91.57 ± 0.12 | +2.39 |

**错误结构与收敛诊断（Sec. 3.3.1–3.3.2）**：
- **PVSLOB 在 `k=100` 大幅削减致命方向反转错误（seed 42）**：Up→Down 由 `3,434` 降至 **`1,114`**，Down→Up 由 `2,456` 降至 **`1,354`**，合计由 `5,890` 骤降至 **`2,468`（-58%）**。其最大残余错误为 Stationary 误判为方向（Up 2,573 / Down 2,252），是唯一两类方向 F1 均高于 Stationary（91.41%，Up 93.08%）的模型（Fig. 5）。VGLOB 与 SAL 的反转错误分别为 `4,766` 与 `4,728`。
- **显著负面发现**：显式价量双向交叉注意力融合版 PVSLOB 在 `k=10/50/100` 上分别落后简单拼接版 **`0.79 / 1.23 / 0.84 pp`**，说明后续时空交替 Transformer 主干已足以隐式捕获价量交互。
- **最佳验证轮次差异大**：PVSLOB 在 `k=100` 第 **21–27** 轮即达峰后过拟合回落（极度依赖检查点早停），VGLOB 则持续提升至第 **88–94** 轮。

### 3.3 审计警示与方法论局限

1. **不可直接跨论文横向比数**：原 DeepLOB（0.8340）、TransLOB（0.8866）、TLOB（92.81）均使用不同的特征维度、切分协议与样本加权 F1（weighted-F1），不可直接与本文 144 维 Macro-F1 对比。
2. **训练配方未严格对齐（关键局限）**：Table 2 显示各模型使用了不同的学习率、批次大小、调度器与早停策略（尤其 PVSLOB 与 VGLOB 优化配方差异明显），因此 Table 3 反映的是“完整配置对比”而非纯粹隔离的架构消融。
3. **缺少关键消融实验**：作者明确列出待补实验——VGLOB 的 spread/OBI 置乱与单变量消融、PVSLOB 的共享 BiN 对照、SAL 的 `top-k` 敏感性检验。
4. **单一老旧小样本基准与零交易模拟**：FI-2010 仅为 2010 年芬兰 5 只股票共 10 天数据（Prata et al. 2024 已证实 FI-2010 表现会在现代数据大幅跳水；Briola et al. 2025 证实高分类 F1 不等于可盈利成交）。本文**完全未进行扣费/点差/冲击感知交易回测**，未报告 Sharpe、换手率或收益指标。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **hft_maker（高频做市 / LOB 预测）** | `approx_500ms` | 仅需多档盘口快照（十档最优，五档可降维适配，**不强制依赖 L3 逐笔委托**）。开源代码完备，工程改造成本低。 | **两项极具工程性价比的归纳偏置可立即移植**：(1) **短周期报价/微价格方向预测（k=10–50）优先引入 VGLOB 式 FiLM 状态门控**——务必用原始物理尺度（未 ZScore）计算价差与 OBI 注入；(2) **较长周期库存倾斜/方向过滤（k=100+）优先采用 PVSLOB 式“价/量/衍生三流独立 BiN 归一化”**，尤其关注其把致命方向反转错误压低 58% 的特性（对做市商大幅降低逆向扛单损失）。但部署前必须在自有最新合约上按统一超参重训，并用扣费滑点模拟器重验经济价值。 |
| **Futures（期货 CTA / 股指 / 商品 / 国债）** | `approx_500ms` | 国内期货主力提供 **500ms 五档快照**（20 维原始价量 + 衍生特征如多档 OBI/OFI/微价格/价差，完全替代十档 40 维；无法复现事件级 L3 队列变化）。 | 可直接用作 **日内分钟/秒级执行择时子模块**（挂单/吃单触发器），**不建议直接替代日频 CTA 趋势信号**。特别提醒：结合同批 `2607.01550`，在大 tick（稠密五档）期货合约上五档盘口深度信息密度远高于小 tick 合约，VGLOB/PVSLOB 应按 `Ψ/σ` 分层训练而非全品种混训，且须将标签阈值 `0.002`（20 bps，适合芬兰小股票）重标定为对应期货合约的 **tick 数或波动率倍数**（如 ±1 tick）。 |
| **Ashare_LFT（A 股低频/多因子）** | `approx_500ms` | 国内 A 股 **3 秒十档 Level-2 快照** 与论文 10 档盘口结构完全同构（40 维原始价量 + 104 维衍生特征），**可直接复用 PVSLOB/VGLOB 架构**，但时间粒度（3s vs 毫秒级事件）完全不同。 | 不直接用于低频选股，而适用于两类场景：(1) **A 股日内 T+0 / 算法执行（VWAP/TWAP 挂撤单优化）**；(2) 将 PVSLOB 每日输出的方向概率分布/反转错误残差按成交量加权汇总为**日频微观结构 Alpha 特征**（如日内预测上行概率均值/尾盘买压强度）。须严格按交易日隔断切窗并加入标签视界 embargo 防泄露。 |
