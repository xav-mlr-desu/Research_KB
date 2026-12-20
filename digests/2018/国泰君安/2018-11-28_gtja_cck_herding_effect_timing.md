---
schema_version: '2.0'
doc_id: gh_qp_gtja_cck_herding_timing
title: 基于 CCK 模型的股票市场羊群效应研究——数量化专题之一百二十二
source_type: broker_pdf
institution: 国泰君安
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: 数量化专题之一百二十二
authors:
- 陈奥林
- 李辰
- 孟繁雪
- 蔡旻昊（研究助理）
- 李栩（研究助理）
- 杨能（研究助理）
- 殷钦怡（研究助理）
- 余剑峰（研究助理）
- 黄皖璇（研究助理）
report_date: '2018-11-28'
year: '2018'
publish_date: '2018-11-28'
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
  futures_commodity: adapt_needed
  futures_index: direct
  futures_treasury: not_applicable
  etf_lof: direct
  convertible_bond: adapt_needed
  options: adapt_needed
research_domain: timing_regime
strategy_tracks:
- crowding_sentiment_timing
- industry_rotation
economic_l1:
- behavioral_crowding
- momentum_trend
economic_l2:
- herding_attention_noise
- ts_momentum
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- statistical_econometric
- time_series_signal
- event_study
kb_status: tier1_verified
external_report_ids:
- '3524636'
source_url: ''
digest_rel_path: digests/2018/国泰君安/2018-11-28_gtja_cck_herding_effect_timing.md
abstract: 国泰君安《数量化专题之一百二十二》将经典 CCK 羊群效应模型（Chang, Cheng & Khorana, 2000）改进用于 A 股宽基与行业指数无参数择时：以成分股相对市场的截面绝对离散度 CSAD 为被解释变量，将全 A 流通市值加权综合日收益率 Rm 引入 22 交易日滚动 OLS 回归以同步捕捉市场与风格等多重驱动力；当二次项系数 β2 显著为负且过去 22 日指数均收益为正/负时开多/开空并持有 22 交易日（双边千三、次日均价）。2007-2017 年回测表明：上涨趋势效果显著优于下跌趋势（卖空限制与调和平均不对称），高市值与风格纯度高标的更佳（上证 50 上涨平均收益 11.06%、胜率 88.89%、9 次；金融型行业 4.05%、胜率 72.73%、11 次；成长型行业 -2.90%）。另附 QuantsPlaybook 配套 Notebook 逐行代码审计（检出跨截面广播回归等 7 处致命/严重 Bug）。
---

# 基于 CCK 模型的股票市场羊群效应研究——数量化专题之一百二十二

## 1. 元数据与来源说明

- **报告标题**：基于 CCK 模型的股票市场羊群效应研究——数量化专题之一百二十二
- **发布机构**：国泰君安证券研究所（金融工程团队）
- **作者**：陈奥林（SAC: S0880516100001）、李辰（S0880516050003）、孟繁雪（S0880517040005）；研究助理：蔡旻昊、李栩、杨能、殷钦怡、余剑峰、黄皖璇
- **报告日期**：2018-11-28（20 页）
- **源文件**：`raw_sources/github/track_b/QuantsPlaybook/C-择时类/基于CCK模型的股票市场羊群效应研究/20181128-国泰君安-数量化专题之一百二十二：基于CCK模型的股票市场羊群效应研究.pdf`
- **配套代码文件**：`py/羊群效应.ipynb`（聚宽平台复现，含 2014.01–2019.08 宽基与申万一级行业实验）
- **archive 重合核验**：对应 `kb.sqlite` 中 `rpt_3524636`（`external_report_ids: ["3524636"]`），本摘要升级为 Tier-1 图表与代码审计版。
- **验证方式**：全文 `pdftotext` 提取、第 6–7 页公式图核验及配套 Notebook 逐行代码审查。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 经典 CCK 模型推导（Chang, Cheng & Khorana, 2000）
- **截面绝对离散度（CSAD）**：衡量板块成分股同向联动强度，羊群效应发生时“头羊领涨、群羊跟涨”，离散度相对理性预期收窄：
  $$\text{CSAD}_t = \frac{1}{N} \sum_{i=1}^{N} \left| R_{i,t} - R_{m,t} \right|$$
- **理性基准**：在 CAPM（$E(R_{i,t})=\gamma_0+\beta_i E(R_{m,t}-\gamma_0)$）下，期望离散度满足：
  $$E(\text{CSAD}_t) = \frac{1}{N}\sum_{i=1}^{N}|\beta_i - \beta_m| E(R_{m,t}-\gamma_0) \implies \frac{\partial E(\text{CSAD}_t)}{\partial E(R_{m,t})} > 0,\;\; \frac{\partial^2 E(\text{CSAD}_t)}{\partial E(R_{m,t})^2} = 0$$
  即无羊群效应时 $\text{CSAD}_t$ 随 $|R_{m,t}|$ 线性单调递增。
- **非线性识别回归**：
  $$\text{CSAD}_t = \alpha + \beta_1 |R_{m,t}| + \beta_2 R_{m,t}^2 + \varepsilon_t$$
  若二次项系数 **$\beta_2$ 统计显著为负**，说明极端市场波动时成分股离散度增速放缓甚至下降，即发生羊群效应。

