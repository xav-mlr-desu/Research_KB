---
schema_version: '2.0'
doc_id: pdf_htsc_ai22_pbo_cscv
title: 基于 CSCV 框架的回测过拟合概率（华泰人工智能系列之二十二）
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券金融工程研究
series: 华泰人工智能系列（第22篇）
authors:
- 林晓明
- 陈烨
- 李子钰
- 何康
report_date: '2019-06-17'
year: '2019'
publish_date: '2019-06-17'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
- etf_lof
applicable_assets:
- equity
- etf_lof
- futures_commodity
- futures_index
- futures_treasury
- convertible_bond
- options_equity
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: native
  convertible_bond: direct
  options: direct
research_domain: ai_ml_infrastructure
strategy_tracks:
- cs_multifactor
- index_enhancement
- technical_morphology
- dl_rl_gp_mining
economic_l1:
- ml_composite_meta
- momentum_trend
economic_l2:
- multi_factor_combiner
- ts_momentum
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- fundamental_pit
reproducibility: ready_formula
methodology:
- statistical_econometric
- closed_form_formula
- time_series_signal
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- '3785067'
source_url: https://github.com/industry-report/huatai-finengi-report
digest_rel_path: digests/2019/华泰证券/2019-06-17_pdf_htsc_ai22_pbo_cscv_基于CSCV框架的回测过拟合概率.md
abstract: 基于 Bailey、Borwein、López de Prado 与 Zhu（2017）提出的组合对称交叉验证（CSCV）框架，本文区分“训练过拟合”与“回测过拟合”两个层次，系统实现非参数回测过拟合概率（PBO）检验并对三组 A 股/ETF 实证案例量化过拟合风险。核心做法是将 T×N 策略收益矩阵按行切分为偶数 S 个保留内部时序的子矩阵，穷举 C(S, S/2) 种等长训练/测试集组合，统计训练集最优策略 n* 在测试集排名落入后 50% 的概率。实证结果表明：(1) 案例 1（7 种机器学习选股模型，96 个月，T/S=8 时）多空夏普 PBO 仅 7.4%、Top 组合夏普 PBO 为 20.6%、中证 500 增强信息比率 PBO 为 34.5%（错误使用绝对净值夏普时虚高至 48.9%），“XGBoost 最优”大概率非过拟合；(2) 案例 2（6 种交叉验证方法选股，96 个月，T/S=6~24）逻辑回归与 XGBoost 多空夏普 PBO 分别为 26.5%~49.6% 与 15.0%~38.6%，“分组时序交叉验证最优”稳健；(3) 案例 3（50ETF 双均线择时，168 个月，T/S=12~28）7 组备选参数 PBO 高达 74.3%~80.1%，91 组网格搜索参数 PBO 为 57.1%~70.0%，“[11,30] 与 [11,24] 最优”极可能属回测过拟合。
---

# 基于 CSCV 框架的回测过拟合概率（华泰人工智能系列之二十二）

## 1. 元数据与来源说明

- **报告标题**：基于 CSCV 框架的回测过拟合概率（华泰人工智能系列之二十二）
- **作者**：林晓明、陈烨、李子钰、何康
- **机构**：华泰证券研究所（金工研究/深度研究）
- **报告日期**：2019-06-17（外部报告编号：`3785067`）
- **原始 PDF**：`【华泰金工】人工智能22：回测过拟合概率.pdf`（共 22 页）
- **来源仓库**：`https://github.com/industry-report/huatai-finengi-report`
- **核验方式**：全文 `pdftotext -layout` 提取 + 第 7 页 `page_image` 视觉核验。**重要公式核验注记**：原报告第 7 页将绝对排名 $\mathrm{Rank}(n^*)$ 定义为**降序**（第 1 名为最优），此时 $\omega = \mathrm{Rank}(n^*)/(N+1)$ 越小越优、$\omega > 0.5$ 表示样本外排在后 50%（过拟合）；但第 7 页展示式误印了不等号方向（写作 `#{λ_m < 0} / C(S, S/2) = #{ω_m < 0.5} / C(S, S/2)`），紧随其后的正文解释与图表 17/20/23 实证计算均实际采用降序过拟合口径 `ω ≥ 0.5`（对应对数几率 `λ ≥ 0`）。本摘要按降序排名给出严格自洽的公式，并标明原文排印瑕疵。
- **核心参考文献**：Bailey, Borwein, López de Prado, & Zhu (2017), *The Probability of Backtest Overfitting*, *Journal of Computational Finance*, 20(4), 39–70；López de Prado (2018), *Advances in Financial Machine Learning*。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 两层过拟合框架（第 5–6 页）

