---
schema_version: '2.0'
doc_id: paper_nber_13249_comm_fundamentals
title: The Fundamentals of Commodity Futures Returns
source_type: academic_paper
institution: Wharton_Yale
institution_type: academic
source_channel: NBER Working Paper 13249 / CTA-Quant-Papers
series: NBER Working Paper
authors:
- Gary B. Gorton
- Fumio Hayashi
- K. Geert Rouwenhorst
report_date: '2007-07-01'
year: '2007'
publish_date: '2007-07-01'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- futures_commodity
applicable_assets:
- futures_commodity
- etf_lof
migration_matrix:
  cn_equity: not_applicable
  futures_commodity: native
  futures_index: not_applicable
  futures_treasury: not_applicable
  etf_lof: adapt_needed
  convertible_bond: not_applicable
  options: adapt_needed
research_domain: alpha_factor
strategy_tracks:
- cta_fundamental_inventory
- cta_term_structure_carry
- cta_trend_momentum
economic_l1:
- fundamental_quality_growth
economic_l2:
- commodity_inventory_profit
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- futures_spot_inventory
- futures_oi_term_seats
reproducibility: needs_alt_or_external_data
methodology:
- cross_sectional_sorting
- statistical_econometric
- closed_form_formula
kb_status: tier1_verified
external_report_ids:
- NBER:w13249
source_url: http://www.nber.org/papers/w13249
digest_rel_path: digests/2007/Wharton_Yale/2007-07-01_paper_nber_13249_comm_fundamentals_storage_inventory.md
abstract: 论文在扩展 Deaton-Laroque (1992) 与 Routledge-Seppi-Spatt (2000) 仓储理论模型后，基于 1969–2006 年 31 种大宗商品的月度实物库存数据与期货价格验证：便利收益（基差）是归一化库存 I/I* 的非线性递减函数，低库存状态对应更高断货风险与期货风险溢价。低库存组合年化跑赢高库存组合 8.06%（t=3.19）；作为库存状态的价格代理，高基差、高 12 个月期货动量与高 12 个月现货动量分别带来 10.23%、13.36% 与 13.85% 的年化多空超额收益；同时否证了凯恩斯套保压力（CFTC 商业持仓）对事前风险溢价的预测能力。
---

# The Fundamentals of Commodity Futures Returns（库存状态、基差与商品动量本质）

## 1. 元数据与来源说明

- **标题**：The Fundamentals of Commodity Futures Returns
- **作者**：Gary B. Gorton（Wharton School, University of Pennsylvania & NBER）、Fumio Hayashi（Tokyo & NBER）、K. Geert Rouwenhorst（Yale School of Management & NBER）
- **机构归属**：`Wharton_Yale`（`academic`）
- **版本与日期**：NBER Working Paper No. 13249，**July 2007**（注：本地归档文件名为 `27_Fundamentals_Commodity_Futures_Returns_Gorton2013.pdf`，2013 年为其 *Review of Finance* 正式发表年份；本文所有公式与实证数字均严格核验自本地 2007 年 7 月 NBER WP 13249 原件，共 63 页）。
- **来源链接**：
  - 原文 NBER URL：<http://www.nber.org/papers/w13249>
  - 收录仓库：<https://github.com/jackywong1228/CTA-Quant-Papers>
- **核验方式**：全文 `pdftotext` 提取 + 关键表格（Table 4, PDF p.51；Table 5, PDF p.52）`page_image` 目视核对。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 理论框架：仓储理论与正态贴水假说

1. **仓储理论（Theory of Storage, Eq. 1）**：基差的负值等于持有成本（无风险利息 + 边际仓储费）减去便利收益 $c_t$：
   $$F_{t,T} - S_t = S_t r_t + w_t - c_t \tag{1}$$
2. **正态贴水假说（Normal Backwardation, Eq. 2）**：
   $$F_{t,T} - S_t = \left[E_t(S_T) - S_t\right] - \pi_{t,T}, \qquad \pi_{t,T} \equiv E_t(S_T) - F_{t,T} \tag{2}$$
3. **扩展 DL/RSS 模型核心推论（Section 2 & Appendix A）**：引入风险厌恶投资者与面临破产成本的库存持有者后，库存非负约束（$I_0 \ge 0$）内生同时产生**便利收益**与**风险溢价**：
   - **非线性逆向关系**：库存 $I$ 越接近断货（stock-out），基差斜率越陡峭（负向凸性）；
   - **风险溢价逆向关系**：低库存削弱缓冲能力，未来现货价格条件方差 $\text{Var}(\Gamma_1)$ 升高，套保者需向多头支付更高风险溢价；
   - **商品动量根源**：库存需靠新产能缓慢修复（月度一阶自相关中位数 $>0.90$），过去正向需求/负向供给冲击推高现货与期货价，成为低库存状态的持久化价格信号。

