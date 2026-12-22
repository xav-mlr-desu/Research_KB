---
schema_version: '2.0'
doc_id: paper_mason_2024_enhanced_mom_tft
title: Enhanced Momentum with Momentum Transformers（基于动量 Transformer 的美股权益迁移实证）
source_type: academic_paper
institution: Columbia_University
institution_type: academic
source_channel: CTA-Quant-Papers (GitHub)
series: Columbia DSI/EE Course Project
authors:
- Max Mason
- Waasi A Jagirdar
- David Huang
- Rahul Murugan
report_date: '2024-05-01'
year: '2024'
publish_date: '2024-05-01'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- futures_commodity
- futures_index
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: ai_ml_infrastructure
strategy_tracks:
- cta_trend_momentum
- dl_rl_gp_mining
- cs_multifactor
economic_l1:
- momentum_trend
- ml_composite_meta
economic_l2:
- ts_momentum
- dl_sequence_embedding
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- deep_learning
- time_series_signal
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/MaxMason42/DDMIF_Final_Project
digest_rel_path: digests/2024/Columbia_University/2024-05-01_mason_enhanced_momentum_transformers.md
abstract: 论文将 Oxford-Man 经典的 Decoder-Only Temporal Fusion Transformer 动量框架（Wood et al., 2022, arXiv:2112.08534）由低相关期货池迁移至美股跨行业大盘股池（CRSP/Compustat 9 个 SIC 行业各取市值前 5），系统测试窗口长度（252 vs 378）、注意力头数（4 vs 6）及 21 日变点检测（CPD）消融。2020–2023 扩展窗口样本外实证显示：原版无 CPD 的 TFT(252,4) 表现最优，4 年平均年化收益 4.14%、波动 3.72%、夏普 1.12、Sortino 1.64、最大回撤 3.90%，大幅跑赢传统 MACD 动量（-1.07% / 夏普 -0.18）并在风险调整收益上优于纯多头（4.04% / 夏普 0.57 / 波动 9.05%）；但在高波动个股上 21 日 CPD 频繁误触发反而削弱性能，扩大窗口至 378 或将每行业持股增至 10 只均因过拟合与高协方差导致业绩下滑。
---

# Enhanced Momentum with Momentum Transformers（基于动量 Transformer 的美股权益迁移实证）

## 1. 元数据与来源说明

- **原始标题**：*Enhanced Momentum with Momentum Transformers*
- **作者与机构**：Max Mason、David Huang（Data Science Institute, Columbia University）；Waasi A Jagirdar、Rahul Murugan（Electrical Engineering, Columbia University）；课程指导教师 Naftali Cohen。
- **发表/完成日期**：`2024`（引用 2024 年 7 月文献及 2023 全年样本外数据；PDF 未印精确月份，记为 `2024-05-01` 学术项目归档口径）。
- **开源代码仓库**：`https://github.com/MaxMason42/DDMIF_Final_Project`（上游基线：`kieranjwood/trading-momentum-transformer`）。
- **原始 PDF**：`raw_sources/github/track_a/CTA-Quant-Papers/06_Enhanced_Momentum_Transformers_Mason2024.pdf`（7 页）。
- **核验口径**：`pdftotext -layout` 全文 7 页提取，完整核对 Table 1 全部分年度（2020–2023）与 4 年均值指标。

---

## 2. 核心逻辑、架构改动与实现口径

### 2.1 模型结构与优化目标（继承并扩展 `arxiv_2112_08534`）

