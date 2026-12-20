---
schema_version: '2.0'
doc_id: gh_qp_zts_tech_pattern_framework
title: 破解“看图”之谜——技术分析算法、框架与实战
source_type: broker_pdf
institution: 中泰证券
institution_type: sellside_broker
source_channel: github_quantsplaybook
series: 金融工程报告
authors:
- 包赞
report_date: '2021-08-03'
year: '2021'
publish_date: '2021-08-03'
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
- fx_crypto
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- technical_morphology
- cta_trend_momentum
economic_l1:
- momentum_trend
- network_graph_alt
economic_l2:
- breakout_technical
- similarity_pattern
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- signal_processing
- event_study
kb_status: tier1_verified
external_report_ids:
- '4579547'
- '4578825'
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2021/中泰证券/2021-08-31_zts_technical_analysis_framework.md
abstract: 中泰证券复现 Lo, Mamaysky & Wang (2000, JF) 非参数核回归技术形态识别框架，采用 Nadaraya-Watson 高斯核平滑（滚动窗口 l=35、滞后 d=3、交叉验证最优带宽缩放 0.3h*）提取局部极值点，并形式化定义头肩顶/底（HS/IHS）、发散（BTOP/BBOT）、收敛三角（TTOP/TBOT）、矩形（RTOP/RBOT）及双顶/双底（DTOP/DBOT）共 5 大类 10 种几何形态。对 2010–2021 申万 28 个一级行业与宽基指数检验显示，IHS 形态在指数择时上具备正期望（中证 500 形态后 10 日均收 +1.52%、t=3.35、胜率 75%；行业层面国防军工 +1.77%、汽车 +1.63%、食品饮料 +1.46%、化工 +1.23%/胜率 72.50%），叠加均线条件后胜率进一步提升（汽车 78.95%、医药 76.92%），但在个股上胜率呈以 50% 为中位数的钟形分布，须慎用。逐行审计发现社区代码存在极值时间未来函数、核回归 reg_type='ll' 且漏传 a=0.3、每 120 日锁死同名形态、江淮汽车复制粘贴错数据、盈亏比漏 abs() 等重大缺陷。
---

# 破解“看图”之谜——技术分析算法、框架与实战

## 1. 元数据与原件/代码溯源

- **报告标题**：破解“看图”之谜——技术分析算法、框架与实战
- **作者与执业编号**：包赞（S0740520100001）
- **机构与类型**：中泰证券（`sellside_broker`）
- **报告日期勘误**：原件 PDF 文件名写作 `20210831`，但**第 1 页封面正式发布日期为 `2021-08-03`**（与 `kb.sqlite` 中双记录一致）。
- **知识库历史映射**：`external_report_ids: ["4579547", "4578825"]`（对应 `rpt_4579547` 与 `rpt_4578825`，均为 `2021-08-03`，`tier2_structured_mined`）
- **原件 PDF 路径**：`raw_sources/github/track_b/QuantsPlaybook/C-择时类/技术分析算法框架与实战/20210831_中泰证券_破解“看图”之谜：技术分析算法、框架与实战.pdf`（共 30 页；同目录附带 Lo-Mamaysky-Wang 2000 英文原论文 PDF）
- **同目录代码文件**：
  - `py/technical_analysis_patterns.py`（761 行）
  - `py/技术分析算法框架与实战_20220221.ipynb`（22 cells）
  - `Technical Pattern Recognition/main.py`、`plotting.py`、`build_timing_signal/technical_analysis_patterns.py`（809 行）、`build_timing_signal/Approximation.py`（与兴业目录完全相同）、`build_timing_signal/timing_signal.py`
- **核验方式**：`pdftotext -layout` 全文提取 + PDF 第 12–13 页形态公式图像复核 + 全部核心 `.py`/`.ipynb` 逐行审计

## 2. 核心逻辑与精确数学公式

### 2.1 Nadaraya–Watson 高斯核平滑与带宽选取

