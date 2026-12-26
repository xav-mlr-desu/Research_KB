---
schema_version: "2.0"
dossier_id: dossier_futures_index
asset_id: futures_index
title_zh: 中国股指期货（IF / IH / IC / IM）标的机理与建模必查手册
title_en: China CFFEX Equity Index Futures (IF / IH / IC / IM) Asset Dossier
status: active
version: "1.0.0"
last_verified_date: "2026-12-27"
market_region: cn_onshore
exchanges:
  - CFFEX
instruments:
  - IF
  - IH
  - IC
  - IM
target_desks:
  - futures_index
  - cn_equity
  - multi_asset
sub_sectors: []
summary: >-
  中金所四大股指期货（IF 沪深300、IH 上证50、IC 中证500、IM 中证1000）实行现金交割，核心定价由持有成本模型
  F = S * exp((r - q)T) 与中国独有的结构性贴水（对冲需求不对称 + 融券受限 + 雪球等场外衍生品 Delta 对冲流）共同主导。
  在 5-8 月分红季，IH/IF 名义贴水包含高达 2%-3% 年化分红点位，严禁将未扣分红的毛基差误当作纯贴水 Alpha；
  同时必须防范雪球集中敲入导致的 IC/IM 基差断崖、交割日最后 2 小时算术平均结算价偏离与日内 500 手投机开仓限额约束。
contract_mechanics:
  settlement_type: 现金交割；交割结算价为最后交易日标的指数最后 2 小时的算术平均价（非收盘价，保留两位小数），当日普通结算价为最后一小时成交量加权均价
  multiplier_and_tick: IF=300元/点、IH=300元/点、IC=200元/点、IM=200元/点；四品种最小变动价位均为 0.2 指数点（IF/IH 60元/跳，IC/IM 40元/跳）
  trading_hours: 日盘 09:30-11:30、13:00-15:00（与 A 股现货完全同步，无夜盘；2016 年起取消早 9:15/晚 15:15 延时）
  price_limits: 常规交易日为上一交易日结算价的 ±10%；到期合约最后交易日涨跌停板放宽至 ±20%
  margin_rules: >-
    合约表最低保证金 8%，中金所动态运行保证金通常在 12% 左右（期货公司实收 12%-15%）；
    套保与投机保证金标准可由交易所按风控周期差异化调整；2015 年危机期间曾极端提至非套保 40%。
  expiry_delivery_rules: >-
    合约月份为当月、下月及随后两个季月（共 4 个合约）；最后交易日与交割日均为到期月份第三个星期五（遇假日顺延）；
    当月合约到期前一周主力流动性切换至下月或季月。
  intraday_opening_limit: >-
    中金所对单个客户（含实际控制关系账户组）在 IF/IH/IC/IM 单合约日内投机开仓限额为 500 手（买开+卖开合计）；
    套期保值编码开仓不受 500 手限制，但须事前申请套保额度并与现货持仓匹配。
  t_plus_rule: T+0 双向回转交易
  fee_notes: 平今仓手续费显著高于开仓/平昨仓（2023-03-20 起中金所统一下调平今为 ~2.3bp，2019-04 至 2023-03 期间曾为 3.45bp；开仓/平昨恒为 ~0.23bp，现行相差 10 倍，按合约成交金额计收）；严禁忽略平今 10 倍惩罚在日内高频来回开平。
  special_mechanics: >-
    无实物交割但受单边做空工具稀缺（融券贵/受限）影响，IC/IM 长期结构性贴水；
    套期保值额度需向中金所逐季/动态审批，纯投机账户大资金易触及日内 500 手与持仓限额红线。
