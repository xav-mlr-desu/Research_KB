---
schema_version: '2.0'
doc_id: pdf_htsc_ind11_io_supply_chain
title: 基于投入产出表的产业链分析——华泰行业轮动系列报告之十一
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券金融工程研究
series: 华泰行业轮动系列报告之十一
authors:
- 林晓明
- 李聪
- 刘志成
- 王佳星
report_date: '2019-12-23'
year: '2019'
publish_date: '2019-12-23'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- futures_commodity
migration_matrix:
  cn_equity: direct
  futures_commodity: adapt_needed
  futures_index: not_applicable
  futures_treasury: not_applicable
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: sector_style_rotation
strategy_tracks:
- industry_rotation
- graph_network_spillover
- macro_cycle_clock
economic_l1:
- network_graph_alt
- momentum_trend
economic_l2:
- supply_chain_industry_graph
- lead_lag_spillover
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- rates_macro_indicators
- price_daily_ohlcv
- alt_text_nlp_graph
reproducibility: needs_alt_or_external_data
methodology:
- graph_network
- statistical_econometric
- closed_form_formula
kb_status: tier1_verified
external_report_ids:
- '4117330'
source_url: https://github.com/industry-report/huatai-finengi-report
digest_rel_path: digests/2019/华泰证券/2019-12-23_htsc_ind11_io_supply_chain_rotation.md
abstract: 报告基于国家统计局2002（122部门）、2007（135部门）、2012（139部门）、2017（149部门）四期全国投入产出表，建立至27个中信一级行业（剔除国防军工与综合）的映射矩阵，运用列昂惕夫逆矩阵B=(I-A)^(-1)、Ghosh逆矩阵G=(I-H)^(-1)、感应度/影响力系数（含产值加权）、平均传导轮次APL、上游度系数D_i及三大最终需求生产诱发度γ_ik，定量将行业划分为上游（有色/煤炭/石化/农林牧渔4个）、中游（钢铁/化工/机械/电新等9个）与下游（计算机/通信/医药/家电/食品饮料等11个），并用产业关联度矩阵F=0.5*(B-I+G-I)对APL矩阵剪枝（阈值F>0.1、强联系F>0.3且1≤APL≤3），梳理出石化、制造业、农林牧渔三条主干产业链。2002—2017结构变迁显示电子元器件产业链地位显著攀升、消费对食品饮料生产诱发度登顶（0.25）。在2005/2010/2014至今三个子区间对月度行业超额收益做格兰杰因果检验与1~12期领先滞后回归发现：绝大多数行业配对并不稳定，仅石化8对、制造业5对、农业1对相对稳定（如建筑→交通运输滞后4期胜率68.8%、家电→电子滞后1期累计超额389.5%/胜率64.1%），因此报告结论指出投入产出表不适合构建短期行业轮动策略，更适合服务中长期结构配置。
---

# 基于投入产出表的产业链分析——华泰行业轮动系列报告之十一

## 1. 元数据与原件溯源

- **报告标题**：基于投入产出表的产业链分析——华泰行业轮动系列报告之十一
- **系列归属**：华泰行业轮动系列报告（第 11 篇）
- **作者**：林晓明（S0570516010001）、李聪（S0570519080001）、刘志成（S0570518080005）、王佳星
- **机构**：华泰证券研究所（金工研究/深度研究）
- **报告日期**：`2019-12-23`（外部报告编号：`4117330`，对应归档记录 `rpt_4117330`）
- **原始 PDF**：`track_b/huatai-finengi-report/【华泰金工】行业轮动系列之11：基于投入产出表的产业链分析.pdf`（共 38 页）
- **来源仓库**：`https://github.com/industry-report/huatai-finengi-report`
- **核验方式**：全文 `pdftotext -layout` 提取 + 第 14 页上游度系数公式与示例图（图表 11）`page_image` 视觉核验；核对图表 1–40（含四期国家投入产出表映射附录）。
- **核心参考文献**：Dietzenbacher, Luna & Bosma (2005)；Antràs, Chor, Fally & Hillberry (2012, *AER*)；陈锡康、杨翠红《投入产出技术》（2011）。

## 2. 完整配置/轮动策略架构与精确数学公式

### 2.1 投入产出表核心矩阵与均衡方程（p.5–14）

对国家统计局逢 2、7 年份发布的全国投入产出表（2002 年 122 部门、2007 年 135 部门、2012 年 139 部门、2017 年 149 部门），按附录图表 37–40 合并为 **27 个中信一级行业**（排除无对应部门的“国防军工”和无明确逻辑的“综合”）。水平/垂直均衡满足 $\sum_j x_{ij} + f_i = X_i$ 与 $\sum_i x_{ij} + v_j = X_j$。

