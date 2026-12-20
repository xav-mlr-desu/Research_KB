---
schema_version: '2.0'
doc_id: paper_cn_ferrous_spillover_2022
title: 'Unique Futures in China: Studys on Volatility Spillover Effects of Ferrous Metal Futures'
source_type: academic_paper
institution: USST_China
institution_type: academic
source_channel: CTA-Quant-Papers
series: Academic Working Paper
authors:
- Tingting Cao
- Weiqing Sun
- Cuiping Sun
- Lin Hao
report_date: '2022-06-30'
year: '2022'
publish_date: '2022-06-30'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- futures_commodity
- equity
applicable_assets:
- futures_commodity
- equity
- etf_lof
migration_matrix:
  cn_equity: direct
  futures_commodity: native
  futures_index: adapt_needed
  futures_treasury: not_applicable
  etf_lof: direct
  convertible_bond: not_applicable
  options: adapt_needed
research_domain: portfolio_risk
strategy_tracks:
- graph_network_spillover
- industry_rotation
- cta_fundamental_inventory
economic_l1:
- network_graph_alt
economic_l2:
- supply_chain_industry_graph
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- statistical_econometric
- graph_network
- time_series_signal
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/jackywong1228/CTA-Quant-Papers
digest_rel_path: digests/2022/USST_China/2022-06-30_paper_cn_ferrous_spillover_2022_ferrous_spillover.md
abstract: 论文以中国独有的黑色金属期货（JJRI.WI）为核心，采用 DCC-GARCH(1,1)、BEKK-GARCH(1,1) 与 Diebold-Yilmaz (2012) 广义方差分解溢出指数，实证检验 2009–2021 年黑色期货与其他商品板块（贵金属、有色、能源、化工）及 A 股申万一级产业链行业（钢铁、家电、地产、建材、汽车、机械设备）之间的动态波动溢出效应。结果表明黑色与化工（均值相关 0.505）、有色（0.455）强联动；商品体系总体 DY 溢出 26.63%，股票-黑色体系达 52.49%，且 2020 年疫情期溢出方向发生剧烈切换。
---

# Unique Futures in China: Volatility Spillover Effects of Ferrous Metal Futures（中国黑色金属期货跨板块与股期波动溢出）

## 1. 元数据与来源说明

- **标题**：Unique Futures in China: Studys on Volatility Spillover Effects of Ferrous Metal Futures（原文标题拼写为 `Studys`）
- **作者**：Tingting Cao、Weiqing Sun（通讯）、Cuiping Sun、Lin Hao
- **原文首页打印机构**：Weifang University of Science and Technology（潍坊科技学院）、Weihai City Commercial Bank（威海市商业银行博士后工作站）、Shandong University（山东大学经济研究院博士后工作站）、The University of Suwon（韩国水原大学）。
  - *目录归档说明*：按批处理任务映射目录置于 `USST_China`（`academic`），特此如实注明与 PDF 首页实际署名的差异。
- **日期**：PDF 创建日期 **2022-06-30**（样本数据截至 2021-01-21，共 33 页；原件未印 DOI/期刊信息）。
- **来源链接**：<https://github.com/jackywong1228/CTA-Quant-Papers>
- **核验方式**：全文 `pdftotext` 提取 + 第 6、7、15 页 `page_image` 目视核对（捕获原文公式 11 下标与摘要-表格方向表述的若干内部瑕疵）。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 三套波动溢出计量模型（Section 2）

1. **DCC-GARCH(1,1) 动态条件相关模型（Eq. 1–8）**：
   $$\sigma_t^2 = \omega + \alpha \varepsilon_{t-1}^2 + \beta \sigma_{t-1}^2, \qquad q_{ij,t} = \bar{q}_{ij} + \theta(z_{i,t-1}z_{j,t-1}-\bar{q}_{ij}) + \eta(q_{ij,t-1}-\bar{q}_{ij})$$
   $$R_t = Q_t^{*-1} Q_t Q_t^{*-1}, \qquad H_t = D_t R_t D_t$$
   *局限*：仅度量无方向动态相关性，不能识别溢出方向。

2. **BEKK-GARCH(1,1) 有向波动溢出模型（Eq. 9）**：
   $$H_t = C_0 C_0^\top + A \varepsilon_{t-1}\varepsilon_{t-1}^\top A^\top + B H_{t-1} B^\top$$
   非对角元素 $a_{12}, b_{12}$ 检验市场 1 对市场 2 的 ARCH/GARCH 波动溢出；$a_{21}, b_{21}$ 检验市场 2 对市场 1 的反向溢出。

