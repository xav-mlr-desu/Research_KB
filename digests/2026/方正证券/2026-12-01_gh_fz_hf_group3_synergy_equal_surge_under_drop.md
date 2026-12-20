---
schema_version: '2.0'
doc_id: gh_fz_hf_group3_synergy_equal_surge_under_drop
title: 方正证券高频量价因子复现（三）：协同效应、一视同仁、激流勇进、暗流涌动、滴水穿石（含部分复现警示）
source_type: broker_pdf
institution: 方正证券
institution_type: sellside_broker
source_channel: SellSide-Multifactor-Replication (GitHub)
series: 多因子选股系列研究（之十六、十八、十九、二十三、二十四，2024-03~2025-12）
authors:
- 曹春晓
report_date: '2025-12-17'
year: '2025'
publish_date: '2026-12-01'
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
- futures_treasury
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
- index_enhancement
- cta_trend_momentum
- signal_processing_timing
economic_l1:
- network_graph_alt
- liquidity_microstructure
- behavioral_crowding
- order_flow_positioning
economic_l2:
- similarity_pattern
- smart_money_cutting
- herding_attention_noise
- order_flow_ofi_trade
- turnover_amihud_illiq
input_freq: intraday_1m
holding_horizon: medium_swing
data_tiers:
- price_intraday_1m
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- cross_sectional_sorting
- statistical_econometric
- signal_processing
kb_status: tier1_verified
external_report_ids: []
source_url: https://github.com/jianglang740/SellSide-Multifactor-Replication
digest_rel_path: digests/2026/方正证券/2026-12-01_gh_fz_hf_group3_synergy_equal_surge_under_drop.md
abstract: 对 SellSide-Multifactor-Replication 仓库独立复现的方正证券曹春晓团队《多因子选股系列研究》之·十六至之·二十四共 5 个高频量价因子（协同效应、一视同仁、激流勇进、暗流涌动、滴水穿石）进行核验与风险标定。在 2021-01-01~2026-01-01 全 A（含北交所、未做行业/市值中性化）月度调仓下，2 个完整复现：滴水穿石（纯成交量 rFFT 频谱节奏）Rank IC +12.85%（研报低频化 +10.87%、主表 +8.69%）、多空年化 +34.94%、单调性 +0.988；一视同仁（Box-Cox 双侧对称公平度）Rank IC -7.05%（研报 -7.39%）。3 个为 ⚠️ 部分复现：协同效应（协同价差复现 -10.07%，但成交量协同符号相反 +3.30% vs -6.82%，拖累合成至 -4.67%）、激流勇进（IC 复现 +7.57%，但十分组呈倒 U 形、Q10-Q1 月均仅 +0.24%、年化约 0.2%、胜率 49.1% 多空失效）、暗流涌动（熵值月均复现 -5.91%，但流动性弹性失效 -1.90% vs -7.14%，合成 -3.61%）。本文明确区分可用强信号与失效子腿，并重点评估滴水穿石频谱因子向期货 CTA 与高频执行拆单识别的迁移。
---

# 方正证券高频量价因子复现（三）：协同效应、一视同仁、激流勇进、暗流涌动、滴水穿石（含部分复现警示）

## 1. 元数据与来源说明

