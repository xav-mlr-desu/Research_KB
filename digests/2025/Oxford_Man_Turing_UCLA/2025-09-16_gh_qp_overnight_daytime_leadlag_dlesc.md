---
schema_version: '2.0'
doc_id: gh_qp_overnight_daytime_leadlag
title: A tug of war across the market：隔夜与日间跨股票领先滞后网络与 d-LE-SC 聚类策略
source_type: academic_paper
institution: Oxford_Man_Turing_UCLA
institution_type: academic
source_channel: github_quantsplaybook
series: SSRN-5371952
authors:
- Yutong Lu
- Ning Zhang
- Gesine Reinert
- Mihai Cucuringu
report_date: '2025-09-16'
year: '2025'
publish_date: '2025-09-16'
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
- futures_treasury
- convertible_bond
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- graph_network_spillover
- cs_multifactor
- dl_rl_gp_mining
economic_l1:
- momentum_trend
- reversal_mean_reversion
- network_graph_alt
- ml_composite_meta
economic_l2:
- lead_lag_spillover
- intraday_overnight_reversal
- similarity_pattern
- dl_sequence_embedding
input_freq: daily
holding_horizon: intraday
data_tiers:
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- graph_network
- statistical_econometric
- cross_sectional_sorting
- deep_learning
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2025/Oxford_Man_Turing_UCLA/2025-09-16_gh_qp_overnight_daytime_leadlag_dlesc.md
abstract: 牛津大学/Oxford-Man/图灵研究院/UCLA 团队（Lu et al., 2025, SSRN 5371952）将 Lou et al. (2019) 的单股隔夜-日间“拔河效应”扩展至全市场有向带符号跨股票领先滞后网络，提出基于有向随机区块模型极大似然的定向谱聚类算法 d-LE-SC，严格分离 Leader（仅提取信号）与 Lagger（仅执行交易）两大不相交群体。2000–2024 美股 CRSP 市值前 10% 股票（日均约 630 只）回测中，Overnight-lead-Daytime 年化收益 32.11%、夏普 2.37、回撤 17.44%、FF5+MOM Alpha 11.99%（t=11.11）；开收盘双调仓组合毛年化 47.91%、夏普 3.00、换手 3.53，扣除单边 3.5bps 成本后年化 16.77%、夏普 1.05。同时审计了 QuantsPlaybook 复现脚本中的严重 Bug（将当日/领先端收益率误作因子值导致前视）及附带的独立神经网络模块 DeltaLag.py。
---

# A tug of war across the market：隔夜与日间跨股票领先滞后网络与 d-LE-SC 聚类策略

## 1. 元数据与来源说明

