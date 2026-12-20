---
schema_version: '2.0'
doc_id: pdf_htsc_fi_plus_2021
title: 固收+：跨越牛熊的一站式投资工具
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券研究所
series: 华泰金工深度研究
authors:
- 林晓明
- 黄晓彬
- 刘依苇
report_date: '2021-03-12'
year: '2021'
publish_date: '2021-03-12'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- fund_public_private
- multi_asset
applicable_assets:
- fund_public_private
- credit_bond
- rates_bond
- convertible_bond
- equity
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: not_applicable
  futures_index: not_applicable
  futures_treasury: adapt_needed
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: asset_allocation_fof
strategy_tracks:
- fixed_income_plus
- fof_fund_selection
economic_l1:
- ml_composite_meta
- volatility_higher_moments
- macro_cross_asset
economic_l2:
- multi_factor_combiner
- realized_vol_idiosyncratic
- liquidity_rates_fx
input_freq: daily
holding_horizon: long_term
data_tiers:
- etf_iopv_pcf_fund_nav
- cbond_terms_quotes
- rates_macro_indicators
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- '4456910'
source_url: local://raw_sources/github/track_b/huatai-finengi-report/【华泰金工】固收+：跨越牛熊的一站式投资工具v3.3.pdf
digest_rel_path: digests/2021/华泰证券/2021-03-12_htsc_fixed_income_plus_allocation.md
abstract: 华泰金工全景剖析截至2020年底国内公募固收+市场（总规模14125.84亿元、865只，占广义固收基金36.18%，偏债混合年内增210.04%）：拆解久期/曲线/利差打底与股票/可转债/打新增强机制，并解剖招商“瑞”系列（以招商瑞庆002574.OF为例）的大类仓位调整、债券久期拉长及逆向选股Alpha。在基金优选上提出两套规则：(1) 1001只固收+初筛收益≥3.02%后，按35%夏普+30%收益+30%最大回撤+5% Hurst持续性指数的排名Z分数综合打分；(2) 2018年前成立672只基金按2014-2020年度全正(341只)、年化及均收>8%(84只)、最大回撤≤8%精选出68只穿越牛熊产品。
---

# 固收+：跨越牛熊的一站式投资工具

## 1. 元数据与来源说明

- **报告标题**：固收+：跨越牛熊的一站式投资工具（Page 1 核验；文件名含 `v3.3`，封面标注“华泰证券 2021 春季线上策略会”）
- **作者**：林晓明（SAC: S0570516010001 / SFC: BPY421）、黄晓彬（SAC: S0570516070001）、刘依苇（SAC: S0570119090123）
- **机构**：华泰证券（华泰研究）
- **发布日期**：**2021-03-12**（Page 1 核验“2021 年 3 月 12 日”，共 32 页）
- **本地 PDF**：`raw_sources/github/track_b/huatai-finengi-report/【华泰金工】固收+：跨越牛熊的一站式投资工具v3.3.pdf`
- **库内重叠映射**：`external_report_ids: ["4456910"]`（对应 `kb.sqlite` 中 `rpt_4456910` / `doc_aliases.alias_id = 4456910`）。
- **校验方式**：`pdftotext -layout` 全文提取 + `read_file` 图像核验 Page 1 与 Page 26（Hurst 指数公式）。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 市场图景、增强工具与持仓统计（截至 2020-12-31，p.5-14, p.19-24）

- **狭义“固收+”界定**：偏债混合型基金、混合一级债基、混合二级债基，以及高债仓位的低波灵活配置型基金（如招商瑞庆 `002574.OF`）；总规模 **14,125.84 亿元**（865 只，占固收及固收+总规模 39,047.49 亿元的 `36.18%`），其中偏债混合 5,689.85 亿元（同比 `+210.04%`）、二级债基近 6,500 亿元。
- **2020 年各类固收+基金指数风险收益特征（p.19-23）**：

