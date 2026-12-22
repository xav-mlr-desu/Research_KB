---
schema_version: '2.0'
doc_id: paper_wu_2021_price_graphs_gnn
title: 'Price graphs: Utilizing the structural information of financial time series for stock prediction（价格图：利用金融时间序列结构信息预测股票走势）'
source_type: academic_paper
institution: Beihang_University
institution_type: academic
source_channel: arXiv:2106.02522v5 [q-fin.ST] / Elsevier preprint
series: Elsevier Preprint
authors:
- Junran Wu
- Ke Xu
- Xueyuan Chen
- Shangzhe Li
- Jichang Zhao
report_date: '2021-11-01'
year: '2021'
publish_date: '2021-11-01'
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
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: ai_ml_infrastructure
strategy_tracks:
- dl_rl_gp_mining
- graph_network_spillover
economic_l1:
- ml_composite_meta
- network_graph_alt
economic_l2:
- dl_sequence_embedding
- similarity_pattern
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- graph_network
- deep_learning
kb_status: tier1_verified
external_report_ids: []
source_url: https://arxiv.org/abs/2106.02522
digest_rel_path: digests/2021/Beihang_University/2021-11-01_wu_price_graphs_gnn_stock.md
abstract: 论文提出基于复网络理论的「价格图（Price Graph）」深度学习股票涨跌预测框架，利用无参数的可见性图（Visibility Graph, VG）将单股 6 通道日频价量序列（OHLCVA，回看窗口 T=20）映射为图结构，再通过 struc2vec 提取时间点结构角色嵌入以刻画长程依赖，并利用集体影响力（Collective Influence, CI，半径 l=2）作为节点先验权重注入 DARNN 解码器的时间注意力层以抑制混沌突变噪声，最终经 CAAN 跨资产自注意力输出次日涨跌概率。在 A 股沪深 300 成分股（2010–2018 训练/验证，2019 四季度滚动测试）上取得 67.48%–68.46% 测试准确率（全面超越 ARMA/GARCH/LSTM/DARNN/DARNN-SA/MFNN/CA-SFCN），零成本日频多空模拟交易平均累计收益达 47.91%。
---

# Price graphs: Utilizing the structural information of financial time series for stock prediction（价格图：利用金融时间序列结构信息预测股票走势）

## 1. 元数据与来源说明