设价格序列 $P_t = m(t) + \varepsilon_t$，在滚动窗口 $[t,\, t+l+d-1]$（短周期默认 $l=35$ 个交易日，形态确认滞后 $d=3$ 日）内执行 Nadaraya–Watson 核回归平滑：

$$\hat{m}_h(t) = \frac{\sum_{s=t}^{t+l+d-1} K_h(t-s) P_s}{\sum_{s=t}^{t+l+d-1} K_h(t-s)}, \qquad K_h(x) = \frac{1}{h\sqrt{2\pi}} \exp\!\left(-\frac{x^2}{2h^2}\right)$$

留一交叉验证（LOOCV）带宽 $h^* = \arg\min_h \frac{1}{T}\sum_{t=1}^T (P_t - \hat{m}_{h,-t})^2$ 往往过度平滑，因此报告取缩放带宽：
$$h = 0.3 \times h^*$$

导数变号提取局部极值点 $E_1, E_2, \dots, E_n$（当 $\hat{m}_h'(\tau)=0$ 时向右寻找首个非零导数点比较符号）。同一形态在相邻滚动窗口重复出现时仅保留首次识别时点。

### 2.2 五大类十种经典技术形态的数学定义

| 形态 | 代号 | 初始点 $E_1$ | 精确约束条件 | 预示方向 |
| :--- | :---: | :---: | :--- | :---: |
| 头肩顶 | `HS` | 极大值 | $E_3>E_1,\, E_3>E_5$；$E_1,E_5 \in [98.5\%,101.5\%]\frac{E_1+E_5}{2}$；$E_2,E_4 \in [98.5\%,101.5\%]\frac{E_2+E_4}{2}$ | 跌 |
| 头肩底 | `IHS` | 极小值 | $E_3<E_1,\, E_3<E_5$；同上左右肩/颈线 $\pm 1.5\%$ 容差 | 涨 |
| 顶部/底部发散 | `BTOP`/`BBOT` | 极大/极小 | `BTOP`: $E_1<E_3<E_5,\ E_2>E_4$；`BBOT`: $E_1>E_3>E_5,\ E_2<E_4$ | 不确定 |
| 顶部/底部收敛三角 | `TTOP`/`TBOT` | 极大/极小 | `TTOP`: $E_1>E_3>E_5,\ E_2<E_4$；`TBOT`: $E_1<E_3<E_5,\ E_2>E_4$ | 不确定 |
| 顶部/底部矩形 | `RTOP`/`RBOT` | 极大/极小 | $|E_i - \bar{E}_{135}| < 0.75\%\bar{E}_{135}$ ($i\in\{1,3,5\}$)；$|E_i - \bar{E}_{24}| < 0.75\%\bar{E}_{24}$ ($i\in\{2,4\}$)；且高低两组无重叠 | 跌/涨 |
| 双顶/双底 | `DTOP`/`DBOT` | 极大/极小 | $E_a = \sup\{P_{t_k^*}: t_k^*>t_1^*\}$（或 $\inf$）；$E_1,E_a$ 在均值 $\pm 1.5\%$ 内且 $t_a^* - t_1^* > 22$ 交易日 | 跌/涨 |

（注：PDF 第 13 页存在印刷笔误，将 `TBOT`/`RBOT`/`DBOT` 印作 `TBOP`/`RBOP`/`DBOP`；第 1、19 页正文写条件过滤为 `MA(5)>MA(10)`，而表 2–4 表头均写 `MA(5)>MA(20)`。）

## 3. 实证指标与复现代码逐行审计

### 3.1 原研报核验：头肩底（IHS）事件研究（2010/01–2021/07）

收益区间严格避开 3 日滞后：分别统计形态结束后 `[3:6]`、`[3:8]`、`[3:13]`（对应确认后 3、5、10 个交易日）累积收益。

#### （1）主要宽基指数 IHS 表现（表 3，2010–2021 全样本）

