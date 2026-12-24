---
schema_version: '2.0'
doc_id: arxiv_2607_01550
title: 'Is Trend Still Your Friend?: A Microstructural Account of the Demise of Short-Term Trend-Following'
source_type: academic_paper
institution: CFM_Paris
institution_type: buy_side_quant
source_channel: arXiv q-fin.TR
series: arXiv Preprint
authors:
- Jutta G. Kurth
- Zoltan Eisler
- Adam Rej
- Jean-Philippe Bouchaud
report_date: '2026-07-02'
year: '2026'
publish_date: '2026-07-02'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- futures_commodity
- futures_index
- futures_treasury
- fx_crypto
applicable_assets:
- futures_commodity
- futures_index
- futures_treasury
- fx_crypto
- etf_lof
- multi_asset
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: native
  futures_index: native
  futures_treasury: native
  etf_lof: direct
  convertible_bond: not_applicable
  options: not_applicable
research_domain: microstructure_execution
strategy_tracks:
- cta_trend_momentum
- optimal_execution_tca
- hft_market_making_lob
economic_l1:
- momentum_trend
- liquidity_microstructure
economic_l2:
- ts_momentum
- spread_impact_exec
- order_flow_ofi_trade
- lob_imbalance_depth
input_freq: daily
holding_horizon: short_swing
data_tiers:
- price_daily_ohlcv
- price_intraday_1m
- l2_orderbook_snapshot
reproducibility: ready_formula
methodology:
- closed_form_formula
- time_series_signal
- statistical_econometric
- event_study
kb_status: tier1_verified
external_report_ids:
- arXiv:2607.01550
source_url: https://arxiv.org/abs/2607.01550
digest_rel_path: digests/2026/CFM_Paris/2026-07-02_arxiv_2607_01550_is_trend_still_your_friend_tick_size.md
abstract: 论文以约 100 个全球流动性期货合约（1995–2025，含 1950–2025 长史延伸与 53 个合约 5 分钟盘口/成交流数据）及 CTA 行业代理组合，系统剖析 2008/2009 年后短期趋势跟踪（EWM-5-20 夏普自 0.84±0.27 骤降至 0.12±0.24，慢速 EWM-50-200 自 0.70±0.27 降至 0.40±0.26）的结构性失效。研究在时点、量级与截面维度证伪容量约束（H1，理论冲击拖累仅 ΔSR≈-0.1，且零滞后无成本执行仍平坦）、电子化进程（H2，渐进且跨品种错位）与资产类别层面的订单流互动假说（H3），确立真正起决定作用的截面判别变量是“波动率归一化最小变动价位” ρ̄_{i,m} = mean(Ψ_i/σ_i)：2009 年后小 tick 组（ST，以股指与外汇为主）等风险夏普近乎归零（约 -0.06 至 +0.22，退化约 100%），而大 tick 组（LT，以国债利率与多数商品为主）仍稳定维持在 1.0–1.2（退化仅 0–30%），且该二分法无法由流动性分组或资产类别复现，在品种内波动率分层（LeBaron 效应）与板块内 tick 分层下均稳健成立。机理上，论文提出“自我实现冲击闭环（信号→主动流→冲击→强化信号）”：2008 年后 HFT 主导做市导致快趋势日前盘口流动性反向旋转（LT 上 Corr(Δπ^CTA, I^book) 由约 -3%/yr 跳至约 +4%/yr，ST 进一步走高），在稀疏小 tick 盘口抽离残余深度逼退 CTA，同时抽走逆向选择暴露并切断冲击强化闭环；在稠密大 tick 盘口残余深度充足故闭环幸存。论文进一步论证被动限价单执行并非出路：既承受与信号信息含量正相关的踏空机会成本，又主动放弃推升价格的自我强化冲击通道。
---

# Is Trend Still Your Friend?: A Microstructural Account of the Demise of Short-Term Trend-Following

## 1. 元数据与来源说明

