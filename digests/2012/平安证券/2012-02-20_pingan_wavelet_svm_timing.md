---
schema_version: '2.0'
doc_id: gh_qp_pingan_wavelet_svm_timing
title: 量化择时系列二：水致清则鱼自现——小波分析与支持向量机择时研究
source_type: broker_pdf
institution: 平安证券
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: 量化择时系列二
authors:
- 王韧
- 周谧
- 程宁巧
report_date: '2012-02-20'
year: '2012'
publish_date: '2012-02-20'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- futures_index
- futures_commodity
- futures_treasury
migration_matrix:
  cn_equity: native
  futures_commodity: adapt_needed
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- signal_processing_timing
- dl_rl_gp_mining
economic_l1:
- ml_composite_meta
- momentum_trend
economic_l2:
- multi_factor_combiner
- ts_momentum
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- signal_processing
- time_series_signal
- statistical_econometric
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/Hugo2046/QuantsPlaybook/tree/master/C-%E6%8B%A9%E6%97%B6%E7%B1%BB/%E5%B0%8F%E6%B3%A2%E5%88%86%E6%9E%90
digest_rel_path: digests/2012/平安证券/2012-02-20_pingan_wavelet_svm_timing.md
abstract: 平安证券构建“Symlets 4 层小波去噪 + 支持向量分类机（SVC）”大盘择时框架，以近 M 日最高价、最低价、成交额占比、涨跌幅、均价及 MACD、RSI 共 7 维标准化价量特征滚动预测次日/次周涨跌方向。在上证指数（2000-01 至 2011-12，2901 日）上，未滤波 SVM（5 日窗）扣单边 0.5% 成本后获 59.13 倍；经小波滤波后，5 日窗单日预测正确率升至 56.01%、交易胜率 84.65%，扣单边 0.5% 成本后总收益达 84.28 倍（年化 44.7%）。但在沪深 300（2005-01 至 2011-12）日频交易中，尽管滤波后单日预测率均值达 ~59%，高频换手使扣费后收益最高仅 3.01 倍；降频至周频后 15 周窗扣费后达 4.54 倍。严密审计揭示 PDF 存在严重全样本小波去噪前视偏差（一次性对 2000–2011 全序列执行 wavedec/waverec 导致未来信息泄漏），且 QuantsPlaybook 同目录全部 3 份代码（notebook 与 2 份聚宽脚本）均因位置参数错传 True 至 filter_num 而根本未执行小波去噪，外加 rigrsure 阈值公式错误、MACD/RSI 被静默丢弃、夏普用净值 std 计算及 Hilbert 拓展脚本窗口过短等重大 bug。
---

# 量化择时系列二：水致清则鱼自现——小波分析与支持向量机择时研究

## 1. 元数据与来源说明

| 字段 | 内容 |
| --- | --- |
| 报告标题 | 量化择时系列二：水致清则鱼自现——小波分析与支持向量机择时研究 |
| 机构 / 类型 | 平安证券（金融工程 · 专题报告） |
| 署名作者 | 王韧（首席策略研究员，S1060210090010）；研究助理：周谧（S1060110070105）、程宁巧（S1060110080129） |
| 报告日期 | `2012-02-20`（PDF 共 30 页；封面与第 1 页文本经 PNG 视觉核验确认） |
| 库内重叠核验 | `kb.sqlite` 无重叠记录（`external_report_ids: []`；同目录下另有 `20100621-国信证券-基于小波分析和支持向量机的指数预测模型.pdf`，不在本批次任务内） |
| 核验源文件路径 | `track_b/QuantsPlaybook/C-择时类/小波分析/20120220-平安证券-量化择时选股系列报告二：水致清则鱼自现_小波分析与支持向量机择时研究.pdf` |
| 同目录代码审计 | `py/小波分析择时.ipynb`、`回测模块/小波分析_svm.py`、`回测模块/小波分析_希伯特变换.py`、`回测模块/说明文档.docx`（仅说明如何粘贴策略至聚宽填 `algorithmid`） |

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 小波分析（DWT 去噪）数学原理

离散小波变换（DWT）利用 Mallat 算法将非平稳价格序列 $f(t)$ 分解为多尺度近似（低频主趋势）与细节（高频噪声）分量：
$$\psi_{j,k}(t) = a_0^{-j/2}\psi(a_0^{-j}t - kb_0), \qquad C_{j,k} = \int_{-\infty}^{+\infty} f(t)\psi_{j,k}(t)\,dt, \qquad f(t) = \sum_{j\in\mathbb{Z}}\sum_{k\in\mathbb{Z}} C_{j,k}\psi_{j,k}(t)$$

