---
schema_version: '2.0'
doc_id: bis_wp1401_china_shocks_inflation
title: 'When China buys, not when it sells: the divergent global inflation effects of Chinese shocks'
source_type: academic_paper
institution: BIS
institution_type: independent_research
source_channel: BIS Working Papers
series: BIS Working Papers No 1401
authors:
- Benjamín Álvarez
- Gabriel Zelpo
report_date: '2026-11-20'
year: '2026'
publish_date: '2026-11-20'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cross_border
primary_assets:
- futures_commodity
- rates_bond
- fx_crypto
- multi_asset
applicable_assets:
- futures_commodity
- futures_treasury
- rates_bond
- equity
- fx_crypto
- multi_asset
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: adapt_needed
  futures_treasury: direct
  etf_lof: adapt_needed
  convertible_bond: not_applicable
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- macro_cycle_clock
- cta_fundamental_inventory
- treasury_rates_curve
economic_l1:
- macro_cross_asset
economic_l2:
- growth_inflation_credit
- liquidity_rates_fx
- commodity_equity_linkage
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- rates_macro_indicators
- futures_spot_inventory
reproducibility: needs_feature_eng
methodology:
- statistical_econometric
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- BIS:WP1401
source_url: https://www.bis.org/publications/working-paper-1401-when-china-buys-not-when-it-sells-divergent-global-inflation-effects-chinese-shocks
digest_rel_path: digests/2026/BIS/2026-11-20_bis_wp1401_china_shocks_inflation.md
abstract: 论文（BIS Working Papers No 1401，2026年11月20日）使用包含6个变量的符号约束与叙事约束贝叶斯SVAR（12阶滞后，2006m1–2025m12）识别中国本土需求冲击与不利供给冲击，并在56个经济体（占除中国外全球GDP约76%）的月度统一口径CPI面板（2007m1–2025m12，12,069个国家-月观测）上通过平滑面板局部投影（联合传递SVAR旋转集合与6个月分块Bootstrap不确定性）估计跨国通胀溢出。核心结论呈现显著非对称性：“中国买（需求冲击）”而非“中国卖（不利供给冲击）”主导全球通胀传导。1标准差扩张性中国需求冲击使海外整体CPI累计上升0.28 pp（12个月）和0.36 pp（24个月），90%置信带全程排除零；核心CPI仅升0.11 pp（12M）与0.17 pp（24M）。细分项集中于商品（24M +0.50 pp）而非其他服务（+0.15 pp），尤以能源（6M +1.60 pp、24M +1.94 pp）与食品（24M +0.31 pp）最为剧烈，耐用品仅+0.11 pp。机制上，中国需求冲击推升IMF大宗商品价格指数（6M +6.27%）、BDI（3M +10.41%）、上海-鹿特丹集运运价（6M +11.92%）、海外工业生产（6M +0.64%）及伙伴货币兑美元升值（6M 1.21%）。相比之下，1标准差不利中国供给冲击对海外整体CPI平均效应不显著（12M +0.07 pp、24M +0.13 pp，90%置信带含零），仅显著推升中国制造业出口单价（6M +0.83%），且在近期本币兑RMB/USD贬值经济体中传导略强（仅68%显著）。历史分解显示2014–16年中国冲击拉低海外整体CPI累计2.31 pp（占偏离-4.2 pp逾半），2020–22年贡献+2.21 pp，2023–25年贡献-1.10 pp。
---

# When China buys, not when it sells: the divergent global inflation effects of Chinese shocks

## 1. 元数据与来源说明

- **标题**：When China buys, not when it sells: the divergent global inflation effects of Chinese shocks
- **作者**：Benjamín Álvarez（Central Bank of Chile）、Gabriel Zelpo（BIS）
- **机构归属**：`BIS`（`independent_research`）
- **系列与日期**：*BIS Working Papers* No 1401，封面印刷 `November 2026`，正文第 1 页（PDF p.3）落款 **`20th November 2026`**（共 66 页；BIS 官网发布线索为 `2026-11-30`）
- **来源链接**：<https://www.bis.org/publications/working-paper-1401-when-china-buys-not-when-it-sells-divergent-global-inflation-effects-chinese-shocks>
- **核验方式**：全文 66 页提取文本逐节通读（含正文 Sections 1–9 与 Appendices A.1–A.12 全部表格 Table 1–24），所有数学符号与数字均完整清晰无乱码，无需图面近似替代表格数据。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 第一步：月度中国经济活动指数（Bridge Equation + Hamilton 滤波，Appendix A.12 Eq. 19–22）

