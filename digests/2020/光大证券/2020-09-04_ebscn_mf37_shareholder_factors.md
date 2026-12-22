---
schema_version: '2.0'
doc_id: pdf_ebscn_mf37_shareholder_2020
title: 多因子系列报告之三十七：股东大类因子，拆解股东数据中的多元信息
source_type: broker_pdf
institution: 光大证券
institution_type: sellside_broker
source_channel: Quant-Report
series: 光大多因子系列报告
authors:
- 胡骥聪
- 刘均伟
report_date: '2020-09-04'
year: '2020'
publish_date: '2020-09-04'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- convertible_bond
migration_matrix:
  cn_equity: native
  futures_commodity: not_applicable
  futures_index: not_applicable
  futures_treasury: not_applicable
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- index_enhancement
- quant_fundamental
economic_l1:
- order_flow_positioning
economic_l2:
- fund_institution_holdings
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- holdings_flow_inst
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- '4331044'
source_url: https://github.com/hanzixuan/Quant-Report
digest_rel_path: digests/2020/光大证券/2020-09-04_ebscn_mf37_shareholder_factors.md
abstract: 光大证券多因子系列之三十七（2010.04–2020.06）系统拆解股东户数、前十大股东与机构股东三类季频筹码数据，提炼出 4 项彼此低相关且独立于主流风格的细分因子：（1）-HN_z（股东户数 8 季时序标准分取负：IC 3.57%/IR 0.54，四因子中性化后仍存 2.40%/0.42，多空 10.5%/夏普 1.82）；（2）LHRD（前十大股东持股比例离散度/标准差：IC 1.50%/IR 0.36，多空 7.8%/夏普 1.78，月双边换手仅 23.5%）；（3）IHN（持仓机构个数：原始 IC 4.04%/IR 0.74，显著区别于经估值换手中性化后翻负至 -0.69% 的机构持股比例 IHR！取对数 log(IHN) 后 IC 3.57%/IR 0.66 且单调性大幅改善）；（4）-IHN_diff（持仓机构个数变化取负：IC 2.56%/IR 0.45，对数符号变换 -sign(d)*log(|d|) 后 IC 2.20%/IR 0.40 且与 -HN_z 正交）。四因子变换后等权合成的“股东大类因子”表现强劲：全 A 月均 IC 5.03%、ICIR 0.84（IC>0 胜率 79.5%）、多空年化 19.0%（夏普 2.93/最大回撤 8.7%）、多头超额 7.4%（IR 2.17/最大回撤 5.0%、2010–2020 年度胜率 100%）；中证 500 IC 4.72%/IR 0.66、多头超额 7.8%（IR 1.49）；沪深 300 IC 3.26%/IR 0.51、多头超额 4.3%（IR 1.13）。
---

# 多因子系列报告之三十七：股东大类因子，拆解股东数据中的多元信息

## 1. 筹码结构核心洞见（颠覆常规认知）
- **宏观结构变迁**：全 A 十大股东总持股占比上升但内部占比离散度下降（大股东股权趋于均衡）；机构持仓个数的截面离散度逐年放大（直接印证 2017–2020 机构抱团加深）。
- **关键反常识发现（`IHN` vs `IHR`）**：传统认为“机构持股比例（`IHR`）”是核心正向筹码因子，但报告证实 `IHR` 经估值、换手率等主流因子中性化后 **IC 直接翻负至 `-0.69%`**（完全被估值/市值/换手解释且隐含高位接盘拥挤）；真正具备强大增量信息的是**持仓机构家数（`IHN`）**（反映广度覆盖与卖方/买方持续关注底盘）及其**变动取负（`-IHN_diff`）**（机构家数剧增后往往预示抱团过热与筹码派发拐点！）。

## 2. 四个低相关子因子与非线性单调化变换

