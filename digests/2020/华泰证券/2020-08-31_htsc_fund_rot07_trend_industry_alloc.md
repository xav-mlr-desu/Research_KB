---
schema_version: '2.0'
doc_id: pdf_htsc_fund_rot07_trend_ind
title: 行业配置策略：趋势追踪视角——华泰基本面轮动系列之七
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券金融工程研究
series: 华泰基本面轮动系列之七
authors:
- 林晓明
- 李聪
- 韩晳
- 王佳星
report_date: '2020-08-31'
year: '2020'
publish_date: '2020-08-31'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- multi_asset
- equity
- futures_commodity
- rates_bond
applicable_assets:
- multi_asset
- equity
- etf_lof
- futures_commodity
- futures_index
- futures_treasury
- convertible_bond
migration_matrix:
  cn_equity: direct
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: native
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: sector_style_rotation
strategy_tracks:
- industry_rotation
- cta_trend_momentum
- technical_morphology
- allweather_risk_parity
economic_l1:
- momentum_trend
- volatility_higher_moments
economic_l2:
- ts_momentum
- cs_momentum
- breakout_technical
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- time_series_signal
- cross_sectional_sorting
- convex_portfolio_opt
- statistical_econometric
- closed_form_formula
kb_status: tier1_verified
external_report_ids:
- '4327183'
source_url: https://github.com/industry-report/huatai-finengi-report
digest_rel_path: digests/2020/华泰证券/2020-08-31_htsc_fund_rot07_trend_industry_alloc.md
abstract: 报告系统梳理41个主流趋势追踪指标（248组预设参数）的数学公式与趋势签名图，并通过AR(1)单资产（27组×1000条虚拟路径）及Cholesky相关GBM多资产蒙特卡洛模拟揭示三大规律：①高收益低波动资产趋势夏普更高但参数分布扁平化、过拟合风险更大，且低自相关资产回撤更小；②低相关跨资产池适合时序动量（TSMOM），高相关行业池（ρ>0.4）适合截面动量（CSMOM，31选5最优）；③波动收益比σ/μ越大越适合短窗与非线性多参数指标。引入CSCV过拟合概率检验（PBO<50%）构建实盘框架（月频调仓、手续费千一、纯多头、大类配风险平价1:1:1+7.5%目标波动率且不放杠杆）：2006-01至2020-07大类资产策略一（14资产，COPP+ROC）年化7.49%/夏普1.77/PBO 25.65%；策略二（剔除负收益及σ/μ>100资产后11资产）年化7.65%/夏普1.84/PBO 42.49%；策略三（按σ/μ分三档适配TII+AVG_LINE / COPP+THRES_AVG / PPO+INVVOL）年化10.82%/夏普1.99/回撤-6.68%/月胜率74.29%。2010-01至2020-07行业轮动（31行业等权Top5，基准年化6.80%）：策略一三指标（BBI+DBCD+RET）年化17.71%/超额10.91%/夏普0.64/PBO 27.71%；策略二（剔除过去5年夏普最差5行业+DEMA+DBCD+TSI等）年化18.40%/超额11.60%（摘要写11.20%）/夏普0.67/月胜率60.63%。
---

# 行业配置策略：趋势追踪视角——华泰基本面轮动系列之七

## 1. 元数据与原件溯源

- **报告标题**：行业配置策略：趋势追踪视角——华泰基本面轮动系列之七
- **系列归属**：华泰基本面轮动系列（第 7 篇，行业配置策略子系列第二篇）
- **作者**：林晓明（S0570516010001）、李聪（S0570519080001）、韩晳、王佳星
- **机构**：华泰证券研究所（金工研究/深度研究）
- **报告日期**：`2020-08-31`（外部报告编号：`4327183`，对应归档记录 `rpt_4327183`）
- **原始 PDF**：`track_b/huatai-finengi-report/【华泰金工】基本面轮动系列之七：行业配置策略：趋势追踪视角.pdf`（共 54 页，含 41 指标完整附录公式）
- **来源仓库**：`https://github.com/industry-report/huatai-finengi-report`
- **核验方式**：全文 `pdftotext -layout` 提取，逐表核验图表 1–80 及附录第 40–51 页全部 41 个指标定义公式。
- **核心文献与关联报告**：Levine & Pedersen (2015) *Which Trend is Your Friend?*；华泰金工《基于 CSCV 框架的回测过拟合概率》（2019-06-17）；《“华泰周期轮动”基金组合改进版》（2019-05-14）；《确立研究对象：行业拆分与聚类》（2020-03-02）。