1. **Decoder-Only Temporal Fusion Transformer（TFT）**：
   - 输入特征 $u_T$（窗口长度 $T \in \{252, 378\}$）仅来自收盘价派生的经典动量/MACD 与（可选）变点检测特征，静态编码器 $s_c$ 编码行业/资产类别；
   - 网络流水线：LSTM 序列编码层 $\rightarrow$ Variable Selection Network（VSN，过滤低信噪比特征）$\rightarrow$ Gated Residual Network（GRN + GLU 门控线性单元 + Add & Norm 残差跳跃连接）$\rightarrow$ Multi-Head Attention（$H \in \{4, 6\}$ 个注意力头）$\rightarrow$ GRN/GLU $\rightarrow$ 全连接层 + $\tanh(\cdot)$ 输出连续仓位 $y_t \in [-1, 1]$；
   - **端到端损失函数**：直接最小化组合负夏普比率 $-\text{Sharpe}(\{R_t\})$。
2. **权益股票池与数据清洗（Section 3–4）**：
   - 选股范围：CRSP 与 Compustat 以 `cusip` 联表，在 9 个大类 SIC 行业（农林渔 0100–0199、采矿 1000–1499、建筑 1500–1799、制造 2000–3999、交运通信公用 4000–4999、批发 5000–5199、零售 5200–5999、金融地产 6000–6799、服务 7000–8999）中各取市值前 5 只股票（试图跨行业降相关性；扩容测试每行业前 10 只时表现大幅恶化）；
   - **PIT 数据泄漏排查（Section 3.1 工程警示）**：部分公司存在多类别股票记录，导致同一交易日出现多条记录，初始对目标变量向后移动 1 交易日（`.shift(-1)`）时发生严重前视泄漏、产出虚高夏普；去重修复后方得真实 PIT 业绩；
   - **CPD 算力瓶颈**：因 21 日窗口 Gaussian Process CPD 每股耗时 ~30 分钟、占内存 >12 GB，无法跑 126 日长窗口 CPD，且总样本从 10 年缩减为 7 年（2017–2023），验证集占比从 10% 提高至 20%；CPD 输出 `cp_location`、`cp_location_norm`、`cp_score`。

### 2.2 扩展窗口样本外实证结果（Table 1，2020–2023）

采用年度扩展窗口训练（初始训练/验证 2017–2019 测 2020，逐年滚至 2017–2022 测 2023）。**关键注意：Table 1 未报告是否扣除交易手续费与滑点（且未明示波动率目标化参数，按原论文口径估计为低目标波缩放）；`Average` 行为 2020–2023 四个单年指标的算术平均。**

| 策略模型（窗口 $T$, 头数 $H$） | 2020 收益 / 夏普 | 2021 收益 / 夏普 | 2022 收益 / 夏普 | 2023 收益 / 夏普 | 4 年均值收益 | 均值波动 | 均值夏普 | 均值 Sortino | 均值最大回撤 |
| :--- | :---: | :---: | :---: | :---: | ---: | ---: | ---: | ---: | ---: |
| Long-Only | 0.47% / 0.09 | 10.93% / 1.36 | -5.43% / -0.53 | 10.17% / 1.34 | 4.04% | 9.05% | 0.57 | 0.85 | 9.72% |
| Classical Momentum (MACD) | -9.35% / -1.65 | 6.59% / 1.13 | -2.02% / -0.36 | 0.50% / 0.17 | -1.07% | 5.08% | -0.18 | -0.15 | 5.60% |
| LSTM-CPD | 0.23% / 0.09 | 7.46% / 1.43 | -0.83% / -0.26 | 2.87% / 0.72 | 2.43% | 3.87% | 0.49 | 0.73 | 3.94% |
| **$\text{TFT}_{252,4}$（最优）** | **8.42% / 1.13** | **3.11% / 1.95** | **0.53% / 0.31** | **4.49% / 1.09** | **4.14%** | **3.72%** | **1.12** | **1.64** | **3.90%** |
| $\text{TFT}_{378,4}$ | 6.36% / 0.77 | 3.54% / 1.10 | -1.93% / -0.79 | 2.16% / 0.79 | 2.53% | 4.21% | 0.47 | 0.67 | 4.16% |
| $\text{TFT}_{252,6}$ | 7.88% / 0.98 | 6.53% / 1.25 | -1.38% / -0.34 | 2.36% / 0.50 | 3.85% | 5.53% | 0.60 | 0.86 | 5.38% |
| $\text{TFT-CPD}_{252,4}$ | 4.68% / 0.67 | 6.50% / 1.69 | 0.71% / 0.17 | 2.60% / 0.97 | 3.62% | 4.62% | 0.88 | 1.26 | 4.19% |
| $\text{TFT-CPD}_{378,4}$ | 3.37% / 0.65 | 9.29% / 1.62 | -1.85% / -0.57 | 2.10% / 0.82 | 3.23% | 4.17% | 0.63 | 0.94 | 3.45% |
| $\text{TFT-CPD}_{252,6}$ | 5.57% / 1.27 | 6.54% / 1.48 | 1.15% / 0.32 | 2.60% / 0.55 | 3.96% | 4.32% | 0.91 | 1.31 | 3.74% |

