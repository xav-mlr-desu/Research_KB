---
schema_version: '2.0'
doc_id: gh_qp_ebscn_rsrs
title: 基于阻力支撑相对强度（RSRS）的市场择时与回顾改进（光大证券 2017–2019）
source_type: broker_pdf
institution: 光大证券
institution_type: sellside_broker
source_channel: github_quantsplaybook
series: 技术择时系列报告之一 / 技术指标系列报告之六
authors:
- 刘均伟
- 胡骥聪
- 周萧潇
report_date: '2019-11-17'
year: '2019'
publish_date: '2019-11-17'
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
digest_rel_path: digests/2019/光大证券/2019-11-17_gh_qp_ebscn_rsrs_rsrs_timing_review.md
abstract: 光大证券 RSRS 择时系列合集（2017-05-01 首篇提出阻力支撑相对强度回归斜率 β、标准分、R² 修正标准分与右偏标准分；2019-11-17 样本外回顾并提出基于收益波动率分位数指数钝化的钝化 RSRS 与成交额加权回归钝化 RSRS）。结合 QuantsPlaybook 两份复现 Notebook 完成公式与代码级核验，并评估其在 A 股、股指/商品期货 CTA 及高频做市状态过滤中的迁移路径。
---

# 基于阻力支撑相对强度（RSRS）的市场择时与回顾改进（光大证券 2017–2019）

## 1. 元数据与来源说明

- **报告标题**：
  - 主报告（2019）：《RSRS 择时：回顾与改进——技术指标系列报告之六》
  - 奠基报告（2017）：《基于阻力支撑相对强度（RSRS）的市场择时——技术择时系列报告之一》
  - 附带参考 PDF：《量化择时系列（1）：金融工程视角下的技术择时艺术》（中金公司，2021-01-21，刘均伟，见同批次 `gh_qp_gszq_qrs`）
- **作者与机构**：光大证券研究所金融工程团队 — 刘均伟（S0930517040001）、胡骥聪（S0930519060002，2019 报告第一作者）、周萧潇（2017 报告联系人）
- **发布日期**：2017-05-01（27 页）；2019-11-17（23 页）
- **开源复现仓库**：`https://github.com/hugo2046/QuantsPlaybook`（路径：`C-择时类/RSRS择时指标/`）
- **核验文件**：
  - PDF：`择时-20170501-光大证券-择时系列报告之一：基于阻力支撑相对强度（RSRS）的市场择时.pdf`
  - PDF：`20191117-光大证券-技术指标系列报告之六：RSRS择时~回顾与改进.pdf`
  - 代码：`py/RSRS.ipynb`、`py/RSRS改进.ipynb`

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 核心指标演进公式

1. **原始 RSRS 斜率**（过去 $N$ 日最高价对最低价 OLS 回归，$N=18$）：
   $$\text{High}_t = \alpha + \beta \cdot \text{Low}_t + \varepsilon_t, \qquad \text{RSRS}_t = \hat{\beta}_t$$
   经济学含义：$\hat{\beta}_t$ 度量最低价每变动 1 单位时最高价的响应幅度。$\hat{\beta}$ 越大，支撑相对阻力越强；反之阻力更强。

2. **标准分 RSRS**（滚动窗口 $M=600$ 日标准化）：
   $$Z_t = \frac{\hat{\beta}_t - \mu_M(\hat{\beta})}{\sigma_M(\hat{\beta})}$$

3. **修正标准分 RSRS**（以回归拟合优度 $R^2$ 惩罚弱线性关系噪音）：
   $$\text{RSRS}^{\text{mod}}_t = Z_t \cdot R_t^2$$

4. **右偏修正标准分 RSRS**（乘以斜率自身，强化极端高斜率时的右偏预测弹性）：
   $$\text{RSRS}^{\text{right}}_t = Z_t \cdot R_t^2 \cdot \hat{\beta}_t$$

5. **钝化 RSRS（2019 改进）**：引入收益波动率的历史分位数，在震荡/高波动无趋势阶段对 $R^2$ 施加强指数惩罚，将信号压向 0：
   $$\text{RSRS}^{\text{pass}}_t = Z_t \cdot R_t^{\,4 \cdot q_t}, \qquad q_t = \text{quantile}\!\left(\text{std}_N(r),\, M\right)$$
   > **公式核验**：2019 报告正文写为 $R^{4 \cdot q_t}$；`RSRS改进.ipynb` Cell 3 中 `params[1]` 实为 $R^2$，因此代码 `singal_df['标准分RSRS'] * params[1]**(2 * ret_quantile)` 与 $R^{4 \cdot q_t}$ 数学完全等价。

