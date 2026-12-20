---
schema_version: '2.0'
doc_id: paper_nber_19325_carry
title: Carry
source_type: academic_paper
institution: Chicago_AQR_CBS
institution_type: academic
source_channel: NBER Working Paper 19325 / CTA-Quant-Papers
series: NBER Working Paper
authors:
- Ralph S.J. Koijen
- Tobias J. Moskowitz
- Lasse Heje Pedersen
- Evert B. Vrugt
report_date: '2013-08-01'
year: '2013'
publish_date: '2013-08-01'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- futures_commodity
- fx_crypto
- rates_bond
applicable_assets:
- futures_commodity
- futures_index
- futures_treasury
- fx_crypto
- rates_bond
- credit_bond
- options_equity
- equity
- etf_lof
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: native
  futures_index: direct
  futures_treasury: direct
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: direct
research_domain: alpha_factor
strategy_tracks:
- cta_term_structure_carry
- cs_multifactor
- treasury_rates_curve
- options_vrp_covered
economic_l1:
- valuation_carry_term
economic_l2:
- futures_roll_basis_carry
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- futures_oi_term_seats
- rates_macro_indicators
- options_iv_greeks
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
- time_series_signal
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- NBER:w19325
source_url: http://www.nber.org/papers/w19325
digest_rel_path: digests/2013/Chicago_AQR_CBS/2013-08-01_paper_nber_19325_carry_global_carry.md
abstract: 论文提出无模型、事前可观测的跨资产通用 Carry 定义（假设价格/市场条件不变下的预期收益率），将期望收益分解为 Carry 与期望价格升值之和。基于全球股指期货、全球国债（水平与斜率）、美国国债、信用债、24种商品期货、外汇远期和股指期权等 9 类资产实证发现：资产内截面 Carry 多空组合平均年化夏普达 0.74，跨资产波动率加权全球 Carry 因子（GCF）年化夏普达 1.10；商品 Carry 经 12 个月均值平滑（Carry1-12）可有效消除季节性噪声。
---

# Carry（跨资产统一 Carry 框架与商品期限结构套息收益）

## 1. 元数据与来源说明

- **标题**：Carry
- **作者**：Ralph S.J. Koijen（LBS）、Tobias J. Moskowitz（University of Chicago Booth & NBER & AQR）、Lasse Heje Pedersen（Copenhagen Business School, NYU & NBER & AQR）、Evert B. Vrugt（VU Amsterdam）
- **机构归属**：`Chicago_AQR_CBS`（`academic`）
- **版本与日期**：NBER Working Paper No. 19325，**August 2013**（注：本地归档文件名为 `24_Carry_Koijen_Moskowitz_Pedersen2018.pdf`，2018 年为其 *Journal of Financial Economics* 正式发表年份；本文所有公式与实证数字均严格核验自本地 2013 年 8 月 NBER WP 19325 原件，共 65 页）。
- **来源链接**：
  - 原文 NBER URL：<http://www.nber.org/papers/w19325>
  - 收录仓库：<https://github.com/jackywong1228/CTA-Quant-Papers>
- **核验方式**：全文 `pdftotext` 提取 + 关键表格（Table I, PDF p.52；Table II Panel A, PDF p.54）`page_image` 目视核对。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 通用 Carry 定义与收益分解

对于任意资产，Carry 被定义为**假设市场条件（价格/收益率曲线/波动率曲面）保持不变时，持有该资产的预期收益率**（事前可观测、不依赖资产定价模型）：

$$r_{t+1} = \underbrace{C_t + E_t\!\left(\frac{\Delta S_{t+1}}{F_t}\right)}_{E_t(r_{t+1})} + u_{t+1} \tag{6}$$

对于完全抵押（fully-collateralized，保证金/配置资本 $X_t = F_t$）的期货合约，超额收益为 $r_{t+1} = (F_{t+1}-F_t)/F_t$。在 $S_{t+1}=S_t$ 且到期收敛 $F_{t+1}=S_{t+1}$ 的假设下（Eq. 4–5）：

$$C_t = \frac{S_t - F_t}{F_t} \tag{5}$$

（外币计价期货的对冲美元超额收益推导见 Appendix A Eq. A.1–A.3，一阶近似下 $C_t = (S_t - F_t)/F_t$。）

### 2.2 各大类资产 Carry 精确公式

