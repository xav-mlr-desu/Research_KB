---
schema_version: '2.0'
doc_id: gh_qp_chip_distribution
title: 筹码分布（CYQ）与换手率半衰期衰减筹码因子（CGO）复现（广发证券）
source_type: broker_pdf
institution: 广发证券
institution_type: sellside_broker
source_channel: github_quantsplaybook
series: 多因子Alpha系列报告之（二十七）
authors:
- QuantsPlaybook (hugo2046)
report_date: '2023-04-12'
year: '2023'
publish_date: '2023-04-12'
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
- convertible_bond
migration_matrix:
  cn_equity: native
  futures_commodity: adapt_needed
  futures_index: adapt_needed
  futures_treasury: not_applicable
  etf_lof: direct
  convertible_bond: direct
  options: unassessed
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- dl_rl_gp_mining
- index_enhancement
economic_l1:
- behavioral_crowding
- liquidity_microstructure
economic_l2:
- disposition_cgo_salience
- turnover_amihud_illiq
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
- deep_learning
- tree_boosting
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2023/广发证券/2023-04-12_gh_qp_chip_distribution_cyq_turnover_chips.md
abstract: 基于 QuantsPlaybook 对广发证券《多因子Alpha系列报告之（二十七）——基于筹码分布的选股策略》的 Qlib + Numba 复现代码，系统整理两类筹码估计算法（路径依赖换手率衰减 CGO 高阶矩 ARC/VRC/SRC/KRC 与陈浩 CYQ 三角/均匀分布衍生指标 CYQK_C/ASR/CKDW/PRP），记录 Qlib Transformer 实测指标，并精准标注源码中存在的 3 处实现偏差。
---

# 筹码分布（CYQ）与换手率半衰期衰减筹码因子（CGO）复现（广发证券）

## 1. 元数据与来源说明

- **参考原始报告**：广发证券《多因子 Alpha 系列报告之（二十七）——基于筹码分布的选股策略》（本文件夹未附带原始 PDF，参考名称与算法框架核验自 `README.md`；原报告精确发布日期与分析师姓名未在文件夹中记录）
- **复现作者与日期**：`hugo2046`（QuantsPlaybook），Notebook 运行日志日期 `2023-04-09 ~ 2023-04-12`
- **开源复现仓库**：`https://github.com/hugo2046/QuantsPlaybook`（路径：`B-因子构建类/筹码因子/`）
- **核验文件**：
  - 文档：`README.md`
  - Notebook：`筹码分布因子.ipynb`（37 cells）
  - 核心算子源码：`scr/distribution_of_chips.py`、`scr/turnover_coefficient_ops.py`、`scr/cyq.py`、`scr/cyq_ops.py`、`scr/factor_expr.py`

---

## 2. 核心逻辑、精确公式与实现口径

筹码分布旨在刻画二级市场持仓成本与盈亏分布，从而定量捕捉**前景理论/处置效应（Disposition Effect）**：投资者倾向于过早卖出盈利筹码（止盈阻力）、长期死扛亏损筹码（套牢锁定）。该目录实现了两条技术路线共 16 个 Qlib 自定义算子。

### 2.1 路线一：换手率路径依赖衰减筹码（CGO 四阶矩，窗口默认 $N=60$）

1. **路径依赖调整换手率与归一化权重**（`calc_adj_turnover` / `calc_normalization_turnover`）：
   $$\text{ATR}_{t-k} = TR_{t-k} \prod_{j=0}^{k-1}(1 - TR_{t-j}), \qquad w_{t-k} = \frac{\text{ATR}_{t-k}}{\sum_{m=0}^{N-1} \text{ATR}_{t-m}}$$
   *注*：代码 `calc_rc` 使用收盘价 $P_t$（而非 VWAP）计算**相对资本收益（RC）**：
   $$RC_{t-k} = 1 - \frac{P_{t-k}}{P_t} = \frac{P_t - P_{t-k}}{P_t}$$
2. **筹码分布四阶代理变量**（`scr/turnover_coefficient_ops.py`）：
   - **ARC（筹码平均盈亏均值，即 CGO）**：$\text{ARC}_t = \sum_{k=0}^{N-1} w_{t-k} RC_{t-k}$
   - **VRC（筹码盈亏方差/分散度）**：$\text{VRC}_t = \frac{N}{N-1}\sum_{k=0}^{N-1} w_{t-k}(RC_{t-k} - \text{ARC}_t)^2$
   - **SRC（筹码盈亏偏度）**：$\text{SRC}_t = \frac{\frac{N}{N-1}\sum w_{t-k}(RC_{t-k} - \text{ARC}_t)^3}{\text{VRC}_t^{1.5}}$
   - **KRC（筹码盈亏峰度/两极分化）**：$\text{KRC}_t = \frac{\frac{N}{N-1}\sum w_{t-k}(RC_{t-k} - \text{ARC}_t)^4}{\text{VRC}_t^2}$

