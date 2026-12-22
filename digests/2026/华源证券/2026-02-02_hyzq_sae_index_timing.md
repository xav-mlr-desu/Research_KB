---
schema_version: '2.0'
doc_id: gh_qp_hyzq_sae_index_timing
title: 基于稀疏自编码器（SAE）的宽基指数择时模型——量化择时系列研究之一（含严格无前视复现审计）
source_type: broker_pdf
institution: 华源证券
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: 量化择时系列研究之一
authors:
- 杨怡玲
- 陶文启
report_date: '2026-02-02'
year: '2026'
publish_date: '2026-02-02'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
- futures_index
applicable_assets:
- equity
- futures_index
- etf_lof
- futures_commodity
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: native
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: not_applicable
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- dl_rl_gp_mining
- signal_processing_timing
- cta_trend_momentum
economic_l1:
- ml_composite_meta
- momentum_trend
economic_l2:
- dl_sequence_embedding
- ts_momentum
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- deep_learning
- signal_processing
- time_series_signal
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2026/华源证券/2026-02-02_hyzq_sae_index_timing.md
abstract: 华源证券将 92 维宽基指数日频量价特征经 4 级小波变换去噪后输入监督稀疏自编码器（SAE，联合优化未来 N 日收益预测损失 + 特征重构损失 + KL 散度稀疏惩罚），逐年滚动增量训练多随机种子集成并以 ±k（0.2%）迟滞阈值输出多空择时信号。研报在 2020–2025（T 日收盘出信号、T+1 收盘成交、零费率）报告中证 500 多空年化 43.86%（夏普 2.07 / 回撤 -14.00%）、只做多 23.30%；中证 1000 多空 51.21%（夏普 2.12）；中证 2000 只做多 32.56%。QuantsPlaybook 提供了高水准的严格无前视复现（256 日因果 db4 小波 reflect 延拓、跨边界标签 gap 清除、折内标准化），在中证 500 上实跑多空年化收敛至 28.47%（夏普 1.33 / 回撤 -27.50%）、只做多 17.86%（夏普 1.10），揭示研报超额高度集中于 2024–2025 且未披露关键超参、空头收益采用倒数口径且阈值抬升并未提高样本外收益。
---

# 基于稀疏自编码器（SAE）的宽基指数择时模型——量化择时系列研究之一（含严格无前视复现审计）

## 1. 元数据与来源说明

- **报告标题**：基于稀疏自编码器的指数择时模型——量化择时系列研究之一
- **作者与机构**：杨怡玲（S1350525090004）、陶文启（S1350525100001），华源证券研究所（金工专题报告）
- **发布日期**：`2026-02-02`
- **来源仓库**：`hugo2046/QuantsPlaybook`（`commit: 3906182`）
- **本地路径**：
  - 研报全文：`raw_sources/github/track_b/QuantsPlaybook/C-择时类/基于稀疏自编码器的指数择时/docs/20260202-华源证券-量化择时系列研究之一：基于稀疏自编码器的指数择时/20260202-华源证券-量化择时系列研究之一：基于稀疏自编码器的指数择时.md`（565 行完整 Markdown + 全套图表）
  - 复现代码：`src/{model,factor_algo,splitter,generator,analyze}.py`、`notebook/hy_sae_timing.ipynb` 及 12 份单元测试 `tests/test_*.py`
- **核验口径**：完整精读研报全文 25 张图表数据，逐行审计 `model.py`、`factor_algo.py`、`splitter.py`、`generator.py` 及 `hy_sae_timing.ipynb` 实跑结果。

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 92 维特征 + 4 级小波去噪 + 监督稀疏自编码器（SAE）

1. **92 维指数日频量价特征（Section 2.2）**：覆盖四大类——基础 K 线（OHLC/前收、开/收、换手率、振幅及其滚动均值/分位）、多周期均线及均线相对位置、滚动收益率与换手率波动率、技术指标（RSI = N 日涨幅绝对值和 / 跌幅绝对值和；OBV = N 日涨跌符号×换手率之和；标准 MACD = DIF - DEA，12/26/9）。
2. **4 级小波变换去噪（Section 2.3，$J=4$）**：
   $$x(t) = \sum_k s_{J,k}\varphi_{J,k} + \sum_k d_{J,k}\psi_{J,k} + \cdots + \sum_k d_{1,k}\psi_{1,k}$$
   去除最高频噪声分量 $d_1$ 后重构（注：研报未披露小波基、边界延拓模式及是否滚动因果计算！）。
