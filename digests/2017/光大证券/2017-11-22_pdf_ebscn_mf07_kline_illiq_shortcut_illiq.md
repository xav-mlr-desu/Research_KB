---
schema_version: '2.0'
doc_id: pdf_ebscn_mf07_kline_illiq
title: 基于K线最短路径构造的非流动性因子——多因子系列报告之七
source_type: broker_pdf
institution: 光大证券
institution_type: sellside_broker
source_channel: Quant-Report
series: 多因子系列报告之七
authors:
- 刘均伟
- 胡骥聪
report_date: '2017-11-22'
year: '2017'
publish_date: '2017-11-22'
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
- futures_treasury
- convertible_bond
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: direct
  options: unassessed
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- microcap_style
economic_l1:
- liquidity_microstructure
economic_l2:
- turnover_amihud_illiq
input_freq: intraday_multi_min
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- price_intraday_1m
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- '3987196'
source_url: https://github.com/QuantNi/Quant-Report
digest_rel_path: digests/2017/光大证券/2017-11-22_pdf_ebscn_mf07_kline_illiq_shortcut_illiq.md
abstract: 针对经典 Amihud（2002）非流动性因子因分子有向叠加（|Ret|）、分母无向叠加（Volume）导致日内震荡行情严重低估市场冲击的根本缺陷，提出用 K 线最短路径 ShortCut = 2*(High-Low)-|Open-Close| 替代收益绝对值，使分子分母统一为无向叠加，并借助 1小时/30分钟/15分钟/5分钟高频 K 线逼近完整价格路径。在 2010.02–2017.07 全 A 实证中，原始定义 5 分钟线 MA5 的 IR 随频率单调升至 0.570（高于经典 Amihud 的 0.484）；最终选取“日内先求和再作比、无日间平滑”的 TS 非流动性因子，IC 均值达 6.5%、IR 达 0.72，月度行业内五分组多空年化 17.3%（夏普 1.405），剔除市值/换手/动量/波动后 IC 仍达 3.5%（IR 0.39，多空年化 5.52%）。
---

# 基于K线最短路径构造的非流动性因子——多因子系列报告之七

## 1. 元数据与来源说明