| 字段 | 内容 |
| --- | --- |
| 标题 | 方正证券高频量价因子复现（三）：协同效应、一视同仁、激流勇进、暗流涌动、滴水穿石 |
| 原始作者与机构 | 方正证券研究所 曹春晓（S1220522030005） |
| 复现仓库来源 | [jianglang740/SellSide-Multifactor-Replication](https://github.com/jianglang740/SellSide-Multifactor-Replication)（本地路径：`方正金工高频量价因子复现/因子资产/`） |
| 复现更新日期 | 2026-12-01（`report_date` 按本组最新原研报日期记 `2025-12-17`） |
| 复现样本与口径 | 2021-01-01 ~ 2026-01-01（1,212 日，60 个月末，全 A 含 `.BJ`）；月度调仓、`is_st == 0`、`listed_days >= 365`；**未做行业/市值中性化与正交化**；并列鲁棒化 10 等分；`groupby(level='ts_code').ffill()` + `close_adj` 下移 1 月无前视 |
| 代码与核验凭据 | 逐因子核查 `code/factor_build_*.py`、`文档/*.md`、`文档/*.pdf` 首页日期与 `回测结果/月度回测结果汇总.csv` |

本组涵盖的 5 篇原研报信息与复现状态警示如下：

| 序列 | 因子名 | 原研报标题 | 原发布日期 | 数据输入要求 | 复现状态与核心警示 |
| --- | --- | --- | --- | --- | --- |
| 之·十六 | 协同效应 `fct_xty` | 《日内协同股票性价比度量与“协同效应”因子构建》 | 2024-03-19 | 1min（240 档：`O/H/L/C/vol`）+ 日频昨收 | ⚠️ **部分复现**：协同价差复现（-10.07%），但**成交量协同符号相反**（+3.30% vs 研报 -6.82%） |
| 之·十八 | 一视同仁 `fct_ysrt` | 《成交量激增与骤降时刻的对称性与“一视同仁”因子构建》 | 2024-05-23 | 1min（238 档：`close`, `vol`）+ 日频 `open/close` | ✅ 复现 |
| 之·十九 | 激流勇进 `fct_jjxj` | 《个股交易放量期间的买入强度刻画与“激流勇进”因子构建》 | 2024-08-29 | 1min（238 档：`O/C/vol/amount`） | ⚠️ **部分复现（收益端）**：IC 复现（+7.57%），但**十分组呈倒 U 形，多空收益失效**（月均 +0.24%、年化约 0.2%、胜率 49.1%） |
| 之·二十三 | 暗流涌动 `fct_anliu` | 《个股日内成交量分布特征与日内流动性弹性刻画》 | 2025-08-27 | 1min（240 档：`O/H/L/vol`）+ 日频 `open` | ⚠️ **部分复现**：熵值月均复现（-5.91%），但**流动性弹性失效**（-1.90% vs 研报 -7.14%） |
| 之·二十四 | 滴水穿石 `fct_dscs` | 《个股日内成交量周期性节奏刻画与“滴水穿石”因子构建》 | 2025-12-17 | 1min（**纯 `vol`**，236 根 rFFT） | ✅ 复现（全系列 Rank IC 与多空最强之一） |

> **口径警示**：仓库主结果均为**未做行业/市值中性化、全 A 含北交所**的 2021–2025 月度口径，`ICIR` 为未年化月频值（乘 $\sqrt{12}$ 可近似对标研报年化 ICIR）。对于本组 3 个 `⚠️ 部分复现` 因子，实盘严禁直接照搬原合成公式，须拆分有效子腿并独立复核失效原因。

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 协同效应（之·十六，`fct_xty`）—— ⚠️ 部分复现（成交量协同符号相反）

- **子因子 A：成交量协同 `fct_vs`（⚠️ 符号相反，待复核）**
  - 每分钟 $t$（位置 4..236）取 20 个价格（$t-4..t$ 的 `O/H/L/C`）均值 $\mu$ 与标准差 $\sigma$，定义状态：高于 $\mu+\sigma$ 记 $+1$，低于 $\mu-\sigma$ 记 $-1$，轨内记 $0$（退化窗口 `max == min` 置 `sd = 0`）。
  - 仓内当前实现使用分钟成交量占**全市场该分钟成交量合计**之比 $s_{k,c} = v_{k,c} / V_{k,\text{mkt}}$；协同成交量 $co_{k,c} = \sum_{j\ne c,\ \text{state}_j=\text{state}_c} s_{k,j}$；`Daily_vs` 为当日 $s$ 与 $co$ 的 Pearson 相关系数（有效分钟 $\ge 10$）。
  - **⚠️ 失效归因**：`fct_vs_mean` 为 **+5.03%**、`fct_vs` 为 **+3.30%**（研报 -4.86% / -6.82%，**符号相反**）。仓库作者明确记录：最可能原因是分母误用了“全市场该分钟成交量合计”（开尾盘剧烈波动导致共同分母主导相关性），研报口径更可能是“个股当日成交量”（待重跑 35 分钟验证）。而 `fct_vs_std` 仍为负向（-3.09%，ICIR -0.687）。
- **子因子 B：协同价差 `fct_ps`（✅ 高质量复现）**
  - 每分钟（位置 6..239）构造三个符号：$s_1 = \operatorname{sign}(C_t/C_{t-1}-1)$；$s_2 = \operatorname{sign}(r_t - r5_{t-5..t-1})$；$s_3 = \operatorname{sign}(v_t - \overline{v}_{t-5..t-1})$；符号为零依次用 $\operatorname{sign}(C_t - \overline{C}_{t-5..t-1})$、$\operatorname{sign}(C_t - C_{\text{prev day}})$ 回退。
  - 两只股票任一分钟三项至少一项相同记 1 次协同，全日累加（工程上用 9 次 one-hot 矩阵乘筛出 60 候选后逐分钟精确并集重算）；取协同次数最多的 **30 只**，`Daily_ps` $= r_i - \operatorname{mean}(r_{30})$（未复权当日收益）。
  - 月度层均取 20 日 $(\text{mean}_{20}+\text{std}_{20})/2$，`fct_xty` $= 0.5\cdot z(\text{fct\_vs}) + 0.5\cdot z(\text{fct\_ps})$。
- **验证结果**：
  - `fct_ps` 复现成功：月均 -5.36%（研报 -5.64%）、月稳 **-9.43%**（研报 -9.23%）、合成 **-10.07%**（研报 -9.36%），Q1-Q10 多空年化 **+17.18%**，Q1 年化 +19.21%。
  - `fct_xty` 因被 `fct_vs` 拖累，Rank IC 降至 **-4.67%**（研报 -10.76%），ICIR **-0.447**，Q1-Q10 多空年化 +12.31%，月胜率 61.4%，最大回撤 -32.10%。

### 2.2 一视同仁（之·十八，`fct_ysrt`）—— ✅ 复现

- **核心逻辑**：理性市场应对成交量**激增**与**骤降**做出大致对称的价格反应。两者反应幅度差异（公平度）越大，说明当天涨跌受注意力分配失衡放大越多，后续越易回落（负向因子）。
- **分钟层正量序列与 Box-Cox**（09:32–14:59 共 238 根）：
  - 剔除 $V=0$ 分钟压缩成正量序列 $x_1, \dots, x_K$，逐股逐日通过极大似然剖面（41 点网格 + 两级抛物线精化；SSE 须先去均值防灾难性抵消）估计 $\lambda$，作 Box-Cox 变换 $y^{(\lambda)}_k = (x_k^\lambda - 1)/\lambda$（$\lambda = 0$ 时取 $\ln x_k$）。
  - **实证修正研报陈述**：2021-03 实测不做 Box-Cox 时骤降侧齐全率也有 99.75%；Box-Cox 真正作用是将单侧平均事件数由 **18 个提升至 33 个**，提高公平度估计密度。
  - 变换差分 $\Delta V^*_k = y^{(\lambda)}_k - y^{(\lambda)}_{k-1}$，还原至真实分钟位置 $p_k$：$> \mu + \sigma$ 为正态激增时刻，$< \mu - \sigma$ 为正态骤降时刻（两侧齐全才计算）。
- **公平度与日公平收益率**：
  $$\text{Fair}^{\text{vol}}_d = \left|\overline{\sigma}_{\text{耀眼 5m}} - \overline{\sigma}_{\text{黯淡 5m}}\right|, \quad \text{Fair}^{\text{ret}}_d = \left|\overline{r}_{\text{激增}} - \overline{r}_{\text{骤降}}\right|$$
  $$\text{Daily\_volfair}_d = \left(\frac{C_d}{O_d}-1\right) \cdot \text{Fair}^{\text{vol}}_d, \quad \text{Daily\_retfair}_d = \left(\frac{C_d}{O_d}-1\right) \cdot \text{Fair}^{\text{ret}}_d$$
- **月度合成**（20 日均值，无需 z 标准化）：
  $$\text{fct\_ysrt} = \frac{\operatorname{mean}_{20}(\text{Daily\_volfair}) + \operatorname{mean}_{20}(\text{Daily\_retfair})}{2}$$
- **验证结果**：`fct_ysrt` Rank IC **-7.05%**（研报 -7.39%），ICIR **-0.696**（年化 -2.41），Q1 月均 1.42%、Q10 月均 0.17%，Q1-Q10 多空年化 **+14.85%**（研报 +31.36%），夏普 1.065，月胜率 **70.2%**，Q1 年化 +14.43%、最大回撤 -28.05%。子因子：`fct_volfair` -7.24%（研报 -7.27%）、`fct_retfair` -6.47%（研报 -6.62%）。两子因子月度 IC 相关 0.918（高度冗余），导致合成略低于 `fct_volfair` 且区分度主要集中在 Q10 尾部剔除端。

### 2.3 激流勇进（之·十九，`fct_jjxj`）—— ⚠️ 部分复现（多空收益失效）

- **核心逻辑**：放量下跌时若“金额份额 - 成交量份额”为正，说明买方愿意溢价逆势接货，后续反转概率更高（正向因子）。
- **日内状态与买入强度**（09:32–14:59 共 238 根，状态判定位于位置 6..237 共 232 根）：
  - 邻域成交量 $V5_k = \sum_{j=k-4}^{k} v_j$；放量 $\iff V5_k > V5_{k-1}$；上涨（默认 `close`）$\iff C_k/C_{k-4}-1 > 0$（敏感性 `open` 口径用 $C_k/O_{k-4}-1 > 0$）。
  - 放量下跌集合 $\mathcal{S}$ 的买入强度：
    $$\text{Daily\_jjxj}_d = \frac{\sum_{k \in \mathcal{S}} a_k}{\sum_{k \in \mathcal{K}} a_k} - \frac{\sum_{k \in \mathcal{S}} v_k}{\sum_{k \in \mathcal{K}} v_k}, \quad \text{fct\_jjxj} = \operatorname{mean}_{20}(\text{Daily\_jjxj})$$
- **验证与 ⚠️ 收益端失效警示**：
  - Rank IC **+7.57%**（研报 +8.00%），ICIR **+0.459**（年化 +1.59，研报 +4.30），5 年全部为正（+4.53%~+10.96%）。
  - **⚠️ 收益端不复制**：十分组呈现明显**倒 U 形**——Q1~Q10 月均收益依次为 +1.10 / +1.03 / +1.27 / +1.30 / +1.56 / +1.56 / +1.52 / **+1.64 (Q8)** / +1.40 / +1.26%（秩相关仅 +0.491）。框架 `Q10-Q1` 月均仅 **+0.238%**（标准差 6.69%，t 值 0.27），多空年化仅 **+0.17%**（研报 +38.94%）、夏普 0.008、月胜率 **49.1%**（研报 89.13%）。
  - 风格暴露与口径敏感性：与 60 日波动（-0.649）、非流动性（-0.637）、换手（-0.582）高度负相关；`open` 实体口径 IC 仅略升 +0.28pp（+8.04% vs 同口径 +7.76%）。市值+行业中性化诊断后 IC +6.74%，年化 ICIR 升至 +2.14（研报中性化后 +1.56）。结论：可用作多因子打分辅助项，**不可直接用作十分组多空对冲策略**。

### 2.4 暗流涌动（之·二十三，`fct_anliu`）—— ⚠️ 部分复现（流动性弹性失效）

- **子因子 A：成交量熵值 `fct_ent`（✅ 月均复现）**
  - 240 根 bar（09:31–15:00）算相对成交量 $r_{k,c} = v_{k,c} / V_{k,\text{mkt}}$，上午/下午各切 24 段（不跨午休）共 48 个 5 分钟段，求占比 $p_g$ 的香农熵 $H = -\sum_{g=1}^{48} p_g \ln p_g$；日度截面均值距离化 $\text{Daily\_ent} = |H - \overline{H}|$。
  - `fct_ent_mean` Rank IC **-5.91%**（接近研报合成 **-5.72%**），ICIR **-0.769**，十分组秩相关 **-0.927**，Q1-Q10 多空年化 +8.77%，月胜率 73.7%；但 `fct_ent_std` 仅 -1.58%（2021/2023 翻正），拖累 `fct_ent` 至 -4.18%。
- **子因子 B：日内流动性弹性 `fct_elas`（⚠️ 严重失效）**
  - 09:32–14:59 共 238 根。激增时刻 $v_k > 2 \cdot \operatorname{mean}(v_{k-5..k-1})$（主口径）；分钟幅度 $\text{amp}_k = (H_k - L_k)/O_{\text{day}}$；弹性 $\text{elas} = 1 - \overline{\text{amp}}_{\text{激增}}/\overline{\text{amp}}_{\text{普通}}$；日度截面距离化 $\text{Daily\_elas} = |\text{elas} - \overline{\text{elas}}|$。
  - **⚠️ 失效验证**：`fct_elas` Rank IC 仅 **-1.90%**（研报 **-7.14%**，相差 >5pp），月均 -1.29%、月稳 -2.59%。文档 §7.1 测试三种替代口径——将激增阈值放宽至 $1\times \overline{v}_5$（-2.63%）、改用分钟开盘价分母（-2.03%）——**全部无法复现**，推断主因系 2021–2025 量化流动性结构变化压平了价格冲击敏感度差异。
- **合成与罕见正交化效应**：
  - `fct_anliu` $= 0.5\cdot z(\text{fct\_ent}) + 0.5\cdot z(\text{fct\_elas})$，Rank IC **-3.61%**（研报 -7.65%），ICIR **-0.550**，Q1-Q10 年化 +4.82%，月胜率 64.9%。
  - 全系列**风格相关性最低**（所有 $|\rho| < 0.22$：市值 -0.091、换手 +0.158、波动 +0.146、非流动性 +0.200）；市值+行业正交化诊断后 IC **反而升高**（-3.78% $\to$ **-5.33%**，年化 ICIR -1.41 $\to$ -2.24），印证风格噪声污染了弹性腿。

### 2.5 滴水穿石（之·二十四，`fct_dscs`）—— ✅ 复现（纯成交量频谱冠军）

- **核心逻辑**：区别于一次性脉冲（完整潮汐），机构算法拆单/分批建仓会在分钟成交量上留下 **2–5 分钟周期性节奏**。用实傅里叶变换（rFFT）提取该频带功率占比，占比越高预示持续性耐心交易与更优未来收益（正向因子）。**纯成交量因子，完全不依赖价格、成交额与复权。**
- **精确计算流程**（09:32–14:57 共 $N = 236$ 根分钟成交量 $v_k$）：
  1. **IQR 去脉冲**（默认 $k_{\text{IQR}} = 3.0$；敏感性 $1.5$）：$v'_k = \operatorname{clip}(v_k, m - k_{\text{IQR}}\cdot\text{IQR}, m + k_{\text{IQR}}\cdot\text{IQR})$。
  2. **去均值 + Hann 窗**：$y_k = (v'_k - \overline{v'})\cdot w_k$，$w_k = \text{Hann}(236)$。
  3. **rFFT 功率谱**：$X_f = \operatorname{rFFT}(y)$，$P_f = |X_f|^2$（$f = 0, \dots, 118$）。
  4. **目标频带能量占比**：周期 $T \in [2, 5]$ 分钟对应频率 $[0.2, 0.5]$ cycles/min，即 $N=236$ 下频点 $k \in [48, 118]$（共 71 个频点；分母排除直流项 $k=0$）：
     $$\text{Daily\_dscs}_d = \frac{\sum_{k=48}^{118} P_k}{\sum_{k=1}^{118} P_k} \in [0, 1], \quad \text{fct\_dscs} = \operatorname{mean}_{20}(\text{Daily\_dscs})$$