3. **监督稀疏自编码器损失函数（Section 2.1）**：
   $$\text{code}_i = \operatorname{Encoder}(x_i), \quad \hat{x}_i = \operatorname{Decoder}(\text{code}_i), \quad \hat{y}_i = \operatorname{Predictor}(\text{res}_i)$$
   $$\operatorname{Loss} = \frac{1}{N}\sum_{i=1}^N \left[\mathcal{J}(y_i, \hat{y}_i) + \lambda_1 \mathcal{L}(x_i, \hat{x}_i) + \lambda_2 \sum_j \left(\rho\log\frac{\rho}{\rho_j} + (1-\rho)\log\frac{1-\rho}{1-\rho_j}\right)\right]$$
   其中 $\rho_j$ 为 batch 内第 $j$ 编码神经元平均激活率，$\rho$ 为稀疏目标；每年滚动增量训练并集成多随机种子（不同 seed 预测两两相关性多在 `70%` 以上，最低 `59.48%`）。
4. **迟滞阈值交易规则（Section 4）**：
   - `T` 日收盘预测未来 $N$ 日涨跌幅 $\hat{y}_t$；当 $\hat{y}_t > k$ 做多、$\hat{y}_t < -k$ 做空、$|\hat{y}_t| \le k$ 维持前一日仓位（默认 $k=0.2\%$）；
   - **`T+1` 收盘价成交（无交易费用）**；做多日收益 $C_{t+2}/C_{t+1} - 1$，**做空日收益被研报定义为倒数口径 $C_{t+1}/C_{t+2} - 1$**（非标准负收益 $-(C_{t+2}/C_{t+1}-1)$）。

### 2.2 研报结果 vs QuantsPlaybook 严格无前视复现对比（`2020-01-01 ~ 2025-12-31`, $k=0.2\%$）

| 指数与方向 | 研报年化收益 | 研报夏普 / Calmar | 研报最大回撤 | **无前视代码复现（10-seed 中证 500）** |
| :--- | :---: | :---: | :---: | :--- |
| 中证 500 多空（表 7 / 表 5） | `43.86%` *(表 5 为 `43.21%`, 216 次)* | `2.07 / 3.13` | `-14.00%` | **年化 `28.47%` / 波动 `21.36%` / 夏普 `1.33` / 回撤 `-27.50%` / Calmar `1.04` / 116 次** |
| 中证 500 只做多（表 9） | `23.30%` | `1.39 / 1.45` | `-16.04%` | **年化 `17.86%` / 夏普 `1.10` / 回撤 `-24.85%` / 58 次** |
| 中证 500 只做空（表 10） | `16.68%` | `1.28 / 1.17` | `-14.30%` | **年化 `9.00%` / 夏普 `0.65` / 回撤 `-26.46%` / 58 次** |
| 中证 1000 多空（表 15 / 表 13） | `51.21%` *(表 13 为 `50.47%`, 246 次)* | `2.12 / 1.71` | `-30.03%` | 未复现（受 TuShare 历史换手起点限制） |
| 中证 1000 只做多 / 只做空 | `26.00%` / `20.01%` | `1.41` / `1.27` | `-22.08%` / `-19.85%` | 未复现 |
| 中证 2000 只做多（表 22） | `32.56%` *(表 21 为 `32.40%`)* | `1.62 / 1.27` | `-25.59%` | 未复现 |
| 中证全指只做多（表 23） | `18.83%` *(表 21 为 `18.74%`)* | `1.26 / 1.11` | `-16.95%` | 未复现 |

### 2.3 研报缺口与高水准代码审计要点

