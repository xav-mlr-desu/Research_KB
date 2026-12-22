---
schema_version: '2.0'
doc_id: gh_qp_dfzq_fund_mgr_alpha_2019
title: 来自优秀基金经理的超额收益——《因子选股系列研究之六十二》
source_type: broker_pdf
institution: 东方证券
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: 因子选股系列研究之六十二
authors:
- 朱剑涛
- 刘静涵
report_date: '2019-11-27'
year: '2019'
publish_date: '2019-11-27'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
- fund_public_private
applicable_assets:
- equity
- fund_public_private
- etf_lof
migration_matrix:
  cn_equity: native
  futures_commodity: not_applicable
  futures_index: adapt_needed
  futures_treasury: not_applicable
  etf_lof: adapt_needed
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- index_enhancement
- fof_fund_selection
- cs_multifactor
economic_l1:
- order_flow_positioning
- ml_composite_meta
economic_l2:
- fund_institution_holdings
- multi_factor_combiner
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- holdings_flow_inst
- etf_iopv_pcf_fund_nav
- price_daily_ohlcv
reproducibility: needs_alt_or_external_data
methodology:
- cross_sectional_sorting
- convex_portfolio_opt
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- '4028303'
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2019/东方证券/2019-11-27_dfzq_excellent_fund_manager_alpha.md
abstract: 东方证券提出“先选基金、再选超配重仓股”的精细化公募持仓利用框架：在规模 10–100 亿的主动权益基金池中按近 1 年夏普比率选取 Top10% 优选基金（2008–2019 季调年化超额 4%、近 3 年 6%），再从其前十大重仓股中剔除银行非银后选取持仓占股票市值比例 Top10% 的超配股（延后 15 交易日规避前视）。超配组合相对沪深 300/中证 500/中证全指年均超额均超 10%（11%–13%）；回归归因显示其截距不显著（p=0.58/0.75），本质为随市场演化的动态风格权重组合；将其作为绝对权重下限约束（Σx_i≥10%）嵌入指数增强优化器，沪深 300 增强年化提升 1.43pct（10.40%→11.83%）、中证 500 提升 0.85pct（15.57%→16.42%）。代码审计发现规模分组跨期池化、夏普未年化、行业映射笛卡尔积覆盖及遗漏 2007 年前老基金等严重 Bug。
---

# 来自优秀基金经理的超额收益——《因子选股系列研究之六十二》

## 1. 元数据与来源说明

| 字段 | 内容 |
| :--- | :--- |
| 报告标题 | 来自优秀基金经理的超额收益——《因子选股系列研究之六十二》 |
| 作者 | 朱剑涛（S0860515060001）、刘静涵（联系人） |
| 机构 | 东方证券（金融工程团队） |
| 发布日期 | 2019-11-27（持仓/组合回测区间：2007-12-31 至 2019-09-30；指增回测：2009-12-31 至 2019-10-31） |
| 外部报告 ID | `4028303`（对应 `kb.sqlite` 中既有记录 `rpt_4028303`，此前无挂载因子卡） |
| 来源仓库 | `hugo2046/QuantsPlaybook`（`commit: 3906182`） |
| PDF 路径 | `track_b/QuantsPlaybook/B-因子构建类/来自优秀基金经理的超额收益/20191127-东方证券-《因子选股系列研究之六十二》：来自优秀基金经理的超额收益.pdf`（30 页） |
| 关联代码 | `py/来自优秀基金经理的超额收益.ipynb`（41 cells）；同目录另附参考 PDF：东方证券 `20190115`/`20200528` 及海通证券 `20200707` 基金重仓超配因子 |
| 核验状态 | `tier1_chart_verified`（完整提取 30 页 PDF 正文、图 9–33 表格数据，并逐行审计笔记本代码） |

## 2. 核心逻辑、精确公式与实现口径

### 2.1 三步构建流程

