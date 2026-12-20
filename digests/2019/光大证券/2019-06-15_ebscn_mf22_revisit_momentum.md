---
schema_version: '2.0'
doc_id: gh_qp_ebscn_mf22_revisit_mom
title: 再论动量因子——多因子系列报告之二十二
source_type: broker_pdf
institution: 光大证券
institution_type: sellside_broker
source_channel: github_quantsplaybook
series: 多因子系列报告之二十二
authors:
- 周萧潇
- 刘均伟
report_date: '2019-06-15'
year: '2019'
publish_date: '2019-06-15'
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
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- index_enhancement
- cta_trend_momentum
economic_l1:
- reversal_mean_reversion
- momentum_trend
- liquidity_microstructure
economic_l2:
- short_term_reversal
- ts_momentum
- turnover_amihud_illiq
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- price_intraday_1m
- fundamental_pit
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- '3783321'
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2019/光大证券/2019-06-15_ebscn_mf22_revisit_momentum.md
abstract: 光大证券系统检验 A 股常用动量因子的反转主导特征（2006/01–2019/05 全 A，Momentum_1M 月度 IC=-7.85%、IC_IR=-0.76，但单调性差且多头收益不稳定），提出四类改进路径：① 标准化均线趋势动量（MA_L/P_d，单调性得分均>3，MA_240 多空夏普 1.23）；② 剥离流动性（FC_MC、VSTD_1M）的提纯动量 Momentum_1M_Neu（多空夏普由 1.44 升至 2.29，年化多空收益由 23.9% 升至 28.8%）；③ 基于 36 个月 FF3 回归的残差动量 Momentum_1M_Resid（IC 波动率由 ~10% 降至 ~8%，IC_IR 升至 -0.80，多空夏普 1.96）；④ 成交额/成交量/Tick 等分 K 线动量（Value_60 多头超额达 13.53%，远高于等期时间 K 线 time_60 的 8.60%）。同时对 QuantsPlaybook 复现 Notebook 进行了逐行审计，发现 Cal_FF_resid 误取 RSS 作为残差、IC_IR 误算为 Rank IC 均值、提纯中性化变量漏掉 FC_MC/VSTD_1M 等严重缺陷。
---

# 再论动量因子——多因子系列报告之二十二

## 1. 元数据与原件/代码溯源

- **报告标题**：再论动量因子——多因子系列报告之二十二（金融工程深度）
- **作者与执业编号**：周萧潇（S0930518010005）、刘均伟（S0930517040001）
- **机构与类型**：光大证券（`sellside_broker`）
- **报告日期**：`2019-06-15`
- **知识库历史映射**：`external_report_ids: ["3783321"]`（对应 `kb.sqlite` 中 `rpt_3783321`，`tier2_structured_mined`）
- **原件 PDF 路径**：`raw_sources/github/track_b/QuantsPlaybook/B-因子构建类/再论动量因子/20190615-光大证券-多因子系列报告之二十二：再论动量因子.pdf`（共 20 页）
- **同目录代码文件**：`py/再论动量因子.ipynb`（120 cells，JoinQuant 平台，中证 500 样本 `2007-01-15` 至 `2019-07-01`）
- **核验方式**：`pdftotext -layout` 全文提取 + PDF 第 9–13 页公式页图像复核 + Notebook 全部代码与输出逐行审计

## 2. 核心逻辑与精确数学公式

### 2.1 基准测试设定与单调性指标

- **样本空间（表 2）**：`2006/01/01 – 2019/05/31` 全 A 股，剔除选股日 ST/PT、上市不满 1 年及停牌无法买入股票。
- **预处理与分组**：截面标准化，市值 + 中信一级行业中性化，月频降序分 10 组。
- **单调性得分（Mono_Score）**：
  $$\text{Mono\_Score} = \frac{R_{10} - R_{1}}{R_{8} - R_{3}}$$
  （其中 $R_k$ 为第 $k$ 组年化收益；得分越高表示头尾与中段分化越呈单调阶梯状。）
- **问题诊断**：A 股全周期（1M–24M）均呈现显著反转（负 IC），`Momentum_1M` 空头（组 1–4）区分度高，但多头（组 5–10）趋平、换手高达 82.40%。

### 2.2 四类动量改造公式

