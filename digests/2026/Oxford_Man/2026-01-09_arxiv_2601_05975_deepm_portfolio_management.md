---
schema_version: '2.0'
doc_id: arxiv_2601_05975
title: 'DeePM: Regime-Robust Deep Learning for Systematic Macro Portfolio Management'
source_type: academic_paper
institution: Oxford_Man
institution_type: academic
source_channel: arXiv q-fin.TR / CTA-Quant-Papers
series: arXiv Preprint
authors:
- Kieran Wood
- Stephen J. Roberts
- Stefan Zohren
report_date: '2026-01-09'
year: '2026'
publish_date: '2026-01-09'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- futures_commodity
- futures_index
- futures_treasury
- fx_crypto
applicable_assets:
- futures_commodity
- futures_index
- futures_treasury
- fx_crypto
- etf_lof
- multi_asset
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: native
  futures_index: native
  futures_treasury: native
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: portfolio_risk
strategy_tracks:
- cta_trend_momentum
- dl_rl_gp_mining
- graph_network_spillover
- allweather_risk_parity
economic_l1:
- ml_composite_meta
economic_l2:
- dl_sequence_embedding
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- deep_learning
- graph_network
- time_series_signal
- convex_portfolio_opt
kb_status: tier1_verified
external_report_ids:
- arXiv:2601.05975
source_url: https://arxiv.org/abs/2601.05975
digest_rel_path: digests/2026/Oxford_Man/2026-01-09_arxiv_2601_05975_deepm_portfolio_management.md
abstract: 论文提出 DeePM（端到端结构化深度宏观组合管理器），系统性解决全球期货组合学习三大瓶颈：（1）以严格滞后一期的 Directed Delay（因果筛）截面注意力替代同步注意力，规避异步收盘“锯齿过滤”前视偏差并提取迁移熵先导滞后信号；（2）引入基于经济先验的宏观拓扑图（Macro-Graph GAT，注入 ln(A_ij) 软偏置）充当 GMRF 正则化；（3）提出 Pooled Sharpe + SoftMin（数学等价于熵风险价值 EVaR / KL-DRO 对偶）鲁棒目标函数及精确两阶段微批次梯度累积。在 50 个全球流动性期货（2010–2025，含 tick-size + 流动性乘数的现实成本模型）样本外回测中，DeePM 净夏普达 0.93（HAC t=3.69，CAGR 9.2%，MDD -16.0%，均持仓 7.1 天），远超 Passive Equal Risk（0.50）、TSMOM（0.45）、两阶段 MVO（-0.07）及带同等成本正则的 Momentum Transformer（0.66）；在 2020–2025 通胀加息范式切换期，MACD 特征版 DeePM 净夏普达 0.97。消融实验证明 SoftMin（-27% 跌幅）是最大稳定器，且集成下训练成本缩放因子 γ=0.5 显著优于 γ=0（0.56）与 γ=1（0.70）。
---

# DeePM: Regime-Robust Deep Learning for Systematic Macro Portfolio Management

## 1. 元数据与来源说明

- **标题**：DeePM: Regime-Robust Deep Learning for Systematic Macro Portfolio Management
- **作者**：Kieran Wood, Stephen J. Roberts, Stefan Zohren（Oxford-Man Institute & Machine Learning Research Group, University of Oxford）
- **机构归属**：`Oxford_Man`（`academic`）
- **版本与日期**：`arXiv:2601.05975v1 [q-fin.TR]`，arXiv 提交日期 **2026-01-09**（首页落款 January 12, 2026，共 35 页）
- **来源链接**：<https://arxiv.org/abs/2601.05975>
- **核验方式**：全文 35 页 `pdftotext -layout` 逐节阅读，重点核对第 1–5 节全部架构公式、Appendix B–D 数学证明（Jensen 不等式、精确两阶段微批次梯度、EVaR/DRO 对偶）及 Tables 1–5（并标注正文 p.19 对 `τ, λ` 的一处书写笔误）。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 输入特征、稳健截尾与静态上下文（Section 3.2–3.3, Eq. 10–18）

仅使用**日频收盘价**（比率复权连续合约，Pinnacle CLC，50 个期货/FX 合约），事前波动率 $\hat{\sigma}_{i,t}$ 为 **63 日 EWMA**：

