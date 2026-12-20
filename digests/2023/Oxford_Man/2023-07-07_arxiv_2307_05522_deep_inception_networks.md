---
schema_version: '2.0'
doc_id: arxiv_2307_05522
title: 'Deep Inception Networks: A General End-to-End Framework for Multi-asset Quantitative Strategies'
source_type: academic_paper
institution: Oxford_Man
institution_type: academic
source_channel: arXiv
series: Oxford-Man Quantitative Finance
authors:
- Tom Liu
- Stephen Roberts
- Stefan Zohren
report_date: '2023-07-07'
year: '2023'
publish_date: '2023-07-07'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- futures_commodity
- futures_index
- futures_treasury
- fx_crypto
- equity
applicable_assets:
- futures_commodity
- futures_index
- futures_treasury
- equity
- etf_lof
- fx_crypto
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
- cs_multifactor
- dl_rl_gp_mining
economic_l1:
- ml_composite_meta
- momentum_trend
economic_l2:
- dl_sequence_embedding
- multi_factor_combiner
- ts_momentum
- lead_lag_spillover
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- deep_learning
- time_series_signal
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- arXiv:2307.05522v1
source_url: https://arxiv.org/abs/2307.05522
digest_rel_path: digests/2023/Oxford_Man/2023-07-07_arxiv_2307_05522_deep_inception_networks.md
abstract: 提出深度 Inception 网络（Deep Inception Networks, DINs）通用端到端多资产量化框架，仅以 63 日 EWMA 波动率标准化日收益矩阵（T×N_A）为输入，摒弃手工特征工程，通过可替换的特征提取器（OrigCIM、FlexCIM、DeepLOB、AxialLOB）与仓位生成器（LSTM、TFT）联合优化扣费后组合夏普比率与基准相关性惩罚。在 50 个跨资产期货（2005-2022 样本外）上，OrigCIM-TFT 取得夏普 2.95（多头基准 0.37）、盈亏平衡成本 4.82 bps；在股票与加密货币等高正相关资产上，仅提纯时序特征的 DeepLOB-TFT 最优（夏普分别 1.20 与 1.02，加密货币盈亏平衡成本 29.91 bps）。
---

# Deep Inception Networks: A General End-to-End Framework for Multi-asset Quantitative Strategies

## 1. 元数据与来源说明

- **标题**：Deep Inception Networks: A General End-to-End Framework for Multi-asset Quantitative Strategies
- **作者**：Tom Liu, Stephen Roberts, Stefan Zohren
- **机构**：University of Oxford / Oxford-Man Institute of Quantitative Finance（`Oxford_Man`）
- **发布日期**：2023-07-07（`arXiv:2307.05522v1 [q-fin.TR]`）
- **来源链接**：https://arxiv.org/abs/2307.05522
- **本地核验文件**：`/home/xav/project/Research_KB/raw_sources/github/track_a/CTA-Quant-Papers/08_Deep_Inception_Networks_Liu2023.pdf`（17 页）
- **核验方式**：`pdftotext -layout` 全文提取 + p.5（Exhibit 2–4 架构图）转 PNG 视觉复核。
- **核心贡献**：继承并扩展 DMN / Momentum Transformer / STMOM 脉络，以“语义受限的定制 Inception 卷积核（FE）+ 序列注意力仓位网络（PS）+ 相关性正则化组合夏普损失”实现零手工特征、跨资产可迁移、并通过 VSN 与 TFT 注意力权重提供局部可解释性。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 输入输出与组合收益口径（Eq. 1–2）

每个时间步 $t$，DIN 接收 3 个尺寸均为 $(T \times N_A)$ 的矩阵（$T=100$，$N_A$ 为资产数量）：
1. **标准化历史收益 $X_t$**：日收益除以 63 日 EWMA 标准差 $\frac{r_{i,t}}{\sigma_{i,t}}$，末行为 $t-1 \to t$；
2. **未来收益 $Y_t^{(1)}$**：$X_t$ 前移 1 日并缩放到目标波动率 $\sigma_{\text{tgt}} = 15\%$；
3. **波动率缩放系数 $Y_t^{(2)}$**：$\frac{\sigma_{\text{tgt}}}{\sigma_{i,t}}$（仅用于评估损失函数）。

组合扣费日收益（Eq. 1）：
$$R_{p,t+1} = \frac{\sigma_{\text{tgt}}}{N_A} \sum_{i=1}^{N_A} \left( \frac{w_{i,t}}{\sigma_{i,t}} r_{i,t+1} - C \left| \frac{w_{i,t}}{\sigma_{i,t}} - \frac{w_{i,t-1}}{\sigma_{i,t-1}} \right| \right)$$

