---
schema_version: '2.0'
doc_id: gh_qp_gfzq_cgo_disposition_2017
title: 资本利得突出量 CGO 与风险偏好——行为金融因子研究之一
source_type: broker_pdf
institution: 广发证券
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: 行为金融因子研究之一
authors:
- 严佳炜
report_date: '2017-07-07'
year: '2017'
publish_date: '2017-07-07'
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
- futures_index
- convertible_bond
migration_matrix:
  cn_equity: native
  futures_commodity: adapt_needed
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- earnings_pead_analyst
economic_l1:
- behavioral_crowding
- expectations_events
- volatility_higher_moments
economic_l2:
- disposition_cgo_salience
- earnings_surprise_pead
- range_amplitude
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
- fundamental_pit
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
- statistical_econometric
- event_study
kb_status: tier1_verified
external_report_ids:
- '3739511'
- '3742105'
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2017/广发证券/2017-07-07_gfzq_cgo_disposition_effect.md
abstract: 广发证券基于前景理论与处置效应，对 Grinblatt (2005) 资本利得突出量 CGO 进行 A 股日频化改造：用过去 100 日日均成交价按日换手率衰减加权得到参考价格 RP，进而定义 CGO=(Close_{t-1}-RP_t)/RP_t。2007-05 至 2017-03 实证显示 CGO 周度/月度 IC 均值为 -0.0553 (t=-6.94) / -0.0633 (t=-4.01)，中证 500 内低 CGO 行业中性组合扣费后年化超额 18.90%（摘要写 18.99%）、IR 1.98、Sortino 1.91；以 CGO=0 分层后高 CGO 选低 15 日振幅、低 CGO 选小市值，中证 500 年化超额 14.70%、IR 1.98。代码另附国信证券（2019）SUE×CGO 盈余漂移复现。审计发现 calc_amplitude 误用 expanding(high)、get_spread_ret 分位错用 0.25、SUE0 漏期、Fama-MacBeth .iloc[1:] 切掉 CGO_20 本身、成分股前视偏差等多处 Bug。
---

# 资本利得突出量 CGO 与风险偏好——行为金融因子研究之一

## 1. 元数据与来源说明

| 字段 | 内容 |
| :--- | :--- |
| 报告标题 | 资本利得突出量 CGO 与风险偏好——行为金融因子研究之一 |
| 作者 | 严佳炜（S0260514110001） |
| 机构 | 广发证券（发展研究中心） |
| 发布日期 | 2017-07-07（研报回测区间：2007-05 至 2017-03） |
| 外部报告 ID | `3739511`、`3742105`（`kb.sqlite` 既有对应记录 `rpt_3739511` [2017-07-07] 与 `rpt_3742105` [2017-06-03]；同系列后续研究见 `gh_qp_chip_distribution` 及 `rpt_3671186`、`rpt_6912994`） |
| 来源仓库 | `hugo2046/QuantsPlaybook`（`commit: 3906182`） |
| PDF 路径 | `track_b/QuantsPlaybook/B-因子构建类/处置效应因子/20170707-广发证券-行为金融因子研究之一：资本利得突出量CGO与风险偏好.pdf`（21 页，已通过 `read_file` 图像渲染核验 p.5–7 全部公式与表 1） |
| 关联代码 | `py/资本利得突出量CGO与风险偏好_重置.ipynb`（80 cells；**Cell 50–79 合并复现了同目录国信证券 `20190531`《处置效应与新增信息参与定价的反应迟滞》**）、`py/BuildPeriodicDate.py` |
| 核验状态 | `tier1_chart_verified`（完整提取 PDF 文本、渲染核验 p.5–7 图像公式，并逐行审计 `.ipynb` / `.py` 及 HTML 输出表） |

## 2. 核心逻辑、精确公式与实现口径

### 2.1 前景理论价值函数与 RP / CGO 精确定义（已图像核验 p.5–7）