pricing_anchors:
  - order: first_order
    name: 无套利持有成本与分红修正基差（Dividend-Adjusted Basis）
    formula_or_mechanism: >-
      F_fair = S * (1 + r * T) - PV(Div_T)；
      分红调整年化基差 = ((F - S + EstDivPts_to_Expiry) / S) * (365 / DTE)。
      本地 CSI TRI (2010-2026) 实测最新 TTM 股息率：IH=2.872%、IF=2.303%、IC=1.294%、IM=0.937%，
      且 70%+ 现金分红高度集中在每年 5 月至 8 月。
    primary_drivers:
      - 标的指数价格收益率（PRI）与全收益指数（TRI）的逐日分红点数差
      - 无风险融资利率（SHIBOR_3M / DR007 / 机构融资成本）
      - 成分股分红除息日历（尤其银行/石油/能源权重在 IH/IF 中的大额派息）
    blind_spot_if_ignored: >-
      (1) 5-8 月不扣除存续期分红点数直接算基差，会把 IH/IF 正常的 ~4%-6% 季节性分红折价误判为“恐慌深贴水”，导致错误抄底基差或低估对冲真实贴水；
      (2) 用纯价格指数（PRI）而非全收益指数（TRI）评估多头指数增强或对冲组合的基准，会在 IH/IF 上系统性虚增 2.3%-2.9% 年化超额。
  - order: first_order
    name: 对冲盘供需不对称与结构性贴水溢价（Hedging Pressure）
    formula_or_mechanism: >-
      IC/IM 期货贴水 = 理论分红贴水 + 量化中性/指增空头对冲需求溢价 + 融券做空缺失溢价。
      因做多期货+融券卖空一篮子股票的反套渠道受融券成本（~8.5%/年）与券源匮乏阻塞，深度贴水无法被瞬时套利抹平。
    primary_drivers:
      - 私募/公募量化中性产品规模扩张与平仓赎回周期
      - 融券政策松紧、转融通暂停/恢复与股指期货贴水吃贴水多头资金规模
      - 市场风险偏好与小盘/微盘风格周期
    blind_spot_if_ignored: >-
      把海外 S&P500 期货“近零基差”的教科书假设直接照搬到中国 IC/IM，会导致中性策略严重低估年化 8%-15% 的常态对冲贴水成本，
      或忽视多头替代（滚贴水多头指增）在深度贴水期自带的正向 Carry 收益。
  - order: second_order
    name: 场外雪球（Snowball）与衍生品交易台 Delta/Gamma 对冲流
    formula_or_mechanism: >-
      券商卖出挂钩 IC/IM 的雪球期权后在敲入线附近处于 Long Gamma / 随后敲入瞬时转为负 Delta 骤降，
      迫使做市台在指数逼近或跌破敲入线时集中平仓股指期货多头（即猛砸 IC/IM 期货），导致期货贴水在下跌中非线性扩大。
    primary_drivers:
      - 存续雪球集中敲入点位分布（如 2024 年 1-2 月 IC/IM 密集敲入区）
      - 市场隐含波动率（VIX/SKEW）与期指期限曲线凸性
    blind_spot_if_ignored: >-
      静态假设对冲贴水为常数或均值回归，在雪球集中敲入期做“吃贴水多头”或跨期反套会在短短数周内遭遇基差从 -5% 暴走至 -15%~-25% 的流动性踩踏。
  - order: second_order
    name: 期限曲线凸性、移仓日历与期现执行时差（Execution Timing Gap）
    formula_or_mechanism: >-
      跨期价差（近月-远月）沿到期曲线呈非线性凸性；交割日前 8-11 日移仓可规避最后一周贴水加深，
      且现货端（09:30-15:00 TWAP/集合竞价）与期货端建仓/调仓不同步会产生显著日内 Beta 裸露风险。
    primary_drivers:
      - 当月-次月 vs 当月-当季跨期价差结构（4-9 月分红季呈 U 形）
      - 交割日最后 2 小时算术平均结算价机制与尾盘套利盘博弈
    blind_spot_if_ignored: >-
      按固定“交割日收盘换月”或忽略平今 10 倍费率做日内对冲微调，将每年白白损失 1.5%-3.5% 的隐性移仓与手续费摩擦。
