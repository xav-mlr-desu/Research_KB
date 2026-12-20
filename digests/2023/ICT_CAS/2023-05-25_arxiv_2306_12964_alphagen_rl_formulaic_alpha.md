---
schema_version: '2.0'
doc_id: arxiv_2306_12964
title: Generating Synergistic Formulaic Alpha Collections via Reinforcement Learning
source_type: academic_paper
institution: ICT_CAS
institution_type: academic
source_channel: arxiv
series: KDD 2023
authors:
- Shuo Yu
- Hongyan Xue
- Xiang Ao
- Feiyang Pan
- Jia He
- Dandan Tu
- Qing He
report_date: '2023-05-25'
year: '2023'
publish_date: '2023-05-25'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- futures_index
- futures_commodity
migration_matrix:
  cn_equity: native
  futures_commodity: adapt_needed
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: ai_ml_infrastructure
strategy_tracks:
- cs_multifactor
- index_enhancement
- dl_rl_gp_mining
economic_l1:
- ml_composite_meta
- liquidity_microstructure
- volatility_higher_moments
economic_l2:
- rl_dynamic_weighting
- gp_symbolic_alpha
- multi_factor_combiner
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- reinforcement_learning
- closed_form_formula
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- arXiv:2306.12964
- DOI:10.1145/3580305.3599831
source_url: https://arxiv.org/abs/2306.12964
digest_rel_path: digests/2023/ICT_CAS/2023-05-25_arxiv_2306_12964_alphagen_rl_formulaic_alpha.md
abstract: AlphaGen 提出以强化学习（PPO + 非法动作掩码）在逆波兰表示（RPN）空间内直接最大化下游线性组合模型 IC 的协同公式化因子集合挖掘框架，并通过 Theorem 3.1 将组合 MSE 损失完全转化为单因子 IC 与因子间互 IC 缓存计算；在 A 股沪深300/中证500（2020–2021 测试期）上超越 GP/PPO 单因子挖矿及 XGBoost/LightGBM 基线，并实证反驳了传统两两互 IC<0.7 过滤假设。
---

# AlphaGen：基于强化学习的协同公式化 Alpha 因子集合挖掘（KDD 2023）

## 1. 元数据与来源说明