Kahneman & Tversky 前景理论价值函数（盈利区凹函数风险厌恶、亏损区凸函数风险偏好）：
$$v(x) = \begin{cases} x^\alpha, & x \ge 0 \\ -\lambda (-x)^\beta, & x < 0 \end{cases}, \quad 0 < \alpha, \beta < 1$$

将 Grinblatt (2005) 美股 260 周窗口缩短为 A 股 **100 个交易日**，以日换手率 $V_{t-n}$ 衰减加权日成交均价 $P_{t-n}$（前复权）构造**参考价格（RP）**与**资本利得突出量（CGO）**：
$$RP_t = \frac{1}{k} \sum_{n=1}^{100} \left( V_{t-n} \prod_{s=1}^{n-1} (1 - V_{t-n+s}) \right) P_{t-n}, \qquad k = \sum_{n=1}^{100} V_{t-n} \prod_{s=1}^{n-1} (1 - V_{t-n+s})$$
$$CGO_t = \frac{P_{\text{close}, t-1} - RP_t}{RP_t}$$

**表 1 手算基准（p.7 核验）**：4 日窗口 `avg=[51, 52, 49, 48]`、`turnover=[0.01, 0.005, 0.08, 0.02]`、`close_{t-1}=50` → 归一化权重 `[8.02%, 4.03%, 70.08%, 17.87%]` → $RP_t = 49.10$ → $CGO_t = +1.83\%$。

### 2.2 单因子 IC 与分档/行业中性实证（2007-05 至 2017-03，周度换仓）

- **中证 800 CGO 截面 IC（表 2）**：
  - 周度：IC 均值 **-0.0553**、Std 0.1788、Max +0.5543、Min -0.6120、负 IC 占比 62.7%、**t = -6.94**；
  - 月度：IC 均值 **-0.0633**、Std 0.1648、Max +0.3237、Min -0.5379、负 IC 占比 64.2%、**t = -4.01**。
- **传统因子相关性（表 5）**：PE `2.92%`、5日反转 `31.33%`、SIZE `24.42%`、15日换手率 `16.33%`、15日振幅 `33.27%`。
- **低 CGO（Q1）多头对冲基准（表 3，剔除 ST，表 4 扣费假设见分层 0.3%）**：

| 股票池与加权方式 | 年化超额（费前 / 扣费） | 最大回撤（费前 / 扣费） | 信息比率（费前 / 扣费） | Sortino（费前 / 扣费） | 年化波动（费前 / 扣费） | 年换手率 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 中证 800 等权 | 23.92% / 18.61% | -26.38% / -27.12% | 1.438 / 1.162 | 1.176 / 0.918 | 15.83% / 15.80% | 14.63x |
| 中证 800 行业中性 | 25.77% / 19.92% | -22.16% / -23.03% | 1.579 / 1.267 | 1.285 / 0.993 | 15.31% / 15.29% | 15.91x |
| 中证 500 等权 | 23.35% / 17.81% | -10.33% / -11.64% | 2.052 / 1.619 | 1.988 / 1.478 | 10.53% / 10.49% | 15.36x |
| **中证 500 行业中性** | **24.99% / 18.90%** | **-7.13% / -8.60%** | **2.528 / 1.977** | **2.636 / 1.905** | **9.02% / 8.99%** | **16.68x** |

> **PDF 内部勘误**：摘要写 `18.99%` 而表 3/表 4 为 `18.90%`；**表 7（声称中证 500）数字与表 6（中证 800）完全字节级重复（复制粘贴错误）**；表 8 将 Sortino（扣费）误格式化为百分数 `181.86%`（摘要与逻辑上为比率 `1.82`）。

### 2.3 基于 CGO=0 的风险偏好分层选股策略（表 6–9）