- **波动率缩放名义敞口与净收益（Eq. 10–13）**：
  $$p_{i,t} = \tanh(\tilde{a}_{i,t}) \in (-1, 1), \quad w_{i,t} = \frac{p_{i,t}}{\hat{\sigma}_{i,t} + \varepsilon}$$
  $$R_{t+1}^{\mathrm{net}} = \frac{1}{N_t}\sum_{i=1}^{N_t} m_{i,t} p_{i,t} y_{i,t+1} - \frac{\gamma}{N_t}\sum_{i=1}^{N_t} m_{i,t} c_i |w_{i,t} - w_{i,t-1}| \tag{13}$$
  其中 $c_i \approx \max(C_{\mathrm{floor}}, C_{\mathrm{struct},i} \times \lambda_i)$ 为基于最小变动价位与流动性冲击乘数 $\lambda_i$ 的异质结构性成本（Appendix A.3–A.4, Table 3–4：如 ES/TU/FV/GC 为 `0.25 bps`，Bund/JPY/FTSE 为 `0.50 bps`，CL/CO/HG/TY 为 `0.75 bps`，银/EuroStoxx 为 `1.00 bps`，玉米/天然气为 `2.50 bps`，钯金/可可为 `6.00 bps`，橙汁为 `15.0 bps`）。
- **两套精简正交特征子集**（避免冗余共线性记忆噪音）：
  1. **Raw Momentum（主模型）**：波动率归一化收益 $\mathcal{R}_{i,t}^{(h)} = (P_{i,t}/P_{i,t-h}-1)/(\hat{\sigma}_{i,t}\sqrt{h}+\varepsilon)$（$h \in \{1,21,63,252\}$）+ 对数价格滚动 Z-score（$\ell \in \{21, 252\}$）。
  2. **Signal-Based（MACD 版）**：1 日收益 $r_{1d}$ + 3 组 MACD $(S,L)\in\{(8,24),(16,48),(32,96)\}$（再除自身 252 日滚动标准差）+ 对数价格 Z-score（$\ell \in \{21, 252\}$）。
- **无前视稳健异常值截尾**：252 日滚动中位数与 MAD 截断至 $[m_t \pm 5 \times 1.48 \times \mathrm{MAD}_t]$。
- **静态上下文向量**（Eq. 18）：$s_i = \mathrm{Linear}([e_i; c_i]) \in \mathbb{R}^d$（资产可学习嵌入拼接自身交易成本 $c_i$，保持置换等变性）。

### 2.2 四阶段 DeePM 架构（Section 4.2–4.4, Eq. 19–26）

1. **时序编码骨干（共享权重，通道独立）**：
   - **V-VSN + FiLM（Eq. 19）**：
     $$\mathrm{FiLM}(x_t, s_i) = \gamma(s_i)\odot x_t + \beta(s_i), \quad w_t = \mathrm{Softmax}(\mathrm{Linear}(\mathrm{FiLM}(x_t, s_i))), \quad v_t = \sum_{f=1}^F w_{t,f} \cdot \mathrm{Conv1D}(x_t, f)$$
   - **LSTM 局部去噪（Eq. 20）**：由 $s_i$ 投影初始化 $(h_{i,0}, c_{i,0}) = \tanh(W_0 s_i)$。
   - **ResSwiGLU Adapter（Eq. 21）**（Post-Norm 架构复用至全部模块）：
     $$\mathcal{A}(x) = \mathrm{LN}\!\left(x + \delta\!\left(W_2(W_1 x \odot \mathrm{SiLU}(Vx))\right)\right)$$
   - **因果时序多头注意力（Eq. 22）**：$h_{i,t}^{\mathrm{temp}} = \mathrm{TempMHA}(Q=z_{i,t}, K=z_{i,\le t}, V=z_{i,\le t})$，经 $\mathcal{A}(\cdot)$ 得 $H_t$。
2. **截面交互——Directed Delay 因果筛（Eq. 23–24）**：
   $$H_t^{\mathrm{attn}} = \mathrm{LN}\!\left(H_t + \alpha_{\mathrm{cross}} \cdot \mathrm{CrossMHA}(H_t, \tilde{H}_t, \tilde{H}_t)\right), \qquad H_t^{\mathrm{cross}} = \mathcal{A}(H_t^{\mathrm{attn}}) \tag{23}$$
   采用 **ReZero 门控**（$\alpha_{\mathrm{cross}}$ 初值近 0）。主协议采用 **Directed Delay（$\tilde{H}_t = H_{t-1}$）** 严格滞后一日，消除全球异步收盘前视偏差并迫使注意力学习预测性脉冲响应（**迁移熵** $\mathcal{T}_{j\to i}$，Eq. 29）。