- **验证结果**：
  - `fct_dscs` Rank IC **+12.85%**（对标研报低频化版 **+10.87%**；研报主表月末日频值 +8.69%），ICIR **+0.878**（年化 +3.04，研报低频化 +4.20），Q1 月均 -0.55%、Q10 月均 +2.11%，**十分组秩相关 +0.988**（15 因子正向最优单调），Q10-Q1 多空年化 **+34.94%**（研报 +37.61%），夏普 **1.91**，月胜率 **78.9%**（研报 82.47%），Q10 年化 **+25.85%**、最大回撤 -23.90%。
  - 分年度 5 年全部强正：+15.83% / +13.73% / +15.72% / +6.85% / +11.32%。IQR 倍数 1.5 敏感性 +12.98%，剔除北交所 +13.00%。
  - **风格与正交化诊断**：与非流动性（-0.630）、换手（-0.586）、波动（-0.578）、市值（-0.298）负相关（拆单更多出现在大市值高流动股票）；市值+行业正交化后 IC 仍高达 **+9.48%**（研报纯净版 +4.98%），IC 标准差由 0.1476 降至 0.1011，年化 ICIR 升至 **+3.24**，证明纯频域节奏包含极强的独立 alpha。

### 2.6 本组核心结果汇总表（2021-01 ~ 2026-01 月度未中性化）

