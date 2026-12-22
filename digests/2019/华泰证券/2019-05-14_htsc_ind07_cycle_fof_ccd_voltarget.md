---
schema_version: '2.0'
doc_id: pdf_htsc_ind07_cycle_fof_v2_2019
title: “华泰周期轮动”基金组合改进版——华泰行业轮动系列报告之七
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券研究所
series: 华泰行业轮动系列报告
authors:
- 林晓明
- 李聪
report_date: '2019-05-14'
year: '2019'
publish_date: '2019-05-14'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- fund_public_private
- multi_asset
applicable_assets:
- fund_public_private
- multi_asset
- equity
- rates_bond
- futures_commodity
- futures_index
- futures_treasury
- etf_lof
migration_matrix:
  cn_equity: direct
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: direct
  options: adapt_needed
research_domain: asset_allocation_fof
strategy_tracks:
- allweather_risk_parity
- macro_cycle_clock
- fof_fund_selection
- fixed_income_plus
economic_l1:
- macro_cross_asset
- volatility_higher_moments
economic_l2:
- growth_inflation_credit
- realized_vol_idiosyncratic
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- etf_iopv_pcf_fund_nav
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- convex_portfolio_opt
- closed_form_formula
- signal_processing
kb_status: tier1_verified
external_report_ids: []
source_url: local://raw_sources/github/track_b/huatai-finengi-report/【华泰金工】行业轮动7：“华泰周期轮动”基金组合改进版20190514.pdf
digest_rel_path: digests/2019/华泰证券/2019-05-14_htsc_ind07_cycle_fof_ccd_voltarget.md
abstract: 华泰行业轮动系列第 7 篇（林晓明/李聪，2019-05-14；全面升级并收编系列之六）围绕四层自上而下配置体系（宏观择时 -> 周期三因子板块轮动 -> 风险预算优化 -> 基金落地）完成三项极具工程通用价值的硬核改造：(1) 去前视实操基金池：剔除历史绩优主动债基（消除样本内过拟合）改用被动易方达中债新综合 C，行业基金优选大流动性且全切 C 类低费份额；(2) 彻底攻克高维风险预算凸优化求解：借助 Roncalli (2013) 对数障碍等价凸规划 min R(y) s.t. sum b_i ln(y_i) >= c，给出牛顿法（解析雅可比 J=Sigma+diag(b_i/y_i^2)）与循环坐标下降法 CCD（一元二次解析正根 + O(N) 增量更新 Sigma*y 与 sigma(y)）完整推导，彻底根除 SQP 算法初值依赖且提速数千倍（29 资产时 SQP 超 2000s 失败，牛顿法仅 0.25s、CCD 仅 0.35s 即达 1e-8 精度！）；(3) 单向降波目标波动控险（证明等比例缩放权重 kw 严格保持各资产风险贡献占比不变！）：看多股债预算提至 100:1、看空维持 1:1，预测波动超目标则引入现金等比降仓（不加杠杆）。2005.03–2019.04 回测中，7.5% 目标波动版年化 12.39%（基准原模型 10.91%）、波动 5.65%、夏普 2.19（原 1.99）、MDD -6.61%（原 -7.52%）、连续 15 年年度 100% 正收益、月胜率 78.24%，且双边千五高费率下年化仍达 11.36%/SR 2.01；5% 目标版夏普高达 2.37/MDD 仅 -4.54%。【审计捕获】第 11 页牛顿法公式 F(y)=Sigma*y - b^T(1/y) 误把逐元素乘积写成转置内积；C 类基金大多成立于 2015–2017 年，2005–2019 长回测实为跟踪指数拼接，且平均债券仓位高达 80.6%（享受了债券长牛，见《资产配置模型对债券趋势项的依赖》警示）。
---

# “华泰周期轮动”基金组合改进版——华泰行业轮动系列报告之七

> 注：本篇完整涵括并升级了前篇《行业轮动 6：“华泰周期轮动”基金组合构建》的四层框架，核心工程突破在于**高维凸风险预算求解器（Newton & CCD）**与**无杠杆目标波动风控**。

## 1. 工程核武器：高维风险预算凸等价变换与 Newton / CCD 精确求解器
传统序列二次规划（SQP）求解 $\min_w \sum_i (w_i \partial_i R - b_i R)^2$ 严重依赖初值且在 29 资产直接超时失败（`>2,000s`）。报告基于 **Roncalli (2013)** 证明将其转化为严格凸优化：
$$y^* = \arg\min_{y > 0} R(y) \quad \text{s.t.} \quad \sum_{i=1}^n b_i \ln y_i \ge c, \qquad w_i^* = \frac{y_i^*}{\sum_j y_j^*}$$
由此导出两大零初值依赖、收敛至 `1e-8` 精度的极速算法：
1. **牛顿法（Chaves et al. 2012）**：求解一阶条件非线性方程组 $F_i(y) = (\Sigma y)_i - b_i / y_i = 0$，解析雅可比矩阵 $J(y) = \Sigma + \text{diag}(b_i / y_i^2)$，迭代 $y^{(k+1)} = y^{(k)} - [J(y^{(k)})]^{-1} F(y^{(k)})$。
2. **循环坐标下降法（CCD，Richard & Roncalli 2013，强推荐！）**：固定其余坐标对单坐标 $y_i$ 求解一元二次方程取唯一正根：
   $$y_i^* = \frac{-[(\Sigma y)_i - y_i \sigma_i^2] + \sqrt{[(\Sigma y)_i - y_i \sigma_i^2]^2 + 4\sigma_i^2 b_i \sigma(y)}}{2\sigma_i^2}$$
   配合 $O(N)$ 增量更新 $\Sigma y^* = \Sigma y + \Sigma_{\cdot i}(y_i^* - y_i)$ 与 $\sigma(y^*)$，彻底免除矩阵求逆！
