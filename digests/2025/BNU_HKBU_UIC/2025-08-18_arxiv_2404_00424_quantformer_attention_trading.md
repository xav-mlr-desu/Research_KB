---
schema_version: '2.0'
doc_id: arxiv_2404_00424
title: 'Quantformer：从注意力机制到量化选股收益（Quantformer: From Attention to Profit with a Quantitative Transformer Trading Strategy）'
source_type: academic_paper
institution: BNU_HKBU_UIC
institution_type: academic
source_channel: arXiv / Beijing Normal-Hong Kong Baptist University (BNBU)
series: Deep Factor Selection Series
authors:
- Zhaofeng Zhang
- Banghao Chen
- Shengxin Zhu
- Nicolas Langrené
report_date: '2025-08-18'
year: '2025'
publish_date: '2025-08-18'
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
- fx_crypto
migration_matrix:
  cn_equity: native
  futures_commodity: adapt_needed
  futures_index: adapt_needed
  futures_treasury: not_applicable
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- dl_rl_gp_mining
- crowding_sentiment_timing
economic_l1:
- ml_composite_meta
- liquidity_microstructure
economic_l2:
- dl_sequence_embedding
- turnover_amihud_illiq
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- deep_learning
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- arXiv:2404.00424v3
source_url: https://arxiv.org/abs/2404.00424
digest_rel_path: digests/2025/BNU_HKBU_UIC/2025-08-18_arxiv_2404_00424_quantformer_attention_trading.md
abstract: 提出面向数值型量价金融数据的改良 Transformer 架构 Quantformer：移除词嵌入、位置编码与自回归掩码解码器，以线性嵌入层直接处理滚动 20 期双通道横截面 Z-score 标准化矩阵（累计收益率 + 累计换手率），输出下期收益经验分位数概率分布（MSE 损失）。在 2010-01 至 2023-05 中国 A 股 4,601 只沪深股票（2010–2019 训练，2020-01–2023-05 样本外测试，保守手续费 0.3%，仅做多）及月/周/日三种频率下对比聚宽 100 个传统量价因子。QF Month 1（ϱ=3, φ=0.2，剔除空标签）取得年化收益 17.35%、超额收益 19.43%（相对沪深300）、换手 26.09%、胜率 57.8%、夏普 0.915、Alpha 0.162、99% VaR 2.81%，全面位列 101 个因子之首（其余 100 因子均值年化 -3.78%、夏普 -0.36）；收紧训练尾部标签至前/中/后 1%（QF 1%）进一步实现年化收益 24.71%、超额 35.74%、夏普 0.967、Alpha 0.249。报告同时记录了原文多处表格间数值不一致及基准无风险利率采用 LIBOR 等审慎复现提示。
---

# Quantformer：从注意力机制到量化选股收益（Quantformer: From Attention to Profit with a Quantitative Transformer Trading Strategy）

## 1. 元数据与来源说明

- **论文标题**：Quantformer: from attention to profit with a quantitative transformer trading strategy
- **作者**：Zhaofeng Zhang, Banghao Chen（共一）, Shengxin Zhu, Nicolas Langrené（共通讯）
- **主导机构**：Beijing Normal-Hong Kong Baptist University（BNBU，原北师大-浸大联合国际学院 UIC，广东珠海）；合著者兼属 University of Michigan 与 NUS
- **版本与日期**：`arXiv:2404.00424v3 [q-fin.MF]`, 2025-08-18（Preprint submitted Aug 19, 2025；共 40 页；原文件名标注 `Zhang2024` 对应 v1 初版年份）
- **原始 PDF**：`67_Quantformer_Attention_Trading_Zhang2024.pdf`
- **来源链接**：`https://arxiv.org/abs/2404.00424`
- **官方代码**：`https://github.com/zhangmordred/QuantFormer`
- **核验方式**：全文 `pdftotext -layout` 逐行核验式 (1)–(20)、Tables 1–4、Algorithm 1 与 Appendix A（100 个聚宽因子完整表），并对 PDF 第 12 页（Figure 3 架构图）与第 24 页（Figure 4 净值曲线）进行图像视觉复核。
  - **审慎核验提示（原文多处不一致/符号瑕疵，复现必查官方源码）**：
    1. **CSI 300 基准收益符号**：Table 3/4/Appendix A 均列 `AR = 1.77%`（`SR = -0.015` 或 Appendix A `0.009`），但第 23 页正文写 `-1.77%`（且从 QF Month 1 `AR=17.35%, AER=19.43%` 反推基准近似 `-2%` 量级，存在几何/算术或符号口径差异）；
    2. **Table 3/4 与 Appendix A 数值差异**：`QF 10%` SR 为 `0.574` vs `0.754`；`QF 1%` AER 为 `35.74%` vs `35.34%`、VaR 为 `3.048%` vs `3.35%`；`QF Day 3` SR/Alpha/VaR 为 `0.281/0.092/4.02` vs `0.284/0.098/1.02`；`Week 1` Alpha 为 `-0.030` vs `-0.003`；
    3. **无风险利率与成本假设**：A 股回测夏普比率却使用美元 LIBOR 作为无风险利率 $R_f$；手续费设定保守为 `0.3%`（未明示单边/双边）；
    4. **公式排版错误**：第 14 页标签条件写 `(i-1)(\varrho+\xi)`（应为 `(i-1)(\varphi+\xi)`）；式 (8) 连写三次 `W_h^Q`；式 (16) / Algorithm 1 权重分子出现跨期指示向量乘积 $\tilde{y}_n^{t-1}\cdot\Phi^\top\cdot\tilde{y}_n^t$（疑似持仓交集或排印笔误）；
    5. **传统因子平均口径**：正文第 23 页称 100 传统因子均值 AR `-3.78%`、SR `-0.36`、MD `44.88%`（Appendix A 末行含 QF 在内总均值 AR `-2.92%`、SR `-0.32`、MD `43.61%`）。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 输入张量、标准化与分位数标签（Section 3.2）