作者用 6 个月度高频实物与金融指标（经季节调整）：**汽车销量（car sales）、信贷脉冲（credit impulse）、铜进口量（copper imports）、水泥产量（cement production）、社会消费品零售总额（retail sales）、发电量（electricity generation）**。

1. **年度桥接回归**（$N=20$ 年）：将指标月均值取年均值 $\bar{A}_{k,y} = \frac{1}{12}\sum_{m\in y} A_{k,m}$，OLS 回归官方实际 GDP 增速：
   $$g_y^{\mathrm{GDP}} = \alpha + \sum_{k=1}^6 \beta_k \Delta\log \bar{A}_{k,y} + \varepsilon_y \tag{19}$$
2. **月度映射与复合指数**：保持弹性 $\beta_k$ 不变、截距缩放 $1/12$，生成月度水平指数（初始基期 100）：
   $$\hat{g}_t = \frac{\alpha}{12} + \sum_{k=1}^6 \beta_k \Delta\log A_{k,t}, \qquad I_t = 100 \prod_{s\le t}(1 + \hat{g}_s/100) \tag{20–21}$$
3. **Hamilton (2018) 周期提取**（超前 $h=8$、滞后阶数 $p=4$）：
   $$\log I_{t+h} = \gamma_0 + \sum_{j=0}^{p-1}\gamma_{j+1}\log I_{t-j} + c_{t+h} \tag{22}$$
   > 样本外留一法（LOO）预测官方年度 GDP 增速的 RMSE 为 **1.4 pp**（优于历史均值 3.0 pp 和上一年增速 2.5 pp）；季度同比与官方 GDP 相关性达 **0.93**（剔除 2020–21 年为 **0.88**），优于 Barcelona et al. (2022) 的 China Now（0.89）。

### 2.2 第二步：符号+量级+叙事约束贝叶斯 SVAR（Sec. 4.1 Eq. 1–3, Table 2）

月度样本 `2006m1–2025m12`（2006 年用作 12 阶滞后初始值），状态向量 $y_t \in \mathbb{R}^6$：
1. 中国经济活动周期分量 $\hat{c}_t$（log points）；
2. 中国 PPI 月度对数差分（$\Delta\log\mathrm{PPI}_t$）；
3. **相对商品价格**：IMF 全商品价格指数月度对数差分 − 中国 PPI 月度对数差分；
4. 中国供给 PMI（供应商交货时间[反转]、产成品库存、购进价格三项分指标标准化均值）；
5. **相对世界活动**：除中国外全球工业生产（GDP 加权）周期分量 − 中国活动周期分量；
6. **相对供应链压力**：标准化 GSCPI − 标准化中国供给 PMI。

$$A_0 y_t = \mu + \sum_{i=1}^{12} A_i y_{t-i} + \epsilon_t, \qquad \epsilon_t \sim \mathcal{N}(0, I_6) \tag{1}$$

采用 Litterman (1986) Minnesota 先验（一阶自身滞后均值 0.8，$\lambda_1=0.1, \lambda_2=0.5, \lambda_3=1, \lambda_4=100$，保留 500 组后验抽样；按 Arias et al. 2018 抽取正交旋转 $Q$ 使每组先验得 24 组满足符号约束共 12,000 组旋转，再经量级与叙事约束接受-拒绝筛出 **387 组**，等间隔取 **300 组**进入第二阶段）。

**三重识别约束（Table 2）**：
- **同期（$h=0$）符号约束**：
  - 中国需求冲击（Demand）：中国活动 `+`、PPI `+`、供给 PMI `+`、世界IP−中国 `−`、GSCPI−中国PMI `−`；
  - 中国不利供给冲击（Supply，通胀型）：中国活动 `−`、PPI `+`、供给 PMI `+`、世界IP−中国 `+`、GSCPI−中国PMI `−`；
  - 全球商品冲击（Commodity）：中国活动 `−`、PPI `+`、相对商品价格 `+`、供给 PMI `−`；
  - 世界需求（World demand）：中国活动 `+`、PPI `+`、世界IP−中国 `+`、GSCPI−中国PMI `+`；
  - 世界不利供给（World supply）：中国活动 `−`、PPI `+`、供给 PMI `+`、世界IP−中国 `−`、GSCPI−中国PMI `+`。