- **论文标题**：*A tug of war across the market: overnight-vs-daytime lead-lag networks and clustering-based portfolio strategies*
- **作者与机构**：Yutong Lu（牛津大学统计系）、Ning Zhang（牛津大学统计系）、Gesine Reinert（牛津大学统计系 & Alan Turing Institute）、Mihai Cucuringu（牛津大学、Oxford-Man Institute、Alan Turing Institute & UCLA 数学系）→ `Oxford_Man_Turing_UCLA`（`academic`）
- **发布日期**：`2025-09-16`（仓库 `README.md` 索引为 `SSRN-5371952`）
- **源代码仓与路径**：[QuantsPlaybook](https://github.com/hugo2046/QuantsPlaybook) → `B-因子构建类/基于隔夜与日间的网络关系因子/`
- **核验依据**：
  - 完整英文原论文 Markdown：`docs/A tug of war across the market overnight-vs-daytime lead-lag networks and clustering-based portfolio strategies.md`（728 行，含表 1–6 及全部算法公式）
  - 中文摘要：`docs/基于隔夜与日间的网络关系因子.md`（注：其中表 5 被截断、表 3 第 2 行有笔误，本文以英文原论文为准）
  - 实现代码：`dlesc_clustering.py`（GPU/PyTorch d-LE-SC）、`lead_lag_network.py`、`factor_computation.py`、`factor_pipeline.py`、`DeltaLag.py`（独立的 GRU+多滞后交叉注意力模块，非 SSRN-5371952 原文内容）
- **样本与市场**：**美股**（NYSE/AMEX/NASDAQ，CRSP 数据库，`2000-01-03` 至 `2024-12-31`，每日剔除滚动 60 日缺失率 ≥10% 后取市值前 10% 流动股，日均约 630 只）。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 隔夜/日间收益分解与有向带符号网络

将日收益拆解为隔夜与日间两部分：

$$r_{i,t}^{\text{cc}} = \frac{P_{i,t}^{\text{adj.close}}}{P_{i,t-1}^{\text{adj.close}}} - 1, \qquad r_{i,t}^{\text{day}} = \frac{P_{i,t}^{\text{close}}}{P_{i,t}^{\text{open}}} - 1, \qquad r_{i,t}^{\text{on}} = \frac{1 + r_{i,t}^{\text{cc}}}{1 + r_{i,t}^{\text{day}}} - 1$$

在 60 个交易日滚动窗口内构造三类有向、带符号相关矩阵 $\mathbf{M}_t$（支持 Pearson 或 Spearman 秩相关）：
1. **Overnight-lead-Daytime（核心）**：$(\mathbf{M}_t^{\text{on}\to\text{day}})_{i,j} = \mathrm{Corr}(r_{i,t}^{\text{on}}, r_{j,t}^{\text{day}})$
2. **Daytime-lead-Overnight**：$(\mathbf{M}_t^{\text{day}\to\text{on}})_{i,j} = \mathrm{Corr}(r_{i,t-1}^{\text{day}}, r_{j,t}^{\text{on}})$
3. **Close-lead-Close（基准）**：$(\mathbf{M}_t^{\text{cc}\to\text{cc}})_{i,j} = \mathrm{Corr}(r_{i,t-1}^{\text{cc}}, r_{j,t}^{\text{cc}})$

取绝对值邻接矩阵 $\mathbf{A}_t = |\mathbf{M}_t|$ 用于无符号方向性流聚类；保留符号的 $\mathbf{M}_t$ 用于下游多空打分。

### 2.2 d-LE-SC 定向谱聚类算法（论文第 4.2 节算法 1）

基于有向随机区块模型（DSBM），针对两个不相交群体 $C_{\text{lead}}, C_{\text{lag}}$ 定义正向流 $F_{1\to 2}=\sum_{i\in C_1,j\in C_2} a_{ij}$、净流量 $\mathrm{NF}=|F_{1\to 2}-F_{2\to 1}|$ 与总流量 $\mathrm{TF}=F_{1\to 2}+F_{2\to 1}$，极大似然目标为：

$$\max_{C_{\text{lead}},\,C_{\text{lag}}} \left[\log\!\left(\frac{1-\eta}{\eta}\right)\cdot \mathrm{NF} + \log\!\left(\frac{1}{4\eta(1-\eta)}\right)\cdot \mathrm{TF}\right], \quad \eta\in(0, 0.5)$$

通过迭代谱松弛求解 Hermitian 矩阵：

$$\mathbf{H} = \log\!\left(\frac{1}{4\eta(1-\eta)}\right)(\mathbf{A}_t + \mathbf{A}_t^\top) + \mathrm{i}\cdot \log\!\left(\frac{1-\eta}{\eta}\right)(\mathbf{A}_t - \mathbf{A}_t^\top)$$

1. 计算 $\mathbf{H}$ 最大实特征值对应的复特征向量 $\mathbf{v}_1$；
2. 构造二维嵌入 $[\Re(\mathbf{v}_1), \Im(\mathbf{v}_1)]$ 并做 2-means 聚类得 $C_1, C_2$；
3. 若 $F_{1\to 2} < F_{2\to 1}$ 则交换两簇确定 $(C_{\text{lead}}, C_{\text{lag}})$；
4. 更新噪声参数：$\eta \leftarrow \min\!\left(\frac{F_{\text{lead}\to\text{lag}}}{\mathrm{TF}}, \frac{F_{\text{lag}\to\text{lead}}}{\mathrm{TF}}\right)$，迭代至收敛（代码中截断至 $[10^{-10}, 0.5-10^{-10}]$）。

### 2.3 信号与执行分离的组合构建（严格剥离单股自相关）

- **领先得分与方向信号（仅从 $C_{\text{lead}}$ 提取）**：
  $$\mathrm{LeadScore}_i(t) = \sum_j (\mathbf{A}_t)_{i,j}\ (i\in C_{\text{lead}}), \qquad \mathrm{Signal}(t) = \frac{1}{|T_{\text{lead}}|}\sum_{i\in T_{\text{lead}}} r_{i,t}^{\text{lead}}$$
  其中 $T_{\text{lead}}$ 为 $C_{\text{lead}}$ 中得分前 50% 股票。
- **滞后得分与多空执行（仅在 $C_{\text{lag}}$ 内交易）**：
  $$\mathrm{LagScore}_j(t) = \sum_{i\in C_{\text{lead}}} (\mathbf{M}_t)_{i,j}\ (j\in C_{\text{lag}})$$
  若 $\mathrm{Signal}(t) > 0$，做多 $C_{\text{lag}}$ 中 `LagScore` 前 20%、做空后 20%；反之方向反转：
  $$R_{t+1}^{\text{port}} = \mathrm{sgn}\big(\mathrm{Signal}(t)\big)\left(\frac{1}{|T_{\text{top}}|}\sum_{j\in T_{\text{top}}} r_{j,t+1}^{\text{lag}} - \frac{1}{|T_{\text{bottom}}|}\sum_{j\in T_{\text{bottom}}} r_{j,t+1}^{\text{lag}}\right)$$

### 2.4 附带独立模块：`DeltaLag.py`（动态多滞后跨股票注意力网络）

仓库另附 `DeltaLag.py`（非 SSRN-5371952 原文），为 PyTorch 实现的神经动态领先滞后预测器：用 GRU 编码输入特征 $X\in\mathbb{R}^{N\times T\times F}$ 得到隐状态 $H$，取末时刻 Query $q_i = W_q h_{i,T}$ 与近 $l_{\max}$ 步所有其他股票 Key $k_{j,\tau} = W_k h_{j,\tau}$ 计算屏蔽对角线后的点积注意力分数，选取 Top-$K$ `(leader, lag)` 对，对原始特征 `x[leader_indices, time_indices]` 按 softmax 注意力加权聚合后经 MLP（`Linear→LeakyReLU→Linear`）预测未来收益。

### 2.5 原论文核验实证绩效（`2000-01-03` 至 `2024-12-31`，美股 CRSP，原文表 1–6）

#### （1）聚类方法与网络方向对比（原文表 1，d-LE-SC 列，毛收益）

| 网络方向 | 算法 | 年化收益 | 年化波动 | 最大回撤 | 日胜率 | 夏普比 | Calmar |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Overnight-lead-Daytime`** | **d-LE-SC** | **32.11%** | 13.55% | **17.44%** | **57.58%** | **2.37** | **1.84** |
| `Overnight-lead-Daytime` | LE-SC / Herm / BibSym / Spectral / SVD | 30.20 / 30.92 / 28.08 / 21.81 / 20.58% | 13.61–11.28% | 18.26–35.36% | 57.01–54.97% | 2.22 / 2.25 / 2.23 / 1.77 / 1.82 | 1.65–0.62 |
| `Daytime-lead-Overnight` | d-LE-SC | 15.79% | 7.55% | 11.12% | 55.67% | 2.09 | 1.42 |
| `CL-lead-CL` | d-LE-SC | 23.35% | 15.00% | 53.97% | 53.85% | 1.56 | 0.43 |

- **因子模型 Alpha**（原文表 2 Panel B，年化 %）：`Overnight-lead-Daytime` 在 CAPM / FF3 / FF3+MOM / FF5 / FF5+MOM 下 Alpha 为 **12.00%–12.05%**（t 值 `11.10–11.18`，均 1% 显著）；`Daytime-lead-Overnight` 为 **5.58%–5.74%**（t `9.29–9.57`）；`CL-lead-CL` 为 **8.29%–8.57%**（t `6.94–7.19`）。
- **控制单股层面反转因子后 Alpha**（原文表 3）：`Overnight-lead-Daytime` 相对 `overnight-to-daytime` 单股反转敞口 `-0.0462***`（负相关！），截距 Alpha **0.1271***（t=11.61）**（注：原文表 3 第 2 行标题误将 `Daytime-lead-overnight` 印作 `Overnight-lead-daytime`，其 Alpha 为 `0.0549***`, t=`9.04`）。
- **衰减与演化**（表 4）：2010 年代后单股隔夜/日间反转夏普大幅衰减至 0–1 左右（2023–2024 仅 0.12/0.64 与 2.17/-0.06），而跨股票 `Overnight-lead-Daytime` 仍稳健维持 **1.86（2023）** 与 **1.81（2024）**。
- **相关性度量稳健性**（表 6）：`Overnight-lead-Daytime` Pearson 与 Spearman 接近（夏普 2.37 vs 2.30）；`Daytime-lead-Overnight` 用 Spearman **显著提升**（年化 15.79%→**22.56%**，夏普 2.09→**2.73**，回撤 11.12%→**6.62%**，Calmar 1.42→**3.41**），提示日间→隔夜存在非线性关系。
- **开收盘双调仓与交易成本**（表 5）：每日开盘+收盘双次调仓，毛年化收益 **47.91%**、波动 **15.96%**、最大回撤 **17.16%**、日胜率 **58.71%**、夏普 **3.00**、Calmar **2.79**、平均换手率 **3.53**；**扣除单边 3.5 bps 线性交易成本后，年化收益降至 16.77%、夏普 1.05**（原论文明确警示单独策略扣费后边际吸引力有限）。

### 2.6 QuantsPlaybook 复现代码严重 Bug 审计

1. **严重语义与前视 Bug（`factor_computation.py` 第 280–286 行）**：`compute_factor_values` 把 **`daily_returns[long_indices]`**（已实现收益率而非 `lag_scores` 预测得分！）写入 `factor_df`，其余全部设为 `NaN`（下游转为 `0.0`），彻底销毁了截面排序语义并引入严重前视！
2. **严重错配与前视 Bug（`factor_pipeline.py` 第 149–195 行）**：① `current_returns = slice_lead_arr[-1]` 用**领先端收益**（而非滞后端下一期收益）填进 `long_ret_mat`/`short_ret_mat`；② 在 `overnight_lead_daytime` 中窗口包含当日 `daytime_return`，用其相关性选股并赋值当日收益构成严重前视；③ 在 `for day_idx` 循环内**每日重建整张 `pd.DataFrame`**（$O(T^2 N)$ 性能灾变）。
3. **缺失值填充缺陷（`factor_computation.py` 第 169 行、`factor_pipeline.py`）**：`np.mean(np.nan_to_num(lead_returns))` 将停牌/缺失股当作 `0` 收益稀释信号；`dlesc_clustering.py` 的 `_determine_lead_lag_direction` 与 Hermitian 矩阵构造及 `η` 更新公式本身正确无误。
4. **A 股执行障碍**：原文美股采用开盘价入场、收盘价退出并做空滞后组；A 股受 **T+1 制度**限制无法日内开平（买入后当日不能卖出），且融券成本高昂，需改为**持仓底仓日内轮换/T+0 或切换至股指/商品期货**。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)
- **适用评级**：`adapt_needed`（需适配）。因 A 股 T+1 限制无法直接复制美股 `Overnight-lead-Daytime` 纯日内开→收多空，但可将 **$\mathrm{sgn}(\mathrm{Signal}(t))\cdot \mathrm{LagScore}_j(t)$** 改造为**日频 T+1 因子**（例如：在早盘开盘后用已知昨收→今开 `r_on` 的 `Signal(t)` 结合前 60 日滚动 `M_{t-1}` 给滞后股打分，作为盘中/次日择股或已有底仓 T+0 增强信号），或重点迁移 **`Daytime-lead-Overnight`（Spearman）**（昨收买今开卖在制度上符合 T+1！）。须先彻底重写 `factor_computation.py`/`factor_pipeline.py` 以修复上述前视与收益错配 Bug。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)
- **可直接用于分钟/日频 CTA**：**天然完美适配 (`direct`)**！国内商品期货与股指期货同时具备 **T+0、双向做空、极低保证金及夜盘/白盘双交易时段**，可零障碍复现原论文框架——用 **夜盘→白盘（`Night-lead-Day`）** 与 **白盘→夜盘（`Day-lead-Night`，建议优先使用 Spearman 秩相关）** 构筑全市场 40–60 品种（或同产业链品种群）有向网络！经 d-LE-SC 切分领先品种与跟随品种后，仅用领先簇夜盘收益预测跟随簇白盘方向，完美剥离单品种自身隔夜反转噪声。需重点核验：中国商品期货夜盘收盘时刻不一（23:00 / 01:00 / 02:30），须按品种对齐真实开/收时间，并纳入**换手率与平今仓手续费**约束（建议引入原文第 7 节提到的时序聚类稳定性惩罚，降低每日集群切换换手）。
- **需适配品种 (`adapt_needed`)**：`futures_treasury`（仅 4 个品种）节点过少，但可作为 **Lagger 端**或跨资产节点融入“股票-商品-债券”多资产有向网络；`futures_index`（IH/IF/IC/IM）与商品宽基/板块指数可组合成 ~20–30 节点的跨资产夜白盘传导网络。
- **可用 500ms 五档快照近似替代 L3**：不需要 L3 数据；在日内高频（如开盘前 15 分钟→午盘/尾盘）同样可用 500ms 快照合成的分钟收益矩阵构建有向 `Open15m-lead-RestOfDay` 领先滞后网络。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市/执行 (`hft_maker`)
- **状态变量映射**：d-LE-SC 动态输出 $(C_{\text{lead}}, C_{\text{lag}})$ 与 `LagScore`，在跨品种做市中映射为**实时有向传导 beta 矩阵**：当高流动性 Leader 品种簇出现夜盘/集合竞价或脉冲价格发现时，预测 Lagger 品种簇即将出现的顺向/逆向补涨跌幅度。
- **延迟/撤单/库存控制**：做市商在 Lagger 品种上挂单时，应监控 `T_lead` 实时合成信号；当 `sgn(Signal)` × `LagScore_j` 超出阈值时，提前向传导方向倾斜报价并撤销逆向被动挂单以规避跨品种延迟套利（latency arbitrage）导致的毒性成交；注意实际部署需用**增量特征分解/热启动**替代每日重跑全矩阵 `eigh`。

### 3.4 可直接落地的候选因子/信号表达式清单
1. `ON_LEAD_DAY_LAGSCORE = sgn(mean_top50(r_on[C_lead, t])) * sum_{i in C_lead}(Corr_60d(r_on[i], r_day[j]))`（方向 `+1`，仅作用于 `j in C_lag`，核心策略，美股毛夏普 `2.37`）
2. `DAY_LEAD_ON_LAGSCORE_SP = sgn(mean_top50(r_day[C_lead, t-1])) * sum_{i in C_lead}(Spearman_60d(r_day[i,t-1], r_on[j,t]))`（方向 `+1`，Spearman 版美股毛夏普 `2.73`、回撤 `6.62%`）
3. `CL_LEAD_CL_LAGSCORE = sgn(mean_top50(r_cc[C_lead, t-1])) * sum_{i in C_lead}(Corr_60d(r_cc[i,t-1], r_cc[j,t]))`（方向 `+1`，传统日频基准，2015 后明显衰减）
4. `DLESC_HERMITIAN = log(1/(4*eta*(1-eta)))*(A + A^T) + 1j*log((1-eta)/eta)*(A - A^T)`（方向 `0`，有向谱聚类核心算子）
5. `DeltaLag_Attn_Pred = MLP(sum_k(softmax(q_i · k_{j,lag}) * x_{j,T-lag}))`（方向 `+1`，独立附带 GRU+多滞后交叉注意力神经模块）