1. **基金规模初选（图 9–10）**：样本为开放式普通股票型与偏股混合型基金（初始份额，剔除分级基金）。按当期规模分十组回测下季度超额收益呈现**右偏倒 U 形**——第 1 组（最小）+0.14%，第 2–4 组 +0.25%/+0.67%/+0.43%，第 8–10 组 -0.31%/-0.30%/-0.81%。兼顾流动性与“双十规定”约束，保留 **$10\text{亿} < \text{AUM} < 100\text{亿}$** 的中等规模基金池（2019Q3 剩余 307 只）。
2. **夏普比率选基（图 12–15）**：先验证金牛奖公开榜单（2007–2018）公告后 1M/3M/6M/1Y/3Y/5Y 平均超额仅为 +0.1%/+0.2%/-0.4%/+0.1%/-0.1%/+0.3%，无显著择基效果。改用**过去 1 年夏普比率**季度排序取 Top10%（每期约 20–30 只，平均规模 20–30 亿），2008–2019 年化超额相对等权基金池达 **4%**，近三年（2017–2019）达 **6%**。
3. **优选基金超配股筛选与披露滞后（图 16–20）**：
   - 全量复制优选基金前十大重仓股（约 100 只，均权 6%）在 2008–2019 年相对全市场等权组合仅超额 2%（相对中证全指/沪深 300/中证 500 分别为 8%/9%/7%）。
   - 进一步按**单只基金持股市值占基金总股票投资市值比例**排序，选取前十大重仓股票池中权重排名前 **10%** 的股票作为“超配股”（剔除银行、非银），多只基金共持时取平均权重。近三年超配股数量约 **15 只**，平均权重约 **11%**，沪深 300 成分占比约 **70%**（历史均值六成以上，中证 500 约 15%）。
   - **PIT 滞后规则**：季报需在季末 15 个工作日内披露，故回测统一**滞后 15 个交易日**建仓（如 2019-06-30 季报窗口为 2019-07-19 至 2019-10-21）。

### 2.2 超配组合实证收益与风格归因（图 22、24、25、27）

| 组合口径（2008–2019） | 相对全市场等权 | 相对中证全指 | 相对沪深 300 | 相对中证 500 |
| :--- | :---: | :---: | :---: | :---: |
| 优选基金前十大重仓（按权重） | 2%（近3年 19%） | 9%（近3年 13%） | 9%（近3年 6%） | 7%（近3年 17%） |
| **超配股组合（按权重加权）** | **6%（近3年 29%）** | **13%（近3年 23%）** | **13%（近3年 16%）** | **11%（近3年 27%）** |
| **超配股组合（等权）** | **7%（近3年 29%）** | **13%（近3年 23%）** | **13%（近3年 16%）** | **12%（近3年 27%）** |

**多因子回归归因（图 24，月度超额收益对市值中性化 7 大类 Alpha 因子 + SMB + Mkt 回归）**：
- 按权重加权：`const = 0.003 (p=0.58)`、`mktreturn = -0.127 (p=0.03)`、`value = -0.422 (p=0.03)`；
- 等权：`const = 0.002 (p=0.75)`、`mktreturn = -0.122 (p=0.02)`、`value = -0.399 (p=0.03)`。
- 结论：**不能提供传统因子之外的显著增量 Alpha 截距**，而是充当随市场环境动态切换的因子权重配比器（2017–2019 转为大市值、高盈利、高估值、高 Beta、强动量，且医药 23.2% + 食品饮料 21.5% 占近半仓位）。

### 2.3 指数增强组合优化约束与实证（p.22–27，双边千三扣费）

季报超配股延后 1 个月生效（覆盖随后 3 次月度调仓），在标准 DFQ-2018 风险模型指增优化器中加入绝对权重下限约束：
$$\max_w\ \mathbf{f}^\top \mathbf{w} - \lambda \mathbf{w}^\top \Sigma \mathbf{w}$$
$$\text{s.t.}\quad i_{\min} < \mathbf{w}^\top \mathbf{I} < i_{\max},\quad \mathbf{w}^\top \mathbf{MV} = 0,\quad w_{\min} < w < w_{\max},\quad \sum_{i \in \mathcal{S}_{\text{OW}}} x_i \ge \text{targetwei}$$
其中 $\mathbf{w}$ 为主动权重，$\mathbf{x}$ 为绝对权重，$\text{targetwei} = 10\%$（中证 500 不可行时退回 3%）；银行与非银单独建模并控制行业完全中性。

| 指数增强组合（2009-12-31 至 2019-10-31，双边千三） | 年化对冲收益 | 信息比 | 跟踪误差 | 最大回撤 | 单边年换手 | 平均持股数 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 沪深 300 常规组合（行业中性） | 10.40% | 3.30 | 3.01% | -3.59% | 3.01 | 78.08 |
| **沪深 300 超配股调整组合** | **11.83% (+1.43pct)** | 2.92 | 3.86% | -4.81% | 3.03 | 56.36 |
| 中证 500 常规组合（行业中性） | 15.57% | 3.26 | 4.47% | -4.38% | 4.57 | 142.38 |
| **中证 500 超配股调整组合** | **16.42% (+0.85pct)** | 3.07 | 4.99% | -4.65% | 4.48 | 115.37 |

注：沪深 300 中银行+券商占 35%，故在非金融 65% 权重中实际实现约 2% 年化提升；中证 500 在 2019 年提升 3.1pct。

### 2.4 QuantsPlaybook 代码逐行审计（发现 8 项 Bug 与偏离）

笔记本回测（Cell 38，`基金重仓股等权组合`，2009–2020）：年化 `23.07%`（同期 HS300 `5.89%`）、年化波动 `28.53%`、最大回撤 `-52.82%`、信息比 `0.928`、报告夏普 `0.0549`（**未年化**）。**审计缺陷清单：**