historical_traps:
  - trap_id: IF_TRAP_2015_LIQUIDITY_FREEZE
    event_date: "2015-07 至 2015-09"
    title: 2015 年股灾期指深贴水与中金所极严限仓（成交量暴跌 99%）
    mechanism: >-
      2015 年股灾期间千股停牌+千股跌停导致现货流动性枯竭，所有机构被迫转向股指期货抛空套保，IC/IF 年化贴水一度突破 -30%~-50%；
      2015-09 中金所出台极端管控（非套保保证金提至 40%、单合约日内开仓限 10 手、平今手续费暴涨至 23bp 即百倍惩罚），期指成交量瞬时萎缩 99%，贴水持续近两年才缓慢修复。
    asymmetric_loss_profile: >-
      依赖期指高频调仓或动态 Delta 对冲的中性策略因平今 23bp 惩罚与 10 手限额彻底瘫痪；深度负基差使锁仓中性产品即便选股 Alpha 为正仍出现大幅净值亏损。
    prevention_rule: >-
      任何股指期货策略必须把“交易所临时提保、平今费率翻倍、日内开仓限额收紧”作为标准压力情景，并在回测中严格执行平今/平昨差异化费率与套保额度约束。
  - trap_id: IF_TRAP_2024_SNOWBALL_KNOCKIN
    event_date: "2024-01 至 2024-02"
    title: 2024 年初雪球集中敲入与量化 DMA 强平叠加引发 IC/IM 基差崩盘
    mechanism: >-
      2024 年 1 月下旬至 2 月初，中证 500 与中证 1000 指数击穿数百亿存续雪球集中敲入线，券商对冲台集中砍掉 IC/IM 期货多头对冲盘，
      同期高杠杆 DMA 量化中性策略因微盘股流动性暴跌遭遇强平（买回期指空头但同时现货跌停卖不出），IM 远月年化贴水一度急扩至 -15%~-22%，基差日内剧烈双向撕裂。
    asymmetric_loss_profile: >-
      (1) 吃贴水/基差收敛多头在贴水从 -6% 扩至 -20% 期间遭受巨额盯市亏损并触发追保；
      (2) 2024-02-06 后国家队救市引爆暴力反弹，之前被迫平仓或降杠杆的空头与中性产品出现双边打脸。
    prevention_rule: >-
      严禁高杠杆裸做“基差均值回归/吃贴水”；必须监控 IM/IC 年化分红修正贴水分位、标的指数距历史低点跌幅与 VIX/SKEW 共振预警，极端贴水期保留 >=25% 现金保证金冗余。
  - trap_id: IF_TRAP_DIVIDEND_BASIS_ILLUSION
    event_date: "每年 5 月至 8 月（常态化季节性陷阱）"
    title: 忽略 5-8 月分红季把正常股息折价误判为深贴水 Alpha
    mechanism: >-
      IH（TTM 股息率 2.87%）与 IF（2.30%）的成分股在 5-8 月集中除息，使 06/09 合约名义基差天然比现货低 1.5%-2.5%（换算年化常达 6%-10%）。
      若模型直接用未扣分红的 (F - S)/S 构造基差择时或滚贴水选合约信号，会在 4-7 月系统性误判 IH/IF 被严重低估。
    asymmetric_loss_profile: >-
      错误重仓做多 IH/IF 基差后，随着成分股逐日除息，现货指数自然向下跳空，看似“年化 8% 贴水”完全被分红吃掉，不仅无 Alpha 还白付双边手续费与资金占用。
    prevention_rule: >-
      基差因子、对冲合约选择与跨期套利必须全部使用分红调整基差（接入 CSI TRI 日频分红点数 + 成分股分红日历）；评估指增超额统一锚定 CSI TRI 全收益基准或显式计入分红红利。
  - trap_id: IF_TRAP_EXPIRY_2H_SETTLEMENT
    event_date: "每月第三个星期五 13:00-15:00"
    title: 交割日“最后 2 小时算术平均价”导致的尾盘基差不收敛陷阱
    mechanism: >-
      中金所股指期货现金交割结算价不是 15:00 收盘价，而是交割日 13:00-15:00 标的指数逐笔/每 5 秒点位的算术平均值。
      若 14:30-15:00 现货出现急涨或急跌，期货交割结算价会明显滞后于 15:00 现货收盘价。
    asymmetric_loss_profile: >-
      在交割日 14:50 用现货收盘篮子对冲即将到期合约的最后一点“表面基差”，会因交割结算价与 15:00 现货收盘价偏离 30-80bp 而凭空亏损。
    prevention_rule: >-
      交割日现货平仓对冲必须在 13:00-15:00 严格执行等权 TWAP（与 2 小时算术平均结算价匹配），而非 14:57 尾盘集合竞价一次性平仓。