> 注：原文实验同时对比是否使用资产层波动率缩放（Volatility scaling = Yes/No）；对于 DIN，**不做资产层显式波动率缩放**（即直接输出组合权重 $w_{i,t} \in [-1, 1]$）反而全面优于显式缩放，模型可自主学会更优风险加权。

**核心损失函数（Eq. 2）**：
$$\text{Loss} = -\sqrt{252} \cdot \frac{\text{Mean}(R_{p,t})}{\text{Std}(R_{p,t})} + K \cdot |\rho|$$
其中 $\rho$ 为策略收益 $R_{p,t}$ 与等权多头基准收益 $R_{b,t}$ 的皮尔逊相关系数；$C$ 控制换手惩罚（验证集固定 $C_{\text{valid}}=K_{\text{valid}}=0$），$K$ 防止模型通过增大对市场多头静态暴露来“作弊式”降低换手率。

**盈亏平衡交易成本（BRK，Appendix C Eq. 6）**：
$$\text{BRK} = \frac{\sum_{t=1}^{T}\sum_{i=1}^{N_A} \frac{w_{i,t}}{\sigma_{i,t}} r_{i,t+1}}{\sum_{t=1}^{T}\sum_{i=1}^{N_A} \left|\frac{w_{i,t}}{\sigma_{i,t}} - \frac{w_{i,t-1}}{\sigma_{i,t-1}}\right|}$$

### 2.2 四类特征提取器（FE）与两类仓位网络（PS）

**特征提取器（FE）对比（经 p.5 Exhibit 2–4 图像复核）**：
1. **DeepLOB（TS only）**：借用高频 LOB 经典架构，仅提取单资产时间维卷积特征（`1×1 -> 3×1`、`1×1 -> 5×1`、`Maxpool 3×1 -> 1×1`，LeakyReLU），无资产跨截面交互。
2. **AxialLOB（轴向注意力）**：用轴向注意力替代 CNN 捕捉长程依赖（受显存限制 $N_H \in \{16,32,48,64\}$）。
3. **OrigCIM（Original Custom Inception Module）**：单层并行 4 路分支，ELU 激活、**不做池化**以保留精确时序与资产定位：
   - TS 分支：`(ts_filter_length × 1)`
   - CS 分支：`(1 × N_A)`
   - TS & CS 联合分支：`(ts_filter_length × N_A)`（可捕捉领先滞后效应）
   - 原始收益透传分支：`(1 × 1)`
   每路 $n_{\text{filters}}$ 个滤波器，输出 $(T \times N_A \times N_F)$（$N_F = 4 \cdot n_{\text{filters}}$），经两级 $1 \times 1$ CNN 降维至 $(T \times N_A)$。缺陷：参数量随 $N_A$ 近似线性增长，资产数变化须重训。
4. **FlexCIM（Flexible Custom Inception Module）**：用 $n_{\text{filter\_layers}}$ 层小卷积核链式堆叠，复杂度与 $N_A$ 无关，第二级降维替换为 **Variable Selection Network（VSN）** 以动态输出各特征类型的时变重要性权重 $\nu_{t,j}$。
   > **图表-正文勘误提示（经 p.5 Exhibit 4 图像复核）**：p.6 正文将 FlexCIM 的 CS、TS 与联合卷积核尺寸误写为 `(5×1)`、`(1×10)`、`(5×10)`；但 Exhibit 4 架构图中纵向时间轴（height=$T$）上的核明确画为 `(5×1)`（时序）、横向资产轴（width=$N_A$）上的核画为 `(1×10)`（截面）、二维块为 `(5×10)`（联合）。实际实现应按时间轴 5、资产轴 10 理解。

**仓位生成器（PS，Exhibit 3 & Appendix B）**：
- **LSTM**：直接接收 FE 输出 $(T \times N_A)$，映射为下一期 $N_A$ 个仓位权重；复杂度 $O(z^{1.24})$（$z = \Delta N_H$）。
- **TFT（Temporal Fusion Transformer）**：在 $(T \times N_A)$ 上拼接 7 个日期与静态特征（距起点天数、月、年、星期几、月内日、年内周、数据集 ID，均无未来信息泄露），经 LSTM + 多头自注意力（4 heads）+ Sharpe 损失仅输出 $t+1$ 一步仓位；复杂度 $O(z^{1.71})$。

### 2.3 数据集、训练与核心实证结果

- **4 类资产池（Exhibit 14 & Appendix D）**：
  - 期货：Pinnacle 50 个跨资产连续合约，2000-01 至 2022-10（样本外 2005–2022，每 5 年扩展窗口）；
  - 股票：Compustat 欧洲蓝筹 EURO STOXX 50（无幸存者偏差，测试期前最后一周定池），2001-01 至 2022-12（样本外 2005–2022）；
  - 加密货币：CMC 前 25 剔除稳定币后再按 BitInfoCharts 数据完备性筛出 8 币种（BCH/BTC/BTG/DASH/DOGE/ETC/ETH/LTC），2018-01 至 2023-03（样本外 2019–2023，1 年扩展窗口）；
  - 外汇：FRB 19 对现货汇率（AUD, BRL, CAD, CHF, DKK, EUR, GBP, HKD, INR, JPY, KRW, MXN, NOK, NZD, SEK, SGD, THB, TWD, ZAR），2000-01 至 2023-01（样本外 2005–2023）。
