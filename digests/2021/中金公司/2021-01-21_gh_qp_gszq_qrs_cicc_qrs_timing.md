---
schema_version: '2.0'
doc_id: gh_qp_gszq_qrs
title: 金融工程视角下的技术择时艺术：QRS 指标拆解、归一化与动态阈值（中金公司 2021）
source_type: broker_pdf
institution: 中金公司
institution_type: sellside_broker
source_channel: github_quantsplaybook
series: 量化择时系列（1）
authors:
- 刘均伟
- 王汉锋
report_date: '2021-01-21'
year: '2021'
publish_date: '2021-01-21'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
- futures_index
applicable_assets:
- equity
- etf_lof
- futures_index
- futures_commodity
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: native
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: unassessed
research_domain: timing_regime
strategy_tracks:
- technical_morphology
- cta_trend_momentum
- crowding_sentiment_timing
economic_l1:
- momentum_trend
- volatility_higher_moments
economic_l2:
- breakout_technical
- range_amplitude
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
- time_series_signal
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2021/中金公司/2021-01-21_gh_qp_gszq_qrs_cicc_qrs_timing.md
abstract: 中金公司量化择时系列（1）以 RSRS 的解析重构版 QRS 为范例，提出“逻辑构建→信号/惩罚项拆解→惩罚项量级归一化→动态参数与动态阈值检验”的完整技术择时研发范式。经核验 QuantsPlaybook 文件夹内参考 PDF 实际为中金公司（非国盛证券）。2007/8–2020/12 沪深 300 样本内报告年化 16.1%、夏普 0.96；Notebook 复现显示惩罚项量级归一化可有效消除幂次升高带来的过度过滤。
---

# 金融工程视角下的技术择时艺术：QRS 指标拆解、归一化与动态阈值（中金公司 2021）

## 1. 元数据与来源说明

- **报告标题**：《量化择时系列（1）：金融工程视角下的技术择时艺术》
- **作者与机构**：**中金公司**（CICC，研究部金融工程组）— 刘均伟（S0080520120002）、王汉锋（S0080513080002）
  > **机构勘误说明**：任务指派 ID 保留为 `gh_qp_gszq_qrs` 以兼容索引，但经核验目录内随附原版 PDF（`参考/20210121-中金公司-量化择时系列（1）：金融工程视角下的技术择时艺术.pdf`，23 页）明确为**中金公司**报告（刘均伟自光大证券转任中金后对其 RSRS 框架的体系化重构），**并非国盛证券**。
- **发布日期**：2021-01-21
- **开源复现仓库**：`https://github.com/hugo2046/QuantsPlaybook`（路径：`C-择时类/QRS择时信号/`）
- **核验文件**：
  - PDF：`参考/20210121-中金公司-量化择时系列（1）：金融工程视角下的技术择时艺术.pdf`
  - 代码：`QRS.ipynb`、`strategy/rsrs_strategy.py`、`backtrader_utils/*`、`src/*`
  > **缺失模块提醒**：`QRS.ipynb` 中导入了 `from SignalMaker.qrs import QRSCreator`，但当前目录未包含 `SignalMaker/` 包源码；公式核验均基于 Notebook Markdown、运行输出及中金原版 PDF。

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 解析重构：从回归斜率到三要素结构

在一元线性回归 $\text{High}_t = \alpha + \beta \cdot \text{Low}_t + \varepsilon_t$ 下，OLS 斜率与决定系数具有精确解析解：
$$\hat{\beta}_t = \frac{\text{std}_N(\text{High})}{\text{std}_N(\text{Low})} \cdot \text{corr}_N(\text{High}, \text{Low}), \qquad R_t^2 = \text{corr}_N(\text{High}, \text{Low})^2$$
因此，**基础 QRS 指标**仅由最高价波动率、最低价波动率与高低价相关系数三要素构成：
$$\text{QRS}_t = \underbrace{z\text{-score}_M\!\left(\frac{\text{std}_N(H)}{\text{std}_N(L)} \cdot \text{corr}_N(H, L)\right)}_{\text{信号项 (Signal)}} \cdot \underbrace{\text{corr}_N(H, L)^{2n}}_{\text{惩罚项 (Regulation)}}$$
默认基准参数：$N=18,\; M=600,\; n=1\text{（即 }R^2\text{）},\; S=0.7$。

### 2.2 结构拆解与两项关键改造

1. **惩罚项量级归一化（核心改进）**：
   直接提高相关系数幂次 $\rho^{2n}$ 时，由于 $|\rho|<1$，幂次越大指标绝对值整体越萎缩，在固定阈值 $S=0.7$ 下会过度过滤有效信号（`QRS.ipynb` Cell 24 显示交易笔数从 R0 的 68 次降至 R3 的 50 次）。中金提出量级归一修正：
   $$\text{QRS}^{\text{adj}}_t(n) = z\text{-score}_M(\hat{\beta}_t) \cdot \frac{\rho_t^{n}}{\text{MA}_M(\rho^{n})}$$
   （注：Notebook 参数循环测试了 `lag in [0, 1, 2, 3]` 对应 `R0, R1, R2, R3`，即惩罚项为 $R^0, R^1, R^2, R^3$。）
   归一化后各幂次信号平均绝对值量级一致，从而可公平评估惩罚项对信噪比的真实贡献。