mandatory_data_contract:
  - field_id: if_dominant_and_all_contracts
    name: 中金所 IF/IH/IC/IM 全合约及因果主力连续日行情
    importance: mandatory
    local_status: live
    local_lake_path: /home/xav/project/cffex_daily_data/cffex_index_futures_dominant_causal.parquet
    exact_columns:
      - TradingDay
      - ProductID
      - DominantContract
      - SubDominantContract
      - IsRollDay
      - OpenPrice
      - ClosePrice
      - SettlementPrice
      - Volume
      - OpenInterest
      - Ret1D
      - MonthDiff
      - RollYieldAnn
      - AdjCloseForward
      - AdjCloseBack
    update_freq: daily
    caveat: 覆盖 IF(2010-04..2026-12)、IH/IC(2015-04..2026-12)、IM(2022-07..2026-12)，共 10,809 行；全 4 合约明细见 cffex_index_futures_daily.parquet（43,236 行）。
  - field_id: if_csi_tri_and_dividends
    name: 中证全收益指数（H00300/H00016/H00905/H00852）与逐日分红点数
    importance: mandatory
    local_status: live
    local_lake_path: /home/xav/project/macro_cross_asset_data/csi_total_return_indices_daily.parquet
    exact_columns:
      - trading_day
      - fut_product
      - pri_code
      - tri_code
      - pri_close
      - tri_close
      - pri_ret_1d
      - tri_ret_1d
      - div_ret_1d
      - div_pts_1d
      - ttm_div_yield_causal
    update_freq: daily
    caveat: 2010-01-04 至 2026-12-25 全量四指数 16,496 行（4,124 个经核验 CN 交易日，零假日重复行与零价格缺失）；已完整覆盖历史已实现分红拖累与因果 TTM 股息率。
  - field_id: if_risk_free_funding
    name: 无风险利率与融资基准（SHIBOR_3M / DR007 / GC001）
    importance: mandatory
    local_status: live
    local_lake_path: /home/xav/project/macro_cross_asset_data/risk_free_rates_daily.parquet
    exact_columns:
      - trading_day
      - SHIBOR_3M
      - DR007_fixing
      - GC001
      - rf_benchmark_daily
    update_freq: daily
    caveat: 覆盖 2010-2026（4,237 行），用于理论持有成本基准计算。
  - field_id: if_constituent_weights_and_div_forecast
    name: 指数成分股最新权重及前瞻分红除息预测日历
    importance: mandatory
    local_status: partial
    local_lake_path: /home/xav/project/macro_cross_asset_data/csi_latest_constituent_weights.parquet
    exact_columns:
      - index_code_src
      - 日期Date
      - 成份券代码Constituent Code
      - 成份券名称Constituent Name
      - 权重(%)weight
    update_freq: monthly
    caveat: 本地已含 2026-11-30 最新四指数 1,850 条官方权重（保留中证官方双语原始列名，配套 MySQL dyes_stock.equ_div_pit 历史 PIT 分红公告）；尚缺盘前实时更新的未来 6 个月未公告成分股分红点位预测模型，需在策略层用 PIT 预案+历史派息率补齐。
  - field_id: if_cffex_member_oi_and_intraday_l2
    name: 中金所前 20 席位持仓龙虎榜与日内 500ms/1m 期现同步行情
    importance: recommended
    local_status: missing_optional
    local_lake_path: MISSING_LOCALLY（需 CFFEX 会员持仓 XML 归档及期现同步分钟/Tick 流）
    exact_columns:
      - trading_day
      - member_name
      - long_oi
      - short_oi
      - basis_intraday_1m
    update_freq: daily
    caveat: 日频基差/展期/大类配置不阻塞；若做蜘蛛网席位择时或期现日内套利，必须补齐该表。
regime_guardrails:
  - guardrail_id: IF_GR_DEEP_DISCOUNT_TAIL
    indicator: IM / IC 主力及季月合约分红调整年化基差（AnnAdjBasis）
    normal_regime: IF/IH -3% 至 +2%；IC/IM -10% 至 -2%
    extreme_threshold: IC 或 IM 分红调整年化贴水深于 -15%，或 5 日贴水扩张幅度 > 600bp
    action_rule: >-
      (1) 禁止逆势加杠杆做多吃贴水/跨期反套，警惕雪球敲入与 DMA 强平连锁踩踏；
      (2) 中性策略暂停机械在远月深度贴水开空，改用近月/分批/动态基差择时对冲，并将账户现金保证金冗余提升至 >=25%。
    rationale: 2015 年股灾与 2024-01/02 雪球敲入期间，深贴水并非“便宜信号”而是流动性与衍生品强平危机指标。
  - guardrail_id: IF_GR_CLOSE_TODAY_PENALTY
    indicator: 策略日内同合约开平仓换手率（Close-Today Ratio）
    normal_regime: 日内开平占比 < 5%，主要通过隔夜持仓与跨合约移仓调仓
    extreme_threshold: 任何计划在同交易日同合约内开仓并平仓的策略（平今费率 ~2.3bp ≈ 开仓/平昨的 10 倍）
    action_rule: 回测必须显式按平今/平昨分开计费，严禁使用统一 0.23bp 费率；必要时采用“锁仓+次日平昨”或不同到期月对冲替代平今。
    rationale: 忽略中金所平今 10 倍惩罚是股指期货高频/日内回测虚高的头号根源。
  - guardrail_id: IF_GR_INTRADAY_500_LOT_CAP
    indicator: 单合约（含实控组）预估日内投机买开+卖开总手数
    normal_regime: 单合约日内投机开仓 < 300 手（留足 40% 安全边际）或已获批套期保值编码
    extreme_threshold: 投机账户单合约预估日内开仓 >= 450 手
    action_rule: 强制触发开仓限额熔断或跨当月/下月/季月拆单分散，机构产品必须申请中金所套期保值额度以豁免 500 手上限。
    rationale: 触及 500 手红线将面临中金所限制开仓监管处分，直接导致策略盘中停摆。
  - guardrail_id: IF_GR_EXPIRY_ROLL_WINDOW
    indicator: 当月合约距最后交易日天数（DTE）
    normal_regime: DTE > 8 个交易日
    extreme_threshold: DTE <= 8（且避免周三集中移仓效应）；交割日 13:00-15:00 仍有未移仓套保盘
    action_rule: 依据跨期价差在交割前 8-11 日启动分批移仓；若必须持有至交割日现金结算，对应现货腿须在 13:00-15:00 严格等权 TWAP 平仓以对齐最后 2 小时算术平均结算价。
    rationale: 规避临近交割周跨期贴水走阔与 15:00 收盘价偏离交割结算价的尾盘跟踪误差。