3. **拓扑正则——Macro-Graph GAT（Eq. 25–28）**：
   先验宏观图 $\mathcal{G}=(\mathcal{V},\mathcal{E})$ 由六类经济传导机制确定性构建（板块内完全图、Risk-On 通道、通胀三角、避险流、商品出口国货币联动、区域股债汇三角，Appendix A.2）。采用 Graphormer 风格**对数邻接软偏置**：
   $$\alpha_{ij,t} = \operatorname{Softmax}_j\!\left(\frac{(Qh_{i,t})^\top (K\tilde{h}_{j,t})}{\sqrt{d}} + \ln(A_{ij})\right) \tag{25}$$
   （$A_{ij}=0$ 置 $-\infty$）；残差更新后接 $\mathcal{A}(\cdot)$ 与 Linear+tanh 输出 $p_{i,t}$。理论等价于施加高斯马尔可夫随机场（GMRF）狄利克雷能量先验 $-\frac{\alpha}{2}\mathrm{Tr}(Z^\top \mathcal{L} Z)$（Eq. 27–28）。

### 2.3 鲁棒目标函数：Pooled Sharpe + SoftMin (EVaR)（Section 5, Eq. 31–34 & App. B–D）

$$\mathcal{L}(\theta) = -\mathrm{SR}_{\mathrm{pool}}(\mathcal{R}) - \lambda \cdot \mathrm{SoftMin}_\tau\!\left(\{\mathrm{SR}_b\}_{b=1}^B\right) \tag{31}$$

$$\mathrm{SoftMin}_\tau(\{\mathrm{SR}_b\}) = -\tau \log\!\left(\frac{1}{B}\sum_{b=1}^B \exp\!\left(-\frac{\mathrm{SR}_b}{\tau}\right)\right) \tag{33}$$

- **EVaR/KL-DRO 对偶等价性（Appendix D, Eq. 64–70）**：最小化 $-\mathrm{SoftMin}_\tau$ 等价于针对 KL 散度重加权的最坏窗口对抗分布 $q_b^\star \propto \exp(-\mathrm{SR}_b/\tau)$ 做极大极小优化，温度 $\tau$ 控制“偏执程度”（$\tau \to 0$ 硬最小，$\tau \to \infty$ 算数平均）。
- **集成降低交易成本定理（Proposition 1 & Corollary, Eq. 34, App. B.1–B.2）**：由于换手成本 $\mathcal{C}(p)=\gamma\sum_t |\Delta w_t(p)|$ 为凸函数，Jensen 不等式保证执行平均仓位 $\bar{p}=\frac{1}{K}\sum_k p^{(k)}$ 的成本**严格不高于**各模型成本均值；且最优训练成本乘数 $\gamma^\star(K)$ 随集成规模 $K$ 严格递减（故集成下 **$\gamma = 0.5$** 最优！）。
- **精确两阶段微批次梯度累积（Algorithm 1, App. C）**：针对 Sharpe/SoftMin 非可加损失，Pass 1 关闭 autograd 累计全局/单样本 $(\sum R, \sum R^2)$，Pass 2 重置 RNG 种子并注入解析上游梯度 $G_m$，复现完全精确的大批量梯度。
- **训练协议（p.19 & Table 5 p.35）**：序列长 **84 日**（训练 burn-in 21 日梯度掩蔽 + 63 日评估；样本外回测 burn-in 增至 63 日），AdamW `lr=1e-4` 恒定，EMA 验证早停（`α_smooth=0.45`），Top $K=25$ 种子集成。*注：原文 p.19 上段与 p.22、Table 5 均明确标注最优 SoftMin 超参为 `τ = 0.2 (=1/5), λ = 0.1`；Section 7.1 第 1 段正文误将二者写反为 `(τ=0.5, λ=1/5)`，引用时以 Table 5 为准。*

### 2.4 核心实证与消融结果（50 期货，10% 波动再缩放，Tables 1–2）

**Table 1：全样本外区间 2010–2025（end）**

