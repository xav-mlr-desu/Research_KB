---
schema_version: '2.0'
doc_id: gh_qp_hq_momentum_2021
title: 高质量动量因子选股实证（A 股中证 500 风险调整动量 + 路径连续性 ID + 博彩极值 MAX + 剔除涨停修正）
source_type: internal_synthesis
institution: QuantsPlaybook
institution_type: independent_research
source_channel: QuantsPlaybook
series: 高质量动量因子选股专题
authors:
- Hugo2046 (QuantsPlaybook)
report_date: '2021-01-27'
year: '2021'
publish_date: '2021-01-27'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: true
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
  futures_treasury: adapt_needed
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: alpha_factor
strategy_tracks:
- cs_multifactor
- limit_up_intraday
- index_enhancement
economic_l1:
- momentum_trend
- behavioral_crowding
- volatility_higher_moments
economic_l2:
- cs_momentum
- herding_attention_noise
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
external_report_ids: []
source_url: https://github.com/hugo2046/QuantsPlaybook
digest_rel_path: digests/2021/QuantsPlaybook/2021-01-27_qp_hq_momentum_selection.md
abstract: 本专题系统将海外行为金融学高质量动量框架（Gray & Vogel 2016《Quantitative Momentum》、Da et al. 2014 信息离散度 ID / 温水煮青蛙假说、Bali et al. 2011 博彩偏好 MAX）本土化迁移至 A 股中证 500（2010-01 至 2020-12，月频 5 分组），依次迭代三代因子：(1) 基础风险调整动量 r_60 - 3000*sigma^2（G5 年化 7.69%、夏普 0.43，但 G4 9.03% 高于 G5 出现非单调）；(2) 等权秩复合改进动量（基础动量↑ + 60 日换手标准差 ID_proxy↓ + 20 日最大日收益 MAX↓），恢复严格 5 组单调，G5 年化升至 9.44%、夏普 0.49、多空年化由 5.67% 跃升至 9.75%（夏普 0.68）；(3) 针对 A 股磁吸与涨停关注度效应剔除触及涨停日收益后的修正版 delh_momentum，G5 进一步小幅改善至 9.54%（多空 9.95%、夏普 0.69）。同时明确揭示 2017–2018 连续跑输基准的有限套利职业风险。代码审计发现 4 项工程缺陷（改进版 ret 多含当日收盘价致 1 日口径错配、基准错位 1 个月、涨停剔除未同步过滤波动率等）。
---

# 高质量动量因子选股实证（A 股中证 500 风险调整动量 + 路径连续性 ID + 博彩极值 MAX + 剔除涨停修正）

## 1. 元数据与来源说明

- **专题标题**：高质量动量因子选股（基础版 → 行为金融改进版 → A 股涨停剔除修正版）
- **作者与来源**：`hugo2046/QuantsPlaybook`（独立量化复现专题，理论源自 Asness-Moskowitz-Pedersen 2013、Gray & Vogel 2016、Da-Gurun-Warachka 2014、Bali-Cakici-Whitelaw 2011 及 Barberis et al. 1998）
- **实证截止日期**：`2021-01-27`（回测期 `2010-01-01 ~ 2020-12-31`，下期收益截止 `2021-01-27`）
- **本地路径**：`raw_sources/github/track_b/QuantsPlaybook/B-因子构建类/高质量动量因子选股/高质量动量选股.ipynb`（45 cells）
- **核验口径**：通读全部 45 个 Notebook Cells 代码、Markdown 与完整 HTML 绩效表输出。

---

## 2. 三代动量因子构造公式与行为金融机制

### 2.1 行为金融理论基础

