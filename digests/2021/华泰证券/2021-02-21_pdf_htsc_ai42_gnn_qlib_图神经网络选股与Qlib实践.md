---
schema_version: '2.0'
doc_id: pdf_htsc_ai42_gnn_qlib
title: 图神经网络选股与 Qlib 实践（华泰人工智能系列之四十二）
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券金融工程研究
series: 华泰人工智能系列（第42篇）
authors:
- 林晓明
- 李子钰
- 何康
- 王晨宇
report_date: '2021-02-21'
year: '2021'
publish_date: '2021-02-21'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- futures_commodity
- futures_index
- etf_lof
migration_matrix:
  cn_equity: native
  futures_commodity: adapt_needed
  futures_index: adapt_needed
  futures_treasury: adapt_needed
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: ai_ml_infrastructure
strategy_tracks:
- cs_multifactor
- index_enhancement
- graph_network_spillover
- dl_rl_gp_mining
economic_l1:
- ml_composite_meta
- network_graph_alt
economic_l2:
- dl_sequence_embedding
- supply_chain_industry_graph
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
- alt_text_nlp_graph
reproducibility: needs_feature_eng
methodology:
- graph_network
- deep_learning
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/industry-report/huatai-finengi-report
digest_rel_path: digests/2021/华泰证券/2021-02-21_pdf_htsc_ai42_gnn_qlib_图神经网络选股与Qlib实践.md
abstract: '系统推导谱域图卷积（图拉普拉斯、GFT、ChebNet）到空间域 GNN（GCN、GraphSAGE、GAT）的演进逻辑，并重点解析面向股票横截面的两类图时空网络框架：RSR（LSTM 顺序嵌入 + 显式多关系时间图卷积 TGC）与微软 Qlib 开源平台的动态图注意力网络 GATs_ts（RNN 顺序嵌入 + 隐式全局自注意力 + 可变 batch_size 按交易日打包全部有效股票）。在原版单层 GATs_ts 基础上进一步实现含初始层残差连接的多跳邻居聚合（K=2, 3）以缓解过平滑。基于 Qlib 内置 Alpha158vwap 因子库在沪深 300 成分股（2010-01-04 至 2021-02-02，12 阶段滚动）上回测：虽然单因子 Rank IC 略低于两层循环网络基准（均为 0.09，ICIR 0.63 vs 0.65），但在 TopkDropout（topk=50, n_drop=5，含开仓 0.05%/平仓 0.15% 费率）策略下，一层 GATs_ts（K=1）年化收益 35.70%、夏普比率 1.42、相对沪深 300 年化超额 28.89%、信息比率 2.94、超额最大回撤 -16.92%，全面优于基准 LSTM（年化超额 25.69%、IR 2.64）、多层 GATs_ts（K=2: 25.96%/IR 2.62；K=3: 26.88%/IR 2.63）与附录 LightGBM（21.23%/IR 2.35）。'
---

# 图神经网络选股与 Qlib 实践（华泰人工智能系列之四十二）

## 1. 元数据与来源说明

- **报告标题**：图神经网络选股与 Qlib 实践（华泰人工智能系列之四十二）
- **作者**：林晓明、李子钰、何康（PhD）、王晨宇
- **机构**：华泰证券研究所（华泰研究/金工深度研究）
- **报告日期**：2021-02-21（直接核验自 PDF 第 1 页；`external_report_ids: []`）
- **原始 PDF**：`【华泰金工】人工智能42：图神经网络选股与Qlib实践.pdf`（共 42 页）
- **来源仓库**：`https://github.com/industry-report/huatai-finengi-report`
- **核验方式**：全文提取并逐公式核对谱/空间图卷积、RSR/TGC、GATs_ts；使用 `page_image` 目视核验第 24 页（图表 15：`pytorch_gats_ts.py` 源码）与第 33 页（图表 32：TopkDropout 分年度与全区间回测表），并交叉检查附录图表 43–49。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 从谱域 GFT 到空间域 GCN / GraphSAGE / GAT（图表 11）