按 $\lambda = 0$ 将中证 500 股票分为高 CGO（浮盈、风险厌恶）与低 CGO（浮亏、风险追求）两组，用 $IC_{\text{spread}} = IC_{\text{high}} - IC_{\text{low}}$ 筛选：
- **高 CGO 组**：选 **15 日振幅最低**的 1/5 档（周度 IC：高组 `-5.03%` vs 低组 `-0.66%`）；
- **低 CGO 组**：选 **市值最小**的 1/5 档（周度 IC：低组 `-3.81%` vs 高组 `-1.50%`）。
- 合并等权（约 100 只，周度换仓，双边成本 0.3%），**表 8 整体年化（2007-05 至 2017-03）**：费前超额 **19.27%**（IR 2.53、回撤 -5.46%）、**扣费超额 14.70%**（IR 1.98、Sortino 1.82、回撤 -7.73%、换手 13.04x），显著优于单用 15 日振幅（6.99%）或接近单用市值（17.59%，回撤 -8.48%）。$\lambda \in [0, 0.08]$ 参数高原稳定（图 22）。

### 2.4 QuantsPlaybook 代码审计（含国信 2019 附录复现）

笔记本核验区间：`2010-01-01` 至 `2020-11-30`（中证 800 池）。**核心权重函数 `calc_turnover_weight`（Cell 4）与表 1 精确吻合**（经 Python 实算 `[8.02%, 4.03%, 70.08%, 17.88%]`, `RP=49.1025`, `CGO=1.83%`）；单因子 5 日 Rank IC 均值 **-0.033**、IR -0.180、t = -9.272（Cell 25）。**审计发现 13 项缺陷：**

