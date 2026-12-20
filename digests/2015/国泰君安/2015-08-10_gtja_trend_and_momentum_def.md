---
schema_version: '2.0'
doc_id: gh_qp_gtja_trend_momentum_def
title: 趋与势的量化定义研究——数量化专题之六十四
source_type: broker_pdf
institution: 国泰君安
institution_type: sellside_broker
source_channel: github_quantsplaybook
series: 数量化专题之六十四
authors:
- 赵延鸿
- 刘富兵
report_date: '2015-08-10'
year: '2015'
publish_date: '2015-08-10'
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
- fx_crypto
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: direct
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- technical_morphology
- cta_trend_momentum
economic_l1:
- momentum_trend
- volatility_higher_moments
economic_l2:
- breakout_technical
- ts_momentum
- range_amplitude
input_freq: daily
holding_horizon: multi_horizon
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- time_series_signal
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- '1338959'
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2015/国泰君安/2015-08-10_gtja_trend_and_momentum_def.md
abstract: 国泰君安首次提出跨品种、跨周期无关的“趋”（位移方向）与“势”（趋势集中度/外势强度）二维量化定义框架。先融合收盘价单调性与 5 周期均线将 K 线映射为状态步长 ∈{-1,0,+1} 的标准化结构图以剥离波动率量纲，再综合连续波段位移平方和与递归最大绝对波动区间位移平方和取大值并除以 N^(3/2)，得到有界于 [1/√N, √N] 的终极势指标 T。基于申万二级行业 2001–2015 周线实证：370 个上涨波段中有 93% 在底部左右两侧经历过 12 周以上低势盘整（平均最小势 0.36）；在后半段涨幅>前半段的波段中 85% 满足后半段势>前半段势；按左右 5 根 K 线势与阈值 0.8 划分底部四形态，周线 442 个底部中 V 型 62%、L 型 23%、反 L 型 12%、平底仅 3%（日线 2453 个底部中平底 10.5%）。逐行审计发现 QuantsPlaybook 复现代码存在 calc_absolute_score 直接报错 TypeError、递归区间算法缺失、平盘步长 0 被误判为拐点、回测忽略方向“趋”等多处重大缺陷。
---

# 趋与势的量化定义研究——数量化专题之六十四

## 1. 元数据与原件/代码溯源

- **报告标题**：趋与势的量化定义研究——数量化专题之六十四
- **作者与执业编号**：赵延鸿（S0880515030004）、刘富兵（S0880511010017）
- **机构与类型**：国泰君安（`sellside_broker`）
- **报告日期**：`2015-08-10`
- **知识库历史映射**：`external_report_ids: ["1338959"]`（对应 `kb.sqlite` 中 `rpt_1338959`，`tier2_structured_mined`）
- **原件 PDF 路径**：`raw_sources/github/track_b/QuantsPlaybook/C-择时类/趋与势的量化定义研究/数量化专题之六十四_趋与势的量化定义研究_2015-08-10_国泰君安.pdf`（共 25 页）
- **同目录代码文件**：`趋与势的量化定义.ipynb`（40 cells）；此外其 `Normalize_Trend`/`Tren_Score` 被复制到兴业证券目录 `py/Approximation.py` 中（存在更严重乘除号笔误）
- **核验方式**：`pdftotext -layout` 全文提取 + PDF 第 10–13 页（递归公式与 $p$ 界推导）及第 22–23 页（底部四形态饼图与示例）图像复核 + Notebook 全文逐行审计

## 2. 核心逻辑与精确数学公式

### 2.1 去波动率量纲：融合单调性与 5 周期均线的标准化结构图

为比较不同波动率品种（如申万有色 340% vs 金融服务 169%）及不同时间周期（月/周/日/分钟），报告将收盘价序列转化为位移向量 $s_k = s_0 + \sum_{i=1}^k \delta_i$（$s_0 = 0$，长度 $N+1$ 对应 $N$ 步状态 $\delta_i \in \{-1, 0, +1\}$）：