| 因子列 | 方向 | Rank IC（本复现） | Rank IC（研报） | ICIR（月） | Q1 月均 | Q10 月均 | 有效方向多空年化 | 月胜率 | 目标组年化 | 目标组最大回撤 | 复现状态 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `fct_xty`（协同效应） | -1 | -4.67% | -10.76% | -0.447 | +1.36% | +0.38% | +12.31% | 61.4% | +14.25% | -32.10% | ⚠️ 部分（`vs` 反向） |
| `fct_ysrt`（一视同仁） | -1 | -7.05% | -7.39% | -0.696 | +1.42% | +0.17% | +14.85% | 70.2% | +14.43% | -28.05% | ✅ 复现 |
| `fct_jjxj`（激流勇进） | +1 | +7.57% | +8.00% | +0.459 | +1.04% | +1.28% | +0.17% | 49.1% | +14.90% | -15.96% | ⚠️ 部分（多空失效） |
| `fct_anliu`（暗流涌动） | -1 | -3.61% | -7.65% | -0.550 | +1.87% | +1.53% | +4.82% | 64.9% | +21.90% | -22.42% | ⚠️ 部分（`elas` 失效） |
| `fct_dscs`（滴水穿石） | +1 | +12.85% | +10.87%\* | +0.878 | -0.55% | +2.11% | +34.94% | 78.9% | +25.85% | -23.90% | ✅ 复现 |