- **本土主导量级约束（Eq. 3）**：$\min(|a_{A,D}|, |a_{A,S}|) > \max(|a_{A,WD}|, |a_{A,WS}|)$（本土冲击对中国活动的同期影响绝对值大于任一世界冲击）。
- **叙事符号约束（5 个典型事件）**：2015m8 中国需求 `< 0`（811 汇改与股灾）；2008m10–11 世界需求 `< 0`；2014m11 商品 `< 0`（OPEC 拒减产）；2022m3 商品 `> 0`（俄乌冲突）；2021m10 世界供给 `> 0`（全球供应链拥堵峰值）。

### 2.3 第三步：平滑面板局部投影（Sec. 4.2 Eq. 4–5; Appendix A.3 Eq. 6）

对经济体 $i$、月份 $t$、预测期 $h = 0, \dots, 24$ 估计累计通胀响应：

$$\sum_{s=0}^h \pi_{i,t+s} = \alpha_{i,h} + \sum_{l=0}^6 \beta_{h,l}\varepsilon_{t-l} + \sum_j \sum_{l=1}^6 \gamma_{h,j,l} X^{(j)}_{i,t-l} + \sum_{c\in\mathcal{P}} \delta_{h,c}\mathbf{1}\{t \le c \le t+h\} + u_{i,t+h} \tag{4}$$

其中 $\pi_{i,t}=100\Delta\log P_{i,t}$，控制变量 $X_{i,t}$ 包含因变量本身、兑美元双边汇率变动及芝加哥联储 NFCI 变动（各 6 阶滞后）；$\mathcal{P}$ 为 `2020m3–2022m12` 疫情月份虚拟变量。异质性检验（Eq. 5）加入时间固定效应 $\gamma_t$ 与交互项 $\varepsilon_{t-l}^{\text{shock}} \times x_{i,t}$（$x$ 为滞后 1 年的自华进口/GDP 占比或滞后 1 个月的标准化 12 个月本币兑 RMB 贬值率）。

平滑处理按 Barnichon and Brownlees (2019) 对二阶差分施加精度加权惩罚（$\lambda = \kappa\bar{w}, \kappa=10$，约留 5 个有效自由度）。**联合不确定性传播**：300 组 SVAR 旋转 × 20 次非重叠 6 个月分块贝叶斯 Bootstrap = **6,000 组估计**，取中位数及 68% / 90% 分位置信带。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 样本与内部验证（Table 1, Tables 3–7）

- **跨国面板**：56 个经济体（34 发达 + 22 新兴），`2007m1–2025m12`（非平衡面板，2007 年 47 国、2016 年起全 56 国），采用 Bajraj et al. (2023) 统一映射至欧盟 HICP 分类及共同欧元区权重的月度季调 CPI（Headline N=12,069，月环比均值 0.27%、SD 0.50%）。
- **外部变量校验（未进入 SVAR）**：
  - **货币政策反应（Table 4）**：中国需求冲击后，7 天回购利率在 $h=3$ 升 **+11.2 bp\*\***、$h=6$ 升 **+12.8 bp\*\***，基准存款利率 $h=6$ 升 **+7.2 bp\*\***，实际 M2 $h=6$ 降 **-0.38%\*\***；不利供给冲击后政策利率无显著反应（两难困境）。
  - **国企 vs 私营（Table 3）**：需求冲击下国企工业增加值同期升 **+0.65\*\***（私营 +0.36 不显著）；不利供给冲击下私营跌幅更深（-0.95\*\* vs 国企 -0.63\*\*）。
  - **中国贸易与进出口单价（Table 5 & 7，UN Comtrade HS 4 位链式单价 2018m2–2024m12）**：需求冲击 3 个月后出口额 **+1.96%\*\***、进口额 **+3.04%\*\***（进口相对出口 **+1.08%\*\***），进口单价（6M **+2.78 pp\*\***）远超出口单价（+0.92 pp\*\*），且出口端以初级品为主（6M **+3.48%\*\***，其中燃料 **+7.30%\*\***、金属矿石 **+2.23%\*\***）；不利供给冲击同期出口额跌 **-1.53%\*\***，初级品出口价不动，**仅制造业出口单价显著上升（3M +0.51%\*\*、6M +0.83%\*\*）**。