- **标题**：Is Trend Still Your Friend?: A Microstructural Account of the Demise of Short-Term Trend-Following
- **作者**：Jutta G. Kurth（Econophysics Lab, Institut Louis Bachelier; LadHyX, École Polytechnique）、Zoltan Eisler（Imperial College London, Department of Mathematics）、Adam Rej（Capital Fund Management）、Jean-Philippe Bouchaud（Capital Fund Management; Econophysics Lab, Institut Louis Bachelier; Académie des Sciences）
- **机构归属**：`CFM_Paris`（`buy_side_quant`）
- **版本与日期**：`arXiv:2607.01550v1 [q-fin.TR]`，arXiv 提交日期 **2026-07-02**（首页正文落款 July 3, 2026，共 31 页）
- **来源链接**：<https://arxiv.org/abs/2607.01550>
- **核验方式**：全文 31 页提取文本逐节通读，并用视觉图像核验 Page 12（Figure 11）；重点核对 Eq. (1)–(16)、Table 1、Appendices A–F 以及文内笔误与图注勘误。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 标准化 EWM-τ-4τ 趋势信号与两类波动率缩放组合（Sec. 2, Eq. 1–4）

针对合约 $i$、交易日 $t$ 的日频结算价 $p_i(t)$ 与特征衰减时间尺度 $\tau \in \{5, 10, 20, 50\}$（单位：交易日），定义因果快慢指数均线差及其 16τ 指数加权标准差归一化信号：

$$\tilde{s}_i^\tau(t) = \langle p_i(t-1)\rangle_\tau - \langle p_i(t-1)\rangle_{4\tau}, \qquad s_i^\tau(t) = \mathrm{clip}\!\left(\frac{\tilde{s}_i^\tau(t)}{\langle\langle \tilde{s}_i^\tau(t)\rangle\rangle_{16\tau}},\,-2,\,2\right) \tag{1}$$

其中 $\langle \cdot \rangle_\tau$ 为向后因果 EWMA，$\langle\langle \cdot \rangle\rangle_\tau$ 为向后因果 EWMSTD。论文构建两类组合与行业 AUM 代理：

- **Type 1（等风险组合）**：
  $$\pi_i^\tau(t) = \frac{s_i^\tau(t)}{\sigma_i(t)}, \qquad \sigma_i(t) = \langle |p_i(t-1)-p_i(t-2)| \rangle_{16\tau} \tag{2}$$
- **Type 2（流动性加权组合）**：
  $$\pi_i^\tau(t) = \frac{s_i^\tau(t)}{\sigma_i(t)}\frac{l_i(t)}{L(t)}, \qquad l_i(t) = \langle V_i^{\mathrm{w/o\ imp}}(t-1)\sigma_i(t)\rangle_{250}, \quad L(t) = \sum_i l_i(t) \tag{3}$$
  其中 $V_i^{\mathrm{w/o\ imp}}$ 为剔除隐含撮合成交（implied trades）后的真实成交量。
- **CTA 行业代理仓位（年化目标波动率 $r_a \approx 12\%$，反推自 SG CTA Index）**：
  $$\pi_i^{\mathrm{CTA},\tau}(t) = \pi_i^\tau(t)\frac{S^{\mathrm{CTA}}(t) r_a}{\$1 \sqrt{252}} \tag{4}$$
  $S^{\mathrm{CTA}}(t)$ 取自 BarclayHedge（2025）。按此代理计算的日度参与率中位数 $\mathrm{PR}_i = |\Delta\pi_i^{\mathrm{CTA}}|/V_i^{\mathrm{w/o\ imp}} \approx 0.9\%$（与 Quantica 2022、Morgan Stanley 2025 独立估计一致，CTA 行业整体占期货成交量不足 1%）。

### 2.2 订单流不平衡指标与成交量时钟诊断（Sec. 4.3, Eq. 5; Appendix C）

基于 CFM 专有 5 分钟 bar（含 5 分钟内买/卖主动成交量 $V^{\mathrm{BIV}}, V^{\mathrm{SIV}}$ 与 bar 末买卖一档挂单量快照 $V^{\mathrm{bid}}, V^{\mathrm{ask}}$），构建日度成交量加权盘口失衡与成交失衡：

$$I_{i,t}^{\mathrm{book}} = \frac{1}{V_{i,t}}\sum_{s\in t}\frac{V_{i,s}^{\mathrm{bid}}-V_{i,s}^{\mathrm{ask}}}{V_{i,s}^{\mathrm{bid}}+V_{i,s}^{\mathrm{ask}}}V_{i,s}, \qquad I_{i,t}^{\mathrm{trade}} = \frac{1}{V_{i,t}}\sum_{s\in t}\frac{V_{i,s}^{\mathrm{BIV}}-V_{i,s}^{\mathrm{SIV}}}{V_{i,s}^{\mathrm{BIV}}+V_{i,s}^{\mathrm{SIV}}}V_{i,s} \tag{5}$$