### 2.2 改进 CCK 模型：统一多驱动力为全 A 综合日收益率
- **实证动机（第 2.3 节，图 3）**：对比上证 50 成分股在 22 日滚动窗口下分别由指数收益率 $R_{m,t}$ 和市值因子收益率 $R_{smb,t}$ 驱动的羊群效应信号，发现单一因素驱动（如 2008–2010 年）趋势较弱甚至反转，**市场与风格多因素共同驱动时后续趋势更强**。
- **工程简化**：避免枚举遗漏风格/行业驱动变量，**直接采用 A 股综合日市场回报率（流通市值加权平均法）作为 $R_{m,t}$**，以单个指标吸纳市场与风格多重信息。

### 2.3 择时策略规则与实证绩效（2007-01-01 至 2017-12-31）
- **标的池**：6 大宽基指数（上证综指、上证 50、沪深 300、中证 500、中小板综、创业板指）及申万一级行业（划分为周期 11、消费 9、成长 5、金融 2 共 27 个，表 3）。*注：成分股剔除 ST 等非正常交易股票。*
- **信号与交易**：每日滚动向前 **22 个交易日（含当日）** OLS 估计 $\beta_2$；若 $\beta_2$ 显著为负（*报告未明确给出显著性置信度阈值如 5% 或 10%*），以过去 22 日标的指数平均日收益率正负判定趋势为上涨/下跌，分别**买入/卖出标的指数并持有 22 个交易日，持有期不重复开仓**；双边手续费 **0.3%**；宽基建仓用**次日均价**，行业建仓用**建仓当日均价**（注意两节成交价口径不一致！）。

**宽基指数平均每次开仓表现（表 1–2）**

| 趋势状态 | 指标 | 上证综指 | 上证 50 | 沪深 300 | 中证 500 | 中小板综 | 创业板指 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **上涨** | 平均收益率 | 0.19% | **11.06%** | 3.42% | 1.47% | 2.04% | 4.65% |
| 上涨 | 胜率 | 60.00% | **88.89%** | 63.64% | 55.56% | 57.89% | 57.14% |
| 上涨 | 开仓次数 | 15 | 9 | 11 | 18 | 19 | 7 |
| **下跌** | 平均收益率 | -0.05% | -0.21% | **6.10%** | -2.09% | -3.16% | -8.34% |
| 下跌 | 胜率 | 40.00% | 46.15% | 71.43% | 37.50% | 40.00% | 23.08% |
| 下跌 | 开仓次数 | 15 | 13 | 7 | 16 | 15 | 13 |

**四大类行业平均每次开仓表现（表 4–5）**

| 趋势状态 | 指标 | 周期型 (11) | 消费型 (9) | 成长型 (5) | 金融型 (2) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **上涨** | 平均收益率 | 2.03% | 0.42% | -2.90% | **4.05%** |
| 上涨 | 胜率 | 57.14% | 57.14% | 44.44% | **72.73%** |
| 上涨 | 开仓次数 | 63 | 63 | 27 | 11 |
| **下跌** | 平均收益率 | 0.46% | 3.10% | -2.92% | -1.88% |
| 下跌 | 胜率 | 50.00% | 57.14% | 36.67% | 44.44% |
| 下跌 | 开仓次数 | 68 | 63 | 30 | 9 |

- **核心规律与风险提示**：
  1. **样本极少**：上证 50 上涨仅开仓 **9 次**，其中 **2014 年单次开仓贡献 `42.38%`**（表 7）、2007 年 2 次贡献 `17.46%`；金融型上涨仅 11 次（2014 年 1 次 `37.87%`，表 21）——高均收益高度依赖极端牛市年份！
  2. **非对称性**：下跌趋势受卖空限制及涨跌调和平均数不对称（图 6 仅短期有效）影响，持续性远弱于上涨趋势。
  3. **市值与纯度**：高市值（信息透明、特质信息少）且风格纯度高（上证 50、沪深 300、金融）显著优于风格混杂（上证综指）或高波动成长型行业。
  4. **原文印刷错误**：表 24 重复打印了 `2008` 列；表 25（p.18）表头误将“下跌时”印作“上涨时”。

### 2.4 QuantsPlaybook 配套代码逐行审计（严重 Bug 清单）
`py/羊群效应.ipynb`（2014.01–2019.08）存在 **7 处致命/严重实现错误**，其输出回测指标**完全无效**：