design_checklist:
  - check_id: IF_CHK_01_DIVIDEND_ADJUSTED_BASIS
    severity: blocker
    category: 定价锚与基准口径
    question: 基差/贴水特征是否扣除存续期分红点位，且多头指增/对冲基准是否对齐 CSI 全收益指数（TRI）或显式计入股息？
    required_evidence: 接入 csi_total_return_indices_daily.parquet（div_pts_1d / ttm_div_yield_causal）与分红预测逻辑，并在 5-8 月分红季做单独分层验证。
    failure_consequence: 将 IH(2.87%)/IF(2.30%) 季节性分红误判为基差套利机会，或虚增指增超额 2%-3%。
    linked_data_fields:
      - if_csi_tri_and_dividends
      - if_constituent_weights_and_div_forecast
  - check_id: IF_CHK_02_CLOSE_TODAY_AND_MARGIN_COST
    severity: blocker
    category: 交易成本与资金占用
    question: 回测成本模型是否区分开仓/平昨（~0.23bp）与平今（~2.3bp，约 10 倍）费率，并计入保证金占用及现金备付（>=20%-25%）机会成本？
    required_evidence: 回测引擎配置明确拆分平今/平昨手续费与动态保证金占资率，并展示扣费后净收益。
    failure_consequence: 日内 CTA/择时策略在统一低费率假设下盈利、实盘被平今费率吃光；高杠杆空头在反弹日爆仓追保。
    linked_data_fields:
      - if_dominant_and_all_contracts
      - if_risk_free_funding
  - check_id: IF_CHK_03_SNOWBALL_BASIS_STRESS
    severity: blocker
    category: 极端尾部压力测试
    question: 策略是否经过 2015-07..09 限仓深贴水与 2024-01..02 雪球集中敲入基差撕裂期的专项压力测试？
    required_evidence: 报告上述两段极端窗口的净值最大回撤、保证金峰值占用与贴水成本拆解。
    failure_consequence: 吃贴水或高杠杆中性策略在正常年份平稳盈利，遇到一次敲入踩踏即清盘。
    linked_data_fields:
      - if_dominant_and_all_contracts
  - check_id: IF_CHK_04_OPEN_LIMIT_AND_HEDGE_QUOTA
    severity: critical
    category: 交易所合规容量
    question: 目标资金规模下的单合约日内开仓手数是否校验了中金所 500 手投机限额（或明确依赖套保额度审批）？
    required_evidence: 给出目标 AUM 对应的单日最大买开+卖开手数测算表及多合约分流方案。
    failure_consequence: 策略实盘资金放量后触碰 500 手监管红线被限制开仓。
    linked_data_fields:
      - if_dominant_and_all_contracts
  - check_id: IF_CHK_05_EXPIRY_2H_SETTLEMENT_ALIGN
    severity: critical
    category: 交割与移仓执行
    question: 移仓策略是否避开最后一周贴水加深，且到期现金交割期现同步是否对齐“最后 2 小时算术平均价”？
    required_evidence: 策略文档明确定义移仓日历（如交割前 8-11 日或跨期价差触发）与交割日 13:00-15:00 现货 TWAP 匹配规则。
    failure_consequence: 交割日尾盘期现偏离导致对冲跟踪误差骤增。
    linked_data_fields:
      - if_dominant_and_all_contracts
  - check_id: IF_CHK_06_HEDGE_TIMING_GAP
    severity: warning
    category: 期现微观同步
    question: 现货 Alpha 组合建仓/调仓与股指期货对冲执行是否同步，避免产生日内裸露 Beta 敞口？
    required_evidence: 说明现货端（如 SmartAuc / TWAP）与期货端逐笔/分时同步对冲节奏。
    failure_consequence: 现货与期货错峰建仓在极端单边日造成剧烈日内盈亏偏离（参见广发多因子系列之二十三）。
    linked_data_fields:
      - if_dominant_and_all_contracts