| 分类 | 2020 年均收益（图表 16 / p.19） | 指数年化波动率（图表 46） | 指数最大回撤（图表 52） | 全部产品均值夏普（p.22） | 全部产品均值 Calmar（p.23） | 股票仓位均值（2020Q4） | 转债仓位均值（2020Q4） | 打新参与率（2020Q4） |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 偏债混合型 | 14.23% / 13.64% | 6.06% | 3.56% | 2.47 | 6.07 | 22.35%（97%参与） | 6.17%（80%参与） | 88%（净值比均 2.72%） |
| 混合二级债基 | 9.81% / 5.01%（指数） | 7.23% | 4.97% | 1.54 | 4.97 | 14.51%（89%参与） | 26.07%（89%参与） | — |
| 混合一级债基 | 5.15% / 9.27%（指数） | 4.08% | 3.21% | 1.50 | 3.21 | 2.54%（33%参与） | 21.96%（87%参与） | 2012 年取消资格 |

  > 注：原报告 p.19 图表 41 与正文对一、二级债基 2020 年收益率的引用存在口径错位（图表 16 记一级 5.15%、二级 9.81%，图表 41 指数柱状图则标二级 5.01%、一级 9.27%，p.19 下段又记平均 5%、10.53%、13.64%），此处按原文并列标注。
- **整体持仓结构（2020Q4，图表 65）**：企业发行债券（公司债/中票/短融）`36%`、金融债 `14%`、股票 `14%`、可转债 `14%`、国债 `7%`、买入返售 `5%`、银行存款 `4%`、基金 `4%`、同业存单 `1%`、ABS `1%`。
- **代表产品解剖：招商“瑞”系列（p.14-18）**：债券占比 80%-90%（企业债+中票 72.79%-82.37%，转债仅 ≤0.11%），股票占比 7.46%-17.15%。以招商瑞庆 A（`002574.OF`）为例：2017-2020 每年正收益（`6.64% / 5.30% / 16.52% / 12.39%`）；2018 年股熊及时减仓并超同类 93% 偏债混合；拉长中票替代短融捕捉利率下行；2020 年打新获配 5,013 万元（占净值 `>3.6%`）；行业偏向机械/银行/基础化工/医药/食饮，大盘价值为压舱石，个股呈左侧逆向波段（博实股份案例）。

### 2.2 固收+基金量化优选模型（p.26-28）

#### （一）短期综合评分模型（2020 年截面）

1. **初始样本池**（1,001 只）：2020-09-30 前成立的偏债混合、一级债基、二级债基，以及满足 **`2020 年化波动率 < 10%` 且 `过去 3 年股票仓位最高 ≤ 35%`** 的偏债灵活配置基金。
2. **收益底线初筛**：剔除 2020 年化收益 `< 3.02%`（中债-综合财富总值指数全年涨幅）的产品，剩余 **898 只**。
3. **Hurst 持续性指数计算（R/S 分析，p.26）**：
   取 2020-01-01 至 2020-12-31 基金相对比较基准的超额收益率序列，分为 $A$ 个长度为 $n$ 的子集，子集均值 $e_a$：
   $$X_{k,a} = \sum_{i=1}^{k} (r_{i,a} - e_a), \quad k = 1, \dots, n$$
   $$S_a = \sqrt{\frac{1}{n}\sum_{i=1}^{n}(r_{i,a} - e_a)^2}, \qquad \left(\frac{R}{S}\right)_n = \frac{1}{A}\sum_{a=1}^{A}\frac{R_a}{S_a}, \qquad H = \log_n\!\left[\frac{(R/S)_n}{c}\right]$$
   - **原 PDF 公式勘误（Page 26 图像核验）**：原文写为 $R_a = \max(X_{1,a}, \dots, X_{n,a})$，**漏写了 $-\min(X_{1,a}, \dots, X_{n,a})$**；标准 R/S 极差定义应为 $R_a = \max(X_{1,a},\dots,X_{n,a}) - \min(X_{1,a},\dots,X_{n,a})$，且原文未给定常数 $c$ 与子集长度 $n$ 的具体取值。
   - **统计含义**：$H \approx 0.5$ 为随机游走；$H > 0.5$ 表示收益正向持续性更强。实证发现年化收益越高，$H$ 越向 `0.5` 收敛（图表 70）。
