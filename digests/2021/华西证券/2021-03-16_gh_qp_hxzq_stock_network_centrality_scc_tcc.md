---
schema_version: '2.0'
doc_id: gh_qp_hxzq_stock_network_centrality
title: 股票网络与网络中心度因子研究
source_type: broker_pdf
institution: 华西证券
institution_type: sellside_broker
source_channel: github_quantsplaybook
series: 金融工程专题报告
authors:
- 曹春晓
- 杨国平
report_date: '2021-03-16'
year: '2021'
publish_date: '2021-03-16'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- convertible_bond
- futures_commodity
- futures_index
- futures_treasury
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: adapt_needed
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: direct
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- graph_network_spillover
- cs_multifactor
- index_enhancement
economic_l1:
- network_graph_alt
- volatility_higher_moments
economic_l2:
- similarity_pattern
- realized_vol_idiosyncratic
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- graph_network
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2021/华西证券/2021-03-16_gh_qp_hxzq_stock_network_centrality_scc_tcc.md
abstract: 华西证券基于日度收益率 Pearson 相关系数矩阵与相对市场偏离构建复杂股票网络，提出空间网络中心度因子（SCC = 1/[2(1-ρ̄)]）、时间网络中心度因子（TCC = 1/E[z²]）及 1:1 合成因子 CC。全 A 样本下，SCC、TCC、CC 的 IC 均值分别为 8.30%、9.05%、9.21%（年化 IC_IR 3.97、3.55、4.19），多空年化收益 26.80%、22.10%、24.86%（SCC 信息比 4.64、回撤仅 -1.79%）。剥离行业、市值、反转、波动率与流动性后，SCC 仍保持 IC 4.02%、IC_IR 2.27、多空 IR 2.76，而 TCC 衰减至 IC 1.22%、IR 1.42。QuantsPlaybook 在 2017–2025 Qlib 全 A 回测（topk=50）中取得 SCC 年化 19.58%、夏普 0.82。同时核验修正了原文 OCR 公式笔误与复现代码中的 NaN 偏差与量纲未标准化问题。
---

# 股票网络与网络中心度因子研究

## 1. 元数据与来源说明