### 2.3 核心消融结论与局限性审计

1. **短窗口 CPD 在高波权益上负贡献**：个股波动率远高于多资产期货池（Long-Only 波动 9.05% vs 原论文 6.73%），21 日 CPD 几乎持续输出高置信变点告警（噪音化），导致无 CPD 的 $\text{TFT}_{252,4}$ 全面领先 $\text{TFT-CPD}$；不过在引入 CPD 噪音时，将注意力头从 4 增至 6（$\text{TFT-CPD}_{252,6}$）微幅改善夏普（`0.88 → 0.91`），尤其在 2020/2022 动荡年提升明显。
2. **扩窗（252→378）引发过拟合**：在仅 3–6 年训练样本下，将序列长度拉长至 378 天显著削弱样本外夏普（`1.12 → 0.47`）。
3. **关键方法论缺陷**：未明确披露交易成本与换手率；未做市值/行业/风格中性化；按 2023 截面还是 PIT 逐年选前 5 大市值公司未交代清楚（存在潜在幸存者偏差）；且作者坦承 4.14% 绝对年化仅略胜纯多头 4.04%，主要优势体现在波动与回撤压缩（3.90% vs 9.72%）。

---

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：
  - *重要反面实证*：证明直接把期货时序动量 TFT 搬到高波动个股上，收益衰减剧烈（夏普从 2.00–2.62 跌至 1.12）且 21 日短窗 CPD 产生大量假阳性；在 A 股个股端（波动更高且存在 T+1/涨跌停限制）**不应照搬单股 TSMOM-TFT**，更适合降维应用于 **宽基/行业 ETF 池**，并须叠加风格/市值特征与交易成本惩罚项。
  - *工程红线*：复现多股时序表时，必须按 `(instrument_id, date)` 唯一主键去重后再做 `groupby(id).shift(-1)`，杜绝同类多股代码引起的前视泄漏。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - *可直接用于分钟/日频 CTA*：**强确认原版架构**——印证了低相关期货组合才是 Momentum Transformer 的主战场；超参选型上验证了 `T=252, heads=4` 在有限训练年份下比 `T=378` 更稳健，若品种波动极高（如国内化工/黑色/锂矿），应谨慎启用短窗 21d CPD 或配合 126d 长窗 CPD 与多头注意力抑噪。
  - *可用 500ms 五档快照近似替代 L3*：无微观盘口依赖。
  - *依赖逐笔委托无法直接复现*：无。
- **高频做市/执行（`hft_maker`）**：不适用（日频收盘调仓趋势策略）。
- **可直接落地的候选模型/信号清单**：
  1. `TFT_252_H4_NoCPD`：Decoder-Only TFT（$T=252, H=4$，无短窗 CPD，Sharpe Loss 端到端仓位输出 $\tanh \in [-1, 1]$）；
  2. `TFT_CPD21_H6`：高波动资产加入 21d CPD 特征时配套增加注意力头数至 $H=6$ 以抗变点噪声；
  3. `PIT_Duplicate_Key_Guard`：多资产面板构造预测标签前的唯一 `(entity, date)` 主键防泄漏检查规则。