- **预处理与集成**：价格按 252 日 EWMA 标准差缩尾至 ±5σ；剔除训练集缺失 $>10\%$ 资产；每组超参取 **5 个随机种子集成平均**；超参调优使用 Hyperband（OrigCIM/AxialLOB）或 Bayesian Optimization（FlexCIM/DeepLOB），最大 250 epochs，早停 25 epochs，序列长 $T=100$，搜索网格 $C \in \{0, 0.5, 1, 2, 5\}$ bps、$K \in \{0, 1, 2, 5\}$。

**跨资产期货样本外表现（组合层目标波动率 15%，0 成本，来源：Exhibit 5 & Exhibit 18）**：

| 策略/变体 | 调优 | 资产层Vol缩放 | MAR (%) | DDEV (%) | MDD (%) | Sharpe | Sortino | Calmar | CORR (%) | BRK (bps) | PSR (%) | HR (%) | PNL |
| :--- | :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **OrigCIM-TFT** | HB | No | **53.8** | 8.7 | 13.8 | **2.95** | **5.09** | 3.90 | 11.0 | 4.82 | 100.0 | 57.4 | 1.09 |
| OrigCIM-TFT | BO | No | 49.8 | **8.6** | **10.6** | 2.77 | 4.85 | **4.70** | 4.7 | 4.83 | 100.0 | 56.1 | **1.11** |
| OrigCIM-TFT | HB | Yes | 44.5 | 9.1 | 21.6 | 2.53 | 4.19 | 2.06 | 15.6 | 2.64 | 100.0 | 57.6 | 1.07 |
| OrigCIM-LSTM | HB | No | 30.4 | 9.1 | 33.8 | 1.85 | 3.06 | 0.90 | 3.8 | 4.25 | 100.0 | 53.6 | 1.09 |
| JT LS (CSMOM) | - | Yes | 9.2 | 10.7 | 25.9 | 0.66 | 0.93 | 0.36 | -2.7 | 5.81 | 99.7 | 52.0 | 1.02 |
| LM LS (LambdaMART) | RS | Yes | 15.6 | 10.3 | 35.8 | 1.04 | 1.52 | 0.44 | 2.8 | 1.58 | 100.0 | 52.9 | 1.03 |
| MOP LO (TSMOM) | - | Yes | 9.6 | 10.8 | 25.0 | 0.69 | 0.95 | 0.39 | 72.3 | 5.65 | 99.8 | 53.9 | 0.98 |
| BAZ LO (MACD) | - | Yes | 8.5 | 10.9 | 32.2 | 0.62 | 0.86 | 0.27 | 73.9 | 6.97 | 99.5 | 54.2 | 0.97 |
| CMB VS | - | Yes | 16.6 | 10.6 | 22.3 | 1.10 | 1.55 | 0.74 | 50.0 | 3.73 | 100.0 | 55.6 | 0.98 |
| Long-only | - | Yes | 4.4 | 10.9 | 41.6 | 0.37 | 0.50 | 0.11 | - | - | 93.8 | 52.8 | 0.98 |

**交易成本敏感性（期货 Exhibit 7，Sharpe 比率）**：OrigCIM-TFT (HB, No VS) 在 $C = 0,1,2,3,4,5$ bps 下夏普依次为 `2.95, 2.34, 1.72, 1.11, 0.50, -0.11`；在 $C \le 4$ bps 时跑赢全部基准，超过 4 bps 后 Long-only (0.37) 最优。

**跨资产类 FE 选型规律（Exhibit 10–11，统一 TFT PS、无资产层 VS、0 成本）**：

| DIN 变体 | Futures Sharpe / MDD / BRK | Equity Sharpe / MDD / BRK | Crypto Sharpe / MDD / BRK | FX Sharpe / MDD / BRK |
| :--- | :---: | :---: | :---: | :---: |
| OrigCIM-TFT (HB) | **2.95** / 13.8% / **4.82** | 1.15 / **23.9%** / 2.36 | 0.06 / 26.4% / 0.93 | 1.27 / 26.4% / 1.62 |
| FlexCIM-TFT (BO) | 2.33 / **13.5%** / 4.31 | 0.92 / 27.9% / 1.99 | 0.25 / 32.5% / 5.06 | **1.49** / 27.2% / 1.56 |
| DeepLOB-TFT (BO) | 2.32 / 20.1% / 4.05 | **1.20** / 24.4% / **2.93** | **1.02** / **14.4%** / **29.91** | 1.19 / 23.0% / 2.00 |
| AxialLOB-TFT (HB) | 0.36 / 38.6% / 0.71 | 0.70 / 26.1% / 1.30 | -0.10 / 37.2% / -2.41 | 1.17 / **22.1%** / **2.76** |
| Long-only (No VS) | 0.29 / 54.2% / - | 0.34 / 40.2% / - | 0.72 / 25.4% / - | 0.42 / 45.3% / - |

