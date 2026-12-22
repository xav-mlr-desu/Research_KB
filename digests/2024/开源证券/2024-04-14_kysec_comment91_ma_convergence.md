---
schema_version: '2.0'
doc_id: gh_qp_kysec_comment91_ma_convergence_2024
title: 形态识别：均线的收敛与发散——开源量化评论（91）（含 QuantsPlaybook 复现代码审计）
source_type: broker_pdf
institution: 开源证券
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: 开源量化评论
authors:
- 魏建榕
- 胡亮勇
report_date: '2024-04-14'
year: '2024'
publish_date: '2024-04-14'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- futures_commodity
- futures_index
- etf_lof
- convertible_bond
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: direct
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- technical_morphology
- index_enhancement
economic_l1:
- liquidity_microstructure
- volatility_higher_moments
economic_l2:
- turnover_amihud_illiq
- range_amplitude
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
- convex_portfolio_opt
kb_status: tier1_verified
external_report_ids:
- '5584581'
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2024/开源证券/2024-04-14_kysec_comment91_ma_convergence.md
abstract: 开源证券《开源量化评论（91）》将传统 K 线多周期均线粘合/发散形态（1/5/10/20/60/120 日 6 条均线的截面标准差取负对数 -log(1+std)）从个股择时升维为截面选股，并突破性地从价格（PCF）扩展至成交量（VCF）、价量双收敛（PVCF）、成交额（ACF）与换手率（TRCF）。全 A 股行业市值中性化月频测试（2012–2023）显示：纯价格 PCF 表现疲弱（RankIC 2.78%、年化 RankICIR 0.94）；VCF 升至 7.69%/3.56；PVCF 达 9.11%/2.94（多空年化 21.05%）；ACF 达 10.30%/3.57；换手率收敛 TRCF 登顶（RankIC 10.31%、年化 RankICIR 4.19，多空年化 29.15%、IR 3.19、最大回撤 -8.07%，且是唯一行业市值中性化后绩效显著提升的因子）。升至周频后 TRCF 年化 RankICIR 跃升至 6.56（多空年化 53.09%、IR 5.56），扣千三双边费后仍净增约 1.5%。同时揭示其与 Barra 流动性（-49%）和残差波动率（-43%）强负相关、在中小盘（国证 2000 RankIC 11.44%）远强于沪深 300（4.40%）。审计指出 QuantsPlaybook 复现采用 1 日持有期且未剔 ST/未中性化致指标与原研报显著分化，并检出 IR 未年化与 preprocess.winsorize Decimal 类型崩溃 Bug。
---

# 形态识别：均线的收敛与发散——开源量化评论（91）（含 QuantsPlaybook 复现代码审计）

## 1. 元数据与来源说明

- **报告标题**：形态识别：均线的收敛与发散——开源量化评论（91）（合并历史 `rpt_5584581`）
- **作者与机构**：魏建榕（S0790519120001）、胡亮勇（S0790522030001），开源证券研究所
- **发布日期**：`2024-04-14`
- **来源仓库**：`hugo2046/QuantsPlaybook`
- **本地路径**：
  - PDF：`raw_sources/github/track_b/QuantsPlaybook/B-因子构建类/开源证券-开源量化评论（91）：形态识别，均线的收敛与发散/docs/20240414-开源证券-开源量化评论（91）：形态识别，均线的收敛与发散.pdf`（21 页）
  - 代码：`FactorArithmetic/convergence_factor.py`、`notebook/均线的收敛与发散.ipynb`（48 cells）及 `src/{preprocess,data_provider,utils,analyzer/*}.py`
- **核验口径**：通读全部 21 页 PDF 及表 1–3，逐行审计 `convergence_factor.py`、`src/preprocess.py` 与 48 个 Notebook Cells。

---

## 2. 精确数学公式与五类收敛因子演进

### 2.1 通用多周期均线收敛因子定义

