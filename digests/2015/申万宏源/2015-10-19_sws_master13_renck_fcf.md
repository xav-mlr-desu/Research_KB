---
schema_version: '2.0'
doc_id: gh_qp_sws_master13_robert_reich_fcf_2015
title: 罗伯·瑞克超额现金流选股法则——申万大师系列价值投资篇之十三（含 QuantsPlaybook 复现代码审计）
source_type: broker_pdf
institution: 申万宏源
institution_type: sellside_broker
source_channel: QuantsPlaybook
series: 申万大师系列价值投资篇
authors:
- 陈杰
- 朱晓峰
report_date: '2015-10-19'
year: '2015'
publish_date: '2015-10-19'
content_genre: overseas_digest
curation_tier: tier1_chart_verified
is_overseas_translation: true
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
- quant_fundamental
- smart_beta_dividend
economic_l1:
- valuation_carry_term
- fundamental_quality_growth
economic_l2:
- equity_valuation_ep_bp
- dividend_yield
- investment_leverage_solvency
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- fundamental_pit
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2015/申万宏源/2015-10-19_sws_master13_renck_fcf.md
abstract: 申万宏源“大师系列”第 13 篇将华尔街价值投资家罗伯·瑞克（Robert L. Renck Jr.）的超额现金流选股五准则本土化迁移至 A 股：PB<3（原 1.5）、股息率>市场均值、PE<市场均值、总借款/总资本<33%、股价/自由现金流<市场均值的 80%（原 7.5）。在全 A 股（2003-01 至 2015-08，季频财报后调仓、单边千 1.3 费率）录得累计收益 1094.94%、年化 26.35%（相对上证综指年化超额 21.40%）、夏普 0.61、Beta 0.99、最大回撤 71.26%，但持股波动剧烈（平均 12 只、0–54 只）且超额高度集中于 2008–2010 与 2013–2015。QuantsPlaybook 2010–2020 复现显示原硬筛选几乎失效（年化仅 2.71% vs 基准 2.41%），改为 5 因子等权打分 Top-30 后年化升至 7.55%（Alpha +5.06%）。但逐行代码审计发现 5 项严重缺陷：股价直接除以公司总 FCFF 造成 10^9 量纲错配且负现金流/负 PE 反向霸榜、MultiIndex 直接 rolling(4) 跨股票求均值并覆盖错列、财务数据 keep='last' 引入重述前视等。
---

# 罗伯·瑞克超额现金流选股法则——申万大师系列价值投资篇之十三（含 QuantsPlaybook 复现代码审计）

## 1. 元数据与来源说明

- **报告标题**：罗伯·瑞克超额现金流选股法则——申万大师系列·价值投资篇之十三
- **作者与机构**：陈杰（A0230513080006）、朱晓峰，申万宏源证券研究所
- **发布日期**：`2015-10-19`
- **来源仓库**：`hugo2046/QuantsPlaybook`
- **本地路径**：
  - PDF：`raw_sources/github/track_b/QuantsPlaybook/A-量化基本面/申万大师系列十三/20151019-申万宏源-申万大师系列.价值投资篇之十三：罗伯.瑞克超额现金流选股法则.pdf`（15 页）
  - 代码：`py/系列十三：罗伯·瑞克超额现金流选股法则.ipynb`（47 cells）
- **核验口径**：通读全部 15 页 PDF，逐行审计 47 个 Notebook Cells 及聚宽回测输出表格。

---

## 2. 选股准则与本土化定义

源自《*Stock Picking: The 11 Best Tactics for Beating the Market*》（p.33–34），围绕**低估值、高分红、低杠杆**三大维度设定 5 条显式量化准则：

| 维度 | 通用原版准则（美股） | 申万 A 股本土化改造 |
| :--- | :--- | :--- |
| 估值（市净率） | $\text{PB} < 1.5$ | $\text{PB} < 3$ |
| 分红水平 | 股息收益率 $>$ 全市场均值 | 股息收益率 $>$ 全市场均值 |
| 估值（市盈率） | $\text{PE} <$ 全市场均值 | $\text{PE} <$ 全市场均值 |
| 财务结构 | $\text{总借款} / \text{总资本} < 33\%$ | $\text{总借款} / \text{总资本} < 33\%$ |
| 自由现金流估值 | $\text{股价} / \text{每股自由现金流} < 7.5$ | $\text{市现率（股价/自由现金流）} < 0.8 \times \text{全市场均值}$ |

---

## 3. 研报实证绩效 vs QuantsPlaybook 复现对比

### 3.1 申万宏源原研报绩效（全 A 股含退市，`2003-01-01 ~ 2015-08-31`，季频等权，交易费千分之 1.3）

