---
schema_version: '2.0'
doc_id: arxiv_2007_14874
title: Detecting bearish and bullish markets in financial time series using hierarchical hidden Markov models
source_type: academic_paper
institution: Bielefeld_Univ
institution_type: academic
source_channel: arXiv
series: stat.ME
authors:
- Lennart Oelschläger
- Timo Adam
report_date: '2020-07-30'
year: '2020'
publish_date: '2020-07-29'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
- futures_index
applicable_assets:
- equity
- futures_index
- futures_commodity
- futures_treasury
- etf_lof
- multi_asset
migration_matrix:
  cn_equity: direct
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: adapt_needed
research_domain: timing_regime
strategy_tracks:
- cta_trend_momentum
- crowding_sentiment_timing
economic_l1:
- momentum_trend
- volatility_higher_moments
- ml_composite_meta
economic_l2:
- ts_momentum
- realized_vol_idiosyncratic
- skewness_kurtosis_jump
- multi_factor_combiner
input_freq: daily
holding_horizon: multi_horizon
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- statistical_econometric
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- arXiv:2007.14874v1
source_url: https://arxiv.org/abs/2007.14874
digest_rel_path: digests/2020/Bielefeld_Univ/2020-07-30_arxiv_2007_14874_hhmm_bull_bear_detection.md
abstract: 提出两层级隐马尔可夫模型（HHMM），在粗尺度（30 个交易日平均对数收益，$N=3$ 状态：牛/震荡/熊）与细尺度（日频对数收益，$N^*=2$ 子状态，缩放 Student-t 分布）上联合建模，避免单尺度 HMM 将短期回调误判为长期趋势反转。在 DAX 与 S&P 500（2000–2020）上的实证显示，两指数分别有 14.0% 与 9.9% 的平稳时间处于高波动熊市态（45.8% 与 53.0% 处于低波动牛市态）；模型精确识别了 2008 年雷曼破产后的熊市切换及内部高低波动细分子状态。
---

# Detecting bearish and bullish markets in financial time series using hierarchical hidden Markov models

## 1. 元数据与来源说明