### 2.2 核心变量定义与数据处理

- **样本**：1969-12 至 2006-12，33 种 CRB/LME 商品（剔除电力、黄金、白银；剔除无月度库存的糖和糙米后，库存回归使用 **31 种商品**）。
- **月度滚动超额收益（Section 3.1）**：选取到期日 $T$ 晚于下月末的最近月合约：
  $$r_{t+1} = \frac{F_{t+1,T} - F_{t,T}}{F_{t,T}}$$
- **年化基差（Basis, Footnote 6, p.10）**：
  $$\text{Basis}_t = \left(\frac{F_1}{F_2} - 1\right)\cdot \frac{365}{D_2 - D_1}$$
  其中 $F_1, F_2$ 为最近与次近月期货价，$D_1, D_2$ 为各自剩余交易/自然日（原文写 "days until the last trading date"）。
- **归一化库存（Normalized Inventory, Section 3.2 & Footnote 8）**：对库存对数 $\ln(I_t)$ 施加 **Hodrick-Prescott (HP) 滤波**提取“正常库存” $\ln(I_t^*)$，平滑参数取季度标准 160,000 按四次方频率折算：$\lambda_{\text{monthly}} = 160{,}000 \times 3^4 = 12{,}960{,}000$（保留约 30 年及以上极低频趋势）。偏离度定义为 $x = I/I^*$ 或 $100\ln(I/I^*)$。
- **非线性三次样条检验（Section 4.1, Footnote 10）**：在单个节点 $x_1 = 1$（即 $I = I^*$）处设定连续二阶导数的三次样条：
  $$\text{Basis} = \text{seasonal dummies} + \beta_1 x + \beta_2 x^2 + \beta_3 x^3 + \beta_4(x-1)^3 \mathbf{1}_{\{x>1\}} + \varepsilon$$
- **套保压力（Hedging Pressure, Section 6）**：CFTC 商业交易者（Commercials）净多头占总持仓比例（注：Table 10 采用商业净多头占比，负斜率对应商业套保增加伴随高收益）。

### 2.3 核心实证结果（严格对应原文表格）

**（1）基差—库存非线性关系（Table 3 叙述，Section 4.1 p.14–15）**
- 在正常库存 $I=I^*$ 处，几乎所有品种斜率为负；**难存储/高成本能源板块合并 OLS 斜率达 -154.6**，而易存储工业金属仅 **-5.1**。
- 铜（Copper）在 $I/I^*=1.0$ 处斜率 $-3.2$（$t=-0.61$），当库存下降 25% 至 $I/I^*=0.75$ 时斜率陡增至 **$-15.3$**（$t=-2.76$），斜率变化量 $12.1$（$t=5.64$）。

**（2）线性库存回归（Table 4, PDF p.51，相对 $I/I^*$）**
- 绝大多数板块系数为负但单品种噪声大：Energies 组 $-8.706$（$t=-1.75$），Meats 组 $-2.819$（$t=-2.22$），Grains 组 $-0.773$（$t=-1.43$），Softs 组 $-0.240$（$t=-0.64$），Metals 组 $-0.040$（$t=-0.09$）。

**（3）单因子截面排序组合年化超额收益（相对等权指数，Table 5–8，% p.a.）**

| 排序信号 | 方向 | 1969/12–2006/12 多空差 | $t$-stat | 月度胜率 | 1986/1–2006/12 | 1990/12–2006/12 |
|---|---|---:|---:|---:|---:|---:|
| **Normalized Inventory ($I/I^*$)** (Table 5) | Low - High | **+8.06%** (High-Low = -8.06%) | **3.19** | 56.53% (Low>EW) | +7.25% ($t=2.34$) | +8.75% ($t=2.82$) |
| **Futures Basis** (Table 6) | High - Low | **+10.23%** | **3.73** | 57.88% | +9.74% ($t=3.36$) | +11.57% ($t=4.08$) |
| **De-meaned Basis** (p.20 正文) | High - Low | **+10.13%** | **3.52** | 未报告 | 未报告 | 未报告 |
| **Prior 12M Futures Return** (Table 7) | High - Low | **+13.36%** | **4.93** | 58.11% | +13.84% ($t=4.34$) | +15.36% ($t=4.60$) |
| **Prior 12M Spot Return** (Table 8) | High - Low | **+13.85%** | **4.95** | 57.88% | +17.37% ($t=4.94$) | +16.03% ($t=4.47$) |

