---
schema_version: '2.0'
doc_id: paper_goncu_2021_cn_comm_covid
title: Effects of Covid-19 Pandemic on Chinese Commodity Futures Markets
source_type: academic_paper
institution: XJTLU
institution_type: academic
source_channel: CTA-Quant-Papers
series: Overseas/Academic Futures Research
authors:
- Ahmet Goncu
report_date: '2021-06-17'
year: '2021'
publish_date: '2021-06-17'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- futures_commodity
applicable_assets:
- futures_commodity
- multi_asset
- etf_lof
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: native
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: not_applicable
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- cta_trend_momentum
- cta_term_structure_carry
- allweather_risk_parity
economic_l1:
- volatility_higher_moments
- reversal_mean_reversion
- macro_cross_asset
economic_l2:
- skewness_kurtosis_jump
- realized_vol_idiosyncratic
- gap_reversion
- commodity_equity_linkage
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- statistical_econometric
- event_study
kb_status: tier1_verified
external_report_ids: []
source_url: local://raw_sources/github/track_a/CTA-Quant-Papers/12_Covid19_Chinese_Commodity_Futures_Goncu2021.pdf
digest_rel_path: digests/2021/XJTLU/2021-06-17_goncu_cn_commodity_futures_covid.md
abstract: 基于 2016-01-04 至 2020-12-31 共 1,218 个交易日的 32 个中国活跃商品期货主力连续合约日度价格，对比新冠疫情前后（2016–2019 与 2020 年）各品种前四阶样本矩（均值、标准差、偏度、峰度）及两两 Engle-Granger 协整关系变化。实证发现：疫情后大豆、玉米、玉米淀粉和铁矿石日均对数收益显著上行，白银、沥青和鸡蛋波动率增幅最大；32×32 配对矩阵中有 176 处协整关系消失、仅 82 处新增，黄金、沥青、PTA、白糖与甲醇不再与任何其他商品协整，对商品统计套利配对交易与通胀对冲配置具有重要警示意义。
---

# Effects of Covid-19 Pandemic on Chinese Commodity Futures Markets

## 1. 元数据与来源说明

| 字段 | 核实值 |
|---|---|
| 原文标题 | Effects of Covid-19 Pandemic on Chinese Commodity Futures Markets |
| 作者 | Ahmet Goncu（`Ahmet.Goncu@xjtlu.edu.cn`） |
| 机构 | Xi'an Jiaotong-Liverpool University（西交利物浦大学），International Business School Suzhou，Department of Finance |
| 报告日期 | `2021-06-17`（PDF 首页未印制发表日期，此日期取自 `pdfinfo` 的 CreationDate/ModDate；样本截止 2020-12-31） |
| 文档来源 | `raw_sources/github/track_a/CTA-Quant-Papers/12_Covid19_Chinese_Commodity_Futures_Goncu2021.pdf`（11 页，Microsoft Word 导出） |
| 外部链接/DOI | 未报告（工作论文/期刊投稿预印本格式，正文无 arXiv/DOI 标识） |
| 校验方式 | 全文 `pdftotext` 提取 + 首页、表 1（p.4–5）、图 1（p.3）、图 2（p.7）及图 3 协整矩阵（p.9）逐页视觉核验 |

## 2. 核心逻辑、精确公式与实现口径

### 2.1 数据集与样本切分

- **标的范围**：32 个中国商品期货高流动性品种（按交易量和历史长度筛选），覆盖农产品（大豆、豆粕、豆油、玉米、玉米淀粉、菜粕、菜油、棕榈油、鸡蛋、白糖、棉花）、工业/黑色/能源化工（铁矿石、焦炭、焦煤、动力煤、螺纹钢、热卷、玻璃、沥青、PTA、甲醇、聚乙烯、聚丙烯、PVC、橡胶）、有色与贵金属（铜、铝、锌、镍、锡、黄金、白银）。
- **合约口径**：每个交易日取交易最活跃合约（most active contract）日价格，未报告具体换月跳空复权方式（复现时建议显式使用后复权主力连续合约以消除展期跳空）。
- **时间区间**：2016-01-04 至 2020-12-31，共 1,218 个交易日。由图 1 上下两幅子图（`Jan16–Jan20` 与 `Jan20–Jan21`）核实样本切分为：
  - **疫情前（Before Covid-19）**：2016-01-04 至 2019-12-31；
  - **疫情后（After Covid-19）**：2020-01-01 至 2020-12-31。

### 2.2 核心统计量与协整检验公式

1. **日度对数收益与四阶矩跨期差分**：
   原文采用日度对数收益率（Section 3 提及 "average daily log-returns"）计算疫情前后各品种均值 $\hat{\mu}_i$、标准差 $\hat{\sigma}_i$、偏度 $\hat{S}_i$、峰度 $\hat{K}_i$ 的差分：
   $$\Delta M_i = M_i^{\text{after}} - M_i^{\text{before}}, \quad M \in \{\mu, \sigma, S, K\}$$
   并以跨 32 个品种差分的横截面标准差 $\text{SD}(\Delta M)$ 构造 90% 置信带，识别相对其他品种发生显著结构突变的标的（对应图 2 红色水平线）。