## 2. 完整配置/轮动策略架构与精确数学公式

### 2.1 41 个趋势追踪指标四维分类与趋势签名图（p.6–10、附录 p.40–51）

从**基础数据（收盘价/收益率）、滤波方式（MA/EMA/WMA/SMA/DMA/REG）、均线次数（原始/一次/两次/一次两次耦合）、信号生成（与0比较/快慢线比较/正负收益比较）**四维度归纳 41 个指标（共 248 组预设参数）：
- 无参数（3）：`BIAS`, `BIAS36`, `BBI`
- 单参数 `[20,40,60,120]`（13）：`ROC`, `MA`, `WMA`, `EMA`, `DPO`, `VIDYA`, `KST`, `TMA`, `DEMA`, `REG`, `RET`, `SROC`, `MOM_MA`
- 双参数-短窗+阈值 `[0.4,0.5,0.6]`（4）：`TII`, `THRES_AVG`, `MASS`, `UP2DOWN`
- 双参数-短窗 `[20,40,60]`+长窗 `[60,120,250]`（12）：`OSC`, `AVG_LINE`, `EXPMA`, `HULLMA`, `ZLMACD`, `RSIH`, `TSI`, `ROC_CHANGE`, `MOM`, `EFFICIENCY`, `INVVOL`, `SHARP_MOM`
- 三参数（5）：`PMO`, `DBCD`（短+短+短）；`MACD`, `COPP`, `PPO`（短+长+短）
- 四参数（1）：`DELTA`（5 组递增窗口，如 `[40,60,120,250]`）

**核心代表公式（附录核验，实证中均取多头或空仓）**：
- **`ROC(N)`**：$\text{ROC}_{N,t} = \frac{C_t - C_{t-N+1}}{C_{t-N+1}}$（$>0$ 买）
- **`COPP(N1,N2,M)`**：$RC_t = \left(\frac{C_t - C_{t-N_1+1}}{C_{t-N_1+1}} + \frac{C_t - C_{t-N_2+1}}{C_{t-N_2+1}}\right)\times 100$，$\text{COPP} = \text{WMA}(RC, M)$（$>0$ 买）
- **`REG(N)`**：OLS 回归 $[C_{t-N+1},\dots,C_t]$ 对 $[1,\dots,N]$ 得末端拟合值 $\widehat{\text{REG}}_t = \hat a N + \hat b$，$\text{REG}_{N,t} = \frac{C_t}{\widehat{\text{REG}}_t} - 1$（$>0.05$ 买，$<-0.05$ 卖）
- **`DBCD(N,N1,N2)`**：$\text{DBCD} = \text{SMA}(\text{BIAS}_N(t) - \text{BIAS}_N(t-N_1+1), N_2)$（$>0.05$ 买，$<-0.05$ 卖）
- **`TSI(N1,N2)`**：$\frac{\text{EMA}(\text{EMA}(\Delta C_t, N_1), N_2)}{\text{EMA}(\text{EMA}(|\Delta C_t|, N_1), N_2)} \times 100$（$>0$ 买）
- **`PPO(N1,N2)`**：$\frac{\text{EMA}(C_t, N_1)}{\text{EMA}(C_t, N_2)} - 1$（再与 $\text{EMA}(\text{PPO}, N_3)$ 快慢线比较）
- **`INVVOL(N1,N2)`**：比较 $1/\text{Std}(r, N_1)$ 与 $1/\text{Std}(r, N_2)$（短期波动低于长期波动时做多）
- **`TII(N,M)`**：$DEV_t = C_t - \text{MA}(C_t, N)$，$\text{TII} = \frac{\sum_{i=0}^{P-1} DEV^+_{t-i}}{\sum_{i=0}^{P-1}|DEV_{t-i}|},\ P = N/2+1$（$>M$ 买）
- **`THRES_AVG(N,M)`**：过去 $N$ 日收盘价高于 $\text{MA}(C, N)$ 的天数占比（$>M$ 买）
- **`BBI`**：$\frac{\text{MA}_3 + \text{MA}_6 + \text{MA}_{12} + \text{MA}_{24}}{4}$（$C_t > \text{BBI}$ 买）
- **`DEMA(N)`**：$2\,\text{EMA}(C,N) - \text{EMA}(\text{EMA}(C,N),N)$（$C_t > \text{DEMA}$ 买）

