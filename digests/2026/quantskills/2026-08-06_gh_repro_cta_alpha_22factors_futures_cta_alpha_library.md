---
schema_version: '2.0'
doc_id: gh_repro_cta_alpha_22factors
title: skill-futures-cta-alpha：中国商品期货 CTA 22 因子库与实证方向校准
source_type: academic_paper
institution: quantskills
institution_type: independent_research
source_channel: GitHub Open-Source Factor Library
series: QuantSkills Futures CTA Factor Library
authors:
- 13817660341-coder
- QuantSkills Contributors
report_date: '2026-08-06'
year: '2026'
publish_date: '2026-08-06'
content_genre: factor_compendium
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- futures_commodity
applicable_assets:
- futures_commodity
- futures_index
- equity
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: native
  futures_index: direct
  futures_treasury: direct
  etf_lof: adapt_needed
  convertible_bond: not_applicable
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cta_trend_momentum
- cta_term_structure_carry
- cta_fundamental_inventory
- cta_seat_oi_flow
economic_l1:
- momentum_trend
- valuation_carry_term
- order_flow_positioning
- fundamental_quality_growth
- volatility_higher_moments
- reversal_mean_reversion
economic_l2:
- ts_momentum
- cs_momentum
- breakout_technical
- futures_roll_basis_carry
- futures_oi_seat_holdings
- commodity_inventory_profit
- realized_vol_idiosyncratic
- short_term_reversal
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- futures_oi_term_seats
- futures_spot_inventory
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
- time_series_signal
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/quantskills/skill-futures-cta-alpha
digest_rel_path: digests/2026/quantskills/2026-08-06_gh_repro_cta_alpha_22factors_futures_cta_alpha_library.md
abstract: 开源中国商品期货 CTA 因子库（GPL-3.0），完整实现 7 大因子族、共 22 个日频结构化因子（时序动量 5、截面动量 2、Carry/展期 4、期限结构 2、持仓/情绪 4、库存/仓单/现货利润 3、波动率/反转 2），并内置比例后复权主力连续合约构建器（build_continuous.py）、面板校验器（validate_factors.py）及带 Newey-West HAC 重叠窗口修正的截面 Rank IC 自检工具（ic_check.py）。仓库披露 2018-01 至 2026-07（30 个中国流动主力商品品种、约 2050 交易日、新浪主连/单合约 proxy）真实检验：全球 CTA 文献先验在中国商品市场大面积反转——1-3 月动量 tsmom_63/xsmom_63 实测 IC@T+20 = -7.02%（t_iid=-11.4，折算 t_NW≈-2.5~-3.7），ema_xover_20_100 = -5.54%（t_iid=-9.4）；2023-2026 单合约近次月 proxy 测得 carry_ann IC@T+20 = -4.1%（t=-5.1，注意原文未注明是否已 HAC 订正），ts_slope（做多 contango）周调净 Sharpe +0.59（回撤 -14%），tsmom_63 反向净 Sharpe +0.46，去冗余组合周调扣 4bp/腿净年化 +9.0%、Sharpe 0.58、最大回撤 -25%。同时明确披露 t_iid 膨胀 3.1-4.5 倍导致的假阳性风险（lowvol 订正后 t_NW≈1.3~1.8 不再显著且净 Sharpe -0.02）。
---

# skill-futures-cta-alpha：中国商品期货 CTA 22 因子库与实证方向校准

## 1. 元数据与来源说明

