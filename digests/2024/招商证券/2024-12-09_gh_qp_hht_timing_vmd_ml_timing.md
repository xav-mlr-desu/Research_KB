---
schema_version: '2.0'
doc_id: gh_qp_hht_timing
title: 结合改进 HHT 模型和分类算法的交易策略——技术择时系列研究
source_type: broker_pdf
institution: 招商证券
institution_type: sellside_broker
source_channel: github_quantsplaybook
series: 技术择时系列研究
authors:
- 任瞳
- 罗星辰
report_date: '2024-12-09'
year: '2024'
publish_date: '2024-12-09'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- futures_index
- equity
applicable_assets:
- equity
- etf_lof
- futures_index
- futures_commodity
- futures_treasury
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: native
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: adapt_needed
research_domain: timing_regime
strategy_tracks:
- signal_processing_timing
- dl_rl_gp_mining
- industry_rotation
economic_l1:
- momentum_trend
- ml_composite_meta
economic_l2:
- ts_momentum
- dl_sequence_embedding
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: needs_feature_eng
methodology:
- signal_processing
- tree_boosting
- time_series_signal
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook/tree/master/C-%E6%8B%A9%E6%97%B6%E7%B1%BB/%E7%BB%93%E5%90%88%E6%94%B9%E8%BF%9BHHT%E6%A8%A1%E5%9E%8B%E5%92%8C%E5%88%86%E7%B1%BB%E7%AE%97%E6%B3%95%E7%9A%84%E4%BA%A4%E6%98%93%E7%AD%96%E7%95%A5
digest_rel_path: digests/2024/招商证券/2024-12-09_gh_qp_hht_timing_vmd_ml_timing.md
abstract: 招商证券将希尔伯特变换（HT）、经验模态分解（EMD）与变分模态分解（VMD）依次引入指数价格周期识别，并将多窗口 EMD/VMD 的次高频 IMF3 瞬时相位信号输入滚动重训练的二分类树模型（MHHTML），动态刻画相位与未来涨跌的时变映射。研报沪深 300 日频 MHHTML 年化收益 17.58%、最大回撤 34.01%、夏普 0.6044；周频年化 17.13%、年均换手 2.75 次。QuantsPlaybook 复现 notebook 对比了 RF/LightGBM/XGBoost/CatBoost 四类分类器（60 日训练窗、每 5 日重训），LGB-HHT 表现最佳（累计 652.66%、年化 12.15%、夏普 0.70）。
---

# 结合改进 HHT 模型和分类算法的交易策略——技术择时系列研究

## 1. 元数据与来源说明

