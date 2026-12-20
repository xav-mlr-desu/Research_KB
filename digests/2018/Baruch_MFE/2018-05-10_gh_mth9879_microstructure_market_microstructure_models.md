---
schema_version: '2.0'
doc_id: gh_mth9879_microstructure
title: MTH9879 市场微观结构模型全集（Baruch MFE 课程代码与求解笔记精萃）
source_type: academic_paper
institution: Baruch_MFE
institution_type: academic
source_channel: GitHub_gjimzhou
series: Baruch MFE MTH9879 Market Microstructure Models (Spring 2018)
authors:
- Junliang Zhou
- Jim Gatheral
report_date: '2018-05-10'
year: '2018'
publish_date: '2018-05-10'
content_genre: factor_compendium
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
- futures_index
applicable_assets:
- equity
- futures_index
- futures_commodity
- futures_treasury
- etf_lof
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: unassessed
research_domain: microstructure_execution
strategy_tracks:
- hft_market_making_lob
- optimal_execution_tca
- cta_trend_momentum
economic_l1:
- liquidity_microstructure
- volatility_higher_moments
- order_flow_positioning
economic_l2:
- lob_imbalance_depth
- order_flow_ofi_trade
- spread_impact_exec
- realized_vol_idiosyncratic
input_freq: tick_l3
holding_horizon: multi_horizon
data_tiers:
- l2_orderbook_snapshot
- l3_tick_order_trade
- price_intraday_1m
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- statistical_econometric
- time_series_signal
- convex_portfolio_opt
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/gjimzhou/MTH9879-Market-Microstructure-Models
digest_rel_path: digests/2018/Baruch_MFE/2018-05-10_gh_mth9879_microstructure_market_microstructure_models.md
abstract: 完整精读 Baruch MFE 课程 MTH9879（2018 春季学期，Jim Gatheral 授课、Junliang Zhou 求解）全部 10 份 Jupyter R 求解笔记本、ziSetup.R、RvEstimators.R 及 LLOB 多尺度流动性展示稿，系统萃取零智能订单簿（SFGK/BMP）、盘口失衡微价格、Parlour/Cont-Kukanov/Mike-Farmer 委托决策、Garman/Stoll/Avellaneda-Stoikov 做市报价、Glosten-Milgrom 与 Lee-Ready/MRR 价差分解、Kyle 非对称信息冲击、高频已实现核波动率与 Hayashi-Yoshida 协方差、HAR-RV、订单流长记忆 AR(p)、Obizhaeva-Wang/Almgren-Chriss/Kratz-Schöneborn 及平方根冲击最优执行模型，并对实证结果、代码细节与跨资产（尤其期货 500ms 快照与做市执行）迁移边界进行严格核验。
---

# MTH9879 市场微观结构模型全集（Baruch MFE 课程代码与求解笔记精萃）

## 1. 元数据与来源说明

| 字段 | 内容 |
|---|---|
| 仓库名称 | `gjimzhou/MTH9879-Market-Microstructure-Models` |
| 来源 URL | <https://github.com/gjimzhou/MTH9879-Market-Microstructure-Models> |
| 课程与机构 | Baruch College MFE Program — MTH9879 Market Microstructure Models（`Baruch_MFE`，`academic`） |
| 作者 / 授课 | Junliang Zhou（作业代码与推导求解）、Jim Gatheral（授课与课程模板；本科版位于 `Undergraduate Version/`，由 Tai-ho Wang 讲授） |
| 课程时间与仓库版本 | 作业周期 `2018-02-01`（HW01）至 `2018-05-10`（HW10）；本地 HEAD commit `b64e0063ef962f056bf0bf61dcd02a4c89bc67b7`（`2026-09-25`，provenance/GPL 审计更新） |
| 核心已读文件 | `9879HW01`–`9879HW09_Junliang_Zhou_Sol.ipynb`、`9879HW10_Junliang_Zhou.ipynb`、`ziSetup.R`、`RvEstimators.R`、`README.md`、`DATA-SOURCES.md`、`Lightning Presentation/Lightning_Presentation_Slides.tex` |
| 实证数据说明 | 仓库含 `ziSimResults.rData`、`tqDataBAC_20170919.rData`（BAC 逐笔成交报价）、`tq.rData`（BAC/C 2012-05-04）、`spx_krv.rData`（Oxford-Man SPX 已实现核波动率）及 `highfrequency::realized_library$Dow.Jones.Industrials.Realized.Variance`；`DATA-SOURCES.md` 声明仅记录来源，不构成数据再分发许可 |