### 3.2 海外通胀响应与传导渠道精确数值（Tables 8–15）

**Table 8–10（1 标准差冲击对 56 国累计 CPI 响应，pp；\*\* 表示 90% 带不含零，\* 表示 68% 带不含零）**：

| CPI 分项 | 需求冲击 h=6 | 需求冲击 h=12 | 需求冲击 h=24 | 不利供给 h=6 | 不利供给 h=12 | 不利供给 h=24 |
|---|---:|---:|---:|---:|---:|---:|
| **Headline 整体** | **+0.23\*\*** | **+0.28\*\*** | **+0.36\*\*** | +0.10 | +0.07 | +0.13 |
| **Core 核心** | **+0.05\*\*** | **+0.11\*\*** | **+0.17\*\*** | +0.02 | +0.04 | +0.07 |
| **Goods 商品** | **+0.35\*\*** | **+0.39\*\*** | **+0.50\*\*** | +0.18\* | +0.15 | +0.25\* |
| **Other services 其他服务** | +0.02 | +0.07 | +0.15\* | -0.01 | -0.00 | +0.03 |
| **差值（商品 − 其他服务）** | **+0.33\*\*** | **+0.32\*\*** | **+0.34\*\*** | +0.19\* | +0.15 | +0.21\* |
| **Energy 能源** | **+1.60\*\*** | **+1.41\*\*** | **+1.94\*\*** | +0.78\* | +0.74\* | +1.25\* |
| **Food 食品** | **+0.17\*\*** | **+0.28\*\*** | **+0.31\*\*** | +0.14\* | +0.13 | +0.11 |
| **Durable goods 耐用品** | +0.04 | +0.08\* | +0.11\* | +0.01 | +0.03 | +0.06 |

**Table 11–12（共同传导渠道，1 标准差冲击累计响应，% / 指数点）**：
- **大宗商品（IMF 全商品）**：需求冲击 h=0 **+2.45%\*\***、h=3 **+5.62%\*\***、h=6 **+6.27%\*\***、h=12 **+4.22%\*\***；供给冲击全不显著。
- **航运指数**（注：未加疫情虚拟变量，分航线自 2011m5 起）：需求冲击下 **BDI** h=3 **+10.41%\*\***、集运综合 h=6 **+6.52%\*\***；**上海→鹿特丹** h=6 **+11.92%\*\***、**上海→热那亚** h=6 **+11.73%\*\***；回程洛杉矶→上海 h=12 **+6.13%\*\***。但安慰剂跨大西洋航线（鹿特丹→纽约 h=6 **+5.35%\*\***）在中期亦上升（运力全球重配置）。中国正交化 GSCPI 无显著变化。
- **金融条件与汇率**：需求冲击下芝加哥联储 NFCI 同期宽松 **-0.04\*\***，海外股指（美元计价）h=3 **+3.01%\*\***（本币 +1.95%\*\*），伙伴货币兑美元升值（h=6 **-1.21%\*\***，汇率贸易渠道反而对冲了部分通胀！）。
- **海外工业生产（50 国）**：需求冲击 h=3 **+0.50%\*\***、h=6 **+0.64%\*\***；供给冲击不显著。

**跨国异质性（Tables 13–15）**：
- **自华进口/GDP 占比（52 国，10%–90% 分位跨度 0.9%–5.8%）**：需求冲击下，每提高 1 pp 进口占比，海外工业生产多升 **+0.081%\*\***（h=12），**服务业 CPI 多升 +0.028 pp\*\***（h=24），而商品/能源/食品交互项无显著差异——表明高贸易依赖国经由“实体产出联动”而非直接进口商品价格传导通胀。
- **双边兑 RMB 贬值率（1 SD，滞后 1 月）**：不利供给冲击下，整体/核心 CPI 响应分别高出 **+0.13 / +0.15 pp\***（h=12）及 **+0.34 / +0.38 pp\***（h=24），但 **90% 置信带均含零（仅 68% 显著）**；且作者严谨指出：由于时间固定效应吸收了共同的 USD/CNY 项，**本币兑 RMB 与兑 USD 在数学上无法区分**。