- **论文标题**：*Generating Synergistic Formulaic Alpha Collections via Reinforcement Learning*（简称 AlphaGen）
- **作者与机构**：Shuo Yu*, Hongyan Xue*, Xiang Ao, Qing He（中科院计算所 ICT_CAS / 国科大）；Feiyang Pan, Jia He, Dandan Tu（Huawei EI Innovation Lab）
- **发表与日期**：arXiv:2306.12964v1 `[q-fin.ST]`（2023-05-25），发表于 ACM SIGKDD '23（2023-08-06–10，DOI: `10.1145/3580305.3599831`）
- **来源链接**：[arXiv:2306.12964](https://arxiv.org/abs/2306.12964)｜开源代码：`https://github.com/RL-MLDM/alphagen/`
- **本地核验来源**：`raw_sources/github/arxiv_pdfs/2306.12964_AlphaGen_RL_Formulaic_Alpha_Yu_2023.pdf`（全 11 页全文及第 7–9 页图表核验）

## 2. 核心逻辑、精确公式与实现口径

### 2.1 问题定义与目标函数

给定 $n$ 只股票、$T$ 个交易日的原始特征张量 $X_t \in \mathbb{R}^{n \times m\tau}$ 及预测目标 $y_t \in \mathbb{R}^n$（本文为未来 20 日收盘价收益率 `Ref(close, -20)/close - 1`），逐日截面 Pearson IC 定义为（Eq. 1–2）：

$$\sigma(u_t, v_t) = \frac{\sum_{i=1}^n (u_{ti} - \bar{u}_t)(v_{ti} - \bar{v}_t)}{\sqrt{\sum_{i=1}^n (u_{ti} - \bar{u}_t)^2 \sum_{i=1}^n (v_{ti} - \bar{v}_t)^2}}, \qquad \bar{\sigma}_y(f) = \mathbb{E}_t[\sigma(f(X_t), y_t)]$$

传统方法（GP 或单因子 RL）逐个挖因子并用两两互 IC $< 0.7$ 去重，忽略了因子与组合模型间的协同效应。AlphaGen 直接以**下游组合模型最优表现**为集合优化目标（Eq. 3）：

$$\max_{\mathcal{F}} \bar{\sigma}_y\bigl(c^*(\cdot; \mathcal{F})\bigr), \qquad c(X; \mathcal{F}, w) = \sum_{j=1}^k w_j f_j(X)$$

### 2.2 截面归一化与 Theorem 3.1（纯 IC 缓存加速 MSE）

所有因子值与标签先施加截面零均值、单位 $L_2$ 范数归一化（Eq. 4）：

$$[\mathcal{N}(u)]_i = \frac{u_i - \bar{u}}{\sqrt{\sum_{j=1}^n (u_j - \bar{u})^2}}$$

由于 $\langle \mathcal{N}(u), \mathcal{N}(v) \rangle = \sigma(u, v)$，组合模型均方误差损失（Eq. 6）等价于（**Theorem 3.1，Eq. 7**）：

$$\mathcal{L}(w) = \frac{1}{nT}\sum_{t=1}^T \|z_t - y_t\|_2^2 = \frac{1}{n}\left(1 - 2\sum_{i=1}^k w_i \bar{\sigma}_y(f_i) + \sum_{i=1}^k \sum_{j=1}^k w_i w_j \bar{\sigma}(f_i(X), f_j(X))\right)$$

该定理消除了梯度下降每步对大矩阵 $z_t$ 的重复计算，只需缓存单因子 IC 与因子间互 IC。**增量组合维护算法（Algorithm 1）**：将新因子 $f_{\text{new}}$ 加入池并随机初始化权重，执行 `num_gradient_steps` 步梯度下降最小化 Eq. 7；若池容量超过阈值 $k$，则剔除绝对权重最小 $|w_p|$ 的因子。

### 2.3 RPN 序列化非平稳 MDP 与 PPO 网络

- **表达式表示**：以逆波兰表示（RPN）序列化表达式树，包含 4 类算子（Table 4，共约 20+）：
  - **CS-U**：`Abs`, `Log`
  - **CS-B**：`+`, `-`, `*`, `/`, `Greater`, `Less`
  - **TS-U**：`Ref`, `Mean`, `Med`, `Sum`, `Std`, `Var`, `Max`, `Min`, `Mad`, `Delta`, `WMA`, `EMA`
  - **TS-B**：`Cov`, `Corr`
  - 常数集：`{-30, -10, -5, -2, -1, -0.5, -0.01, 0.01, 0.5, 1, 2, 5, 10, 30}`；时间窗口：`{10d, 20d, 30d, 40d, 50d}`；序列起止符：`BEG`, `SEP`；最大长度 **20 tokens**。
- **MDP 与奖励（Algorithm 2）**：非终端步奖励为 0，终端步将合法公式送入 Algorithm 1 更新因子池后取组合模型新 IC $r_t = \bar{\sigma}_y(\sum w_i f_i)$；语义非法表达式（如对非正数取 `Log`）给予惩罚奖励 `-1`。因不惩罚长公式，折扣因子设为 $\gamma = 1$。因奖励随因子池动态变化，MDP 非平稳且不重置因子池。
- **合法性保障（Appendix C）**：使用 **Invalid Action Masking** 掩蔽违反 RPN 栈规则、TS 时间窗位置、纯常数子表达式或提前终止 `SEP` 的非法动作。
- **PPO 与网络超参数（Eq. 8 & Appendix D）**：
  $$\mathcal{L}_{CLIP}(\theta) = \hat{\mathbb{E}}_t\Big[\min\bigl(r_t(\theta)\hat{A}_t, \text{clip}(r_t(\theta), 1-\epsilon, 1+\epsilon)\hat{A}_t\bigr)\Big], \quad \epsilon = 0.2$$
  共享特征提取器为 2 层 LSTM（hidden=128, dropout=0.1），策略头与价值头均为 2 层 64 维 MLP。

### 2.4 数据、实验口径与主要结果

- **数据与切分（Section 4.1.1）**：A 股沪深300（CSI300）与中证500（CSI500），来源 Baostock（2023-01-15 前复权）；6 个日频特征 `{open, close, high, low, volume, vwap}`；目标为 20 日收盘收益率；训练集 `2009-01-01 ~ 2018-12-31`，验证集 `2019-01-01 ~ 2019-12-31`，测试集 `2020-01-01 ~ 2021-12-31`。随机算法报告 10 个随机种子均值与标准差；池容量在 `{10, 20, 50, 100}` 择优（Table 2）。

| 方法 | CSI300 IC (std) | CSI300 RankIC (std) | CSI500 IC (std) | CSI500 RankIC (std) |
|---|---:|---:|---:|---:|
| MLP | 0.0250 (0.0068) | 0.0401 (0.0081) | 0.0188 (0.0018) | 0.0458 (0.0045) |
| XGBoost | 0.0404 | 0.0576 | 0.0353 | 0.0639 |
| LightGBM | 0.0259 | 0.0324 | 0.0332 | 0.0609 |
| PPO_top* | -0.0166 (0.0028) | -0.0144 (0.0075) | 0.0025 (0.0076) | 0.0295 (0.0135) |
| GP_top* | 0.0078 (0.0218) | 0.0157 (0.0271) | 0.0200 (0.0112) | 0.0504 (0.0160) |
| PPO_filter* (互IC<0.7) | -0.0044 (0.0107) | 0.0101 (0.0107) | 0.0042 (0.0042) | 0.0506 (0.0052) |
| GP_filter* (互IC<0.7) | 0.0183 (0.0190) | 0.0298 (0.0227) | 0.0117 (0.0083) | 0.0562 (0.0105) |
| **AlphaGen (Ours)\*** | **0.0725 (0.0105)** | **0.0806 (0.0106)** | **0.0438 (0.0064)** | **0.0727 (0.0112)** |

- *注：回测采用 Top-50 / Drop-5 等权日频调仓（Figure 5，CSI300 2020–2021），论文未报告交易手续费率与年化收益/Sharpe/MDD 具体数值（仅绘制净值曲线）。*
- **Table 3 协同案例（CSI300，10 因子集合综合 IC = `0.0511`）**：
  - 因子 #1 `Var(Greater(Greater(Var(low, 50), high), open), 30)` 单因子 IC 仅 `0.0011`（权重 `-0.0295`），但剔除并重训权重后组合 IC 骤降至 `0.0447`。
  - 因子 #2 `Max((Min(Max(close, 20)-30, 20)+100)/30, 20)`（IC=`0.0262`）与因子 #6 `Delta(high, 20)+high-12`（IC=`0.0165`）互 IC 高达 `0.9746`，但线性组合 `0.09317 f2 - 0.07163 f6` 在测试集上 IC 达 **`0.0458`**（超过二者 IC 之和），说明差分方向在向量空间近似正交于原向量，证明传统“互 IC<0.7 过滤”会误杀强协同因子。
  - 因子 #3 `(Mad(high, 50)+0.5) * vwap / close`（IC=`0.0447`, 权重=`0.0343`）；因子 #10 `Max(1 - Max(Corr(low, volume * Log(10^-4 * Max(volume, 10)), 10), 10), 30)`（IC=`0.0488`, 权重=`0.0312`）。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：**原生适用（`native`）**。但需警惕 Table 3 中出现的**非量纲不变常数**（如 `high - 12`, `low - 30`, `10^-4 * volume`），直接用于复权价/股本变动标的或跨股价区间迁移时极易退化；生产化落地时应强制将 `open/high/low/close/vwap` 无量纲化（除以 `close` 或收益率化），并将目标从 20 日改为匹配真实换手与冲击成本的标签（如 5–10 日超额收益），同时补齐滑点、涨跌停及行业/市值中性化检验。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - *可直接用于分钟/日频 CTA*：Theorem 3.1 的纯相关性缓存组合优化器（Algorithm 1）与 RPN+PPO 挖矿管线可直接迁移至**多品种横截面商品/股指期货日频或分钟频 CTA**（改用主力连续复权收益与无量纲算子，屏蔽含绝对价格加减常数的公式）。国债期货截面品种极少（通常仅 TS/TF/T/TL 四个），横截面 IC/RankIC 失真，须改用时序 Sharpe / IC 作为 reward。
  - *可用 500ms 五档快照近似替代 L3*：AlphaGen 仅使用 OHLCV+VWAP，不依赖逐笔数据；若扩充至日内高频，可用 500ms 快照合成的中间价、价差、五档深度失衡等序列直接作为原始特征输入。
  - *依赖逐笔委托无法直接复现*：本文无任何 L3 逐笔委托依赖。
- **高频做市/执行 (`hft_maker`)**：不可直接作为报价引擎，但 Theorem 3.1 的快速增量共线性加权思想可用于高频多信号（OFI/深度失衡/成交方向/微价格）在线 Ridge/OLS 权重裁剪与信号池管理，控制特征维度与推理延迟。
- **可直接落地的候选因子/信号表达式清单**：
  1. 组合优化算子：Theorem 3.1 纯 IC/互 IC 缓存 MSE 损失 + Algorithm 1 增量最小权重裁剪。
  2. `KB_arxiv_2306_12964_02`：`(Mad(high, 50) + 0.5) * vwap / close`（注：建议实盘将 `Mad(high, 50)` 替换为 `Mad(high/close, 50)` 以消除量纲）。
  3. `KB_arxiv_2306_12964_03`：`Max(1 - Max(Corr(low, volume * Log(1e-4 * Max(volume, 10)), 10), 10), 30)`（建议替换为 `Corr(low/close, log(volume/Mean(volume, 20)), 10)`）。
  4. 协同范式：`0.09317 * f_2 - 0.07163 * f_6`（提示在因子入库时采用**边际组合 IC 增益**而非简单互 IC 硬阈值过滤）。