- **报告标题**：基于 K 线最短路径构造的非流动性因子——多因子系列报告之七
- **作者**：刘均伟（S0930517040001）、胡骥聪（联系人）
- **发布机构**：光大证券研究所（金融工程团队）
- **发布日期**：2017-11-22
- **外部报告编号**：`3987196`
- **原始来源**：[Quant-Report GitHub](https://github.com/QuantNi/Quant-Report) / 本地归档 `20171122-光大证券-多因子系列报告之七：基于K线最短路径构造的非流动性因子.pdf`（共 25 页）
- **核验方式**：全文 `pdftotext -layout` 提取，并对第 8、9、14、15、16、19、20 页数学公式与回测图表通过 PDF 页面图像逐式核验。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 经典 Amihud 非流动性的理论缺陷（第 1 节，Eq.1–3）

经典 Amihud (JFM 2002) 非流动性因子定义如下（方向 `+1`，流动性越差风险溢价越高）：

$$ILLIQ_t = \frac{1}{d}\sum_{i=1}^{d} \left(\frac{|Ret|}{Volume}\right)_{t-i} \tag{1}$$

报告剖析其核心缺陷在于**叠加方式不一致**：分子收益率是上涨与下跌价格变动的**有向叠加**（相互抵消），而分母成交量是**无向叠加**（单调累加）。当股票出现日内宽幅震荡（开盘≈收盘）时，$|Ret| \approx 0$ 而成交量正常，经典定义会**严重低估市场冲击与非流动性**（文中以平安银行 2017/9/21 单边上涨 vs 9/22 日内震荡为例：9/21 经典非流动性虚高为 9/22 的约 8 倍）。

### 2.2 统一叠加方式与 K 线最短路径（第 2 节，Eq.4–10）

作者先否定“分子分母全改有向叠加”的方案（即 $Ret / SignedVolume$，Eq.4–5）：震荡日中 $SignedVolume$ 与 $Ret$ 符号可能相反，且 $SignedVolume \to 0$ 时比值极度不稳定。

最终选择**全改无向叠加**：价格经历的完整路径长度为 $\sum PriceChange_{Rise} + \sum PriceChange_{Fall}$（Eq.6）。在仅给定 OHLC 的单根 K 线上，所能确定的完整路径下界（**最短路径**）为：

$$ShortCut = 2 \cdot (High - Low) - |Open - Close| \tag{7}$$

- **日频 K 线最短路径非流动性（Eq.8）**：以当日成交额 $Value$ 替代成交量作为分母：
  $$ILLIQ_t = \frac{1}{d}\sum_{i=1}^{d} \left(\frac{ShortCut}{Value}\right)_{t-i} \tag{8}$$

- **高频 K 线最短路径非流动性 — 原始定义（Eq.9，“日内作比后再求和”）**：将日线分解为 $p$ 根高频 K 线（如 1h / 30m / 15m / 5m），逼近完整路径：
  $$ILLIQ_t = \frac{1}{d}\sum_{i=1}^{d} \left(\sum_{j=1}^{p} \frac{ShortCut_j}{Value_j}\right)_{t-i} \tag{9}$$

- **高频 K 线最短路径非流动性 — 变形定义（Eq.10，“日内求和后再作比”）**：
  $$ILLIQ_t = \frac{1}{d}\sum_{i=1}^{d} \left(\frac{\sum_{j=1}^{p} ShortCut_j}{\sum_{j=1}^{p} Value_j}\right)_{t-i} \tag{10}$$
  当不作日间平滑（$d=1$，实盘或月度回测使用当月/当日聚合值，原文明确称“变形定义下未经移动平均处理的因子”）时，称为 **TS 非流动性因子（Transformed-Shortcut）**。

> **实现细节提示**：Eq.7 中 $ShortCut$ 为**绝对价格差**量纲（元），严格来说跨价格水平比较或用于股指/商品跨品种对比时，可将其除以 $Close$ 或 $Open$ 转为无量纲比例路径（原文 A 股测试中直接按 Eq.7–10 计算并做行业市值中性化与 $3\times MAD$ 去极值）。原文另在 3.2 节指出：“在每根 K 线至少包含 3 次交易的情况下，提高 K 线频率能持续逼近完整路径；受限于 1 分钟数据缺失，报告未实证 1 分钟线。”

### 2.3 回测框架与跨频率对比实证（第 3 节，表 1–4）

- **回测区间**：`2010.02.01–2017.07.31`；全 A（剔除 ST/PT、上市不满 1 年、停牌不可买入股票）；月度调仓；测试阶段做**行业与市值中性化**及 3 倍绝对中位数标准差去极值。
- **日频对比（表 1–2）**：日频下两者差距微弱（MA5 下经典 `IC 4.25% / IR 0.464` 反而略高于最短路径 `IC 3.96% / IR 0.412`；自然月下最短路径 `3.26% / 0.336` 略高于经典 `3.17% / 0.328`）。
- **高频对比（表 3–4，MA5 移动平均）**：随着 K 线频率提升，最短路径因子的 **IR 单调线性上升且 IC 标准差单调下降**，在 1 小时线即反超经典定义，至 5 分钟线差距显著拉开：

| K 线频率（MA5） | 最短路径 IC 均值 | 最短路径 IC 标准差 | 最短路径 IR | 经典 Amihud IC 均值 | 经典 Amihud IR |
|---|---:|---:|---:|---:|---:|
| 日线 | 3.96% | 0.0961 | 0.412 | 4.25% | 0.464 |
| 1 小时线 | 4.49% | 0.0946 | 0.474 | 4.12% | 0.451 |
| 30 分钟线 | 4.59% | 0.0940 | 0.488 | 4.19% | 0.459 |
| 15 分钟线 | **4.74%** | 0.0914 | 0.518 | 4.18% | 0.480 |
| **5 分钟线** | **4.72%** | **0.0827** | **0.570** | 3.77% | 0.484 |

- **加权移动平均 vs 简单移动平均（图 12–13）**：两者 IR 基本无差异，加权均线 IC 均值略微占优，正文后续统一用简单移动平均。
- **原始定义 vs 变形定义（图 14–15）**：变形定义（先求和再作比）IC 均值明显高于原始定义，但 IC 标准差更大导致 IR 略低于原始定义。

### 2.4 选股回测、交易成本与风格中性化残差测试（第 4 节，表 5–10）

**分组回测口径（表 5）**：月度调仓，行业内分 5 组，组内市值加权，多空检验未扣费。

**表 6 不同算法多空组合表现（2010.02.01–2017.07.31）**：

| 指标 | 原始定义（MA5） | 原始定义（无平均） | 变形定义（MA5） | **变形定义 TS（无平均）** |
|---|---:|---:|---:|---:|
| 年化收益 | 10.4% | 14.6% | 14.4% | **17.3%** |
| 累计收益 | 102.7% | 163.8% | 160.3% | **211.2%** |
| 年化波动率 | 12.3% | 12.1% | 12.4% | **11.8%** |
| 夏普比率 | 0.867 | 1.188 | 1.147 | **1.405** |
| 最大回撤 | -25.5% | -19.7% | -24.7% | -20.3% |

- **最终 TS 非流动性因子表现（表 7–8）**：IC 均值 **`6.5%`**、IR **`0.72`**。五分组单调性良好（组 1 至组 5 年化：`0.4% / 4.6% / 5.0% / 14.0% / 18.2%`）；最高组（组 5，约 600 只）年化 `18.2%`、波动 `24.8%`、夏普 `0.800`、最大回撤 `-48.3%`、月度换手率 `31.4%`；相对中证全指年化超额 **`12.5%`**、信息比 `1.464`、相对最大回撤 `8.35%`（仅 2017 年 1–7 月大盘蓝筹行情跑输 `-7.94%`）。
- **前 100 支精选组合与交易成本（表 9）**：扣双边千分之六成本后，等权组合年化收益从 `20.29%` 降至 **`13.20%`**（夏普 `0.651`，2017 年 `-31.06%`）；市值加权组合年化收益从 `16.84%` 降至 **`9.85%`**（波动 `21.31%`，夏普 `0.548`，2017 年 `+10.79%`）。
  > **原件排版勘误提示**：表 9 右侧市值加权组合列标题误印为“相对收益率/相对波动率/信息比率/相对回撤”，对照正文与图 21，其数值（`9.85% / 21.31% / 0.548 / 44.34%`）实为市值加权组合的“年化收益率/年化波动率/夏普比率/最大回撤”；正文第 19 页“图 19”应指图 22。
- **相关性与正交残差测试（图 22，Eq.11，表 10）**：TS 因子历史 IC 与 `VSTD`（`-0.55`）和 `Ln_MC`（`-0.34`）强相关，与换手/动量/波动相关约 `0.10–0.15`。进一步用横截面回归剔除市值、动量、换手、波动（Eq.11，保留同类流动性指标 VSTD）后：
  - 残差 IC 均值 **`3.5%`**、IR **`0.39`**；
  - 多空年化降至 `5.52%`（波动 `11.76%`、夏普 `0.52`、最大回撤 `25.95%`）；
  - 最高组年化 `10.14%`（相对中证全指超额 **`5.80%`**、IR `1.085`、相对回撤 `19.32%`），证实具备独立增量 Alpha。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)