1. **商品期货（Commodity Carry，Section I.C, Eq. 9–10）**：无套利定价 $F_t = S_t(1 + r_t^f - \delta_t)$，其中 $\delta_t$ 为扣除仓储成本后的便利收益。因现货流动性差，采用近月合约 $F_t^1$（剩余期限 $T_1$ 月）与次近月合约 $F_t^2$（剩余期限 $T_2$ 月，$T_2>T_1$）的曲线斜率测算月度 Carry：
   $$C_t = \frac{F_t^1 - F_t^2}{F_t^2 (T_2 - T_1)} = (\delta_t - r_t^f)\frac{S_t}{F_t^2} \tag{10}$$
   实证中（Appendix B, p.40）：非 LME 商品利用前三近月合约（generic 1/2/3）线性插值至恒定 1 个月期限计算 Carry；LME 工业金属采用 cash 与 3M 合约线性插值。实际策略收益采用 GSCI 超额收益指数（每月第 5–9 个交易日展期），**不插值计算收益**。

2. **季节性平滑口径 `Carry1-12`（Section II.C & Appendix C, p.42）**：针对农产品、能源与股息派发季节性，使用过去 12 个月（$t-12$ 至 $t-1$）当前 Carry 的移动均值：
   $$\text{Carry1-12}_{i,t} = \frac{1}{12}\sum_{k=1}^{12} C_{i,t-k}$$

3. **股指期货 Carry（Global Equity Carry, Eq. 8）**：无套利定价 $F_t = S_t(1 + r_t^f) - E_t^Q(D_{t+1})$，用两张最近月合约插值得到合成 1 个月期货价：
   $$C_t = \frac{S_t - F_t}{F_t} = \left(\frac{E_t^Q(D_{t+1})}{S_t} - r_t^f\right)\frac{S_t}{F_t} \tag{8}$$
   （Appendix D 显示美国股权 Carry 与传统向后 12M 股息率相关系数仅 0.30，截面策略收益相关性仅 0.07。）

4. **全球国债水平与斜率 Carry（Global Bond Carry, Eq. 16–18）**：假设整条零息收益率曲线不变，构造 9Y11M 现货与 10Y 合成 1 个月期货：
   $$C_t = \frac{1/(1+y_t^{9Y11M})^{9+11/12}}{(1+r_t^f)/(1+y_t^{10Y})^{10}} - 1 \simeq \underbrace{y_t^{10Y}-r_t^f}_{\text{slope}} - \underbrace{D^{\text{mod}}(y_t^{10Y}-y_t^{9Y11M})}_{\text{roll down}} \tag{16–17}$$
   斜率策略为做多 10Y、做空 2Y：$C_t^{\text{slope},i} = C_t^{10Y,i} - C_t^{2Y,i}$；美债与信用债跨期限采用久期调整口径 $C_t^{\text{dur-adj},i} = C_t^i / D_t^i$（Eq. 19）。

5. **外汇远期 Carry（Currency Carry, Eq. 7）**：基于 1 个月远期汇率 $F_t = S_t(1+r_t^f)/(1+r_t^{f*})$：
   $$C_t = \frac{S_t - F_t}{F_t} = (r_t^{f*} - r_t^f)\frac{1}{1+r_t^f} \tag{7}$$

6. **股指期权 Carry（Equity Index Option Carry, Eq. 20–22）**：假设标的价 $S_t^i$ 与隐含波动率期限结构不变（$\sigma_{T-1}$ 滚降），到期日 30–60 天，分 ATM（$|\Delta|\in[0.4,0.6)$）与 OTM（$|\Delta|\in[0.2,0.4)$）：
   $$C_{it}^j(K,T,\sigma_T) = \frac{F_t^j(S_t^i, K, T-1, \sigma_{T-1})}{F_t^j(S_t^i, K, T, \sigma_T)} - 1 \simeq \frac{-\theta_t^j - \nu_t^j(\sigma_T - \sigma_{T-1})}{F_t^j} \tag{20, 22}$$

### 2.3 截面组合构建与动态/静态分解

- **截面秩加权多空组合（Eq. 23）**：月度再平衡，零成本且多头与空头权重绝对值之和均为 1：
  $$w_t^i = z_t\left(\text{rank}(C_t^i) - \frac{N_t+1}{2}\right)$$