### 3.3 历史分解（辅助 VARX，Table 16，37 国剔除土耳其）

| 时期 | 实际偏离（Headline） | 中国需求 | 中国供给 | **中国合计** | 实际偏离（Core） | **中国合计（Core）** |
|---|---:|---:|---:|---:|---:|---:|
| **2014–16 放缓期** | -4.2 pp | -1.78 pp | -0.26 pp | **-2.31 pp** | -2.0 pp | **-1.36 pp** |
| **2020–22 疫情与复苏** | +9.2 pp | +0.91 pp | +0.99 pp | **+2.21 pp** | +5.8 pp | **+0.84 pp** |
| **2023–25 回落期** | +3.1 pp | -0.44 pp | -0.57 pp | **-1.10 pp** | +5.1 pp | **-0.10 pp** |

（注：分项取各自中位数，因此不必严格加总等于合计项；2020–22 疫情虚拟变量单独吸收 Headline +7.00 pp。）

### 3.4 审计警示与稳健性边界

1. **疫情处理的极端敏感性（Table 19）**：基准 `2020m3–2022m12` 虚拟变量是最保守口径（24M Headline 需求冲击 **+0.36 pp**）；若**不加疫情处理**则翻倍至 **+0.71 pp**，剔除疫情月为 **+0.53 pp**，截断至 2019m12 为 **+0.49 pp**。说明宏观计量若未妥善剥离 2020–22 共同冲击将严重高估弹性。
2. **前瞻性与全球金融周期反向因果（Appendix A.9）**：滞后 6 期美元与 NFCI 可预测 45%–81% 旋转中的中国冲击（但调整后 $R^2$ 仅 **5%–8%**）；若极端地将需求冲击对当期 NFCI、股指、美元创新值全部正交化，24M Headline 响应由 +0.36 pp 降至 **+0.25 pp**（仍全程 90% 显著）。
3. **非对称性与结构断点**：基准下未发现通胀/通缩冲击的显著非对称性（Table 20，反对“单向输出通缩”叙事）；2007–15 vs 2016–25 分样本因后半段置信区间过宽，尚不能统计确认中国影响是否增强。
4. **国内样本应用提醒**：SVAR 冲击是在中国月度指标上识别，迁移至实盘量化择时必须注意**中国 1–2 月春节合并发布工业增加值、宏观数据发布滞后（10–20 天）以及 Hamilton 滤波前视回归参数在滚动实时估算时的重估误差**。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Futures（商品 CTA / 黑色有色能化农产品 / 国债期货）** | `direct` | 月度中国 6 项高频代理（汽车销量、信贷脉冲、铜进口、水泥、社零、发电量）、中国 PPI、PMI 供应链分项、IMF 商品指数、BDI/集运运价（Wind/钢联可得），**无需高频盘口**。 | **一级宏观因子来源**：(1) 论文量化验证了“中国需求扩张 → 全球商品（6M +6.3%）→ BDI（3M +10.4%）→ 燃料/能源（12M +9.7%/24M +1.94pp）与金属矿石”的高胜率传导链，直接构建**“中国活动桥接指数 + SVAR 需求/供给正交分解”**用于大宗商品多空宏观择时（重点超配能源、有色与黑色/干散货链条，规避仅靠供给收缩逻辑押注全球商品上涨）；(2) 在中国国债期货上利用需求冲击后“7 天回购利率 3–6 个月滞后上行 11–13 bp”的规律构建久期避险信号；(3) **严格采用扩展窗口实时估计**（avoid look-ahead）并处理春节 1–2 月数据断档。 |
| **Ashare_LFT（A 股低频/行业轮动）** | `adapt_needed` | 与商品交易台共用月度中国需求/供给冲击序列。 | 映射到行业轮动：正中国需求冲击利好**国企主导的上游资源、工业金属、航运/集运**（论文 Table 3 实证国企增加值弹性为私营近 2 倍）及全球顺周期资产；不利供给冲击压制**私营制造业产出但抬升部分制造业出口单价**，需结合人民币汇率变动区分受损与转嫁能力强的细分出口行业。 |
| **hft_maker（高频做市）** | `not_applicable` | 月度宏观结构模型，无日内微观结构信号。 | 不适用于高频做市；仅在宏观数据发布窗口关注商品/国债波动率切换。 |