2. **精简信号项消融测试**：
   剔除信号项中的 $\text{corr}_N(H, L)$，仅保留波动率比：
   $$\text{QRS}^{\text{simple}}_t = z\text{-score}_M\!\left(\frac{\text{std}_N(H)}{\text{std}_N(L)}\right) \cdot \text{corr}_N(H, L)^2$$
   实证显示年化收益与盈亏比明显下滑，证明 $\text{corr}(H, L)$ 在信号项中同样携带必要方向一致性信息，不可删除。

3. **动态上下边界（滚动阈值）**：
   替代固定阈值 $\pm 0.7$，以过去 1 年（252 个交易日）信号的滚动均值与标准差设定：
   $$\text{upper}_t = \mu_{252}(\text{QRS}_t) + \sigma_{252}(\text{QRS}_t), \qquad \text{lower}_t = \mu_{252}(\text{QRS}_t) - \sigma_{252}(\text{QRS}_t)$$

### 2.3 交易规则与执行假设

- 在 `strategy/rsrs_strategy.py` (`RSRSStrategy`) 中：信号上穿 `upperbound`（`CrossUp`）全仓买入，下穿 `lowerbound`（`CrossDown`）平仓；预留 `commission=0.01`（按资金比例预留缓冲，非真实单边手续费率），市价单执行。
- 未来收益检验口径（`QRS.ipynb` Cell 2）：`t` 日信号、`t+1` 日买入，检验窗口 `close_df.pct_change(10).shift(-8)`（近似未来 10 日收益）。

### 2.4 实证结果核验（中金 PDF + Notebook 复现）

**A. 中金原版 PDF 报告结果（沪深 300，2007/8–2020/12）**：
- 摘要基准策略（$N=18, M=600, S=0.7$）：年化收益 **16.1%**，夏普比率 **0.96**，最大回撤 **46.2%**，开仓胜率 **61.1%**，平均盈亏比 **3.2**；同期沪深 300 指数年化收益 0.7%、夏普 0.16、最大回撤 72.3%。
- 样本内（2007/8–2016/12）：年化收益 14.0%，最大回撤 49.5%，开仓胜率 54.3%。
- 动态参数模型（PDF 第 1650–1790 行，含上证 50/沪深 300/中证 500/上证综指及混动 2~5 年滚动优化）：第二组动态模型年化收益 **8.7%~15.0%**、夏普 **0.49~1.04**、最大回撤 **14.6%~46.7%**、开仓胜率 **59.4%~70.0%**。

**B. QuantsPlaybook `QRS.ipynb` 复现输出（沪深 300 `000300.SH`）**：
- 六大宽基 $\beta$ 分箱（步长 0.01）与未来 10 日收益相关系数（Cell 9）：上证综指 `0.634`、上证 50 `0.611`、沪深 300 `0.702`、中证 1000 `0.854`、中证 500 `0.872`、中证全指 `0.660`；剔除样本 $<5$ 区间后（Cell 10）：中证 1000 `0.808`、中证 500 `0.701`、沪深 300 `0.490`。
- 六大指数基础 QRS（`N=18, M=600, S=0.7`，Cell 16）：年化收益 **5.5%~13.6%**（中证 1000 最高 13.6%、夏普 0.71、累计 655.9%；沪深 300 年化 9.2%、夏普 0.62、最大回撤 -48.6%）。
- 惩罚项未归一化对比（Cell 24，沪深 300）：

| 惩罚项幂次 | 年化收益 | 夏普比率 | 最大回撤 | 交易笔数 | 胜率 | 盈亏比 |
|---|---:|---:|---:|---:|---:|---:|
| R0（无惩罚） | 10.72% | 0.70 | 47.87% | 68 | 55.88% | 1.73 |
| R1 | 10.71% | 0.70 | 47.87% | 62 | 53.23% | 1.85 |
| R2 | 9.16% | 0.62 | 48.55% | 56 | 53.57% | 1.78 |
| R3 | 9.64% | 0.64 | 47.67% | 50 | 58.00% | 1.66 |

- 惩罚项**量级归一化**后（Cell 28，沪深 300，`adjust_regulation=True`）：

| 惩罚项幂次 | 年化收益 | 夏普比率 | 最大回撤 | 交易笔数 | 胜率 | 盈亏比 |
|---|---:|---:|---:|---:|---:|---:|
| R0 | 18.15% | 1.01 | 47.89% | 68 | 55.88% | 1.91 |
| R1 | 18.36% | 1.02 | 47.89% | 69 | 59.42% | 1.70 |
| R2 | 17.02% | 0.95 | 50.24% | 65 | 52.31% | 2.12 |
| R3 | 16.27% | 0.91 | 51.14% | 67 | 55.22% | 1.91 |