*附录公式排坑注记*：`RET` 写为绝对价差 $C_t - C_{t-N+1}$ 而非收益率；`UP2DOWN` 分母 `downr` 为负号疑似漏写绝对值；`AVG_LINE` 标题写收盘价均线而信号描述误写为“收益率均值”。

### 2.2 虚拟序列模拟机制（AR(1) & Cholesky GBM，p.12、p.20）

- **单资产 AR(1)**：$b_t = \rho b_{t-1} + e_t,\ e_t\sim \mathcal{N}(0,\sigma)$；去均值加漂移 $r_t = b_t - \bar b + \mu$；27 组（$\mu\in\{0.01\%,0.05\%,0.10\%\}$, $\sigma\in\{0.5\%,1\%,2\%\}$, $\rho\in\{0.01,0.1,0.2\}$）× 1000 条路径（3646 个 A 股交易日）× 248 指标参数 = 24.8 万次/组回测。
- **多资产相关 GBM**：$\mathbf{r}_t = \boldsymbol{\mu} + \boldsymbol{\sigma}\mathbf{L}\mathbf{e}_t$，其中相关矩阵 $\mathbf{R} = \mathbf{L}\mathbf{L}^T$（Cholesky 分解）。对比 $\rho\in\{-0.2, 0, 0.2, 0.5, 0.8\}$，以及真实参数驱动的 14 资产大类池与 31 行业池（1000 组虚拟路径）。

### 2.3 实盘三大策略构建流程（p.28–39）

- **共同回测规则**：月频调仓（月末收盘出信号、下月初第一个交易日执行），**双边/单边手续费统一按 `0.1%`（千一）计**，仅做多头（买或空仓，不计空头收益）；使用 **CSCV 框架**（划分片数 $S\in\{8,10,12,14,16\}$）计算回测过拟合概率 **PBO**，剔除 `PBO ≥ 50%` 指标。
- **大类资产配置（`2006-01-01` 至 `2020-07-31`，14 标的）**：
  - 资产池：5 股（上证50/沪深300/中证500/恒指/标普500）+ 2 债（中债 7-10Y/3-5Y 国债总财富）+ 7 商（伦敦金/布油/LME铜/南华螺纹/豆粕/PTA/郑糖）。
  - 组合加权与风控：**股:债:商风险预算 `1:1:1`**，类内选中资产等分风险；**目标波动率控制 `7.5%`**（过去 `40 个交易日` 日收益估计协方差矩阵，**不放杠杆，总权重和 ≤ 1**）。
  - **策略一**：全 14 资产双指标“且”复合（两者皆看多才买）。
  - **策略二**：剔除区间日均收益为负（PTA、郑糖）及波动收益比 $\sigma/\mu > 100$（原油 `116.39`）后的 11 资产。
  - **策略三**：按 $\sigma/\mu$ 分三档各配最优低 PBO 双指标组合：第一类（债，$\sigma/\mu$ 低）→ `TII[20,0.6] + AVG_LINE[20,120]`；第二类（A股/美股/黄金/豆粕）→ `COPP[40,120,40] + THRES_AVG[120,0.6]`；第三类（$\sigma/\mu>50$：恒指/铜/螺纹，窗口限定 `<120D`）→ `PPO[40,120,40] + INVVOL[40,60]`。
- **行业轮动（`2010-01-01` 至 `2020-07-31`，31 个细化中信行业，Top5 等权）**：
  - *注：食品饮料拆为酒/饮料/食品，非银拆为证券/保险（剔除多元金融与综合金融）。*
  - **策略一**：全 31 行业，多指标投票（优先选看多指标数最多行业，并列按平均排名），选 Top5 等权。
  - **策略二**：每月末**动态剔除过去 5 年夏普最差的 5 个行业**（负夏普>5个时优先剔除负值绝对值最小者；不足5个时再剔除正夏普最低者），再在剩余行业用复合指标选 Top5 等权。

## 3. 实证指标与图表核验

### 3.1 模拟核心规律（图表 15–25、31–34、37、45–46）