- **原生适用（`native`）**：该因子**仅需 5 分钟或 1 分钟 OHLCV**，无 L2/L3 门槛，计算极简且经济含义清晰。
- **实盘注意点**：① 因子天然暴露小市值与低流动性（与 `Ln_MC` 相关 `-0.34`，2017 年风格切换时等权前 100 组合回撤 `-31.06%`），**必须与市值、换手、波动率正交**或以小权重并入多因子模型；② 无平滑版本月换手率 `31.4%`（前 100 只更高），实际容量受制于冲击成本，可结合 MA5 平滑（换手降至 ~`20%`）；③ 建议将 $ShortCut$ 除以开盘价/收盘价做价格量纲归一化，或用 $1/\text{Price}$ 加权，避免高价股偏差（注：分母 `Value` 已含价格×数量，因此 `ShortCut / Value` 与 `ret_path / turnover` 不同，实际自带 $1/\text{Volume}$ 的量纲特征，做全市场截面前必须明确量纲口径）。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)

按数据可得性严格区分三层落地边界：

1. **可直接用于分钟/日频 CTA（`direct`）**：
   - **全部 4 个版本（日频、高频原始 Eq.9、高频变形 MA5、TS Eq.10）均可直接用于商品、股指、国债期货**！它们仅依赖常规分钟 OHLC 与成交额，彻底免除 L2/L3 限制。
   - **跨品种标准化修正**：期货各品种报价单位与合约乘数差异巨大，跨品种截面使用前务必改为**无量纲版本**：
     $$\text{RelativeShortCut}_j = \frac{2(H_j - L_j) - |O_j - C_j|}{O_j}, \quad \text{TS\_ILLIQ\_REL} = \frac{\sum_j \text{RelativeShortCut}_j}{\sum_j \text{Value}_j}$$
   - **CTA 策略映射**：可作为① **品种流动性风险过滤器**（剔除近端 TS_ILLIQ 飙升、冲击成本过高的冷门合约）；② **微观波动率/震荡压缩指标**（`ShortCut / (|O-C| + eps)` 越高表明日内反复扫损严重，趋势策略应降仓或切换至均值回归）；③ 配合 1 分钟线用于分钟级动量突破的“阻力质量”刻画（单位成交额推升的有效路径越长，说明上方挂单越薄、突破越流畅）。