- **报告标题**：金融工程专题报告：股票网络与网络中心度因子研究
- **作者与执业编号**：曹春晓（S1120520070003）、杨国平（S1120520070002）
- **机构与类型**：华西证券（`sellside_broker`）
- **报告日期**：`2021-03-16`（注：研报内文署名日期为 `2021年3月14日`，仓库归档文件名为 `20210316`）
- **源代码仓与路径**：[QuantsPlaybook](https://github.com/hugo2046/QuantsPlaybook) → `B-因子构建类/股票网络与网络中心度因子研究/`
- **核验依据**：
  - 完整研报 Markdown：`docs/20210316-华西证券-金融工程专题报告：股票网络与网络中心度因子研究.md`（表 1–6 完整）
  - 核心代码：`src/factor_algo.py`、`src/generator.py`、`src/analyze.py`、`README.md`
  - 复现 Notebook：`股票网络中心度因子.ipynb`（28 cells，Qlib + DolphinDB 全 A `2017-01-01` 至 `2025-11-30`，未来收益口径 `Ref($close,-2)/Ref($close,-1)-1` 并过滤停牌与涨跌停）

## 2. 核心逻辑、精确公式与实现口径

### 2.1 股票相关网络与距离定义

在给定滚动窗口 $\Delta t$（默认 20 个交易日，约 1 个月）内，计算任意两只股票 $i, j$ 日收益率的 Pearson 相关系数 $\rho_{ij,t}(\Delta t)$，定义节点欧氏映射距离：

$$d_{ij,t}(\Delta t) = \sqrt{2\left(1 - \rho_{ij,t}(\Delta t)\right)}$$

报告还以平面最大过滤图（PMFG）可视化上证 50 与基金前 50 重仓股网络结构以揭示关键节点（实际因子计算直接采用全连接相关网络均值，无需 PMFG 稀疏化）。

> **OCR 笔误勘误**：原文 `.md` 公式中误将 $\mathrm{corr}(r_i, r_j)$ 印作 $\mathrm{cov}(r_j, r_j)$ / $\mathrm{cov}(r_i, r_j)$，且将指数平方印为上标重复 `${\bar{d}}_{i,t}^{2}{}^{2}$` 与 `${\bar{z}}_{i,t}^{2}{}^{2}$`；结合正文物理意义及 `src/factor_algo.py` 已核验简化实现，精确公式如下。

### 2.2 空间网络中心度（SCC）、时间网络中心度（TCC）与合成因子（CC）

1. **空间网络中心度（SCC，Spatial Centrality）**：

   $$\bar{\rho}_{i,t} = \frac{1}{N-1}\sum_{j=1,\,j\neq i}^{N} \rho_{ij,t}, \qquad \bar{d}_{i,t} = \sqrt{2(1 - \bar{\rho}_{i,t})}$$

   $$\mathrm{SCC}_{i,t} = \frac{1}{\bar{d}_{i,t}^{2}} = \frac{1}{2(1 - \bar{\rho}_{i,t})}$$

   - **经济含义**：SCC 越大，说明个股与其他股票平均相关性越强、位于网络中心（风险传导核心与共同因子暴露一致）；SCC 越小，个股越孤立边缘化（通常伴随特质异动/独立行情或妖股高波）。**多头方向为做多高 SCC（中心股票）、做空低 SCC（边缘股票）**。

2. **时间网络中心度（TCC，Temporal Centrality）**：

   设截面等权市场日收益为 $\bar{r}_{m,t} = \frac{1}{N}\sum_{i=1}^N r_{i,t}$，截面收益标准差为 $\sigma_{m,t} = \mathrm{std}_i(r_{i,t})$，标准化截面偏离度及其均方根为：

   $$z_{i,t} = \frac{r_{i,t} - \bar{r}_{m,t}}{\sigma_{m,t}}, \qquad \bar{z}_{i,t} = \sqrt{\frac{1}{\Delta t}\sum_{\tau=0}^{\Delta t - 1} z_{i,t-\tau}^{2}}$$

   $$\mathrm{TCC}_{i,t} = \frac{1}{\bar{z}_{i,t}^{2}} = \frac{1}{\mathbb{E}_{\Delta t}\!\left[z_{i}^{2}\right]}$$

   - **经济含义**：TCC 越大，说明个股收益相对截面均值偏离越小、时间维度位置越稳定（实质上与低相对波动率/低截面离散度高度相关）。

3. **综合网络中心度（CC，Composite Centrality）**：

   $$\mathrm{CC}_{i,t} = 0.5 \cdot \mathrm{SCC}_{i,t} + 0.5 \cdot \mathrm{TCC}_{i,t}$$

### 2.3 原研报核验实证绩效（PDF 表 1–6，窗口 $\Delta t=1$ 个月，10 分组）

#### （1）原始（行业市值中性化）分样本空间表现（表 4）

| 因子 | 样本域 | IC 均值 | 年化 IC_IR | 多空年化收益 | 多空年化波动 | 多空 IR | 最大回撤 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `SCC` | 沪深300 | 3.38% | 1.25 | 10.33% | 7.53% | 1.37 | -6.70% |
| `SCC` | 中证500 | 6.46% | 2.95 | 20.11% | 6.36% | 3.16 | -4.30% |
| `SCC` | 中证1000 | 8.23% | 3.87 | 29.20% | 6.43% | 4.54 | -3.15% |
| `SCC` | **全部A股** | **8.30%** | **3.97** | **26.80%** | **5.78%** | **4.64** | **-1.79%** |
| `TCC` | 沪深300 | 4.47% | 1.62 | 8.56% | 7.49% | 1.14 | -13.77% |
| `TCC` | 中证500 | 6.62% | 2.75 | 15.44% | 6.67% | 2.32 | -4.57% |
| `TCC` | 中证1000 | 9.10% | 3.51 | 21.04% | 9.04% | 2.33 | -15.57% |
| `TCC` | 全部A股 | 9.05% | 3.55 | 22.10% | 7.74% | 2.86 | -15.02% |
| `CC` | 沪深300 | 4.31% | 1.65 | 9.75% | 7.81% | 1.25 | -11.30% |
| `CC` | 中证500 | 7.04% | 3.21 | 18.15% | 6.38% | 2.84 | -4.13% |
| `CC` | 中证1000 | 9.25% | 4.24 | 26.99% | 8.13% | 3.32 | -11.37% |
| `CC` | 全部A股 | 9.21% | 4.19 | 24.86% | 6.87% | 3.62 | -7.95% |

- 全部 A 股中，`SCC` 第一组年化 `-6.00%`、第十组年化 `+19.64%`，严格单调（表 1）；因子加权组合年化 `8.88%`、IR `3.89`、回撤 `-0.86%`。

#### （2）正交剥离风格因子后表现（表 5–6，剔除行业、市值、反转、波动率、流动性）

| 因子 | 样本域 | IC 均值 | 年化 IC_IR | 多空年化收益 | 多空波动率 | 多空 IR | 最大回撤 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`SCC`** | 全部A股 | **4.02%** | **2.27** | **13.05%** | **4.73%** | **2.76** | **-3.51%** |
| `SCC` | 沪深300 / 中证500 / 中证1000 | 2.00% / 3.33% / 3.63% | 0.79 / 1.61 / 1.93 | 6.59% / 11.41% / 14.49% | 6.62% / 6.42% / 5.98% | 1.00 / 1.78 / 2.42 | -7.56% / -9.67% / -3.74% |
| `TCC` | 全部A股 | 1.22% | 0.87 | 5.81% | 4.08% | 1.42 | -5.58% |
| `CC` | 全部A股 | 3.07% | 1.88 | 10.36% | 4.60% | 2.25 | -5.34% |

- **关键结论**：`TCC` 与波动率/流动性高度共线，剥离风格后 Alpha 大幅萎缩；而 **`SCC` 具备独立于传统反转、低波与流动性的增量选股能力**，且在 2018–2020 反转/低波因子回撤期间依然稳健。

### 2.4 QuantsPlaybook 复现回测与代码 Bug 审计

- **Qlib 复现回测（Notebook Cell 25–27，全 A `topk=50`，`2017-01-01–2025-11-30`）**：`SCC` 策略年化收益率 **19.58%**、累计收益率 **183.19%**、年化波动率 **26.14%**、夏普比率 **0.82**、最大回撤 **-45.91%**（注：未做行业/市值约束的纯多头集中选股）。
- **代码审计发现以下 3 个关键实现缺陷**：
  1. **`calculate_scc` 的 NaN 分母偏差（`src/factor_algo.py`）**：`np.corrcoef` 遇到窗口内任意单日停牌/缺失股票时，整行整列相关系数全为 `NaN`；随后 `np.nansum(corr_matrix, axis=1) - np.diag(corr_matrix)` 将 `NaN` 视作 `0`，却仍除以固定 `N - 1`（而非有效非空配对数），系统性低估平均相关系数 $\bar{\rho}_i$，且对自身停牌股票返回 `NaN`。建议改用 pairwise 有效样本计数或先过滤窗口完整标的。
  2. **`calculate_tcc` 的 NaN 混用与零除风险（`src/factor_algo.py`）**：先对 `arr_clean = np.nan_to_num(arr)` 填零计算市场均值 $\bar{r}_m$ 与标准差 $\sigma_m$（系统性压低截面离散度），随后又用未清洗的 `arr` 计算 `Z = (arr - r_m_bar) / sigma_m`；且未防护 `sigma_m == 0` 情形。
  3. **`CC` 未做截面标准化（`股票网络中心度因子.ipynb` Cell 18）**：`cc_df = (scc_df + tcc_df) * 0.5` 直接对原始值求平均；而 `SCC` 通常落在 `[0.4, 1.0]`，`TCC = 1 / E[z²]` 对极低波股票可飙升至数倍甚至数十倍，导致 `CC` 实际权重严重偏向 `TCC`。正确做法应先截面 Z-score / 秩标准化再 1:1 合成。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)