**PDF 去噪配置（第 22 页）**：
- 小波基：**Symlets**（报告未指明消失矩阶数 `symN`）；
- 分解层数：**4 层**（得到近似 $A_4$ 与细节 $D_1, D_2, D_3, D_4$）；
- 阈值规则：**仅对第 1 层细节 $D_1$** 采用 **rigrsure（Stein 无偏风险估计）** 选取阈值并做**软阈值（soft thresholding）**收缩处理；保留 $A_4, D_2, D_3, D_4$ 原样重构。

### 2.2 支持向量分类机（SVC）与 7 维特征

求解带松弛变量 $\xi_i \ge 0$ 的软间隔最大边缘凸二次规划问题（式 10–13）：
$$\min_{w, b, \xi} \frac{1}{2}\|w\|^2 + C\sum_{i=1}^n \xi_i \quad \text{s.t.}\quad y_i(w\cdot\Phi(x_i) + b) \ge 1 - \xi_i,\; y_i\in\{-1,+1\}$$
对偶形式使用核函数 $K(x, x')$（报告列举多项式核 $[(x\cdot x')+c]^q$ 与高斯 RBF 核 $\exp(-\|x-x'\|^2/\sigma^2)$，**但未披露实证最终采用的核函数、$C$ 与 $\sigma$ 参数**）。

**输入特征（共 7 个，均做标准化处理，第 15–16 页）**：
1. 最近 $M$ 日最高价；
2. 最近 $M$ 日最低价；
3. 当日成交额在最近 $M$ 日成交额中的占比；
4. 过去 $M$ 日涨跌幅；
5. 最近 $M$ 日均价；
6. `MACD`（PDF 未披露快慢/信号线参数）；
7. `RSI`（PDF 未披露周期参数）。

**交易规则（第 17 页）**：空仓时预测次日上涨则在次日开盘价满仓买入；持仓时预测次日继续上涨则持有，预测次日下跌则清空（仅做多，不融券/做空）。单边交易成本假设 **0.5%**（双边 1%）。

### 2.3 报告实证核心结果汇总（表 11–28）

样本区间：**上证指数** `2000-01-04 至 2011-12-31`（2901 日 / 600 周）；**沪深 300** `2005-01-04 至 2011-12-31`（1701 日 / 353 周）。

| 标的与周期 | 数据处理 | 代表窗口 | 单期预测准确率（区间） | 交易次数 | 交易胜率 | 总收益率（无费） | 总收益率（单边 0.5%） |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 上证日频（表 11–12） | 原始 | 5 日 | 52.11%（52.11%–54.84%） | 260 | 76.54% | 768.89 倍 | 59.13 倍 |
| 上证日频（表 21–22） | **小波滤波** | 5 日 | 56.01%（56.01%–58.61%） | 215 | **84.65%** | 694.03 倍 | **84.28 倍**（年化 44.7%） |
| 上证周频（表 13–14） | 原始 | 20 周 | 62.09%（57.12%–62.09%） | 50 | 36.00% | 3.40 倍 | 1.69 倍 |
| 上证周频（表 23–24） | **小波滤波** | 20 周 | 62.27%（57.30%–62.27%） | 46† | 54.35% | 5.00 倍 | 2.82 倍 |
| 沪深 300 日频（表 15–16） | 原始 | 15 日 | 56.54%（54.43%–56.77%） | 121 | 38.84% | 3.15 倍 | 0.24 倍（多数窗口为负） |
| 沪深 300 日频（表 25–26） | **小波滤波** | 15 日 | 59.73%（56.62%–59.91%） | 110 | 50.91% | 11.88 倍 | 3.01 倍 |
| 沪深 300 周频（表 17–18） | 原始 | 15 周 | 63.34%（57.32%–63.34%） | 18 | 61.11% | 5.87 倍 | 4.81 倍 |
| 沪深 300 周频（表 27–28） | **小波滤波** | 15 周 | 61.74%（59.19%–63.40%） | 22 | 59.09% | 5.82 倍 | **4.54 倍** |

> **PDF 自身方法论与表格勘误**：
> 1. **致命前视偏差（Global Wavelet Lookahead）**：第 22–23 页先对 **2000–2011 全样本序列一次性执行 `wavedec` 分解、阈值处理和 `waverec` 重构**，然后再送入 SVM 滚动训练预测。未来价格通过小波滤波器支撑集与全局阈值渗透进历史训练特征与标签，直接导致预测准确率虚增约 3–4 个百分点、12 年净值膨胀至 84.28 倍（且表 12 原始 5 日窗无费收益 768.89 倍本身极度反常，高度疑似实现时存在特征/标签对齐泄漏或 `M` 日滚动与预测期重叠）。
> 2. **表 24 列标题对调笔误**：PDF 第 25 页图表 24 中“交易次数”与“成功次数”两列数值对调（如 5 日/20 周窗打印为 `25` 交易、`46` 成功，胜率 `25/46 = 54.35%`）；上表已按实际含义修正。
> 3. **图 19/20 样本时间笔误**：图表 5–7 标题写 `2007.11.23—2012.12.28`（晚于报告发布日 2012-02-20，明显为 `2011.12.28` 笔误）。
> 4. **表 18 缺少成本说明**：PDF 表 18 最后一列未打印表头（按前后文应为“总收益率（单边成本 0.5%）”）。
> 5. **表 12/22 单位歧义**：正文总结写“84.28 倍”（即累计收益率 84.28 或净值 ~85.28），但未明确报告夏普比率、最大回撤。

### 2.4 同目录代码逐行审计（3 份代码全部存在重大 Bug）

#### A. `回测模块/小波分析_svm.py`（聚宽策略，416 行）
1. **位置参数错传 → 小波去噪从未运行**：第 369 行 `wavelet_svm_model(price_df, g.M, g.N, 'db4', 'sym', True)` 将 `True` 传给了第 6 个参数 `filter_num` 而非第 7 个参数 `whether_wave_process`（默认 `False`）！
2. **越界崩溃隐患**：若修复 `filter_num=None, whether_wave_process=True`，`wave_process()` 设 `a=1, b=5`，对 `level=4` 的 `wavedec` 返回列表（长度 5，索引 `0..4`）执行 `range(1, 6)` 会在 `j=5` 触发 `IndexError`。
3. **`DenoisingThreshold` 三重数学错误**：
   - `CalRigrsure` 未除以噪声标准差 $\hat\sigma = \text{MAD}(|d|)/0.6745$，且索引写成倒序 `signal[N-j]`（与 Donoho & Johnstone 1995 标准升序 Stein 无偏风险公式不符），`risk_j[0] = 1 + signal[N-1]` 漏除 `N`；
   - `CalSqtwolog` 与 `GetEta` 同样缺少噪声标准差 $\hat\sigma$ 归一化，导致股票点位量级（~3000）下阈值完全失效。
4. **静默丢弃 `MACD` 与 `RSI`**：`preprocess()` 用 `[col for col in Data.columns if col not in self.__train_col + ['Y']]` 更新特征列，因 `MACD`/`RSI` 早已在 `self.__train_col` 中而被**静默剔除**，SVM 实际仅用 5 个特征而非 PDF 的 7 个。
5. **与 PDF 参数不一致**：标的用上证 50（`000016.XSHG`）而非上证综指/沪深 300；小波基用 `db4` + `heursure` + 层 1..4 而非 `sym*` + `rigrsure` + 仅 `D1`；`MACD(6,12,9)`、`RSI(14)`、`SVC(gamma=0.001)` 为代码自定。
6. **滚动窗内标准化微泄漏**：`standardization()` 对 `attribute_history` 全窗做 `preprocessing.scale`，而非仅对当前训练子窗 `train_x` fit 后再 transform `test_x`。

#### B. `py/小波分析择时.ipynb`（56 个 cell）
1. **Cell 29 重蹈位置参数错传 Bug**：`awm1 = AnalysisWaveletModel(..., 'db4', 'symmetric', 'sqtwolog', True)` 把 `True` 传给 `filter_num`，导致“有滤波”与“无滤波”跑出**逐位完全相同的输出**（Cell 21 与 Cell 31 均为 `t-statistic:5.522676335339947, p_value:1.0286412581539622e-06`，Top 5 参数表完全一致），notebook 作者由此得出“小波处理效果不显著”的**乌龙结论**！
2. **Cell 19 参数含尾随空格**：`'symmetric '`（多出空格）。
3. **Cell 25 / 34 夏普比率公式错误**：`volatility = cum.std() * np.sqrt(244)` 对**累计净值**求标准差而非日收益率，完全错误。
4. **Cell 9 / 10 / 12 图文不符**：Markdown 说用 `db4`，代码用 `db8`；`pywt.wavedec` 返回 `[cA4, cD4, cD3, cD2, cD1]`，代码下标 `[3, 4]` 实际为最高频 `cD2, cD1`，但 Cell 10 标签误命名为“细节3、细节4”。

#### C. `回测模块/小波分析_希伯特变换.py`（QuantsPlaybook 额外拓展模块，**非平安证券 2012 PDF 内容**）
- 对去噪后收盘价的一阶差分执行 `scipy.fftpack.hilbert` 取符号 `np.sign(hilbert)[-1]`（notebook Cell 49 实测结论为“一个能打的都没有”）。
- **Bug**：`history(count=g.N + 1)` 当 `g.N=20` 时仅 21 个点，执行 `level=4` 的 `db4` 分解远超 `pywt.dwt_max_level(21, 'db4') == 1`，造成严重边界失真。

---

## 3. 多资产迁移与落地评估

### 3.1 A 股低频 / 中频（`Ashare_LFT`）
- **迁移结论**：`native`（框架原生适用于指数日/周频择时，**但须彻底重写去噪与滚动标准化模块以消除前视偏差**）。
- **工程改造要求**：
  - 严禁全样本小波重构；必须在每个决策日 $t$ **严格因果地**只截取 $[t-W+1, t]$ 历史窗口做单边因果去噪（或采用因果小波/MODWT/Kalman/EMA 替代，避免 DWT 边界振铃）；
  - 修正 `rigrsure` / `sqtwolog` 的 $\hat\sigma = \text{MAD}/0.6745$ 归一化；
  - 对非平稳价格水平（`近M日最高/最低/均价`）应改为相对收盘价的无量纲比值（如 `high_M / close - 1`），否则 SVM 跨牛熊区间外推必然失真。

### 3.2 期货（商品 / 股指 / 国债）
- **可直接用于分钟 / 日频 CTA**：`direct`（股指期货，PDF 原文亦指出低手续费、T+0 的股指期货最适合此高频换手信号）；`adapt_needed`（商品期货与国债期货，需针对夜盘连续性、换月跳空与趋势周期重新调参 $M$ 与滚动训练窗 $N$）。
- **可用 500ms 五档快照近似替代 L3**：本模型仅需 OHLCV bar，不依赖 L3。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市 / 执行（`hft_maker`）
- **映射结论**：`not_applicable`（SVM 滚动重训在微秒级做市路径上延迟过高，且价格序列去噪边界效应会引入滞后或虚假反转信号）。若降维至分钟级中低频执行调度，可将“去噪斜率符号 + Hilbert 瞬时相位”用作短期方向偏置特征，但实证需先验证无前视偏差下的净胜率。

### 3.4 可直接落地的候选因子 / 信号表达式清单

```text
# 1. 因果小波软阈值去噪价格（严格仅用历史滚动窗 W）
#    σ = median(|D1|) / 0.6745；rigrsure 在升序平方系数上求 SURE 最小点
denoised_close_t = causal_waverec(soft_thresh(D1, rigrsure(D1 / σ) * σ), A4, D2, D3, D4)[-1]

# 2. 无量纲化 7 维 SVM 特征向量（消除绝对价格水平非平稳性）
f1 = ts_max(high, M) / close - 1
f2 = ts_min(low, M) / close - 1
f3 = amount / ts_sum(amount, M)
f4 = close / close.shift(M) - 1
f5 = ts_mean(close, M) / close - 1
f6 = macd_dif(close, 12, 26, 9) / close
f7 = rsi(close, 14) / 100.0

# 3. 严格因果滚动 SVC 预测信号（scaler 仅 fit 在 train_x 上）
sig_wsvm_t = SVC(kernel='rbf', C=1.0).fit(scaler.fit_transform(X[t-N:t-1]), sign(r[t-N+1:t])).predict(scaler.transform(X[t]))

# 4. [QuantsPlaybook 拓展模块，非平安 PDF] 因果小波-希尔伯特瞬时符号
sig_whilbert_t = sign(hilbert(diff(causal_wave_denoise(close[t-W:t])))[-1])
```
