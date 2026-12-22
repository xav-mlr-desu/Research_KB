---
schema_version: '2.0'
doc_id: pdf_ctsec_spark11_sue_reversal_2020
title: 在下跌中寻找惊喜：业绩超预期与反转因子的融合——“星火”多因子专题报告（十一）
source_type: broker_pdf
institution: 财通证券
institution_type: sellside_broker
source_channel: Quant-Report
series: “星火”多因子专题报告
authors:
- 陶勤英
- 张宇
report_date: '2020-03-04'
year: '2020'
publish_date: '2020-03-04'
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
  futures_index: adapt_needed
  futures_treasury: not_applicable
  etf_lof: adapt_needed
  convertible_bond: direct
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- index_enhancement
- earnings_pead_analyst
economic_l1:
- expectations_events
- reversal_mean_reversion
economic_l2:
- earnings_surprise_pead
- short_term_reversal
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- fundamental_pit
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- event_study
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- '4178972'
source_url: https://github.com/hanzixuan/Quant-Report
digest_rel_path: digests/2020/财通证券/2020-03-04_ctsec_spark11_sue_reversal.md
abstract: 财通证券“星火”系列第 11 篇将研究版图由价量情绪拓展至 PIT 基本面量化，系统检验 A 股盈余公告后漂移（PEAD）与公告前漂移，基于单季度归母净利润（定期报告 + 业绩快报 + 业绩预告上下限均值，剔除高误差的增长率推算值）构建标准化预期外盈利 SUE1/SUE2/SUE3，并与反转因子双变量融合（Wind 全 A，2009-12-31 至 2020-01-23）。核心实证：引入快报与预告使全市场 SUE 月均 RankIC 由 4.2%（IR 3.63）升至 4.6%（t=11.05，胜率 88.4%，多空年化 20.55%，IR 3.89），多头年化超额达 11.64% 且多头端无衰退（沪深 300 IR 1.84、中证 500 IR 2.07）；5×5 双重筛选将反应不足（SUE）与反应过度（反转）结合，多头端（超跌+超预期）年化超额 11.78%–13.32% 而空头端（大涨+不及预期）负超额猛扩至 -19.12%。审计指出正文第 12 页 D0/D9 多空文字写反、单边手续费笔误及表 5 重复标签。
---

# 在下跌中寻找惊喜：业绩超预期与反转因子的融合——“星火”多因子专题报告（十一）

## 1. 元数据与来源说明

- **报告标题**：在下跌中寻找惊喜：业绩超预期与反转因子的融合——“星火”多因子专题报告（十一）
- **作者与机构**：陶勤英（S0160517100002）、张宇（S0160519120001），财通证券研究所
- **发布日期**：`2020-03-04`
- **关联索引**：升级覆盖既有 `rpt_4178972`
- **本地路径**：`raw_sources/github/track_b/Quant-Report/11-在下跌中寻找惊喜：业绩超预期与反转因子的融合.pdf`（20 页）
- **核验口径**：完整精读全部 20 页公式、交易所披露制度对比与表 1–表 9。

---

## 2. 事件研究与 PIT 财务数据质量审计

1. **A 股 PEAD 事件检验（`2009-12-31 ~ 2019-06-30`，剔除公告当日 $T_0$，相对中证全指累计超额）**：
   - 业绩超预期最高组 `D9` 在公告前 `[-60, -1]` 已录得 **`+5.3%`** 显著超额（知情资金/一致预期提前埋伏），在公告后 `[1, 120]` 再录 **`+7.6%`** 持续漂移；最低组 `D0` 公告后为 **`-0.95%`**，10 组呈严格单调性。
2. **三类财报数据源误差与取舍（表 6，`2009-12-31 ~ 2019-06-30`，$\text{Error}=|\hat Q - Q|/Q$）**：

| 估算来源 | 样本数 `count` | 误差均值 `mean` | 中位数 `50%` | `75%` 分位 | 工程处理策略 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| 业绩快报直接披露 | `17,234` | **`0.053`** | **`0.009`** | `0.053` | **优先纳入（SUE2/SUE3）**，精度逼近正式财报 |
| 业绩预告净利润上下限均值 | `60,339` | `0.203` | `0.084` | `0.237` | **次级纳入（SUE3）**，显著提前捕获年报/季报信息 |
| 仅披露预告增长率上下限推算 | `11,191` | `0.277` | `0.141` | `0.344` | **明确剔除**，误差与尾部噪声过大 |