成交量加权用于避免隔夜低流动时段稀释主交易时段信号。Appendix C 进一步按标的现货本地交易日把日内 5 分钟 bar 划为 **5 个等成交量分桶（volume bin 0–4，各占日成交 20%）**，验证了 bin 0（开盘与隔夜延续段）在所有资产类别均呈系统性离群特征（首次在学术文献中为期货 CTA 早盘集中执行 folklore 提供系统经验证据）。

### 2.3 波动率归一化最小变动价位分层（Sec. 5.1, Eq. 6–8）

对每个合约 $i$、每个月 $m$（$D_m$ 个交易日），定义因果月度 tick-to-volatility 比值并按全市场截面中位数等分：

$$\bar{\rho}_{i,m} = \frac{1}{D_m}\sum_{t=1}^{D_m}\frac{\Psi_i(t)}{\sigma_i(t)}, \qquad R_{i,m} := \operatorname{rank}_{j\in\mathcal{P}_m}(\bar{\rho}_{j,m})_i \tag{6–7}$$

$$\mathrm{Tier}_{i,m} := \begin{cases}\text{small tick (ST)}, & R_{i,m} \le \lfloor N_m/2\rfloor \\ \text{large tick (LT)}, & \text{otherwise}\end{cases} \tag{8}$$

注意此处 ST / LT 指 **tick size 分组**，而非快慢趋势（fast/slow trend）。实际样本中合约跨月切换组别的频率极低。

### 2.4 平方根冲击定律下的容量拖累估算（Appendix B, Eq. 9–16）

设 CTA 行业单日匀速执行总量 $Q$，在平方根冲击 $p(T)=p(0)+\frac{1}{\sqrt{V_d}}\int_0^T\sqrt{\dot{q}(t)}\,dt\,\sigma_d Y + \text{noise}$（$Y\approx 1$）下，总滑点 $S(Q)=\frac{2}{3}\sigma_d Y Q\sqrt{Q/V_d}$，单位冲击成本为 $\bar{S}/\sigma_d = \frac{2}{3}Y\sqrt{Q/V_d}$。代入 $Q/V_d=1\%$、日换手率 $\langle|\Delta q|\rangle/\langle|q|\rangle \approx 9\%$（EWM-5-20）、$Y=1$：

$$\Delta\mathrm{Sharpe} = -\frac{C_{\mathrm{ann}}}{\sqrt{252}R_d} = -\frac{2}{30}\times 0.09 \times \sqrt{252} \approx -0.1 \tag{16}$$

即使考虑 3–4 倍模型不确定性，亦远不足以解释夏普自 ~0.7–0.8 塌缩至 ~0 的幅度。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 数据集口径（Appendix A）

- **日频期货池（101 个主力流动性合约，1995–2025，部分延伸至 1950）**：覆盖四大类——商品（CMD）、股指（IDX）、外汇（FXR）、国债利率（YLD）。含亚洲/中国相关合约如 `FTSE CHINA A50`, `HSHARES`, `HANGSENG`, `CCRUDE OIL0`, `CIRON ORE0`, `CPALM OIL0`, `CPTA0`, `CSOYBEAN OIL0`, `CSOYMEAL0`, `CRAPESEEDM0`, `CRAPESEEDO0`。
- **日内 5 分钟 bar 子集（53 个合约，起始不晚于 2004）**：来自 CFM 专有库，含总成交量、累计主动买/卖量（BIV/SIV）及 bar 末中间价与最优买卖一档挂单量快照。
- **行业基准与电子化数据**：SG CTA Index（2000–2025）、BarclayHedge CTA AUM（2000–2025）、CME Globex 电子化成交占比（Robert Almgren, Quantitative Brokers）。

### 3.2 关键实证指标汇总（Table 1 & Figure 11）

**Table 1（全样本 EWM-τ-4τ 趋势夏普，断层前后对比，原文精确数值）**：

| 信号 | τ（日） | Sharpe 1995–2009 | Sharpe 2009–2025 | 变化方向与说明 |
|---|---:|---:|---:|---|
| EWM-5-20 | 5 | 0.84 ± 0.27 | 0.12 ± 0.24 | 断层前最快最强，断层后塌缩最深 |
| EWM-10-40 | 10 | 0.83 ± 0.27 | 0.22 ± 0.24 | 显著衰减 |
| EWM-20-80 | 20 | 0.79 ± 0.27 | 0.27 ± 0.26 | 中等衰减 |
| EWM-50-200 | 50 | 0.70 ± 0.27 | 0.40 ± 0.26 | 慢趋势相对保留，排序完全反转 |