对任意日频量价序列 $X_t \in \{\text{AdjClose}_t, \text{Volume}_t, \text{Amount}_t, \text{Turnover}_t\}$，取当日值与 5/10/20/60/120 日移动均值组成 6 维向量 $(ma_1, ma_5, ma_{10}, ma_{20}, ma_{60}, ma_{120})$，以 6 条均线间样本标准差刻画发散度，取负对数使因子方向为正（越大表示越收敛）：
$$\text{Conv}(X)_t = -\ln\!\left(1 + \operatorname{std}\!\left(ma_1, ma_5, ma_{10}, ma_{20}, ma_{60}, ma_{120}\right)\right)$$
- **PCF（价格收敛）**：$X = \text{后复权收盘价}$，刻意保留量纲；价格收敛仅标识变盘前兆而无方向性；
- **VCF（成交量收敛）**：$X = \text{成交量}$，长短量能趋同刻画低关注度/阶段低位；
- **PVCF（价量双收敛）**：$\operatorname{ZScore}(\text{PCF}) + \operatorname{ZScore}(\text{VCF})$（两者时序截面相关均值为 **`-19%`**）；
- **ACF（成交额收敛）**：$X = \text{成交额}$，以价乘量隐式融合且保留绝对成交额量纲（偏向低关注度小额股）；
- **TRCF（换手率收敛）**：$X = \text{换手率}$，剔除股价与股本绝对量纲，且在 A 股大市值天然低换手背景下，**成为 5 个因子中唯一经行业市值中性化后绩效显著提升的因子**。

---

## 3. 研报核心实证结果（全 A 股，`2012-01-01 ~ 2023-12-31`，剔除 ST/次新<1 年/停牌，默认行业市值中性化）

### 3.1 五大收敛因子横向对比（月频 5 分组）

| 因子 | RankIC 均值 | 年化 RankICIR | 多空年化 | 多空 IR | 最大回撤 | 关键结构特征 |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `PCF`（价格收敛） | `2.78%` | `0.94` | `未报告` | `未报告` | `未报告` | 非严格单调，仅空头发散组稳定跑输 |
| `VCF`（成交量收敛） | `7.69%` | `3.56` | `未报告` | `未报告` | `未报告` | 严格单调，2021 后多空波动放大 |
| `PVCF`（价量双收敛） | `9.11%` | `2.94` | `21.05%` | `1.95` | `-10.77%` | 5 组 `-1.95%→20.84%`，基准超额 `7.85%`（IR `1.60`），多头贡献 `37%` |
| `ACF`（成交额收敛） | `10.30%` | `3.57` | `未报告` | `未报告` | `未报告` | 严格单调，含显著低成交额/小市值倾斜 |
| **`TRCF`（换手率收敛）** | **`10.31%`** | **`4.19`** | **`29.15%`** | **`3.19`** | **`-8.07%`** | **唯一行业市值中性化后显著增强**；多头 `24.93%` / 空头 `-4.41%` / 胜率 `81.12%` |

### 3.2 TRCF 调仓频率、风格暴露、宽基指增与均线数量消融（表 2 & 表 3）

- **月频 vs 周频（表 2）**：
  - **月频**：RankIC `10.31%`，年化 RankICIR `4.19`，多头年化 `24.93%`，多空 `29.15%`（波动 `9.15%` / IR `3.19` / 回撤 `-8.07%` / 胜率 `81.12%`），基准对冲 `12.14%`（IR `3.04` / 回撤 `-2.07%`），月均单边换手约 `43%`（年双边约 `10×`，千三费率损 `~3%`）。
  - **周频**：RankIC `7.87%`，年化 RankICIR 飙升至 **`6.56`**，多头年化 `34.19%`，多空 **`53.09%`**（波动 `9.55%` / IR **`5.56`** / 回撤 `-5.71%` / 胜率 `74.74%`），基准对冲 `18.68%`（IR `2.70` / 回撤 `-12.74%`），周均换手 `26%`（年双边约 `26×`，千三费损 `~8%`，相对月频多损 `5%` 但超额多增 `6.5%`，净增约 `1.5%`）。