- **调仓日规则**：$\min(\text{全部股票财报最晚发布日}, \text{报告期}+90\text{ 交易日})$（严格避免财报未来函数）。
- **核心结果**：总收益率 **`1,094.94%`**，年化收益率 **`26.35%`**，相对上证综指年化超额 **`21.40%`**；总体夏普 **`0.61`**，Beta **`0.99`**；最大回撤 **`71.26%`**（2008-01-07 ~ 2008-11-04，202 天）；日胜率 `53.00%`，盈亏比 `0.91`（盈利日 `+1.57%` vs 亏损日 `-1.72%`）；历史平均持股 `12` 只（区间 `0 ~ 54` 只，空仓与极端集中风险显著）。
- **PDF 内部勘误**：第 3.2.4 节标题误复写为“盈亏统计”（实为持股个数）；第四节总结误写“这六条准则”（实为 5 条）。

### 3.2 QuantsPlaybook 2010–2020 复现对比（全 A 剔除银行/ST/次新，季频报告日后 60 交易日调仓）

| 复现版本（`2010-01-01 ~ 2020-09-30`） | 累计收益 | 年化收益 | 基准年化 | 策略波动 | Alpha | Beta | 最大回撤 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1. 原版 5 条件硬筛选 | `32.31%` | `2.71%` | `2.41%` | `27.44%` | `+0.28%` | `0.986` | `-61.30%` |
| 2. 5 因子等权秩打分 Top-30（G5） | **`113.99%`** | **`7.55%`** | `2.41%` | `25.55%` | **`+5.06%`** | `0.954` | `-52.18%` |
| 3. 移动平均（拟 HP 滤波）Top-30* | `89.76%` | `6.32%` | `2.41%` | `24.08%` | `+3.82%` | `0.945` | `-48.33%` |

*\*注：版本 3 代码实际执行了错误的跨股票滚动均值且覆盖错了列（见下节审计）。*

---

## 4. QuantsPlaybook 逐行代码审计（5 项严重缺陷）

1. **现金流估值 10⁹ 量纲错配 + 负现金流/负 PE 反向霸榜（Cell 9 & Cell 24）**：
   - `c_fcff = close / fcff` 将**每股股价**（几元）直接除以**公司总企业自由现金流**（数百亿元，量级 $10^{-10}$），正确定义应为 `market_cap / fcff`（或 `fcff / market_cap` 自由现金流收益率）；
   - 更致命的是未剔除 `fcff <= 0` 与 `pe_ttm <= 0` 的亏损/烧钱公司，导致**负值越小在 `c_fcff < 0.8*mean` 与降序打分 `'descending'` 中反而排在最前列**！
2. **Cell 32 灾难性跨股票滚动 + 列覆写 Bug**：
   ```python
   df3.loc[:, ['lt_borr', 'st_borr','total_assets','fcff']] = df3[['lt_borr', 'st_borr','total_assets','fcff']].rolling(4).mean()
   df3 = df3.assign(c_fcff=lambda x: (x.lt_borr + x.st_borr) / x.total_assets)
   ```
   - 在 `(date, code)` MultiIndex 上未按 `code` 分组直接 `.rolling(4).mean()`，实际把**同一天相邻 4 只不同股票的资产负债表求平均**（Cell 41 实跑输出可见 `000002` 万科的总资产被 `000001` 平安银行拉成 `5.39e11`！）；
   - 紧接着 `assign(c_fcff = (lt_borr + st_borr) / total_assets)` 竟把杠杆率错写成 `c_fcff`，等于彻底丢弃了自由现金流因子！
3. **财务重述前视（Cell 5 `get_near_fundamental`）**：在截取 `watch_date` 之前直接调用 `df.drop_duplicates(subset=['ts_code'], keep='last')`，若某公司后续发布财报更正公告，会误保留未来更正后的终值；且以 `total_assets` 替代原准则的 `total_capital`（有息债务 + 股东权益）。
4. **打分缺失值填 0 严重惩罚 + 代码笔误（Cell 12 & 22）**：`score_indicators` 将 `NaN` 秩填 `0` 等价于强制打最低分；Cell 12 存在未定义变量 `df1 = df1.loc[...]` 笔误。
5. **硬筛选持股极不稳定**：硬阈值在牛熊切换期选出 `0 ~ 200+` 只标的，导致牛市空仓踏空、熊市满仓承压，工程落地必须改用**倒数形态（`EP`、`BP`、`FCF_Yield = FCFF/EV`、`DivYield`、`-(Debt/TotalCapital)`）连续排序打分**并做行业/市值中性化。

---

## 5. 跨资产迁移与工程化建议

- **A 股基本面多因子 (`cn_equity`: `native`)**：将 5 项硬规则全部转化为无奇异点连续正交因子——`EP_ttm`、`BP`、`FCFF_to_EV`（自由现金流收益率，天然免除分母为负/近零反转 Bug！）、`DV_ttm`、`-Debt_to_Capital`，剔除金融股后作为红利质量价值复合模块纳入中低频选股库。
- **可转债 (`convertible_bond`: `adapt_needed`)**：正股的高自由现金流收益率 + 低有息负债率可有效辅助筛选安全边际充足的偏债/平衡型正股转债，规避信用违约与下修陷阱。