- **滚动 20 期双通道输入矩阵**（式 1–3）：对股票 $n$ 在时刻 $t$ 构造 $X_n^t \in \mathbb{R}^{20\times 2}$，每一行为该时间步（月/周/日）的**累计收益率**与**累计换手率**：
  $$r_n^{t-m} = \frac{p_n^{t-m} - p_n^{t-m-1}}{p_n^{t-m-1}}, \qquad v_n^{t-m} = \sum_i v_{n,i}^{t-m}, \qquad x_n^{t-m} = [r_n^{t-m}, v_n^{t-m}]$$
- **横截面 Z-score 标准化**（式 4–5，不剔除离群值）：$\tilde{x}_n^t = (x_n^t - \mathbb{E}[x^t])/\mathrm{std}[x^t]$。
- **经验分位数 One-Hot 标签**（式 6）：计算下期横截面收益经验 CDF $\Psi(r_n^{t+1}) = \frac{1}{N}\sum_{i=1}^N \mathbf{1}\{r_i^{t+1}\le r_n^{t+1}\}$；给定组数 $\varrho\in\{3,5\}$ 与组宽 $\varphi\in\{0.2, 0.1, 0.05, 0.01\}$，间隔 $\xi = \frac{1-\varphi\varrho}{\varrho-1}$：
  - 例 $\varrho=3, \varphi=0.2$（$\xi=0.2$）：前/中/后 20% 分别标记 `[1,0,0]`/`[0,1,0]`/`[0,0,1]`，中间过渡带 `[0.2,0.4)` 与 `[0.6,0.8)` 标记零向量 `[0,0,0]`（`w/o` 试验剔除，`w/` 试验保留）；
  - 例 $\varrho=5, \varphi=0.2$（$\xi=0$）：严格五等分无空标签。

### 2.2 Quantformer 架构与超参数（Section 3.3–3.5 & 4.3）

相对原版 Transformer 做三项关键改造：① 线性嵌入层 $X_i' = X_i W_E + \theta_E$（$W_E \in \mathbb{R}^{2\times d}$）替代词嵌入；② **移除位置编码**；③ 移除解码器自回归结构与因果掩码，输出 Softmax 概率分布 $\hat{Y}_n^t \in \mathbb{R}^\varrho$，使用 MSE 损失（式 13）：$\mathrm{MSELoss} = \frac{1}{N}\sum_{i=1}^N \|y_i^t - \hat{y}_i^t\|_2^2$。

- **网格搜索固定超参**（PyTorch，RTX 2070 / A100）：隐层维度 `d = 16`，注意力头数 `H = 16`，层数 `L = 6`，Adam 优化器，学习率 `0.001`，`batch_size = 64`，`50 epochs`。
- **数据集**（Section 4.1 & Table 2）：AKShare + Tushare 获取沪深 `4,601` 只 A 股复权收盘价与换手率（`2010-01` 至 `2023-05`；`2010–2019` 训练，`2020-01–2023-05` 测试）。训练截面/样本数：月频 `100` 截面（`85,490` / `142,409`）、周频 `466` 截面（`455,157` / `758,300`）、日频 `2,420` 截面（`3,586,435` / `5,140,279`）。

### 2.3 样本外核心绩效（Tables 3–4 & Appendix A，2020-01 至 2023-05）