1. **标准化均线趋势动量（Trend Momentum，参考 Zhou & Zhu 2016）**
   $$MA_{jt,L} = \frac{P_{j,d-L+1}^{t} + P_{j,d-L+2}^{t} + \cdots + P_{j,d}^{t}}{L}, \qquad \widetilde{MA}_{jt,L} = \frac{MA_{jt,L}}{P_{j,d}^{t}}$$
   窗口 $L \in \{20, 60, 120, 240\}$。注：因子值越大代表当前收盘价越**低于**移动均线，因此在 A 股反转主导下呈**正 IC**（即做多相对均线超跌股）。

2. **剥离流动性因素的提纯动量（`Momentum_1M_Neu`）**
   - 在默认市值与行业中性化基础上，通过横截面回归取残差，进一步剥离衡量散户集中程度的两类流动性因子：
     - `FC_MC`：自由流通市值 / 总市值（与 `Momentum_1M` IC 相关性 `-0.13`）
     - `VSTD_1M`：1 个月流动性指标（与 `Momentum_1M` IC 相关性 `-0.16`）
   $$\text{Momentum\_1M}_{i,t} = \beta_0 + \beta_1\,\text{FC\_MC}_{i,t} + \beta_2\,\text{VSTD\_1M}_{i,t} + \varepsilon_{i,t}, \qquad \text{Momentum\_1M\_Neu}_{i,t} = \varepsilon_{i,t}$$

3. **风格中性后的残差动量（`Momentum_1M_Resid`，改自 Blitz et al. 2011）**
   - 月末用过去 **36 个月**（$t-35$ 至 $t$）个股月收益率对 Fama-French 三因子做时序 OLS 回归：
     $$r_{i,\tau} = \alpha_i + m_i\,\mathrm{MKT}_\tau + s_i\,\mathrm{SMB}_\tau + h_i\,\mathrm{HML}_\tau + \varepsilon_{i,\tau}$$
     （其中 `SMB`、`HML` 采用流通市值加权构建。）
   - 与 Blitz 原文取 12 期残差均值/标准差不同，光大证券直接采用**当期残差** $\varepsilon_{i,t}$ 适配 A 股短期反转特征。

4. **非时间等分 K 线动量（Information-Driven Bars）**
   - 比较四类采样方式（表 8）：时间等分（`time`）、成交笔数等分（`tick`）、成交量等分（`volume`）、成交额等分（`value`）。
   - 控制历史区间内非时间 K 线总根数与参考时间 K 线（60min / 120min / 日线）大致等价，滚动计算**等 K 线个数（20 根）**区间涨跌幅。
   - 测试区间受高频数据所限为 `2009/01/01 – 2017/12/31`。

## 3. 实证指标与复现代码逐行审计

### 3.1 原研报核验实证绩效

#### （1）常用动量与改进因子对比（2006/01–2019/05，表 3 / 4 / 6 / 7）

| 因子 | IC 均值 | IC_IR | 多空夏普 | Mono_Score | 月换手率 | 关键结论 |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `Momentum_1M_Max` | -6.94% | -0.87 | 0.63 | 1.46 | 67.28% | 最大日收益反转，多空夏普弱 |
| `Momentum_1M` | -7.85% | -0.76 | 1.44 | 2.55 | 82.40% | 反转基准（年化多空约 23.9%） |
| `Momentum_3M` | -6.81% | -0.60 | 1.22 | 2.97 | 46.41% | 中短期反转 |
| `Momentum_6M` | -5.46% | -0.49 | 0.96 | 2.31 | 37.38% | 中期反转 |
| `Momentum_12M` | -4.33% | -0.37 | 0.75 | 1.80 | 26.82% | 长期反转 |
| `Momentum_24M` | -4.53% | -0.41 | 0.77 | 1.72 | 20.09% | 长期反转 |
| `MA_20` ($\widetilde{MA}$) | 2.11% | 0.32 | 0.97 | 4.64 | 83.12% | 方向正，单调性大幅改善 |
| `MA_60` ($\widetilde{MA}$) | 2.56% | 0.41 | 0.83 | 3.75 | 68.43% | 与 `Mom_1M` IC 相关性 -0.28 |
| `MA_120` ($\widetilde{MA}$) | 2.74% | 0.39 | 0.93 | 5.23 | 47.34% | 单调性最高 |
| `MA_240` ($\widetilde{MA}$) | 2.41% | 0.32 | 1.23 | 4.14 | 23.14% | 趋势动量多空夏普最高且低换手 |
| `Momentum_1M_Neu` | -7.59% | -0.79 | **2.29** | 2.44 | 84.34% | 年化多空由 23.9% 升至 **28.8%**（+4.97pp） |
| `Momentum_1M_Resid` | -7.04% | **-0.80** | 1.96 | 3.03 | 84.02% | IC 波动率从 ~10% 降至 ~8%，与 `Mom_1M` 相关性 0.67 |