### 2.2 路线二：陈浩筹码分布（CYQ，三角/均匀/换手衰减，窗口默认 $N=80$）

1. **每日价位成交量密度核函数 `curpdf`**（使用 Numba 加速，步长 `step=0.01`）：
   - **三角分布（`_T`）**：区间 $[L_t, H_t]$，众数位置 $c = \frac{C_t - L_t}{H_t - L_t}$，峰值处取最高密度，归一化乘以当日成交量 $V_t$。
   - **均匀分布（`_U`）**：区间内等密度分配成交量。
   - **递推累积筹码分布 `cumpdf`**（衰减系数 $A$ 默认 1.0）：
     $$\text{decay}_t = \text{turnover\_rate}_t \cdot A, \qquad \text{cumpdf}_t = \text{cumpdf}_{t-1} \cdot (1 - \text{decay}_t) + \text{decay}_t \cdot \text{curpdf}_t$$
2. **四大衍生筹码指标**（`scr/cyq.py`，`ChipFactor` 类）：
   - **获利盘比例 `CYQK_C`**：$F_{\text{cumpdf}}(C_t) = \frac{\sum_{p \le C_t} \text{cumpdf}(p)}{\sum_p \text{cumpdf}(p)}$
   - **活动筹码 `ASR`**：当前价 $\pm 10\%$ 区间内筹码占比：$F_{\text{cumpdf}}(1.1 C_t) - F_{\text{cumpdf}}(0.9 C_t)$
   - **价格相对位置 `PRP`**：$\frac{C_t}{P_{50\%}} - 1$，其中 $P_{50\%} = \text{get\_cost}(0.5)$ 为筹码中位成本价
   - **成本重心 `CKDW`**：定义式为 $\frac{\text{平均成本价} - \text{最低成本价}}{\text{最高成本价} - \text{最低成本价}}$

### 2.3 源码级实现偏差核验（重要复现警告）

经逐行审查 `scr/` Python 源码，发现 **3 处必须修正的 Bug**：
1. **`scr/distribution_of_chips.py` `calc_uniform_pdf`**：调用时误传 `loc=close` 而非 `loc=low`（导致 `[low, close)` 区间筹码密度被置 0，且超过 `high` 被截断）。
2. **`scr/cyq.py` `get_ckdw`**：`min_p = winsorize.idxmin()` 与 `max_p = winsorize.idxmax()` 返回的是**成交量最小/最大对应的价格**，而非筹码分布的最低/最高成本价格；实盘应改为 `get_cost(0.05)` / `get_cost(0.95)` 或有效支撑区间端点。
3. **`scr/cyq.py` `calc_dist_chips` (`method="turn_coeff"`)**：使用 `index=arr[:, 1]` 即 **`high` 最高价**作为成本价索引，而非 `arr[:, 0]`（`close` 收盘价或均价）。

### 2.4 Notebook Qlib 实测结果核验

*(注：单因子 IC/分组收益仅以图表输出，未打印数值表；以下为源码运行日志中的模型复合测试集指标。)*

| 模型 / 特征集合 | 股票池与测试区间 | IC | ICIR | RankIC | RankICIR | 无费超额年化 / IR | 扣费超额年化 / IR | 扣费最大回撤 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Transformer (16L, 8H) / `ARC,VRC,SRC,KRC` (4 特征) | `pool`（测试 2021/01–2023/02） | `0.0189` | `0.118` | `0.0181` | `0.104` | `24.26%` / `1.660` | `14.16%` / `0.967` | `-14.43%` |
| Transformer_TS (8L, seq=20) / 12 个 CYQ 特征 | `csi300`（测试 2020/01–2023/02） | `0.0094` | `0.075` | `0.0092` | `0.072` | `11.05%` / `1.045` | `1.28%` / `0.121` | `-28.13%` |