\* 滴水穿石对标研报“低频化（移动平滑）”版 +10.87%；研报主表月末单日值版为 +8.69%。

---

## 3. 多资产迁移与落地评估

### 3.1 A 股低频 / 中频（`Ashare_LFT`）

- **中性化警示与分层取舍**：全组主回测**未做行业/市值中性化**且包含北交所 `.BJ`。强烈建议按下列优先级筛选落地：
  - **直接入池（高确定性）**：① **`fct_dscs`（滴水穿石）**：正交化后仍具 +9.48% IC、+3.24 年化 ICIR，纯成交量低成本构建；② **`fct_ps`（协同效应之协同价差子因子）**：独立复现 -10.07%（`fct_ps_std` -9.43%）；③ **`fct_ysrt`（或更简化的 `fct_volfair` -7.24%）**。
  - **提取单腿（舍弃失效腿）**：④ **暗流涌动仅取 `fct_ent_mean`**（-5.91%, 单调性 -0.927, 低风格暴露），放弃 `fct_elas` 与 `fct_ent_std`；⑤ **协同效应放弃当前 `fct_vs`**，待将其分母改回个股当日成交量并重跑验证后再决定是否合入。
  - **审慎降权**：⑥ **激流勇进 `fct_jjxj`** 仅适合作为非线性机器学习/打分模型的辅助特征，严禁单因子直接做头尾十分组多空。

