---
schema_version: '2.0'
doc_id: pdf_htsc_ind10_cov_uncond_2019
title: 不同协方差估计方法对比分析——华泰行业轮动系列报告之十
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券研究所
series: 华泰行业轮动系列报告
authors:
- 林晓明
- 李聪
- 刘志成
- 王佳星
report_date: '2019-11-05'
year: '2019'
publish_date: '2019-11-05'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- multi_asset
applicable_assets:
- multi_asset
- equity
- futures_commodity
- futures_index
- futures_treasury
- etf_lof
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: direct
  options: adapt_needed
research_domain: portfolio_risk
strategy_tracks:
- allweather_risk_parity
- industry_rotation
- cs_multifactor
economic_l1:
- volatility_higher_moments
- macro_cross_asset
economic_l2:
- realized_vol_idiosyncratic
- style_risk_beta
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- statistical_econometric
- convex_portfolio_opt
- closed_form_formula
kb_status: tier1_verified
external_report_ids:
- '3970141'
source_url: local://raw_sources/github/track_b/huatai-finengi-report/【华泰金工】行业轮动系列之十：不同协方差估计方法对比分析.pdf
digest_rel_path: digests/2019/华泰证券/2019-11-05_htsc_ind10_cov_unconditional.md
abstract: 华泰行业轮动系列第 10 篇（林晓明/李聪/刘志成/王佳星，2019-11-05）建立模拟数据（特征值分布/Frobenius PRIAL/Sigma 范数）与真实数据（特征向量偏差统计量 B/样本外最小波动组合/目标 5% 波动组合，2007–2019）双轨评估体系，横评 4 大类 13 种无条件协方差估计量（样本协方差 SampleCov1/2、Liu 2014 稀疏矩阵 W1/W2/W3、Fan 2013 潜在因子 POET×4、Ledoit-Wolf 线性压缩 LsI/LsCORR/LsMARKET 及随机矩阵非线性压缩 NLsQuEST）。核心工程铁律：(1) 维样比 p/n 阈值律：p/n<0.1 时样本协方差已足够精确（且有偏 SampleCov2 优于无偏）；0.1<p/n<1 时压缩/POET 增益随 p/n 单调扩大；p/n>1 时样本阵奇异，必须用压缩或 POET 保证正定；(2) 纯稀疏矩阵假设在真实金融数据中过强而失效；(3) 分场景最优指南：14 大类资产最小波动在窗宽>=60 时 SampleCov 已最优（0.78%–0.86%），但目标 5% 波动组合中 LsI 单位阵压缩断层第一（5.20% vs SampleCov 7.13%）；28 行业场景压缩类（LsI/LsCORR/NLsQuEST）全面胜过 POET；50–200 个股高维场景 LsMARKET/NLsQuEST/PoetLiuSparseW1 全面碾压样本协方差（200 股 n=250 无卖空限制最小波动由 37.51% 骤降至 18.45%–18.68%，5% 目标波动由 32.58% 骤降至 8.48%–8.64%）。【审计发现】图表 43 限制卖空目标波动优化中 PoetDiagSparse(29.83%) 与 NLsQuEST(15.35%) 出现数值发散尖峰；原文存在 PRAIL/oeplitz/esle 等多处拼写笔误。
---

# 不同协方差估计方法对比分析——华泰行业轮动系列报告之十