*(注：基准测试区间 `csi300` 2020–2023 年化 1.50%、最大回撤 -47.34%；`pool` 2021–2023 年化 -10.10%。CYQ 特征组在 `transformer_ts` 下计算耗时极长——代码注释提示生成数据集约 200~300 分钟。)*

---

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)
- **实用性评估**：换手衰减四阶矩（`ARC/VRC/SRC/KRC`）计算轻快、数学干净、无价格离散化网格误差，**显著优于 CYQ 网格分布法**（后者对复权价变敏感、步长 0.01 导致高价股网格爆炸）。
- **落地建议**：修复 `calc_uniform_pdf`、`get_ckdw` 与 `turn_coeff` 索引 bug 后，优先将 `ARC/VRC/SRC/KRC` 并入多因子库作为处置效应/行为拥挤维度；建议与传统反转、波动率、流动性做正交化并改用 **VWAP（`amount / vol`）** 替代 `close` 以更精准代表日内真实建仓成本。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)
- **可直接用于分钟/日频 CTA**：**需适配后迁移（`adapt_needed`）**！期货无固定“总流通股本”概念，传统 `turnover_rate = vol / float_shares` 缺失，但可通过 **换手率代理变量** 完美映射：
  $$TR^{\text{fut}}_t = \frac{\text{Volume}_t}{\text{OpenInterest}_t}$$
  并结合 **持仓量增减（$\Delta OI$）** 区分新开仓成本搬移与平仓离场（仅在 `OI` 扩张日或按 `min(1, vol / (2*OI))` 衰减旧筹码，防止高日内换手商品如螺纹/焦炭迅速忘却远期套牢区）。
  - 在商品期货连续合约换月时，必须使用**后复权价格**或**按价差平移后的价格序列**计算 `RC` 与 `CYQ` 网格，避免换月跳空制造虚假巨量亏损筹码。
  - **国债期货**：套保与机构持仓高度集中于票息曲线而非散户成本锚定，`not_applicable`。
- **可用 500ms 五档快照近似替代 L3**：不需要逐笔委托；若用于日内筹码分布（Volume Profile / TPO），可用 **500ms 快照增量成交量按 VWAP 价位直方图累加** 近似替代逐笔分价成交表，精度显著高于日线三角分布假设。
- **依赖逐笔委托无法直接复现**：日线 CYQ 本身是对真实持仓成本分布的粗糙近似（依赖“换手均匀作用于历史各日”强假设）；真实机构/散户成本分布（类似停运前的 TopView）无法从公开行情精确恢复。

### 3.3 高频做市/执行 (`hft_maker`)
- **日内筹码密集区（Volume-at-Price Profile）映射**：将 CYQ 概念降维至日内 **成交量分布直方图（按 tick size 分桶，带时间指数衰减 $\lambda$）**：
  - `ASR` 对应 **当前盘口价位 $\pm k$ ticks 的局部筹码密度**——高密度区（POC 附近）支撑/阻力强，价格均值回归概率高，做市商可适当缩小价差加速双边周转；低密度真空区（LVN）价格易滑穿，应主动扩大报价价差防止逆向选择；
  - `PRP = mid / VPOC - 1` 度量当前价格偏离日内持仓中枢的距离，可用于 **库存回归倾斜** 与 **执行算法挂单价位选择**（在筹码峰内侧挂被动限价单以提高成交率与队列优势）。

### 3.4 可直接落地的候选因子/信号表达式清单
1. `KB_gh_qp_chip_distribution_01_ARC_CGO`：`sum(norm_adj_turnover(turnover, 60) * (1 - ref(vwap, k) / vwap))`（`ARC`，典型窗口 60 日）
2. `KB_gh_qp_chip_distribution_02_VRC_DISPERSION`：`N/(N-1) * sum(w_k * (rc_k - arc)^2)`（筹码分散度 `VRC`，同源可衍生偏度 `SRC` 与峰度 `KRC`）
3. `KB_gh_qp_chip_distribution_03_CYQK_C_WINNER`：`cyq_cdf(cumpdf_triang(close, high, low, vol, turnover, 80), close)`（获利盘比例 `CYQK_C`）
4. `KB_gh_qp_chip_distribution_04_ASR_ACTIVE`：`cyq_cdf(cumpdf, 1.1*close) - cyq_cdf(cumpdf, 0.9*close)`（活动筹码占比 `ASR`）
5. `KB_gh_qp_chip_distribution_05_PRP_REL_POS`：`close / cyq_cost(cumpdf, 0.5) - 1`（价格相对中位成本位置 `PRP`）
