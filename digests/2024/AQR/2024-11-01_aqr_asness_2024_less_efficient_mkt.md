---
schema_version: '2.0'
doc_id: aqr_asness_2024_less_efficient_mkt
title: The Less-Efficient-Market Hypothesis
source_type: academic_paper
institution: AQR
institution_type: buy_side_quant
source_channel: The Journal of Portfolio Management (50th Anniversary 2024)
series: JPM Vol. 51 No. 1 / Cliff's Perspectives
authors:
- Clifford Asness
report_date: '2024-11-01'
year: '2024'
publish_date: '2024-11-01'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- equity
applicable_assets:
- equity
- etf_lof
- futures_index
- fund_public_private
- multi_asset
migration_matrix:
  cn_equity: direct
  futures_commodity: not_applicable
  futures_index: adapt_needed
  futures_treasury: not_applicable
  etf_lof: direct
  convertible_bond: not_applicable
  options: not_applicable
research_domain: timing_regime
strategy_tracks:
- cs_multifactor
- quant_fundamental
- crowding_sentiment_timing
economic_l1:
- valuation_carry_term
- behavioral_crowding
- fundamental_quality_growth
economic_l2:
- equity_valuation_ep_bp
- crowding_bubble_risk
- herding_attention_noise
- profitability_quality
input_freq: monthly_quarterly
holding_horizon: long_term
data_tiers:
- price_daily_ohlcv
- fundamental_pit
reproducibility: needs_feature_eng
methodology:
- statistical_econometric
- cross_sectional_sorting
kb_status: tier1_verified
external_report_ids:
- AQR:ASNESS_2024_LESS_EFFICIENT
source_url: https://www.aqr.com/Insights/Perspectives/The-Less-Efficient-Market-Hypothesis
digest_rel_path: digests/2024/AQR/2024-11-01_aqr_asness_2024_less_efficient_mkt.md
abstract: Clifford Asness 在 JPM 50 周年特刊发表的标志性长文，提出“更低效率市场假说”（Less-Efficient-Market Hypothesis）：过去 30 余年（1990 年至今）美股截面相对定价效率并未提升反而下降，核心证据是估值价差（Value Spread）的极端幅度与持续时间双双突破历史——Fama-French 大盘 P/B 价差（1950–2024）由过去 50 年常态 3×–6× 飙升至 1999–2000 与 2019–2020 约 10× 峰值；AQR 行业中性五因子综合估值价差（B/P、C/P、Trailing E/P、Forward E/P、S/EV）的 Z-score 亦分别突破 +2.5 与 +3.2。且价差高于扩张窗口历史中位数的持续时间从 1976 年的 6 年、1999–2000 的 5 年延长至当前的 10 年。文章区分“信息反映速度”与“定价准确性”，并逐一检验三大成因假说：（1）被动指数化加剧价格无弹性与“鲨鱼退出”效应（有一定影响但不足以主导）；（2）长期超低利率诱发非理性投机（仅解释 2019–2020 而未解释 1999–2000，二中一）；（3）社交媒体+游戏化零佣金 24/7 交易摧毁“群体智慧”独立性并放大羊群效应（作者认为最具解释力）。最后批判机构资金逃向私募股权/信贷进行“波动率漂白（volatility laundering）”（将非流动性劣势扭曲为特征，使溢价转为折价），提出在低效率市场坚持理性投资的五项实操准则，并强调 6–12 个月动量与 3–5 年反转的期限错配纪律。
---

# The Less-Efficient-Market Hypothesis

## 1. 元数据与来源说明

- **标题**：The Less-Efficient-Market Hypothesis
- **作者**：Clifford Asness（Managing Principal, AQR Capital Management）
- **机构归属**：`AQR`（`buy_side_quant`）
- **出版与日期**：PDF 为 *The Journal of Portfolio Management* 50th Anniversary 2024，Vol. 51, No. 1，封面印刷 **NOVEMBER 2024**（共 24 页，正文 p.1–22，PDF `creationDate: 2024-10-17`、`modDate: 2024-11-08`，RequestID `391312`；AQR 官网 Perspectives 首发提示日期为 `2024-09-03`）。
- **来源链接**：<https://www.aqr.com/Insights/Perspectives/The-Less-Efficient-Market-Hypothesis>
- **核验方式**：全文 24 页提取文本完整通读，并视觉核验 Page 7（Exhibit 1）、Page 9（Exhibit 2）及 Page 10（Exhibit 3）三幅核心估值价差曲线图。

## 2. 核心框架、度量口径与假说论证

### 2.1 两类估值价差（Value Spread）度量口径（Sec. "EVIDENCE"）