- **报告标题**：结合改进 HHT 模型和分类算法的交易策略——技术择时系列研究
- **机构与类型**：招商证券（`sellside_broker`）
- **作者**：任瞳（S1090519080004）、罗星辰（S1090522070001）
- **报告日期**：`2024-12-09`（PDF 封面日期；文件名标注 `20241210`）
- **源代码仓与路径**：[QuantsPlaybook](https://github.com/hugo2046/QuantsPlaybook) → `C-择时类/结合改进HHT模型和分类算法的交易策略/`
- **核验依据**：
  - 研报原件：`参考/20241210-招商证券-技术择时系列研究：结合改进HHT模型和分类算法的交易策略.pdf`（27 页正文，含表 1–19；表 5、表 8 经 PDF 页图直接核验）
  - 复现 Notebook：`hht_timing.ipynb`（55 cells，已运行含 backtrader 回测结果输出）
  - 配套源码：`src/rolling.py`（滚动训练预测器）、`strategy/binary_signal_strategy.py`（0/1 仓位执行策略）
- **代码缺口/口径核查**：
  - `hht_timing.ipynb` 引用了外部共享模块 `SignalMaker.hht_signal`（`get_ht_signal`、`get_hht_signal`），该文件未随本子目录打包；因此 `reproducibility` 标为 `needs_feature_eng`。
  - Notebook 第 33 单元标签定义为 `instantaneous_phase["next_return"] = hs300_data["open"].pct_change().shift(-2)`，即以 T+1 开盘至 T+2 开盘收益对齐 T 日特征（避免当日收盘成交前视），而 `BinarySignalStrategy` 默认 `commission=0.01` 为资金预留比例缓冲而非真实费率。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 希尔伯特变换（HT）与瞬时相位

对预处理（平滑去噪+差分去趋势）后的实值价格序列 $x(t)$，其希尔伯特变换与解析信号为：

$$\widehat{x}(t) = \frac{1}{\pi}\,\mathcal{P}\int_{-\infty}^{\infty}\frac{x(\tau)}{t-\tau}\,\mathrm{d}\tau, \qquad z(t) = x(t) + j\widehat{x}(t) = A(t)e^{j\theta(t)}$$

瞬时幅度与瞬时相位分别为：

$$A(t) = \sqrt{x(t)^2 + \widehat{x}(t)^2}, \qquad \theta(t) = \arg(z(t)) = \arctan\!\left(\frac{\widehat{x}(t)}{x(t)}\right) \in [-\pi, \pi]$$

由于实值信号经 HT 得到的虚部相对原信号存在 $\pi/2$ 相位延迟，静态 HT 择时规则修正为：当 $\theta(t) \in [-\pi/2, \pi/2]$ 时看多（信号 $=1$），否则空仓（信号 $=0$）。

### 2.2 EMD 与 VMD 模态分解（HHT / VHHT）

价格序列非稳态、非线性且包含多频成分，直接 HT 易失真。HHT 先用经验模态分解（EMD）将 $x(t)$ 拆解为 $N$ 个窄带本征模态函数（IMF）与残余趋势项：

$$x(t) = \sum_{i=1}^{N}\mathrm{IMF}_i(t) + r(t)$$

报告与复现代码均取 `max_imf=9`，剔除高频噪声 $\mathrm{IMF}_1$，选取次高频 $\mathrm{IMF}_3$（0-based 索引 `2`）进行希尔伯特变换提取瞬时相位。针对 EMD 的端点效应与模态混叠，报告进一步引入变分模态分解（VMD，Dragomiretskiy & Zosso, 2014），在预先指定模态数 $K=9$ 下自适应匹配各模态最佳中心频率与有限带宽（通过 $L_2$ 平滑正则化消除混叠，但仍存在边界跳跃与需预设 $K$ 的限制）。

### 2.3 MHHTML：多窗口相位特征 + 滚动二分类映射

金融市场中相位与未来趋势的映射关系非静态。报告提出 **MHHTML（Modified Hilbert-Huang Transformation with Machine Learning）**，复现代码构造如下特征矩阵与滚动学习框架（`hht_timing.ipynb` Cell 28–36 & `src/rolling.py`）：

- **特征工程（12 维二值相位特征）**：窗口集合 `periods = [5, 10, 30, 60, 90, 120]` × 分解方法 `methods = ["EMD", "VMD"]`，各取 `max_imf=9` 中的 `IMF3`（索引 `2`）HT 二值相位信号，共 12 列（`EMD_5, VMD_5, ..., EMD_120, VMD_120`）。
- **标签定义**：日频策略取未来 1 日涨跌二分类 `target = 1 if next_return > 0 else 0`；周频策略将标签替换为未来 5 日涨跌。
- **滚动训练参数**：`train_window = 60`、`step = 5`（每 5 个交易日重训一次）、`horizon = 5`（滚动预测未来 5 日）。
- **指数轮动扩展**：调整分类器输入与输出标签为双指数相对强弱二分类（如沪深 300 vs 中证 1000、国证成长 vs 国证价值）。

### 2.4 已核验实证绩效（研报原文表 1–19）

**表 A：沪深 300 择时策略演进对比（研报原文表 1–4、表 7，Wind，招商证券）**

| 策略 | 年化收益率 | 基准年化 | 最大回撤 | 年化波动率 | 夏普比率 | 卡玛比率 | 胜率 | 盈亏比/赔率 | 年均换手(次) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| HT（表 1） | 9.71% | 6.52% | 43.94% | 29.17% | 0.3330 | 0.2210 | 53.18% | 0.8929 | 10.02 |
| HHT（EMD+HT，表 2） | 10.13% | 6.29% | 44.81% | 29.56% | 0.3427 | 0.2261 | 51.16% | 0.9451 | 38.51 |
| HHTML（EMD+ML，表 3） | 15.56% | 6.29% | 33.70% | 29.23% | 0.5322 | 0.4616 | 53.03% | 0.9372 | 27.81 |
| MHHTML 日频（VMD+ML，表 4） | 17.58% | 6.29% | 34.01% | 29.09% | 0.6044 | 0.5170 | 52.26% | 0.9659 | 25.87 |
| MHHTML 周频（表 7） | 17.13% | 6.29% | 38.54% | 29.79% | 0.5749 | 0.4444 | 53.18% | 0.9570 | 2.75 |

**表 B：MHHTML 跨指数/跨资产择时与轮动结果（研报原文表 5–6、表 8–16，PDF 页图核验表 5/8）**

| 标的 / 策略 | 频率 | 年化收益 | 基准年化 | 最大回撤 | 夏普比率 | 年均换手(次) | 来源表 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 中证 1000（原表印作 MHHTGML） | 日频 | 15.99% | 8.14% | 52.11% | 0.5016 | 15.38 | 表 5 |
| 中证 500（原表印作 MHHTGML） | 日频 | 19.18% | 8.16% | 36.53% | 0.6079 | 7.23 | 表 5 |
| 中证 1000 | 周频 | 17.73% | 8.14% | 44.14% | 0.5550 | 6.93 | 表 8 |
| 中证 500 | 周频 | 17.40% | 8.16% | 42.82% | 0.5482 | 2.34 | 表 8 |
| 国证成长 | 日频 | 19.04% | 6.80% | 25.19% | 0.6385 | 27.10 | 表 6 |
| 国证价值 | 日频 | 16.03% | 9.12% | 31.44% | 0.5321 | 17.01 | 表 6 |
| 国证成长 | 周频 | 16.46% | 6.80% | 32.37% | 0.5565 | 8.76 | 表 9 |
| 国证价值 | 周频 | 17.65% | 9.12% | 43.87% | 0.5869 | 3.16 | 表 9 |
| 恒生指数 | 日频 / 周频 | 11.20% / 11.97% | 8.94% | 46.72% / 55.34% | 0.4947 / 0.4894 | 22.97 / 10.72 | 表 10 |
| COMEX 黄金 | 日频 / 周频 | 8.28% / 7.96% | 5.45% | 53.92% / 48.52% | 0.3981 / 0.3981 | 51.40 / 3.83 | 表 11 |
| 中债-新综合净价指数 | 日频 / 周频 | 1.52% / 1.24% | 0.24% | 3.00% / 1.85% | 0.0720 / 0.0587 | 20.51 / 13.88 | 表 12 |
| 10 年期国债期货 | 日频 / 周频 | 3.02% / 2.07% | 2.45% | 2.55% / 5.34% | 0.0909 / 0.0623 | 5.95 / 2.13 | 表 13 |
| HKEX 美元兑人民币期货 | 日频 / 周频 | 2.63% / 2.53% | 1.46% | 7.41% / 5.56% | 未报告 / 未报告 | 未报告 | 表 14 |
| 沪深 300 vs 中证 1000 轮动 | 日频 / 周频 | 15.42% / 14.88% | 7.55% | 69.61% / 73.66% | 0.4216 / 0.4070 | 6.52 / 19.86 | 表 15 |
| 国证成长 vs 国证价值轮动 | 日频 / 周频 | 13.62% / 12.15% | 8.18% | 68.28% / 69.57% | 0.3899 / 0.3470 | 9.98 / 3.57 | 表 16 |

**表 C：QuantsPlaybook Notebook 复现回测结果（沪深 300，`hht_timing.ipynb` 实跑输出，未计交易佣金）**

| 模型 | 累计收益 | 年化收益 | 年化波动 | 夏普比率 | 最大回撤 | 交易次数/胜率/盈亏比 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| HT（window=60, ma=30, Cell 15–16） | 809.41% | 13.08% | 17.67% | 0.78 | -38.18% | 95 / 43.16% / 2.36 |
| EMD+HT（window=60, IMF3, Cell 20–21） | 407.99% | 9.40% | 19.69% | 0.56 | -55.49% | 370 / 45.68% / 1.40 |
| VMD+HT（window=60, IMF3, Cell 25） | 199.71% | 6.26% | 17.20% | 0.44 | -58.36% | 未输出 |
| RF-HHT（Cell 39） | 232.84% | 7.07% | 18.35% | 0.46 | -62.14% | 未输出 |
| LGB-HHT（Cell 45） | 652.66% | 12.15% | 18.79% | 0.70 | -54.31% | 未输出 |
| XGB-HHT（Cell 50） | 308.38% | 8.32% | 18.01% | 0.53 | -60.24% | 未输出 |
| CatBoost-HHT（Cell 54） | 289.87% | 8.04% | 18.35% | 0.51 | -51.42% | 未输出 |

> 注：研报表中年化波动率高达 29%–34% 且夏普比率按 `年化收益/年化波动`（无风险利率=0）口径计算，与 Notebook `empyrical` 输出存在口径与预处理差异；此外研报选股测试（表 17–19）多头年化在上证 50/创业板指/中证红利分别为 18.51%/14.83%/16.63%，但夏普比率低于对应成分等权基准。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：
  - 周频 MHHTML（年均换手仅 2.3–8.8 次）极度适合作为宽基/风格 ETF（300/500/1000/成长/价值）仓位择时过滤器，降低交易冲击成本；个股层面单用 MHHTML 夏普不及基准，建议仅作为趋势状态特征输入多因子合成层。
  - **工程风险提示**：EMD/VMD 分解存在端点效应，实盘必须采用**严格因果滚动窗口**（仅用截至 $t$ 日的历史序列重新分解，取末端相位 $\theta_t$），严禁对全历史序列一次性做分解再回测（否则会引入严重未来函数！）。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：完全仅依赖 OHLCV 收盘价序列，零 L3 依赖；研报已直接验证 10 年期国债期货（日频年化 3.02%、最大回撤 2.55%）、COMEX 黄金（日频 8.28%）与汇率期货（2.63%）。可迁移至股指期货（IF/IC/IM）与高趋势性商品主力连续合约（AU/CU/SC/RB），建议将窗口从 `[5..120]` 日映射至 `15m/60m` K 线并采用固定步长滚动重训。
  - **可用 500ms 五档快照近似替代 L3**：不适用（信号为中低频价格周期分解，无需盘口快照）。
  - **依赖逐笔委托无法直接复现**：无。
- **高频做市/执行 (`hft_maker`)**：
  - 不适合直接用于毫秒级报价；但可将 1m/5m 因果 VMD 次高频 IMF 的瞬时相位 $\theta_t$ 与瞬时幅度 $A_t$ 作为**趋势状态（regime）辅助变量**，当 $\theta_t \in [-\pi/2, \pi/2]$ 且幅度扩张时适度放松多头库存惩罚或调宽卖侧报价偏移，降低逆势挂单被趋势流击穿的逆向选择损失。
- **可直接落地的候选因子/信号表达式清单**：
  1. `HT_Phase_Signal = I(arg(hilbert(diff(ma(close, 30))[t-60:t]))[-1] in [-pi/2, pi/2])`
  2. `EMD_IMF3_Phase = I(arg(hilbert(EMD(close[t-w:t], max_imf=9)[2]))[-1] in [-pi/2, pi/2])`
  3. `VMD_IMF3_Phase = I(arg(hilbert(VMD(close[t-w:t], K=9)[2]))[-1] in [-pi/2, pi/2])`
  4. `MHHTML_Prob = LGBM_rolling(X=[EMD_w, VMD_w for w in (5,10,30,60,90,120)], y=I(ret_fwd > 0), train=60, step=5)`