4. **四维加权综合得分（排名 Z 分数标准化，p.27）**：
   $$\text{Score}_i = 0.35 \cdot Z(\operatorname{rank}(\text{Sharpe}_i)) + 0.30 \cdot Z(\operatorname{rank}(\text{AnnRet}_i)) + 0.30 \cdot Z(\operatorname{rank}(\text{MDD}_i)) + 0.05 \cdot Z(\operatorname{rank}(\text{Hurst}_i))$$
   选出前 10 名（如鹏华安惠 A、民生加银聚利 6 月持有 A、华宝新价值、万家民丰回报、招商瑞信稳健配置 A 等，图表 71）。

#### （二）长期穿越牛熊筛选规则（p.27-28）

1. **初始样本池**：2018-01-01 前成立的固收+产品共 **672 只**；
2. **年度全正**：2014-2020 每个会计年度收益均为正 $\to$ 剩余 **341 只**（跨越 2015-2016/2018 股熊与 2017/2020 债熊）；
3. **高收益门槛**：成立至今年化收益率 `> 8%` **且** 历年平均收益率 `> 8%` $\to$ 剩余 **84 只**；
4. **回撤门槛**：历史最大回撤 `≤ 8%` $\to$ 最终优选出 **68 只**（含易方达增强回报 A、招商瑞庆 A、华泰柏瑞鼎利 A、银河君润 A 等，图表 74）。

### 2.3 验证状态与重要限制

- **样本外回测指标**：原报告为**产品画像与筛选专题**，**未报告**上述打分组合在 2020 年后的样本外滚动净值、IC、换手率或交易成本。
- **典型代表指标**（p.29）：招商瑞信稳健配置 A（`009423.OF`）2020 年实现年化 `12.57%`（注：图表 30 记 `12.44%`）、波动 `4.4%`、MDD `1.03%`、夏普 `3.37`、Calmar `14.47`。
- **生存者偏差与后验过拟合风险**：长期筛选基于 `2014-2020` 全正收益与低回撤事后筛选，存在显著生存者偏差；且 2020 年打新红利（部分产品打新净值比 `>3%`）在全面注册制与破发常态化后难以简单外推。
- **Hurst 指数计算窗口**：单年日频（~243 点）做 R/S 估计方差较大，需谨慎降低权重（原文仅给 `5%`）并做多尺度稳健检验。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：
  - 适用于 **FOF 选基 / 绝对收益资金管理**（`adapt_needed`）：用 `偏债混合/一二级债基/低波灵活配置` 筛选公式可直接部署季度/半年度基金池更新；建议修正 Hurst 的 `max-min` 公式、补充规模/流动性过滤、剥离“打新一次性红利”并改用**滚动样本外**检验打分权重。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **国债期货**：仅可借鉴“久期管理+曲线策略（子弹/哑铃/骑乘）”的定性框架，以及用纯债基金久期变动估算市场隐含久期拥挤度（`adapt_needed`）。
  - **商品/股指期货**：不直接适用（`not_applicable`），但 **R/S Hurst 指数**本身可迁移为CTA品种趋势持续性过滤器（`H > 0.55` 趋势跟踪 vs `H < 0.45` 均值回归）。
- **高频做市/执行 (`hft_maker`)**：
  - 固收+基金选品逻辑不适用；仅 Hurst 指数理念可用于中短期收益率持续性/反持续性 regime 判别。
- **可直接落地的候选因子/信号表达式清单**：
  1. `fi_plus_hurst_rs`: `slope(log(E[R_a / S_a]), log(n))`（修正版 $R_a = \max(X) - \min(X)$，建议滚动 250-500 日窗口）。
  2. `fi_plus_score_4f`: `0.35*z(rank(sharpe)) + 0.30*z(rank(ann_ret)) + 0.30*z(rank(mdd_neg)) + 0.05*z(rank(hurst))`（其中 MDD 需确保**越小得分越高**）。
  3. `fi_plus_all_weather_filter`: `every_year_pos & ann_ret > 0.08 & mean_yearly_ret > 0.08 & abs(mdd) <= 0.08`（用于存续期 ≥3 年固收+基金池初筛，实盘需叠加样本外跟踪）。