> **核验说明**：下文全部公式、参数与实证指标均直接提取自上述笔记本单元格源码与文本输出；对原始求解代码中存在的个别笔误、符号偏差或四舍五入差异均以「核验备注」显式标出，不作任何篡改或外推。

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 零智能限价订单簿（SFGK）与 BMP 近似密度（HW01 Q2–Q4, HW02 Q4, `ziSetup.R`）

- **排队生成机制（`ziSetup.R`）**：以当前买一价 `bestBid()` 与卖一价 `bestOffer()` 为锚点，在距离最优对价 $1,\dots,L$（默认 $L=30$）个价位上均匀投放限价单，总事件到达率：
  $$\Lambda = (n_b + n_s)\delta + \mu + 2L\alpha$$
  其中 $n_b = \sum_{p \ge A - L} Q_b(p)$、$n_s = \sum_{p \le B + L} Q_a(p)$ 为可撤单区间深度，$\alpha$ 为每价位限价单到达率，$\delta$ 为单位挂单撤单率，$\mu$ 为总市价单到达率（买卖各 $\mu/2$）。
- **量纲分析与 BMP 解析密度**：
  - 订单簿斜率（平值处）量纲预测为 $\frac{\alpha^2}{\mu\delta}$，渐近深度为 $\frac{\alpha}{\delta}$。
  - 在常数限价单到达率 $\lambda(u)=\alpha$ 下，Bouchaud-Mézard-Potters（BMP）稳态密度为：
    $$\rho_{\text{BMP}}(\Delta) = \frac{\alpha}{\delta}\left(1 - e^{-|\Delta|/\tilde{\Delta}}\right), \qquad \tilde{\Delta} = \sqrt{\frac{\sigma^2}{2\delta}}$$
  - 其中 $\sigma^2_{DA} = \frac{\mu^2\delta}{\alpha^2}$；以 Gatheral & Oomen (2010) 估计的单事件方差 $\sigma^2_{GO}=0.083$ 折算单限价单方差 $\sigma^2_{GO}/(2P_L)$。
- **已验证仿真结果**（HW01 Q3 Cell 15 stdout，100,000 事件，烧入 100 事件）：

| 参数组 | $(\alpha,\mu,\delta)$ | 理论斜率 $\alpha^2/(\mu\delta)$ | 仿真斜率（Cell 15） | 理论深度 $\alpha/\delta$ | 仿真深度（Cell 15） |
|---|---:|---:|---:|---:|---:|
| I | $(1, 10, 1/5)$ | 0.500 | 0.4935492 | 5 | 4.982676 |
| II | $(1, 8, 1/5)$ | 0.625 | 0.5083231 | 5 | 5.081729 |
| III | $(1, 10, 1/6)$ | 0.600 | 0.6090112 | 6 | 6.101931 |
| IV | $(1, 10, 1/8)$ | 0.800 | 0.8559452 | 8 | 7.983787 |

  > *核验备注*：HW01 Cell 16/17 Markdown 表格数字与 Cell 15 stdout 略有差异（系多次运行结果未同步，如 I 组斜率 0.5013192 vs 0.4935492）；以 Cell 15 实际代码输出为准。HW02 Q4（$\alpha=1,\mu=10,\delta=1/5$，100,000 事件）测得 $P_L = 0.008340167$，$\sigma^2_{GO} = 4.97592$，$\tilde{\Delta}_{GO} = 3.52701$；$\sigma^2_{DA} = 20$，$\tilde{\Delta}_{DA} = 7.071068$。

### 2.2 盘口一档失衡与微价格（HW01 Q4, HW03 Q3）