- **共同库存特征（Table 5–8 Panel B）**：
  - 高基差组合选中品种平均库存 $-14.87\%$、低基差 $+15.31\%$（$t=-17.08$）；
  - 高期货动量组合平均基差 $+6.73\%$、库存 $-9.30\%$，低动量基差 $-9.96\%$、库存 $+9.88\%$（基差差 $t=19.15$，库存差 $t=-8.26$）；**高基差与高动量组合收益相关性高达 0.87**（p.21）；
  - **正交残差检验（Section 6, p.25）**：将 High Basis 对 Low Inventory 回归，截距 $2.4\%$ p.a.（$t=1.58$）；High Momentum 对 Low Inventory 回归，截距 $4.0\%$ p.a.（$t=2.27$）；二者正交残差互回归截距不显著，暗示除实测库存外存在共同未被测量的稀缺/风险因子。
- **否证套保压力假说（Table 10, 1986/12–2006/12）**：CFTC 商业净多头占比与**当期**收益显著负相关（平均 $R^2 \approx 10\%$，如原油斜率 $-0.49, t=-6.73$；天然气 $-0.77, t=-6.13$），但**滞后一期**预测回归斜率普遍不显著（平均 $R^2 < 1\%$）。表明商业套保是对价格变动的被动反应而非风险溢价定价原因。

### 2.4 假设与实盘隐患

- **HP 滤波前视偏差警示**：原文使用全样本 HP 滤波计算 $I^*$，实盘或回测必须改为**扩展窗口/滚动单边趋势（如 3–5 年同期中位数或单边滤波）**，否则存在严重前视偏差。
- **库存数据滞后与修正**：原文明确提示实物库存存在发布滞后与事后修正（如 Butter/Lumber 等），这也是作者推荐用无滞后的**价格信号（基差、期现货 12M 动量）**作为代理的核心原因。
- **未报告交易成本**：未扣除手续费、滑点及展期成本；等权月度再平衡基准指数年化超额收益 5.48%、波动率 13.5%、平均基差 -2.10%（Table 1）。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)

- **可用性（`not_applicable`）**：实物仓储与断货风险溢价机制仅适用于可存储大宗商品，不直接适用股票截面。间接映射仅存在于周期股行业轮动（以国内商品期货基差/显性库存去化率作为煤炭、有色、黑色、化工股盈利景气领先指标）。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)

- **可直接用于分钟/日频 CTA**：**原生适用（`native`）**！本论文奠定了经典商品 CTA 三大核心截面因子：
  1. **展期基差（Basis）**及**时序去均值基差（De-meaned Basis）**——无需外部库存数据，完全避免发布滞后；
  2. **12 个月期货动量**与**12 个月现货（近月）同比变动**——同时剥离农产品季节性；
  3. **库存代理（`I/I*` 改用单边历史同期滚动均值/分位数）**——结合上期所/大商所/郑商所仓单量与第三方社会库存（钢联/卓创/隆众）可构建真实基本面库存因子（需严格对齐公布日期防未来函数）。
- **股指/国债期货**：`not_applicable`（无物理库存非负约束）。
- **可用 500ms 五档快照近似替代 L3**：不需要 L3，但换月与高波动低库存逼仓期（高基差、高偏度）可利用 500ms 盘口深度不平衡监控流动性枯竭风险。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市/执行 (`hft_maker`)

- **风险状态变量映射**：根据 DL/RSS 模型结论，低库存 + 强 Backwardation 状态下未来现货波动率与右尾跳升风险（正偏度、肥尾）显著上升。高频做市引擎应将 `(Basis, 仓单/库存分位)` 作为**隔夜/日内风控乘数**——对处于低库存极值的品种（如低库存原油/有色/化工）动态放宽做市价差、压降空头库存硬上限。

### 3.4 可直接落地的候选因子/信号表达式清单

1. **去前视偏差相对库存偏离度（负向）**：`inv_dev = -log(inventory_pit / ts_mean_seasonal(inventory_pit, 5y))`（低库存做多，严格 PIT 发布日期对齐）
2. **年化展期基差**：`basis_ann = (F1 / F2 - 1.0) * 365.0 / (D2 - D1)`
3. **时序去均值基差（剥离品种静态仓储属性）**：`basis_dm = basis_ann - ts_mean(basis_ann, 756)`（原文全样本去均值，实盘改用 3 年滚动均值）
4. **12 个月商品期货动量**：`comm_fut_mom_12m = F_roll_close / delay(F_roll_close, 252) - 1.0`
5. **12 个月现货（近月）同比稀缺度**：`comm_spot_yoy = S_near / delay(S_near, 252) - 1.0`