2. **可用 500ms 五档快照近似替代 L3**：无需近似，原生分钟线即可覆盖；若进一步下钻到 500ms 快照，可将每 1 秒或每 500ms 切片视为极短 K 线累计真实成交价格路径长度 $\sum |\Delta P_k|$，直接逼近理论 Eq.6 完整路径，无需再用 OHLC 最短路径下界估计。
3. **依赖逐笔委托/单号无法直接复现**：无任何部分依赖 L3 逐笔委托。

### 3.3 高频做市/执行 (`hft_maker`)

- **状态变量映射**：`TS_ILLIQ` 实为**无向版 Kyle's $\lambda$（单位成交额引发的绝对价格路径长度）**，是衡量当前盘口“脆弱度/价格弹性”的极佳高频状态变量。做市商可直接用滚动 1–5 分钟 `sum(|ΔP|) / sum(Value)` 估算瞬时市场冲击系数，无需等待成交后事后估算。
- **延迟与撤单控制**：当 `TS_ILLIQ` 骤升（小成交额即可引发大幅价格拉锯）时，意味着盘口深度变薄或做市流动性撤离，执行算法（VWAP/TWAP）应主动拆分母单、放缓参与率，避免市价单产生过大滑点。
- **库存控制映射**：在高 `TS_ILLIQ` 状态下应放大双边报价点差（按 Kyle's $\lambda$ 动态调节）并收紧最大库存上限，降低逆向选择与极端跳价风险。

### 3.4 可直接落地的候选因子/信号表达式清单

```text
# 1. 日频 K 线最短路径非流动性 (Eq.7-8, dir=+1, 纯日频 OHLCV)
SHORTCUT_DAY = (2 * (high - low) - abs(open - close)) / amount
SHORTCUT_DAILY_MA5 = ts_mean(SHORTCUT_DAY, 5)

# 2. 高频原始定义 (Eq.9: 日内先比后加, dir=+1, 5m/1m OHLCV)
SHORTCUT_HF_SUM_RATIO_MA5 = ts_mean(sum_intra((2 * (high_5m - low_5m) - abs(open_5m - close_5m)) / amount_5m), 5)

# 3. 高频变形定义 MA5 (Eq.10: 日内先加后比, dir=+1, 5m/1m OHLCV)
TS_ILLIQ_5M_MA5 = ts_mean(sum_intra(2 * (high_5m - low_5m) - abs(open_5m - close_5m)) / sum_intra(amount_5m), 5)

# 4. 最终 TS 非流动性因子 (无日间平滑, dir=+1, 5m/1m OHLCV)
TS_ILLIQ_5M = sum_intra(2 * (high_5m - low_5m) - abs(open_5m - close_5m)) / sum_intra(amount_5m)

# 5. 期货跨品种无量纲适配版 (建议 CTA / 流动性过滤使用)
TS_ILLIQ_REL_1M = sum_intra((2 * (high_1m - low_1m) - abs(open_1m - close_1m)) / open_1m) / sum_intra(amount_1m)
```