- **原始标题**：*Price graphs: Utilizing the structural information of financial time series for stock prediction*
- **作者与机构**：Junran Wu、Ke Xu、Xueyuan Chen、Shangzhe Li、Jichang Zhao（北京航空航天大学：软件开发环境国家重点实验室、数学科学学院、经济管理学院）。
- **发表/上传日期**：2021-11-01（arXiv 印记 `arXiv:2106.02522v5 [q-fin.ST] 1 Nov 2021`；首页左下标注 *Preprint submitted to Elsevier, November 2, 2021*）。
- **来源链接**：[arXiv:2106.02522](https://arxiv.org/abs/2106.02522) / 作者开源代码：[github.com/BUAA-WJR/PriceGraph](https://github.com/BUAA-WJR/PriceGraph) / 原始 PDF：`raw_sources/github/track_a/CTA-Quant-Papers/84_Price_Graphs_GNN_Stock_Wu2021.pdf`（47 页）。
- **核验注记**：
  1. 尽管原始文件名含 `GNN`，但论文**未使用端到端图神经网络（GCN/GAT）消息传递层**，而是采用「VG 构图 → `struc2vec` 图嵌入 + `CI` 节点权重 → 6 路 DARNN + CAAN 自注意力」。作者在 Section 7 明确将端到端 GNN 列为未来工作。
  2. 实证市场为**中国 A 股沪深 300（CSI-300）**而非美股，故元数据 `market_region` 如实设为 `cn_onshore`。
- **校验口径**：通过 `pdftotext -layout` 提取并精读全文 1–7 节、算法伪代码及 Tables 1–3，核对首页图像。

---

## 2. 核心逻辑、精确公式与实现口径

框架由两大模块构成：**时间序列图嵌入模块（Time Series Embedding Module）** 与 **预测模块（Prediction Module）**。

### 2.1 时间序列图嵌入模块

输入为单只股票在时刻 $t$ 回看窗口 $T=20$ 日的 6 通道复权价量数据 $P_t \in \mathbb{R}^{6 \times T}$（收盘价 C、开盘价 O、最高价 H、最低价 L、成交额 A、成交量 V，来源 Tushare）。

1. **可见性图（Visibility Graph, VG）转换**（式 1，无参数、对水平/垂直平移不变）：对序列中任意两点 $(t_i, p_i)$ 与 $(t_j, p_j)$（$p_i, p_j > 0$），当且仅当所有中间点 $t_i < t_k < t_j$ 满足以下严格不等式时建立连边：

   $$p_k < p_i + \frac{t_k - t_i}{t_j - t_i}(p_j - p_i)$$

   6 通道分别映射为 $G_t = [G_t^C, G_t^O, G_t^H, G_t^L, G_t^A, G_t^V]$，每张图包含 $T=20$ 个节点。远端时间节点间存在直接捷径边，可绕过 RNN 长序列梯度消失瓶颈。

2. **集体影响力（Collective Influence, CI）节点权重**（式 2）：用于识别真正具备网络传播影响力的关键时间点，避免时间注意力被极端噪声/突变孤立尖峰（高度数但低 CI）误导：

   $$CI_l(i) = (d_i - 1)\sum_{j \in \partial \text{Ball}(i,l)} (d_j - 1)$$

   其中 $d_i$ 为节点 $i$ 的度，$\partial\text{Ball}(i,l)$ 为距节点 $i$ 最短路径恰为 $l$ 的边界节点集合。论文针对 20 节点小图取半径 **$l = 2$**（大图中常规取 $l=3$）。得到先验权重矩阵 $CI_t \in \mathbb{R}^{6\times T}$。

3. **struc2vec 节点结构嵌入**（式 3–5）：构造 $k$-hop 辅助完全加权图，边权按有序度序列 $R_k(v)$ 的差异递归累加：

   $$w_k(v, u) = w_{k-1}(v, u) + d(R_k(v), R_k(u)), \qquad w_0(v, u) = 0$$

   经随机游走与 Skip-gram 目标函数 $\max_g \sum_{u\in V} \log \Pr(N(u)|g(u))$ 学得结构嵌入张量 $\mathbb{X}_t \in \mathbb{R}^{6 \times T \times E}$。实验超参数：`walk-length = 10`、`window-size = 3`。

### 2.2 预测模块：CI 加权双阶段注意力 RNN + CAAN

1. **6 路结构信息学习器（DARNN + CI 先验注意力）**（式 6–15）：每通道独立使用一个 DARNN 编码器-解码器（隐层维度 $m \in \{32,64,128,256\}$ 网格搜索）。
   - 编码器输入注意力：通过 $c_t^k = v_c^\top \tanh(W_c[h_{t-1}; s_{t-1}] + U_c x^k)$ 与 Softmax 对各嵌入维度加权。
   - **解码器 CI 增强时间注意力**（式 14，核心改进点）：

     $$\tilde{d}_t^i = v_d^\top \tanh\!\left(W_d[h'_{t-1}; s'_{t-1}] + U_d h_i + w_d CI_i\right), \qquad \beta_t^i = \frac{\exp(\tilde{d}_t^i)}{\sum_{j=1}^T \exp(\tilde{d}_t^j)}$$

   - 6 路解码输出 $S_t^I \in \mathbb{R}^m$ 逐元素相加得股票表示 $r_t = \sum_{I\in\{C,O,H,L,A,V\}} S_t^I$。

2. **跨资产自注意力网络（CAAN）与分类头**（式 16–19）：在同一 batch 内不同股票间执行缩放点积自注意力（$q_i = W_q r_i, k_j = W_k r_j, v_j = W_v r_j$）：

   $$l_{ij} = \frac{q_i^\top \cdot k_j}{\sqrt{D_k}}, \qquad \gamma_{ij} = \frac{\exp(l_{ij})}{\sum_{j'=1}^I \exp(l_{ij'})}, \qquad a_i = \sum_{j=1}^I \gamma_{ij} v_j, \qquad \hat{y}_i = \text{sigmoid}(W_{fc} a_i + b_{fc})$$

3. **标签与优化设置**（式 20）：二分类目标 $y = \mathbb{I}(p_{t+1}^c > p_t^c)$，损失函数为二元交叉熵（BCE），Adam 优化器初始学习率 `1e-3`，batch size 网格搜索 `{32, 128, 256}`，PyTorch 实现。

### 2.3 实验数据集与基准对比结果（Tables 1–3）

- **数据划分**：沪深 300 成分股（2010-01-01 至 2019-12-31，复权日线）。Train/Val（2010–2018）共 **530,284** 样本（跌 52.15% / 涨 47.85%），随机 70%/30% 切分训练与验证集；测试集为 2019 年 4 个季度滚动窗口，共 **72,545** 样本（S1: 16,992；S2: 17,765；S3: 19,488；S4: 18,300）。
- **测试集准确率对比（Table 2，%）**：

| 模型 | 2019(S1) | 2019(S2) | 2019(S3) | 2019(S4) |
| :--- | :---: | :---: | :---: | :---: |
| ARMA | 50.15 | 50.75 | 49.89 | 50.07 |
| GARCH | 50.28 | 50.66 | 50.43 | 50.36 |
| LSTM | 57.94 | 59.88 | 56.71 | 54.75 |
| DARNN | 60.87 | 62.03 | 60.62 | 61.54 |
| MFNN | 61.21 | 63.00 | 62.74 | 64.69 |
| DARNN-SA | 64.32 | 66.23 | 65.47 | 65.63 |
| CA-SFCN | 65.51 | 67.21 | 66.10 | 67.30 |
| **Our framework (PriceGraph)** | **67.48** | **68.46** | **68.34** | **67.91** |