- **论文标题**：Detecting bearish and bullish markets in financial time series using hierarchical hidden Markov models
- **作者**：Lennart Oelschläger（Bielefeld University，通讯作者）、Timo Adam（Bielefeld University & University of St Andrews）
- **机构**：Bielefeld University（`Bielefeld_Univ`，academic），联合 University of St Andrews
- **日期**：论文标注日期 2020-07-30；arXiv 提交日期 2020-07-29（`arXiv:2007.14874v1 [stat.ME]`）
- **来源链接**：[https://arxiv.org/abs/2007.14874](https://arxiv.org/abs/2007.14874)
- **本地源与核验口径**：`/home/xav/project/Research_KB/raw_sources/github/track_a/CTA-Quant-Papers/50_Detecting_Bull_Bear_HMM_Oelschlager2020.pdf`（18 页）；已通过 `pdftotext -layout` 提取全文，并核验第 1、12、15 页图像（转移概率矩阵、DAX 与 S&P 500 的 HHMM 解码及伪残差图）。
- **开源实现说明**：论文提及在线附录提供 R 与 C++ 实现（正文附录给出 Algorithm 1–3 伪代码）。
- **关键词**：Decoding market behavior; Hidden Markov models; State-space models; Temporal resolution; Time series modeling。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 两层级隐马尔可夫模型（HHMM）结构（Section 2.1）

针对单尺度 HMM 易混淆短期波动与长期趋势的缺陷，构建双时间尺度嵌套结构（Figure 1）：

- **粗尺度（Coarse-scale）HMM**：时间索引 $t \in \{1, \dots, T\}$，隐状态 $S_t \in \{1, \dots, N\}$，转移概率矩阵（TPM）$\Gamma = (\gamma_{ij})$，平稳分布 $\pi\Gamma = \pi$（设初始分布 $\delta = \pi$），状态依赖分布 $f^{(i)}(X_t)$ 生成粗尺度观测 $X_t$。
- **细尺度（Fine-scale）HMM**：每个粗尺度时段 $t$ 对应长度为 $T^*$ 的细尺度观测块 $(X_{t,t^*}^*)_{t^*=1}^{T^*}$。由当前粗尺度隐状态 $S_t = i$ 选择对应的第 $i$ 个细尺度 HMM，参数为 $\theta^{*(i)} = (\delta^{*(i)}, \Gamma^{*(i)}, (f^{*(i,k)})_{k=1}^{N^*})$，其隐状态 $S_{t,t^*}^* \in \{1, \dots, N^*\}$ 在块内独立演化并生成细尺度观测 $X_{t,t^*}^*$。

实证中对数收益 $X_t = \log(I_t / I_{t-1})$ 满足条件独立近似，粗尺度观测量取 $T^* = 30$ 个交易日的平均对数收益（敏感性检验表明 20–40 日结果无显著变化），细尺度状态依赖分布采用**缩放 Student-$t$ 分布**刻画金融收益尖峰厚尾特征。

### 2.2 对数前向递推似然与数值优化（Section 2.2 & Algorithm 1–2）

细尺度第 $i$ 个 HMM 在第 $t$ 个数据块上的对数前向变量 $\phi_{k,t^*}^{*(i)} = \log \alpha_{k,t^*}^{*(i)}$ 递推式（防下溢 Log-Sum-Exp 技巧）：

$$
\phi_{k,1}^{*(i)} = \log \delta_k^{*(i)} + \log f^{*(i,k)}(X_{t,1}^*)
$$

$$
\phi_{k,t^*}^{*(i)} = \log f^{*(i,k)}(X_{t,t^*}^*) + \log \left[\sum_{j=1}^{N^*} \gamma_{jk}^{*(i)} \exp\bigl(\phi_{j,t^*-1}^{*(i)} - c_{t^*-1}\bigr)\right] + c_{t^*-1}
$$

其中 $c_{t^*-1} = \max_j \phi_{j,t^*-1}^{*(i)}$。块级细尺度对数似然为：

$$
\log \mathcal{L}^{HMM}\bigl(\theta^{*(i)} \mid (X_{t,t^*}^*)_{t^*}\bigr) = \log\left[\sum_{k=1}^{N^*} \exp\bigl(\phi_{k,T^*}^{*(i)} - c_{T^*}\bigr)\right] + c_{T^*}
$$

粗尺度对数前向变量将细尺度块对数似然与粗尺度发射密度相加：

$$
\phi_{i,t} = \log \mathcal{L}^{HMM}\bigl(\theta^{*(i)} \mid (X_{t,t^*}^*)_{t^*}\bigr) + \log f^{(i)}(X_t) + \log\left[\sum_{j=1}^{N} \gamma_{ji} \exp\bigl(\phi_{j,t-1} - c_{t-1}\bigr)\right] + c_{t-1}
$$

参数约束通过**多项 logit 变换**解除（估计 $N(N-1)$ 个无约束参数 $\eta_{ij}$）：

$$
\gamma_{ij} = \frac{\exp(\eta_{ij})}{1 + \sum_{k \ne i}\exp(\eta_{ik})}, \; i \ne j, \qquad \gamma_{ii} = 1 - \sum_{j \ne i}\gamma_{ij}
$$

方差参数取指数变换确保正定，并用多随机起点 Newton-Raphson 最大化对数似然以规避局部最优。

### 2.3 两步 Viterbi 解码与伪残差检验（Section 2.3–2.4 & Algorithm 3）

先对粗尺度序列执行 Viterbi 解码得到最优长期状态序列 $(\hat{S}_t)$，再在各自归属的粗尺度状态下对细尺度块执行 Viterbi 解码。对数空间递推式为 $\kappa_{i,t} = \max_j(\kappa_{j,t-1} + \log\gamma_{ji}) + \log f^{(i)}(X_t)$，回溯：

$$
\hat{S}_T = \arg\max_i \kappa_{i,T}, \qquad \hat{S}_t = \arg\max_i \bigl(\kappa_{i,t} + \log\gamma_{i\hat{S}_{t+1}}\bigr), \quad t = T-1, \dots, 1
$$

> **严谨勘误**：原文 Algorithm 3 第 13 行误将对数空间回溯写成 $\kappa_{i,t}\gamma_{i\hat{S}_{t+1}}$（混用了对数概率与线性转移概率），正确实现应为 $\kappa_{i,t} + \log\gamma_{i\hat{S}_{t+1}}$。同时需注意：**Viterbi 为全样本事后平滑解码**，用于实盘交易信号时必须替换为仅依赖历史观测的前向滤波概率 $P(S_t = i \mid \mathcal{F}_t)$ 以消除前视偏差。

模型拟合诊断采用**伪残差**（Pseudo-residuals）：$Z_t = \Phi^{-1}\bigl(F_{X_t}(X_t)\bigr)$，若模型设定良好，$Z_t$ 应近似服从标准正态分布且无自相关。

### 2.4 实证结果：DAX 与 S&P 500（Section 3，2000–2020）

数据源自 Yahoo Finance（2020-07-13 下载），区间为 2000–2020 年日频收盘价。AIC 与 BIC 均一致优选 **$N = 3$ 粗尺度状态**（牛市/中性/熊市）与 **$N^* = 2$ 细尺度状态**。

1. **DAX（德国指数，Section 3.1，Figure 2，p.12–13）**
   - 粗尺度 TPM 与平稳分布 $\hat{\pi} = (0.458, 0.402, 0.140)$：

   $$
   \hat{\Gamma}_{DAX} = \begin{pmatrix} 0.936 & 0.053 & 0.011 \\ 0.073 & 0.828 & 0.099 \\ 0.000 & 0.319 & 0.681 \end{pmatrix}
   $$

   - 细尺度 TPM：$\hat{\Gamma}_1 = \begin{pmatrix} 0.924 & 0.076 \\ 0.070 & 0.930 \end{pmatrix}$（平稳分布 $0.479, 0.521$）、$\hat{\Gamma}_2 = \begin{pmatrix} 0.923 & 0.077 \\ 0.077 & 0.923 \end{pmatrix}$（$0.500, 0.500$）、$\hat{\Gamma}_3 = \begin{pmatrix} 0.932 & 0.068 \\ 0.052 & 0.948 \end{pmatrix}$（$0.433, 0.567$）。
   - **状态收益与波动特征**：
     - 粗尺度状态 1（**牛市**，占 **45.8%**）：边际日均值 **$+5.9 \times 10^{-4}$**，边际日波动率 **$7.5 \times 10^{-3}$**；
     - 粗尺度状态 3（**熊市**，占 **14.0%**）：边际日均值 **$-20.6 \times 10^{-4}$**，边际日波动率 **$28.1 \times 10^{-3}$**（波动率约为牛市的 3.75 倍）。
   - 注意 **$\hat{\gamma}_{31} = 0.000$**：DAX 从熊市不会一步直接跳回牛市，必须先经由状态 2（中性过渡态）缓冲。

2. **S&P 500（标普 500，Section 3.2，Figure 3，p.14–15）**
   - 粗尺度 TPM 与平稳分布 $\hat{\pi} = (0.530, 0.371, 0.099)$：

   $$
   \hat{\Gamma}_{SPX} = \begin{pmatrix} 0.900 & 0.100 & 0.000 \\ 0.143 & 0.785 & 0.072 \\ 0.000 & 0.269 & 0.731 \end{pmatrix}
   $$

   - 细尺度 TPM：$\hat{\Gamma}_1 = \begin{pmatrix} 0.955 & 0.045 \\ 0.023 & 0.977 \end{pmatrix}$（$0.338, 0.662$）、$\hat{\Gamma}_2 = \begin{pmatrix} 0.969 & 0.031 \\ 0.031 & 0.969 \end{pmatrix}$（$0.500, 0.500$）、$\hat{\Gamma}_3 = \begin{pmatrix} 0.953 & 0.047 \\ 0.051 & 0.949 \end{pmatrix}$（$0.520, 0.480$）。
   - 熊市占比 **9.9%**（低于 DAX 的 14.0%），且 $\hat{\gamma}_{13} = \hat{\gamma}_{31} = 0.000$，牛熊之间严格经由状态 2 过渡；2008 年 9 月雷曼破产后准确切入状态 3 并在波动回落后退回状态 2。

- **未报告指标**：论文聚焦统计建模与状态解码方法论，**未报告**策略回测收益率、夏普比率、最大回撤、IC/IR 或 S&P 500 的精确状态边际均值/波动率数值表（仅可视化于 Figure 3(a)）。

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：`direct`。直接应用于沪深 300 / 中证 500 / 中证 1000 指数日频对数收益与 30 日均值序列，可识别长期牛熊状态与内部短期高/低波动子状态，作为宏观仓位开关或因子风格（动量 vs 反转、低波 vs 高波）动态加权状态变量。**落地关键改造**：① 必须以**扩展/滚动窗口前向滤波概率** $P(S_t = i \mid \mathcal{F}_t)$ 替代全样本 Viterbi 解码以防未来函数；② 对 A 股暴涨暴跌特征，建议检验 $N=3$ 或 $N=4$ 并比较 Student-$t$ 与偏 $t$ 发射分布。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - **可直接用于分钟/日频 CTA**：`direct`。可将粗/细尺度自由映射至「日频 / 小时频」或「周频 / 日频」甚至「小时频 / 1 分钟频」，同时监控趋势主状态与微观波动子状态；在国债期货与股指期货上能有效过滤短线回撤噪声、减少趋势策略频繁反手磨损。
  - **可用 500ms 五档快照近似替代 L3**：不需要 L3 数据；若下沉至分钟/秒级多尺度 HHMM，聚合后的快照中价收益率即可输入。
  - **依赖逐笔委托无法直接复现**：无此依赖。
- **高频做市/执行（`hft_maker`）**：可将两层级 HHMM 映射为「1 分钟/5 分钟宏观趋势态 × 500ms/1s 微观波动跳跃态」。处于粗尺度高波动单边态叠加细尺度高波动子态时，应放大报价价差、缩减挂单深度并触发库存快速去化；由于对数前向递推复杂度为线性的 $O(N^2 + (N^*)^2)$，在线滤波延迟极低，完全满足实时风控要求。
- **可直接落地的候选因子/信号表达式清单**：
  1. `KB_arxiv_2007_14874_01_HHMM_COARSE_REGIME`：粗尺度（30 日）牛/中性/熊在线滤波状态（控制战略敞口与多空阈值）。
  2. `KB_arxiv_2007_14874_02_HHMM_FINE_SUBSTATE`：细尺度（日频）高低波动/急跌子状态（战术级波动率缩放与止损触发）。
  3. `KB_arxiv_2007_14874_03_HHMM_VITERBI_LOG_PROB`：多尺度对数前向似然比 $P(S_t=\text{Bull} \mid \mathcal{F}_t) - P(S_t=\text{Bear} \mid \mathcal{F}_t)$（连续化多空择时打分）。
  4. `KB_arxiv_2007_14874_04_COARSE_30D_AVG_LOGRET`：30 交易日平均对数收益观测特征 $\frac{1}{30}\sum_{j=0}^{29} \log(P_{t-j}/P_{t-j-1})$。
  5. `KB_arxiv_2007_14874_05_HHMM_PSEUDO_RESIDUAL`：条件 Student-$t$ 伪残差 $Z_t = \Phi^{-1}(F_{X_t}(X_t))$（识别超出当前市场态预期的极端尾部冲击/变盘预警）。