| 指数 | 形态次数 | 3 日均收 (t) | 5 日均收 (t) | 10 日均收 (t) | 10 日胜率 | 加均线过滤 10 日胜率 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 上证指数 | 52 | -0.54% (-1.69) | -0.57% (-1.34) | -0.70% (-0.91) | 53.85% | 54.29% |
| 沪深 300 | 54 | -0.37% (-1.16) | -0.42% (-1.06) | -0.06% (-0.09) | 53.70% | 53.85% |
| 创业板指 | 42 | +0.49% (1.09) | -0.30% (-0.46) | +0.03% (0.03) | 42.86% | 37.50% |
| **中证 500** | 48 | +0.41% (1.32) | **+0.83% (2.14)** | **+1.52% (3.35)** | **75.00%** | **71.43%** |

#### （2）申万一级 28 行业 IHS 亮点与个股对比（表 2、表 4、图 9）

- 28 个行业中 22 个行业 10 日平均收益为正；仅家用电器（-0.22%）、公用事业（-0.79%）、非银金融（-0.35%）、农林牧渔（-0.05%）、采掘（-0.41%）、有色金属（-0.60%）为负。
- 高收益代表：国防军工 **+1.77%**（t=1.45, 胜率 58.06%）、汽车 **+1.63%**（t=1.71, 胜率 66.67%→条件胜率 **78.95%**）、食品饮料 **+1.46%**（t=2.02, 胜率 60.47%）、化工 **+1.23%**（t=2.22, 胜率 **72.50%**）、医药生物 **+1.19%**（t=1.56, 胜率 67.50%→条件胜率 **76.92%**）、电气设备 **+1.18%**（t=1.53, 胜率 66.67%→条件胜率 **70.97%**）、建筑材料 **+1.15%**（t=1.54, 胜率 69.44%）。
- 需警惕样本衰减：如汽车 2010–2016 10 日均收 +3.04%（t=2.61），而 2017–2021 降至 -0.06%（t=-0.04）；机械设备 2017–2021 降至 -0.48%；相反化工 2017–2021 升至 +2.91%（胜率 92.86%）。
- **个股层面失效**：沪深 300 与小盘指数（`801813.SI`）成分股的 IHS 胜率均呈以 **50%** 为中心的钟形分布（如鞍钢股份 10 日均收 -1.94%、胜率 42.86%；中航西飞 50.00%；宁波银行 50.00%）。

### 3.2 社区复现代码逐行审计

| 文件 / 位置 | Bug 严重度 | 代码实际行为 | 与 PDF 原文偏差 / 后果 |
| :--- | :---: | :--- | :--- |
| `Notebook Cell 17` `watch_date` | **致命（未来函数）** | `watch_date = idx.get_loc(p2) + 3`（`p2` 是第 5 极值点日期 `idx[-1]`） | **严重前视偏差！** 若 `p2` 出现在 35 日窗口结束前 10 天，代码在 `p2+3` 就提前触发信号，但实际要等到**整个滚动窗口结束日**才能识别出该形态 |
| `technical_analysis_patterns.py` L116 `calc_smooth` | **严重** | `KernelReg(..., reg_type='ll', bw='cv_ls')`；Notebook Cell 13 与 `main.py` 均未传 `a=0.3` | 原文用 **Nadaraya-Watson（`reg_type='lc'`）+ `0.3 * h*`**；代码误用局部线性回归（`ll`）且带宽放大 **3.3 倍**，严重过平滑漏检短期形态 |
| `technical_analysis_patterns.py` L686–699 `rolling_patterns2pool` | **严重** | `if k not in keys:` 按**形态名称**去重，且 `reset_window=120` | 导致**同一种形态每 120 个交易日（半年）最多只保留 1 次**，大幅吞噬真实信号；且 `num % reset_window == 0` 会重复收录前日同一形态 |
| `technical_analysis_patterns.py` L163–183 / L280–430 | **严重** | 平滑极值映射回原价 `idxmax()`/`idxmin()`；`_pattern_*` 缺交替极值检验；`_pattern_DTOP`/`DBOT` 未实现 | 映射回原价可破坏高低点严格交替性；缺 `e2<e3`、`e4<e3` 检查；`rolling_patterns` L454 `if offset<=0 and offset>=size:` 永远为假（死校验） |
| `Notebook Cell 6` 江淮汽车测试 | **低级错误** | 获取 `data2 = get_price('600418.XSHG', ...)` 后仍传入 `data1['close']`（中国宝安） | 图表标题写“江淮汽车”，实际绘制的是中国宝安 |
| `Notebook Cell 10` `get_pl` 盈亏比 | 中等 | `x[x>0].mean() / x[x<0].mean()` 未取绝对值 | Cell 20 打印的所有盈亏比全部为**负数**（如 `-0.67`、`-2.37`）；且未扣基准超额收益、未测 `MA5>MA20` 过滤 |
| `Technical Pattern Recognition/main.py` L67 | 中等 | `last_key = sorted(re_dic)[-1]` | 对**中文形态名称字符串**按字典序排序而非按最近日期排序，返回任意形态而非最新形态 |