- 定义买一/卖一订单簿失衡度与预期真实价格（微价格近似）：
  $$I = \frac{Q_B - Q_A}{Q_B + Q_A} \in [-1,1], \qquad \mathbb{E}[S] \approx M + \frac{s}{2}\cdot\frac{4}{\pi}\arctan I$$
  其中 $M=(A+B)/2$，$s=A-B$。
- **已验证仿真结果**（HW01 Q4 Cell 24 stdout，`ziSimResults.rData`，固定 $q_a=1$，$q_b=1,\dots,10$，10,000 次蒙特卡洛路径、每路径 100 事件）：

| $q_b$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $I=(q_b-1)/(q_b+1)$ | 0.000 | 0.333 | 0.500 | 0.600 | 0.667 | 0.714 | 0.750 | 0.778 | 0.800 | 0.818 |
| 均值中间价 | 0.0059 | 0.2155 | 0.4135 | 0.5664 | 0.6685 | 0.7411 | 0.8053 | 0.8096 | 0.8388 | 0.8344 |
| 均值标准误 | 0.0154 | 0.0143 | 0.0131 | 0.0123 | 0.0112 | 0.0104 | 0.0102 | 0.0099 | 0.0098 | 0.0096 |

  > *核验备注*：HW01 Cell 24 代码中 `bidPrice <- simResults[,2*i]` 与 `askPrice <- simResults[,2*i-1]` 变量命名互换，但中间价取平均 `(bidPrice+askPrice)/2` 不受影响。HW01 Q5 指出：因最优报价挂单量不对称使中间价具备可预测动量，真实市场中间价并非鞅；引入失衡修正后的微价格更接近无套利连续鞅假设。

### 2.3 限价/市价单决策：Parlour、Cont-Kukanov 与 Mike-Farmer（HW02 Q1–Q3, Q5）

- **Parlour (1998) 3 步序贯模型**（$n_B=n_A=1, V=5.5, B=5, A=6, \mathbb{P}_2^S=\mathbb{P}_3^S=5/22$）：同侧队列变长会降低限价单成交概率、提升市价单倾向；对侧队列变长则提升对侧市价单倾向，进而提升本侧限价单倾向。HW02 Q1 得出 $t=1$ 均衡概率：MS = $1135/5049$，LS = $22/459$，NS = $5/22$（买侧对称）。
- **Cont-Kukanov (2013) 单场所最优限价挂单量**：已知队列排在前方量 $Q$、半价差 $h$、吃单费 $f$、挂单返佣 $r$、未成交逆向选择惩罚 $\lambda_u = \sigma\sqrt{T}$，对数正态成交量 $\xi = \bar{\xi}\exp(\sigma_\xi Z - \frac{1}{2}\sigma_\xi^2)$ 时：
  $$L^\star + Q = F_\xi^{-1}\!\left(\frac{2h + f + r}{\lambda_u + h + r}\right)$$
  **HW02 Q3 实证参数（MSFT，$S=\$37.50$，日波动 $1\%$，$T=1\%$ 日即 3.9 分钟，$\sigma_\xi=0.5$）**：$\lambda_u = \$0.0375$；BZX（$h=0.005, f=0.003, r=0.0032, \bar{\xi}=105{,}000$）得 $L^\star+Q = 76{,}887$ 股；BYX（$h=0.005, f=-0.0003, r=-0.0003, \bar{\xi}=13{,}000$）得 $L^\star+Q = 7{,}834$ 股。
- **Mike-Farmer 限价/市价单比**：相对同侧最优价距离 $\Delta$ 服从 Student-$t$ 分布（CDF 为 $F$）时，
  $$r_{L/M}(s) = \frac{F(s)}{F(-s)}$$
  随价差 $s$ 扩大而递增，形成负反馈机制，使真实市场价差均值回复速度快于零智能模型。

### 2.4 库存控制与最优做市：Garman、Stoll 与 Avellaneda-Stoikov（HW03 Q1–Q4）