作者声明本文聚焦股票截面**相对定价效率**（而非全市场绝对估值水平），并以两套价值价差序列作为核心代理指标：

1. **学术经典 Fama-French P/B 价值价差（Exhibit 1，1950–2024）**：
   取 Ken French 数据库大盘股 $3 \times 2$ 分组（按 P/B × 市值），计算最贵 30% 与最便宜 30% 的市净率之比：
   $$\mathrm{VS}_t^{\mathrm{FF}} = \frac{(\mathrm{P/B})^{\mathrm{Expensive\ 30\%}}_t}{(\mathrm{P/B})^{\mathrm{Cheap\ 30\%}}_t}$$
2. **业界实战五因子行业中性综合价值价差（Exhibit 2，1981–2024）**：
   选取 5 项估值指标——（1）B/P、（2）C/P、（3）Trailing E/P、（4）Forecasted E/P、（5）S/EV（Sales-to-Enterprise Value），分别做**行业内（intra-industry）**高/低估值比值，再对五条序列标准化（Z-score）后取平均：
   $$\mathrm{VS}_t^{\mathrm{RealLife}} = \frac{1}{5}\sum_{k=1}^{5} z\!\left(\mathrm{VS}_{k,t}^{\mathrm{intra\text{-}industry}}\right)$$
3. **极端持续期指标（Exhibit 3）**：
   计算 $\mathrm{VS}_t^{\mathrm{FF}}$ 的 **5 年移动平均**，以及自 1960 年起相对于 1950 年以来**扩张窗口历史中位数**的连续超中位数年数。

### 2.2 “速度 vs 准确性”区分与三大效率下降假说

- **速度不等于准确性（Speed vs. Accuracy）**：信息从分钟级变为纳秒级反映到股价提升了反应速度，但无助于改善中长期定价准确性。作者指出持有期 9–12 个月的中低频价值/动量组合若延迟整整 **1 周**交易，回测表现仅轻微衰减。
- **假说 #1——被动指数化（Indexing）**：市值加权指数扩张可能使价格需求弹性下降（Haddad et al., 2021）；用“鲨鱼（理性交易者） vs 鲦鱼（噪音交易者）”思维实验论证，若更多鲨鱼转向被动指数，剩余鲨鱼长期收益更大但中短期内鲦鱼对美元加权价格的影响力上升。结论：可能有贡献，但难解释价差幅度量级。
- **假说 #2——长期超低利率（Very Low Rates）**：低利率或许刺激非理性投机，但它**仅解释 2019–2020** 而无法解释高利率背景下的 **1999–2000**（“二中一”），且实证与数学上价值因子长期并不等同于利率押注（Maloney & Moskowitz, 2021；Blitz et al., 2022）。
- **假说 #3——科技作用倒置（作者最看好）**：群体智慧（wisdom of crowds）依赖成员判断的**独立性**；社交媒体、算法极端化推送、游戏化“伪零佣金”（PFOF 支付订单流）与 24/7 移动交易将独立个体转化为同频共振的乌合之众，系统性放大中长期定价偏离。

## 3. 实证数据口径、关键指标与审计警示

### 3.1 估值价差图表核验读数（Exhibit 1–3）

| 图表与指标 | 历史常态区间 | 1999–2000 泡沫峰值 | 2019–2020 泡沫峰值 | 样本末段状态（~2024） |
|---|---|---|---|---|
| **Exhibit 1**：Fama-French 大盘 P/B 价差（1950–2024） | **3×–6×**（正文明确） | *~9.5×–10×*（视觉读数） | *~9.9×–10×*（视觉读数） | *~8×*（视觉读数，仍显著高于常态） |
| **Exhibit 2**：五因子行业中性综合价值价差 Z-score（1981–2024） | **-1.5 至 +0.5**（视觉读数） | *~+2.5*（视觉读数） | *~+3.2*（视觉读数） | *~+1.5*（视觉读数） |
| **Exhibit 3**：FF 价差 5 年移动平均（1954–~2020 起点） | **3.6×–5.5×**（视觉读数） | *~6.6×*（视觉读数） | — | *~8.2×*（视觉读数，创 70 年新高） |