## 4. 跨资产与商品/股指/国债期货及 HFT 迁移评估

- **A 股低频/中频（`Ashare_LFT`）**：
  - **强推荐用于宽基/行业 ETF 择时，避免单票盲用**：原研报已明确证实 IHS 在中证 500 与多数行业指数上有效，但在个股上胜率回归 50%。上线前必须修复 `reg_type='lc'`、`a=0.3`、窗口结束日对齐（消除 `p2+3` 未来函数）与基于时间戳的形态去重，并补充测试其余 9 种形态（特别是 `HS`/`DBOT`/`DTOP`）。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - **可直接用于分钟/日频 CTA**：**direct 级别！** 经典形态（尤其是中证 500 对应的 **IC/IM 股指期货** `IHS` 多头信号，以及商品主连上的 `TTOP`/`TBOT` 收敛三角突破与 `BTOP`/`BBOT` 扩散破位）只依赖价格 OHLC，无需逐笔数据。在 15m/30m/60m/日线级别可将其转为事件驱动滤波器或与趋势策略叠加。国债期货趋势温和且基差结构特殊，建议先校验 `±1.5%` 肩高容差是否过大（需按品种波动率改为 $k \times \mathrm{ATR}/P$ 归一化！）。
  - **500ms 快照 / L3 逐笔**：核回归平滑完全可在 500ms mid-price 或 1s/5s bar 上实时滚动计算（注意因果边界：只用窗口末尾确认，绝不能在 `p2+3` 提前发单），无逐笔依赖。
- **高频做市/执行（`hft_maker`）**：
  - **核回归一阶导作为实时趋势去噪器**：相比全形态 5 点匹配（计算慢且滞后 3 bar），更实用的高频组件是固定窗口（如 30–60 个快照/1s bar）的**高斯核平滑斜率 $\hat{m}_h'(t)$** 与**双底/双顶颈线阻尼位**：当 `DTOP`/`HS` 颈线在高频 K 线形成且被放量击穿时，触发被动挂单撤单与防御性降库存。注意生产环境应使用预计算的固定权重 FIR 卷积核替代 `statsmodels.KernelReg`，将单次延迟压至微秒级。

## 5. 衍生因子/模型卡片清单

已写入 `raw_sources/github/staging/wave_g8_d.jsonl`（共 **4 张**卡片）：

1. `KB_gh_qp_zts_tech_pattern_framework_01_NW_GAUSS_SMOOTH`：Nadaraya-Watson 高斯核平滑与 $0.3 h^*$ 带宽极值提取器（`momentum_trend/breakout_technical`，`direction: 0`）
2. `KB_gh_qp_zts_tech_pattern_framework_02_IHS_INDEX_SIGNAL`：头肩底（IHS）五极值识别与均线过滤指数择时信号（`momentum_trend/breakout_technical`，`direction: 1`）
3. `KB_gh_qp_zts_tech_pattern_framework_03_HS_TOP_SIGNAL`：头肩顶（HS）五极值看跌反转信号（`momentum_trend/breakout_technical`，`direction: -1`）
4. `KB_gh_qp_zts_tech_pattern_framework_04_TRI_BROAD_RECT`：发散/收敛三角形、矩形与双顶双底形态族（`network_graph_alt/similarity_pattern`，`direction: 0`）