6. **成交额加权回归钝化 RSRS（2019 改进）**：以窗口内成交额占比为 WLS 权重：
   $$w_i = \frac{\text{Amount}_i}{\sum_{j=t-N}^{t-1} \text{Amount}_j}, \qquad \min_{\alpha,\beta} \sum_{i} w_i (\text{High}_i - \alpha - \beta \cdot \text{Low}_i)^2$$
   再对 $\hat{\beta}_{\text{WLS}}$ 计算 $M$ 日标准分与波动率分位数钝化：
   $$\text{RSRS}^{\text{wls\_pass}}_t = z_M(\hat{\beta}_{\text{WLS}, t}) \cdot R_{\text{WLS}, t}^{\,4 \cdot q_t}$$
   > **代码复现注记**：`RSRS改进.ipynb` 的 `_cal_wls` 函数实际传入的是 `price_df['volume']`（成交量）而非成交额（`money`），在期货与无拆分指数上近似一致，但在高价股/宽基权重迁移时应严格区分 `amount` 与 `volume`。

### 2.2 交易规则与附加过滤

- **基准开平仓规则**：指标上穿阈值 $S$（沪深 300 经典参数 $N=18, M=600, S=0.7$）做多开仓；下穿 $-S$ 平仓；介于 $[-S, S]$ 维持仓位。
- **2017 报告量价过滤**：
  - *价格趋势过滤*：发出买入信号时同时要求 $\text{MA}_{20, t} > \text{MA}_{20, t-3}$；
  - *量能相关性过滤*：买入/卖出信号触发时要求过去 10 日成交量与修正标准分相关系数为正。
- **无前视核验**：`RSRS改进.ipynb` 的 `_regression()` 使用切片 `[i-N:i]`（不含当日 $i$），`get_net_value()` 使用 `ret.shift(-1)` 对齐，但注意其 `_cal_risk_indicator()` 中夏普计算为 `(annual_ret - 0.03) / np.nanstd(strategy_cum, ddof=1)`（**复现代码 bug**：分母错用累计净值标准差而非年化收益波动率，报告引用时应以 PDF 原文统计为准）。

### 2.3 报告实证核心指标（原文直接核验）

| 策略 / 报告来源 | 标的与样本区间 | 交易次数 | 累计收益 | 年化收益 | 夏普比率 | 最大回撤 | 胜率(按次) | 盈亏比(按次) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 右偏标准分做多（2017 摘要/正文） | 沪深 300（2005/3–2017/3，零成本） | 39 | 1573.60% | 25.82% | 1.20 | -50.49% | 76.92% | 未报告 |
| 价格优化右偏标准分（2017 表 5） | 沪深 300（2005/3–2017/3，零成本） | 32 | 1971.05% | 28.19% | 1.56 | -22.31% | 78.13% | 未报告 |
| 价格优化右偏标准分（2017 摘要） | 上证 50（2005/3–2017/3，零成本） | 32 | 1432.36% | 24.84% | 1.42 | -18.37% | 未报告 | 未报告 |
| 价格优化右偏标准分（2017 摘要） | 中证 500（2005/3–2017/3，零成本） | 39 | 2898.93% | 32.39% | 1.58 | -26.21% | 未报告 | 未报告 |
| 原始 RSRS 样本外（2019 摘要/1.2.1） | 沪深 300（2017/3/31–2019/11/13） | 未报告 | 未报告 | 10.9% | 未报告 | -13.7% | 未报告 | 未报告 |
| 等权 RSRS 基准（2019 表 8/10/12） | 沪深 300（全样本至 2019/11） | 42 | 未报告 | 13.54% | 0.82 | -41.98% | 52.38% | 3.98 |
| 成交额加权回归 RSRS（2019 表 8） | 沪深 300 | 44 | 未报告 | 13.32% | 0.81 | -41.38% | 54.55% | 3.33 |
| 钝化 RSRS（2019 表 10） | 沪深 300 | 42 | 未报告 | 13.62% | 0.81 | -41.54% | 59.52% | 3.30 |
| 成交额加权钝化 RSRS（2019 表 12） | 沪深 300 | 35 | 未报告 | 未报告 | 0.73 | -41.54% | 65.71% | 2.23 |

*注*：2017 报告成本敏感性测试（价格优化右偏标准分，沪深 300）：零成本净值 19.71、双边 0.4% 净值 17.38、双边 0.6% 净值 16.32。同期基准沪深 300（2005/3–2017/3）总收益 350.94%；2017/3/31–2019/11/13 样本外沪深 300 年化收益 4.6%、最大回撤 32.5%。2019 报告表 9/表 11 给出的钝化最优参数为：沪深 300 `(18,700,0.7)`、上证综指 `(19,800,0.7)`、上证 50 `(16,700,0.3)`、中证 500 `(18,800,1.0)`、创业板 `(18,500,0.4)`；中证 500 与创业板指使用成交额加权钝化后效果明显优于大盘指数。

