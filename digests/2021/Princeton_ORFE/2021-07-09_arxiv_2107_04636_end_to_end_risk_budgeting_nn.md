---
schema_version: '2.0'
doc_id: arxiv_2107_04636
title: 端到端风险预算神经网络组合优化（End-to-End Risk Budgeting Portfolio Optimization with Neural Networks）
source_type: academic_paper
institution: Princeton_ORFE
institution_type: academic
source_channel: arXiv / Princeton University ORFE
series: Differentiable Optimization Portfolio Series
authors:
- A. Sinem Uysal
- Xiaoyue Li
- John M. Mulvey
report_date: '2021-07-09'
year: '2021'
publish_date: '2021-07-09'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- etf_lof
- equity
- rates_bond
- futures_commodity
applicable_assets:
- multi_asset
- etf_lof
- equity
- futures_commodity
- futures_index
- futures_treasury
- fx_crypto
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: asset_allocation_fof
strategy_tracks:
- allweather_risk_parity
- dl_rl_gp_mining
- etf_rotation_t0
economic_l1:
- ml_composite_meta
economic_l2:
- dl_sequence_embedding
- multi_factor_combiner
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- deep_learning
- convex_portfolio_opt
kb_status: tier1_verified
external_report_ids:
- arXiv:2107.04636v1
source_url: https://arxiv.org/abs/2107.04636
digest_rel_path: digests/2021/Princeton_ORFE/2021-07-09_arxiv_2107_04636_end_to_end_risk_budgeting_nn.md
abstract: 针对传统“先预测参数、再求解优化”两阶段组合优化的误差最大化缺陷，将风险预算（RB）凸优化问题作为可微隐式层（CvxpyLayers + PyTorch）嵌入前馈神经网络，构建直接以夏普比率或累计收益为训练目标的端到端（Model-based E2E）资产配置框架，并与黑盒直出权重的 Model-free 网络对比。进一步提出嵌入随机门控（Stochastic Gates）的资产筛选机制，以规避低波动低收益资产对风险平价组合的拖累。在 2011–2021 年 7 只美股/债券/商品 ETF（VTI、IWM、AGG、LQD、MUB、DBC、GLD）实证中（样本外 2017–2021/06，每 25 日用过去 150 日滚动重训，零交易成本），Model-based E2E-Sharpe 样本外年化收益 9.80%、波动率 7.30%、夏普比率 1.1559、最大回撤 9.49%，显著优于名义风险平价（夏普 0.7906）、等权（0.8331）及 Model-free E2E（0.3168）；叠加随机门控硬筛选（e2e-gate-with-filter）后样本外年化收益升至 12.33%、夏普提升至 1.2373（加入合成低波负收益资产时，名义 RP 夏普跌至 -3.5952，而 e2e-gate-with-filter 保持夏普 0.8929、年化收益 12.05%）。
---

# 端到端风险预算神经网络组合优化（End-to-End Risk Budgeting Portfolio Optimization with Neural Networks）

## 1. 元数据与来源说明

- **论文标题**：End-to-End Risk Budgeting Portfolio Optimization with Neural Networks
- **作者**：A. Sinem Uysal, Xiaoyue Li, John M. Mulvey（共一作者 Uysal & Li）
- **机构**：Department of Operations Research and Financial Engineering (ORFE), Princeton University（Mulvey 兼属 Bendheim Center for Finance & CSML）
- **版本与日期**：`arXiv:2107.04636v1 [q-fin.PM]`, 2021-07-09（封面日期 July 13, 2021，共 47 页）
- **原始 PDF**：`78_End_to_End_Risk_Budgeting_NN_Uysal2021.pdf`
- **来源链接**：`https://arxiv.org/abs/2107.04636`
- **核验方式**：全文 `pdftotext -layout` 核验公式 (1)–(7)、Tables 1–7、Algorithm 1，并对 PDF 第 18 页（式 5–7 KKT 隐式求导）与第 38 页（Figure 9 随机门控结构）进行页面渲染视觉复核。
  - **原文勘误记录**：① PDF p.18（印刷 p.17）式 (5) 拉格朗日函数将 `b_i ln(y_i)` 误印为 `b_i y_i` 且对偶约束项符号写作 `+\mu^T y`（正确应为 `-\mu^T y`，式 6 KKT 条件本身使用了 `b^T ln(y)` 与 `-\lambda b^T/y`）；② 式 (7) 矩阵将对角矩阵 `diag(b_i/y_i^2)` 简写为 `(b^T \frac{1}{y^2})I`，复现时应严格使用对角阵形式；③ 摘要与正文将样本外 Nominal RP 与 E2E-Sharpe 分别四舍五入为 `0.79` 与 `1.16`，Table 4/6 精确值为 `0.7906` 与 `1.1559`。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 端到端优化问题与可微风险预算隐式层（Section 3.1–3.3）

传统两阶段流程（预测参数 $\to$ 求解优化）存在目标失配与误差放大。本文采用任务驱动（task-loss）端到端表述（式 2）：

