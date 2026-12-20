---
schema_version: '2.0'
doc_id: pdf_ebscn_mf17_ebqc_quality
title: 以质取胜：EBQC 综合质量因子详解——多因子系列报告之十七
source_type: broker_pdf
institution: 光大证券
institution_type: sellside_broker
source_channel: Quant-Report
series: 多因子系列报告之十七
authors:
- 周萧潇
- 刘均伟
report_date: '2018-11-03'
year: '2018'
publish_date: '2018-11-03'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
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
- fundamental_quality_growth
- valuation_carry_term
- ml_composite_meta
economic_l2:
- profitability_quality
- growth_acceleration
- investment_leverage_solvency
- equity_valuation_ep_bp
- multi_factor_combiner
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- fundamental_pit
- corporate_events_pit
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- '3538471'
source_url: https://github.com/QuantNi/Quant-Report
digest_rel_path: digests/2018/光大证券/2018-11-03_pdf_ebscn_mf17_ebqc_quality_ebqc_composite.md
abstract: 本报告参考 Asness (2017) Gordon 成长模型质量分解框架，构建涵盖盈利能力（CFOA/ROE/ROIC）、成长能力（OP_SD/NP_Q_YOY）、营运效率（ATD/OCFA）、盈余质量（-APR）、安全性（CCR）与公司治理（10 指标加权 Comp_Opt）六大维度的等权综合质量因子 EBQC（Everbright Quality Composite）。2010.01–2018.10 样本内，等权 EBQC 避免 IC_IR 加权过度暴露成长风格及参数过拟合：全市场 IC 4.40%、IC_IR 0.89、胜率 83%、多空 11.10%、夏普 1.78、Top50 组合年化超额 26%（IR 2.56）；中证 500 IC 5.67%、IC_IR 0.80、多空 15.80%、夏普 2.18（Top50 IR 2.40）；沪深 300 IC 3.84%、IC_IR 0.57、多空 14.70%（Top50 IR 2.16）。质量与估值（BP_LR）历史 IC 相关 -0.23（2017H2 起转正），等权结合后高质低估 EBQC_BP 的 IC 升至 6.15%、月均因子收益由 0.39% 升至 0.55%。此外证实 A 股规模效应在低质量组（Ln_MC 多空 33.30%, 夏普 2.40）远强于高质量组（23.10%, 夏普 1.49）。
---

# 以质取胜：EBQC 综合质量因子详解——多因子系列报告之十七

## 1. 元数据与来源说明