*注*：2017 报告正文还报告 RSRS 右偏标准分与未来 2 周（10 日）收益率的相关系数高达 75%；`RSRS.ipynb` 复现中与未来 10 日期望收益相关系数为 0.44~0.74（因区间与取样略有差异）。

---

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)
- **适用定位**：宽基指数择时、指数增强仓位/Beta 暴露调节器，以及 ETF 轮动（光大后续系列报告二/三即拓展至行业轮动与个股选股）。
- **落地要点**：在震荡市（如 2019 Q2–Q4）原始 RSRS 胜率显著下降，建议优先采用 **钝化 RSRS** 或叠加 **MA20 斜率过滤**；注意 2019 报告最优参数 `(N, M, S)` 在不同宽基间差异较大，实盘宜使用滚动动态阈值而非固定阈值。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)
- **可直接用于分钟/日频 CTA**：**原生/直接适用！** 股指期货（IF/IC/IH/IM）及高流动性商品期货（螺纹钢、铁矿石、铜、原油、豆粕等）均具备高质量 OHLCV 与成交额数据，无需 L3 逐笔数据即可在 **日频 / 15m / 60m K 线** 上直接计算全套 RSRS 指标族并做多空双向择时（上穿 $S$ 开多、下穿 $-S$ 开空，或用连续得分做波动率倒数加权仓位）。
  - *品种差异化建议*：大盘股指（IH/IF）偏向等权/钝化 RSRS；高波动弹性品种（IM/IC、黑色系、化工）更适合 **成交额加权钝化 RSRS**；国债期货（T/TF/TL）日内高低价差极小、受整数 tick 与久期跳档影响大，建议先对收益率或去息价格回归并改用较长 $N$（`adapt_needed`）。
- **可用 500ms 五档快照近似替代 L3**：本指标不依赖盘口逐笔，但若下沉至秒级/分钟级 CTA，可用 500ms 快照合成的 1m/5m Bar 高低价与区间成交额直接计算，无需 L3 近似。
- **依赖逐笔委托无法直接复现**：**无**。所有 RSRS 变体仅依赖 Bar 级 `high / low / close / amount`。

### 3.3 高频做市/执行 (`hft_maker`)
- **状态变量映射**：可将滚动短窗口（如最近 $N=18\sim 60$ 根 500ms/1s micro-bar）的 `high ~ low` 回归斜率 $\hat{\beta}$ 与 $R^2$ 作为 **盘口支撑-阻力失衡与趋势置信度状态变量**：
  - 当 $Z(\hat{\beta}) \cdot R^2 \gg S$ 时，下档支撑强于上档阻力，买盘承接扎实 → 做市商应 **主动上调 reservation price（skew 偏多）、加宽 ask 报价挂单距离或减少 ask 挂单量**，防止逆向选择被向上扫单；
  - 当 $R^2$ 极低或波动率分位数 $q_t$ 升高时，市场呈无序拉锯震荡 → 钝化值自然衰减，回归中性双边做市报价并维持严格库存回归（Avellaneda-Stoikov 库存惩罚项维持基准）。
- **延迟/撤单/库存控制**：RSRS 计算具有 $O(1)$ 滚动增量更新结构（仅维护 $\sum x, \sum y, \sum x^2, \sum y^2, \sum xy$），单次更新亚微秒级，适合放在行情回调热路径上作为 **非对称撤单触发器** 与 **执行算法（TWAP/VWAP）节奏倾斜因子**。

### 3.4 可直接落地的候选因子/信号表达式清单
1. `KB_gh_qp_ebscn_rsrs_01_RSRS_ZSCORE`：`zscore(ols_slope(high, low, 18), 600)`
2. `KB_gh_qp_ebscn_rsrs_02_RSRS_MODIFIED`：`zscore(ols_slope(high, low, 18), 600) * ols_r2(high, low, 18)`
3. `KB_gh_qp_ebscn_rsrs_03_RSRS_RIGHT_SKEW`：`zscore(ols_slope(high, low, 18), 600) * ols_r2(high, low, 18) * ols_slope(high, low, 18)`
4. `KB_gh_qp_ebscn_rsrs_04_RSRS_PASSIVATED`：`zscore(ols_slope(high, low, 18), 600) * pow(ols_r2(high, low, 18), 2 * ts_rank_pct(ts_std(ret, 18), 600))`
5. `KB_gh_qp_ebscn_rsrs_05_RSRS_WLS_PASSIVATED`：`zscore(wls_slope(high, low, amount, 18), 600) * pow(wls_r2(high, low, amount, 18), 2 * ts_rank_pct(ts_std(ret, 18), 600))`