核心结论：**相关性异质聚类明显的资产（期货、外汇）适合包含截面特征的 OrigCIM/FlexCIM；整体高度同涨同跌的资产（股票指数成分股、加密货币）适合纯时序特征的 DeepLOB**。

**可解释性案例（Exhibit 8–9）**：
- **TFT 注意力权重**：2020 年 3 月 COVID 暴跌后，注意力峰值集中于历史上“急跌后修复”的相似形态时段，而非紧邻的熊市区间。
- **FlexCIM VSN 权重**：2008 年雷曼破产前后，特征权重从 1 日短期原始收益转向 5 日 TS 特征；2022 年俄乌冲突叠加美联储激进加息后，21 日长周期 TS 特征迅速主导权重。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：
  - 论文在欧洲蓝筹股（50 只）验证了 **DeepLOB-TFT（夏普 1.20、BRK 2.93 bps）优于含截面的 OrigCIM/FlexCIM**，原因在于股票截面正相关性过高。
  - 迁移提示：A 股双边交易成本（含印花税+佣金+冲击）通常在 10–25 bps 以上，远高于欧洲实验的 BRK 2.93 bps；直接按日频调仓无法盈利。必须配合**更强的换手惩罚 $C$**、**周频/5日预测标签**或将输出作为中低频选股打分叠加至低换手组合优化器；同时可引入 `volume`、基本面估值、资金流拓展输入张量从 $(T \times N_A)$ 到 $(T \times N_A \times N_I)$（作者在结论中亦将其列为未来方向）。

- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：原生为跨资产期货日频 CTA 架构！国内期货市场拥有 50+ 活跃品种且横跨黑色、能化、化工、有色、贵金属、农产品、股指、国债等低相关聚类，与 Pinnacle 50 合约结构高度匹配，**OrigCIM-TFT / FlexCIM-TFT 是首选**。
  - 落地注意事项：① 实盘手续费+滑点通常高于 1–2 bps，但多数主力品种（IF/IC/T/RB/CU/AU 等）可控制在 1–3 bps 附近，落在 OrigCIM-TFT 正收益区间（$C \le 4$ bps）内；② 新增上市品种会导致 OrigCIM 重训，工程生产建议优先采用资产数无关的 **FlexCIM-TFT**；③ 训练时严禁打乱 batch 顺序（保证换手成本项 Eq. 1 计算的是相邻交易日）。
  - **可用 500ms 五档快照近似替代 L3**：无 L3 依赖；若向日内高频延伸，可将 DeepLOB FE 直接接回五档快照序列。
  - **依赖逐笔委托无法直接复现**：无。

- **高频做市/执行 (`hft_maker`)**：
  - DeepLOB + TFT 思路天然源于高频 LOB（OrigCIM 去掉池化以保精确时间位置）；但 TFT 注意力复杂度达 $O(z^{1.71})$ 且序列长 $T=100$，不适合微秒级报价引擎。可在 100ms–1s 维度仅保留轻量化 `FlexCIM/DeepLOB` 编码器生成库存倾斜（inventory skew）与短期毒性（adverse selection）预测信号。

- **可直接落地的候选因子/信号表达式清单**：
  1. `KB_arxiv_2307_05522_01_VOL_NORM_DAILY_RET`：63 日 EWMA 波动率标准化日收益输入特征 $r_{i,t}/\sigma_{i,t}^{(63)}$。
  2. `KB_arxiv_2307_05522_02_ORIGCIM_TS_CS_FE`：OrigCIM 无池化四分支定制 Inception 卷积特征提取器（TS/CS/联合/原始）。
  3. `KB_arxiv_2307_05522_03_FLEXCIM_VSN_FE`：FlexCIM 资产无关堆叠卷积 + VSN 动态特征重要性权重 $\nu_{t,j}$。
  4. `KB_arxiv_2307_05522_04_SHARPE_TO_CORR_LOSS`：含换手费率 $C$ 与等权多头相关性惩罚 $K|\rho|$ 的组合夏普端到端损失函数。
  5. `KB_arxiv_2307_05522_05_DEEPLOB_TS_TFT`：适用于高正相关资产池（股票/加密）的 DeepLOB 纯时序特征 + TFT 仓位生成信号。