### 3.2 商品期货 / 股指期货 / 国债期货（`Futures`）

本组 5 个因子均仅使用 1 分钟 OHLCV/amount，**零 L3 依赖**。其中 **`滴水穿石`** 更是跨资产迁移的“黄金级”信号：

- **可直接用于分钟/日频 CTA**：
  - **滴水穿石（`fct_dscs`，强烈推荐）**：纯成交量序列频谱分析，免价格、免复权、免全市场截面！在活跃商品期货（如螺纹钢、铁矿石、原油、铜、沪金）、股指期货（IF/IH/IC/IM）与国债期货（TF/T/TL）主力合约上，均可直接抽取连续交易分钟成交量做 IQR(3×) + Hann + rFFT，度量 2–5 分钟（或按品种微观节拍调整为 3–10 分钟）频带能量占比。机构/CTA 算法 TWAP/冰山单的周期性拆单痕迹在期货中同样普遍存在，可同时作为**多空方向过滤**或**日内趋势持续性温度计**。
  - **一视同仁（`fct_volfair` / `fct_retfair`）**：单品种 Box-Cox + 双侧 $\pm 1\sigma$ 公平度不依赖截面，可直接用于期货主力合约衡量“放量与缩量冲击的对称度”。
  - **暗流涌动之熵值（`fct_ent_mean`）**：在期货端将分母改为“该合约自身历史同时段平均成交量”（相对时间剖面熵）或板块内成交量占比，可刻画日内交易是否被突发消息打乱节奏。
  - **协同价差（`fct_ps`）**：适合 40~60 个活跃商品期货截面或股指/黑色/能化板块内寻找“同频联动组”计算相对超额，捕捉领涨过热回归。
  - **激流勇进（`fct_jjxj`）**：在商品期货上可测试“放量下跌时的成交均价相对 VWAP 溢价”，但鉴于股票端多空倒 U 形失效，期货端需严格做 OOS 分位单调性验证。