#### （2）改造 K 线 20 根等分动量（2009/01–2017/12，表 9）

| 切片与等价周期 | IC 均值 | IC_IR | 月换手率 | 多空夏普 | 多头年化超额 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `time_60` | -7.17% | -0.73 | 77.43% | 1.24 | 8.60% |
| `time_120` | -7.07% | -0.72 | 78.00% | 1.21 | 8.30% |
| `time_D` | -6.97% | -0.70 | 78.60% | 1.15 | 7.80% |
| `value_60` | -5.32% | -0.58 | 78.07% | 0.75 | **13.53%** |
| `value_120` | -5.19% | -0.57 | 78.18% | 0.74 | **13.09%** |
| `value_D` | -4.99% | -0.55 | 78.67% | 0.71 | **12.87%** |
| `volume_60` / `120` / `D` | -4.81% / -4.73% / -4.43% | -0.52 / -0.51 / -0.48 | 75.57%–76.21% | 0.70–0.81 | 9.20%–10.40% |
| `tick_60` / `120` / `D` | -3.79% / -3.61% / -3.47% | -0.47 / -0.45 / -0.44 | 76.80%–77.25% | 0.68–0.74 | 11.70%–11.80% |

注：正文指出对 `value_60` 再做流动性截面中性化后仅多头年化提高约 1.5%，其余指标改善有限。

### 3.2 社区复现代码逐行审计（`py/再论动量因子.ipynb`）

**严重失真警告：该 Notebook 存在多处公式级/实现级致命 Bug，其输出结果（如 `1M_resid IC=-0.0616`、`volume_k IC=0.003`）不可信！**

| 位置 | Bug 严重度 | 代码实际行为 | 与 PDF 原文偏差 / 后果 |
| :--- | :---: | :--- | :--- |
| Cell 71 `Cal_FF_resid` | **致命** | `t_r = np.linalg.lstsq(X, df3[t_stock]-rf/252); t_resid[i] = t_r[1][0]` | `lstsq` 返回值索引 `[1]` 是**残差平方和（RSS $\ge 0$）**而非当期残差 $\varepsilon_{i,t}$！社区代码算出的实质是无方向的**特质方差（IVOL²）** |
| Cell 71 `Cal_FF_resid` | **严重** | 未添加截距项（`linreg` 函数被注释闲置）；用 **20 个日收盘价（19 个日收益）** 回归 | 原文为 **36 个月度收益** + 流通市值加权 FF3 + 截距项；且社区代码在 `000905.XSHG` 缺失的 2007–2008 年用 `X.fillna(0)` 填零；额外计算 `RMW`/`CMA` 后又被 `[:3]` 丢弃（死代码） |
| Cell 12 / 53 `get_momentum_factor` | **严重** | `neutralize(returns, how=['sw_l1','ln_circulating_market_cap'])` | **漏掉了原文提纯动量的核心中性化变量 `FC_MC` 和 `VSTD_1M`!** 仅做了行业市值中性化；且 `count=N` 取 `diff()` 少 1 期（1M 仅 19 个日收益） |
| Cell 27 `factor_report` | **严重** | `IC_IR = far.calc_mean_information_coefficient(method='rank')` | 将 **Rank IC 均值**直接命名成 `IC_IR`（完全未除以 IC 标准差）；`LongShort_sharpe = mean/std` 未年化且符号与原文相反 |
| Cell 90–98 `get_Candlestick` / `get_cut_data` | **严重** | 每天按 `pd.cut(cumsum, bins=4)` 强切 4 根，`drop_duplicates('id', keep='last')` | 与原文跨历史等成交额切片完全不同；`pct_change(periods=8)` 跨日仅约 2 个交易日而非 20 日；输出显示存在 `volume=NaN` 混入 `close`（Cell 92） |
| Cell 4 `get_tradeday_list` | 中等 | `frequency == 'quarter'` 分支漏写 `return` | 调用季度频率直接返回 `None` |
| Cell 102–109 第 5 节 | 偏离原文 | 注入公式 $r_{60} - 3000\sigma^2$（`N=61`） | **原 PDF 中完全不存在该公式**，魔数 `3000` 随日波动量纲严重主导收益项（Cell 14 中因子几乎全为负值） |