- **适用评级**：`native`（原生适用）。`SCC` 计算复杂度为 $O(W \cdot N^2)$（全市场 5000 股日度更新秒级可完成，可进一步用 $\bar{\rho}_i = \frac{1}{N-1}\big(\tilde{r}_i^\top \sum_j \tilde{r}_j / (W-1) - 1\big)$ 线性化至 **$O(W \cdot N)$** 无需构造 $N \times N$ 矩阵！）。推荐将**正交后 `SCC`**（剔除波动率/流动性/反转/市值/行业）纳入中证 500/1000 指增；`TCC` 单独增益有限，仅宜作为辅助低波表征。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)
- **可直接用于分钟/日频 CTA**：`SCC` 可零改造成本迁移至 **商品期货全品种池（40–60 品种）** 与 **可转债 / ETF 池**，度量某品种与商品篮子（或所属板块）的协同中心度；实盘中尤其值得检验**“低 SCC 孤立品种”**是否因基本面独特驱动呈现动量趋势而非反转（商品与 A 股妖股机制不同，需 OOS 验证符号方向 `+1` vs `-1`！）。此外，**全市场平均 SCC**（即平均成对相关系数 $\bar{\rho}_{\text{mkt},t}$）是经典的**系统性风险/拥挤度择时指标**：平均相关性飙升往往对应宏观恐慌抛售或去杠杆尾声。
- **需适配品种 (`adapt_needed`)**：`futures_index`（仅 IH/IF/IC/IM 4 品种）和 `futures_treasury`（TS/TF/T/TL 4 品种）节点太少，无法单独构建横截面中心度；可改为计算**股指/国债期货相对于成分股/一篮子商品或全球股债汇资产池的 SCC**，或基于日内分钟收益构建**跨品种网络中心度**用于日内状态识别。
- **可用 500ms 五档快照近似替代 L3**：不需要 L3 数据；在高频商品跨品种套利中，可用 500ms 快照计算的 5s/30s 收益率动态更新板块内相关矩阵与 `SCC`，识别当前周期的“板块锚品种”（最高 SCC 节点）用于引领信号提取。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市/执行 (`hft_maker`)
- **状态变量映射**：利用线性化 $O(N)$ 公式在日内滚动窗口实时追踪单标的相对板块篮子的 `SCC`（协同度）与 `TCC`（截面稳定度）。低 `SCC` 标的意味着对板块/ETF 对冲篮子跟踪误差高、特质跳变风险大。
- **延迟/撤单/库存控制**：在组合做市与统计套利执行中，高 `SCC` 标的可用股指/行业 ETF 实时有效对冲库存风险，允许更紧凑价差与更高库存上限；低 `SCC` 标的的跨品种对冲基差风险剧增，应主动降低对冲系数、放大报价保护价差或缩短挂单 TTL。

### 3.4 可直接落地的候选因子/信号表达式清单
1. `SCC = 1 / (2 * (1 - mean_peer_corr(ret_1d, 20)))`（方向 `+1`，等价线性化：`z_r = ts_zscore(ret_1d, 20); p_bar = (z_r * cs_sum(z_r) - 1) / (N - 1)`，极速 $O(WN)$）
2. `TCC = 1 / ts_mean(((ret_1d - cs_mean(ret_1d)) / cs_std(ret_1d))^2, 20)`（方向 `+1`，相对市场偏离稳定度）
3. `CC_zscore = 0.5 * cs_zscore(SCC) + 0.5 * cs_zscore(TCC)`（方向 `+1`，修复原复现代码量纲失衡 Bug）
4. `SCC_orth = cs_resid(SCC, [industry, log_mktcap, rev_20, vol_20, turn_20])`（方向 `+1`，剥离风格后核心增量 Alpha，IC_IR `2.27`）