| 细分因子 | 原始定义 | 合成前单调化变换 | 单因子全 A IC / ICIR | 多空年化 / 夏普 / 特征 |
|---|---|---|---|---|
| **`-HN_z`** | $-\text{Zscore}_{8q}(\text{股东户数})$ | 保持原值（单调性好） | **3.57% / 0.54**（4 因子中性后 `2.40%/0.42`） | `10.5%` / `1.82`（筹码集中） |
| **`LHRD`** | 前十大股东持股占比标准差 | 保持原值 | **1.50% / 0.36** | `7.8%` / `1.78`，月双边换手仅 **`23.5%`**，偏中小盘 |
| **`IHN`** | 机构持仓家数 | $\log(\text{IHN})$（改善高值端区分度） | 原始 `4.04%/0.74` -> 变换后 **`3.57% / 0.66`** | 原始多空 `11.8%/1.87`，强空头排雷驱动 |
| **`-IHN_diff`** | $-\Delta \text{IHN}$ | $-\text{sign}(\Delta\text{IHN})\cdot \log(|\Delta\text{IHN}|)$ | 原始 `2.56%/0.45` -> 变换后 **`2.20% / 0.40`** | 原始多空 `6.1%/0.98`，月双边换手 `75.1%`，与 `-HN_z` 正交 |

*(注：经对数变换后，对 4 项标准化子因子采用最简**等权相加**即构成“股东大类因子”，完全避免了复杂权重过拟合。)*

## 3. 股东大类因子综合实证（2010-04-01 至 2020-06-30）

| 样本池 | 分组数 | IC / ICIR | IC>0 胜率 | 多空年化 / 夏普 / MDD | 多头超额 / IR / 相对 MDD | 月胜率 / 备注 |
|---|---|---|---|---|---|---|
| **全 A** | 10 组 | **5.03% / 0.84** | **79.5%** | **19.0% / 2.93 / 8.7%** | **+7.4% / 2.17 / 5.0%** | **2010–2020 年胜率 100%**；月双边换手 62.1%；2016 后每年超额 `>6.5%`、IR `>2.0` |
| **中证 500** | 10 组 | **4.72% / 0.66** | **76.2%** | **18.6% / 2.07 / 12.4%** | **+7.8% / 1.49 / 7.3%** | 多头月胜率 64.8%，中盘增量极突出 |
| **沪深 300** | 5 组 | **3.26% / 0.51** | **67.2%** | **8.2% / 1.29 / 6.3%** | **+4.3% / 1.13 / 5.0%** | 多头月胜率 63.9%，大盘稳健有效 |

## 4. 审计发现与工程落地细节
1. **对数符号变换零值处理**：实盘代码实现 `sign(d) * log(|d|)` 时，当 $|\Delta \text{IHN}| \in \{0, 1\}$ 时 $\log(0)$ 未定义且 $\log(1)=0$，工程必须写作 **`sign(d) * log1p(|d|)`**（且 `log(1 + IHN)` 处理 0 机构覆盖标的）。
2. **季报/互动易 PIT 纪律**：股东户数虽可通过深交所互动易/交易所定期披露获取更高频更新，但机构持仓家数 `IHN` 完整口径仅在**中报（8 月底）与年报（4 月底）**全披露，Q1/Q3 仅含公募基金前十大重仓股；实盘拼接季度序列时必须做**同口径差分**（如仅用公募重仓口径或仅同比/同半年期对比），切忌将年报全机构家数与一季报仅基金家数直接相减造成 `IHN_diff` 巨幅伪信号！
3. **空头驱动属性**：`IHN` 与 `-IHN_diff` 的超额高度偏向空头区分度（无人问津或机构骤增拥挤的尾部标的显著跑输），在纯多头指增中可通过优化器负向权重有效避雷。
4. **跨资产迁移**：权益专属筹码结构数据（`native`）；不直接适用商品期货，但“**持仓席位家数广度（参与席位数量）** vs **席位持仓集中度**”的分离思路可启发期货龙虎榜（前 20 席位集中度/离散度）因子设计。