- **Garman (1976) 垄断做市**：给定到达率曲线 $P_A(\lambda)=101-18\lambda+\lambda^2$、$P_B(\lambda)=61+2\lambda+\lambda^2$，最大化 $\text{PnL}=(P_A(\lambda)-P_B(\lambda))\lambda=40\lambda-20\lambda^2$，得最优 $\lambda^*=1, A^*=84, B^*=64, \text{PnL}^*=20$。
- **Stoll (1978) 指数效用无差异报价**（$S\sim N(\mu,\sigma^2)$，风险厌恶系数 $\alpha$，库存 $q$，交易量 $n$）：
  $$B = \mu - \frac{\alpha}{2}(2q + n)\sigma^2, \qquad A = \mu - \frac{\alpha}{2}(2q - n)\sigma^2$$
  结合微价格 $\mu = M + \frac{s}{2}\frac{4}{\pi}\arctan I$，固定价差下的**无差异挂单量**为：
  $$n_B = \frac{s}{\alpha\sigma^2}\left(1 + \frac{4}{\pi}\arctan I\right) - 2q, \qquad n_A = \frac{s}{\alpha\sigma^2}\left(1 - \frac{4}{\pi}\arctan I\right) + 2q$$
- **Avellaneda-Stoikov (2008) 含逆向选择到达率**：设 $\lambda(\delta)=e^{-k\delta \pm \beta q}$，则 $\lambda(\delta)/\lambda'(\delta)=-1/k$，最优报价为：
  $$B = r_B - \frac{1}{\alpha}\log\!\left(1+\frac{\alpha}{k}\right), \qquad A = r_A + \frac{1}{\alpha}\log\!\left(1+\frac{\alpha}{k}\right)$$
  $$r_B(t,S,q) = S - \frac{\alpha}{2}(2q+1)\sigma^2(T-t), \qquad r_A(t,S,q) = S - \frac{\alpha}{2}(2q-1)\sigma^2(T-t)$$
  *核验备注*：HW03 Cell 19 助教红色批注指出，若逆向选择导致多头库存增加时，卖价修正项未必为正（两者均可负且令价差加宽）。

### 2.5 非对称信息价差与成交方向分解：Glosten-Milgrom、Lee-Ready、MRR 与 Kyle（HW04, HW05）

- **单边信息版 Glosten-Milgrom**（仅低状态 $V=\underline{V}$ 存在知情交易，占比 $\mu$，先验 $\Pr(\bar{V})=\delta$）：
  $$\Pr(\bar{V}|\text{Buy}) = \frac{\delta}{1-\mu(1-\delta)}, \qquad \Pr(\bar{V}|\text{Sell}) = \frac{\delta}{1+\mu(1-\delta)}$$
  $$s = A - B = \frac{2\mu\delta(1-\delta)(\bar{V}-\underline{V})}{1-\mu^2(1-\delta^2)}$$
  （*核验备注*：精确分母应为 $1-\mu^2(1-\delta)^2$，HW04 Cell 7 笔误写作 $1-\mu^2(1-\delta^2)$，使用时须修正。）
- **Lee-Ready 成交方向检验**（HW04 Q2，`tqDataBAC_20170919.rData`）：以 `highfrequency::getTradeDirection` 为基准，纯价格 Tick Rule 与其相关系数 $\text{corr} = 0.6995745$，对应准确率 $\text{rate} = (\text{corr}+1)/2 = 84.9787\%$。
- **交易符号 AR(1) 翻转概率**（HW04 Q4）：$\mathbb{E}[\epsilon_t|\epsilon_{t-1}] = (1-2\pi)\epsilon_{t-1} = \rho\epsilon_{t-1}$。BAC 实证得 $\rho = 0.4752158$，单步符号翻转概率 $\pi = (1-\rho)/2 = 0.2623921$。
- **MRR（Madhavan-Richardson-Roomans）回归**：
  $$\Delta p_t = (\phi + \lambda)\epsilon_t - (\phi + \rho\lambda)\epsilon_{t-1} + e_t + \Delta\xi_t$$
  令 OLS 系数为 $\beta_1, \beta_2$，则 $\lambda = (\beta_1+\beta_2)/(1-\rho)$、$\phi = \beta_1 - \lambda$。
  > *核验备注*：HW04 Cell 52 代码写为 `epsilon_t <- tradeSigns[1:(len-1)]`, `epsilon_t_1 <- tradeSigns[2:len]`，相对 `delta_p <- diff(prices)` 将当期与滞后一期互换，导致其报出负的交易成本 $\phi=-0.002632$、$\lambda=0.000355$；复现时必须修正为 `epsilon_t <- tradeSigns[2:len]`、`epsilon_t_1 <- tradeSigns[1:(len-1)]`。