| 状态转移条件 | 前一日 $C_{t-1}$ vs $MA_5$ | 当日 $C_t$ vs $MA_5$ | 当日涨跌 $C_t$ vs $C_{t-1}$ | $\delta_t$ |
| :--- | :---: | :---: | :---: | :---: |
| 规则 1（站上均线） | $< MA_5$ | $\ge MA_5$ | — | $+1$ |
| 规则 2（跌破均线） | $\ge MA_5$ | $< MA_5$ | — | $-1$ |
| 规则 3a（均线上强延续） | $\ge MA_5$ | $\ge MA_5$ | $C_t \ge C_{t-1}$ | $+1$ |
| 规则 3b（均线上回调） | $\ge MA_5$ | $\ge MA_5$ | $C_t < C_{t-1}$ | $0$ |
| 规则 4a（均线下反抽） | $< MA_5$ | $< MA_5$ | $C_t > C_{t-1}$ | $0$ |
| 规则 4b（均线下弱延续） | $< MA_5$ | $< MA_5$ | $C_t \le C_{t-1}$ | $-1$ |

（注：仅用收盘价单调性会放大震荡；仅用 5 周期均线会过度粉饰趋势；融合法兼顾趋势与震荡。）

### 2.2 “趋”与“势”的二维终极数学定义

1. **连续波段势（$T_{\text{cont}}$）**：提取位移序列拐点 $(s_{\gamma_0}, s_{\gamma_1}, \dots, s_{\gamma_k})$（含起终点），相邻拐点位移 $d_i = s_{\gamma_i} - s_{\gamma_{i-1}}$：
   $$\text{趋} = \sum_{i=1}^{k} d_i = s_N - s_0, \qquad T_{\text{cont}} = \sum_{i=1}^{k} d_i^2 \in [N, N^2]$$
2. **递归绝对波动区间势（$T_{\text{abs}}$）**：在当前序列上寻找达到最大极差的点对集合 $\Gamma$ 与最短跨度集合 $\Omega$：
   $$\Gamma = \left\{(x,y) \mid 0 \le x < y \le n,\ |s_x - s_y| = \max_{0 \le j,k \le n} |s_j - s_k|\right\}$$
   $$\Omega = \left\{(\alpha,\beta) \in \Gamma : |\alpha - \beta| = \min_{(x,y)\in\Gamma} |x - y|\right\}$$
   取 $\Omega$ 中 $\alpha$ 最小者 $(\alpha_1, \beta_1)$，移除 $[\alpha_1, \beta_1]$ 后对左侧与右侧剩余子序列递归执行同一过程直至清空，累计：
   $$T_{\text{abs}} = \sum_{i=1}^{m} (s_{\alpha_i} - s_{\beta_i})^2$$
3. **跨长度归一化终极势（$T$）**：综合二者取最大并除以 $N^p$（报告严格证明窄幅震荡跨期比较要求 $p>1$、单边趋势跨期比较要求 $p<2$，取简洁值 $p=3/2$）：
   $$T = \frac{\max\!\left(\sum_{i=1}^{m}(s_{\alpha_i} - s_{\beta_i})^2,\ \sum_{i=1}^{k} d_i^2\right)}{N^{3/2}} \in \left[\frac{1}{\sqrt{N}},\ \sqrt{N}\right]$$
   （例：$N=5$ 时势的所有可能取值自高到低依次为 `2.24, 1.52, 1.43, 1.16, 0.89, 0.80, 0.72, 0.63, 0.54, 0.45, 0.36, 0.27, 0.18`。）

### 2.3 底部四形态严格定义（以最低收盘价 $K^*$ 为界）