- **消融实验（Table 3，%）**：
  - 单通道价格图嵌入（PGE）准确率普遍 `58.37%–64.13%`，价格类（Close/Open/High/Low）持续优于量额类（Amount/Volume），其中 Close-PGE 在 S1/S3/S4 最高（61.24%/62.23%/60.54%）；
  - 仅在原始价量输入模型上注入 CI 节点权重：**DARNN-NW** 四季准确率提升 `+0.46% ~ +1.27%`；**DARNN-SA-NW** 提升 `+0.17% ~ +1.35%`，证实 CI 正则确有独立增益。
- **模拟交易结果（Section 6.3）**：以预测日收盘价建仓、次日收盘价平仓（持仓 1 天），等权**多空**交易，**零交易成本**，收益复投。本框架在 2019 四季度平均累计收益为 **47.91%**（居所有模型首位）。*论文未报告夏普比、最大回撤、换手率、分季精确净值及扣费后收益。*

> **实务核验与方法论警示**：
> 1. **模拟交易口径偏理想**：日度全截面等权多空 + 零交易成本 + 当日收盘价建仓（未考虑跌停/停牌/融券券源缺失及 A 股单边 10–15bp 费率冲击），实际纯多头扣费后收益会远低于 47.91%。
> 2. **训练/验证划分存在轻微泄漏风险**：2010–2018 的训练/验证集按样本**随机** 70%/30% 切分（而非严格时序切分），超参数选择可能受同日截面信息重叠影响（尽管 2019 测试集严格样本外）。
> 3. **标签定义与量纲**：`y = I(close_{t+1} > close_t)` 不区分涨跌幅度，可能出现高准确率但低盈亏比；迁移至量化选股时宜改为截面 RankIC/超额收益回归目标。
> 4. **CI 计算特征亮点**：KS 检验表明样本股 `002624` 的 Rise 与 Fall 两组 6 通道 CI 分布 $p < 0.001$；案例图 Fig. 6 展示第 15 日异常突变点虽度数最大，但 CI 注意力能将权重转向第 18/8/7 日真正有趋势传导价值的节点。

---

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：
  - *原生（Native）匹配*：论文即基于 A 股沪深 300 日频 OHLCVA 开发并开源 PyTorch 代码。推荐拆解出两个轻量可独立检验的子模块落地：
    1. **CI 先验注意力模块**：直接嵌入现有 GRU/LSTM/Transformer 选股模型的时间注意力打分中（仅增加 1 个标量参数 $w_d$），可有效过滤涨跌停脉冲与孤立长影线噪声；
    2. **可见性图统计特征**：提取每日 $T=20$ 窗口内 Close/High/Low 的 VG 节点度数、CI 指数、平均最短路径等手工标量特征接入 LightGBM/线性多因子池（比逐股逐日跑 `struc2vec` 计算成本低几个数量级！）。
  - *注意*：CAAN 跨资产自注意力仅在**同一交易日截面 batch** 内才有经济意义（原文按 batch 计算股票间注意力，工程复现须确保 batch 按日期分组，避免跨期未来股票泄漏！）。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - *可直接用于分钟/日频 CTA*：VG + CI + 嵌入完全仅依赖 OHLCVA 序列，**零 L3 依赖**。对流动性主力期货合约（日线或 5/15 分钟 K 线，窗口 $T=20$），计算速度极快，可将最近一根 K 线的 CI 值或 CI 加权均价偏离度作为新型形态/结构因子测试。
  - *可用 500ms 五档快照近似替代 L3*：可将 500ms 中间价或成交量序列聚合至 1m/5m bar 后构造 VG 价格图。
  - *依赖逐笔委托无法直接复现*：无。
- **高频做市/执行（`hft_maker`）**：
  - `struc2vec` 随机游走计算开销过高，无法用于微秒级实盘推理；但 **VG 边连接判定（线性斜率比较，单窗口 $O(T^2)$）与 $CI_l$ 指标**可轻量 C++/Numba 化，在 100ms–1s 滑动窗口中间价序列上用于识别「真正突破支撑节点」vs「孤立扫单毛刺」。
- **可直接落地的候选因子/信号表达式清单**：
  1. `Visibility Graph 构图条件`: $p_k < p_i + \frac{t_k - t_i}{t_j - t_i}(p_j - p_i),\ \forall t_i < t_k < t_j$
  2. `集体影响力节点权重 CI_l`: $CI_l(i) = (d_i - 1)\sum_{j\in\partial\text{Ball}(i,l)}(d_j - 1),\ l=2$
  3. `struc2vec 结构角色嵌入`: $w_k(v,u) = w_{k-1}(v,u) + d(R_k(v), R_k(u))$
  4. `CI 增强时间注意力`: $\tilde{d}_t^i = v_d^\top \tanh(W_d[h'_{t-1}; s'_{t-1}] + U_d h_i + w_d CI_i)$