- **Kyle (1985) 含噪信号与跟单交易推广**（HW05 Q1–Q3）：
  - 信号 $x = \tilde{S} + \epsilon$（$\tilde{S}\sim N(\mu,\sigma^2), \epsilon\sim N(0,\sigma_\epsilon^2)$），定义衰减系数 $\phi = \frac{\sigma^2}{\sigma^2+\sigma_\epsilon^2}$：
    $$y_i = \frac{\phi}{2\lambda}(x-\mu), \qquad \lambda = \frac{\sigma}{2\sigma_u}\sqrt{\phi}$$
  - 若跟单经纪商提交 $\gamma y_i$（$\gamma>0$）且知情交易者可察觉：均衡冲击系数 $\lambda = \frac{\sigma}{2\sigma_u}$ **不变**，但知情交易者容量 $y_i$ 与期望 PnL $\frac{(\tilde{S}-\mu)^2}{4\lambda(1+\gamma)}$ 均缩水为原来的 $\frac{1}{1+\gamma}$。

### 2.6 高频已实现波动率、异步协方差与 HAR-RV（HW06, `RvEstimators.R`）

- **`RvEstimators.R` 核心估计量**（基于对数价格 $p$ 与滞后交叉和 $\gamma_k(p,h,q)=\text{RVGAMMA}(p,h,q,k)$）：
  - `RVplain(p,q)`：等间隔抽样 realized variance；`ZHOU(p,q)`：Zhou 子抽样偏差修正；
  - `TSRV(p,q)`（Zhang-Mykland-Aït-Sahalia 双尺度）：$\frac{\frac{1}{q}\sum_{i=1}^q \gamma_0(p,i,q) - \frac{\bar{M}}{M}\gamma_0(p,1,1)}{1 - \bar{M}/M}$；
  - `MSRV(p,q)`（Zhang 多尺度）：权重 $a_i = \frac{12(i/q^2)(i/q-1/2)-6i/q^3}{1-q^{-2}}$；
  - `KRVTH`（修正 Tukey-Hanning 核 $\sin^2(\frac{\pi}{2}(1-x)^2)$）、`KRVC`（三次核 $1-3x^2+2x^3$）、`KRVP`（Parzen 核），均以 $x=(s-1)/q$ 加权 $\gamma_s$；
  - `AMZ(y)`：Aït-Sahalia-Mykland-Zhang (2005) MA(1) 极大似然降噪估计；`fourier`/`fourier2`：Malliavin-Mancino 傅里叶估计。
  - HW06 Q1 在 BAC 成交价与中间价上的 Signature Plot 推荐 `KRVTH`（*核验备注*：HW06 Cell 17/18 代码中 `freq` 仍留为 `20`，但文字结论称推荐 `q=50`）。
- **Epps 效应与 Hayashi-Yoshida 协方差**（HW06 Q2–Q3，`tq.rData` 2012-05-04 BAC vs C）：2 秒采样相关系数仅 `0.04299153`，而 2012 全年日频对数收益相关系数达 `0.7996258`。HY 估计量 $HY_t = \sum_{i,j}\Delta p_i^{(1)}\Delta p_j^{(2)}\nu_{ij}$（$\nu_{ij}=\mathbf{1}\{\text{时间区间重叠}\}$）无需同步重采样即可消除 Epps 偏差，在同步时刻退化为标准已实现协方差。
- **Corsi HAR-RV 2008 实证对比**（HW06 Q4 Cell 45 & 47 stdout，`RV_t = β_0 + β_1 RV_1 + β_2 RV_5 + β_3 RV_22`）：