| 分类 / 策略 | Gross SR | Net SR | HAC $t$ | CAGR | Calmar | MDD | Hold (天) | IR vs Bench | $t_\alpha$ | $\rho$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **DeePM (主模型)** | **1.29** | **0.93** | **3.69** | **9.2%** | **0.58** | **-16.0%** | 7.1 | **0.44** | **1.85** | 0.52 |
| DeePM (MACD features) | 1.10 | 0.84 | 3.26 | 8.2% | 0.49 | -16.9% | 10.4 | 0.38 | 1.57 | 0.61 |
| Passive Equal Risk (Bench.) | 0.50 | 0.50 | 1.90 | 4.6% | 0.17 | -27.1% | $\infty$ | — | — | 1.00 |
| Trend (TSMOM) | 0.51 | 0.45 | 1.75 | 4.1% | 0.21 | -19.8% | 32.2 | -0.03 | -0.10 | 0.02 |
| MVO Trend | 0.55 | -0.07 | -0.26 | -1.2% | -0.02 | -51.4% | 5.1 | -0.41 | -1.56 | 0.05 |
| MVO-TP Trend ($\kappa=10$) | 0.59 | 0.47 | 1.79 | 4.3% | 0.15 | -28.8% | 15.1 | -0.01 | -0.05 | 0.06 |
| Risk Parity (ERC) Trend | 0.35 | 0.18 | 0.75 | 1.4% | 0.04 | -32.2% | 9.9 | -0.22 | -0.83 | 0.04 |
| Mom. Transformer ($\gamma=0$) | 1.10 | 0.60 | 2.44 | 5.6% | 0.21 | -26.3% | 4.0 | 0.10 | 0.42 | 0.45 |
| Mom. Transformer ($\gamma=0.5$) | 1.02 | 0.66 | 2.54 | 6.2% | 0.20 | -31.9% | 5.0 | 0.15 | 0.60 | 0.39 |
| *消融：Cascading lag* | 1.19 | 0.84 | 3.29 | 8.2% | 0.44 | -18.7% | 7.5 | 0.34 | 1.41 | 0.51 |
| *消融：Independent (无结构)* | 1.18 | 0.83 | 3.34 | 8.2% | 0.48 | -17.0% | 7.7 | 0.33 | 1.35 | 0.50 |
| *消融：No Cross-Attn (仅图)* | 1.15 | 0.84 | 3.24 | 8.2% | 0.44 | -18.4% | 7.7 | 0.37 | 1.54 | 0.60 |
| *消融：No Graph (仅注意力)* | 1.13 | 0.79 | 3.11 | 7.7% | 0.39 | -19.8% | 7.5 | 0.29 | 1.19 | 0.51 |
| *消融：Flip Graph/Cross-Attn* | 1.21 | 0.87 | 3.38 | 8.5% | 0.43 | -19.8% | 7.5 | 0.39 | 1.64 | 0.58 |
| *消融：No ReZero* | 0.85 | 0.71 | 2.70 | 6.8% | 0.40 | -17.0% | 14.5 | 0.26 | 1.08 | 0.70 |
| *消融：GCN (各向同性)* | 1.09 | 0.81 | 3.12 | 7.9% | 0.44 | -17.9% | 8.3 | 0.37 | 1.55 | 0.65 |
| *消融：No SoftMin (仅 Pooled)* | 0.79 | **0.68** | 2.70 | 6.5% | 0.50 | -13.0% | 18.4 | 0.20 | 0.84 | 0.62 |
| *消融：SoftMin $\tau=1$ / $\tau=0.05$* | 1.25 / 1.17 | 0.85 / 0.83 | 3.40 / 3.33 | 8.3% / 8.1% | 0.54 / 0.48 | -15.5% / -16.7% | 6.9 / 8.1 | 0.34 / 0.33 | 1.42 / 1.38 | 0.49 / 0.51 |
| *消融：Zero Cost $\gamma=0$* | 1.17 | **0.56** | 2.29 | 5.2% | 0.16 | -32.1% | 4.9 | 0.05 | 0.20 | 0.33 |
| *消融：Full Cost $\gamma=1$* | 0.81 | **0.70** | 2.69 | 6.7% | 0.41 | -16.4% | 19.0 | 0.25 | 1.07 | 0.70 |
| *消融：Best Seed $K=1$ / Top 10 / 100-seed $K=50$* | 1.11 / 1.30 / 1.26 | 0.72 / 0.93 / 0.93 | 2.88 / 3.63 / 3.64 | 7.0% / 9.1% / 9.2% | 0.41 / 0.56 / 0.54 | -16.8% / -16.3% / -16.9% | 6.6 / 6.7 / 7.6 | 0.20 / 0.40 / 0.46 | 0.79 / 1.67 / 1.93 | 0.38 / 0.45 / 0.57 |