$$\min_{\theta} \;\mathbb{E}_{\mathcal{D}}\big[f(x, r, z^\star(x;\theta))\big] \qquad \text{s.t.}\quad z^\star(x;\theta) = \arg\min_{z\in\mathcal{Z}} \;\mathbb{E}_{\mathcal{D}}[c(x,z)]$$

将长仓风险预算凸规划嵌入为神经网络最后一层（基于 `PyTorch 1.8.1` + `CvxpyLayers 0.1.4`）：

$$y^\star(b) = \arg\min_{y \ge 0} \sqrt{y^\top \Sigma y} \quad \text{s.t.} \quad \sum_{i=1}^n b_i \ln(y_i) \ge c, \qquad z^\star = \frac{y^\star}{\|y^\star\|_1}$$

其中 $b = \mathrm{Softmax}(h_2) \in \Delta^n$ 由前馈网络生成，$c > 0$ 为任意正常数（作者明确引用 Richard & Roncalli 2019 说明未施加额外杠杆或个股权重上下界）。反向传播链式法则为：

$$\nabla_\theta R = \frac{\partial R}{\partial z^\star}\frac{\partial z^\star}{\partial y^\star}\frac{\partial y^\star}{\partial b}\frac{\partial b}{\partial \theta}$$

其中 $\frac{\partial y^\star}{\partial b}$ 通过对 KKT 条件（式 6，修正拉格朗日原式符号后）微分并运用隐函数定理求解线性系统获得（式 7）：令 $d\Sigma = 0, dc = 0, db = I$，解出 $dy$。

### 2.2 网络结构、特征输入与滚动训练协议（Section 3.4–3.5 & Algorithm 1）

- **输入特征 $x_s$**（严格遵守无前视约束，不含当日收益）：每个资产过去 5 个单日收益，以及过去 10/20/30 日平均收益与波动率。
- **协方差估计**：使用过去 30 日样本协方差矩阵 $\Sigma_s$（固定外生输入，不作为可训练参数）。
- **网络架构**：
  - `Model-free`：Input $\to$ 1 个隐藏层（32 神经元，LeakyReLU $\alpha=0.1$）$\to$ Softmax 输出权重 $z_s$；
  - `Model-based`：Input $\to$ 1 个隐藏层（32 神经元，LeakyReLU $\alpha=0.1$）$\to$ Softmax 输出风险预算 $b_s$ $\to$ `CvxpyLayer` 隐式风险预算层输出权重 $z_s$。
- **训练目标**：组合层面 Sharpe Ratio（主目标）或累计收益（对照）。
- **滚动回测协议**：训练回看窗口 $K=150$ 日；实盘每 25 日重训一次（模拟每 5 日）；学习率每 3 步按因子 `0.9` 线性衰减。经 2011–2014/12 训练与 2015–2016/12 验证集网格搜索（Tables 2–3，注意 `CvxpyLayer` 单批耗时 1.42–18.27 分钟），选定最优超参：
  - `e2e-sharpe`：$\eta = 150$, 训练步数 $n = 10$；
  - `e2e-return`：$\eta = 300$, 训练步数 $n = 25$。

### 2.3 随机门控资产筛选机制（Section 6，Figure 9–10）

为解决风险平价过度配置“低波负漂移资产”的致命缺陷，在风险预算层之后引入改进的 Stochastic Gates（Yamada et al. 2020）：

1. 为每个资产设置可训练门控参数 $\mu_i$（初值 `0.5`），训练时注入噪声 $\epsilon_i \sim \mathcal{N}(0, \sigma)$（$\sigma=0.1$），门控开启度 $z_d = \mu_d + \epsilon_d$；
2. 与原论文不同，**不施加门控稀疏性惩罚项**（目标是剔除“有害资产”而非最少资产）；
3. 推理/执行阶段使用硬阈值 `0.5` 过滤：$b' = b \odot \mathbf{1}(\mu \ge 0.5)$，对比两种模式：
   - `e2e-gate-no-filter`：将 $b'$ 代入原始完整协方差 $\Sigma$；
   - `e2e-gate-with-filter`：仅在被选中资产的子协方差矩阵上求解风险预算并分配全部权重。

### 2.4 仿真与真实市场实证结果（Tables 1, 4–7）

**1. 仿真实验（Section 4，7 资产 i.i.d. 多元正态，175 日，100 随机种子）**：
- Sharpe 目标下，以“几何平均收益 / 平均回撤”评估：`Model-based` 均值 `18.997`（std `3.941`）vs `Model-free` `7.877`（std `1.522`），$Z=-26.3$（1% 显著）；vs 名义 RP `16.901`，$Z=5.27$（1% 显著）；Sharpe 均值 `2.278` vs 名义 RP `2.182`（$Z=3.32$，60/100 种子胜出）。
- 累计收益目标下：`Model-based` `17.355`（std `3.084`）vs `Model-free` `6.321`（std `1.212`），$Z=-33.30$；vs 名义 RP `16.901`，$Z=1.47$（10% 显著）。

**2. 实盘 ETF 样本外核心绩效（2017–2021/06，零交易成本，Tables 4–6）**：