- **训练过拟合**（狭义 ML 语境）：训练集优于测试集，根源为超参数不当或过度训练，可通过合理交叉验证（如 AI14 时序 CV、AI16 分组时序 CV）**解决**。
- **回测过拟合**（广义量化语境）：样本外回测优于未来实盘，根源为市场规律变化或对历史噪声的过度选择（Multiple Testing Bias），**难以根除**，只能通过统计指标**度量其发生概率**（如 AI19 Bootstrap 平行世界法或本文 CSCV-PBO 法）。

### 2.2 CSCV-PBO 精确算法步骤（第 6–8 页）

1. 构建 $T \times N$ 收益矩阵 $M$（$N$ 条备选策略/参数组合在 $T$ 期的收益率序列）；
2. 按行将 $M$ 等分为偶数 $S$ 个连续子矩阵 $M_1, \dots, M_S$，每个维度为 $(T/S) \times N$（保留子块内部时序结构）；
3. 穷举从 $S$ 个子矩阵中任取 $S/2$ 个的组合集 $C_S$，总组合数为 $\binom{S}{S/2}$（例：$S=16 \Rightarrow \binom{16}{8}=12870$）；
4. 对每个组合 $c \in C_S$：
   - 拼接选中的 $S/2$ 块为“训练集” $J$，补集 $S/2$ 块为“测试集” $\bar J$（两者严格等长 $\frac{T}{2} \times N$）；
   - 计算 $J$ 中各列评价指标（如夏普比率 $SR$ 或指数增强信息比率 $IR$），选出最优策略 $n^* = \arg\max_n SR_n(J)$；
   - 计算 $n^*$ 在测试集 $\bar J$ 中的评价指标排名。按原文**降序口径**（第 1 名最优，第 $N$ 名最差）：
     $$\omega_c = \frac{\mathrm{Rank}_{\text{desc}}(n^*)}{N+1} \in (0, 1), \qquad \lambda_c = \log\!\left(\frac{\omega_c}{1 - \omega_c}\right)$$
   - 注：若改用升序口径（Bailey et al. 2017 原文，越大越优），则 $\omega_{\text{asc}} = 1 - \omega_{\text{desc}}$，过拟合判定为 $\omega_{\text{asc}} < 0.5$ / $\lambda_{\text{asc}} < 0$；两者数学完全等价。