## 1. 四大类 13 种无条件协方差估计量与数学本质
设资产维度为 $p$、历史观测长度为 $n$，样本协方差 $S$ 在 $p/n$ 较大时特征值严重发散（最大特征值高估、最小特征值低估，导致优化器严重超配虚假低波方向；$p>n$ 时矩阵不满秩不可逆）。报告系统对比四类改进方案：
1. **样本协方差**：`SampleCov1`（无偏 $1/(n-1)$）与 `SampleCov2`（有偏 $1/n$，模拟证实 `SampleCov2` 范数误差更小）。
2. **稀疏矩阵（Liu 2014 正定自适应软阈值相关阵）**：求解 $\min_\Sigma \frac{1}{2}\|\Sigma-\hat{\Sigma}_s\|_F^2 + w|W\circ\Sigma|_{1,\text{off}}$，s.t. $\Lambda_{\min}(\Sigma)>0, \Sigma_{jj}=1$，测试三种惩罚权重 `LiuSparseW1` ($W_{jk}=1$)、`W2` ($(|S_{jk}|+1/n)^{-1}$)、`W3` ($(|\hat{\Sigma}^{\text{STO}}_{jk}|+1/n)^{-1}$)。
3. **潜在因子模型（Fan 2013/2015 POET 主成分正交补）**：按 Bai & Ng (2002) 信息准则确定潜在因子数 $\hat{k}$，分解为 $\hat{\Sigma}_k = \sum_{j=1}^k b_j \mu_j \mu_j' + S_k^w$（前 $k$ 主成分保留、残差正交补 $S_k$ 稀疏化），衍生 `PoetDiagSparse` 与 `PoetLiuSparseW1/W2/W3`。
4. **贝叶斯压缩估计（Ledoit & Wolf）**：
   - **线性压缩** $\hat{\Sigma} = \alpha F + (1-\alpha) S$：目标先验阵 $F$ 分别为样本均值单位阵（`LsI`: $\mu I$）、常相关系数阵（`LsCORR`: $f_{ij}=\bar{r}\sqrt{s_{ii}s_{jj}}$）、单指数市场模型（`LsMARKET`: $\sigma_{\text{mkt}}^2 \beta\beta' + D$）；
   - **非线性压缩（`NLsQuEST`）**：无需指定目标矩阵 $F$，基于随机矩阵理论 Stieltjes 变换直接非线性收缩每个样本特征值 $b_i \to \hat{d}_i$，在特征值间隔较密的真实场景（Type 2–4）优于线性压缩。

## 2. 真实市场实证精华（2007–2019，月频调仓，无卖空限制为核心评估基准）
> 注：报告援引 Jagannathan & Ma (2003) 指出，施加非负卖空约束本身等价于对协方差做隐式压缩，因此**无卖空约束**更能暴露协方差估计量真实精度差异。

| 资产场景（无卖空限制） | 窗宽 $n$ | `SampleCov` | `LiuSparseW1` | `PoetLiuSparseW1` | `LsI` | `LsCORR` | `LsMARKET` | `NLsQuEST` | 最优推荐 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **14 大类资产 — 最小波动(%)** | `20 / 60 / 150` | `1.37` / **`0.86`** / **`0.78`** | **`1.20`** / `1.06` / `0.99` | `1.60` / `1.08` / `1.05` | `3.43` / `2.02` / `1.62` | `1.22` / `1.06` / `0.95` | `1.25` / `1.03` / `0.91` | `1.99` / `1.23` / `0.97` | $n\ge 60$ 直接用 **`SampleCov`** |
| **14 大类资产 — 目标 5% 波动(%)** | `20 / 60 / 150` | `23.41` / `8.63` / `7.13` | `11.45` / `8.14` / `7.39` | `25.59` / `9.78` / `8.27` | **`7.41`** / **`6.10`** / **`5.20`** | `11.44` / `7.60` / `6.63` | `12.16` / `7.85` / `6.74` | `8.30` / `6.64` / `6.16` | **`LsI`** 绝对碾压（限空 $n=100$ 精准 **`5.05%`**） |
| **28 申万行业 — 最小波动(%)** | `60 / 100 / 300` | `25.65` / `22.65` / `21.13` | `23.53` / `21.82` / `22.08` | `22.71` / `21.86` / `21.41` | **`20.30`** / `20.31` / `20.80` | `21.24` / **`20.26`** / **`20.79`** | `20.74` / `20.70` / `20.93` | `20.39` / `20.43` / `20.84` | **`LsI` / `LsCORR` / `NLsQuEST`** |
| **28 申万行业 — 目标 5% 波动(%)** | `60 / 200 / 300` | `12.01` / `7.20` / `6.83` | `8.53` / `6.52` / `6.39` | `10.05` / `7.48` / `7.30` | **`7.06`** / `6.45` / `6.37` | `7.79` / **`6.42`** / **`6.34`** | `8.21` / `6.87` / `6.65` | `7.53` / `6.64` / `6.51` | **`LsCORR`** / **`LsI`** |
| **200 只个股 — 最小波动(%)** | `250 / 400 / 500` | `37.51` / `23.84` / `22.22` | `29.02` / `23.05` / `22.83` | `18.59` / `19.19` / `19.81` | `23.09` / `21.60` / `21.16` | `19.82` / `19.62` / `19.76` | **`18.45`** / **`18.53`** / **`18.89`** | `18.68` / `18.55` / **`18.89`** | **`LsMARKET` / `NLsQuEST` / `POET-W1`** |
| **200 只个股 — 目标 5% 波动(%)** | `250 / 400 / 500` | `32.58` / `12.72` / `10.64` | `27.68` / `18.51` / `20.93` | `9.99` / `9.04` / `9.09` | `13.34` / `10.47` / `9.56` | `8.64` / `7.93` / `7.68` | `9.00` / `8.23` / `7.95` | **`8.48`** / **`7.82`** / **`7.54`** | **`NLsQuEST` / `LsCORR`** |