1. **有限注意力 / 温水煮青蛙假说（Da et al. 2014）**：投资者偏好显著孤立事件而忽略连续微小变化，因此“依靠缓慢稳定上涨形成的高动量”（低信息离散度 ID）在样本外持续性更强；
2. **前景理论与博彩偏好（Bali et al. 2011）**：右偏“彩票股”遭散户过度追捧导致短期虚高动量与后续均值回归，用近 20 日最大单日收益率 `MAX` 负向过滤；
3. **A 股涨跌停磁吸与关注度非对称性**：A 股日均约 `2%` 股票触及涨停（当日开板 `34.8%`、次日开板 `53.8%`）、`1.6%` 触及跌停（当日开板 `45.6%`），涨停触发极强关注度高估，剔除触及涨停日收益率可削弱动量反转拖拽。

### 2.2 三代因子数学定义（中证 500 成分股，月频调仓，剔除 ST / 上市 <60 天 / 21 日停牌）

1. **基础版风险调整动量 (`momentum_factor`)**：
   $$\text{Mom}_i = r_{60,i} - 3000 \cdot \sigma_{60,i}^2$$
   其中 $r_{60,i}$ 为过去 60 个交易日累计涨跌幅，$\sigma_{60,i}$ 为过去 60 日日收益率标准差（作者指出其与市值相关仅 `0.085`）。
2. **升级版高质量动量 (`improve_momentum_factor`)**：
   - 因原始 Da et al. (2014) 的 $\text{ID} = \operatorname{sign}(r)\cdot(\%\text{neg} - \%\text{pos})$ 在 A 股直接效果有限，本土化改用**60 日换手率标准差** $\text{ID}_{\text{proxy}} = \operatorname{std}(\text{turnover}_{60})$（越低代表关注度平稳越优）；
   - **博彩极值代理**：$\text{MAX} = \max_{k \in [t-20, t-1]} r_{k}$（越低越优）；
   - **三因子等权秩合成（正向，越高越优）**：
     $$\text{Score}_{\text{HQ}} = \frac{1}{3}\left(\operatorname{Rank}_{\uparrow}(\text{Mom}) + \operatorname{Rank}_{\downarrow}(\text{ID}_{\text{proxy}}) + \operatorname{Rank}_{\downarrow}(\text{MAX})\right)$$
3. **涨停剔除修正版 (`delh_momentum`)**：
   - 令 $I^{\text{non-limit}}_k = \mathbb{I}(H_k < \text{HighLimit}_k)$，将基础动量中的累计收益改为剔除触及涨停日的对数收益加总：
     $$r_{60,\text{clean}} = \sum_{k=t-60}^{t-1} \ln\!\left(\frac{C_k}{C_{k-1}}\right)\cdot I^{\text{non-limit}}_k, \qquad \text{Mom}_{\text{clean}} = r_{60,\text{clean}} - 3000\cdot \sigma_{60}^2$$
   - 再与 $\text{ID}_{\text{proxy}}$、$\text{MAX}$ 按相同等权秩合成。

---

## 3. 中证 500 实证结果对比（2010-01 ~ 2020-12，月频 5 分组）

| 策略版本（中证 500 成分股，G5 最高组 & G5−G1 多空） | G1 年化 | G4 年化 | G5 年化 | G5 波动率 | G5 夏普 | G5 最大回撤 | 多空 (G5−G1) 年化 | 多空夏普 | 多空最大回撤 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 基准（中证 500 指数） | — | — | `3.47%` | `26.32%` | `0.26` | `-58.18%` | — | — | — |
| 1. 基础版 `momentum_factor` | `-1.54%` | `9.03%` | `7.69%` | `23.82%` | `0.43` | `-34.88%` | `5.67%` | `0.43` | `-31.52%` |
| 2. 升级版 `improve_momentum_factor` | `-3.51%` | `8.98%` | `9.44%` | `24.55%` | `0.49` | `-34.11%` | `9.75%` | `0.68` | `-29.11%` |
| 3. 涨停剔除版 `delh_momentum` | `-3.56%` | `9.01%` | **`9.54%`** | `24.59%` | **`0.49`** | **`-33.59%`** | **`9.95%`** | **`0.69`** | `-30.22%` |