> **复现口径差异提示**：Cell 28 未执行 `.dropna()`，导致其与 Cell 39 同参数 `fixed_bound`（年化 9.49%、夏普 0.63、回撤 50.21%）存在明显差异，可能源于 `bt_template.py` 在含前序 NaN 期间的年化分母或起算日差异。引述对比结论（动态上下界回撤由 50.21% 降至 **39.30%**、盈亏比由 1.89 升至 **3.16**、交易次数由 65 降至 47，Cell 39）更为稳健。

- 精简信号项消融（Cell 35，沪深 300）：`simple_signal` 年化 **8.92%**、夏普 **0.60**、盈亏比 **1.29** vs 原始 `qrs`（R0/未罚）年化 **10.72%**、夏普 **0.70**、盈亏比 **1.73**。

---

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)
- 惩罚项**量级归一化**与 **252 日动态上下界** 可直接改进原有 RSRS 策略在宽基指数及行业 ETF 上的跨周期稳定性，显著降低回撤（50.2% → 39.3%）并提高盈亏比（1.89 → 3.16）。
- **过拟合防范**：借鉴中金动态参数滚动优化范式（混动 2~5 年样本内窗口），避免对单个品种硬编码 `(N, M, S)`。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)
- **可直接用于分钟/日频 CTA**：**原生/高度直接适用！** 特别是 QRS 解析形式 $\frac{\sigma(H)}{\sigma(L)}\cdot\rho(H,L)$ 摆脱了矩阵回归，在 30~60 个商品及金融期货品种的多周期（15m/60m/日线）横截面与时序 CTA 扫描上计算极快。
  - **关键优势**：商品期货不同品种的波动率与高低价相关性中枢差异巨大（如黑色/能化趋势性强、农产品/贵金属震荡区间长），**惩罚项量级归一化** $\rho^n / \text{MA}_M(\rho^n)$ 和 **动态上下界** $\mu \pm k\sigma$ 可直接实现跨品种阈值自适应，显著减少针对单品种的参数过拟合。
  - 多空对称版可在 `RSRSTwoSidetrategy` 基础上改造：上穿 `upperbound` 开多、下穿 `lowerbound` 开空（原代码 `RSRSTwoSidetrategy` 中实际两个分支均为 `buy`/`close`，实盘需改为真实做空接口）。
- **可用 500ms 五档快照近似替代 L3**：不需要逐笔委托；如用于高频日内趋势，直接基于 500ms 快照聚合成 5s/30s/1m Bar 即可。
- **依赖逐笔委托无法直接复现**：**无**。

### 3.3 高频做市/执行 (`hft_maker`)
- **三要素微结构映射**：将 $\frac{\sigma_N(H)}{\sigma_N(L)}$ 视为短期上下影/高低边界弹性比，将 $\rho_N(H,L)$ 视为价格通道一致性：
  - 当 $\rho(H,L)$ 高且 $\sigma(H) > \sigma(L)$（上轨扩散快、下轨支撑稳）时，处于有效上行通道 → 挂单 skew 偏向买方，避免 ask 侧频繁成交累积空头库存；
  - 当 $\rho(H,L) \to 0$ 时，惩罚项自动归零（无通道结构/白噪声）→ 回归标准双边做市价差，避免误触发方向性撤单。
- **低延迟工程优势**：相比显式 OLS 矩阵求逆，QRS 三要素可完全通过滚动方差与协方差增量维护，零依赖 `statsmodels`/`numpy.linalg`，天然适配 C++/Rust/FPGA 低延迟引擎。

### 3.4 可直接落地的候选因子/信号表达式清单
1. `KB_gh_qp_gszq_qrs_01_QRS_BASE`：`zscore(ts_std(high, 18) / ts_std(low, 18) * ts_corr(high, low, 18), 600) * pow(ts_corr(high, low, 18), 2)`
2. `KB_gh_qp_gszq_qrs_02_QRS_NORM_REG`：`zscore(ts_std(high, 18) / ts_std(low, 18) * ts_corr(high, low, 18), 600) * pow(ts_corr(high, low, 18), 2) / ts_mean(pow(ts_corr(high, low, 18), 2), 600)`
3. `KB_gh_qp_gszq_qrs_03_QRS_SIMPLE_BETA`：`zscore(ts_std(high, 18) / ts_std(low, 18), 600) * pow(ts_corr(high, low, 18), 2)`
4. `KB_gh_qp_gszq_qrs_04_QRS_DYNAMIC_BAND`：`(qrs_norm - ts_mean(qrs_norm, 252)) / ts_std(qrs_norm, 252)`（当上穿 `+1` 做多、下穿 `-1` 平仓/做空）