与仓库内其他含前视 Bug 的旧代码截然不同，本专题的 `src/` 工程实现极为严谨（含完整单元测试），并反向揭示了研报 5 大隐藏缺口：
1. **研报未披露多项核心超参**：隐藏层宽度（复现假设 `hidden=64, code=16`）、预测周期 $N$（复现假设 `horizon=5, skip=1` 对齐 `C[t+6]/C[t+1]-1`）、小波基（假设 `db4`）与损失权重（预注册选定 `λ1=0.1, λ2=0.1, ρ=0.05` 满足训练末激活 $\le 2\rho$）；且研报 §2.1 写“5 个 seed”、§3.2 写“10 个 seed”、§4 未交代集成个数；
2. **因果小波去噪边界陷阱（`factor_algo.py` 精彩工程洞察）**：若按常见做法对全历史一次性小波去噪即引入严重前视泄漏；而在 256 日历史滑动窗只取末端重构值时，PyWavelets 默认 `symmetric`/`smooth` 延拓会让末端 $D_1$ 结构性趋零（几乎不去噪，仅去掉 ~4% 能量），必须改用 **`mode="reflect"`**；
3. **严格边界标签清除（`splitter.py`）**：`AnnualExpandingSplit` 显式设置 `gap = label_skip + horizon`，清除折末标签跨入测试年的训练行，并在每折内独立拟合 `SimpleImputer + StandardScaler`；
4. **收益集中与阈值失效警示**：严格无前视复现下中证 500 多空年化由 `43.86%` 大幅收敛至 `28.47%`（回撤放大近一倍至 `-27.50%`），且收益极度集中于 2024（`+91.71%`）与 2025（`+39.58%`），2020 年亏损 `-0.91%`；同时抬高阈值 $k$（`0%→0.2%→0.4%`）虽降交易次数（`146→116→92`）并略降回撤，却使年化收益单调下降（`29.76%→28.47%→26.85%`），与研报“$k=0.2\%$ 提升收益”的结论相反；
5. **研报内部口径瑕疵**：(a) 表 5/13/21 汇总年化与表 7/15/22/23 分年汇总年化相差 `0.1–0.7pct`；(b) 零交易费用；(c) 做空收益用倒数 $C_{t+1}/C_{t+2}-1$ 而非标准期货空头损益。

---

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：
  - *可直接复用其防泄漏工程范式与 SAE 择时框架*：`causal_wavelet(..., mode='reflect')` + `AnnualExpandingSplit(gap=skip+horizon)` + 监督 SAE（KL 稀疏惩罚防小样本过拟合）+ 多 seed 集成 + 迟滞阈值可作为 `Ashare_LFT` 宽基 ETF（500ETF/1000ETF）仓位择时叠加模块；上线前必须补充真实交易费用（ETF 万 1–2，或股指期货基差展期成本）并考察 2024 年外普通年份的稳健性。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - *可直接用于分钟/日频 CTA*：**原生适配股指期货（IC/IM/IF）双向多空择时，并可直接迁移至高流动性商品期货主力合约！** 期货无做空限制、换手成本极低，与本策略双向多空逻辑完美契合；迁移商品期货时，将 `turn` 替换为 `volume / open_interest`（成交持仓比），并加入**波动率倒数仓位缩放**和**期货贴水/展期真实收益序列**替代现货指数。
  - *可用 500ms 五档快照近似替代 L3*：无微观盘口依赖。
  - *依赖逐笔委托无法直接复现*：无。
- **高频做市/执行（`hft_maker`）**：不适用。
- **可直接落地的候选模型/组件清单**：
  1. `Causal_Reflect_Wavelet_D1Drop`: 256 日因果滑动窗 4 级 `db4` 小波（`mode='reflect'`）清零 $D_1$ 取末端重构；
  2. `Supervised_KL_SAE_Ensemble`: 联合损失 $\mathcal{J}(y,\hat{y}) + \lambda_1\text{MSE}(x,\hat{x}) + \lambda_2\text{KL}(\rho\|\bar{h})$ 的多 seed（5–10）均值预测器；
  3. `Hysteresis_Threshold_Signal`: $\pm k$ 死区迟滞切换（抑制震荡期换手，同时保留连续预测值用于仓位缩放）。