- **核心实证洞察**：
  1. 真正带来跃迁的是**加入 `std(turnover_60)` 与 `MAX_20` 剔除高关注度彩票股**（多空年化 `5.67% → 9.75%`，夏普 `0.43 → 0.68`，G1–G5 单调性完全修复）；
  2. 额外剔除涨停日收益带来边际稳步增厚（多空 `9.75% → 9.95%`，G5 最大回撤 `-34.11% → -33.59%`），但幅度远小于第一步路径过滤；
  3. **强周期失效警示**：2017–2018 年高质量动量在“大盘蓝筹抱团/熊市杀估值”阶段连续跑输中证 500 基准，印证有限套利与短期职业风险，实践中需与**价值/红利因子负相关互补配置**。

---

## 4. 逐行代码审计（4 项工程缺陷）

1. **1 日窗口错配 / 含当日收盘价（Cell 22 `improve_momentum_factor`）**：基础版 `momentum_factor`（Cell 10）严格写 `close_df = data['close'].iloc[:-1]` 排除调仓日当日；但改进版 Cell 22 仅对 `pct_df` 和 `turnover` 做了 `.iloc[1:-1]`，却把 `ret = close_df.iloc[-1] / close_df.iloc[0] - 1` 写成了包含 `watch_date` 当日收盘价的 61 日收益，与 `std_df`/`ID`/`MAX` 错位 1 天！
2. **基准收益率错位 1 个月 + IR 未年化（Cell 4 & Cells 14/24/31）**：`benchmark['close'].pct_change().fillna(0)` 计算的是滞后月收益，与 `G1..G5` 索引上的下月前瞻收益 `next_ret` 错位 1 期，导致输出表中的 `IR`（亦漏乘 $\sqrt{12}$）和 `Alpha` 全部失真；同时 Cell 15 文字误称基准为“沪深 300”（实为 `000905.XSHG` 中证 500）。
3. **涨停过滤未同步清洗波动率与索引风险（Cell 29 `delh_momentum`）**：`delh_momentum` 将收益切换为对数收益并把涨停日置零，但惩罚项 `std_df` 仍取自**未剔除涨停日**的原始 `pct_df`，且 `touch_limit_h` 内部直接跨 API 调 `get_price` 后按 `pivot(index='time')` 乘 `ret`，存在索引对齐隐患。
4. **零成本与冗余代码**：未计交易成本/滑点；Cells 22 & 29 重复编写了两行完全等价的 `rank_data = pd.concat(...)`；系数 `3000` 属于无量纲敏感的经验硬编码（若日波动 $\sigma = 0.03$ 则 $3000\sigma^2 = 2.7$，远大于 $r_{60}$，实质上使基础版因子被低波动率强主导！）。

---

## 5. 跨资产迁移与工程化建议

- **A 股股票 (`cn_equity`: `native`)**：建议将硬编码 `r_60 - 3000 * sigma^2` 改造为**无量纲风险调整动量（如夏普动量 $r_{60}/\sigma_{60}$ 或信息离散度加权收益）**，并与 `std(turnover_60)`（换手稳定度）、`MAX_20`（剔除极端彩票日）分项独立正交化测试，避免 `3000*sigma^2` 悄悄把动量变成纯低波因子。
- **商品期货截面 (`futures_commodity`: `direct`) & 股指/ETF (`futures_index` / `etf_lof`: `direct`)**：商品期货 CTA 中“低路径波动平滑趋势”（如效率比 ER / 夏普动量 / 剔除极端涨跌停单日冲高）与本框架完全同源，可将 `std(turnover)` 替换为 `std(volume/open_interest)`，将 `MAX_20` 替换为标准化单日极值收益 $\max(r_k / \sigma_{60})$，验证能否显著压降趋势动量在急涨急跌后的反转回撤。