左侧取包含 $K^*$ 的 5 根 K 线（计算实际需前 10 根数据），右侧取不含 $K^*$ 的 5 根 K 线，以 `0.8` 为单边/震荡分界阈值：
- **V 型底**：$\min(T_{\text{left}}, T_{\text{right}}) > 0.8$
- **L 型底**：$T_{\text{left}} > 0.8$ 且 $T_{\text{right}} < 0.8$
- **反 L 型底**：$T_{\text{left}} < 0.8$ 且 $T_{\text{right}} > 0.8$
- **平底型**：$\max(T_{\text{left}}, T_{\text{right}}) < 0.8$（基本为下跌中继）

## 3. 实证指标与复现代码逐行审计

### 3.1 原研报核验实证结果

- **案例验证**：上证综指 `2013/06/28–2015/06/12`（102 周），MACD DEA 确认点 `2014/08/22` 前 60 周仅涨 13%（势=0.35，期间 12 周最小势=0.26），确认后 42 周暴涨 130%（势=2.2，翻 5 倍）；创业板指 `2012/12–2015/06` 大涨 548% 前的下跌后半段势仅 0.39。
- **求木之长者，必固其根本（2001/03–2015/07，申万 102 个二级行业，370 个周线上涨波段）**：**93%** 的上涨波段在底部左侧或右侧经历过 12 周以上盘整；平均最小势仅 **0.36**，且涨幅越大最小势越小。
- **波段前后半段特征（2001/05–2015/08，申万 28 个一级行业周线）**：
  - 上涨波段“后半段涨幅/前半段涨幅”呈现显著双峰：$<1$ 共 74 次，$>1$ 共 62 次（其中 5–10 倍 24 次、10–15 倍 14 次、15–20 倍 5 次、20–25 倍 6 次、>25 倍 2 次）。
  - 后半段涨幅大于前半段时，**85%** 的波段满足后半段势 $>$ 前半段势；后半段涨幅小于前半段时该比例降至 **64%**；下跌波段前半段势高于后半段的比例仅 **58%**（对称性弱）。
- **底部四形态分布（2001–2015，申万 102 个二级行业，PDF 图 36–37）**：

| 级别 | 样本数 | V 型底 | L 型底 | 反 L 型底 | 平底型 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| 周线级别（图 36） | 442 | **62%** | 23% | 12% | **3%** |
| 日线级别（图 37） | 2,453 | **54.3%** | 23.7% | 11.5% | **10.5%** |

### 3.2 社区复现代码逐行审计（`趋与势的量化定义.ipynb` & `Approximation.py`）

| 文件/位置 | Bug 严重度 | 代码实际行为 | 与 PDF 原文偏差 / 后果 |
| :--- | :---: | :--- | :--- |
| `Notebook Cell 1` `Tren_Score.calc_absolute_score` | **致命** | `opposite = self.calc_trend_score('opposite')`（该函数无 `return`，返回 `None`） | 直接执行 `max(None, None) / (N ** 1.5)` **必崩 `TypeError`**！且分母用了 `len(ser)`（点数 $N+1$）而非步数 $N$ |
| `py/Approximation.py` L708（跨目录副本） | **致命** | `return max(opposite, absolute) / (N * (3 / 2))` | 除上述 `None` 崩溃外，还把**幂次 `** (3/2)` 误写为乘法 `* (3/2)`**！ |
| `Notebook Cell 1` `_get_absolute_point` | **致命** | 仅取全局 `np.max(arr)` 与 `np.min(arr)` 下标及起终点一次 | **完全未实现 PDF 第 4 节递归移除最大极差区间算法**！既遗漏所有次级子波段，又会在平台极值处误插入重复点 |
| `Notebook Cell 1` `_get_opposite_piont`（含拼写错误） | **严重** | `if i != previous_i: flag_ser[previous_idx] = True` | 遇到融合结构图中大量平盘步长 `0` 时（如 `[0,1,2,2,3]`），`1→0→1` 会被拆成两段（$2^2+1^2=5$）而非单段（$3^2=9$），**严重低估连续波段势**；且 `dtype=ser.index.dtype` 错误 |
| `Notebook Cell 1` `normalize_compound` | 中等 | `(sign_monotone + sign_ma) / 2` | 遇到 $C_t=C_{t-1}$ 或 $C_t=MA_5$ 时 `np.sign(0)=0`，产生**非法半整数 $\pm 0.5$**（原文定义仅为 $\{-1,0,1\}$） |
| `Notebook Cell 34–38` 沪深 300 择时回测 | **严重** | 用未归一化的 `trend_score['absolute']` 突破 85% 分位即做多 | **完全丢弃了方向变量 `act_score`（“趋”）**，单边暴跌期间高势同样触发**做多**！且无交易成本与做空处理（不过收益映射 `flag * pct_change().shift(-1)` 无未来函数） |