**Tick-Size 分组对比（原文 Sec. 5.2 正文范围 + Page 12 Figure 11 图中近似读数，含 bootstrap 误差棒）**：

- **等风险组合（Type 1，原文正文归纳）**：断层前（1996–2009）ST 夏普聚在 **~0.8**、LT 聚在 **~1.4**；断层后（2009–2025）ST 塌缩至 **~0**（最快信号微负，退化 **~100%**），LT 仍保持 **1.0–1.2**（退化 **~0–30%**）。
  - *Figure 11 上图视觉近似读数（仅供量级参考，非原文表格精确值）*：LT（1996–2009）约 `1.58 / 1.41 / 1.35 / 1.10`，LT（2009–2025）约 `1.10 / 1.00 / 1.01 / 1.12`；ST（1996–2009）约 `0.82 / 0.89 / 0.89 / 0.72`，ST（2009–2025）约 `-0.06 / 0.04 / 0.09 / 0.22`（按 τ=5/10/20/50 排列）。
- **流动性加权组合（Type 2，Figure 11 下图视觉近似读数）**：LT（1996–2009）约 `0.70–0.60`，LT（2009–2025）约 `0.50` 左右；ST（2009–2025）约 `-0.16 / -0.10 / -0.03 / +0.14`。流动性与 `Ψ/σ` 的 log-log Pearson 相关为 **-0.35 ± 0.08**（Appendix E Fig. 19），但按流动性分组无法复现上述干净二分法（Fig. 10 插图与 Fig. 20）。

### 3.3 四大假说证伪与微观闭环证据

1. **H1 容量约束被证伪**：(i) 因果倒置（AUM 2012 年才进入平台、2022 年才见顶）；(ii) 2018 年后流动性大幅扩张但趋势未见修复；(iii) 平方根冲击拖累仅 ΔSR≈-0.1；(iv) **最致命反证**：零滞后、无成本当日收盘成交回测（Fig. 6）同样在 2009 年后平坦，证明退化的是**信号本身而非仅交易成本**。
2. **H2 电子化被证伪**：电子化渐进（Fig. 7）而断层突变；股指早于断层 5 年电子化，国债同样早电子化却未退化。电子化仅是把订单流集中进单一可见盘口的**必要前提**。
3. **H3 资产类别层面订单流互动不足**：尽管全样本 `Corr(Δπ^CTA, I^book)` 在 2010 年由负转正（LT 快信号自约 `-3%/yr` 跳至 `+4%/yr`，Fig. 12），`Corr(Δπ^CTA, I^trade)` 在 2015 年突变转负（反映均值回归吃单增多或趋势执行变化，系结果而非 2010 断层之因），但在资产类别维度商品发生剧烈盘口失衡反转却无 PnL 退化，国债几乎无变化亦无退化，股指反转方向相反却退化。
4. **H4 稀疏 vs 稠密盘口与自我实现冲击闭环**：
   - **机制**：2008 年后 HFT 做市替代传统库存容忍型做市商，在可预测趋势流前系统性撤单。在小 tick 稀疏盘口（Fig. 13 左），撤单摧毁残余深度，迫使 CTA 退出，切断“主动流→冲击→强化信号”闭环；同时 5 分钟收益对盘口失衡的斜率在 2011 年后几乎彻底变平（Fig. 14 左红色虚线：做市商逆向选择成本从盘口“被轧穿”迁移为趋势交易者滑点）。在大 tick 稠密盘口（Fig. 13 右），排队列租金高、残余深度充足，逆向选择负斜率持续存在（Fig. 14 左褐红线），闭环幸存。
   - **品种内双重验证**：(i) **波动率分层（Appendix D.1 Fig. 17）**：证实 LeBaron 效应（低波日贡献绝大多数收益），小 tick 合约在低波期（`Ψ/σ` 相对升高）行为趋近大 tick 合约，2009 后仍持续盈利；(ii) **收益幅度分层（Appendix D.2 Fig. 18）**：`|r_i| ≤ 1σ` 小幅波动日的 PnL 贡献在 1995–2025 全程近乎线性匀速累积、对 2009 断层完全免疫，断层**仅发生在大幅波动日**。
   - **被动限价单无解（Sec. 6.4）**：趋势策略挂限价单不仅在预测正确时踏空（仅在价格反向跌穿时成交，信息越强机会成本越大），更因放弃主动成交（`I^trade`）而从执行端直接斩断自我强化闭环。