authoritative_reports:
  - doc_id: wx_3255612153_2247487016_1
    role: 股指期货对冲移仓与日内增强经典实证
    takeaway: 开源证券验证 4-9 月分红使跨期价差呈 U 形，当月-当季/下季混搭优于逐月移仓，交割前 8-11 日移仓且规避周三可显著压降对冲贴水成本。
  - doc_id: rpt_3891588
    role: 成分股分红对股指期货基差影响专论
    takeaway: 华泰证券系统拆解无套利基差中的无风险利率与成分股分红项，定量揭示分红季未调整基差的误导性。
  - doc_id: rpt_4737712
    role: 股指期货存续期分红点位预测方法论
    takeaway: 信达证券建立三大指数年报分红预测框架，逐合约测算存续期分红点数以还原真实市场情绪基差。
  - doc_id: rpt_4737878
    role: 股指期货基差收敛速度与对冲优化
    takeaway: 信达证券在剥离分红影响后定量回归不同市场环境下的基差收敛速度，并构建最低贴水动态选约对冲方案。
  - doc_id: rpt_5508620
    role: 2024 雪球敲入期基差全面贴水实录
    takeaway: 信达证券实时复盘 2024-02 雪球集中敲入与指数下行共振如何推动四大期指基差全面深贴水及对冲成本跳升。
  - doc_id: wx_panda_options_p2_gamma_strategies_cases
    role: 2024 雪球敲入 Gamma/Delta 踩踏机理剖析
    takeaway: 深度剖析场外雪球在敲入线附近的 Delta 跃迁与做市台集中平仓期指多头的顺周期踩踏链条。
  - doc_id: pdf_gfzq_mf23_hedge_timing_gap_2015
    role: Alpha 对冲期现交易时差实证
    takeaway: 广发证券实测 10 种现货建仓模式 × 3 种 IF 建仓模式，定量刻画期现异步执行造成的日内敞口风险与冲击成本权衡。
  - doc_id: rpt_2087651
    role: 2015-2017 股指期货深贴水与限仓历史复盘
    takeaway: 银河证券还原 2015 管控令期指成交量暴跌 99% 与持续近两年的贴水爬坑历程，剖析常见投资误区。
  - doc_id: rpt_4411980
    role: 股指期货展期价差与期限曲线凸性
    takeaway: 东证期货证明贴水结构下选择贴水斜率更缓的远月展期可系统性优化长期空头对冲成本。
exchange_rulebooks:
  - exchange: CFFEX
    title: 中金所沪深300 / 上证50 / 中证500 / 中证1000 股指期货合约与交易细则
    url_or_ref: http://www.cffex.com.cn/cn/hs300.html & http://www.cffex.com.cn/cn/zz1000.html (raw_sources/exchange_rulebooks/)
    key_clauses: IF/IH 300元/点、IC/IM 200元/点；最小变动 0.2 点；最后交易日第三周五现金交割（最后 2 小时算术平均价）；最后交易日涨跌停 ±20%。
  - exchange: CFFEX
    title: 中金所股指期货异常交易、套期保值管理及日内开仓限额规定
    url_or_ref: http://www.cffex.com.cn/ywgz/
    key_clauses: 单合约日内投机开仓限额 500 手（实控组汇总）、套保编码豁免、平今仓差异化手续费与保证金动态调整机制。
dossier_rel_path: asset_dossiers/futures_index.md
---

# 中国股指期货（`IF / IH / IC / IM`）标的机理与建模必查手册

> **核心警示**：中国股指期货绝非无摩擦的现货替代品。在 `IF/IH` 上，**5–8 月集中分红**制造了肉眼可见的假贴水；在 `IC/IM` 上，**融券缺失 + 量化中性对冲盘 + 场外雪球敲入**共同制造了高度非对称的结构性深贴水与尾部踩踏。

---

## 1. 合约物理与交易所制度规则

### 1.1 四大品种合约参数（经 CFFEX 官网核验）

| 品种 | 标的指数 | 合约乘数 | 最小变动 | 每跳金额 | 涨跌停板（常规 / 到期日） | 合约表最低保 / 实盘常态保 | 2026-12-25 TTM 实测股息率 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`IF`** | 沪深 300 (`000300`) | 300 元/点 | 0.2 点 | 60 元 | `±10%` / `±20%` | `8%` / `~12%-14%` | **2.303%** |
| **`IH`** | 上证 50 (`000016`) | 300 元/点 | 0.2 点 | 60 元 | `±10%` / `±20%` | `8%` / `~12%-14%` | **2.872%** |
| **`IC`** | 中证 500 (`000905`) | 200 元/点 | 0.2 点 | 40 元 | `±10%` / `±20%` | `8%` / `~12%-15%` | **1.294%** |
| **`IM`** | 中证 1000 (`000852`) | 200 元/点 | 0.2 点 | 40 元 | `±10%` / `±20%` | `8%` / `~12%-15%` | **0.937%** |

### 1.2 核心交易、结算与限额红线
- **合约月份与到期日**：当月、下月及随后两个季月（共 4 个合约）；最后交易日与交割日均为**到期月第三个星期五**（顺延规则同法定节假日）。
- **现金交割结算价机制**：最后交易日交割结算价为标的指数**最后 2 小时（`13:00–15:00`）算术平均价**（非 `15:00` 收盘价！）；日常交易日结算价为最后一小时成交量加权均价。
- **平今仓 10 倍手续费惩罚**：开仓与平昨费率约 `0.23bp`，而**平今仓费率高达 `~2.3bp`**（2023-03-20 起现行标准，2019-04 至 2023-03 期间曾为 `3.45bp`，2015 极端管控期曾飙至 `23bp`）。回测若按统一 `0.23bp` 计费，所有日内反手策略均严重失真。
- **日内 500 手投机开仓限额**：单客户（含实控组）单合约日内投机买开 + 卖开合计不得超过 **500 手**；仅获批中金所**套期保值编码**的套保开仓不受此限。