5. 统计 $n^*$ 落入测试集后半区的概率（即 PBO，降序口径 $\omega_c \ge 0.5$）：
   $$\mathrm{PBO} = P\big[SR_{n^*}(\bar J) < \mathrm{ME}(SR(\bar J))\big] = \frac{\#\{\omega_c \ge 0.5\}}{\binom{S}{S/2}} = \frac{\#\{\lambda_c \ge 0\}}{\binom{S}{S/2}}$$

- **$T/S$ 子块长度选择**：$T/S$ 过大（如 `T/S=48` 时 $S=2$，仅 $\binom{2}{1}=2$ 种组合）会导致结果受偶然性主导；实际建议取**较小的 $T/S$**（如月频 96 个月取 $T/S=6$ 或 $8$，对应 $S=16$ 或 $12$），兼顾块内时序完整性与组合数统计显著性。

### 2.3 三组量化实证案例结果（图表 5、17、20、23）

1. **案例 1：7 种机器学习月频多因子选股模型**（Stacking / SVM / 朴素贝叶斯 / 随机森林 / XGBoost / 逻辑回归 / 神经网络；`2011-02-01`～`2019-01-31` 共 `96` 个月，70 因子，72 个月滚动训练，双边千四/单边千二费率，图表 17）：

| $T/S$（月） | $S$ | 多空组合夏普 PBO | Top 组合夏普 PBO | 指数增强夏普 PBO | 指数增强信息比率 PBO |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `6` | `16` | `13.5%` | `22.4%` | `54.3%` | `46.9%` |
| **`8`** | **`12`** | **`7.4%`** | **`20.6%`** | `48.9%` | **`34.5%`** |
| `12` | `8` | `12.9%` | `30.0%` | `54.3%` | `32.9%` |
| `16` | `6` | `0.0%` | `25.0%` | `45.0%` | `20.0%` |
| `24` | `4` | `0.0%` | `50.0%` | `33.3%` | `16.7%` |
| `48`（样本过少不参考） | `2` | `0.0%` | `50.0%` | `100.0%` | `50.0%` |

   - **关键洞见**：对指数增强组合，评价指标必须用 **IR**（超额夏普）而非绝对净值 SR，否则会因大盘 Beta 干扰误报高过拟合风险（如 `T/S=8` 下 `48.9%` vs `34.5%`）。

2. **案例 2：6 种交叉验证方法月频多因子选股**（K 折 / 时序 / 训练集折半 K 折 / 乱序递进 / 分组时序 / 乱序分组递进，`96` 个月，`12` 折，图表 20）：

| $T/S$（月） | 逻辑回归多空夏普 PBO | XGBoost 多空夏普 PBO |
| :---: | :---: | :---: |
| `6` | `26.5%` | `33.7%` |
| `8` | `49.6%` | `31.3%` |
| `12` | `44.3%` | `38.6%` |
| `16` | `40.0%` | `15.0%` |
| `24` | `33.3%` | `33.3%` |
| `48`（不参考） | `0.0%` | `50.0%` |

   - XGBoost 的 PBO 整体低于逻辑回归，进一步印证复杂学习器搭配分组时序 CV 的增益真实可靠。

3. **案例 3：50ETF（510050.OF）双均线择时模型**（短均线 `5,7,…,29`、长均线 `6,8,…,30`，`2005-04-01`～`2019-03-29` 共 `168` 个月，单边万 2.5 费率，图表 23）：

| $T/S$（月） | 7 组参数（最优 `[11,30]`）夏普 PBO | 91 组参数（最优 `[11,24]`）夏普 PBO |
| :---: | :---: | :---: |
| `12` | `77.7%` | `66.6%` |
| `14` | `80.1%` | `64.8%` |
| `21` | `74.3%` | `57.1%` |
| `28` | `80.0%` | `70.0%` |
| `42` | `50.0%` | `83.3%` |

   - **核心警示**：无论少量精选还是网格穷举，单标的择时参数优化的 PBO 高达 **`57%~80%`**（远超 `50%` 随机抛硬币阈值！），回测最优均线参数大概率不可样本外复现。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：**原生策略上线门禁工具 (`native`)**。建议作为投研平台因子挖掘（遗传规划/AlphaNet）和模型选型（XGBoost/LightGBM/CatBoost）的强制准入门槛：指增策略一律采用 **IR** 而非 SR 计算 PBO，设定警戒线（如 `PBO < 35%`~`40%`），并固定 $S \in [8, 16]$（对 8~10 年月频约 `T/S=6~12` 月；日频可按 20~60 交易日分块）。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：完全适用 (`direct`)，且**极具警醒价值**——案例 3 显示单品种双均线网格搜索 PBO 可达 `60%~80%`，而实盘 CTA 往往同时调优海龟通道/均线/ATR/止盈止损参数。落地时应将全品种收益矩阵按周/月分块做 CSCV，若单品种最优参数 PBO `>50%`，应强制转向多品种池化参数或等权参数集成（Parameter Ensemble）。
  - **可用 500ms 五档快照近似替代 L3**：不适用（属策略收益矩阵层面的统计过拟合检验）。
  - **依赖逐笔委托无法直接复现**：无。
- **高频做市/执行 (`hft_maker`)**：**直接适用于高频参数准入 (`direct`)**。做市报价偏移、库存惩罚 $\gamma$、撤单阈值与订单簿特征筛选常经历上百组参数回测，极易严重回测过拟合；可将每交易日或每半日作为独立子矩阵 $M_t$（取 $S=12\sim16$），用日内净收益夏普/盈亏回撤比计算 PBO，注意 CSCV 打乱子块忽略了路径依赖（原报告 p. 1 风险提示），需搭配 Deflated Sharpe Ratio（DSR）联合检验。
- **可直接落地的候选因子/信号表达式清单**：
  1. `PBO = count(rank_desc(SR_oos[argmax_n SR_is[n]]) / (N+1) >= 0.5) / C(S, S/2)`（非参数 CSCV 回测过拟合概率，`S` 取偶数 `8~16`）
  2. `logit_omega = log(omega / (1 - omega)), omega = rank_desc(n*) / (N+1)`（PBO 诊断对数几率分布，健康策略应明显左偏 `<0`）
  3. `PBO_IR = CSCV_PBO(excess_ret_matrix, metric=IR, S=12)`（指数增强/相对收益策略专用口径）