| 策略 | 频率 / $\varrho$ / 空标签 | 年化收益 AR | 年化超额 AER | 换手 TR | 胜率 WR | 夏普 SR | Alpha | Beta* | MDD* | 99% VaR |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **QF Month 1 (20%)** | 月 / 3 / w/o | **17.35%** | **19.43%** | 26.09% | 57.8% | **0.915** | **0.162** | 0.588 | 18.35% | 2.81% |
| QF Month 2 | 月 / 3 / w/ | 9.91% | 13.86% | 51.69% | 49.3% | 0.289 | 0.102 | 0.684 | 26.77% | 3.61% |
| QF Month 3 | 月 / 5 / w/o | 7.37% | 9.91% | 32.33% | 51.6% | 0.246 | 0.064 | 0.483 | 17.33% | 2.30% |
| QF Week 1 | 周 / 3 / w/o | -0.83% | 1.31% | 7.13% | 46.4% | -0.236 | -0.030 | 0.726 | 29.31% | 3.05% |
| QF Week 2 | 周 / 3 / w/ | 7.49% | 10.81% | 1.18% | 49.2% | 0.160 | 0.085 | 0.792 | 29.08% | 3.73% |
| QF Week 3 | 周 / 5 / w/o | 12.30% | 12.73% | 1.39% | 54.4% | 0.372 | 0.116 | 0.793 | 29.86% | 3.77% |
| QF Day 1 | 日 / 3 / w/o | 7.89% | 11.40% | 6.71% | 43.1% | 0.181 | 0.090 | 0.834 | 29.15% | 3.92% |
| QF Day 2 | 日 / 3 / w/ | 10.23% | 10.94% | 6.51% | 44.4% | 0.279 | 0.097 | 0.819 | 30.02% | 3.91% |
| QF Day 3 | 日 / 5 / w/o | 9.81% | 10.03% | 5.57% | 44.6% | 0.281 | 0.092 | 0.801 | 30.10% | 4.02% |
| **QF 10%** | 月 / 3 / $\varphi=0.1$ | 13.12% | 17.73% | — | **61.8%** | 0.574† | 0.128 | 0.594 | 18.32% | 2.023% |
| **QF 5%** | 月 / 3 / $\varphi=0.05$ | 12.59% | 16.02% | — | 61.0% | 0.630 | 0.117 | 0.504 | **13.30%** | **2.015%** |
| **QF 1%** | 月 / 3 / $\varphi=0.01$ | **24.71%** | **35.74%** | — | 53.3% | **0.967** | **0.249** | 0.667 | 23.28% | 3.048% |
| 100 传统因子最优（MAC60） | 月 / — | 11.10% | 13.72% | — | 53.8% | 0.243 | 0.120 | 0.987 | 28.61% | 4.34% |
| CSI 300 基准 | — | 1.77%‡ | — | — | — | -0.015 | — | — | — | 3.19% |

*注：`*` Beta 与 MDD 列引自 Appendix A；`†` Appendix A 报告 `QF 10%` SR 为 `0.754`；`‡` 正文第 23 页写作 `-1.77%`。其余 100 因子正文均值：AR `-3.78%`, AER `-2.15%`, SR `-0.36`, MDD `44.88%`, 波动 `0.26`。*

**关键特征**：月频显著强于周/日频（且剔除中间噪音带的 `w/o` 设定与极端尾部标签 `QF 1%` 最具爆发力，但需注意 `QF 1%` 持股集中度高、实盘容量受限）；同时全系列 Quantformer 因子对沪深 300 的 Beta 仅 `0.483–0.834`，显著低于传统量价因子均值（约 `0.96`）。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：**原生数据集验证（native）**！但实盘复现前必须：① 核查 GitHub 源码中 `Algorithm 1` 的跨期权重公式与 0.3% 手续费定义，排除潜在前视或幸存者偏差（未披露退市/ST/停牌涨跌停可交易性过滤）；② 改用中国无风险利率并增加行业/市值中性化与滚动重训（原文仅一次训练 2010–2019 静态外推 3.4 年，实盘需年度/季度滚动）；③ “只取头部+尾部极端样本训练（剔除中间噪音）”的 **Tail-focused Label Pruning** 技巧极适合低信噪比 A 股选股深度学习。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：需改造输入通道（`adapt_needed`）：商品/股指期货无“流通股本换手率”，须将换手率替换为**成交量/持仓量比（Vol/OI）**或滚动成交额 Z-score，并将横截面股票排名改造为 40–60 品种横截面多空分位数（可对称做多前 20%、做空后 20%）。
  - **可用 500ms 五档快照近似替代 L3**：不适用（原模型为月/周/日频）。
  - **依赖逐笔委托无法直接复现**：无。
- **高频做市/执行 (`hft_maker`)**：不适用（月/周/日频截面排序框架，且 6 层 16 头 Transformer 无盘口因果结构）。但“去位置编码 + 数值线性投影 + 横截面标准化双通道”可作为轻量化日内多品种横截面特征编码器参考。
- **可直接落地的候选因子/信号表达式清单**：
  1. `QF_Month1_20pct`: $\varrho=3, \varphi=0.2$, 剔除空标签, 20 月滚动 $[\tilde{r}, \tilde{v}]$ 序列输入 6L-16H Transformer
  2. `QF_1pct_Tail`: $\varrho=3, \varphi=0.01$（极端尾部二分类/三分位提纯训练）
  3. `QF_Week3_5bin`: $\varrho=5, \varphi=0.2$, 20 周输入五分位排序
  4. `QF_Day2_Null`: $\varrho=3, \varphi=0.2$, 保留零向量空标签, 20 日输入
  5. `QF_Ret_Turnover_Seq`: $\tilde{X}_n^t = \{\mathrm{CSZScore}([r_n^{t-m}, v_n^{t-m}])\}_{m=19}^0 \in \mathbb{R}^{20\times 2}$