---

## 2. 一阶与二阶定价锚及核心驱动因素

### 2.1 一阶定价锚
1. **无套利持有成本与分红调整基差**：
   $$F_{\text{fair}} = S_t \left(1 + r \cdot \frac{\text{DTE}}{365}\right) - \text{PV}(\text{Div}_{t \to T}), \qquad \text{AnnAdjBasis} = \frac{F_t - S_t + \text{EstDivPts}_{t \to T}}{S_t} \cdot \frac{365}{\text{DTE}}$$
   - 中证指数 70% 以上现金分红集中于 5–8 月，未扣分红的毛基差会令 `IH/IF` 呈现持续数月的虚假深贴水假象。
2. **对冲需求不对称（Hedging Pressure）**：
   - 中国融券做空成本高（~8.5%/年）且券源高度受限，导致正向套利（空现货+多期货）严重受阻；而海量量化中性、多空与结构化产品空头集中在 `IC/IM` 端释放，使中小盘期指长期处于结构性贴水（正常态年化 `-3%` 至 `-10%`），并催生“吃贴水多头指增”与“动态展期对冲”两大生态。

### 2.2 二阶定价锚
1. **场外雪球与期权做市台 Delta/Gamma 对冲流**：
   - 当 `IC/IM` 逼近雪球集中敲入区间时，做市商 Delta 暴露在敲入瞬间从 >1 骤降，被迫在期货盘面集中砍掉多头对冲头寸，形成“指数下跌 -> 敲入砍多 -> 贴水暴走 -> 触发更多风控强平”的顺周期死亡螺旋（`wx_panda_options_p2_gamma_strategies_cases`、`rpt_5508620`）。
2. **期限曲线凸性与移仓日历**：
   - 4–9 月分红季跨期价差呈典型 U 形；开源证券（`wx_3255612153_2247487016_1`）与东证期货（`rpt_4411980`）均证实：当月–当季/下季动态混搭、在交割前 **8–11 个交易日**移仓且规避周三，可系统性压降对冲展期损耗。
3. **期现执行时差**：现货端建仓（如全天 TWAP）与期货端瞬时成交错配会制造显著日内裸 Beta（`pdf_gfzq_mf23_hedge_timing_gap_2015`）。

---

## 3. 历史真实踩坑案例与非对称死亡陷阱

1. **2015 年股灾期指深贴水与限仓冻结（`2015-07..09`）**：千股停牌迫使全市场抛空期指套保，贴水飙破 `-30%`；2015-09 中金所将非套保保证金提至 40%、单合约日内开仓限 10 手、平今费率暴涨至 23bp，成交量暴跌 99%，深度贴水历时近两年才缓慢收敛（`rpt_2087651`）。
2. **2024 年初雪球集中敲入与 DMA 强平双杀（`2024-01..02`）**：中证 500/1000 击穿雪球集中敲入线叠加微盘流动性踩踏，`IM` 远月年化贴水急扩至 `-15%~-22%`；高杠杆吃贴水多头爆仓追保，而随后 2 月 6 日起的暴力 V 反又将降杠杆空头与强平盘双边打脸（`rpt_5508620`）。
3. **5–8 月分红季“假贴水”错判**：直接按 `(F - S)/S` 抄底 `IH/IF` 基差，随后除息日现货自然下跳，看似丰厚的年化贴水全被成分股派息抵消。
4. **交割日尾盘 15:00 收盘价偏离交割结算价**：交割结算价取 `13:00–15:00` 算术平均；若尾盘急拉急砸，现货按收盘价平仓会产生数十 bp 的无谓期现基差滑点。

---

## 4. 实盘必接字段清单（Mandatory Data Contract）