| 数据集（2008） | $\beta_0$ | $\beta_1$（1日） | $\beta_2$（5日） | $\beta_3$（22日） | $R^2$ / Adj $R^2$ | 自由度 |
|---|---:|---:|---:|---:|---:|---:|
| DJI_RV | $4.432\times 10^{-5}$ ($p=0.232$) | $0.1586$ ($p=0.051$) | **$0.6213^{***}$** ($p=8.36\times 10^{-6}$) | $0.0872$ ($p=0.475$) | 0.4679 / 0.4608 | 227 |
| spx.krv | $7.164\times 10^{-5}$ ($p=0.231$) | $0.1523$ ($p=0.065$) | **$0.5512^{***}$** ($p=1.30\times 10^{-4}$) | $0.1501$ ($p=0.258$) | 0.4096 / 0.4015 | 220 |

### 2.7 订单流长记忆与 AR(p) 符号预测（HW07 Q1–Q3）

- **Hurst 指数关系**：若 $X_T = \sum_{i=1}^T \epsilon_i$ 的自协方差 $\gamma(\tau) \sim \tau^{-\alpha}$（$0<\alpha<1$），则 $\Var[X_{t+\tau}-X_t]\sim \tau^{2H}$，其中 $H = 1 - \alpha/2$。
- **BAC 2017-09-19 实证对比**（HW07 Q2–Q3 stdout）：
  - `ACF` 从 lag 1 (`0.475`) 缓慢幂律衰减至 lag 43 (`0.104`)，远慢于 AR(1) 指数衰减 $\phi_1^k$。
  - `ar(order.max=1)`：$\phi_1 = 0.4752$，$\hat{\sigma}^2_{\text{pred}} = 0.7644$。
  - `auto.arima(..., ic="aic")` 选中 **AR(17)**（$\phi_1=0.3120, \phi_2=0.1025, \phi_3=0.0869, \dots, \phi_{17}=0.0133$, intercept $-0.1128$），预测残差方差降至 $\hat{\sigma}^2_{\text{pred}} = 0.6969$（方差下降 $0.0675$）。
  - 分箱校准回归 `meanActual ~ meanForecast`（步长 0.10，区间 $[-1.05,1.05]$）：截距 $-0.026459$ ($p=0.00738$)，斜率 **$0.999839$** ($t=56.981, R^2=0.9954$)。下一笔为主动买单概率为 $p = (\hat{\epsilon}+1)/2$。

### 2.8 市场冲击核、价格操纵与最优执行（HW08–HW10 & `Lightning Presentation`）

- **瞬态冲击与价格操纵**（HW08 Q2）：$S_t = S_0 + \int_0^t f(\dot{x}_s)G(t-s)ds + \int_0^t \sigma dZ_s$。若 $f$ 非线性且 $G(0)<\infty$（如 $f(v)=\sqrt{v}, G(\tau)=1/(1+\tau)$），取 $T=1, v_1=1/4, v_2=1, \theta=4/5$ 时，往返成本 $C[\Pi] = C_{11}+C_{22}-C_{12} = 0.0323+0.0188-0.0547 = -0.0036 < 0$，存在价格操纵套利。
- **Obizhaeva-Wang (OW) 指数衰减模型**（HW08 Q3）：$G(\tau)=\eta e^{-\rho\tau}$ 下，匀速 VWAP（$\dot{x}_t=v=X/T$）的期望价格路径与平均执行成本为：
  $$\mathbb{E}[S_t] = \begin{cases} S_0 + \frac{\eta v}{\rho}(1-e^{-\rho t}), & t\le T\\ S_0 + \frac{\eta v}{\rho}(e^{-\rho(t-T)}-e^{-\rho t}), & t>T \end{cases}, \qquad \bar{S}_T = S_0 + \frac{\eta X}{\rho T}\left[1 + \frac{e^{-\rho T}-1}{\rho T}\right]$$