- **底层资产特性决定上限**：AR(1) 模拟中 $\mu=0.10\%,\sigma=0.5\%$ 时平均夏普高达 **`2.74~2.80`**，而 $\mu=0.01\%,\sigma=2\%$ 时仅 **`0.05~0.07`**；低自相关回撤更小（如 $\rho=0.01$ 时 `-6.25%` vs $\rho=0.2$ 时 `-8.47%`）。$\sigma/\mu < 20$ 时长窗 EMA(120) 更优，$\sigma/\mu$ 越高短窗及非线性指标（MOM_MA/REG/DEMA）更优。
- **相关性决定 TS vs CS**：虚拟三资产 $\rho$ 从 `-0.2` 升至 `0.8` 时，**截面动量**平均年化收益从 `1.24%` 升至 **`1.62%`**（夏普指标均值图标注 7.81%→10.27%），而**时序动量**从 `1.60%` 降至 **`1.03%`**（13.54%→7.85%）。真实参数模拟验证：大类资产（低相关）TS 夏普 `0.122` > CS(14选3) `0.110`；行业指数（$\rho>0.4$）**CS(31选5) 夏普 `0.2746` / 年化 `7.34%` 显著 > TS `0.2260` / `5.76%`**。

### 3.2 实盘策略回测指标汇总（图表 53–56、60–64、67–70、72–73、76–80）

| 策略 | 区间 / 费率 | 核心指标与参数 | 年化收益 | 年化波动 | 夏普比率 | 最大回撤 | 月度胜率 | CSCV PBO 均值 |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **大类资产策略一**（14标的） | `2006-01~2020-07` / 千一 | `COPP[40,120,40] + ROC[120]` | `7.49%` | `4.22%` | `1.77` | `-5.40%` | `70.86%` | `25.65%` |
| **大类资产策略二**（11标的） | `2006-01~2020-07` / 千一 | `COPP[40,120,40] + ROC[120]` | `7.65%` | `4.15%` | `1.84` | `-5.21%` | `68.00%` | `42.49%` |
| **大类资产策略三**（11标的分组） | `2006-01~2020-07` / 千一 | 1类`TII+AVG_LINE` / 2类`COPP+THRES_AVG` / 3类`PPO+INVVOL` | **`10.82%`** | `5.43%` | **`1.99`** | `-6.68%` | **`74.29%`** | `7.14%/38.20%/49.58%`（分档） |
| 行业等权基准（31行业） | `2010-01~2020-07` / — | 等权 | `6.80%` | `25.92%` | `0.26` | `-55.57%` | — | — |
| **行业轮动策略一（双指标）** | `2010-01~2020-07` / 千一 | `HULLMA[60,120] + REG[20]` | `16.06%` | `26.70%` | `0.60` | `-56.07%` | `59.06%`* | `46.78%` |
| **行业轮动策略一（三指标）** | `2010-01~2020-07` / 千一 | `BBI + DBCD[120,120,120] + RET[40]` | `17.71%` | `27.76%` | `0.64` | `-52.98%` | `60.63%`* | `27.71%` |
| **行业轮动策略二（双指标）** | `2010-01~2020-07` / 千一 | 剔最差5行业 + `TSI[20,250] + REG[20]` | `16.70%` | `26.70%` | `0.63` | `-53.10%` | `55.91%`* | `20.50%` |
| **行业轮动策略二（三指标）** | `2010-01~2020-07` / 千一 | 剔最差5行业 + `DEMA[20] + DBCD[120,120,120] + TSI[20,250]` | **`18.40%`** | `27.33%` | **`0.67`** | `-52.91%` | **`60.63%`**\* | `9.08%` |

*\*行业轮动月度胜率为相对等权基准胜率。核验注记：封面摘要称“年化超额 11.20%”，但图表 78 `18.40% - 6.80% = 11.60%`（可能是几何超额 vs 算术超额差异）；且策略三分组后未给出整体复合策略的联合 PBO（第三类资产单档 PBO 已达 `49.58%` 贴近警戒线）。*

### 3.3 样本外与过拟合警示