| 策略 | 年化收益 | 年化波动 | 夏普比率 | 最大回撤 | Calmar | Return/Ave.DD |
|---|---:|---:|---:|---:|---:|---:|
| **e2e-sharpe (model-based)** | **9.80%** | 7.30% | **1.1559** | **9.49%** | **0.8818** | **5.8857** |
| e2e-sharpe (model-free) | 5.08% | 11.94% | 0.3168 | 22.26% | 0.1692 | 0.6979 |
| e2e-return (model-based) | 7.18% | 10.17% | 0.5758 | 15.42% | 0.3775 | 2.4342 |
| e2e-return (model-free) | 0.40% | 18.12% | -0.0463 | 35.87% | -0.0218 | -0.0633 |
| Nominal RP | 6.09% | 6.04% | 0.7906 | 13.62% | 0.3484 | 3.2988 |
| Fix-mix (1/N) | 9.43% | 9.70% | 0.8331 | 20.65% | 0.3894 | 3.8598 |
| **e2e-gate-with-filter** ($\eta=150,\eta_\mu=10$) | **12.33%** | 8.84% | **1.2373** | 15.07% | 0.7215 | 4.8034 |
| e2e-gate-no-filter | 11.04% | 8.50% | 1.1380 | 14.12% | 0.6803 | 4.8196 |
| Nominal RP-positive (过去30日>0) | 7.02% | 7.65% | 0.7448 | 13.04% | 0.4353 | 2.1512 |
| Nominal RP-topk ($k=4$) | 10.49% | 7.69% | 1.1871 | 12.92% | 0.6945 | 3.8993 |

**3. 注入低波负收益合成资产压力测试（$\mu=-0.0005, \sigma=0.0005$，Table 7，2017–2021/06）**：
- `Nominal RP` 崩溃：年化 `-4.65%`, 波动 `1.62%`, 夏普 `-3.5952`, MDD `16.55%`；
- `e2e`（无门控）：年化 `5.60%`, 夏普 `0.4236`, MDD `20.46%`；
- `e2e-gate-no-filter`：年化 `4.11%`, 夏普 `0.3234`, MDD `11.85%`；
- **`e2e-gate-with-filter`**：年化 **`12.05%`**, 夏普 **`0.8929`**, MDD `13.87%`（年化收益超越 `Nominal RP-topk` `9.93%`）。

**4. 样本内（2011–2016/12）关键对比（Tables 4–5）**：`e2e-sharpe (model-based)` 年化 `5.15%`, 波动 `4.60%`, 夏普 `1.1095`, MDD `5.01%`, Return/Ave.DD `4.5643`；显著高于 `Nominal RP`（`0.6203`）、`Fix-mix`（`0.4135`）与 `model-free`（`0.5640`）。2014/07–2015/07 商品熊市期间 `e2e-sharpe` 年化 `+7.55%`（vs RP `-1.52%`、1/N `-4.34%`）；2020 年新冠冲击后迅速将市政债风险预算切换至黄金与权益。

**关键局限**：原文未纳入交易成本，且指出 `e2e` 动态切换频率高于名义 RP；同时 `CvxpyLayer` 求解耗时偏高，大资产池（如百股以上）需替换为定制快速 KKT 隐式层。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：不建议直接用于数千只个股（`CvxpyLayer` 维度灾难且未加换手惩罚）。但非常适合**行业 ETF 轮动 / 宽基+债+金大类配置 / 多策略子组合（动量/价值/红利/小盘/反转）动态风险预算**（$N=5\sim 30$ 资产规模），尤其用随机门控自动踢出长期阴跌低波板块（如特定周期下行行业）。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：**极佳匹配！** 经典 CTA 风险平价常被低波低弹性品种（如玉米、淀粉、国债期货横盘期）稀释收益。可将 7–30 个主力商品/股指/国债期货品种作为底层资产池，直接迁移 `e2e-gate-with-filter` 框架（注意**必须补充交易成本惩罚与单期权重变化上限**，并将 30 日样本协方差替换为收缩/EWMA 协方差）。
  - **可用 500ms 五档快照近似替代 L3**：不适用（输入为日频收益与滚动波动率）。
  - **依赖逐笔委托无法直接复现**：无。
- **高频做市/执行 (`hft_maker`)**：不适用在线微秒级执行（`CvxpyLayer` 前向+反向单批耗时分钟级），但“可微凸优化层嵌入任务目标”的范式可启发离线训练低频风险预算控制器。
- **可直接落地的候选因子/信号表达式清单**：
  1. `E2E_RB_Sharpe`: $\min_\theta -\mathrm{SR}(z^\star(x;\theta), r)$ s.t. $y^\star=\arg\min_{y\ge 0}\sqrt{y^\top\Sigma y}\text{ s.t. }b_\theta(x)^\top\ln y\ge c$
  2. `E2E_RB_Return`: 目标替换为累计收益最大化（仅作对照，风险调整后弱于 Sharpe 目标）
  3. `E2E_StochGate_Filter`: $b' = b \odot \mathbf{1}(\mu \ge 0.5)$，在过滤后子协方差矩阵上重解风险预算
  4. `E2E_StochGate_NoFilter`: $b'$ 代入完整协方差矩阵（保留相关结构对照）
