---
schema_version: '2.0'
doc_id: pdf_ebscn_mf31_patent_alpha_2020
title: 多因子系列报告之三十一：专利数据中有哪些Alpha？
source_type: broker_pdf
institution: 光大证券
institution_type: sellside_broker
source_channel: Quant-Report
series: 光大多因子系列报告
authors:
- 周萧潇
- 刘均伟
report_date: '2020-04-10'
year: '2020'
publish_date: '2020-04-10'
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
  etf_lof: not_applicable
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- index_enhancement
- quant_fundamental
economic_l1:
- network_graph_alt
- fundamental_quality_growth
economic_l2:
- similarity_pattern
- profitability_quality
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- alt_text_nlp_graph
- fundamental_pit
- price_daily_ohlcv
reproducibility: needs_alt_or_external_data
methodology:
- closed_form_formula
- cross_sectional_sorting
- convex_portfolio_opt
kb_status: tier1_verified
external_report_ids:
- '4210114'
source_url: https://github.com/hanzixuan/Quant-Report
digest_rel_path: digests/2020/光大证券/2020-04-10_ebscn_mf31_patent_alpha.md
abstract: 光大证券多因子系列之三十一基于通联数据（DataYes）专利库，在专利覆盖率 >40% 的 16 个制造/TMT 一级行业（2011–2020.03，行业+市值中性）系统测试 5 类专利 × 3 个窗口 × 6 项衍生指标共 90 个专利因子。核心发现：（1）含金量最高的“发明授权（fmsq）”过去 1 年窗口显著碾压发明公布/实用新型/外观设计：Factor_fmsq_1Y_num（1 年发明授权数）取得 IC 3.39%、IR 0.29、多头年化超额 9.84%（IR 1.13）且月单边换手极低仅 6.87%（化工 IR 0.39、机械 0.35、电子 0.32、汽车 0.31 最优）；合作研发指标 Factor_fmsq_1Y_relatedCompanies（1 年发明授权合作机构数）表现更优，IC 3.50%、IR 0.29、多头超额 12.7%（IR 1.08）、月换手仅 6.74%；（2）研发投入产出比 RD_1Y / fmsq_1Y_num 整体偏弱（IC -1.23%/IR -0.20）且 2017 年后衰减，仅在医药（-0.50）与机械（-0.46）有效；（3）仅靠单一专利因子在 62% 覆盖度下构建的中证 500 增强（2011–2019.12，双边 3‰）即可获年化超额 4.20%、TE 5.08%、IR 0.83。
---

# 多因子系列报告之三十一：专利数据中有哪些 Alpha？

## 1. 数据结构与 90 因子矩阵设计
- **数据源与 PIT 口径**：通联数据（DataYes）国家知识产权局专利披露数据，严格按**公开/授权公告日**对齐（无前视）；将子公司专利映射汇总至上市公司母体。
- **行业适用边界**：剔除专利极稀疏的金融、地产、消费服务等行业，聚焦专利覆盖率 **> 40%** 的 **16 个制造与 TMT 行业**（全 A 覆盖度约 62% 左右的中证 500 成分范围）。
- **90 因子构造矩阵**：
  - **5 类专利类型**：发明公布（`fmgb`）、**发明授权（`fmsq`）**、实用新型（`syxx`）、外观设计（`wgsj`）、全部汇总；
  - **3 个回溯窗口**：1Y、3Y、5Y；
  - **6 项数量与生态指标**：授权/公开总数（`num`）、IPC 分类跨度、合作研发机构数（`relatedCompanies`）、独立研发占比、研发费用效率比（`RD_1Y / fmsq_1Y_num`）等。

## 2. 核心实证结果（2011 至 2020-03，行业+市值中性）

| 因子名称 | IC 均值 | ICIR | 多头年化超额 | 多头 IR | 月均单边换手 | 备注与优势行业 |
|---|---|---|---|---|---|---|
| **`Factor_fmsq_1Y_num`**（1 年发明授权数） | **3.39%** | **0.29** | **+9.84%** | **1.13** | **6.87%** | **化工(0.39)、机械(0.35)、电子(0.32)、汽车(0.31)** |
| **`Factor_fmsq_1Y_relatedCompanies`**（合作机构数） | **3.50%** | **0.29** | **+12.7%** | **1.08** | **6.74%** | 捕获产学研/产业链生态协同壁垒 |
| `RD_1Y / fmsq_1Y_num`（单位专利研发成本） | -1.23% | -0.20 | 未报告 | 未报告 | 未报告 | 整体偏弱且 2017 年后衰减；仅**医药(-0.50)/机械(-0.46)**有效 |

- **单因子中证 500 增强实证（2011 至 2019-12，双边 3‰）**：
  - 股票池覆盖度约 **62%**，优化约束：个股偏离 $\le 1.5\%$、行业权重 `[0.8, 1.2]` 倍基准、风格暴露 `[0.95, 1.05]` 倍基准；
  - 仅凭单一专利因子即取得**年化超额 `4.20%`、跟踪误差 `5.08%`、信息比率 `0.83`**，且换手成本极低。

## 3. 审计发现与工程要点
1. **PDF 表 14 排版错漏**：中证 500 增强优化约束表（表 14）中将 `i_upper` / `i_lower` 行标签互相写反，且重复打印了两行 `x_upper`。
2. **市值中性化的必要性与残余大市值偏好**：发明专利绝对数量与企业体量高度正相关，虽已做对数市值中性化，但大型央国企/龙头高校联名合作体在 `relatedCompanies` 上仍具结构倾斜，实盘应检验对研发费用/营业收入做规模归一化（如 `log(1 + fmsq_1Y) - beta*log(MV)`）后的增量稳定性。
3. **2020+ 政策噪声警惕**：地方补贴驱动的“冲量专利”（尤以实用新型与外观为主）噪声较大，这也是为何**必须严格限定“发明授权（`fmsq`）”**（需经实质审查、周期 1.5–3 年）而非发明申请或实用新型的根本原因。

## 4. 跨资产迁移评估
- **A 股低换手基本面/指增（`native`）**：月换手 `<7%` 且与传统量价/估值因子低相关，是长周期指增与专精特新/科创板选股池的优质另类数据源；若接入国知局公开数据或通联/企查查接口，还可与光大第 33 篇《科技关联因子》复用同一套底层专利库。
- **期货 / HFT**：不适用（季度/年度级实体研发数据）。