## 4. 跨资产与商品/股指/国债期货及 HFT 迁移评估

- **A 股低频/中频（`Ashare_LFT`）**：
  - 本身是**形态度量元算子**而非直接选股 alpha；最适合用于：**① 底部盘整蓄势选股/行业过滤**（过去 $W$ 周存在 `T <= 0.36` 的窄幅横盘 + 当前突破确认点 $\text{趋}>0$ 且 $T$ 抬头）；**② 规避平底下跌中继**（周线 `max(T_left, T_right) < 0.8` 避免过早抄底）。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - **可直接用于分钟/日频 CTA**：**native/direct 级别完美适配！** 因为 $\delta_i$ 完全剥离了波动率与品种量纲，可将黑色、化工、农产品、股指、国债放在同一把尺子 `T ∈ [1/√N, √N]` 上做**全品种趋势纯度排序（Regime Classifier）**——仅对高“势”品种分配趋势跟踪权重，对长期低“势”（`T < 0.4`）品种切换为区间均值回归或降仓避损；同时可作为动态箱体突破的参数自适应底座。
  - **500ms 快照 / L3 逐笔**：不依赖逐笔委托，亦可用 500ms mid-price 序列重采样为 1s/5s/1m bar 后实时增量更新 `s_k` 与 `T`。
- **高频做市/执行（`hft_maker`）**：
  - **高度契合库存/报价 Regime 门控**：用滚动 $N=10\text{–}30$ 根 tick/秒级 bar 的 `(趋, 势)` 实时识别微趋势 vs 震荡盘口。当 `T` 急剧跃升且 `趋 > 0`（单边扫盘逼空）时，做市商应迅速拉宽逆向报价（ask skew）并停止挂入逆势被动补仓；当 `T < 0.45`（高度横盘震荡）时，可收窄价差积极吃双边 spread。注意必须采用**严格修复后的递归栈实现**并忽略零步长 `0` 避免误切割波段。

## 5. 衍生因子/模型卡片清单

已写入 `raw_sources/github/staging/wave_g8_d.jsonl`（共 **4 张**卡片）：

1. `KB_gh_qp_gtja_trend_momentum_def_01_STD_DISP_TREND`：融合单调性与 5 周期均线的标准化位移“趋”（`momentum_trend/breakout_technical`，`direction: 1`）
2. `KB_gh_qp_gtja_trend_momentum_def_02_CONT_WAVE_POWER`：连续波段势 $T_{\text{cont}} = \sum d_i^2$（`momentum_trend/ts_momentum`，`direction: 0`）
3. `KB_gh_qp_gtja_trend_momentum_def_03_ABS_RANGE_POWER`：递归绝对波动区间势 $T_{\text{abs}} = \sum (s_{\alpha_i}-s_{\beta_i})^2$（`volatility_higher_moments/range_amplitude`，`direction: 0`）
4. `KB_gh_qp_gtja_trend_momentum_def_04_NORM_POWER_ULT`：跨长度归一化终极外势 $T = \max(T_{\text{abs}}, T_{\text{cont}})/N^{3/2}$ 及底部四形态分类（`momentum_trend/breakout_technical`，`direction: 0`）
