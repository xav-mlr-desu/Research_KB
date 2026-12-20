---
schema_version: '2.0'
doc_id: gh_fz_hf_group2_moth_boat_flower_wait_game
title: 方正证券高频量价因子复现（二）：飞蛾扑火、水中行舟、花隐林间、待著而救、多空博弈
source_type: broker_pdf
institution: 方正证券
institution_type: sellside_broker
source_channel: SellSide-Multifactor-Replication (GitHub)
series: 多因子选股系列研究（之六、九、十、十一、十四，2022-09~2023-11）
authors:
- 曹春晓
- 陈宗伟
report_date: '2023-11-29'
year: '2023'
publish_date: '2026-12-01'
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
- futures_treasury
- etf_lof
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
- volatility_higher_moments
- liquidity_microstructure
- network_graph_alt
- behavioral_crowding
economic_l2:
- skewness_kurtosis_jump
- range_amplitude
- smart_money_cutting
- similarity_pattern
- herding_attention_noise
input_freq: intraday_1m
holding_horizon: medium_swing
data_tiers:
- price_intraday_1m
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/jianglang740/SellSide-Multifactor-Replication
digest_rel_path: digests/2026/方正证券/2026-12-01_gh_fz_hf_group2_moth_boat_flower_wait_game.md
abstract: 对 SellSide-Multifactor-Replication 仓库独立复现的方正证券曹春晓团队《多因子选股系列研究》之·六至之·十四共 5 个核心高频量价因子（飞蛾扑火、水中行舟、花隐林间、待著而救、多空博弈）进行全面核验。在 2021-01-01~2026-01-01 全 A（含北交所、未做行业/市值中性化）月度调仓下，5 个因子全部高质量复现：飞蛾扑火 Rank IC -7.94%（研报 -8.90%）、水中行舟 -9.82%（研报 -9.36%，十分组严格单调、月胜率 82.5%）、花隐林间 -10.45%（研报 -9.34%，ICIR -1.219）、待著而救 -11.74%（研报 -9.28%，仅需分钟成交量）、多空博弈 -9.92%（研报 -9.73%）。本文详录精确公式、厚尾/零方差/数值退化工程护栏、口径勘误（如待著而救“相邻制”vs“贪心制”），并评估多资产迁移价值。
---

# 方正证券高频量价因子复现（二）：飞蛾扑火、水中行舟、花隐林间、待著而救、多空博弈

## 1. 元数据与来源说明

