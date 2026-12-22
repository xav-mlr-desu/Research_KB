---
schema_version: '2.0'
doc_id: pdf_htsc_ind04_mom_enhance_2018
title: 动量增强因子在行业配置中的应用——华泰行业轮动系列报告之四
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券研究所
series: 华泰行业轮动系列报告
authors:
- 林晓明
- 李聪
report_date: '2018-10-23'
year: '2018'
publish_date: '2018-10-23'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- futures_commodity
- futures_index
- etf_lof
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: direct
  options: not_applicable
research_domain: sector_style_rotation
strategy_tracks:
- industry_rotation
- cta_trend_momentum
- etf_rotation_t0
economic_l1:
- momentum_trend
- volatility_higher_moments
economic_l2:
- cs_momentum
- amplitude_vol_cut_momentum
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- '3547053'
source_url: local://raw_sources/github/track_b/huatai-finengi-report/【华泰金工】行业轮动4：动量增强因子在行业配置中的应用20181023.pdf
digest_rel_path: digests/2018/华泰证券/2018-10-23_htsc_ind04_momentum_enhance.md
abstract: 华泰行业轮动系列第 4 篇（林晓明/李聪，2018-10-23）以严苛的样本内（2006.02–2013.12）/ 样本外（2014.01–2018.09，月频调仓买前 5 行业、单边千一费）双评估标准（样本内最优参数 OOS 超额 + 样本内有效参数 OOS 留存率），系统递进解构行业动量：(1) 证伪普通动量：观察期 5–250d 参数平台严重错位（样本内 <100d 优、样本外 ~180d 优），有效参数留存率仅 7.92%，样本内最优 85d 在样本外超额惨跌至 -1.88%；(2) 风险调整动量（Sharpe / IR / 路程调整动量 Mom/sum|r|）：大幅拉升 OOS 留存率至 27.4%–41.9%，且仅【路程调整动量（40d）】守住正 OOS 超额（+1.86%）；(3) 引入 4 类【动量连续性】因子（低 MaxR 最大日涨幅、高 ID 信息离散度、高 RSI 涨跌均值比、低多日动量波动率 Mstd）以独立窗口排序相乘复合，彻底打通样本内外参数平台，锁定两大明星增强组合：①【Sharpe(160d) × 低 MaxR(58d)】：样本内/外超额分别高达 9.11%/7.92%（OOS IR 1.27/胜率 63.16%）、有效参数留存率 85.09%、全样本超额 8.73%/IR 1.31；②【路程调整动量(49d) × 低多日动量波动率(31d)】：样本内/外超额 9.85%/5.08%（OOS IR 0.58）、参数留存率 76.95%、全样本超额 8.04%/IR 0.94。【审计警示】第 9/11 页均值公式下标多加 1 项（sum_{i=0}^N / N）；32 组复合×60,000+ 二维窗口网格遍历仍隐含多重检验后的 OOS 优选偏差，迁移实盘应优先看参数高原中位数而非单点最优（160d, 58d）。
---

# 动量增强因子在行业配置中的应用——华泰行业轮动系列报告之四

## 1. 严苛防过拟合实证框架与三阶递进公式
- **防过拟合切分**：29 个中信一级行业，月频调仓（规避年频调仓剧烈路径依赖），等权买前 5 行业，单边千一手续费；**样本内 `2006.02–2013.12`**，**样本外 `2014.01–2018.09`**。以两大硬指标考核：**样本内最优参数的样本外超额** + **样本内正超额参数在样本外仍为正的比例（参数留存率）**。
- **三阶动量公式**：
  1. **普通动量**：$\text{Mom}_{t,N} = C_t/C_{t-N+1} - 1$；
  2. **三类风险调整动量**（收益项 / 风险项）：
     - `Sharpe`：$\bar{r}_{t,N} / \sigma_{t,N}$；
     - `IR`：相对行业等权超额均值 / 跟踪误差；
     - **路程调整动量（`Distance-Adjusted Mom`，一阶绝对值路径效率）**：$\text{Dist}_{t,N} = \text{Mom}_{t,N} / \sum_{i=0}^{N-1} |r_{t-i}|$；
  3. **四类动量连续性增强因子**（剔除靠个别暴涨日拉出的“脉冲伪动量”，保留温和持续上涨的“稳健真趋势”，与动量保持独立观察期并做**归一化排序相乘**）：
     - **低最大日收益率（`MaxR` 反向）**：$\max_{t-N+1\le k\le t} r_k$（越小越连续）；
     - **信息离散度（`ID`，Da-Gurun-Warachka）**：$\text{sign}(\text{Mom}) \cdot (\%\text{pos} - \%\text{neg})$（越大越连续）；
     - **相对强弱指数（`RSI`）**：$\bar{r}_+ / (\bar{r}_+ + |\bar{r}_-|) \times 100$；
     - **低多日动量波动率（`Mstd` 反向）**：过去 $N$ 日内 $w$ 日滚动动量 $\text{Mom}_{t-i,w}$ 的标准差（越小越平滑）。