3. **Diebold-Yilmaz (2012) 广义 VAR 波动溢出指数（Eq. 10–17）**：
   - **Parkinson 高低价日方差估计（Eq. 10）**：
     $$\tilde{\sigma}_{it}^2 = 0.361\!\left[\ln(P_{it}^{\max}) - \ln(P_{it}^{\min})\right]^2, \qquad \hat{\sigma}_{it} = 100\sqrt{365\cdot \tilde{\sigma}_{it}^2}$$
   - **H 步广义预测误差方差分解（Eq. 11–12）**（注：原文 Eq. 11 印刷分母前为 $\sigma_{ii}^{-1}$，标准 DY 2012 经典文献为 $\sigma_{jj}^{-1}$；行归一化确保 $\sum_j \tilde{\theta}_{ij}^g(H)=1$）：
     $$\theta_{ij}^g(H) = \frac{\sigma_{ii}^{-1}\sum_{h=0}^{H-1}(e_i^\top A_h \Sigma e_j)^2}{\sum_{h=0}^{H-1}(e_i^\top A_h \Sigma A_h^\top e_i)}, \qquad \tilde{\theta}_{ij}^g(H) = \frac{\theta_{ij}^g(H)}{\sum_{j=1}^N \theta_{ij}^g(H)}$$
   - **总溢出、有向溢出、净溢出与净成对溢出（Eq. 13–17）**：
     $$S^g(H) = \frac{\sum_{i\neq j}\tilde{\theta}_{ij}^g(H)}{N}\times 100, \qquad S_i^g(H) = S_{\cdot i}^g(H) - S_{i\cdot}^g(H)$$
     $$S_{ij}^g(H) = \left(\frac{\tilde{\theta}_{ij}^g(H)}{\sum_k \tilde{\theta}_{ik}^g(H)} - \frac{\tilde{\theta}_{ji}^g(H)}{\sum_k \tilde{\theta}_{jk}^g(H)}\right)\times 100$$
   - **滚动窗口参数**：窗口 **104 个交易日**，预测步长 **$H = 10$ 日**。

### 2.2 数据与样本（Wind 数据库）

- **商品期货板块指数**（DCC/BEKK：2009-03-30 至 2021-01-21，**2,877 日**；DY 指数：2017-03-01 至 2021-01-21，**952 日**）：黑色金属 `JJRI.WI`、贵金属 `NMFI.WI`、有色 `NFFI.WI`、能源 `ENFI.WI`、化工 `CIFI.WI`。
- **A 股申万一级产业链指数**（同区间）：钢铁、家用电器、房地产、建筑材料、汽车、机械设备（对数收益率日序列）。

### 2.3 核心实证结果（严格对应表格）

**（1）DCC-GARCH(1,1) 平均动态相关系数 $E(\rho)$（Table 6 & Table 11，均在 1% 水平显著）**

| 与黑色金属期货 (`JJRI.WI`) 配对 | 平均动态相关 $E(\rho)$ | $Z$-stat | 模型全局参数 |
|---|---:|---:|---|
| 化工期货 `CIFI.WI` | **0.505** | 306.15 | 商品体系 $\theta=0.0168, \eta=0.9786$ |
| 有色期货 `NFFI.WI` | **0.455** | 226.49 | (LL = 45,725.5) |
| 能源期货 `ENFI.WI` | **0.331** | 157.95 | — |
| 贵金属期货 `NMFI.WI` | 0.156 | 70.57 | — |
| 钢铁股票指数 | **0.3494** | 173.08 | 股期体系 $\theta=0.0210, \eta=0.9708$ |
| 建筑材料股票指数 | 0.2649 | 117.63 | (LL = 64,891.71) |
| 机械设备股票指数 | 0.2429 | 104.05 | — |
| 汽车股票指数 | 0.2382 | 103.70 | — |
| 家用电器股票指数 | 0.2264 | 94.71 | — |
| 房地产股票指数 | 0.2159 | 89.39 | — |

**（2）BEKK-GARCH(1,1) 溢出方向（Table 7 & Table 12）**
- **商品体系（1=黑色, 2=贵金属, 3=有色, 4=能源, 5=化工）**：
  - 黑色 → 能源：**单向显著**（$A(1,4)=-0.0532^{***}, B(1,4)=0.0107^{***}$；反向 $A(4,1), B(4,1)$ 均不显著）；
  - 黑色 ↔ 化工：**双向溢出**（$A(1,5)=-0.0299^{**}, B(1,5)=0.0069^{***}, B(5,1)=0.0039^{**}$）；
  - 有色 → 黑色：**单向显著**（$A(3,1)=0.0263^{**}, B(3,1)=-0.0125^{***}$）；
  - 贵金属 → 黑色：仅 GARCH 项单向显著（$B(2,1)=0.0044^{***}$）。
- **股期体系（1=黑色期货, 2=钢铁, 3=家电, 4=地产, 5=建材, 6=汽车, 7=机械）**：
  - 黑色期货 ↔ 家电指数：黑色→家电显著（$A(1,3)=0.0279^{***}, B(1,3)=-0.0074^{***}$），反向仅 $B(3,1)=0.0044^{*}$；
  - 钢铁股指数 → 黑色期货：仅 ARCH 项弱显著（$A(2,1)=0.0241^{*}$）；地产/建材/汽车/机械与黑色期货的非对角 BEKK 项在 10% 水平均**不显著**。