| 字段 ID | 数据内容 | 级别 | 本地状态 | 本地数据湖路径 | 核心校验列 | 口径说明与缺口警示 |
| :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| `if_dominant_and_all_contracts` | `IF/IH/IC/IM` 因果主力连续及全合约日行情 | **Mandatory** | **`live`** | `/home/xav/project/cffex_daily_data/cffex_index_futures_dominant_causal.parquet` | `TradingDay, ProductID, DominantContract, SubDominantContract, SettlementPrice, Ret1D, MonthDiff, RollYieldAnn, AdjCloseBack` | `IF` 自 2010、`IH/IC` 自 2015、`IM` 自 2022 至 2026-12-22（10,809 行）；全 4 合约见 `cffex_index_futures_daily.parquet`（43,236 行） |
| `if_csi_tri_and_dividends` | 中证全收益指数（`H00300/H00016/H00905/H00852`）与逐日分红点数 | **Mandatory** | **`live`** | `/home/xav/project/macro_cross_asset_data/csi_total_return_indices_daily.parquet` | `trading_day, fut_product, pri_close, tri_close, div_ret_1d, div_pts_1d, ttm_div_yield_causal` | **已全量完备**（`2010-01-04..2026-12-25`，16,496 行，4,124 个经核验交易日，零缺失） |
| `if_risk_free_funding` | 银行间无风险与融资基准利率 | **Mandatory** | **`live`** | `/home/xav/project/macro_cross_asset_data/risk_free_rates_daily.parquet` | `SHIBOR_3M, DR007_fixing, GC001, rf_benchmark_daily` | `2010–2026`（4,237 行） |
| `if_constituent_weights_and_div_forecast` | 成分股最新权重与前瞻分红除息预测 | **Mandatory** | **`partial`** | `/home/xav/project/macro_cross_asset_data/csi_latest_constituent_weights.parquet` | `index_code_src, 日期Date, 成份券代码Constituent Code, 成份券名称Constituent Name, 权重(%)weight` | 含 2026-11-30 官方 1,850 行成分权重（中证原表双语列名）；前瞻未公告分红需结合 `dyes_stock.equ_div_pit` + 历史派息模型预测 |
| `if_cffex_member_oi_and_intraday_l2` | 中金所前 20 会员持仓与日内期现同步分钟/L2 | Recommended | **`missing_optional`** | `MISSING_LOCALLY` | `member_name, long_oi, short_oi, basis_intraday_1m` | 日频套保/CTA 不阻塞；席位蜘蛛网与日内期现套利需补齐 |

---

## 5. Regime 极端分位风控护栏建议

1. **深度贴水与雪球敲入尾部警报（`IF_GR_DEEP_DISCOUNT_TAIL`）**：当 `IC/IM` 分红调整年化贴水深于 `-15%` 或 5 日走阔超 `600bp` 时，**禁止逆势加杠杆吃贴水/反套**；中性空头切换近月/动态对冲并将现金保证金缓冲提至 `>=25%`。
2. **平今 10 倍费率硬隔离（`IF_GR_CLOSE_TODAY_PENALTY`）**：回测强制按开仓/平昨 `~0.23bp` 与平今 `~2.3bp` 分别记账；策略层通过锁仓次日平昨或跨合约路由尽量消除平今。
3. **500 手日内投机开仓熔断（`IF_GR_INTRADAY_500_LOT_CAP`）**：投机账户单合约预设 `450` 手硬告警线并跨月拆单；机构产品申请套保额度豁免。
4. **交割前 8–11 日移仓与 2 小时 TWAP 结算对齐（`IF_GR_EXPIRY_ROLL_WINDOW`）**：避免最后一周贴水加深与周三移仓效应；若持有至到期日现金交割，现货端在 `13:00–15:00` 严格等权 TWAP 平仓。

---

## 6. 权威溯源研报与交易所手册索引

### 6.1 Research_KB 库内核心锚定研报
- [`wx_3255612153_2247487016_1`] 开源证券（2020）：《股指期货对冲方案的研究》—— 4–9 月 U 形分红跨期结构、前 8–11 日最优移仓窗与日内对冲增强。
- [`rpt_3891588`] 华泰证券（2019）：《成分股分红对股指期货基差的影响》—— 无套利分红拆解。
- [`rpt_4737712`] / [`rpt_4737878`] 信达证券（2022）：《股指期货分红点位预测》与《基差收敛研究与对冲优化策略》。
- [`rpt_5508620`] 信达证券（2024）：《雪球陆续敲入，基差全面贴水》与 [`wx_panda_options_p2_gamma_strategies_cases`] 2024 雪球敲入踩踏机理剖析。
- [`pdf_gfzq_mf23_hedge_timing_gap_2015`] 广发证券（2015）：《Alpha 对冲中的期现交易时差影响分析》。
- [`rpt_2087651`] 银河证券（2017）：《股指期货：回顾贴水爬出深坑的过程、原因、投资误区》；[`rpt_4411980`] 东证期货（2020）：《股指期货展期价差与期限曲线的凸性的关系》。

### 6.2 官方交易所规则手册
- 中金所合约表：`cffex.com.cn/cn/hs300.html`、`cffex.com.cn/cn/zz1000.html`（已本地归档至 `raw_sources/exchange_rulebooks/`）。
- 《中国金融期货交易所交易细则》《套期保值与套利交易管理办法》及日内开仓交易量限制公告（`cffex.com.cn/ywgz/`）。
