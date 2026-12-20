---
schema_version: '2.0'
doc_id: paper_neufeld_2024_dnn_statarb
title: Detecting Data-Driven Robust Statistical Arbitrage Strategies with Deep Neural Networks
source_type: academic_paper
institution: NTU_NUS
institution_type: academic
source_channel: arXiv
series: Robust StatArb & Model Uncertainty
authors:
- Ariel Neufeld
- Julian Sester
- Daiying Yin
report_date: '2024-02-27'
year: '2024'
publish_date: '2024-02-27'
content_genre: overseas_digest
curation_tier: tier1_chart_verified
is_overseas_translation: true
market_region: us_global
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- futures_commodity
- futures_index
- fx_crypto
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: adapt_needed
research_domain: derivatives_arb
strategy_tracks:
- dl_rl_gp_mining
- cs_multifactor
economic_l1:
- ml_composite_meta
- reversal_mean_reversion
economic_l2:
- dl_sequence_embedding
- short_term_reversal
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- deep_learning
- pricing_arbitrage
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: https://arxiv.org/abs/2203.03179
digest_rel_path: digests/2024/NTU_NUS/2024-02-27_neufeld_robust_dnn_statarb.md
abstract: 新加坡南洋理工大学与新加坡国立大学合作论文（arXiv:2203.03179v4），提出不依赖协整/均值回归假设的数据驱动 P-鲁棒统计套利框架。以历史缩放路径经验测度为核心构建 1-Wasserstein 球模糊集，结合终端价格空间的线性复杂度随机二元划分指示器（Algorithm 3），用深度前馈网络直接求解含交易费、买卖价差与融券成本的条件超对冲惩罚泛函。在 2006-2013 熊市 S&P 500/EUROSTOXX 50 组合上取得 Sharpe 0.9948（每股成本）、Sortino 2.5577；在协整破裂的 XOM/BP 配对上仍取得 Sharpe 0.3091；并成功扩展至 S&P 500 跨行业 10–50 维高维股票池（40 维零成本 Sharpe 0.1681，每股成本 0.1064）。
---

# 深度神经网络数据驱动鲁棒统计套利策略（Neufeld, Sester & Yin, 2024）

## 1. 元数据与原件溯源