- **Almgren-Chriss（时间平均 VaR 风险惩罚）与 Kratz-Schöneborn 暗池执行**（HW09 Q1–Q3）：
  - 目标 $\inf \mathbb{E}[\int_0^T (S_t-\eta v_t)dx_t + \lambda\sigma\int_0^T x_t dt]$，HJB 方程 $\mathcal{C}_t = \frac{\mathcal{C}_x^2}{4\eta} - \lambda\sigma x$。定义 $\kappa=\lambda\sigma/\eta$、特征时间 $T^\star=\sqrt{4X/\kappa}$，解得：
    $$v^\star(t) = \frac{x}{T-t} + \frac{\kappa}{4}(T-t), \qquad x_t\big|_{T=T^\star} = X\left(1-\frac{t}{T}\right)^2$$
    （*核验备注*：HW09 题干误将 $v^\star$ 第二项印为负号，推导与特征时间解均验证应为正号。）
  - BAC 实盘 390 分钟回测（$N=100{,}000$ 股）：ABM 与 GBM 最优轨迹最大偏差 130 股（约 0.13%）；时间等分与成交量等分最大偏差仅 11 股。
  - 引入泊松到达暗池（强度 $\theta$）后（$A=\frac{\lambda\sigma}{2\eta}$）：
    $$x^\star(t) = \left(X - \frac{AT}{\theta}\right)\frac{1-e^{-\theta(T-t)}}{1-e^{-\theta T}} + \frac{A}{\theta}(T-t)$$
    $\theta\to 0$ 时退化为无暗池解 $(X - \frac{AT}{2}t)(1-\frac{t}{T})$。
- **Fredholm 核方程与平方根冲击 3 切片最优执行**（HW10 Q1–Q2）：
  - 对 $\int_0^T G(|t-s|)dx_s = \text{const}$ 离散化（$G(\tau)=(1+\tau)^{-2}, N=512$），对角元 $G_{ii}=2\Delta t - 2\ln(1+\Delta t)$，非对角元 $G_{ij}=\ln\frac{(1+|i-j|\Delta t)^2}{(1+|i-j-1|\Delta t)(1+|i-j+1|\Delta t)}$，呈现经典 U 型执行速率。
  - 平方根瞬时冲击 $h(v)=\frac{3}{4}\sigma\sqrt{v/V}$、幂律衰减 $G(\tau)=1/\sqrt{\tau}$ 下，3 等分时段（$t_1=T/3, t_2=2T/3$）数值优化（`L-BFGS-B`）结果：**$x_1^* = 0.6471X, x_2^* = 0, x_3^* = 0.3529X$**，标准化成本 **$0.883282$**（相比匀速 VWAP 基准 $1.0$ 节约 **11.67%**；*核验备注*：笔记本 Markdown 误写为 11.64%）。
- **双频/多频潜伏订单簿（LLOB）补充**（`Lightning Presentation`）：引入快/慢两类做市流动性（$\nu_f T\gg 1, \nu_s T\to 0$），在特征时间 $t^\star = \frac{1}{2\nu_f}\frac{J_f^2}{J_s m_0}$ 处实现冲击轨迹从线性到平方根的平滑过渡：$x_t = \frac{\lambda_f}{\mathcal{L}_s\nu_f}\left(\sqrt{1+t/t^\star}-1\right)$。

---

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频（`Ashare_LFT`）
- **可直接落地**：HAR-RV（`RV1/RV5/RV22` 叠加日内 5 分钟已实现波动率或核估计 `KRVTH`）用于波动率择时与风险预算；`Hayashi-Yoshida` 消除板块间异步成交噪声；`AMZ`/`TSRV` 提升个股日内波动率估计精度。
- **需适配**：A 股无做空及 T+1 制度限制日内做市；但可将 **MRR 逆向选择系数 $\lambda$**、**交易符号 AR(p) 自相关强度**及**微价格日内累计偏离**降频聚合为日度 alpha 因子（如知情交易成本溢价、主动资金持续性因子）。

### 3.2 商品期货 / 股指期货 / 国债期货（`Futures`）