1. **【致命】Cell 9 `get_factor` 回归维度彻底写反**：原文应为 22 日滚动**时序**带截距 OLS 回归 $\text{CSAD}_t = \alpha + \beta_1|R_{m,t}|+\beta_2 R_{m,t}^2$；但代码把**单个常数** $\text{CSAD}_i$ 广播成 $N\times 1$ 向量，对**当日单只成分股的 22 日收益率** $(|R_k|, R_k^2)$ 做**无截距截面回归**，数学上完全荒谬！
2. **【致命】Cell 9 全局变量硬编码污染**：`get_factor(dic, ...)` 内部硬编码引用外部变量 `hs300_datas['close'].index`，导致调用其他指数时日期范围错误。
3. **【致命】Cell 9 `smb` 代理变量错误**：用个股自身流通市值 21 日涨跌幅 `smb_df.pct_change(interval-1)` 减指数涨幅来构造 `csad_smb`，完全不是 Fama-French SMB 因子收益率！
4. **【严重】缺失统计显著性检验与分母 bug**：① 代码仅判断 `beta < 0`（而非 `t-stat` / `p-value < 0.05`），极大放大噪声信号；② `np.count_nonzero(ret_diff_arr, axis=1)` 在 NumPy 中会把 **`NaN` 计为非零**，导致 $\text{CSAD}$ 分母严重偏大；③ 行业部分 Cell 131 使用 `np.linalg.lstsq` **漏掉截距项 $\alpha$**，且窗口为 21 天（滞后 1 天）而非报告的 22 天含当日。
5. **【严重】Cell 13 `threshold_analysis` 全样本前视偏差**：用整个回测期的 `df[threshold_col].rank(ascending=False)` 划分分位数阈值，严重引入未来信息。
6. **【中等】回测规则与成本偏离**：零交易费用（报告设双边 0.3%）；`back_test` 重复信号时重置 `count = 1` 延长持有（报告要求“持有期不重复开仓”）；年化指数硬编码 `240 / (len - 5)`。
7. **【轻微】报告未报告项**：报告本身未报告完整年化收益、夏普、最大回撤（仅按单次交易均收益/胜率统计），且未给出 $\beta_2$ 的精确显著性水平与 t 值阈值。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)
- **适用性**：`native`（无参数行为择时/拥挤度辅助因子）。
- **落地建议**：
  1. **绝对禁止复用 QuantsPlaybook 原代码**！必须按正统时序 OLS（含截距项 $\alpha$、`statsmodels` 计算 Newey-West/OLS $t$ 值）重实现；
  2. 鉴于 22 日滚动样本极少（$n=22, k=3$，自由度仅 19，OLS 二次项 $t$ 检验功效偏低且易受单日暴涨暴跌主导），实盘建议**扩充至 60 日或改用 5 分钟/15 分钟高频条构建日内 CSAD**，样本量提升数十倍，回归 $t$ 统计量更稳健！
  3. 用作**大盘/高纯度 ETF（如 50ETF、300ETF、证券/银行 ETF）的上涨趋势右侧确认过滤器**，避免在下跌期直接裸空。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)
- **股指期货 (`direct`)**：将上证 50 / 沪深 300 成分股计算的 $\beta_2$ 及其 $t$ 值作为 IH / IF 的中低频趋势增强信号（或期指展期择时过滤），需严格补齐手续费与样本外验证。
- **商品期货 (`adapt_needed`)**：可迁移至**板块级羊群效应**——如计算“黑色链（RB/HC/I/J/JM）”、“有色板块”或“能化板块”内部主力合约相对板块等权/成交加权指数的 `CSAD_sector`，捕捉龙头合约突破引发的板块共振强趋势（尤其适合日线或 15m/60m 分钟级 CTA 趋势过滤器）。
- **国债期货 (`not_applicable`)**：合约品种极少（TS/TF/T/TL 仅 4 券），截面离散度无统计意义。
- **可用 500ms 五档快照近似替代 L3**：若升频至分钟/日内频段，完全可由日内 bar 或 **500ms midprice 收益**直接计算 `CSAD` 并滚动回归，无需 L3 逐笔数据。
- **依赖逐笔委托无法直接复现**：无此限制。

### 3.3 高频做市/执行 (`hft_maker`)
- **适用性**：`adapt_needed`（概念映射）。在多相关品种/ETF 与篮子成分股做市中，高频版 `CSAD_t`（相关资产收益率相对篮子均值的绝对离散度）突然收窄配合篮子价格加速时，意味着**跨品种同步冲击 / 羊群扫盘**正在发生，常规均值回归配对假设失效，做市商应**降低跨品种对冲延迟容忍度、放宽双边报价价差并偏向顺势库存保护**。

### 3.4 可直接落地的候选因子/信号表达式清单
1. `CSAD_t = mean_valid(|R_{i,t} - R_{m,t}|)`（必须用 `np.nanmean`，严禁 `count_nonzero`！）
2. `CCK_OLS(W=22 or 60): CSAD_t = alpha + beta1 * |R_{m,t}| + beta2 * R_{m,t}^2 + eps_t`（**含截距项的时序回归**；改进版 $R_{m,t}$ 取全 A 流通市值加权收益率）
3. `Herding_Long_Signal = (t_stat(beta2) < -t_crit) and (mean(R_idx[t-W+1:t]) > 0)`（持有 $W$ 日不重复开仓；上涨端优先应用于高市值/高纯度指数与金融板块）
4. *期货板块迁移表达式*：`CSAD_sector_t = nanmean(|r_{c,t} - r_{sector,t}|)`，对 `r_{sector}` 做带截距滚动 OLS 取 `t_stat(beta2)` 作为趋势强度门控