- **原文标题**: Detecting Data-Driven Robust Statistical Arbitrage Strategies with Deep Neural Networks
- **作者**: Ariel Neufeld（NTU Singapore）、Julian Sester（NUS Singapore）、Daiying Yin（NTU Singapore）
- **机构**: Division of Mathematical Sciences, NTU Singapore & Department of Mathematics, NUS Singapore
- **版本与日期**: `arXiv:2203.03179v4 [q-fin.CP]`，arXiv 提交戳 2024-02-26，论文首页日期 **2024-02-27**（共 30 页；含官方开源 PyTorch 代码）
- **原件路径与校验**: `track_a/CTA-Quant-Papers/74_Data_Driven_Statistical_Arbitrage_DNN_2022.pdf`（文件名保留初版年份 2022，正文已核验为 2024 年 v4 终稿；视觉核验 Table 1）
- **开源代码**: [https://github.com/YINDAIYING/Deep-Robust-Statistical-Arbitrage](https://github.com/YINDAIYING/Deep-Robust-Statistical-Arbitrage)
- **外部链接**: [https://arxiv.org/abs/2203.03179](https://arxiv.org/abs/2203.03179)

---

## 2. 端到端策略架构、交易规则与精确数学公式

不同于依赖协整（cointegration）与价差均值回归的传统配对交易，本文基于 Bondarenko (2003) 统计套利与 $\mathcal{G}$-套利理论，寻找在**终端价格 $\sigma(S_{t_n})$ 条件期望下、对整个模糊测度集合 $\mathcal{P}$ 均盈利**的自融资动态交易策略（**$\mathcal{P}$-robust statistical arbitrage**）。

### 2.1 市场、成本与策略定义
考察 $d$ 个资产在未来 $n$ 个交易时刻 $t_1 < \dots < t_n$（默认 $n=9$，即 10 日窗口，末日平仓不交易）的演化。自融资策略 $\Delta = (\Delta_i^j)_{i=0,\dots,n-1}^{j=1,\dots,d}$（约定 $\Delta_{-1}^j \equiv \Delta_n^j \equiv 0$）的净损益为：
$$h_{c,\Delta}(S) = c + (\Delta \cdot S)_n - C_n(\Delta) = c + \sum_{j=1}^d \sum_{i=0}^{n-1} \Delta_i^j (S_{t_1}, \dots, S_{t_i})(S_{t_{i+1}}^j - S_{t_i}^j) - C_n(\Delta)$$
其中三类连续交易成本精确建模为：
1. **交易佣金 $c_{\mathrm{trans}}$**: 每股固定 $\lambda_{\mathrm{trans}} |x|$（默认 **0.01**）或按比例 $\lambda_{\mathrm{trans}} S_{t_i}^j |x|$（默认 **0.0001 = 1bp**）；
2. **买卖价差流动性成本 $c_{\mathrm{spread}}$**: $0.5 \cdot \lambda_{\mathrm{spread}} |x|$（默认 $\lambda_{\mathrm{spread}} = \mathbf{0.0002}$，注：原文 Remark 2.2(b) 写为价差绝对值形式，实现中若为相对价差需乘以价格）；
3. **做空借券成本 $c_{\mathrm{short}}$**: $\lambda_{\mathrm{short}} \max\{-x, 0\} S_{t_i}^j$（默认年化 10%，即日费率 **0.1/252**）。

**$\mathcal{P}$-鲁棒统计套利定义（Definition 2.3）**: 对模糊集 $\mathcal{P}$ 中所有测度 $P \in \mathcal{P}$ 满足
$$\mathbb{E}_P\big[(\Delta\cdot S)_n - C_n(\Delta) \mid \sigma(S_{t_n})\big] \ge 0 \quad P\text{-a.s.}, \qquad \exists P \in \mathcal{P}: \mathbb{E}_P\big[(\Delta\cdot S)_n - C_n(\Delta)\big] > 0$$

### 2.2 条件超对冲对偶与 DNN 惩罚泛函（Theorem 2.14）
将受预算 $|\Delta_i^j| \le B$（实现中 $B=10$）和 $L$-Lipschitz 约束的策略空间记为 $\mathcal{H}_{B,L}$，最小条件超对冲价格为 $\Gamma_{B,L}(0, \sigma(S_{t_n})) = \inf\{c : \mathbb{E}_P[h_{c,\Delta}(S)|\sigma(S_{t_n})] \ge 0, \forall P \in \mathcal{P}\}$。若 $\Gamma_{B,L}(0,\sigma(S_{t_n})) < 0$，则存在 $\mathcal{P}$-鲁棒统计套利策略。

采用惩罚函数 $\beta(x) = \max\{x, 0\}^2$、惩罚系数 $k$（实现中 $k=1$）和有限分割 $\mathcal{F}_i$ 后，优化问题化为可由 PyTorch 端到端反向传播求解的目标（Algorithm 4, Eq. 3.8）：
$$\Gamma_{B,L,k}^{\mathrm{NN}}(0, \mathcal{F}_{\mathfrak{B}}) = \min_{c, \Delta_0, \{\Delta_i\}} c + k \sum_{m=1}^{N_{\mathrm{meas}}} \frac{1}{N-n} \sum_{\ell=1}^{N-n} \beta\left( \sum_{b=1}^{2^{\mathfrak{B}}} \frac{\frac{1}{N-n}\sum_{r=1}^{N-n} -h_{c,\Delta}(\tilde{S}_r^{(m)})\mathbf{1}_{\tilde{S}_{r,n}^{(m)} \in F_b}}{\frac{1}{N-n}\sum_{r=1}^{N-n} \mathbf{1}_{\tilde{S}_{r,n}^{(m)} \in F_b}} \mathbf{1}_{\tilde{S}_{\ell,n}^{(m)} \in F_b} \right)$$

### 2.3 数据驱动 1-Wasserstein 模糊集构造（Algorithm 2）
给定历史价格序列 $Y = (Y_{s_1}, \dots, Y_{s_N})$ 与当前归一化现货价格 $S_{t_0} = (100, \dots, 100)^\top \in \mathbb{R}^d$：
1. 构造经验测度 $\hat{P} = \frac{1}{N-n} \sum_{\ell=1}^{N-n} \delta_{\left(S_{t_0} \cdot \frac{Y_{s_{\ell+1}}}{Y_{s_\ell}}, \dots, S_{t_0} \cdot \frac{Y_{s_{\ell+n}}}{Y_{s_\ell}}\right)}$；
2. 对 $m = 1, \dots, N_{\mathrm{measures}}$（默认 **5**），生成标准正态噪声 $\tau_\ell^{(m)} \sim \mathcal{N}(0, I_{nd})$ 与半径 $U_\varepsilon^{(m)} \sim U((0, \varepsilon))$（默认 $\varepsilon = d$），归一化扰动 $\tilde{\tau}_\ell^{(m)} = U_\varepsilon^{(m)} \cdot \tau_\ell^{(m)} / \|\tau_\ell^{(m)}\|_{nd}$；
3. 得到位于 1-Wasserstein 球 $\mathcal{B}_\varepsilon(\hat{P})$ 内的扰动测度 $\hat{P}_{\tilde{\tau}^{(m)}}$（Lemma 3.1 严格保证）。

### 2.4 终端价格随机二元划分指示器（Algorithm 3）
解决高维下传统网格分割指数爆炸的核心技巧：设定分割轮数 $\mathfrak{B}=12$（共 $2^{12}=4096$ 个区域），每轮随机采样半开超矩形 $A_i = \prod_{j=1}^d (a_j^{(i)}, \overline{K}^j]$（$a_j^{(i)} \sim U([\underline{K}^j, \overline{K}^j])$），按 $S_{t_n} \in A_i$ 编码 $\mathfrak{B}$ 位二进制串并转十进制下标 $\tilde{s}$，在向量 $v \in \mathbb{R}^{2^{\mathfrak{B}}}$ 的第 $\tilde{s}+1$ 位赋 1，将指示器计算复杂度降至**线性 $O(\mathfrak{B} \cdot d)$**。

### 2.5 网络架构与训练/交易规则（Section 4.1）
- **输入归一化**: 每只资产按窗口起点缩放至 $S_{t_0}^j = 100$；
- **子网络结构**: 共 $n-1=8$ 个独立全连接子网 $\Delta_i$（$i=1,\dots,8$），第 $i$ 个子网输入 $t_1,\dots,t_i$ 的 $i \cdot d$ 维历史价格（$\Delta_0$ 为直接可训练常数向量）。每网结构为：`BatchNorm -> Linear(32d, ReLU) -> Linear(64d, ReLU) -> Linear(128d, ReLU) -> Tanh -> diag(B)`，确保输出仓位严格落在 $[-B, B] = [-10, 10]$ 股/单位内；
- **优化器参数**: $N_{\mathrm{iter}}=100$，低维（$d \le 2$）lr=`1e-3`，高维（$d \ge 10$）lr=`1e-4`；所有表格报告 **50 次独立随机初始化实验均值**。
- **在线学习变体（O.L.）**: 测试窗口每前移 10 日，用最新流入数据追加 **5 轮微调**（150 窗口总迭代 $100 + 5 \times 150 = 850$）。

---

## 3. 实证指标与图表核验

### 3.1 熊市双指数实验（Section 4.3, Table 1, S&P 500 & EUROSTOXX 50, 测试期 2006/12/04–2013/01/25）

| 指标 | Zero Cost | Zero B&H | Prop. Cost | Prop. B&H | P.S. Cost | P.S. B&H | **P.S. O.L.** |
|---|---:|---:|---:|---:|---:|---:|---:|
| 总收益 Overall Profit | **8666.13** | -9932.61 | **7974.68** | -11203.71 | **9293.87** | -9993.21 | **10875.71** |
| 10日平均收益 Average Profit | 57.77 | -66.22 | 53.16 | -74.69 | 61.96 | -66.62 | **72.50** |
| 盈利交易占比% | 55.07 | 53.33 | 53.65 | 52.67 | 55.88 | 53.33 | **57.21** |
| 最大单期收益 | 2810.23 | 3375.2 | 2797.42 | 3367.86 | 2956.79 | 3374.79 | 2803.53 |
| 最小单期收益 | -845.17 | -5430.9 | -853.69 | -5438.6 | -839.02 | -5431.31 | -1393.25 |
| **Sharpe Ratio** | **0.9376** | -0.221 | **0.864** | -0.249 | **0.9948** | -0.222 | **0.9643** |
| **Sortino Ratio** | **2.361** | -0.285 | **2.1681** | -0.321 | **2.5577** | -0.286 | **1.8231** |

*(注：一次性买入持有 one-time B&H 10 日平均收益分别为 -74.07 / -74.13 / -74.07。)*

### 3.2 高维 S&P 500 跨行业股票池（Section 4.4, Tables 2–6, 测试期 2015/11/26–2020/09/02）

| 维度 $d$ | 0 成本总收益 | 0 成本 Sharpe | Prop. 总收益 | Prop. Sharpe | P.S. 总收益 | P.S. Sharpe | P.S. 胜率% | One-time B&H (P.S. 均益) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $d=10$ | 113.34 | 0.0979 | 66.38 | 0.0346 | 88.05 | 0.054 | 56.07 | -0.79（策略 0.73） |
| $d=20$ | 372.38 | 0.0862 | 165.60 | 0.0311 | 376.33 | 0.1077 | 64.28 | 5.38（策略 3.14） |
| $d=30$ | 870.82 | 0.1279 | 603.89 | 0.0507 | 809.36 | **0.1276** | 63.97 | 11.77（策略 6.74） |
| $d=40$ | **1430.99** | **0.1681** | **953.07** | **0.1096** | **984.11** | 0.1064 | **65.07** | 11.63（策略 8.20） |
| $d=50$ | 816.32 | 0.0656 | 95.11 | -0.0045 | 60.72 | 0.0052 | 63.15 | 18.62（策略 0.51） |

### 3.3 协整破裂配对测试（Section 4.5, Table 7, XOM vs BP, 测试期 2005/08/25–2013/08/06）
训练期（1987/10–2005/08）ADF 检验价差 `1.15·XOM - BP` 平稳（$p=0.0129$），测试期协整破裂发散：
- **Zero Cost**: 总收益 82.97，Sharpe **0.4093**，Sortino **0.8722**，胜率 54.37%（One-time B&H 均益 0.36 vs 策略 0.42）；
- **Prop. Cost**: 总收益 66.59，Sharpe **0.3216**，Sortino **0.7125**，胜率 53.17%；
- **P.S. Cost**: 总收益 62.03，Sharpe **0.3091**，Sortino **0.6951**，胜率 53.13%（最差窗口 -18.25 vs 分段 B&H -222.1）。

### 3.4 关键敏感性与口径核验 caveat
- **Wasserstein 半径 $\varepsilon$ 敏感性（Figure 6 & Figure 9）**: 非零扰动 $\varepsilon > 0$ 显著优于 $\varepsilon=0$（经验测度无鲁棒性）；增大 $\varepsilon$ 使策略更风险厌恶、利润标准差单调下降。
- **审慎提示**: ① 在 $d=30, 40, 50$ 的牛市股票池中，策略的 10 日平均收益（6.74, 8.20, 0.51）实际上**低于**一次性买入持有（11.77, 11.63, 18.62），表格主比较对象是每 10 日开平一次的换手 B&H；② $d=50$ 计入比例成本后 Sharpe 跌至 -0.0045，说明高维多资产在固定 100 轮迭代与单一网络宽度下开始面临过参数化与交易成本吞噬；③ **未明确报告** Sharpe/Sortino 是否按年化换算（从数值量级看 Table 1 熊市期 ~0.99 可能是单期或年化，复现需重算）；④ 仓位约束为固定股数 $[-10,10]$ 而非资金权重，高价/低价股存在隐性权重倾斜。

---

## 4. 跨资产与国内商品/股指/国债期货及 HFT 迁移评估

| 评估维度 | 迁移判定 | 具体映射与改造建议 |
|---|---|---|
| **A 股低频/中频 (`Ashare_LFT`)** | `adapt_needed` | 可借鉴「Wasserstein 球模糊集 + 在线微调」处理牛熊切换，但 A 股个股**无法自由做空**（融券稀缺且费率高），须改为纯多头相对基准超额或限域 ETF 配对；并将 $[-10,10]$ 股数约束改为**等名义金额权重**。 |
| **国内商品期货 (`Futures`)** | `direct`（核心套利引擎） | **极度契合国内商品跨品种/产业链套利**（如螺卷矿焦、豆菜棕、原油-沥青-燃料油、PTA-EG-短纤）：① 天然双边做空无借券成本（`c_short = 0`）；② 不依赖严格协整，可防止**产业政策/供给冲击导致价差发散爆仓**（如 XOM/BP 场景）；③ 建议将 $d$ 控制在 **2–10** 的高相关性产业链小篮子（论文中 $d=2\sim 40$ 有效、$d=50$ 成本吞噬严重），并加入主力换月复权。 |
| **国内股指期货/ETF (`Futures`/`ETF`)** | `direct` | IF/IH/IC/IM 四大股指跨品种（如大小盘轮动、IF-IH 对冲）或行业宽基 ETF 篮子（$d=2\sim 10$），可直接运行 Algorithm 4 实现动态非协整统计套利，建议重点启用 `O.L.` 在线学习应对风格切换。 |
| **500ms 五档快照近似替代 L3** | 不涉及 | 日频/10 日窗口策略，完全不依赖 L3 逐笔数据。 |
| **高频做市/执行 (`hft_maker`)** | 概念迁移 | 可将「1-Wasserstein 扰动历史路径模糊集 + 条件超对冲惩罚」迁移至**日内短周期（如 1–5 分钟）多合约统计套利**或做市报价库存鲁棒对冲；因 DNN 推理为纯前向矩阵乘，可满足毫秒级延迟要求。 |

---

## 5. 衍生策略/信号/模块卡片清单

已结构化写入 `raw_sources/github/staging/wave_g9_a.jsonl`（共 **3 张**卡片）：

1. `KB_paper_neufeld_2024_dnn_statarb_01_WASS_AMBIGUITY_GEN` — 数据驱动 1-Wasserstein 球物理测度模糊集生成器
2. `KB_paper_neufeld_2024_dnn_statarb_02_RAND_PART_COND_IND` — 终端价格空间随机二元划分条件期望指示器（Algorithm 3）
3. `KB_paper_neufeld_2024_dnn_statarb_03_PROBUST_DNN_STATARB` — 含三类交易成本的 $\mathcal{P}$-鲁棒 DNN 统计套利端到端策略