1. **直接分配系数 $H$ 与 Ghosh 逆矩阵（完全感应系数）$\tilde G$**：
   $$h_{ij} = \frac{x_{ij}}{X_i}, \qquad \tilde{\mathbf{G}} = (\mathbf{I} - \mathbf{H})^{-1}$$
2. **直接消耗系数 $A$ 与 Leontief 逆矩阵（完全需要系数）$\tilde B$**：
   $$a_{ij} = \frac{x_{ij}}{X_j}, \qquad \tilde{\mathbf{B}} = (\mathbf{I} - \mathbf{A})^{-1}$$
3. **感应度系数 $S_i$ 与影响力系数 $R_j$（含产值/增加值加权版 $IS_i, IR_j$）**：
   $$S_i = \frac{\sum_{j=1}^n \tilde g_{ij}}{\frac{1}{n}\sum_i\sum_j \tilde g_{ij}},\quad IS_i = \frac{S_i \beta_i}{\sum_i S_i \beta_i}; \qquad R_j = \frac{\sum_{i=1}^n \tilde b_{ij}}{\frac{1}{n}\sum_i\sum_j \tilde b_{ij}},\quad IR_j = \frac{R_j \alpha_j}{\sum_j R_j \alpha_j}$$
   其中 $\beta_i$ 为行业最初投入占比，$\alpha_j$ 为最终产品产值占比。
4. **平均传导轮次 APL（Dietzenbacher et al., 2005）**：设 $\mathbf{P} = \tilde{\mathbf{G}}(\tilde{\mathbf{G}} - \mathbf{I})$、$\mathbf{L} = \tilde{\mathbf{B}}(\tilde{\mathbf{B}} - \mathbf{I})$，前向/后向 APL 为：
   $$V_{ij} = \begin{cases} p_{ij}/\tilde g_{ij}, & i\ne j \\ p_{ii}/(\tilde g_{ii}-1), & i=j \end{cases}, \qquad U_{ij} = \begin{cases} l_{ij}/\tilde b_{ij}, & i\ne j \\ l_{jj}/(\tilde b_{jj}-1), & i=j \end{cases}$$
   （注：原文 p.12 对角线下标印为 $p_{ij}/(\tilde g_{jj}-1)$，实为 $p_{ii}/(\tilde g_{ii}-1)$。）
5. **生产诱发度 $\gamma_{ik}$**（第 $k\in\{\text{消费, 资本形成, 净出口}\}$ 类最终需求结构增加 1 单位诱发 $i$ 部门产出增量）：
   $$\gamma_{ik} = \frac{\sum_{j=1}^n \tilde b_{ij} f_{jk}}{\sum_{j=1}^n f_{jk}}$$
6. **上游度系数 $D_i$（Antràs et al., 2012，第 14 页已视觉核验！）**：
   $$D_i = 1 + \sum_j \Delta_{ij} D_j \implies \mathbf{D} = [\mathbf{I} - \boldsymbol{\Delta}]^{-1}\mathbf{1}$$
   **原文勘误提示**：p.14 正文公式误将矩阵元素印作 $\Delta = \frac{\varphi_{ij}X_j}{X_i}$，但同页 **图表 11 算例** 明确执行的是「扣除净出口与存货后的新总产出 $\tilde X_i = X_i - NX_i - Inv_i$ 计算直接消耗系数 $a_{ij}$」，再与 $X_j / X_i$ 逐元素点乘得到 $\Delta_{ij} = \frac{a_{ij} X_j}{X_i}$（算例结果：农业 `2.23`、工业 `2.42`、其他 `1.91`）。

### 2.2 上中下游划分与关联度剪枝三条产业链（p.15–21）

- **上/中/下游定性定量划分（2017 年 IO 表）**：
  - **上游（4 个）**：有色金属、煤炭、石油石化、农林牧渔（高感应度、低影响力、高上游度）。
  - **中游（9 个）**：钢铁、基础化工、电子元器件、电力设备、机械、建材、电力及公用事业、轻工制造、交通运输（双高）。
  - **下游（11 个）**：计算机、通信、传媒、家电、汽车、医药、建筑、食品饮料、餐饮旅游、纺织服装、商贸零售（低感应度、高影响力、低上游度）。
  - **非链条（5 个）**：银行、非银行金融、房地产（双低）、国防军工（无对应部门）、综合。
  *注：摘要称下游 11 个，p.17 正文与清单相符（4+9+11=24，加金融地产军工综合共 29 个中信老口径一级行业）。*