### 3.4 审计警示与原文瑕疵

- **原文缺失/笔误**：(1) Appendix D.2 正文首句误写 "lower than the 1σ-threshold ... i.e. when |r_i(t)| > 1σ_i^ann(t-1)"（符号与文字相反，按上下文大收益日为 `> 1σ`）；(2) Figure 18 图注直接复制粘贴了 Figure 17 的波动率分层描述（实际为收益幅度分层图）；(3) Appendix B Eq. (15) 存在 `Sec. ??` 未解析交叉引用，且全样本未报告净夏普（表 1 均基于毛收益或零滞后对照，交易成本仅在 Appendix B 估算量级）；(4) 原文仅报告 Sharpe 误差棒与文字范围，未给出 Table 1 对应的 tick-tier 精确数值表。
- **样本选择与外推边界**：101 个合约本身均属流动性较高的主流合约，未涵盖低于 HFT 参与阈值的冷门品种；此外论文未直接观测 HFT 持仓与真实 CTA 日内成交分布，因果链条仍待券商/交易所逐笔账户数据验证。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Futures（期货 CTA / 股指 / 商品 / 国债）** | `native` | 日频趋势信号 `EWM-τ-4τ` 与月度分层 `ρ̄_{i,m}` **可直接用于日频/分钟 CTA**（仅需日频收盘/结算价与交易所最小变动价位 `tick_size`）；`I^book` 盘口失衡诊断可用国内 **500ms 五档快照近似**（取最优买卖一档挂单量聚合至 5 分钟 bar）；`I^trade` 主动买卖量依赖成交方向识别（国内期货无逐笔委托，500ms 快照可按 tick rule / Lee-Ready 近似，存在误差但无需 L3 MBO）。 | **一级优先级落地**：(1) 在国内期货CTA容量评估与风险预算分配中，必须用 **tick-to-volatility 比值 `Ψ/σ`**（而非单纯资产类别或成交额）作为核心分层维度，重点区分高 `Ψ/σ`（大 tick，如螺纹、豆粕、国债等低波密盘口合约）与低 `Ψ/σ`（小 tick，如部分高波股指/贵金属/能化远月合约）；(2) 对快趋势（τ=5–20）严格防范高波阶段在稀疏盘口激进扫单，**禁止盲目将短周期趋势全改为被动挂单**（警惕踏空成本）；(3) 将 LeBaron 低波过滤与板块内 `Ψ/σ` 连续回归纳入组合仓位调节器；(4) 关注中国期货商品池 `CSOYMEAL0 / CIRON ORE0 / CPTA0 / CCRUDE OIL0` 等已纳入作者样本。 |
| **hft_maker（高频做市）** | `direct` | 原文 Figure 14 的 5 分钟收益-盘口失衡曲线与 `Corr(Δπ^CTA, I^book)` 监测框架可直接迁移；微秒级实时撤单响应需 L3/逐笔盘口支持，**500ms 五档快照可做中频近似监控**。 | 逆向印证做市商生存法则：在小 tick 稀疏盘口面对可预测机构单边流（CTA 早盘 volume bin 0 集中调仓期），必须主动拉宽价差或撤离挂单量以规避逆向选择；在大 tick 稠密盘口（队列租金高），可容忍一定程度的趋势流逆向选择并继续收割买卖价差。 |
| **Ashare_LFT（A 股低频/多因子）** | `adapt_needed` | 仅需日频 OHLCV 与最小变动价位 `0.01 元`（需按股价倒数/日内波动率计算 `0.01 / σ_i`），**无数据障碍**。 | A 股存在 T+1 与涨跌停制度，且最小变动价位固定 0.01 元，低价股天然呈大 tick（高 `0.01/σ_i`）、高价股天然呈小 tick（低 `0.01/σ_i`）。可检验“低价大 tick 股票是否保留更强日频趋势/动量、高价小 tick 股票动量是否更易被量化做市与日内 T+0 资金反杀”，亦可直接用于 ETF（最小变动价位 `0.001 元`）短周期趋势分层筛选。 |