> **原文内部矛盾严谨标注**：论文**摘要与结论**声称“能源与化工显著传导至黑色”“黑色对钢铁/地产/建材/机械/家电均有显著溢出”，但这与论文自身的 **Table 7（能源→黑色不显著，实为黑色→能源）和 Table 12（仅家电与钢铁 10% 边缘显著）** 存在明显表述偏差！摘要结论更偏向 DY 表格的总体关联解读，实盘建模应严格以表格统计检验为准。

**（3）DY(2012) 静态溢出矩阵（Table 8 商品 p.15；Table 13 股期 p.25）**
- **商品体系总溢出指数 = 26.63%**（133.13/500）：黑色期货 `TO Others = 25.10%`、`FROM Others = 30.51%`（净受溢出 -5.41%）；化工溢出最强（TO=39.18%）。滚动 104 日总溢出在 25%–50% 震荡，2020 年 3 月疫情期升破 50% 至 60% 水平。
  - *净成对动态变化（Fig. 9）*：2020 年 12 月黑色对能源净溢出达 **-30%**（大幅接收能源冲击）；2020 年 5 月黑色对有色净溢出达 **+18%**。
- **股期体系总溢出指数 = 52.49%**（367.44/700）：绝大部分溢出存在于 6 个股票行业内部，**黑色期货全样本 TO=2.90%、FROM=5.78%**，静态传导占比远低于商品间。但在 2020 年 2 月疫情初期，滚动总溢出飙升至 **72.76%**，黑色对股票 TO 溢出一度冲至 **69%**，随后在年末反转。

### 2.4 假设与未报告项

- **无收益预测与回测**：纯计量风险溢出研究，**未构造交易策略、未报告夏普/IC/收益率/交易成本**；仅提供日频数据，未检验分钟/高频信息传导（作者在结论中建议未来使用小时/分钟数据）。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)

- **可用性（`direct`）**：可直接将 **黑色期货 (`JJRI.WI` 或螺纹/铁矿主力) 的 Parkinson 波动率与 DY 滚动净溢出**作为上游大宗风险预警变量，监控钢铁、建材、家电、机械设备等中下游行业的**跨市场波动传染期**（2020 年初股期总溢出跃升至 72.76% 即为系统性共振信号）；同时 **6 个产业链申万行业指数的 DY 滚动溢出矩阵**可构建行业拥挤度/系统性风险指标。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)

- **可直接用于分钟/日频 CTA**：**原生适用（`native`）**！
  - 国内商品组合风控模块应将 **Parkinson 日内高低价波动率**（效率高于收盘价标准差）与 **104 日滚动 DY 溢出指数**作为**跨板块相关性突变预警器**（当总溢出升破历史高位如 50% 时，黑色/化工/有色分散化失效，需统一压缩总风险预算）；
  - 结合 **BEKK/DY 净溢出方向**可构造板块间风险平价再平衡过滤器，或在品种联动强化期避免逆向配对套利（例如黑色对能源在 2020 年底大幅负净溢出时，应下调跨板块对冲比率稳定性假设）。
- **可用 500ms 五档快照近似替代 L3**：不需要 L3；Parkinson 极差波动率可无缝下沉至 1 分钟 / 5 分钟 Bar（结合日夜盘分段）。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市/执行 (`hft_maker`)

- **跨品种风险传导锚**：黑色系内部及与化工（均值相关 0.505）、有色（0.455）强联动。高频做市商在螺纹/热卷/铁矿上观察到突然的 Parkinson 极差跳升与关联盘口波动时，应联动拓宽化工（如甲醇/PTA/PVC）与有色做市报价点差。

### 3.4 可直接落地的候选因子/信号表达式清单

1. **Parkinson 高低价年化波动率**：`parkinson_vol = 100 * sqrt(365 * 0.361 * (log(high / low))^2)`（Eq. 10，可直接作为单品种 DSL 特征）
2. **DY(2012) 滚动总溢出系统性风险指标**：`dy_total_spill = dy_fevd_offdiag_sum(parkinson_vol_matrix, window=104, horizon=10) / N * 100`（Eq. 13，高值预警分散化失效）
3. **黑色期货净波动溢出角色切换信号**：`dy_net_ferrous = dy_to_others(ferrous, w=104, H=10) - dy_from_others(ferrous, w=104, H=10)`（Eq. 16）
4. **DCC-GARCH(1,1) 动态股期/跨板块相关性**：`dcc_rho_ferrous_i = dcc_corr(ret_ferrous, ret_sector_i)`（Eq. 4–7，监测风险传染）