**Table 2：后疫情与通胀加息期 2020–2025（end）**

- **DeePM**：Net SR **0.79**（CAGR 7.7%, MDD -13.8%, IR 0.45）
- **DeePM (MACD)**：Net SR **0.97**（CAGR 9.6%, MDD -14.9%, IR 0.68, $t=2.20$）
- 对比：Passive Equal Risk **0.37**，TSMOM **0.38**，Mom. Transformer ($\gamma=0.5$) **0.38**，Mom. Transformer ($\gamma=0$) **0.18**。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)

- **可用性（`adapt_needed`）**：DeePM 贡献了三项高度通用的工程范式，无需局限在全球期货：
  1. **Pooled Sharpe + SoftMin (EVaR) 损失 + 两阶段精确微批次梯度累积**——直接治好 A 股端到端多因子组合网络“退化为低换手惰性高股息 beta”（Inertia Trap）或过拟合牛市窗口的通病；
  2. **集成下 $\gamma < 1$（推荐 0.5）成本缩放原则**——多随机种子仓位平均本身通过 Jensen 不等式抵消噪音交易；
  3. **Macro-Graph GAT（$\ln(A_{ij})$ 软偏置）**——直接将申万/中信行业链与供应链图谱注入截面注意力，防止 A 股短样本虚假相关性过拟合。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)

- **可直接用于分钟/日频 CTA**：**原生适用（`native`）**！国内全品种期货（股指 IF/IH/IC/IM + 国债 TS/TF/T/TL + 黑色/有色/能化/贵金属/农产主力连续）甚至比全球期货更适合 DeePM：
  - **宏观图先验 $A$** 可严格按中国产业链构建：黑色系 clique（螺纹-热卷-铁矿-焦煤-焦炭）、能化链（原油-燃油-沥青-PTA-乙二醇-甲醇-PP/PVC）、股债跷跷板、有色-地产联动、油脂油料压榨链（豆粕-豆油-大豆-菜粕-菜油）；
  - **Directed Delay（滞后一日截面注意力）** 对存在**夜盘与外盘错位**的品种（如原油/贵金属/有色受隔夜外盘驱动）同样是最稳健的因果筛设计；
  - **结构性成本 $c_i$** 必须按国内交易所手续费+最小跳动点/深度重标定（区分极流动性品种如螺纹/豆粕与薄盘口品种如碳酸锂/钯/铂类）。
- **可用 500ms 五档快照近似替代 L3**：不需要 L3；但 $c_i$ 中的流动性乘数 $\lambda_i$ 建议用盘口五档挂单深度与冲击实测定期校准。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市/执行 (`hft_maker`)

- **概念与算法映射**：(1) **ResSwiGLU Post-Norm + ReZero 门控**适合多品种做市信号网络从独立报价平滑升级至跨品种联合报价；(2) **$\mathrm{SoftMin}_\tau$** 可替代平均 PnL 损失，压制极端行情/跳空窗口的尾部亏损；(3) **Tick-Size 下界成本模型 Eq. (16)/(48)** 可直接评估不同合约在最小变动价位量化约束下的有效做市空间。

### 3.4 可直接落地的候选因子/信号表达式清单

1. **MAD 稳健截尾对数价格 Z-score**：`z = (log(P) - rolling_mean(log(P), L)) / rolling_std(log(P), L); clip(z, med252 ± 5 * 1.48 * MAD252)`，`L ∈ {21, 252}`（Section 3.3）
2. **SoftMin (EVaR) 组合鲁棒损失**：`L = -SR_pool + lambda * tau * log(mean(exp(-SR_b / tau)))`，推荐 `tau = 0.2, lambda = 0.1`（Eq. 31, 33, Table 5）
3. **Macro-Graph Soft-Bias GAT 层**：`alpha_ij = softmax_j( (Q h_i)^T (K h_{j,t-1}) / sqrt(d) + ln(A_ij) )`（Eq. 25，用国内产业链先验邻接矩阵 $A$）
4. **MVO-TP 强基线对照公式**：`p_t ∝ (Sigma_LW + kappa * I)^(-1) @ (s_t + kappa * p_{t-1})`，`kappa = 10`（Eq. 39）