| 字段 | 内容 |
| --- | --- |
| 标题 | 方正证券高频量价因子复现（二）：飞蛾扑火、水中行舟、花隐林间、待著而救、多空博弈 |
| 原始作者与机构 | 方正证券研究所 曹春晓（S1220522030005）、陈宗伟（参与之·九、之·十） |
| 复现仓库来源 | [jianglang740/SellSide-Multifactor-Replication](https://github.com/jianglang740/SellSide-Multifactor-Replication)（本地路径：`方正金工高频量价因子复现/因子资产/`） |
| 复现更新日期 | 2026-12-01（`report_date` 按本组最新原研报日期记 `2023-11-29`） |
| 复现样本与口径 | 2021-01-01 ~ 2026-01-01（1,212 日，60 个月末，全 A 含 `.BJ`）；月度调仓、`is_st == 0`、`listed_days >= 365`；**未做行业/市值中性化与正交化**；并列鲁棒化 10 等分；`groupby(level='ts_code').ffill()` + `close_adj` 下移 1 月无前视 |
| 代码与核验凭据 | 逐因子读取 `code/factor_build_*.py`、`文档/*.md`、`文档/*.pdf` 首页信息与 `回测结果/月度回测结果汇总.csv` |

本组涵盖的 5 篇原研报信息如下：

| 序列 | 因子名 | 原研报标题 | 原发布日期 | 数据输入要求 | 复现状态 |
| --- | --- | --- | --- | --- | --- |
| 之·六 | 飞蛾扑火 `fct_fmph` | 《个股股价跳跃及其对振幅因子的改进》 | 2022-09-22 | 1min（238 收益率：`close`）+ 日频复权 `H/L/C` | ✅ 复现 |
| 之·九 | 水中行舟 `fct_sxzh` | 《个股成交额的市场跟随性与“水中行舟”因子》 | 2023-02-15 | 1min（240 档：`close`, `amount`）+ 日频 `open/close/circ_mv` | ✅ 复现 |
| 之·十 | 花隐林间 `fct_huayin` | 《推动个股价格变化的因素分解与“花隐林间”因子》 | 2023-03-27 | 1min（240 档：`close`, `vol`）+ 日频 | ✅ 复现 |
| 之·十一 | 待著而救 `fct_dzej` | 《大单成交后的跟随效应与“待著而救”因子》 | 2023-06-11 | 1min（**纯 `vol`**，09:46–15:00 共 225 根） | ✅ 复现 |
| 之·十四 | 多空博弈 `fct_dkby` | 《股票日内多空博弈激烈程度度量与“多空博弈”因子构建》 | 2023-11-29 | 1min（232 档：`H/L/C/vol`） | ✅ 复现 |

> **口径警示**：仓库主结果均为**未做行业/市值中性化、全 A 含北交所**的 2021–2025 月度口径，`ICIR` 为未年化月频值（乘 $\sqrt{12}$ 近似年化），多空方向统一由 `Q10 - Q1` 报告（负向因子实际盈利方向为 `Q1 - Q10`）。本组是 15 因子中表现最均衡、强度最高的一组（5/5 全部 |Rank IC| 位于 7.9%~11.7%）。

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 飞蛾扑火（之·六，`fct_fmph`）

- **核心逻辑**：吸引博彩偏好资金的是**跳跃**而非均匀波动（低波异象真正驱动）。用 Jiang (2008) 泰勒残项度量日内与日间跳跃，并对传统振幅按“当日是否跳跃”做太阳型/火把型条件翻转（负向因子）。
- **日跳跃度与修正振幅**：
  - 分钟层（09:32–14:59 共 238 个分钟收益率）：$r_t = C_t/C_{t-1}-1$，$x_t = \ln(1+r_t)$，泰勒残项 $J_t = 2(r_t - x_t) - x_t^2$，$\text{Daily\_jump}_d = \operatorname{mean}(J_t)$。
  - 日振幅（复权价）：$\text{amp}_d = (H^{\text{adj}}_d - L^{\text{adj}}_d)/C^{\text{adj}}_{d-1}$。
  - 修正振幅 1（分钟跳跃翻转）：若 $\text{Daily\_jump}_d < \overline{\text{Daily\_jump}}_d^{\text{mkt}}$（太阳型）取 $-\text{amp}_d$，否则取 $+\text{amp}_d$。
  - 修正振幅 2（日间跳跃翻转）：用 $r^{(2)}_d = H^{\text{adj}}_d/L^{\text{adj}}_{d-1}-1$ 计算 $J^{(2)}_d = 2(r^{(2)}_d - x^{(2)}_d) - (x^{(2)}_d)^2$，按当日截面均值翻转 $\text{amp}_d$。
- **月度合成与厚尾勘误**：
  - 20 日窗口：`fct_jump` $= (\text{mean}_{20} + \text{std}_{20})/2$；`fct_amp_rev` $= (\text{mean}_{20}(\text{amp\_rev1}) + \text{mean}_{20}(\text{amp\_rev2}))/2$。
  - **关键勘误**（§3.6）：`fct_jump` 中位数仅 $1.3\times 10^{-9}$ 而极值达 $10^{-5}$，与振幅（$\sim 10^{-2}$）即便 z 标准化后仍因极端厚尾令合成与振幅秩相关达 0.996。故改用当月**截面百分位秩等权**：
    $$\text{fct\_fmph} = \frac{\operatorname{rank}(\text{fct\_jump}) + \operatorname{rank}(\text{fct\_amp\_rev})}{2}$$
- **验证结果**：7 列全部负向。`fct_fmph` Rank IC **-7.94%**（研报 -8.90%），ICIR **-0.709**（年化 -2.46，研报 -4.52），Q1-Q10 多空年化 **+16.91%**（研报 +37.30%），月胜率 **63.2%**（研报 87.83%）。子因子：`fct_jump` -7.97%（单调性较弱，IC 主要来自 Q10 尾部），`fct_amp_rev2` -7.26%（单调性最优 -0.782），`fct_amp_rev1` -6.08%，`fct_amp_rev` -7.23%。传统振幅虽 IC 更高（诊断 -9.72%）但 ICIR 仅 -0.527，验证了跳跃翻转提升稳定性的效果。

### 2.2 水中行舟（之·九，`fct_sxzh`）

- **核心逻辑**：成交额的“市场跟随性”在不同状态下含义相反——个股相对高位时仍跟随大势说明分歧小（**随波逐流**，正向）；市场不分化清淡时刻走出独立节奏预示新热点（**孤雁出群**，负向）。
- **子因子 A：随波逐流 `fct_suibo`（正向）**
  - 09:31–15:00 共 240 根 bar，相对日线开盘收益率 $rel_i = C_i/O_d - 1$；过去 20 交易日合理收益率 $r^{20}_t = \frac{1}{20}\sum_{k=0}^{19}(C_{t-k}/O_{t-k}-1)$。
  - 高/低位分钟成交额差除以流通市值：$hl_t = (\sum_{rel_i > r^{20}_t} A_i - \sum_{rel_i < r^{20}_t} A_i) / \text{circ\_mv}_t$。
  - 月末全局 20 日窗口（缺日剔除），计算两两截面 Spearman 相关系数绝对值均值：$\text{fct\_suibo}_i = \frac{1}{N-1}\sum_{j\ne i} |\rho^{\text{Spearman}}_{ij}|$。
  - **零方差护栏**：退市整理股（如 2024-06 的 002435.SZ）20 日 $hl \equiv 0$ 会导致秩方差为 0，NaN 沿矩阵传播污染全截面；构建脚本显式剔除零方差行。
- **子因子 B：孤雁出群 `fct_guyan`（负向）**
  - 用 09:32–15:00 共 239 个分钟收益率算每分钟全市场截面标准差 $Div_{i,t}$；取 $Div_{i,t} < \overline{Div}_t$ 为“不分化时刻”。
  - 仅在不分化时刻上，对个股成交额向量做全市场两两 Pearson 相关绝对值均值 $gyan_{s,t} = \frac{1}{N_t-1}\sum_{j\ne s} |\rho^{\text{Pearson}}(T_s, T_j)|$。
  - 个股自身 20 交易日：`fct_guyan` $= (\operatorname{mean}_{20}(gyan) + \operatorname{std}_{20}(gyan;\, \text{ddof}=1))/2$。
- **合成（方向对齐）**：
  $$\text{fct\_sxzh} = \frac{\text{fct\_guyan} - \text{fct\_suibo}}{2}$$
- **验证结果**：`fct_sxzh` Rank IC **-9.82%**（研报 -9.36%），ICIR **-0.915**（年化 -3.17，研报 -4.95），Q1 月均 +2.27%、Q10 月均 -0.27%，**十分组严格单调（秩相关 -1.00）**，Q1-Q10 多空年化 **+27.02%**（研报 +36.24%），夏普 **2.48**，月胜率 **82.5%**（研报 86.67%），Q1 年化 **+27.36%**（研报 +26.36%）。子因子 `fct_suibo` +8.03%、`fct_guyan` -6.89%，两腿月度截面相关仅 0.126，合成收益超出线性平均 2.36pp。市值+行业正交化诊断后 IC 为 **-6.75%**（ICIR -0.986）。

### 2.3 花隐林间（之·十，`fct_huayin`）

- **核心逻辑**：推动个股价格的力量分为市场共性、突发信息、个股中长期基本面与噪声；后三类“非市场信息”越弱，定价越干净、未来收益越高。
- **逐股逐日 1 分钟 OLS**（09:31–15:00 共 240 根，滞后 5 阶得 $N=235$ 样本、7 参数、自由度 228；约定 $V_0 := 0$）：
  $$r_t = \alpha + \beta_0 \Delta V_t + \sum_{k=1}^{5} \beta_k \Delta V_{t-k} + \varepsilon_t, \quad t = 5, \dots, 239$$
  - 约束模型 $F$ 检验（默认 `reduced`，对应研报 $F(5,228)$）：$F = \frac{(\text{RSS}_r - \text{RSS}_f)/5}{\text{RSS}_f / 228}$。
  - **数值退化护栏**（§7.7）：极稀薄成交日会导致 $\text{RSS}\approx 0$ 伪造 $t\sim 10^{148}$、$F\sim 10^{295}$ 并污染当日截面 $\overline{F}$ 与 `cumsum` 滚动均值；采用 $\text{RSS} \le 10^{-12}\cdot\text{TSS}$ 识别并置 0、剔出截面 $\overline{F}$ 计算。
- **三个子因子与合成**：
  - **朝没晨雾 `fct_chao`（负向）**：日值 $\operatorname{std}(t_1, \dots, t_5)$（剔除同期 $t_0$），月末取个股自身 20 日均值。
  - **午蔽古木 `fct_wu`（负向）**：日值若 $F < \overline{F}_d^{\text{mkt}}$ 取 $-|t_{\text{int}}|$，否则取 $+|t_{\text{int}}|$，月末取个股自身 20 日均值。（自洽检验：$F > \overline{F}$ 占比 **23.6%**，接近研报 27% 与 5% 临界值 24.3%。）
  - **夜眠霜路 `fct_ye`（正向）**：月末全局 20 日窗口上计算每只股票 `Daily_tint` 序列与其余股票的两两 Pearson 相关绝对值均值。（自洽检验：2024-06-28 截面 92.99% 相关系数为正，与研报 88.3% 一致。）
  - **截面 z 合成**：
    $$\text{fct\_huayin} = \frac{z(\text{fct\_chao}) + z(\text{fct\_wu}) - z(\text{fct\_ye})}{3}$$
- **验证结果**：`fct_huayin` Rank IC **-10.45%**（研报 -9.34%），ICIR **-1.219**（**年化 -4.22**，研报 -5.69，为 15 因子中月频 ICIR 最高），Q1 月均 +2.14%、Q10 月均 -0.29%，十分组秩相关 **-0.99**，Q1-Q10 多空年化 **+26.02%**（研报 +32.39%），夏普 **2.24**，月胜率 **77.2%**，Q1 年化 +25.46%、最大回撤 -22.19%。子因子：`fct_chao` -8.65%（研报 -8.55%）、`fct_wu` -5.66%（研报 -6.40%）、`fct_ye` **+9.59%**（研报 +6.06%，Q10-Q1 年化 +31.76%、夏普 2.59、胜率 78.9%）。正交化诊断后合成 IC **-8.24%**（IR -1.278）。

### 2.4 待著而救（之·十一，`fct_dzej`）

- **核心逻辑**：大资金在分钟线留下成交量大且时间领先的足迹（“优势时刻”）；其后若跟随汹涌则过度反应、未来回落；若无人跟随则反应不足、未来补涨（负向因子）。**全系列数据依赖最轻的分钟因子之一：仅需 `vol` 一列，无需价格与复权。**
- **事件识别与跟随系数**（剔除开盘前 15 分钟，保留 09:46–15:00 共 225 根）：
  1. **海量时刻**：当日 $V_t$ 最大的 10 个分钟（并列稳定排序取早），按时间重排为 $u_1 < \dots < u_{10}$。
  2. **优势时刻（相邻制）**：$u_j \in \mathcal{T} \iff j = 1$ 或 $u_j - u_{j-1} > 5$（注意：是与**原始海量序列前一个**比较而非上一个保留时刻，与贪心制在 45.3% 的股票-日上日值不同，仓库按研报字面修正为相邻制）。
  3. **跟随系数**（无量纲比值，截断至收盘 15:00）：
     $$FC(u) = \frac{\sum_{t=u+1}^{\min(u+5, 239)} V_t}{V_u}, \quad \text{Daily\_FC}_d = \operatorname{mean}_{u \in \mathcal{T}^*_d}(FC(u))$$
- **月度合成**（个股自身 20 交易日，直接等权）：
  $$\text{fct\_dzej} = \frac{\operatorname{mean}_{20}(\text{Daily\_FC}) + \operatorname{std}_{20}(\text{Daily\_FC};\, \text{ddof}=1)}{2}$$
- **验证结果**：`fct_dzej` Rank IC **-11.74%**（研报 -9.28%），ICIR **-0.963**（年化 -3.34，研报 -4.23），Q1 月均 +2.17%、Q10 月均 -0.20%，有效方向多空年化（文档 §5.3 复利）**+31.25%**（研报 +33.16%，框架 Q10-Q1 为 -25.82%），月胜率 **71.9%**，Q1 年化 **+26.67%**（研报 +22.64%）、夏普 1.259、最大回撤 -20.24%。结构性结论完整复刻：月均 IC 更强（`fct_dzej_mean` **-12.37%**, ICIR -0.906），月稳 ICIR 更高（`fct_dzej_std` -8.14%, ICIR **-1.011**）。

### 2.5 多空博弈（之·十四，`fct_dkby`）

- **核心逻辑**：将日内分钟成交量或振幅按“过去 5 分钟收益”或“日内相对位置”升序排列，计算正序与倒序累积和之差度量博弈激烈程度。太激烈（过度反应）与太平淡（无预期差）均不利，经当日截面 $|z|$ 距离化后取负向。
- **日内排序统计量**（09:36–14:57 共 232 根）：
  - 三个排序键/权重：$r5_k = C_k/C_{k-5}-1$；日内相对位置 $\text{pos}_k = \frac{1}{2}\left[\left(\frac{C_k}{\min_{j\le k} C_j}-1\right) + \left(\frac{C_k}{\max_{j\le k} C_j}-1\right)\right]$；分钟振幅 $\text{amp}_k = (H_k - L_k)/C_k$。
  - 等价秩加权求和（$w_{(m)}$ 按对应键升序排列）：$D = \sum_{m=1}^{N} (N + 1 - 2m)\,w_{(m)}$。
  - 当日截面均值距离化：$\text{Daily\_x}_i = \left|(D_{x,i} - \overline{D}_x)/\sigma_{D_x}\right|$。
- **月度合成**：各自取 20 日 $(\text{mean}_{20}+\text{std}_{20})/2$ 得 `fct_bsr`、`fct_bsp`、`fct_ab`；再合成：
  $$\text{fct\_vbs} = \frac{\text{fct\_bsr} + \text{fct\_bsp}}{2}, \quad \text{fct\_dkby} = \frac{\text{fct\_vbs} + \text{fct\_ab}}{2}$$
- **验证结果**：11 列全部负向，5 年全负。`fct_dkby` Rank IC **-9.92%**（研报 -9.73%），ICIR **-0.895**（年化 -3.10，研报 -5.51），Q1 月均 +1.61%、Q10 月均 -0.14%，十分组秩相关 **-0.879**，Q1-Q10 多空年化 **+20.08%**（研报 +40.12%），月胜率 **66.7%**，Q1 年化 +18.26%、最大回撤 -22.43%。子列：`fct_bsr` -8.10%（研报 -7.39%）、`fct_bsp` -7.32%（研报 -7.64%）、`fct_vbs` -7.83%（研报 -7.98%）、`fct_ab` -8.27%（研报 -8.21%）。风格暴露：非流动性 +0.61、换手 +0.53、波动 +0.49；正交化诊断后 IC 为 **-5.59%**（研报纯净版 -5.19%）。

### 2.6 本组核心结果汇总表（2021-01 ~ 2026-01 月度未中性化）

| 因子列 | 方向 | Rank IC（本复现） | Rank IC（研报） | ICIR（月） | Q1 月均 | Q10 月均 | 有效方向多空年化 | 月胜率 | 目标组年化 | 目标组最大回撤 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `fct_fmph`（飞蛾扑火） | -1 | -7.94% | -8.90% | -0.709 | +1.33% | -0.06% | +16.91% | 63.2% | +13.88% | -26.55% |
| `fct_sxzh`（水中行舟） | -1 | -9.82% | -9.36% | -0.915 | +2.27% | -0.27% | +27.02% | 82.5% | +27.36% | -25.70% |
| `fct_huayin`（花隐林间） | -1 | -10.45% | -9.34% | -1.219 | +2.14% | -0.29% | +26.02% | 77.2% | +25.46% | -22.19% |
| `fct_dzej`（待著而救） | -1 | -11.74% | -9.28% | -0.963 | +2.17% | -0.20% | +25.82%\* | 71.9% | +26.67% | -20.24% |
| `fct_dkby`（多空博弈） | -1 | -9.92% | -9.73% | -0.895 | +1.61% | -0.14% | +20.08% | 66.7% | +18.26% | -22.43% |

\* 待著而救 `Q10-Q1` 框架年化绝对值 25.82%；文档 §5.3 按 `Q1-Q10` 复利年化为 **+31.25%**（研报 +33.16%）。

---

## 3. 多资产迁移与落地评估

### 3.1 A 股低频 / 中频（`Ashare_LFT`）

- **中性化警示**：5 因子主表均**未做行业/市值中性化**且含 `.BJ` 微盘。正交化诊断显示本组携带显著的非流动性/波动/换手暴露（如 `fct_dkby` 与非流动性相关 0.61，正交化后由 -10.11% 降至 -5.59%），但核心排序 alpha 在中性化后依然坚挺（`fct_huayin` -8.24%、`fct_sxzh` -6.75%）。
- **低相关 Alpha 组合价值**：花隐林间的 `fct_ye`（夜眠霜路 +9.59%, 夏普 2.59）、水中行舟的 `fct_suibo`（随波逐流 +8.03%）以及待著而救 `fct_dzej`（纯成交量驱动 -11.74%）之间逻辑高度异质，是 A 股指增与量化多头极佳的底层池。工程落地必须保留仓库发现的三项护栏：厚尾秩等权（飞蛾扑火）、零方差行剔除（水中行舟/夜眠霜路）、回归退化 `RSS <= 1e-12*TSS`（花隐林间）。

### 3.2 商品期货 / 股指期货 / 国债期货（`Futures`）

本组 5 因子全部使用 1 分钟 OHLCV/amount，**零 L3 依赖**，迁移性极强：

- **可直接用于分钟/日频 CTA**：
  - **待著而救（最高优先级）**：纯分钟成交量无量纲比值，免价格、免复权、免截面母体，可零摩擦平移至任一高流动性商品/股指/国债期货主力合约的日内/多日策略！在日盘/夜盘开盘前 15 分钟剔除后计算 `Daily_FC`，低跟随度放量（大资金吸筹且跟风少）预示趋势持续性较强。
  - **飞蛾扑火（跳跃与振幅翻转）**：泰勒残项 `Daily_jump` 可直接作为单品种或商品截面的尾部过热指标，结合商品日内 ATR/振幅翻转构建短周期反转/波动率抑制信号。
  - **多空博弈（`bsr` / `bsp` / `ab`）**：单品种日内量价排序累积差 $D$ 计算极快，只需将截面 $|z|$ 改为该品种过去 $M$ 日的滚动时序 $|z|$，即可部署于商品/股指主力合约。
  - **水中行舟 / 花隐林间（截面相关性类）**：`fct_suibo`、`fct_guyan`、`fct_ye` 依赖 $O(N^2)$ 横截面相关性矩阵——在股指期货（IF/IH/IC/IM）与同产业链商品板块（如黑色系、油脂油料、能化板块，或全市场 ~50 活跃品种）中，可计算“板块内跟随度”或“与指数/现货基准的相关系数”，避免无意义的跨板块噪声；`fct_chao`（滞后成交量增量 regression t-stat 标准差）不依赖截面，可直接用于单品种趋势平稳度过滤。
- **国债期货（`adapt_needed`）**：推荐仅迁移单品种版 `fct_dzej`（大单后跟随度）、`fct_chao`（滞后成交量冲击波动）与 `fct_jump`（收益率跳跃），作为 macro/carry 策略的入场时机过滤器。
- **可用 500ms 五档快照近似替代 L3**：无需 L3。若升级至 500ms 快照，可将 `fct_dzej` 的“分钟成交量激增”缩至“1s/5s 主动成交量激增”，更敏锐捕捉 CTA/程序化大单拆单后的跟风盘。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市 / 执行（`hft_maker`）

- **状态变量映射**：
  - **待著而救 `FC(u)`（大单后跟随倍数）**：极佳的**毒性流/动量触发监控器**。执行算法（TWAP/VWAP/IS）在自身扫单后实时观测未来 5 个 bar 的市场成交量倍数：若 $FC$ 骤升，说明触发了高频跟风/掠夺性算法（信息泄漏），应立刻切换为被动挂单、随机化拆单间隔或暂停扫单；做市商则可在大单成交后根据实时 $FC$ 决定是否快速撤单重报价。
  - **飞蛾扑火泰勒残项 $J_t = 2(r_t - \ln(1+r_t)) - \ln^2(1+r_t)$**：毫秒/秒级跳跃检测器（比纯方差更抑制平稳波动、放大瞬时跳价），用于触发急跌/急涨熔断保护。
  - **多空博弈排序差 $D_{bsr}/D_{bsp}$**：反映近期微结构订单流是否集中发生在极端价格位置（高位放量或低位放量），映射为做市商库存偏斜（Inventory Skew）系数。
  - **花隐林间 `r ~ [1, ΔV_0..ΔV_5]` 的 $F$ 检验**：实时识别市场当前是“受订单流冲击主导（高 $F$，逆向选择重）”还是“平稳随机波动（低 $F$，适合紧价差做市）”。

### 3.4 可直接落地的候选因子 / 信号表达式清单

1. **飞蛾扑火（秩合成）**：`fmph = 0.5 * rank_pct(fct_jump) + 0.5 * rank_pct(fct_amp_rev)`（负向）
2. **水中行舟（方向对齐）**：`sxzh = 0.5 * (fct_guyan - fct_suibo)`（负向；子因子 `fct_suibo` 正向）
3. **花隐林间（OLS 合成）**：`huayin = (z(fct_chao) + z(fct_wu) - z(fct_ye)) / 3`（负向；子因子 `fct_ye` 正向）
4. **待著而救（纯量比值，期货零门槛）**：`dzej = 0.5 * (mean20(Daily_FC) + std20(Daily_FC))`，其中 `FC(u) = sum(V[u+1:u+6]) / V[u]`（负向）
5. **多空博弈（排序累积差）**：`dkby = 0.5 * (0.5 * (bsr + bsp) + ab)`，其中 `D = sum((N + 1 - 2*m) * w_sorted[m])`、`Daily = abs(z_cs(D))`（负向）