- **Barra 关联与宽基衰减风险**：
  - TRCF 与 Barra **Liquidity（`-49%`）** 和 **Residual Volatility（`-43%`）** 呈强负相关；**剔除完整 Barra 风格后绩效显著下滑，且近一年多空走平**，说明其本质高度依赖低换手低波动风险溢价。
  - **宽基指增**（放松 Barra 约束 `s_l=s_u=None`、行业 `±1%`、权重 `±1%`、成分占比 `≥80%`）：**国证 2000**（RankIC `11.44%`，年化 RankICIR `>4`）与中证 1000 稳健领先；**沪深 300**（RankIC 仅 `4.40%`）近一年明显衰退，中证 500 波动大。
- **均线数量消融（表 3，57 种组合）**：均线从 2 条（`C2` 最佳 `(5,60)` IC `8.15%` / IR `3.85`）单调递增至 6 条全集 **`C6 (1,5,10,20,60,120)`** 达峰（`10.31% / 4.19`）。
- **PDF 内部勘误**：p.13 误将年化 RankICIR “4 以上”错印为 `"4%以上"`。

---

## 4. QuantsPlaybook 逐行代码审计

`FactorArithmetic/convergence_factor.py` 忠实实现了 `np.log(1 + np.std(ma_arrs, axis=2, ddof=1)) * -1`，但复现 Notebook 与工具模块存在 4 处重要偏差与缺陷：
1. **评估口径严重偏离原研报**：Notebook 改用 `2014–2023`、**1 日持有期**（`periods=(1,)`）、**10 分组**、**不剔除 ST/次新、不做行业市值中性化**，导致 PCF/VCF 相关性由原研报 `-19%` 变为 **`+0.1013`**，RankIC 全面缩水（PCF `2.3%`、VCF `3.8%`、PVCF `4.0%`、ACF `4.9%`），且未中性化下 `ACF` 反超 `TRCF`。
2. **IR 未年化（Cell 46 `plot_ic_ir_chart`）**：日频 IC 直接计算 `mean / std` 漏乘 $\sqrt{252}$。
3. **`src/preprocess.py` `winsorize` 类型崩溃 Bug（L104–118）**：指定 `range` 参数时将其转为 `Decimal`，后续在 `np.where(v < range_[0], ...)` 与 `float64` 数组比较会直接触发 `TypeError`；同时 `standardlize` 对含 `inf` 输入未先 `.copy()` 存在修改原对象风险。
4. **量纲与停牌缺失处理**：`np.std(..., axis=2)` 在 120 日内任一停牌 `NaN` 均导致整行缺失；未验证将 `std(ma)` 改为无量纲变异系数 `std(ma) / mean(ma)`（剥离绝对换手率水平暴露）后是否仍有独立 Alpha。

---

## 5. 跨资产迁移与工程化建议

- **A 股多因子 (`cn_equity`: `native`)**：`TRCF` 与 `ACF` 实现极简、零高频门槛，**但切勿直接视作纯粹正交 Alpha**——因与 Barra 流动性（`-49%`）/ 残差波动（`-43%`）高度共线，入库 `Ashare_LFT` 必须测试 **(a) 全 Barra 正交残差** 与 **(b) 变异系数版 `-log(1 + std(ma_turn)/mean(ma_turn))`**，区分“静态低换手暴露”与“换手率动态粘合变盘”各自贡献。
- **商品期货 / 股指期货 (`futures_commodity` / `futures_index`: `direct`)**：商品期货用 `turnover_proxy = volume / open_interest`（或 `log(amount)`）计算多周期均线收敛度 `TRCF`，直接刻画期货品种的“缩量低波横盘蓄势”状态，非常适合与突破趋势策略联动做开仓前过滤（低发散度蓄势后突破的赔率显著高于高位发散追涨）。
- **ETF / 可转债 (`etf_lof` / `convertible_bond`: `direct`)**：行业 ETF 与可转债（日换手率数据完备）可直接套用 `TRCF`（周频/双周频）避开高换手爆炒退潮品种。