- **产业关联度矩阵剪枝**：
  $$\mathbf{F} = \frac{1}{2}(\tilde{\mathbf{B}} - \mathbf{I} + \tilde{\mathbf{G}} - \mathbf{I})$$
  仅保留 $F_{ij} > 0.1$ 的边置入 APL 矩阵（其余置 0）；按 **`F>0.3` 且 `1≤APL≤3`** 识别强联系，得到三条主干产业链：
  1. **石化产业链**：石油石化 → 基础化工 / 电力公用 / 交运 → 轻工 / 建材 / 家电 / 建筑 / 医药。
  2. **制造业产业链**：煤炭/有色 → 钢铁 / 基础化工 / 机械 / 电力设备 / 电子元器件（机械-电新-电子形成闭环）→ 汽车 / 建筑 / 家电 / 计算机 / 通信。
  3. **农林牧渔产业链**：农林牧渔 → 轻工制造 → 食品饮料 / 纺织服装 / 医药 / 餐饮旅游。

### 2.3 股价传导检验与领先滞后择时规则（p.29–32）

- **检验数据**：行业相对 27 行业等权基准的**月度超额收益率**，分三个起点窗口：`2005-01`、`2010-01`、`2014-01` 至 `2019-11-30`。
- **两步检验**：① 经平稳性检验后，AIC 定阶做 **Granger 因果 F 检验（5% 显著性水平）**；② 对因果成立配对做滞后 $L \in \{1,\dots,12\}$ 期领先滞后回归，取 $p$ 值最小滞后阶 $L^*$。
- **择时交易规则**：若回归系数 $\hat\beta > 0$，当 $t$ 期先导行业有正（负）超额收益时，在 $t+L^*$ 期**做多（做空）**跟随行业；若 $\hat\beta < 0$ 则反向开仓。*注：报告未披露交易成本、资金费率及年化夏普/回撤，仅报告累计超额、信号次数与胜率。*

## 3. 实证指标与图表核验

### 3.1 2002—2017 结构变迁核心数据（图表 13、24–31）

- **2017 年上游度前五**：石油石化 `5.27`、有色金属 `5.25`、电子元器件 `4.74`、基础化工 `4.44`、煤炭 `4.42`（最低：建筑 `1.07`、家电 `1.68`、计算机 `1.97`）。
- **影响力系数跃迁**：电子元器件从 2002 年第 6（`1.11`）升至 **2017 年第 1（`1.34`）**；建筑业**产业影响力系数**常年稳居第 1（2017 年 `0.254`），机械第 2（`0.083`），食品饮料升至第 3（`0.069`）。
- **三大最终需求生产诱发度（2017 年）**：
  - **消费端**：食品饮料 **`0.25`**（由 2002 第 3 跃升第 1）、公用事业 `0.23`、农林牧渔 `0.21`（2018 年消费对 GDP 贡献率 `76.2%` [图表 29] / 正文写 `72.6%`，原文数字微差）。
  - **资本形成端**：建筑 **`0.62`**、机械 `0.29`、基础化工 `0.21`、钢铁 `0.16`（2018 年贡献率 `32.4%`）。
  - **净出口端**：纺织服装 **`1.92`**、商贸零售 `1.12`、通信 `1.08`（进口依赖负值：石油石化 `-1.59`、有色 `-0.75`、电子 `-0.58`）。

### 3.2 稳定“先导→跟随”配对择时表现（2005—2019，全三区间稳定共 14 对，图表 36）

| 产业链 | 先导行业 → 跟随行业 | 最优滞后 $L^*$（月） | 回归系数 | $R^2$ | 累计超额 | 信号次数 | 胜率 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 石化 | **建筑 → 交通运输** | `4` | `+0.20` | `7.0%` | `156.7%` | `176` | **`68.8%`** |
| 石化 | **基础化工 → 交通运输** | `4` | `-0.20` | `3.1%` | `85.1%` | `176` | **`66.7%`** |
| 石化 | 建筑 → 石油石化 | `6` | `+0.21` | `4.9%` | `27.8%` | `174` | `63.8%` |
| 石化 | 家电 → 石油石化 | `7` | `+0.17` | `2.4%` | `61.1%` | `173` | `63.6%` |
| 石化 | 电力及公用事业 → 轻工制造 | `5` | `+0.24` | `6.0%` | `284.0%` | `175` | `63.5%` |
| 石化 | 轻工制造 → 交通运输 | `1` | `+0.30` | `7.0%` | `116.7%` | `179` | `60.8%` |
| 石化 | 交通运输 → 电力及公用事业 | `2` | `+0.16` | `3.2%` | `39.6%` | `178` | `59.6%` |
| 石化 | 建筑 → 轻工制造 | `1` | `+0.13` | `3.7%` | `27.1%` | `179` | `58.2%` |
| 制造业 | **家电 → 电子元器件** | `1` | **`+0.24`** | `3.8%` | **`389.5%`** | `179` | **`64.1%`** |
| 制造业 | 基础化工 → 电力设备 | `6` | `+0.19` | `2.4%` | `83.1%` | `174` | `58.2%` |
| 制造业 | 基础化工 → 计算机 | `3` | `-0.39` | `4.0%` | `396.5%` | `177` | `55.3%` |
| 制造业 | 建筑 → 计算机 | `4` | `-0.26` | `4.2%` | `272.5%` | `176` | `53.8%` |
| 制造业 | 建筑 → 机械 | `5` | `+0.16` | `6.4%` | `42.0%` | `175` | `53.7%` |
| 农业 | 食品饮料 → 轻工制造 | `12` | `-0.12` | `3.5%` | `99.2%` | `168` | `55.3%` |