| 字段 | 内容 |
|---|---|
| **标题** | `skill-futures-cta-alpha` — 商品期货 CTA 因子库（7 族 22 因子） |
| **作者 / 维护者** | `13817660341-coder`（QuantSkills Contributors） |
| **机构** | `quantskills`（`independent_research`） |
| **仓库最新提交日期** | `2026-08-06`（commit `a9c1feddaec41984d58e8a15ae5678743c769c2a`） |
| **开源协议** | `GPL-3.0-only` |
| **来源链接** | [github.com/quantskills/skill-futures-cta-alpha](https://github.com/quantskills/skill-futures-cta-alpha) |
| **本地源码路径** | `/home/xav/project/Research_KB/raw_sources/github/track_a/skill-futures-cta-alpha/` |
| **核验方式** | `pdf_code_verified` — 直接逐行审阅 `scripts/compute_factors.py`、`scripts/build_continuous.py`、`scripts/ic_check.py`、`scripts/validate_factors.py`、`scripts/fetch_futures_panel.py`、`tests/test_ic_check.py`、`references/factor-catalog.md`、`references/l3-evidence-ic.md`、`references/continuous-contract.md`、`references/data-map.md`、`references/output-schema.md`、`README.md`、`SKILL.md`、`USAGE.md` |
| **原始报告/论文** | 开源工程实现，无外部绑定单一券商研报；部分经典定义对标全球 CTA 文献（时序动量、Carry、期限结构、库存/仓单、持仓情绪）。 |

**定位边界**：仅产出 `date × variety × factor_name × value` 原始因子长表（不做截面 winsorize/zscore、不写交易策略、不生成研判报告）。`compute_factors.py`、`build_continuous.py`、`validate_factors.py`、`ic_check.py` 为纯 `pandas/numpy` 离线可运行；仅 `fetch_futures_panel.py` 声明依赖外部 `pandadata-api` 运行时（当前为接口桩）。

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 连续合约构建与防泄漏规则（`scripts/build_continuous.py`）

- **主力换月判定**（`_dominant_path`）：若输入含 `oi` 列则按持仓量 `oi` 最大合约判定，否则按成交量 `volume`；当次主力连续 `confirm_days`（默认 `2` 日）被新合约超越时切换至新合约（注：代码注释称"次日生效"，但实现里在达成 `streak[leader] >= confirm_days` 的**当日 `d`**即写入 `chosen[d] = cur`，实盘回测接入时须显式向后 shift 1 日以严格保证收盘判定、次日切换）。
- **展期收益（Roll Return）**：仅在换月日非零，其余交易日为 `0`：
  $$\text{roll\_return}_t = \left(\frac{P^{\text{new}}_t}{P^{\text{old}}_{t-1}} - 1\right) - \left(\frac{P^{\text{old}}_t}{P^{\text{old}}_{t-1}} - 1\right)$$
- **比例后复权拼接**（`build_variety`）：从序列末尾向前回溯，在每个换月边界按乘法比例因子累乘调整此前所有历史价格（避免加法复权产生负价）：
  $$\text{factor}_{\text{roll}} = \frac{P^{\text{old}}_t}{P^{\text{new}}_t}, \quad P^{\text{cont}}_{\tau} = P^{\text{raw}}_{\tau} \cdot \prod_{s \in \text{rolls}, s > \tau} \text{factor}_s$$
- **重要约定**：收益/动量/波动率/反转类因子使用连续后复权价 $P_t$；价差/Carry/期限结构类因子必须使用**原始合约价** $P_n, P_f, P_1, P_2, P_3$。

### 2.2 符号与辅助函数（`scripts/compute_factors.py`）

- $P_t$：主力连续后复权收盘价 `close`；$H_t, L_t$：最高/最低价；$OI_t$：持仓量。
- 日对数收益：$r_t = \ln(P_t / P_{t-1})$。
- 20 日年化已实现波动率：
  $$HV_{20,t} = \text{Std}_{20}(r_t) \cdot \sqrt{252}$$
- 时序滚动 Z-Score（默认窗口 `win = 60`）：
  $$\text{zscore}_{60}(x_t) = \frac{x_t - \text{Mean}_{60}(x_t)}{\text{Std}_{60}(x_t)}$$
- $P_n, P_f$：近月与次月合约价；$D_n, D_f$：对应到期剩余天数（`dd = Df - Dn`）。

### 2.3 全部 22 个因子精确公式与先验/实测对照

| # | 因子族 | 因子代号 | 精确计算公式（核验自 `compute_factors.py`） | 窗口 | 所需输入列 | 代码先验 (`FACTOR_DIRECTION`) | 实测方向/备注（`l3-evidence-ic.md`） |
|---:|---|---|---|---|---|---:|---|
| 1 | A 时序动量 | `tsmom_252` | $\frac{P_t}{P_{t-252}} - 1$ | 252 | `close` | `+1` | 无效（IC `-0.31%`, $t_{\text{iid}}=-0.5$） |
| 2 | A 时序动量 | `tsmom_252_21` | $\frac{P_{t-21}}{P_{t-252}} - 1$ | 252/21 | `close` | `+1` | IC `+2.09%`, $t_{\text{iid}}=+3.1$（折算 $t_{\text{NW}}$ 不显著，周调净 Sharpe `-0.25`） |
| 3 | A 时序动量 | `tsmom_63` | $\frac{P_t}{P_{t-63}} - 1$ | 63 | `close` | `+1` | **强反转 `-1`**（IC `-7.02%`, $t_{\text{iid}}=-11.4$, 净 Sharpe `+0.46`） |
| 4 | A 时序动量 | `breakout_55` | $\text{clip}\!\left(\frac{P_t - \frac{HH_{55}+LL_{55}}{2}}{0.5\,(HH_{55}-LL_{55})},\,-1,\,1\right)$ | 55 | `close, high, low` | `+1` | 反转（IC `-2.40%`, $t_{\text{iid}}=-4.1$, 折算 $t_{\text{NW}}$ 不显著） |
| 5 | A 时序动量 | `ema_xover_20_100` | $\frac{EMA_{20}(P_t) - EMA_{100}(P_t)}{HV_{20,t} \cdot P_t}$ （`adjust=False`） | 20/100 | `close` | `+1` | **强反转 `-1`**（IC `-5.54%`, $t_{\text{iid}}=-9.4$） |
| 6 | B 截面动量 | `xsmom_252_21` | $\text{CS\_ZScore}_t\!\left(\text{tsmom\_252\_21}_{t}\right)$ | 252/21 | `close` | `+1` | IC `+2.09%`, $t_{\text{iid}}=+3.1$（截面排序与 `tsmom_252_21` 等价） |
| 7 | B 截面动量 | `xsmom_63` | $\text{CS\_ZScore}_t\!\left(\text{tsmom\_63}_{t}\right)$ | 63 | `close` | `+1` | **强反转 `-1`**（IC `-7.02%`, $t_{\text{iid}}=-11.4$） |
| 8 | C Carry/展期 | `carry_ann` | $\left(\frac{P_n}{P_f} - 1\right) \cdot \frac{365}{D_f - D_n}$ | 当日 | `pn, pf, Dn, Df` | `+1` | **反向 `-1`**（2023–2026 proxy IC `-4.1%`, $t=-5.1$） |
| 9 | C Carry/展期 | `roll_return_63` | $\sum_{k=0}^{62} \text{roll\_return}_{t-k}$ | 63 | `roll_return` | `+1` | 未测（需连续合约展期日志） |
| 10 | C Carry/展期 | `basis_mom_20` | $\text{basis}_t - \text{basis}_{t-20}$，其中 $\text{basis}=\frac{S - P_n}{S}$ | 20 | `basis` | `+1` | 未测（需现货价） |
| 11 | C Carry/展期 | `vol_scaled_carry` | $\frac{\text{carry\_ann}_t}{HV_{20,t}}$ | 20 | `close, pn, pf, Dn, Df` | `+1` | **反向 `-1`**（2023–2026 proxy IC `-6.2%`, $t=-8.2$） |
| 12 | D 期限结构 | `ts_slope` | $\frac{\ln(P_f / P_n)}{D_f - D_n}$ | 当日 | `pn, pf, Dn, Df` | `-1` | **正向 `+1` ⭐最佳**（IC `+4.1%`, $t=+5.1$, 净 Sharpe `+0.59`, 回撤 `-14%`） |
| 13 | D 期限结构 | `ts_curvature` | $P_3 - 2 P_2 + P_1$ | 当日 | `p1, p2, p3` | `0` | 未测（需三点期限结构） |
| 14 | E 持仓/情绪 | `oi_price_confirm_20` | $\text{sign}(P_t - P_{t-20}) \cdot \ln\!\left(\frac{OI_t}{OI_{t-20}}\right)$ | 20 | `close, oi` | `+1` | 无效（IC `+0.16%`, $t_{\text{iid}}=+0.3$） |
| 15 | E 持仓/情绪 | `broker_net_chg_5` | $\frac{\text{broker\_net}_t - \text{broker\_net}_{t-5}}{OI_t}$ | 5 | `oi, broker_net` | `+1` | 未测（需前 N 席位净持仓） |
| 16 | E 持仓/情绪 | `ls_ratio_z` | $\text{zscore}_{60}(\text{ls\_ratio}_t)$ | 60 | `ls_ratio` | `-1` | 未测（需散户多空比） |
| 17 | E 持仓/情绪 | `virtual_ratio_chg` | $\text{virtual\_ratio}_t - \text{virtual\_ratio}_{t-20}$ | 20 | `virtual_ratio` | `0` | 未测（需虚实盘比） |
| 18 | F 库存/仓单 | `inventory_mom_20` | $\ln\!\left(\frac{\text{inventory}_t}{\text{inventory}_{t-20}}\right)$ | 20 | `inventory` | `-1` | 未测（需库存） |
| 19 | F 库存/仓单 | `receipt_mom_20` | $\ln\!\left(\frac{\text{warehouse\_receipt}_t}{\text{warehouse\_receipt}_{t-20}}\right)$ | 20 | `warehouse_receipt` | `-1` | 未测（需注册仓单） |
| 20 | F 库存/仓单 | `spot_profit_z` | $\text{zscore}_{60}(\text{spot\_profit}_t)$ | 60 | `spot_profit` | `-1` | 未测（需现货/加工利润） |
| 21 | G 波动/反转 | `lowvol` | $-HV_{20,t}$ | 20 | `close` | `+1` | IC `+3.83%`, $t_{\text{iid}}=+5.7$（折算 $t_{\text{NW}} \approx 1.3\sim1.8$ 不显著；净 Sharpe `-0.02`） |
| 22 | G 波动/反转 | `st_reversal_5` | $-\left(\frac{P_t}{P_{t-5}} - 1\right)$ | 5 | `close` | `+1` | IC `+2.05%`, $t_{\text{iid}}=+3.3$（折算 $t_{\text{NW}}$ 不显著；净 Sharpe `+0.05`） |

> **代码细节勘误备忘**：
> - `compute_factors.py` 中 `ts_curvature` 实际校验列名为 `{"p1", "p2", "p3"}`（小写），且文件头 docstring 的 `optional` 列表漏写了 `p1, p2, p3`；`USAGE.md` 中有注明。
> - `compute_factors.py` 的 `_cross_sectional()` 为未调用的遗留空壳函数，实际截面 z-score 是在 `compute()` 中对 `tsmom_252_21` 与 `tsmom_63` 按日分组计算（使用 `ddof=1` 的 pandas `.std()`，若仅单品种有效则输出 `NaN`）。
> - `ema_xover_20_100` 的分母是 `hv20 * close`（注意 `hv20` 已年化 $\times\sqrt{252}$，故量纲缩减了 $\sqrt{252}$ 倍，但对截面排序与 Rank IC 无影响）。
> - `build_continuous.py` 若仅提供 `close` 而换月当日缺少旧合约 `old_now` 时，`roll_return` 记为 `0` 且向后比例因子退化为用 `prev_close / new_close` 近似。

### 2.4 实证 IC 检验与 Newey-West HAC 订正（`references/l3-evidence-ic.md` & `scripts/ic_check.py`）

**运行配置**：
- **价格类因子**：新浪期货主力连续，30 个流动主力商品（黑色/有色/贵金属/农产品/能化），`2018-01 ~ 2026-07`（约 2050 交易日），前瞻收益 `fwd = close.shift(-h) / close - 1`（`h = 5, 10, 20`），截面 Spearman Rank IC。
- **Carry/期限结构类**：新浪单合约近/次月（按到期选 `dte >= 15`），30 品种，`2023 ~ 2026`（proxy，待精确合约复核）。

**表 1：价格类因子 IC@T+20 与 t_NW 订正估计（来源：`l3-evidence-ic.md`）**

| 因子 | 均值 IC | IC-IR | $t_{\text{iid}}$（未订正） | 胜率 | 折算 $t_{\text{NW}}$ 估计 | 订正后结论（5%） |
|---|---:|---:|---:|---:|---|---|
| `lowvol` | `+3.83%` | `+0.13` | `+5.7` | `57%` | `+1.3 ~ +1.8` | 不再显著 |
| `st_reversal_5` | `+2.05%` | `+0.07` | `+3.3` | `53%` | `+0.7 ~ +1.1` | 不再显著 |
| `tsmom_252_21` / `xsmom_252_21` | `+2.09%` | `+0.07` | `+3.1` | `54%` | `+0.7 ~ +1.0` | 不再显著 |
| `oi_price_confirm_20` | `+0.16%` | `+0.01` | `+0.3` | `50%` | 未报 | 无效 |
| `tsmom_252` | `-0.31%` | `-0.01` | `-0.5` | `51%` | 未报 | 无效 |
| `breakout_55` | `-2.40%` | `-0.09` | `-4.1` | `46%` | `-0.9 ~ -1.3` | 不再显著 |
| `ema_xover_20_100` | `-5.54%` | `-0.21` | `-9.4` | `40%` | `-2.1 ~ -3.0` | 仍显著（反转） |
| `tsmom_63` / `xsmom_63` | `-7.02%` | `-0.25` | `-11.4` | `39%` | `-2.5 ~ -3.7` | 仍显著（强反转） |

> **Newey-West HAC 订正机制**（`ic_check.py::_newey_west_t`，`lag = h - 1`）：使用 Bartlett 核估计方差 $\hat{V} = \hat{\gamma}_0 + 2 \sum_{k=1}^{h-1} (1 - \frac{k}{h}) \hat{\gamma}_k$，零假设随机游走对照（`tests/test_ic_check.py`：30 品种 × 2000 日 GBM）表明 `h=20` 时旧公式 $t_{\text{iid}} = -4.6$ 假阳性，`t_NW = -1.5` 恢复正常（膨胀约 `3.1×`，理论上界 $\sqrt{20}\approx 4.5$）。**注**：`l3-evidence-ic.md` 中原始表格的 $t$ 值尚未在原始数据上重跑替换。

**表 2：Carry/期限结构 IC@T+20（2023–2026，30 品种新浪单合约 proxy，来源：`l3-evidence-ic.md` 附 A）**

| 因子 | IC@T+20 | $t$（原文未标是否 HAC） | 先验 | 实测方向 |
|---|---:|---:|---|---|
| `carry_ann` | `-4.1%` | `-5.1` | IC+ | 反向（backwardation 跑输） |
| `vol_scaled_carry` | `-6.2%` | `-8.2` | IC+ | 反向 |
| `ts_slope` ($=-\text{carry}$ 对数版) | `+4.1%` | `+5.1` | IC- | 正向（contango 跑赢） |

**表 3：多因子去冗余组合与单因子净 Sharpe（周调仓，扣约 `4bp`/腿，来源：`l3-evidence-ic.md` 附 B）**

| 组合 / 单因子 | 年化收益（net） | 净 Sharpe | 最大回撤 | 备注 |
|---|---:|---:|---:|---|
| 初版组合（先验符号 + 日调） | `-3.2%` | 未报告 | `-32%` | 先验失效 + 高换手磨损 |
| 修正组合（实测符号 + 去冗余 + 周调） | `+9.0%` | `+0.58` | `-25%` | 动量三兄弟相关性：63↔ema `0.74`, 63↔breakout `0.61`；`lowvol`/`carry` 与价格因子均 `≈0` |
| `ts_slope`（做多 contango） | 未报告 | `+0.59` | `-14%` | 单因子最佳 |
| `tsmom_63`（反向） | 未报告 | `+0.46` | 未报告 | 稳健 |
| `st_reversal_5` | 未报告 | `+0.05` | 未报告 | 弱 |
| `lowvol` | 未报告 | `-0.02` | 未报告 | 低波价差幅度过小，IC 高但赚不到钱 |
| `tsmom_252_21` | 未报告 | `-0.25` | 未报告 | 净负 |

**局限声明**：库存/仓单/现货利润/基差动量/席位净多/多空比/虚实盘比/实现展期/曲率共 **9 个因子未实测**；新浪主连拼接非严格比例后复权（长动量含展期噪声）；未做品种流动性/板块中性化与交易成本冲击滑点建模。

---

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频（`Ashare_LFT`）
- **可迁移子集**：仅 7 个价格/波动/反转类因子（`tsmom_252`, `tsmom_252_21`, `tsmom_63`, `breakout_55`, `ema_xover_20_100`, `xsmom_252_21`, `xsmom_63`, `lowvol`, `st_reversal_5` 共 9 个纯价格因子）可直接迁入 A 股个股/行业 ETF 面板；其中 `tsmom_252_21`/`xsmom_252_21`（12-1 动量）与 `st_reversal_5`、`lowvol` 为经典权益截面因子，需在 A 股上做市值与行业中性化并剔除涨跌停不可交易日。
- **需适配/不可迁移**：`carry_ann`/`roll_return_63`/`ts_slope`/`ts_curvature`/`basis_mom_20` 无现货股票对应物；`oi_price_confirm_20`/`broker_net_chg_5`/`ls_ratio_z`/`virtual_ratio_chg`/`inventory_mom_20`/`receipt_mom_20`/`spot_profit_z` 为期货/大宗商品特有字段，A 股可仅作概念映射（如用两融/北向资金替代 `broker_net_chg_5`、用产业景气度/存货周转替代 `inventory_mom_20`）。
- **方法论复用**：`ic_check.py` 的 Newey-West (`lag = h - 1`) HAC `t_NW` 订正可直接集成到 `Ashare_LFT` 因子评估管线，消除多日持有期（如 T+5 / T+20）重叠收益导致的 `t_iid` 假阳性。

### 3.2 商品期货 / 股指期货 / 国债期货（`Futures`）
- **可直接用于分钟/日频 CTA**：
  - 全 9 个纯价格因子 + `oi_price_confirm_20`（共 **10 个日频 OHLCV+OI 因子**）原生适用于中国商品期货主力连续合约、股指期货（IF/IH/IC/IM）与国债期货（T/TF/TS/TL）。上线前须修复 `build_continuous.py` 的换月生效时点（强制 `shift(1)`）并用严格比例后复权合约数据重跑 `t_NW`！
  - `carry_ann`、`vol_scaled_carry`、`ts_slope`、`ts_curvature`、`roll_return_63` 在拥有近/次/远月合约结算价面板时可直接用于商品期货及股指/国债期货跨期期限结构 CTA（**注意**：中国商品上 `ts_slope` 实测做多 contango 跑赢全球先验，但在股指期货中贴水/升水受分红与对冲需求驱动、在国债期货中受 CTD 交割期权驱动，须**分资产独立重测方向**）。
  - `inventory_mom_20`、`receipt_mom_20`、`spot_profit_z`、`basis_mom_20`、`broker_net_chg_5`、`ls_ratio_z`、`virtual_ratio_chg` 依赖期货交易所/第三方基本面与席位披露数据，可直接用于日频商品期货 CTA。
- **可用 500ms 五档快照近似替代 L3**：本库全部 22 个因子均为日频因子，**无需 L3 或 500ms 快照**；若要将 `oi_price_confirm_20` 或 `tsmom_63` 下沉至日内分钟/秒级，可直接基于 500ms 五档快照聚合分钟 bar 的 `close` 与 `open_interest`。
- **依赖逐笔委托无法直接复现**：**无**（0/22 个因子依赖 L3 逐笔委托/撤单/队列数据）。

### 3.3 高频做市/执行（`hft_maker`）
- **不直接产出报价 alpha**，但提供两项慢变量/风控状态输入：
  - **波动率与库存风险缩放**：`HV_20`（即 `-lowvol`）可用于设定基础日内风险预算与 Avellaneda-Stoikov 类做市模型的日度波动率先验 $\sigma$。
  - **期限结构/展期与拥挤度门控**：临近换月窗口（`build_continuous.py` 中主力切换前 2 日）及极端 `ls_ratio_z` / `virtual_ratio_chg` 时，应动态收紧做市库存上限、放宽报价价差并提前在非交割周完成主力迁移，避免旧合约流动性枯竭与撤单率飙升。
- **延迟/撤单/库存映射**：无高频撤单/排队敏感信号，信号更新周期为日频收盘后，T+1 开盘或 TWAP 慢速调仓执行即可。

### 3.4 可直接落地的候选因子/信号表达式清单

```text
# 优先复现（中国商品实测净 Sharpe > 0 / t_NW 显著）
1. ts_slope          = log(pf / pn) / (Df - Dn)                          # 实测方向 +1（做多 contango，待精确合约复核）
2. rev_63            = -(close / delay(close, 63) - 1)                   # 即 -tsmom_63，实测 IC +7.02%
3. rev_ema_20_100    = -(EMA(close, 20) - EMA(close, 100)) / (HV_20 * close)  # 即 -ema_xover_20_100
4. xsmom_63_rev      = -cs_zscore(close / delay(close, 63) - 1)          # 截面版 3M 反转

# 备选观察（需用 Newey-West HAC 严格重验 + 补齐基本面/席位数据）
5. vol_scaled_carry  = ((pn / pf - 1) * 365 / (Df - Dn)) / HV_20         # 实测反向 -1
6. lowvol            = -std(log(close / delay(close, 1)), 20) * sqrt(252) # 独立低相关，注意净 Sharpe≈0
7. st_reversal_5     = -(close / delay(close, 5) - 1)                    # 短期反转
8. tsmom_252_21      = delay(close, 21) / delay(close, 252) - 1          # 12-1 长动量
9. inventory_mom_20  = log(inventory / delay(inventory, 20))             # 先验 -1（未测）
10. receipt_mom_20   = log(warehouse_receipt / delay(warehouse_receipt, 20)) # 先验 -1（未测）
11. spot_profit_z    = ts_zscore(spot_profit, 60)                        # 先验 -1（未测）
12. broker_net_chg_5 = (broker_net - delay(broker_net, 5)) / oi          # 先验 +1（未测）
```