- **国债期货（`adapt_needed`）**：优先迁移单品种频谱 **`fct_dscs`** 与 **`fct_volfair`**，捕捉央行公开市场操作/大行配置盘的定频拆单节奏。
- **可用 500ms 五档快照近似替代 L3**：本组无需 L3；若升频至 500ms 快照，可将 **`fct_dscs` 的 rFFT 窗口**直接映射到 500ms 成交量或盘口净增减量序列，侦测秒级/亚秒级 TWAP 执行算法的精准周期（例如 5s、10s、30s、60s 尖峰频率）。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市 / 执行（`hft_maker`）

- **状态变量映射**：
  - **滴水穿石 rFFT 功率谱**：是执行端与做市端极具价值的**对手方算法侦测器（Algo / TWAP Footprint Detector）**。在滚动 10~30 分钟的秒/分成交量或主动买量上做 rFFT，若某离散频点出现异常尖峰（高 SNR），预示市场存在固定周期 TWAP/拆单大户：做市商可沿订单流方向单边倾斜库存报价（Skew）减少逆向被吃；执行算法则应主动**加入随机抖动（Jitter）**以隐藏自身周期特征。
  - **一视同仁公平度**：实时追踪“放量冲量 vs 缩量冲量”的波动/收益不对称度，识别当前盘口对单边冲击是否过敏感。
  - **暗流涌动 `Daily_ent`**：监控日内各 5 分钟桶成交分布是否突现局部脉冲尖峰（熵骤降），用于动态调整挂单量与撤单频率。

### 3.4 可直接落地的候选因子 / 信号表达式清单

1. **滴水穿石（纯量频谱核心推荐）**：`dscs = mean20(sum(P_rfft[48:119]) / sum(P_rfft[1:119]))`，输入经 `median±3*IQR` 限幅、去均值并乘 `Hann(236)` 的 1 分钟成交量（正向）
2. **协同价差（剔除反向 `vs` 腿后）**：`ps = 0.5 * (mean20(r_i - mean(r_top30_synergy)) + std20(r_i - mean(r_top30_synergy)))`（负向）
3. **一视同仁（双侧 Box-Cox 公平度）**：`ysrt = 0.5 * (mean20(ret_day * abs(mean_vol_surge - mean_vol_drop)) + mean20(ret_day * abs(mean_ret_surge - mean_ret_drop)))`（负向）
4. **暗流涌动（仅保留熵值月均有效腿）**：`ent_mean = mean20(abs(H_48bin - cs_mean(H_48bin)))`（负向；弃用 `fct_elas` 与 `fct_ent_std`）
5. **激流勇进（⚠️ 仅作辅助特征，勿直接多空）**：`jjxj = mean20(sum_down_surge(amt)/sum(amt) - sum_down_surge(vol)/sum(vol))`（正向，倒 U 分层警告）