## 4. 跨资产与商品/股指/国债期货及 HFT 迁移评估

- **A 股低频/中频（`Ashare_LFT`）**：
  - `Momentum_1M_Neu`、`Momentum_1M_Resid` 与 $\widetilde{MA}_L$ 均为 **native** 可直接上线因子。尤其建议优先验证 `Momentum_1M_Neu`（显著增强多头稳定性与多空夏普）及 `value_60`（多头超额 13.53%，可利用 1m K 线精确重建等额 bar，显著优于社区按日切 4 份版本）。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - **可直接用于分钟/日频 CTA**：$\widetilde{MA}_{jt,L} = MA_{jt,L}/P_d$（在商品与股指期货中需注意符号检验：中长周期多为正趋势动量而非 A 股反转！）以及**成交额等分 K 线动量（Volume/Dollar Bar Momentum）**，非常适合日内/波段 CTA 在盘中活跃与清淡时段自适应调整采样速率。
  - **可做截面改造**：在商品期货截面（约 30–50 个主力品种）上可用 `OI`/成交额波动率替代 `FC_MC`/`VSTD_1M` 做流动性提纯残差；FF3 残差动量可改造为对“市场等权指数 + 期限结构 + 宏观因子”的残差动量；国债期货横截面窄，仅适宜使用 $\widetilde{MA}_L$ 与成交额等分 K 线时序信号。
  - **可用 500ms 五档快照近似替代 L3**：原文 `tick_60` 基于成交笔数切片，在期货上可用 500ms 快照的 `delta(volume)` / `delta(turnover)` 近似构造等量/等额 bar，无须逐笔委托。
  - **依赖逐笔委托无法直接复现**：无（本报告全部因子均不依赖逐笔撤单/排队）。
- **高频做市/执行（`hft_maker`）**：
  - **核心可映射思路**：非时间等分采样（Volume Clock / Dollar Clock，类似 Easley-López de Prado-O'Hara 的 VPIN 时钟）。在盘口做市/执行引擎中，以**累计成交额触发状态更新**替代固定毫秒/秒钟，可令短期价格动量/偏离信号 $\widetilde{MA}_{\text{clock}}$ 自动适应波动 regimes（高活跃期降噪快响应，低活跃期避免无信息衰减），直接用于 skew 定价与库存减仓节奏控制。

## 5. 衍生因子/模型卡片清单

已写入 `raw_sources/github/staging/wave_g8_d.jsonl`（共 **5 张**卡片）：

1. `KB_gh_qp_ebscn_mf22_revisit_mom_01_MA_TREND_MOM`：标准化均线趋势动量因子（`momentum_trend/ts_momentum`，`direction: 1`）
2. `KB_gh_qp_ebscn_mf22_revisit_mom_02_LIQ_PURIFIED_REV`：流动性提纯短期反转因子 `Momentum_1M_Neu`（`reversal_mean_reversion/short_term_reversal`，`direction: -1`）
3. `KB_gh_qp_ebscn_mf22_revisit_mom_03_FF3_RESID_REV`：FF3 风格中性当期残差反转因子 `Momentum_1M_Resid`（`reversal_mean_reversion/short_term_reversal`，`direction: -1`）
4. `KB_gh_qp_ebscn_mf22_revisit_mom_04_VALUE_BAR_MOM`：成交额等分 K 线动量因子 `Value_60`（`reversal_mean_reversion/short_term_reversal`，`direction: -1`）
5. `KB_gh_qp_ebscn_mf22_revisit_mom_05_VOL_BAR_MOM`：成交量/Tick 等分 K 线动量因子 `Volume_60 / Tick_60`（`reversal_mean_reversion/short_term_reversal`，`direction: -1`）