## 2. 三阶实证对比全景（Top 5 行业月频，单边千一手续费）

| 策略阶段与因子 | 样本内最优窗 | 样本内年化超额 | **样本外年化超额** | **样本外 IR / 胜率** | **有效参数 OOS 留存率** | 全样本超额 / IR |
|---|---|---:|---:|---:|---:|---:|
| 普通动量 | `85d` | `6.31%` | **`-1.88%`**（失败） | `-0.19` / `49.1%` | **`7.92%`** | `3.16%` / `0.28` |
| 风险调整：`Sharpe` | `29d` | `5.29%` | `-0.78%` | `-0.07` / `45.6%` | `33.08%` | `2.94%` / `0.28` |
| 风险调整：`IR` | `58d` | `7.18%` | `-2.40%` | `-0.24` / `47.4%` | `27.35%` | `3.51%` / `0.33` |
| **风险调整：路程调整动量** | **`40d`** | `5.33%` | **`+1.86%`** | `0.18` / `54.4%` | **`41.94%`** | `4.02%` / `0.37` |
| **复合 1：`Sharpe × 低 MaxR`（排序相乘）** | **`(160d, 58d)`** | **`9.11%`** | **`+7.92%`** | **`1.27` / `63.2%`** | **`85.09%`** | **`8.73%` / `1.31`** |
| **复合 2：`路程动量 × 低 Mstd`（排序相乘）** | **`(49d, 31d)`** | **`9.85%`** | **`+5.08%`** | **`0.58` / `50.9%`** | **`76.95%`** | **`8.04%` / `0.94`** |
| 复合 3：`Sharpe × ID`（排序相乘） | `(235d, 83d)` | `9.83%` | `+3.59%` | `0.46` / `56.1%` | `62.87%` | `7.52%` / `0.86` |
| 复合 4：`Sharpe × RSI`（排序相乘） | `(90d, 28d)` | `11.41%` | `+2.81%` | `0.30` / `54.4%` | `73.51%` | `8.12%` / `0.80` |

*(注：`Sharpe × 低 MaxR` 排序相加表现甚至在样本外略高：`134d, 56d` 样本内 `8.30%` / 样本外 `8.94%` / 留存率 `88.00%`！)*

## 3. 审计发现
1. **【均值公式下标笔误】**：第 9 页 `Sharpe` 与第 11 页 `IR` 中均值项写为 $\sum_{i=0}^{N} r_{t-i}/N$（求和范围 $0..N$ 含 `N+1` 项，分子却写 $0..N-1$），实为排版笔误，正确应为 $\sum_{i=0}^{N-1}$。
2. **【多组合大网格 OOS 选择偏差警惕】**：虽然单因子严守 2013 年末样本内外切分，但第三章将 `4 种动量 × 4 种连续性 × 2 种合成 = 32` 组双参数模型（每组遍历 `5..250 × 5..250 ≈ 60,516` 网格）全部放进同一段 2014–2018 样本外检验并挑出前 2 名推荐，存在二次 OOS 优选偏差；实盘建议在热力图宽平台中心取整数稳健参数（如 `120–160d` + `60d`）而非紧盯单点极值 `(160d, 58d)`。

## 4. 跨资产 / 期货迁移评估
- **商品期货 & 股指/国债期货 CTA（`direct` — 极高价值！）**：**路程效率动量 $\text{Mom}/\sum|r|$**（即 Kaufman Efficiency Ratio 带符号版）与 **“风险调整动量 × 低单日极端脉冲（低 `MaxR`） / 低多日动量波动率（低 `Mstd`）”双独立窗口排序相乘** 完美契合 `Futures` 横截面与时序 CTA！商品期货经常出现“事件消息突发涨停脉冲后快速回吐”的假突破，用 `低 MaxR` 或 `低 Mstd` 过滤掉暴涨脉冲、精选稳步温和推进的强趋势品种，可大幅削减 CTA 震荡期追高回撤。