2. **两两 Engle-Granger 协整检验（Equation 1，p.7）**：
   对任意商品对 $(A, B)$ 的主力合约价格序列 $P_t^A, P_t^B$，拟合对数价格线性回归并检验残差 $e_t$ 平稳性：
   $$\log(P_t^B) = a + b \log(P_t^A) + e_t$$
   原假设 $H_0$ 为序列间不存在协整关系。在 90% 与 95% 置信水平下分别编码为：
   - `0`：无法拒绝 $H_0$（无协整）；
   - `1`：在 10% 显著性水平（90% 置信度）拒绝 $H_0$；
   - `2`：在 5% 显著性水平（95% 置信度）拒绝 $H_0$。
   *注：原文文本称 $e_t$ 为 "i.i.d. Gaussian noise"，标准 Engle-Granger 检验仅要求 $e_t \sim I(0)$ 平稳（如 ADF 检验），并未限定正态独立同分布；原文未披露 ADF 滞后阶数选择准则及趋势项设定。*

### 2.3 核验后的核心实证结果（表 1 与图 1–3）

以下精选自表 1（p.4–5，已对照页面图像修正 `pdftotext` 对 `polythene`/`sugar`/`pta` 负号的换行错位）：

| 品种 | Mean (Before) | Mean (After) | Stdev (Before) | Stdev (After) | Skew (Before) | Skew (After) | Kurt (Before) | Kurt (After) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| soybean（大豆） | 0.0001 | 0.0017 | 0.0109 | 0.0151 | 1.50 | -0.56 | 16.45 | 6.13 |
| corn（玉米） | 0.0000 | 0.0015 | 0.0149 | 0.0085 | -2.61 | 0.88 | 71.61 | 6.55 |
| corn starch（玉米淀粉） | 0.0001 | 0.0012 | 0.0103 | 0.0096 | 0.38 | 1.11 | 15.22 | 8.16 |
| iron ore（铁矿石） | 0.0007 | 0.0017 | 0.0252 | 0.0244 | -0.96 | -0.92 | 9.21 | 8.50 |
| silver（白银） | 0.0003 | 0.0011 | 0.0113 | 0.0267 | -0.27 | -0.30 | 9.02 | 4.61 |
| gold（黄金） | 0.0004 | 0.0005 | 0.0073 | 0.0118 | 0.40 | -0.34 | 8.07 | 6.47 |
| p. asphalt（石油沥青） | 0.0006 | -0.0010 | 0.0190 | 0.0270 | 0.59 | 0.42 | 11.39 | 8.45 |
| pta（PTA） | 0.0001 | -0.0011 | 0.0130 | 0.0162 | -0.08 | -0.12 | 6.25 | 6.59 |
| sugar（白糖） | 0.0000 | -0.0003 | 0.0087 | 0.0100 | 0.53 | 0.03 | 7.92 | 4.12 |
| polythene（聚乙烯） | -0.0001 | 0.0002 | 0.0122 | 0.0150 | -0.41 | -0.11 | 8.46 | 5.73 |
| egg（鸡蛋） | 0.0001 | 0.0007 | 0.0203 | 0.0348 | 4.36 | 2.46 | 76.24 | 26.07 |
| coke（焦炭） | 0.0011 | 0.0017 | 0.0241 | 0.0170 | -0.94 | -0.00 | 9.48 | 5.20 |
| coal（焦煤） | 0.0008 | 0.0013 | 0.0230 | 0.0209 | -0.83 | -1.65 | 9.37 | 22.89 |
| h. rolled coil（热卷） | 0.0006 | 0.0010 | 0.0188 | 0.0125 | -0.41 | -1.41 | 5.62 | 10.65 |
| screw steel（螺纹钢） | 0.0007 | 0.0009 | 0.0197 | 0.0118 | -0.36 | -1.15 | 5.58 | 11.21 |

*(其余 17 个品种数值亦载于原文表 1 p.4–5；全文未报告交易策略的夏普比率、IC/IR 或回测净值，仅在图 1 文本定性指出疫情后等权农产品指数夏普比率最高。)*

- **图 2 四阶矩突变结论（p.6–7）**：
  - 均值上移显著突出：大豆、玉米、玉米淀粉、铁矿石；明显承压下行：沥青、PTA（以及餐饮消费受阻的白糖）。
  - 波动率骤升：白银、石油沥青、鸡蛋；波动率显著下降：玉米、热卷、焦炭、螺纹钢。
  - 偏度显著抬升：玉米（-2.61 → +0.88，供给冲击主导）；峰度大幅回落：玉米（71.61 → 6.55）、鸡蛋（76.24 → 26.07），而焦煤峰度明显攀升（9.37 → 22.89）。