### 3.3 实证反例与过拟合警示（重要！）

1. **样本内选择偏差（严重）**：这 14 对是通过**同时在 2005、2010、2014 三个重叠子区间筛选 `p<0.05` 并取样本内最优滞后阶 $L^*$** 得到的，并非严格样本外验证；如基础化工→计算机（`-0.39`）、建筑→计算机（`-0.26`）等负系数配对缺乏直观产业链成本/需求逻辑，存在伪相关风险。
2. **报告自身否定短期轮动价值**：总体上绝大多数产业链上下游配对随时间不稳定（如全局 $R^2$ 第一的建材→石油石化 `9.6%` 在 2010/2014 后消失），且行业一级分类过粗、国家统计局 5 年发布一次滞后 2 年（2017 表 2019-09 发布）。**更适合作为中长期图谱先验或跨行业溢出的辅助图结构输入，而非独立短期择时策略。**

## 4. 跨资产与商品/股指/国债期货迁移评估

- **A 股低频/中频 (`Ashare_LFT`) — 可直接作产业链图谱矩阵 / GNN 边权重**：
  - Leontief/Ghosh 逆矩阵与剪枝后的产业关联度矩阵 $\mathbf{F}$、上游度 $D_i$ 可直接作为 **A 股行业动量溢出（Lead-Lag / Graph）** 或 **图神经网络（GNN）先验邻接矩阵** 的静态低频边权，且强烈建议进一步下钻到**上市公司主营收入供应链披露/中信二级/三级行业**以提升粒度。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **需适配（`adapt_needed`）**：无法直接用中信一级行业表交易期货，但可将**石化链（原油→PTA/聚烯烃/橡胶）**、**黑色/制造链（铁矿/焦煤/焦炭→螺纹/热卷）**、**农业链（豆粕/玉米→生猪）**的投入产出/APL 逻辑迁移为商品期货品种间利润与成本传导图谱，检验高频（日/周）现货价差或库存领先滞后关系（`cta_fundamental_inventory`）。
  - **500ms 五档快照近似替代 L3**：**不适用**。
  - **依赖逐笔委托无法直接复现**：**无**（依赖低频统计局官方投入产出表）。
- **高频做市 / 执行 (`hft_maker`) — 不适用**：频段相差 6 个数量级以上。
- **可直接落地的候选因子/信号表达式**：
  - `io_leontief_inv`: `B_tilde = inv(I - A)` where `A_{ij} = x_{ij} / X_j`
  - `io_ghosh_inv`: `G_tilde = inv(I - H)` where `H_{ij} = x_{ij} / X_i`
  - `io_link_pruned`: `F = 0.5 * (B_tilde - I + G_tilde - I)` (prune if `F_{ij} <= 0.1`)
  - `io_upstreamness`: `D = inv(I - Delta) @ ones` where `Delta_{ij} = a_tilde_{ij} * X_j / X_i` (net exports & inventories excluded in denominator)
  - `io_leadlag_sig`: `sign(beta_hat) * sign(excess_ret_leader[t - L_star])`

## 5. 衍生策略/信号/模块卡片清单

对应 staging JSONL（`raw_sources/github/staging/wave_g9_b.jsonl`）共收录 **4** 张结构化卡片：

1. `KB_pdf_htsc_ind11_io_supply_chain_01_IO_SENS_INFL_POS`：投入产出感应度与影响力（含产值加权）上下游定位因子（`network_graph_alt` / `supply_chain_industry_graph`）
2. `KB_pdf_htsc_ind11_io_supply_chain_02_IO_APL_PRUNED_GRAPH`：平均传导轮次 APL 与产业关联度矩阵 $\mathbf{F}$ 剪枝产业链图谱（`network_graph_alt` / `supply_chain_industry_graph`）
3. `KB_pdf_htsc_ind11_io_supply_chain_03_IO_UPSTREAM_INDUCE`：行业上游度系数 $D_i$ 与最终需求生产诱发度 $\gamma_{ik}$（`network_graph_alt` / `supply_chain_industry_graph`）
4. `KB_pdf_htsc_ind11_io_supply_chain_04_IO_GRANGER_LEADLAG`：产业链行业月度超额收益格兰杰因果领先滞后择时信号（`momentum_trend` / `lead_lag_spillover`）