1. **振幅计算双重 Bug（Cell 31 `calc_amplitude`）**：`(df['high'].expanding(N).max() - df['high'].expanding(N).min()) / df['close']` —— 误用 **`expanding`**（全历史累计）而非 `rolling(15)`，且下限误用 **`high.min()`** 而非 `low.min()`！
2. **分位阈值错位（Cell 48 `get_spread_ret`）**：注释与 PDF 均为 `1/5` 分位（`0.20`），代码却写 `.quantile(0.25)`（1/4 分位）。
3. **高低因子描述反转与负 PE 未剔除（Cell 47 & 49）**：Cell 47 文字写“高 CGO 低 PE、低 CGO 低 ZF_15”，Cell 49 实际传参 `h_factor='ZF_15', l_factor='pe_ratio'`；且亏损股负 `pe_ratio` 未过滤会被排在最低估值组优先买入。
4. **成分股前视偏差（Cell 6 `prepare_data`）**：`stocks = get_index_stocks(symbol, date=e)` 用半年区间**结束日 `e`** 获取成分股，引入前视偏差；Cell 49 用 **HS300** 作 **CSI800** 策略基准。
5. **换手率未裁剪 `[0, 1]`（Cell 4 `calc_turnover_weight`）**：新股/题材股单日 `turnover_ratio > 100%` 时，`1 - turnover < 0` 导致权重出现负值（实算 `turn=1.05` 时最远端权重变为 `-0.0045`）。
6. **收盘价对齐差异与命名错误（Cell 6 & 8）**：PDF 用 $P_{\text{close}, t-1}$，代码用当日 $P_{\text{close}, t}$（Cell 22 另通过 `pricing.shift(-1)` 后移一日补救）；`RP_100` 类 `name` 误复制为 `'CGO_100'`；`CGO_20` 文档误写 60 日。
7. **索引切片错位（Cell 31 `query_other_factor`）**：用 `technical_factor.index.levels[0][28:]` 切片未保证排序且复用于 `valuation_df`。
8. **Markdown 公式笔误（Cell 1）**：写为 $V_{t-n-s}$（已通过 PDF p.6 图像确认原报告为正确的 $V_{t-n+s}$）。
9. **国信附录 `SUE0` 漏期与除零（Cell 52）**：`df.iloc[:, 1:-4] - df.iloc[:, 5:]` 仅取 3 期同比差（漏掉第 4 期 `t-4` vs `t-8`），`fillna(0)` 污染且无 `/ epsilon` 防零保护。
10. **Fama-MacBeth `.iloc[1:]` 误删 `CGO_20`（Cell 59–60）**：先 `.reindex(['CGO_20', ...])` 再 `.iloc[1:]`，**直接把核心解释变量 `CGO_20` 从整张回归表中切掉了！** 同时 `fama_macbeth_regr`（Cell 53）计算 Newey-West 带宽用面板总行数 `len(self.y)` 而非期数 `nobs`（严重过度平滑），`pvalues` 自由度也误用面板行数。
11. **未定义变量与跨期池化（Cell 60 & 62）**：Cell 60 引用 `df.shape[1]`；Cell 62 引用未定义变量 `test_data` 且 `pd.qcut` 未按 `time` 分组。
12. **RCGO 回归缺截距项与前缀重复（Cell 68/72/77）**：`calc_rcgo` 的 `lstsq` 未加常数项；Cell 68/77 输出 `B_A_long` 双前缀。HTML 实测表：A 组（高 SUE+高 CGO vs 低 SUE+低 CGO）月均超额 `0.88% (t=1.881)`，B 组 `-0.84% (t=-2.020)`；`RCGO` 下 A 组 `0.76% (t=1.742)`，B 组 **`-1.23% (t=-3.001)`**。
13. **对数复利边界（Cell 49/66/78）**：`np.exp(np.log1p(r).cumsum())` 在单期亏损 ≤ -100% 时崩溃（常规股多头区间安全，空头极端行情需改 `(1+r).cumprod()`）。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：CGO 与其正交残差 RCGO 是 A 股经典、逻辑扎实的原生行为金融因子，**建议修复 `turnover = clip(turnover, 0, 1)`、`t-1` 收盘对齐及振幅 `rolling` 公式后直接入库**。实操中需注意：原始 CGO 与反转/振幅/市值相关性约 24%–33%（表 5），叠加反转或 Barra 风险模型后需检查残差 IC；周频换手约 15–17x（双边年化），建议在月频或中证 500/1000 指数增强中作为软权重或与 SUE/业绩超预期做交互项（`RCGO × SUE`）。另注意与已入库 `gh_qp_chip_distribution`（广发 2023 CYQ/ARC 筹码体系）高度同源，避免因子共线性重复计权。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：**`futures_index` 可直接迁移**（用日内或日频 VWAP 与 `vol/open_interest` 替代换手率）；**`futures_commodity` / `futures_treasury` 需适配（`adapt_needed`）**——用 **成交量 / 持仓量（`volume / open_interest`）** 作为换手率代理 $V_t$（截断于 `[0, 1]`）计算品种级参考成本 `RP_t` 与 `CGO_t`，但期货存在主力换月跳空，必须使用后复权/展期调整连续价格并按主力合约周期缩短窗口（如 20–60 日）。
  - **可用 500ms 五档快照近似替代 L3**：无必须依赖 L3 的部分；日内高频版可用 1m/5m bar 的主动成交量/总持仓计算短窗口 `CGO_intraday`。
  - **依赖逐笔委托无法直接复现**：无。
- **高频做市/执行 (`hft_maker`)**：不可直接作挂单Alpha，但可用于**状态过滤/趋势拥挤预警**：高 CGO 且放量骤降（报告图 6 描述的筹码成本快速上移）提示获利盘派发压力增大，可作为多头库存限额收缩或主动平仓触发器；深度负 CGO 且极度缩量惜售提示下行弹性大、反弹脆弱。
- **可直接落地的候选因子/信号表达式清单**：
  1. `cgo_100 = (delay(close, 1) - rp_100) / rp_100`（其中 `v = clip(turnover_ratio, 0, 1)`，用前复权 VWAP `amount/volume` 衰减加权）
  2. `rcgo_20 = cs_resid(cgo_20, [1, ret_375, log(mcap)])`（带截距横截面残差）
  3. `cgo_strat_zf_mv = where(cgo_100 > 0, -rank_pct(mean15((high-low)/delay(close,1))), -rank_pct(mcap))`（修复后分层信号）
  4. `cta_cgo_proxy = (close - decay_vwap(vwap, clip(vol/oi, 0, 1), N=40)) / decay_vwap(...)`（商品/股指期货迁移版）