- **连续高于扩张中位数持续时长（正文 p.7 精确值）**：1976 年创前高 **6 年**（幅度温和），1999–2000 泡沫为 **5 年**（幅度剧烈），截至 2024 年已连续 **10 年**高于历史中位数且长期处于极端高位。
- **反证排查清单（正文 p.6–8 & 脚注 33–34）**：作者逐一证伪了 6 种“这次不一样”的理性辩护——（1）仅科技股驱动；（2）无形资产未计入账面；（3）仅 FANG/Mag 7 巨型股拉动；（4）便宜组盈利质量（Gross Profitability / ROA）恶化；（5）超低利率理性定价；（6）高估值股票未来 5 年相对实际盈利增速提升（截面回归系数历史稳定，未走强）。
- **“广义理性价值”同步受挫**：不仅纯估值倍数因子（HML）崩盘，1999–2000 与 2019–2020 期间**质量因子（Quality）亦显著失望**（脚注 21）；且 AQR 实盘多空股票策略自 1998 年以来与纯 HML 的相关性仅约 **0.2**（脚注 23），但在两次泡沫顶峰相关性局部大幅飙升。
- **跨地区估值重估警示（正文 p.16 精确值）**：1990 年以来美股相对发达市场的超额收益中，约 **85%** 来自相对估值倍数抬升；1981 年以来美股 CAPE 从 **7** 升至 **>30**。
- **私募“波动率漂白（volatility laundering）”批判**：非流动性、不透明与非按市计价（unmarked）原本是需要溢价补偿的缺陷（bug），如今被配置者当作规避考核痛感的卖点（feature），导致预期回报由“非流动性溢价”逆转为“非流动性折价（illiquidity discount）”。

### 3.2 应对低效率市场的五项纪律（Sec. "WHAT SHOULD INVESTORS BE DOING"）

1. **区分“统计时间”与“体感时间（time dilation）”**：深研历史回撤与估值演化，避免在 2–3 年痛苦期放弃有效策略；
2. **拉长视角，剥离估值重估干扰**：不把 10–30 年估值单边扩张当作永久规律；
3. **从“单行项目（line items）”转向“全组合视角”**：低相关小权重分散化策略（如理性多空 alpha）在总组合大涨时往往“看起来很蠢”，甚至可按再平衡数学适度提高其波动率预算；
4. **纠正 3–5 年考核窗口的反向操作**：**6–12 个月**可做动量/趋势跟随（因子/行业动量可更短），而 **3–5 年**历史表现出轻微均值回归，切忌在 3–5 年维度追涨杀跌；
5. **持续迭代投研流程**：引入机器学习（NLP 基本面动量）、基于样本外证据的自适应因子权重、因子动量与另类数据。

### 3.3 审计警示

- **作者自承性质**：本文兼具观点随笔（op-ed）与量化研究性质（p.3），三大效率下降假说均非严格因果证明。
- **潜在利益立场**：AQR 核心业务为系统化多空价值/质量/多因子策略，文中对“理性主动投资机会变大、纯私募资产存在折价”的论述需结合机构商业立场审视。
- **估值与样本局限**：原文未提供 Exhibit 1–3 的底层精确数值表（上表已标注视觉读数）；同时 2024 年 9–11 月撰写时未将 AI 泡沫定性为确定泡沫（脚注 6）。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Ashare_LFT（A 股多因子 / 量化选股）** | `direct` | 仅需日频价格与 PIT 财务/分析师数据（`price_daily_ohlcv`、`fundamental_pit`）即可计算行业中性五维 Value Spread（BP/CP/EP_TTM/EP_Fwd/S_EV）。 | **极高适配度**：A 股散户占比高、社交媒体/短视频叙事共振与移动交易游戏化程度不逊美股，完美契合假说 #3。（1）将 **行业中性五因子 Value Spread Z-score** 纳入多因子组合风险监控与赔率看板（预警“极端估值价差持续拉宽”时期的多空回撤与风格反转机会）；（2）坚持“价值+质量”全貌（Holistic Value），并在组合构建时避免单一风格在 3–5 年维度做顺周期加减仓；（3）对 **6–12 个月动量** 与 **3–5 年长周期反转** 严格分期限建模。 |
| **ETF / LOF（基金评价 / FOF）** | `direct` | 需场内/场外基金净值及持仓估值水平。 | 警惕类似私募的“净值平滑/低波幻觉”，强化对高透明度每日盯市策略（量化指增、中性、CTA）的组合视角评估，避免在 3–5 年窗口频繁“追星换基”。 |
| **Futures（股指期货 IF/IH/IC/IM）** | `adapt_needed` | 需成分股五维 Value Spread 映射到大小盘/红利/成长风格期货比价（如 IH/IC、IF/IM）。 | 可衍生构建大小盘/价值成长 **相对估值价差监控**，辅助股指期货跨品种套利（Pairs）的风险预警与极端分位逆向仓位管理，但须注意低效率环境下极端价差可能持续更久（时间膨胀风险）。 |
| **hft_maker（高频做市）** | `not_applicable` | — | 本文明确指出高频信息反应速度提升与中长期截面定价效率无显著关联，不适用于高频做市。 |