对图 $G = (V, E)$、邻接矩阵 $W$、度矩阵 $D = \mathrm{diag}(d_i)$，定义拉普拉斯矩阵 $L = D - W = U \Lambda U^\top$ 与对称标准化拉普拉斯 $L_{\mathrm{sym}} = I_n - D^{-1/2}WD^{-1/2}$。图平滑度（总变差）为：

$$X^\top L X = \sum_{i\sim j} w_{ij}(x_i - x_j)^2 = \sum_{i=1}^n \alpha_i^2 \lambda_i$$

- **GCN（转导式）**：一阶切比雪夫近似加自环重标准化 $\hat{W} = \tilde{D}^{-1/2}\tilde{W}\tilde{D}^{-1/2}$，节点级聚合 $h_i^k = \sigma\left(\Theta_k \sum_{j \in \mathcal{N}(i)\cup\{i\}} \frac{W_{ij}}{\sqrt{(|\mathcal{N}(i)|+1)(|\mathcal{N}(j)|+1)}} h_j^{k-1}\right)$。本质是图低通滤波器，但新增股票需重新训练整图。
- **GraphSAGE（归纳式）**：固定邻域采样 + 可训练对称聚合器（Mean / LSTM / Pool）+ 跳跃拼接：$h_u^k = \sigma\left(W_k \cdot [h_u^{k-1} \parallel \mathrm{AGG}(\{h_{u'}^{k-1}, \forall u'\in \mathcal{N}(u)\})]\right)$。
- **GAT（归纳式，可加多头）**：Masked Self-Attention 对邻居节点计算动态归一化权重：
  $$\alpha_{ij} = \frac{\exp(\mathrm{LeakyReLU}(\vec{a}^\top [W_k \vec{h}_i^{k-1} \parallel W_k \vec{h}_j^{k-1}]))}{\sum_{k\in \mathcal{N}(i)} \exp(\mathrm{LeakyReLU}(\vec{a}^\top [W_k \vec{h}_i^{k-1} \parallel W_k \vec{h}_k^{k-1}]))}, \quad \vec{h}_i^k = \sigma\left(\sum_{j\in \mathcal{N}(i)} \alpha_{ij} W_k \vec{h}_j^{k-1}\right)$$

### 2.2 RSR 关系股票排序框架与时间图卷积 TGC（Feng et al., 2019）

三层结构：**顺序嵌入层**（共享 LSTM 提取 $E^t = \mathrm{LSTM}(X^t) \in \mathbb{R}^{N\times F'}$）$\to$ **关系嵌入层**（基于 $Q$ 类显式二值关系向量 $a_{ji} \in \mathbb{R}^Q$ 的 TGC）$\to$ **预测层**（拼接 $[e_i^t \parallel eg_i^t]$ 输出排序分）。

- **时间敏感嵌入传播（TGC，式 14）**：
  $$eg_i^t = \sum_{\{j \mid \mathrm{sum}(a_{ji}) > 0\}} \frac{g(a_{ji}, e_i^t, e_j^t)}{d_j} e_j^t$$
  其中关系强度函数 $g$ 有两种实现：
  - *显式建模*：$g = (e_i^{t\top} e_j^t) \times \phi(w^\top a_{ji} + b)$（时间相似度 $\times$ 关系重要性）。
  - *隐式建模*（式 15）：$g = \phi(w^\top [e_i^t, e_j^t, a_{ji}] + b)$。
- **回归+成对排序联合损失**：
  $$\ell(\hat{r}^{t+1}, r^{t+1}) = \|\hat{r}^{t+1} - r^{t+1}\|^2 + \alpha \sum_{i=0}^N \sum_{j=0}^N \max\big(0, -(\hat{r}_i^{t+1} - \hat{r}_j^{t+1})(r_i^{t+1} - r_j^{t+1})\big)$$

### 2.3 微软 Qlib `GATs_ts` 源码实现与多跳残差改进（图表 15、19）

- **核心设计**：无需显式关系图，使用 **Global Self-Attention**（全部股票两两拼接节点对，单日作为一个**可变 `batch_size`** 打包，保证同一 batch 内为同一交易日横截面全部有效股票，克服普通 LSTM 按固定 `batch_size=800` 跨日混批、同股重复出现的缺陷）。
- **逐行核验自第 24 页图表 15（`pytorch_gats_ts.py`）的精确前向过程**：
  1. `out, _ = self.rnn(x)`，`hidden = out[:, -1, :]`（形状 `[sample_num, hidden_size]`，取最后时刻 $T$ 隐藏状态）。
  2. `x = W·hidden`, `y = W·hidden`，两两拼接 `[x_i || y_j]`（形状 `[sample_num^2, 2*hidden_size]`）。
  3. `att_weight = softmax_{dim=1}(LeakyReLU(a^T [W·hidden_i || W·hidden_j]))`（形状 `[sample_num, sample_num]`）。
  4. **聚合自环（注意代码直接用原始 `hidden`，未乘 `W`）**：
     $$hidden'_i = hidden_i + \sum_{j \in V} att\_weight_{ij} \times hidden_j$$
  5. `fc_out(LeakyReLU(fc(hidden')))` 输出收益率预测值。
- **多跳邻居与初始层残差连接（图表 19）**：堆叠 $K = \text{num\_layers\_gat} \in \{1, 2, 3\}$ 层 `GATlayer`，每层聚合后均加上 $k=0$ 原始隐藏状态 `out[:, -1, :]`，以抑制深层图网络的过平滑（Over-Smoothing）。

### 2.4 Qlib 实证配置与核心结果（沪深 300 成分股，2010-01-04 ~ 2021-02-02）

- **数据与标签**：`Alpha158vwap` 共 158 个量价因子，`step_len=20`；标签为 `vwap_{t+2}/vwap_{t+1} - 1`（$t$ 日收盘信号，$t+1$ 日均价开仓，$t+2$ 日均价平仓）。
- **预处理**：训练/验证集 `DropnaLabel` + `CSRankNorm`（截面排序转正态 Z-score）；测试集 `RobustZScoreNorm`（中位数/1.48×MAD，截断 $[-3, 3]$）+ `Fillna(0)`。
- **滚动切分**：12 阶段年度滚动，每阶段 **5 年训练 + 1 年验证 + 1 年样本外测试**。
- **关键超参（图表 22、图表 43）**：
  - `GATs_ts`：`d_feat=158`, `step_len=20`, `hidden_size=64`, `num_layers=2`, `dropout=0.7`, `lr=1e-4`, `optimizer=adam`, `mse`, `early_stop=10`, `base_model=LSTM`, `with_pretrain=False`。
  - 基准 `LSTM`（附录图表 43 注：`rnn_type` 实际配置为 **`GRU`**，`dropout=0`, `lr=0.001`）。
- **交易策略**：Qlib `TopkDropout`，每日持仓 `topk=50` 只，换仓 `n_drop=5` 只，仓位系数 `95%`，开仓费率 `0.05%`、平仓费率 `0.15%`、最低 5 元。

**表：单因子 IC、分层与 TopkDropout 策略全区间表现（图表 23、27、32、44、48、49）**

| 模型 | IC / ICIR | RankIC / RankICIR | 分层 Group1 年化超额（免税） | 多空年化（免税） | TopkDropout 年化收益 | 夏普比率 | 最大回撤 | 年化超额（vs HS300） | 信息比率 | 超额最大回撤 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| LightGBM（附录） | 0.08 / 0.64 | 0.09 / **0.70** | 44.66% | 95.14% | 28.03% | 1.08 | -49.70% | 21.23% | 2.35 | -9.96% |
| LSTM 基线* | 0.08 / 0.62 | 0.09 / 0.65 | **47.71%** | **99.44%** | 32.50% | 1.26 | -38.39% | 25.69% | 2.64 | -10.95% |
| **GATs_ts (K=1)** | 0.08 / 0.57 | 0.09 / 0.63 | 44.75% | 95.64% | **35.70%** | **1.42** | **-35.75%** | **28.89%** | **2.94** | -16.92% |
| GATs_ts (K=2) | 0.08 / 0.54 | 0.09 / 0.61 | 42.31% | 89.97% | 32.76% | 1.30 | -38.55% | 25.96% | 2.62 | -16.85% |
| GATs_ts (K=3) | 0.08 / 0.54 | 0.09 / 0.60 | 43.29% | 91.56% | 33.68% | 1.30 | -40.43% | 26.88% | 2.63 | -17.95% |

> `*` 附录图表 43 显示基准配置 `rnn_type: GRU`。**核心洞察**：`GATs_ts (K=1)` 全截面 IC 略弱于基线，但在仅交易每日 Top-5 头部股的 TopkDropout 策略中显著胜出，说明隐式注意力图对**头部股票预测排序**更具辨识力；而 2018 年后所有模型 RankIC 均明显衰减（如 2020 年 GATs_ts K=1 为 0.04），证明模型只能优化因子合成，无法逆转底层 `Alpha158` 量价因子拥挤失效。

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：原生适配（`native`）。可直接基于 Qlib `pytorch_gats_ts.py` 扩展；工程上必须注意：(1) 按日动态 batch（`O(N^2)` 显存），沪深 300/中证 500 规模可直接全图全局注意力，但全 A 股（>5000 只）应引入 GraphSAGE 采样、行业/产业链显式稀疏图或 FlashAttention 改造；(2) `K=1` 效果最优，堆叠 2–3 层增益为负；(3) 2018 后衰减提示需持续替换 `Alpha158` 为高频衍生/基本面/另类新特征。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - **可直接用于分钟/日频 CTA**：需适配（`adapt_needed`）。将股票横截面替换为 30–50 个流动性商品期货品种（节点数 $N$ 远小于股票，$O(N^2)$ 注意力计算极快！），输入各品种时序技术/展期/库存/持仓特征，适合刻画**黑色系/油脂系/能化系跨品种联动与龙头领涨效应**。可叠加 RSR 显式产业链关系向量 $a_{ji}$（如同板块、上下游关系如焦煤-焦炭-螺纹钢、大豆-豆粕-豆油）。
  - **可用 500ms 五档快照近似替代 L3**：无直接强依赖，若做多合约日内共振（如股指 IF/IC/IH/IM 与主力/次主力间跨期领先滞后），可构建小型动态图。
  - **依赖逐笔委托无法直接复现**：无（核心依赖日频因子与可选关系图谱）。
- **高频做市/执行（`hft_maker`）**：全市场 $O(N^2)$ 图注意力不适合微秒级单标的主路径；但在小节点数（$N \le 10$）关联品种（如同交易所相关金属/股指期现/ETF 与成分股龙头）上，轻量 1 层 Cross-Asset Self-Attention 适合作为百毫秒级跨资产领先-滞后（lead-lag）信号模块。
- **可直接落地的候选因子/信号表达式清单**：
  1. `GATs_ts (K=1)`：RNN(`hidden=64, 2 layers`) + Global Self-Attention + 自环 + FC（Qlib 开源可直接跑通）
  2. `GATs_ts (K=2/3)`：含 $k=0$ 初始层残差连接的多跳图注意力网络（防过平滑对照基线）
  3. `RSR + TGC`：显式行业/供应链关系矩阵 $a_{ji}$ + 回归/成对排序联合损失
  4. `Qlib LSTM/GRU` 基线（`Alpha158vwap` + `CSRankNorm` 标签 + `RobustZScoreNorm` 特征标准化）