1. **老基金遗漏/样本偏差（Cell 2 `GetFundInfo`）**：过滤 `start_date >= '2007-01-01'`，**丢弃所有 2007 年前成立的老牌基金**，导致 2008 年样本缺失（Cell 38 绩效表直接从 2009 年起算）。
2. **全样本池化分组与去均值前视偏差（Cell 12–13 `Get_Grop`）**：规模十等分测试未按 `date` 分组，而是把 **2008–2020 全面板混在一起** `pd.qcut(df['TOTAL_ASSET'], 10)` 并减去全局均值 `NEXT_RET.mean()`（Cell 19 夏普分组才正确 `groupby('date')`）。
3. **夏普计算窗口与分母 Bug（Cell 10 `GetSharpe` / `Cala_Sharpe`）**：`iloc[end-244:end]` 漏掉季末当日；`len(cum)` 含 `pct_change()` 首行 `NaN`；`np.log1p(nav.pct_change())` 触发除零警告；`q_ret` 用对数收益且 `shift(-1)` 在基金缺季时跨季错位。
4. **超配股公式偏离 PDF（Cell 28–29 `GetOverWeightStock`）**：PDF 为“单基金内占股票投资市值比 Top10% + 剔除银行非银”；代码改为 `df.groupby('symbol')['proportion'].mean()`（按**全池平均占净值比**取 90 分位）且**未剔除银行非银**；`CreatOverWeightTable` 将 `market_cap`（基金持股金额）误当股票流通市值展示。
5. **静态成分股覆盖与前视（Cell 33 `QueryIndexCons`）**：合并全历史 CSI300 与 CSI500 成分股进同一字典且 `cons_dict.update(zz_dict)`，**任何曾入选过中证 500 的股票都会覆盖掉沪深 300 标签**，并引入未来成分前视偏差。
6. **夏普未年化与调仓窗口重叠（Cell 36 `VieAlgorithmNav` / `strategy_performance`）**：`sharpe_ratio` 缺少 `* np.sqrt(252)`（输出 `0.0549` 日夏普）；持仓窗口固定 `[rptdate+15, rptdate+75]` 可能与实际季报期重叠或留空隙，且每季首日 `pct_change()` 被丢弃。
7. **行业归因笛卡尔积覆盖 Bug（Cell 39 `QueryIndustry`）**：
   `{x: v.get('sw_l1').get('industry_name', np.nan) for x in ind.keys() for v in ind.values() if 'sw_l1' in v.keys()}`
   双层循环把**最后一只股票的行业赋给了当季全部股票**！且 `View_Industry(hold_fund)` 忽略入参读取全局 `hold_df`。
8. **分页查询死分支 Bug（Cell 23 `QueryHoldStocks`）**：`len(codes) > 300` 分支内循环变量为 `code`，查询条件误用外层二维列表 `codes`；且**未实现研报第 3 章 DFQ-2018 指增优化器**。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：适合作为**机构抱团/聪明资金低频信号**接入 `Ashare_LFT` 组合层（非独立 Alpha，而作为风险约束或 Tilting 项 $\sum x_i \ge 10\%$）。务必修复基金样本范围（含 2007 前老基金 + 剔除封闭/指数/债混）、按季末真实公告日 PIT 对齐（注意 1/4/7/10 月季报集中披露窗口，滞后 15 个交易日或按实际 `pub_date`），并**警惕 2021 年后公募“抱团瓦解”时期的拥挤度回撤风险**（如 2022–2024 大盘成长风格回撤）——建议叠加公募拥挤度监控或限制单行业暴露。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA**：不适用（公募季报披露频率为季度）。
  - **可用 500ms 五档快照近似替代 L3**：不适用。
  - **依赖逐笔委托无法直接复现**：无；但**“先优选聪明资金池、再提取高信念重仓净变化”**的二阶段架构可迁移至 `futures_commodity` 会员席位持仓分析（按历史胜率/夏普筛选“聪明期货席位”，再提取其净持仓集中度 Top10% 品种）。`futures_index` / `etf_lof` 可借用优选基金超配池计算机构共识度辅助大小盘风格判断。
- **高频做市/执行 (`hft_maker`)**：不适用。
- **可直接落地的候选因子/信号表达式清单**：
  1. `opt_fund_pool = filter(1e9 < aum < 1e10) & rank_pct(sharpe_252d) >= 0.90`（季度更新）
  2. `opt_fund_overweight_score = mean_over_opt_funds(holding_mv / fund_equity_mv)`（剔除银行/非银，滞后 15 交易日）
  3. `opt_constr = sum(x[i] for i in top10pct(opt_fund_overweight_score)) >= 0.10`（指数增强优化约束）