- **速度压倒性实测（2011–2019 全月截面总耗时，i7-6500U）**：
  - 10 资产：`SQP` `33.62s` (`1e-2` 精度) vs `Newton` **`0.095s`** / `CCD` **`0.124s`** (`1e-8` 精度)；
  - **29 资产（申万一级 + 中债）**：`SQP` **超时失败（`>2000s`）** vs `Newton` **`0.247s`** / `CCD` **`0.355s`**！

## 2. 等比缩放保风险预算定理与单向目标波动控险
- **数学证明**：对最优风险预算权重 $w$ 乘以标量 $k = \sigma_{\text{target}} / \sigma_{\text{predict}}$ 后，组合波动缩放 $k$ 倍而边际风险贡献不变，故每个资产风险贡献占比严格恒等于 $b_i$。
- **杠杆陷阱与无杠杆修正**：放开杠杆做双向目标波动时，若某月历史预测波动极低（如 2010-10 预测 `0.45%` vs 实际 `2.05%`）会触发高达 **`11.1 倍` 极端杠杆**将实际波动炸至 `22.78%`！因此落地版改用**单向防过热降波**：看多时股债风险预算提至 `100:1`（看空维持 `1:1`），仅当 $\sigma_{\text{predict}} > \sigma_{\text{target}}$ 时等比压缩股债仓位配零收益现金（不加杠杆）。

## 3. 核心回测绩效（2005-03-01 至 2019-04-30，被动新基金池）

| 策略版本 | 年化收益 | 年化波动 | 夏普比率 | 最大回撤 | 月胜率 / 年胜率 | 平均仓位（股 / 债 / 现金） |
|---|---:|---:|---:|---:|---|---|
| 原始配置体系（30:1/1:1，新基金池） | `10.91%` | `5.49%` | `1.99` | `-7.52%` | `78.24%` / `93.33%` | `10.6% / 89.4% / 0%` |
| 改进版 — `5%` 目标波动（无杠杆） | `9.96%` | **`4.20%`** | **`2.37`** | **`-4.54%`** | **`78.82%`** / 未单独列 | `9.8% / 77.4% / 12.8%` |
| **改进版 — `7.5%` 目标波动（主推）** | **`12.39%`** | `5.65%` | **`2.19`** | **`-6.61%`** | **`78.24%` / `100.0%`** | `12.2% / 80.6% / 7.2%` |
| 改进版 — `10%` 目标波动（无杠杆） | `13.83%` | `6.75%` | `2.05` | `-8.67%` | `78.24%` / 未单独列 | `13.8% / 82.3% / 3.9%` |
| *7.5% 版费率压力：双边千一 / 千三 / 千五* | `12.18%` / `11.77%` / **`11.36%`** | `5.65%` | `2.16` / `2.08` / **`2.01`** | `-6.65%` / `-6.72%` / `-6.79%` | `78.2%` / `77.1%` / `76.5%` | 任意锁定 3 年 `100%` 正收益（均 `+42.3%`） |

## 4. 重大审计捕获与风险边界
1. **【第 11 页牛顿法向量公式笔误】**：正文把 $F(y)$ 错写成 $F(y) = \Sigma y - b^T (1/y) = 0$（向量减去标量内积，维度不合法！），正确向量形式为逐元素乘积 $F(y) = \Sigma y - b \odot (1/y) = 0$。
2. **【长周期指数拼接 + 80% 债券底仓趋势依赖】**：图表 3 所列 C 类行业基金几乎全部成立于 **2015–2017 年**，故 2005–2019 回测早期由跟踪指数回溯拼接而成（忽略实际基金跟踪误差与建仓期损耗）；且组合平均 **`80.6%`** 仓位长期配置债券、股票均仓仅 `12.2%`，其高夏普与零亏损年份高度受惠于 2005–2019 中国债牛（须联合《资产配置模型对债券趋势项的依赖》做好债熊压力对冲）。

## 5. 跨资产 / 期货迁移评估
- **全资产 CTA 风险预算与波动率目标核心求解器（`direct`）**：**CCD 风险预算解析求解器**（零初值依赖、免求逆、29–60 资产毫秒级收敛至 `1e-8`）+ **带杠杆上限保护的等比目标波动缩放** 是 `Futures` 多品种 CTA（40–60 品种）与跨资产固收+ 配置最完美的工业级标准组件！注意需用 `Barra USE4S` / `Ledoit-Wolf` / `DCC`（见《行业轮动之十/十三》）替代朴素短窗样本波动估计，防范 2010-10 类低估波动触发杠杆爆炸。