- **报告标题**：以质取胜：EBQC 综合质量因子详解——多因子系列报告之十七
- **作者**：周萧潇（S0930518010005）、刘均伟（S0930517040001）
- **发布机构**：光大证券研究所（金融工程团队）
- **发布日期**：2018-11-03
- **外部报告编号**：`3538471`
- **原始来源**：[Quant-Report GitHub](https://github.com/QuantNi/Quant-Report) / 本地归档 `20181103-光大证券-多因子系列报告之十七：以质取胜，EBQC综合质量因子详解.pdf`（共 25 页）
- **相关前序报告**：系列四《公司治理因子详解》、系列十二《成长因子重构与优化：稳健加速为王》、系列十六《捕捉产能利用率中的讯号》
- **参考文献**：Asness et al. (2017), *Quality Minus Junk*
- **核验方式**：全文 `pdftotext -layout` 提取，并对第 5–6 页 Gordon 成长模型嵌入公式图片经 `read_file` 页面图像逐项核验无误。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 理论基础：Gordon 成长模型分解（第 5–6 页）

从 Gordon 成长模型出发，两边同除净资产 $B$（Book Value）：

$$\text{Price} = \frac{\text{dividend}}{\text{required return} - \text{growth}} \implies \frac{P}{B} = \frac{\frac{\text{profit}}{B} \cdot \frac{\text{dividend}}{\text{profit}}}{\text{required return} - \text{growth}} = \frac{\text{profitability} \cdot \text{payout\_ratio}}{\text{required return} - \text{growth}}$$

据此将公司质量拆分为 **6 个大类支柱**，并剔除 A 股易受散户情绪干扰的市场交易类 Beta/波动率指标（仅保留财务基本面与公司治理维度）。

### 2.2 六大类质量支柱筛选标准与子因子构成

单因子测试期：`2009-01-01 ~ 2018-10-31`；筛选门槛为 **IC > 2%、IC_IR > 0.3、tstat > 3**（若某大类无达标因子，则选取 IC_IR 较高的代表性因子）：

| 大类支柱 | 最终入选子因子（大类内等权） | 子因子精确计算公式 / 权重口径 | 代表单因子 IC / IR (2009–2018) |
| --- | --- | --- | --- |
| 1. 盈利能力 | `CFOA`、`ROE`、`ROIC` | 经营现金流净额/总资产；净利润/净资产；净利润/投入资本 | CFOA: 1.93% / 0.45；ROE: 1.88% / 0.22；ROIC: 1.76% / 0.22 |
| 2. 成长能力 | `OP_SD`、`NP_Q_YOY` | 营业利润稳健加速度（详见系列十二）；单季度净利润同比增速（对分母回归取残差） | OP_SD: 2.55% / **0.73** (L/S夏普 2.95)；NP_Q_YOY: **3.55%** / 0.63 |
| 3. 营运效率 | `ATD`、`OCFA` | 当期总资产周转率 − 上期总资产周转率（AT=营收/总资产）；营业总成本对固定资产滚动回归最近一期残差 | ATD: 2.15% / 0.55；OCFA: 1.73% / 0.52 |
| 4. 盈余质量 | `-APR`（反向） | $\text{APR} = (\text{营业利润} - \text{经营性现金流量净额}) / \text{营业利润}$ | APR: -1.03% / -0.35（反转后正向使用） |
| 5. 安全性 | `CCR` | 经营净现金流 / 流动负债 | CCR: 1.50% / 0.38（注：CCRD 1.03% / 0.42） |
| 6. 公司治理 | `Comp_Opt`（10 指标加权） | 见下表（表 11） | Comp_Opt: 2.79% / 0.49（胜率 70%） |

*注：报告第 9 页正文误将 `OP_SD` 写为“营业收入稳健加速度”，表 3 明确其为**营业利润**稳健加速度（`OR_SD` 才是营业收入稳健加速度，IC 1.54%, IR 0.44）。另表 9 中 `CCRD` 漏印“上期”、`DTED` 将“当期”误印为“档期”。*

**公司治理 `Comp_Opt` 明细及权重（表 11）**：
- 第一大股东持股比例（`First_Percent`, $+1$）、第二至十大股东持股比例（`Two_Ten_Percent`, $-1$）、流通股占比（`Mc_percent`, $+2$）、股东户数（`Shareholder_Number`, $-1$）；
- 独立董事占比（`Ind_director_num`, $+1$）、董事会委员数量（`Director_num`, $+1$）；
- 前十管理层薪酬（`Mana_income`, $+2$）、管理层持股数量（`Mana_share_num`, $+2$）；
- 受证监会/交易所处罚（`Deal_Method`, $-5$）、是否实施股权激励（`Stock_Incentive`, $+5$）。

### 2.3 六大类支柱表现与相关性（表 13–14，2009.01–2018.10）

| 大类支柱 | IC 均值 | IC 标准差 | IR | 正向胜率 | 多空收益 | 换手 | 单调得分 | 多空夏普 | 因子收益 (t) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 盈利能力 | 1.67% | 6.20% | 0.27 | 56% | 5.10% | 13% | 1.80 | 0.81 | 0.15% (3.11) |
| 成长能力 | **3.39%** | 4.61% | **0.74** | **76%** | **11.60%** | 18% | 2.02 | **2.88** | **0.28% (7.46)** |
| 营运效率 | 2.21% | 3.80% | 0.58 | 73% | 8.00% | 22% | 2.90 | 2.31 | 0.18% (5.62) |
| 盈余质量 | 1.02% | 2.92% | 0.35 | 59% | 3.11% | 12% | 0.95 | 0.52 | 0.07% (2.68) |
| 安全性 | 1.51% | 4.01% | 0.38 | 68% | 4.98% | 13% | 2.17 | 0.69 | 0.13% (3.85) |
| 公司治理 | 2.79% | 5.66% | 0.49 | 70% | 2.30% | 9% | 0.31 | 0.14 | 0.23% (4.92) |

六大类 IC 相关性矩阵（表 14）整体较低：仅**营运效率与成长能力相关性达 0.60**；其余多数在 `0.03 ~ 0.48`，公司治理与安全性相关性仅 **0.04**、与营运效率仅 **0.07**。

### 2.4 综合质量因子加权方案与样本空间表现（表 15–20，2010.01–2018.10）

| 方案 / 样本空间 | IC 均值 | IC 标准差 | IR | 正向胜率 | 多空年化 | 换手 | 单调得分 | 多空夏普 | 因子收益 (t) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `EW_EBQC`（全市场·等权定义） | 4.40% | 4.97% | **0.89** | **83%** | 11.10% | 16% | 2.73 | **1.78** | 0.39% (8.27) |
| `ICW_EBQC`（滚动12月IC加权） | 4.29% | 4.99% | 0.86 | 81% | 12.30% | 18% | 2.34 | 1.59 | 0.37% (7.50) |
| `IRW_EBQC`（滚动12月IR加权） | **4.64%** | 5.00% | **0.93** | 81% | **12.80%** | 16% | 2.59 | 1.50 | **0.41% (8.41)** |
| `EBQC` · **中证 500** | **5.67%** | 7.09% | 0.80 | 77% | **15.80%** | 16% | 2.13 | **2.18** | **0.48% (7.33)** |
| `EBQC` · **沪深 300** | 3.84% | 6.76% | 0.57 | 71% | 14.70% | 17% | **3.89** | 1.62 | 0.34% (6.37) |

选择**等权 `EW_EBQC`** 命名为 `EBQC`，因其避免 IR 加权过度向成长风格倾斜、省去滚动窗参数且多空夏普最高（1.78 vs 1.59/1.50）。

- **Top50 多头组合表现（表 18–20，基准为各指数等权，2010.01–2018.10）**：
  - 全市场：年化收益 **25%**、年化超额 **26%**、信息比 **2.56**、月度胜率 **84%**、相对最大回撤 -15%（2017 年超额 24%, 2018 年超额 33%）；
  - 中证 500：年化收益 **16%**、年化超额 **14%**、信息比 **2.40**、月度胜率 **73%**、相对最大回撤 -8%（2017 年 27%, 2018 年 26%）；
  - 沪深 300：年化收益 **10%**、年化超额 **12%**、信息比 **2.16**、月度胜率 **71%**、相对最大回撤 -13%（2017 年 30%, 2018 年 20%）。

### 2.5 质量结合估值（`EBQC_BP`）与质量×规模效应（表 21–22）

- **EBQC 与 `BP_LR`**：历史 IC 相关系数为 **-0.23**（高质量往往伴随高估值），但 2017H2 起首次长期转正。等权合成 `EBQC_BP`（表 21，原文表头误印 `EQBC_BP`）后：**IC 由 4.40% 跃升至 6.15%**，因子月均收益由 **0.39% 升至 0.55%**，多空由 11.10% 升至 12%（因 BP 波动偏大，IC_IR 微降至 0.85，夏普 1.53）。
- **质量与规模效应（表 22）**：每期按 EBQC 切分高质量组（HQ）与低质量组（LQ）检验对数市值 `Ln_MC`：低质量组小市值效应显著更强（IC **-7.96%**, IR **-0.48**, 多空 **33.30%**, 夏普 **2.40**），而高质量组相对温和（IC **-5.58%**, IR **-0.30**, 多空 **23.10%**, 夏普 **1.49**），侧面支持 A 股小市值溢价包含大量“低质壳/投机溢价”成分。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频 (`Ashare_LFT`)
- **适用性**：`native`。EBQC 作为经典的六维基本面质量因子，低换手（16%/月）、高单调性、多空均衡且在沪深 300 / 中证 500 均具极高信息比，是**指增组合底仓质量锚**与“价值陷阱排雷器”的优选。
- **落地注意**：报告未在正文详述 `OP_SD` 与 `OCFA` 的精确窗长与稳健性公式（引用自系列十二与系列十六），复现时务必核对 PIT（Point-in-Time）财报发布日防未来函数，并注意 A 股 2019 年后“核心资产抱团”与 2021 年后微盘行情下 `EBQC` 与市值/估值暴露的周期切换。

### 3.2 商品期货 / 股指期货 / 国债期货 (`Futures`)
- **可直接用于分钟/日频 CTA**：不适用（`not_applicable`，个股财报与公司治理维度无商品/利率/股指期货合约映射）。
- **可用 500ms 五档快照近似替代 L3**：不适用。
- **依赖逐笔委托无法直接复现**：不适用。
- *跨资产延伸（仅概念）*：股票质量因子在指数层面可转化为**成分股质量利差/中证 500 vs 沪深 300 质量风格强弱监控指标**，辅助 IC/IM/IF/IH 跨品种相对强弱配置；可转债（`convertible_bond`）正股端可直接映射 `EBQC` 用于正股质地排雷（`adapt_needed`）。

### 3.3 高频做市/执行 (`hft_maker`)
- **适用性**：不直接作为高频报价 Alpha。但 `EBQC` 低质组（LQ）股票往往对应更高特质波动与投机流动性（小市值溢价更强），在股票做市与算法执行风险分级中可作为**标的池毒性与事件风险慢变量分层标签**（高质组可容忍更紧点差与更高单票库存上限）。

### 3.4 可直接落地的候选因子/信号表达式清单
1. `EBQC_Composite`: `mean(z(Prof), z(Growth), z(Oper), z(Acc), z(Safety), z(Gov))`（方向：`+1`；六大支柱等权）
2. `EBQC_BP`: `0.5 * z(EBQC_Composite) + 0.5 * z(BP_LR)`（方向：`+1`；高质低估复合）
3. `CFOA_TTM`: `ocf_ttm / total_assets`（方向：`+1`；盈利能力子因子中 IC_IR 最高 0.45）
4. `OP_SD`: `op_robust_acceleration`（详见光大多因子系列十二；方向：`+1`；成长能力 IC_IR 0.73）
5. `CCR`: `ocf / current_liabilities`（方向：`+1`；安全性支柱基础因子）
6. `APR_Neg`: `-(operating_profit - ocf) / operating_profit`（方向：`+1`；盈余质量反向应计利润占比）