- **资产池前视偏差**：大类资产策略二、三依据**全样本（2006—2020）**的日均收益与 $\sigma/\mu$ 剔除 PTA、郑糖、原油并划分三档，存在一定样本内筛选偏差；**行业轮动策略二改为滚动 5 年动态剔除**，无前视污染，工程可信度显著更高！
- **2015 年风格回撤**：行业轮动策略二（三指标）2010—2020 中除 **`2015 年 -13.63%`**（最大回撤 `-18.16%`）外每年超额均为正（`2014: +26.21%`, `2017: +29.72%`, `2019: +14.75%`, `2020.1-7: +27.05%`）。

## 4. 跨资产与商品/股指/国债期货迁移评估

- **A 股低频/中频 (`Ashare_LFT`) — 可直接用于行业 ETF/板块轮动与股指择时**：`行业轮动策略二` 的「滚动 5 年夏普剔最差 + 低 PBO 多指标投票（TSI/REG/DEMA/DBCD）」是零前视偏差、完全基于日线收盘价的纯规则轮动模块；`REG[40]`、`DBCD[60,60,60]` 在沪深 300 单资产上分别实现 `0.68 / 0.65` 夏普（图表 27）。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频/月频 CTA 趋势追踪**：全部 41 个指标仅需 OHLCV 收盘价。实盘可严格复现「低相关跨板块（股指+国债+金+农+黑+能化）用 **TSMOM** + `1:1:1` 风险平价 + `40D` 协方差目标波动率控制」；**但务必将策略二的“全样本剔除原油/PTA/糖”改为“滚动 3~5 年 $\sigma/\mu$ 动态分档与准入”以消除前视偏差！** 在单品种布伦特原油上，`MOM[20,120]` / `SHARP_MOM[20,120]` / `OSC[20,120]` 表现居前（夏普 `0.78 / 0.72 / 0.72`，图表 29）；中债 3-5Y 国债上短窗单参数 `DPO[20]` / `TII[20,0.4]` / `TMA[20]` 夏普达 `3.11~3.20`（图表 28）。
  - **500ms 五档快照近似替代 L3**：**不适用**（指标基于日线收盘序列）。
  - **依赖逐笔委托无法直接复现**：**无**。
- **高频做市 / 执行 (`hft_maker`) — 需适配降频参考**：可将 `CSCV PBO < 50%` 作为高频多参数技术指标筛选的防过拟合闸门，并将 `TSI`/`REG`/`INVVOL` 迁移至分钟 Bar 做库存趋势偏移判断。
- **可直接落地的候选因子/信号表达式（均为标准 `Close` 日频可计算公式）**：
  - `roc_120 = close / Ref(close, 119) - 1`
  - `copp_40_120_40 = WMA((close/Ref(close,39)-1 + close/Ref(close,119)-1)*100, 40)`
  - `reg_dev_N = close / (ols_fit_end(close, N)) - 1`
  - `dbcd_N_N1_N2 = SMA(bias(close, N) - Ref(bias(close, N), N1-1), N2)`
  - `tsi_N1_N2 = EMA(EMA(close - Ref(close,1), N1), N2) / EMA(EMA(Abs(close - Ref(close,1)), N1), N2) * 100`

## 5. 衍生策略/信号/模块卡片清单

对应 staging JSONL（`raw_sources/github/staging/wave_g9_b.jsonl`）共收录 **5** 张结构化卡片：

1. `KB_pdf_htsc_fund_rot07_trend_ind_01_ROC_COPP_COMBO`：大类资产时序双指标复合趋势策略（`COPP[40,120,40] + ROC[120]`）（`momentum_trend` / `ts_momentum`）
2. `KB_pdf_htsc_fund_rot07_trend_ind_02_VOL_RET_MATCH_TIER`：波动收益比 $\sigma/\mu$ 分层趋势指标适配机制（大类策略三）（`momentum_trend` / `ts_momentum`）
3. `KB_pdf_htsc_fund_rot07_trend_ind_03_CS_IND_MULTI_IND`：高相关行业截面多指标投票复合轮动（`BBI+DBCD+RET` / `DEMA+DBCD+TSI`）（`momentum_trend` / `cs_momentum`）
4. `KB_pdf_htsc_fund_rot07_trend_ind_04_IND_5Y_SHARPE_FILTER`：行业滚动 5 年夏普最差 5 行业动态剔除初筛器（`momentum_trend` / `cs_momentum`）
5. `KB_pdf_htsc_fund_rot07_trend_ind_05_REG_LINEAR_DEV`：线性回归拟合偏离趋势因子 `REG`（`momentum_trend` / `breakout_technical`）