- **单季度化与 PIT 防前视**：利润表科目须由累计值折算单季度（Q2=中报-Q1，Q4=年报-Q3）；底层字段实证优选**归属母公司股东净利润**（计算 SUE）与**营业收入**（计算 SUR）。

---

## 3. 核心因子公式与回测结果

### 3.1 标准化预期外盈利（Jegadeesh & Livnat 2006 带漂移季节随机游走）

$$SUE_{i,t} = \frac{Q_{i,t} - E(Q_{i,t})}{\sigma_{i,t}}, \quad E(Q_{i,t}) = Q_{i,t-4} + \delta_{i,t}, \quad \delta_{i,t} = \frac{1}{8}\sum_{j=1}^{8}(Q_{i,t-j}-Q_{i,t-j-4})$$
$$\sigma_{i,t} = \sqrt{\frac{1}{7}\sum_{j=1}^{8}\big(Q_{i,t-j}-Q_{i,t-j-4}-\delta_{i,t}\big)^2}$$

### 3.2 SUE1 / SUE2 / SUE3 与宽基分域实证（`2009-12-31 ~ 2020-01-23`，行业+市值中性，月末调仓）

| 组合 / 域 | RankIC 均值 | RankIC $t$ 值 | RankIC 月胜率 | 多空年化收益 | 多空年化波动 | **多空年化 IR** | 多头年化超额 | 多头月均换手 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `SUE1`（仅定期报告，全 A 10 组） | `4.2%` | `9.98` | `82.6%` | `18.48%` | `5.09%` | `3.63` | `9.97%` | `32%` |
| `SUE2`（+业绩快报，全 A 10 组） | `4.4%` | `10.37` | `85.1%` | `19.31%` | `5.19%` | `3.72` | 未报告 | 未报告 |
| **`SUE3`（+快报+预告，全 A 10 组）** | **`4.6%`** | **`11.05`** | **`88.4%`** | **`20.55%`** | `5.28%` | **`3.89`** | **`11.64%`** | `35%` |
| `SUE3` — 沪深 300（5 组） | `5.0%` | `6.29` | `70.2%` | `14.29%` | `7.78%` | `1.84` | `7.2%`（D0 `-6.6%`） | 未报告 |
| `SUE3` — 中证 500（5 组） | `4.4%` | `7.14` | `78.5%` | `12.71%` | `6.15%` | `2.07` | `7.0%`（D0 `-6.8%`） | 未报告 |

### 3.3 5×5 双变量融合（`SUE3` 行业市值中性 × 反转 `Ret` 市值中性，表 9）

- **独立同时筛选（`L` 为 SUE 0–4，`D` 为 Ret 0–4）**：
  - 多头端（高 SUE + 前期超跌）：`L4D0 = +11.78%`、`L4D1 = +13.32%`（高于 `L4D4 = -0.14%`）；
  - **空头端（低 SUE + 前期大涨）**：`L0D4 = -19.12%`（先 Ret 再 SUE 为 `-18.92%`，先 SUE 再 Ret 为 `-17.66%`）。
- **核心归因**：融合反转后，多头累计超额收益与纯 SUE 多头相近但波动增大（2015 年靠反转超额暴涨）；**真正的结构增益在于空头负 Alpha 极端锋利**（剔除“高涨幅+低预期业绩”踩雷股）。

---

## 4. PDF 内部勘误与工程/跨资产迁移

- **PDF 内部勘误**：
  1. 第 12 页回测设定误写“因子值最大的一组（D9）作为空头，因子值最小的一组（D0）作为多头”——与图 3/4/9 及全篇多空定义完全相反（实际 D9 为多头、D0 为空头）；
  2. 第 12 页“手续费：单边 3%”系 `3‰` 笔误；表 5 将总营业收入对应的 `ORPS2` 误印为 `ORPS1`。
- **落地与迁移**：
  - **A 股 (`native`)**：生产环境 SUE 必须接入 PIT 业绩快报与预告净利润中值，且明确排除仅披露增长率区间的估算值；同时利用 `L0D4`（高涨幅+低 SUE）作为指数增强/多头组合的负向避雷剔除规则；
  - **可转债 (`direct`)**：直接映射至正股 PIT SUE3，叠加正股短期回调筛选高性价比偏股转债；
  - **商品期货 (`not_applicable`)**：无财报盈余制度。