- **全球 Carry 因子（GCF）**：对 9 类资产 Carry 组合按样本全期波动率倒数加权（等波动率贡献）。
- **静态/动态分解（Eq. 27）**：将平均收益拆为平均敞口贡献（Static）与围绕均值的时序择时贡献（Dynamic）：
  $$\hat{E}(r_{p,t+1}) = \sum_{n=1}^N \frac{T_n}{T}\hat{E}_n(w_{n,t})\hat{E}_n(r_{n,t+1}) + \sum_{n=1}^N \frac{T_n}{T}\hat{E}_n\!\left[\left(w_{n,t}-\hat{E}_n(w_{n,t})\right)\left(r_{n,t+1}-\hat{E}_n(r_{n,t+1})\right)\right]$$
- **面板预测回归（Eq. 28）**：$r_{t+1}^i = a_i + b_t + c C_t^i + \varepsilon_{t+1}^i$。$c=1$ 表示现货价格不可预测、投资者完整赚取 Carry；$c\in(0,1)$ 表示市场“收回”部分 Carry；$c>1$ 表示 Carry 还正向预测价格升值。

### 2.4 核心实证结果（严格对应原文表格）

**表 II Panel A（p.52）：各资产截面 Carry 多空组合年化表现（% / 对比等权被动 EW）**

| 资产类别 | 样本起点（至 2012-09/2011-12） | Carry 年化均值 | 年化波动率 | 偏度 | 峰度 | Carry 夏普 | EW 被动夏普 |
|---|---|---:|---:|---:|---:|---:|---:|
| Global Equities (13国) | 1988-03 起 | 9.14% | 10.42% | 0.22 | 4.74 | **0.88** | 0.32 |
| FI 10Y Global (10国) | 1983-11 起 | 3.85% | 7.45% | -0.43 | 6.66 | 0.52 | 0.74 |
| FI 10Y–2Y Slope (10国) | 1983-11 起 | 3.77% | 5.72% | -0.22 | 5.49 | 0.66 | 0.71 |
| US Treasuries (1Y–10Y) | 1971-08 起 | 0.46% | 0.67% | 0.47 | 10.46 | **0.68** | 0.57 |
| **Commodities (24种)** | **1980-02 起** | **11.22%** | **18.78%** | **-0.40** | **4.55** | **0.60** | **0.08** |
| Currencies (20种/含USD) | 1983-11 起 | 5.29% | 7.80% | -0.68 | 4.46 | **0.68** | 0.36 |
| US Credit (8组合) | 1973-01 起 | 0.24% | 0.52% | 1.32 | 18.19 | 0.47 | 0.34 |
| Options Calls | 1996-01 起 | 64% | 172% | -2.82 | 14.49 | 0.37 | -0.23 |
| Options Puts | 1996-01 起 | 179% | 99% | -1.75 | 10.12 | **1.80** | -1.01 |
| **GCF（全部9类等波加权）** | **1972–2012-09** | **6.75%** | **6.12%** | **-0.02** | **5.24** | **1.10** | **0.47** |

注：资产内平均夏普为 0.74（正文中同时出现 0.74 与 0.75 两处四舍五入表述），EW 平均夏普 0.21。

- **商品 `Carry1-12` 显著增强（Appendix C, p.43）**：年化均值升至 **12.69%**，波动率 19.40%，偏度 -0.82，峰度 5.70，夏普从 0.60 升至 **0.65**；回归控制 Value、Momentum、TSMOM 后月度 $\alpha=0.78\%$（$t=3.12$，IR=0.60，$R^2=0.29$）。
- **表 IV（p.54）因子暴露回归**：商品当期 Carry 对 Value 显著负暴露（$-0.21, t=-2.96$）、对截面 Momentum 显著正暴露（$0.29, t=3.81$）、对 TSMOM 不显著（$-0.04, t=-0.45$），$R^2=0.20$，残差月度 $\alpha=0.64\%$（$t=2.57$, IR=0.47）。GCF 全因子回归月度 $\alpha=0.44\%$（$t=5.51$, IR=1.24）。
- **表 V（p.55）动态占比**：Commodities（个品）静态 4.1% / 动态 7.1%（**64% 动态**）；三大板块组（农畜/金属/能源）动态占比达 **103%**。Equities 动态占比 101%，FI 10Y 86%，Currencies 58%。
- **表 VI（p.56）双向固定效应预测回归系数 $c$**：Equities 1.14（$t=4.15$）、FI 10Y 1.44（$t=3.08$）、FI Slope 2.51（$t=3.72$）、FX 1.09（$t=2.69$）、Treasuries 0.45（$t=2.65$）、Puts 0.54（$t=7.12$）；**Commodities 当期 Carry 系数仅 0.01（$t=0.13$）**，原文指出受季节性污染严重（需用 Carry1-12 平滑）。
- **表 VII（p.57）纯时序择时夏普**：相对零阈值（Panel A），Commodities SR=0.40（8.28%/20.78%）；相对 5 年滚动均值（Panel B），Commodities SR 飙升至 **0.75**（12.20%/16.24%），Equities SR 0.72。
- **表 VIII（p.58）宏观回撤风险**：GCF 三大回撤期（1972-08~1975-09、1980-03~1982-06、2008-08~2009-02）均重合全球衰退（衰退指示器均值 0.33 vs 扩张期 0.19），回撤期 Commodities Carry 年化 **-13.23%**（EW -7.24%）。