- **图 3 协整矩阵断裂统计（p.8–9）**：
  - 全部有向配对（$B$ 纵向对 $A$ 横向）中，共出现 **176 个黄色格子**（疫情前显著协整 → 疫情后协整消失）与 **82 个绿色格子**（疫情前不协整 → 疫情后新出现协整），净减少 94 个协整检验显著格。
  - 黄金、石油沥青、PTA、白糖、甲醇在疫情后与其余所有 31 个品种均不再显著协整（全部失效），分散化价值上升。
  - **局限性与口径提示**：① 原文未控制多重假设检验（$32 \times 31 = 992$ 次双边检验，5% 水平下随机假阳性期望约 50 对）；② 未区分单合约换月跳空与真实价格走势；③ 样本量仅 1 年（疫情后约 243 个交易日），对 Engle-Granger 检验势较低。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频（`Ashare_LFT`）
- **迁移评级**：`adapt_needed`（需改造）。论文直接给出的是中国商品期货市场的结构断裂证据，可通过两条路径服务 A 股低频/中频：
  1. **商品-股票映射（宏观风格/行业轮动）**：当玉米/大豆/铁矿石等品种日均收益与偏度发生超过 90% 横截面置信带的跃迁时，映射至农业、钢铁、贵金属板块景气度提示，并规避受油价坍塌冲击的化工/沥青链；
  2. **统计套利熔断器**：在 A 股同业龙头配对或 ETF 配对策略中，引入滚动双窗口 Engle-Granger 协整显著性跃迁监控，防止宏观体制切换（Regime Shift）后盲目做回归交易。

### 3.2 商品期货 / 股指期货 / 国债期货（`Futures`）
- **可直接用于分钟/日频 CTA**：**是（Native）**。本研究本身基于国内三大商品期货交易所 32 个活跃品种日频数据：
  - 日频配对/跨品种套利策略必须上线“协整状态断路器”与多重检验校正（如 Benjamini-Hochberg FDR），在净协整格数量骤降阶段主动降仓或转向趋势策略；
  - 结合四阶矩突变信号（尤其是偏度由负转正 + 峰度骤降的玉米/大豆类供给驱动型品种），识别适合中周期趋势跟踪（CTA Trend）而非均值回归的品种；
  - 黄金、PTA、白糖、甲醇等低协整度品种可纳入组合尾部风险分散篮子。
- **可用 500ms 五档快照近似替代 L3**：不适用（本模型仅需日频收盘/结算价，无需盘口快照）。
- **依赖逐笔委托无法直接复现**：无。
- **股指期货 / 国债期货**：协整断裂与四阶矩突变检测框架可直接平移（`direct`），用于 IF/IH/IC/IM 跨品种对冲及 TS/TF/T/TL 蝶式/曲线套利的体制切换监测。

### 3.3 高频做市/执行（`hft_maker`）
- **迁移评级**：`not_applicable`（低频体制监控，不直接用于微秒级报价）。但可作为日度盘前风控参数输入：对波动率与峰度突变（如鸡蛋、白银、焦煤）的品种动态上调 Inventory Risk Aversion $\gamma$ 与最小报价价差下限；对协整失效的跨品种对冲腿解除跨腿库存抵消假设。

### 3.4 可直接落地的候选因子/信号表达式清单

1. **双品种对数价格协整断裂信号**（`KB_paper_goncu_2021_cn_comm_covid_01_LOG_PRICE_COINT_BREAK`）：
   滚动估计 $\log P_t^B = a + b \log P_t^A + e_t$，输出近窗口与基线窗口 ADF p 值差 / 协整状态编码（`0/1/2`）变化，作为配对策略风控开关。
2. **品种四阶矩跨期突变 Z 分数**（`KB_paper_goncu_2021_cn_comm_covid_02_MOMENT_SHIFT_Z`）：
   $$\text{MomentShiftZ}_{i,t}^{(M)} = \frac{M_{i,\text{short}} - M_{i,\text{long}}}{\text{SD}_j(M_{j,\text{short}} - M_{j,\text{long}})}, \quad M \in \{\mu, \sigma, S, K\}$$
   当 $|\text{MomentShiftZ}| > 1.645$（90% 置信带）时触发品种策略体制重标定。
3. **低协整度分散化桶筛选指标**（`KB_paper_goncu_2021_cn_comm_covid_03_LOW_COINT_DIV_BUCKET`）：
   $$\text{CointDegree}_{i,t} = \sum_{j \neq i} \mathbb{I}\left(p^{\text{EG}}_{i,j,t} < 0.10\right)$$
   按升序选择低度数品种纳入宏观对冲/分散化篮子（与原文黄金、农产品等结论对齐）。