## 3. 核心工程决策律与审计发现
1. **维样比 $p/n$ 黄金分界线**：
   - `$p/n < 0.1$`：`SampleCov` 已足够精准，复杂模型增益极微；
   - `$0.1 < p/n < 1$`：压缩估计与 POET 优势随 $p/n$ 增大急剧放大；
   - `$p/n > 1$`：`SampleCov` 奇异不可求逆，必须用压缩估计或 POET 保证正定。
2. **模型假设匹配决定成败**：
   - **纯稀疏矩阵**假设协方差非对角元素大多为 0，在股票/行业强共涨场景严重失真；
   - **POET** 需要“强公共因子 + 条件稀疏残差”，故在大类资产（股/债/商缺乏单一强共因子）失效，但在高维个股极强（且全 1 权重 `PoetLiuSparseW1` 最优）；
   - **先验匹配反转**：大类资产适合单位阵 `LsI`（各资产异质性强），个股/行业适合 `LsCORR` / `LsMARKET` / `NLsQuEST`。
3. **【审计警示】**：
   - 图表 43（200 股限制卖空 5% 目标波动）中，`PoetDiagSparse`($n=250$ 暴涨至 `29.83%`)、`PoetLiuSparseW2/W3`($n=250$ `26%–28%`) 及 `NLsQuEST`($n=500$ 突跳至 `15.35%`) 均出现优化器收敛/数值异常尖峰，实盘采用目标波动无权重和约束优化时**务必加特征值下界截断与权重范数正则**；
   - 原文多处排版笔误：第 19 页图表 15 `PRAIL`（应为 `PRIAL`）、图表 16 `oeplitz`（漏 `T`）、band 公式 `esle`（`else`）、表 35 左上角漏字误印 `s`。

## 4. 跨资产 / 期货迁移评估
- **商品期货 / 跨资产 CTA 组合优化核心基础设施（`direct`）**：国内活跃商品期货约 `40–60` 个品种，若用 `60–250` 日滚动窗口估算风险平价、MVO 或因子 ICIR 加权协方差，$p/n$ 恰好落在 **`0.2–1.0` 的高误差重灾区**！直接引入 **`LsCORR` / `NLsQuEST`（同资产内多品种 CTA）** 或 **`LsI`（股/债/商大类目标波动控险）** 可将样本外真实波动偏差压缩 `30%–70%`，且计算开销极低、严格保证正定。