### 2.5 假设与未报告项

- **未计交易成本与冲击**：原文实证未扣除手续费、滑点与月度换仓冲击（论文在 Section II.D 指出其交易成本高于被动策略）。
- **样本与偏差**：不含 A 股与国内商品期货；未报告单品种换手率与最大回撤具体百分比数值（图 2 绘制回撤曲线）。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)

- **可用性（`adapt_needed`）**：无法直接套用商品期货斜率公式，但可迁移**前瞻性股息 Carry**思想：利用 IF/IH/IC/IM 股指期货对现货基差反推预期分红与贴水成本（需剥离融资/对冲成本），或在个股截面使用 `预期股息率 - 无风险利率` 构建 Carry 因子（注意原文 Appendix D 指出 A 股历史股息率与前瞻 Carry 低相关，需单独校验）。
- **注意**：中国股指期货长期受贴水/融券限制影响，基差中同时混杂对冲情绪溢价，不可简单等同海外股利贴水。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)

- **可直接用于分钟/日频 CTA**：**原生适用（`native`）**！国内上期所、大商所、郑商所、广期所主力与次主力合约具备高流动性日/分钟收盘价，可直接计算年化展期收益率 $C_t = (F_1/F_2 - 1)\cdot 365/(D_2-D_1)$ 以及消除农产品/黑色系季节性的 252 日滚动均值 `Carry1-12` 和相对 5 年均值（1260 日）偏离度时序择时信号。
- **股指期货 / 国债期货**：**直接迁移（`direct`）**！国债期货（TS/TF/T/TL）可结合中债零息曲线计算 `slope + roll down`（Eq. 17）；股指期货（IF/IH/IC/IM）可用近远月差扣除分红季节性计算隐含 Carry。
- **可用 500ms 五档快照近似替代 L3**：无需 L3，但展期/换月执行时若在 500ms 五档快照上使用双腿价差（近远月 `mid_1 - mid_2`）实时监控 Carry 跳变，可减少换月滑点。
- **依赖逐笔委托无法直接复现**：无（本框架完全不依赖 L3 逐笔数据）。

### 3.3 高频做市/执行 (`hft_maker`)

- **状态变量映射**：Carry 在高频层不作为日内 Alpha 预测器，而是作为**低频公允价值锚与库存偏好偏置（inventory skew bias）**：做市商在强 Backwardation（高正 Carry）品种上可轻微下移空头库存惩罚、容忍小幅多头隔夜敞口；在强 Contango（负 Carry）品种上则偏置空头敞口，避免持续承受展期损耗。
- **延迟/撤单/风控**：当全球流动性危机或宏观衰退（表 VIII GCF 回撤期）触发跨品种 Carry 同步崩塌时，需动态收紧多品种同向 Carry 敞口上限。

### 3.4 可直接落地的候选因子/信号表达式清单

1. **商品主力/次主力年化展期收益（展期 Carry）**：`ann_carry = (F1 - F2) / (F2 * (T2 - T1) / 12.0)`（按月度截面 `rank` 去中心化多空加权，Eq. 10 & Eq. 23）
2. **去季节性平滑 Carry（`Carry1-12`）**：`carry_1_12 = mean(ann_carry, 252)`（日频近似 12 个月均值，显著抑制农产品/能源季节性噪音）
3. **Carry 5 年均值偏离时序信号**：`carry_ts_z = sign(ann_carry - mean(ann_carry, 1260))`（表 VII Panel B 商品 SR=0.75）
4. **国债曲线斜率+骑乘 Carry**：`bond_carry = (y_10y - rf) - D_mod * (y_10y - y_9y11m)`（Eq. 17）
5. **股指期货隐含前瞻 Carry**：`eq_carry = (S - F_1m_synth) / F_1m_synth`（Eq. 8）