| 细分模块 | 数据层级判定 | 落地与替代口径 |
|---|---|---|
| `HAR-RV` / `KRVTH` / `TSRV` / `HY` 协方差 | **可直接用于分钟/日频 CTA** | 期货 1m/5m Bar 与日线即可计算 HAR-RV 与稳健协方差，用作波动率目标仓位（Vol Targeting）及跨品种相关性风控 |
| `OW` / `Almgren-Chriss` / 平方根 3 切片执行 | **可直接用于分钟/日频 CTA** | 期货大单拆单调仓无需逐笔队列，直接用历史分钟成交量与波动率拟合 $\eta, \rho, \sigma$，优化换月/建仓滑点 |
| 盘口失衡 $I$ 与微价格 $\mathbb{E}[S]$ / `Stoll` 无差异量 | **可用 500ms 五档快照近似替代 L3** | 国内期货 500ms 五档快照直接提供 `bidP1/askP1/bidV1/askV1` 与盘口价差，可实时计算 $I$、微价格偏离与多空挂单强度 |
| `Lee-Ready` / `MRR` $(\phi,\lambda)$ / `AR(17)` 符号预测 | **可用 500ms 五档快照近似替代 L3** | 利用相邻 500ms 快照 `Volume` 差分与成交价相对上期中间价位置近似重构主动买卖符号，拟合 MRR 与 AR(p)（精度低于逐笔但具显著日内预测力） |
| `SFGK` 撤单率 $\delta$ / `Cont-Kukanov` 排队位置 $Q$ / 精确 `Parlour` | **依赖逐笔委托无法直接复现** | 中金所/四大商品交易所不推送逐笔委托与撤单 ID，无法观测真实队列位置 $Q$ 与撤单率 $\delta$；须退化为快照量差代理或基于成交消耗的排队估算 |

### 3.3 高频做市 / 执行（`hft_maker`）
- **核心状态变量**：最优价差 $s$、盘口失衡 $I$、实时波动率 $\sigma$（可用在线更新的 `KRVTH`）、当前库存 $q$、剩余时间 $T-t$、短期符号预测 $\hat{\epsilon}_{t+1}$（AR(p) 输出）以及当前挂单队列前方排队量 $Q$。
- **延迟 / 撤单 / 库存控制映射**：
  - 使用 **Avellaneda-Stoikov + 微价格中心** 替代对称中间价报价：将 $S$ 替换为 $M + \frac{s}{2}\frac{4}{\pi}\arctan I$，并在逆向选择风险高（$\hat{\epsilon}$ 持续同向或 MRR $\lambda$ 飙升）时单边撤单或放宽报价偏移；
  - 对大跳动价位品种（国债期货 T/TF、部分主力商品），价差常锁死 1 tick，优先采用 **Stoll 固定价差挂单量公式** $n_{B/A} = \frac{s}{\alpha\sigma^2}(1\pm\frac{4}{\pi}\arctan I)\mp 2q$ 动态管理双边报单手数与去库存节奏；
  - 对冲/平仓执行端参考 **平方根 3 切片结论**（前端集中、中段等待流动性回补、尾段收尾）或 **OW 瞬态冲击** 控制撤单与追单比例。

### 3.4 可直接落地的候选因子 / 信号表达式清单
1. `microprice_dev = (0.5 * (askP1 - bidP1) * (4/pi) * arctan((bidV1 - askV1) / (bidV1 + askV1))) / mid`
2. `stoll_imbalance_skew = (4/pi) * arctan((bidV1 - askV1) / (bidV1 + askV1))`
3. `trade_sign_ar1_rho = corr(eps_t, eps_{t-1})`（及滚动 `pi_rev = (1 - rho) / 2`）
4. `mrr_kyle_lambda = (beta_1 + beta_2) / (1 - rho)`（注意对齐 `eps_t` 与 `delta_p_t`）
5. `har_rv_forecast = beta_0 + beta_1 * rv_1d + beta_2 * rv_5d + beta_3 * rv_22d`
6. `krvth_rv = gamma_0 + 2 * sum_{s=1..q} sin^2(pi/2 * (1 - (s-1)/q)^2) * gamma_s`
7. `exec_3slice_weights = [0.6471, 0.0000, 0.3529]`（平方根冲击、幂律衰减 $G(\tau)=\tau^{-1/2}$ 等分三段基准权重）
