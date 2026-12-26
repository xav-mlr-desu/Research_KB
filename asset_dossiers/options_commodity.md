---
schema_version: "2.0"
dossier_id: dossier_options_commodity
asset_id: options_commodity
title_zh: 中国商品期货期权（五大期货所：行权/提前到期/保证金穿透）标的机理与建模必查手册
title_en: "China Commodity Futures Options (5 Exchanges: Early Expiry / Auto-Exercise Margin Blowout) Asset Dossier"
status: active
version: "1.0.0"
last_verified_date: "2026-12-27"
market_region: cn_onshore
exchanges:
  - SHFE
  - INE
  - DCE
  - CZCE
  - GFEX
instruments:
  - SHFE_AU_CU_AL_ZN_RU_RB_AG_OPT
  - INE_SC_OPT
  - DCE_M_C_I_P_LPG_PP_V_L_EG_OPT
  - CZCE_SR_CF_TA_MA_RM_OI_SA_PX_OPT
  - GFEX_SI_LC_OPT
target_desks:
  - options
  - futures_commodity
  - multi_asset
sub_sectors:
  - 上期所商品期权（全美式，早期铜/黄金欧式已于2021-11-16起统调为美式；交割月前1月倒数第5交易日到期）
  - 上期能源商品期权（全美式；原油SC交割月前1月倒数第13交易日到期，即SC期货最后交易日前第12交易日）
  - 大商所商品期权（全美式；常规交割月前1月第12交易日到期，系列期权前2月第12交易日）
  - 郑商所商品期权（全美式；常规交割月前1月第15日历日前倒数第3交易日，PX/AP/CJ等为前2月最后日历日前倒数第3交易日）
  - 广期所商品期权（全美式；交割月前1月第5交易日到期；无夜盘）
summary: >-
  中国五大期货交易所上市数十个商品期权，底层标的为单一月份的“商品期货合约”（而非现货！），存在四大迥异于股指/ETF 期权的致命制度特征：
  (1) 期权到期日显著早于标的期货交割月约 1-2 个月，且五大所及同所不同品种到期规则各不相同；
  (2) 现行五大所商品期权已全部统一为美式期权（买方可于到期前任一交易日提前行权，卖方随时面临被指派变为期货持仓的风险；上期所早期铜/黄金欧式合约已于 2021-11-16 起统调为美式，仅做 2018-2022 跨期历史回测时需区分旧欧式过渡期）；
  (3) 到期日实值期权自动行权将买方/卖方直接转化为“标的期货多/空头寸”——若买方未在盘后截止窗（通常 15:15-15:30，期货公司前置至 15:10-15:20）前主动提交放弃行权且账户无足额期货保证金，将触发保证金穿透与次日开盘强平；
  (4) 虚值与深度实值合约流动性极度贫瘠，且标的期货涨跌停封死会瞬间摧毁 Delta 动态对冲通道。
contract_mechanics:
  settlement_type: >-
    行权后全部转化为对应标的期货合约的等手数多头/空头持仓（1 手商品期权对应 1 手标的期货，非现金交割亦非直接交割现货！）；
    实值期权到期若未主动申请放弃，交易所按“实值额 > 行权手续费”标准执行自动行权，直接生成标的期货持仓并按期货标准收取全额期货保证金。
  exercise_style_by_exchange: >-
    现行全市场商品期权统一为美式期权（到期日及之前任一交易日买方均可申请行权）：涵盖 SHFE、INE、DCE、CZCE、GFEX 全部现行上市商品期权品种。
    历史断层提示：上期所铜（CU，2018 上市）与黄金（AU，2019 上市）早期为欧式期权，上期所于 2020-07-31 发布修订公告并自 2021-11-16 新挂牌合约（CU2211/AU2212 起）全面改为美式，2022-11 后全面完成过渡；回测 2018-2022 历史样本须按合约挂牌期区分欧/美式，2023 年以来全量实盘均为美式。
  expiry_date_mismatch_by_exchange: >-
    关键红线——商品期权最后交易日（=到期日）远早于标的期货交割月，且五大所及分品种规则迥异：
    (1) SHFE 上期所：标的期货交割月前一个月的倒数第 5 个交易日；
    (2) INE 上期能源：SC 原油为标的期货交割月前第一月的倒数第 13 个交易日（即 SC 标的期货最后交易日前第 12 个交易日）；LU 低硫燃料油为倒数第 10 个交易日；BC/NR 为倒数第 5 个交易日；
    (3) DCE 大商所：常规期权为标的期货交割月前一个月的第 12 个交易日（系列期权为前两个月第 12 个交易日）；
    (4) CZCE 郑商所：常规品种（SR/CF/TA/MA/RM/OI/SA/FG 等）为标的期货交割月前一个月第 15 个日历日（含）之前的倒数第 3 个交易日；PX/AP/CJ 等特定品种为交割月前两个月最后一个日历日（含）之前的倒数第 3 个交易日；
    (5) GFEX 广期所：标的期货交割月前一个月的第 5 个交易日。
  trading_hours: 与对应标的期货完全一致（含夜盘至 23:00/01:00/02:30，广期所及无夜盘期货对应期权无夜盘）；到期日盘后设行权/放弃/自对冲申请短窗口（交易所通常至 15:15-15:30，期货公司 CTP 前置截单常提早至 15:10-15:20）。
  price_limits: 与标的期货涨跌停板绝对变动幅度一致（期权涨停板 = 前结算价 + 标的期货涨跌停板绝对幅，跌停板不低于最小变动价位）；极端行情下虚值期权单日涨幅可超数倍。
  margin_rules: >-
    买方仅付权利金；卖方保证金参照标的期货保证金 + 期权权利金/虚值折算公式（并支持备兑期货+期权/跨式/宽跨式/垂直价差组合保证金优惠）；
    行权后生成期货头寸立即按期货投机保证金比例计收（通常为权利金的 5-20 倍！），买方忘记放弃行权极易瞬间爆仓。
  t_plus_rule: 权利金 T+0 双向回转交易；支持期权行权后期货自对冲（双向持仓自动平掉，节省保证金与隔夜风险）。
  fee_notes: 各所按手收固定权利金交易费与行权履约费；部分流动性极差的远月/深度虚值合约买卖价差可达权利金的 10%-50%（做市商仅义务响应询价 RFQ 而非全链挂厚单）。
  special_mechanics: >-
    (1) 期货本身是标的（Black-76 模型，无持有成本项 r 仅折现），且不同到期月份期权锚定各自对应的不同月份期货价格（例如 M2505 期权锚定 M2505 期货、M2509 期权锚定 M2509 期货——禁止跨月共用同一个主力期货价！）；
    (2) 做市商询价（RFQ）机制：在无挂单或极宽点差行权价上，机构可通过发询价指令召唤做市商临时报价；
    (3) 标的期货处于连续涨跌停封板时，期权市场仍可交易（隐含合成期货价格往往大幅突破期货涨跌停板，构成价格发现但也使期货端 Delta 对冲彻底瘫痪）。
pricing_anchors:
  - order: first_order
    name: 分到期月 Black-76 定价锚、曲率/微笑动力学与算术型（Bachelier）负价适配
    formula_or_mechanism: >-
      每个期权到期月 m 严格锚定其对应标的期货合约价格 F(t, T_m)（非主力连续合约价！）；
      在标准对数正态下遵循 Black-76：C = exp(-rT)[F*N(d1) - K*N(d2)]；
      但在能源等存在极端低价/负油价风险的品种上，需采用算术型（Bachelier / Arithmetic HJM）模型以自然兼容零价与负价边界（参见 arxiv_2610_28071）。
    primary_drivers:
      - 对应月份标的期货价格 F(t, T_m) 与该月独有的现货供需/仓储结构
      - 商品独有的波动率曲面三维度：水平 L_t、偏度比 R_t 与凸度 C_t（农产品/能源常呈显著“正偏/右偏”——怕断货暴涨而非怕暴跌！）
      - 隐含波动率均值回归（log-OU 动力学）与随机 Vol-of-Vol（arxiv_2609_27138）
    blind_spot_if_ignored: >-
      (1) 拿单一主力期货价格给不同到期月的商品期权定价/算 Delta，会把期货跨月月差（Backwardation/Contango）错误扭曲为假 IV 偏离；
      (2) 把股指期权“左偏（Put 贵）”直觉照搬到农产品/有色/能化商品期权（断货风险驱动 Call 远贵于 Put 的右偏结构），导致卖 Call 策略系统性低估向上暴涨尾部风险。
  - order: first_order
    name: 季节性波动率、重大供需报告事件窗与萨缪尔森到期效应
    formula_or_mechanism: >-
      商品期权 IV 强烈受季节性与事件日历支配（如北美大豆/玉米 6-8 月生长期天气升水、每月 USDA 月度供需报告、OPEC+ 会议、国内春节/国庆长假与仓单注销月）；
      同时受萨缪尔森效应驱动，临近到期近月期货波动率抬升。
    primary_drivers:
      - 农产品产区生长关键期天气与 USDA 报告发布前 IV 脉冲（报告落地瞬间 IV Crush 暴跌）
      - 中国长假期间外盘连续开市（3-7 天）引发节前商品期权 IV 普遍显著溢价
    blind_spot_if_ignored: >-
      在 USDA/长假前盲目用过去 20 日低实现波动率判定“期权 IV 过贵”并大举裸卖宽跨式，一旦节假日外盘暴涨暴跌或天气报告超预期即单夜爆仓。
  - order: second_order
    name: 美式提前行权边界（Early Exercise）与被指派随机风险
    formula_or_mechanism: >-
      美式期货期权在深度实值且无风险利率 r > 0 时存在理性提前行权边界（尽早锁定内在价值贴现利息而非等待到期），
      导致美式深度实值期权卖方随时可能在到期日前任意交易日盘后收到交易所随机指派通知，次日开盘账面突然多出高保证金占用的标的期货头寸。
    primary_drivers:
      - 合约实值深度（Delta 接近 ±1.0）、剩余时间价值趋近 0 与无风险利率水平
      - 市场极端流动性枯竭时买方因平仓滑点过高转而选择直接美式提前行权套现
    blind_spot_if_ignored: >-
      按欧式定价模型持有美式深度实值空头期权，突发提前被指派转为裸期货头寸并遭遇隔夜反向跳空或保证金不足强平。
  - order: second_order
    name: 标的期货涨跌停封板下的“合成期货溢价”与 Delta 对冲断裂
    formula_or_mechanism: >-
      当标的期货封死涨停或跌停无法成交时，期权因价格限制相对宽裕仍持续撮合，通过 C - P + K 反推的合成期货价格会显著突破期货停板价；
      此时卖方无法在期货端执行动态 Delta 对冲（买不到涨停期货/卖不出跌停期货），被迫用高滑点期权自对冲或裸扛 Gamma。
    primary_drivers:
      - 标的期货单边市扩板与外盘巨幅跳空（如 2020 原油、2022 沪镍、2024 黄金/碳酸锂暴动）
    blind_spot_if_ignored: >-
      在回测中假定任何时刻都能按标的期货收盘价瞬时完成 Delta 对冲，完全掩盖了商品期货封板期 Delta 对冲彻底瘫痪的真实尾部亏损。
historical_traps:
  - trap_id: OPTCOMM_TRAP_AUTO_EXERCISE_MARGIN_BLOWUP
    event_date: "五大商品所历年到期日高频实盘事故"
    title: 实值商品期权到期自动行权转为期货头寸触发保证金穿透与次日开盘强平
    mechanism: >-
      买方仅用数千元权利金买入多手轻度实值商品期权并持有至到期日收盘（误以为像股指期权一样现金结算差价，或错过期货公司 15:15-15:20 放弃行权截单时间）。
      盘后交易所因“实值额 > 行权费”对其自动行权，直接生成名义市值数十万至上百万元的标的期货持仓，所需期货保证金瞬间飙升 10-30 倍，账户风险度直接爆表至 >200%，次日夜盘/日盘开盘惨遭期货公司市价强平且叠加隔夜跳空穿仓。
    asymmetric_loss_profile: >-
      原本买方最大亏损严格封顶于权利金（有限损失），却因忘记平仓或未及时放弃行权转化为无限亏损的杠杆期货头寸。
    prevention_rule: >-
      系统硬规定：所有非意在接货/接期货头寸的商品期权买方与卖方，必须在到期日前至少 1-2 个交易日（最迟到期日 14:30 前）全部二级市场平仓；
      对确需行权账户强制事前校验“行权后期货保证金占用 + 20% 缓冲”并开通期权自对冲指令。
  - trap_id: OPTCOMM_TRAP_EARLY_EXPIRY_CALENDAR_MIXUP
    event_date: "跨所商品期权策略常见运维与回测错位"
    title: 混淆五大期货所提前 1 个月到期日规则导致信号失效与残仓忘平
    mechanism: >-
      误把期货合约交割月（如 05 合约在 5 月到期）当成期权到期日，忽视大商所 05 期权实际在 4 月第 12 个交易日即到期、广期所 05 期权在 4 月第 5 个交易日就已到期！
      或者套用股指期权“第三周五/第四周三”规律排程，结果提前数周突然到期触发自动行权或策略在错误时间窗口计算剩余期限 T。
    asymmetric_loss_profile: >-
      不仅导致 BS/Black-76 计算出的 IV 与 Theta 全面失真（剩余期限算错 20-35 天！），更直接引发到期日漏平仓事故。
    prevention_rule: >-
      必须维护精确到每一张合约的五大所官方到期日主表（禁止由合约月份代码硬推到期日！），并内置 T-3 / T-1 强制移仓告警。
  - trap_id: OPTCOMM_TRAP_RIGHT_TAIL_SQUEEZE_AND_LIMIT_LOCK
    event_date: "2020-04 原油/能化暴跌、2022-03 沪镍三板、2024 黄金/集运/纯碱急涨"
    title: 商品“怕涨不怕跌”右偏逼空与期货封板导致 Delta 对冲通道瞬间熔断
    mechanism: >-
      商品库存枯竭或地缘突发冲击（俄乌冲突、产区极端旱灾、OPEC 减产）引发标的期货连续涨停封死，期权看涨合约 IV 暴涨数倍且深度虚值变实值；
      期权卖方试图买入标的期货做 Delta 对冲却面临一字涨停根本买不到，期权盘口流动性同步抽干，卖方被困在负 Gamma 陷阱中承受连环暴击。
    asymmetric_loss_profile: >-
      与股指期权截然相反，商品期权卖 Call 往往比卖 Put 更危险（价格下跌有生产成本底，上涨在低库存逼仓下无上限！）。
    prevention_rule: >-
      严禁在低显性库存/高虚实盘比/强 Backwardation 品种上裸卖虚值 Call；任何商品期权卖方必须构建带远端买翼保护的价差结构，且在标的期货封板压力测试下验证对冲中断最大回撤。
  - trap_id: OPTCOMM_TRAP_OTM_ILLIQUIDITY_SLIPPAGE
    event_date: "中国商品期权全品种常态化微观结构特征"
    title: 非主力月份与虚值/深实值合约流动性荒漠导致中间价回测严重虚高
    mechanism: >-
      国内商品期权成交量高度集中在当前唯一主力期货月份的平值附近 3-5 档行权价（约占全链 80%+ 成交量）；
      其余非主力月份、深虚值或深实值合约全天成交仅寥寥数手，买卖价差高达 15%-50% 且挂单薄如纸。
    asymmetric_loss_profile: >-
      在中间价或收盘结算价上回测跨月日历价差（Calendar Spread）或全链因子排序，实盘一旦下单即被宽买卖价差吞噬数倍预期收益。
    prevention_rule: >-
      强制实施严格合约流动性滤网（仅交易主力到期月、Delta ∈ [0.15, 0.85]、日成交量与买卖价差达标合约），回测统一按买一/卖一真实吃单价或保守滑点撮合。
mandatory_data_contract:
  - field_id: optcomm_full_chain_quotes_and_calendar
    name: 五大期货所商品期权全链行情、买卖一档、OI、精确到期日与美式/欧式属性主表
    importance: mandatory
    local_status: missing_critical
    local_lake_path: MISSING_LOCALLY（本地尚无五大所商品期权历史全链数据湖，仅存底层标的期货全量日线与部分学术/规则研报）
    exact_columns:
      - option_id
      - exchange_id
      - underlying_futures_id
      - trading_day
      - call_put
      - exercise_style
      - strike
      - expiry_date
      - close
      - settle
      - bid1
      - ask1
      - volume
      - open_interest
    update_freq: daily
    caveat: 设计任何中国商品期权实盘或正式回测策略前的绝对阻塞项，必须包含真实 bid1/ask1 与各所精确官方 expiry_date。
  - field_id: optcomm_underlying_all_futures_contracts
    name: 对应单一到期月份标的期货合约全合约日行情（配套交易所逐日涨跌停/保证金参数表，严禁仅用主力连线！）
    importance: mandatory
    local_status: live
    local_lake_path: /home/xav/project/commodity_daily_data/commodity_futures_daily.parquet
    exact_columns:
      - TradingDay
      - ExchangeID
      - ProductID
      - InstrumentID_Std
      - SettlementPrice
      - ClosePrice
      - PreSettlementPrice
      - VolumeSingleSide
      - OpenInterestSingleSide
    update_freq: daily
    caveat: 本地已拥有 1,374,296 行五大所 80 品种全合约日行情；配套 /home/xav/project/commodity_daily_data/commodity_exchange_params_daily.parquet（1,138,708 行 SHFE/INE/CZCE 官方逐日 spec_margin_ratio / limit_up_pct / limit_down_pct，DCE/GFEX 静态降级）；必须按 InstrumentID_Std 精确关联对应月份期货而非主力连续价。
  - field_id: optcomm_iv_surface_and_margin_rules
    name: 分到期月无套利 IV 曲面（含美式提前行权定价/二叉树）、Greeks 与卖方/组合保证金参数
    importance: mandatory
    local_status: missing_critical
    local_lake_path: MISSING_LOCALLY（依赖 optcomm_full_chain_quotes_and_calendar 补采后经美式 BAW/二叉树与 Black-76 曲面引擎计算）
    exact_columns:
      - option_id
      - trading_day
      - iv_mid
      - delta
      - gamma
      - vega
      - theta
      - early_exercise_premium
      - seller_margin_cny
    update_freq: daily
    caveat: 美式期权不可直接套用欧式 Black-76 算深实值价格与提前行权边界，强阻塞。
  - field_id: optcomm_event_calendar_and_rf
    name: 无风险利率、中/外盘法定假日日历与农产品/能源关键供需事件日历（USDA / OPEC+ / 仓单注销）
    importance: recommended
    local_status: partial
    local_lake_path: /home/xav/project/macro_cross_asset_data/risk_free_rates_daily.parquet
    exact_columns:
      - trading_day
      - SHIBOR_3M
      - DR007_fixing
      - rf_benchmark_daily
    update_freq: daily
    caveat: 本地利率（risk_free_rates_daily.parquet）与中美假日（trading_calendars_cn_hk_us.parquet 中 is_cn_open / is_us_open）已完备；USDA/OPEC+ 及气象事件日历（event_flag_usda_opec）缺失，需在农产品/能化期权上线前补齐。
regime_guardrails:
  - guardrail_id: OPTCOMM_GR_NO_EXPIRY_AUTO_EXERCISE_SURPRISE
    indicator: 距精确官方到期日天数（DTE）与账户行权后期货保证金覆盖倍数
    normal_regime: 策略在 DTE >= 2 时主动平仓移仓，零意外自动行权头寸
    extreme_threshold: 持仓进入 DTE <= 1（或到期日 14:30 仍存未平实值买方/卖方仓位）且无明确接期货意图或期货保证金冗余 < 1.5 倍
    action_rule: 强制在到期日 14:30 前完成二级市场平仓（或开通自对冲并在期货公司截止时间前提交放弃行权指令），杜绝自动行权保证金穿透爆仓。
    rationale: 防范国内商品期权实盘最高发的低级致命事故（买方权利金变 20 倍保证金期货头寸强平）。
  - guardrail_id: OPTCOMM_GR_LOW_INVENTORY_NO_NAKED_CALL
    indicator: 标的期货期限结构（RollYieldAnn 极度 Backwardation）与显性库存/仓单分位
    normal_regime: 期限结构温和、库存充足、期货无连续涨跌停风险
    extreme_threshold: 标的处于深度 Backwardation（年化展期 > +15%）或显性库存处于历史极低 10% 分位，或已触发单边市扩板
    action_rule: 严禁裸卖看涨期权（Call）或无保护宽跨式；仅允许带远端买翼保护的价差或做多右尾波动率策略。
    rationale: 商品库存见底时向上逼空无顶且标的期货封涨停会彻底掐断 Delta 对冲通道。
  - guardrail_id: OPTCOMM_GR_LIQUIDITY_AND_SPREAD_GATE
    indicator: 合约日成交量、持仓量 OI、相对买卖价差 (ask1-bid1)/mid 与绝对 Delta 区间
    normal_regime: 主力期货对应到期月、0.15 <= |Delta| <= 0.85、相对买卖价差 < 3%
    extreme_threshold: 相对买卖价差 > 5%、或 5 日日均成交量 < 200 手、或非主力远月合约
    action_rule: 硬过滤出信号生成与自动交易池；若确需平仓深实值/僵尸合约，优先使用交易所 RFQ 询价或通过美式行权 + 期货自对冲退出而非市价单砸盘。
    rationale: 避免被流动性荒漠中的巨幅买卖价差洗劫。
  - guardrail_id: OPTCOMM_GR_PRE_HOLIDAY_AND_EVENT_SHORT_VOL
    indicator: 距中国法定长假（>=3 天）或 USDA/OPEC+ 重大事件窗口天数
    normal_regime: 常规非事件周
    extreme_threshold: 长假前 2 日（外盘连续交易 3-7 天）或重大供需报告发布前 24 小时
    action_rule: 削减净 Short Vega 与 Short Gamma 敞口至常规的 40%-50% 并确保远端保护翼完整覆盖 ±12% 外盘跳空区间。
    rationale: 防止长假期间外盘大幅跳空引发节后开盘标的期货封板与期权卖方穿仓。
design_checklist:
  - check_id: OPTCOMM_CHK_01_EXACT_EXCHANGE_EXPIRY_AND_STYLE
    severity: blocker
    category: 交易所到期日与美式提前行权规则
    question: 系统是否按单张合约精确加载五大期货所各自提前 1-2 个月的官方到期日（禁止由合约月份硬推，注意 CZCE PX/AP/CJ 与 DCE 系列期权差异）及现行全美式行权属性（含 2021-11 前历史 CU/AU 欧式断层）？
    required_evidence: 展示五大所到期日校验表与美式提前行权定价模型（如 BAW/二叉树）校验误差。
    failure_consequence: 剩余期限 T 算错 20-50 天导致 IV/Greeks 全面失真，并造成实盘到期日漏平仓与美式提前被指派意外风险。
    linked_data_fields:
      - optcomm_full_chain_quotes_and_calendar
      - optcomm_iv_surface_and_margin_rules
  - check_id: OPTCOMM_CHK_02_AUTO_EXERCISE_MARGIN_LOCK
    severity: blocker
    category: 自动行权保证金穿透防护
    question: 策略是否内置到期日前提前平仓硬规则（最迟到期日 14:30）及行权后标的期货保证金穿透压力校验与自对冲配置？
    required_evidence: 交易风控配置中明确定义 DTE <= 1 自动平仓逻辑、放弃行权截止前置时间与最坏指派期货保证金占用测算。
    failure_consequence: 买方实值期权自动行权转为杠杆期货头寸引发保证金穿透 10-30 倍并遭次日开盘强平。
    linked_data_fields:
      - optcomm_full_chain_quotes_and_calendar
      - optcomm_underlying_all_futures_contracts
  - check_id: OPTCOMM_CHK_03_MATCH_EXACT_UNDERLYING_MONTH
    severity: blocker
    category: 标的期货月份严格绑定
    question: 每张商品期权的定价、IV 反解与 Delta 对冲是否严格绑定其对应的单一月份期货合约 F(t, T_m)，而非主力连续合约？
    required_evidence: 验证合约关联键为 exact underlying_futures_id（如 M2505 期权仅关联 M2505 期货），并对能源类评估算术型/负价边界稳健性。
    failure_consequence: 期货跨月基差（Backwardation/Contango）会直接污染 IV 与 Delta 估计，制造灾难性错误对冲。
    linked_data_fields:
      - optcomm_full_chain_quotes_and_calendar
      - optcomm_underlying_all_futures_contracts
  - check_id: OPTCOMM_CHK_04_LIMIT_LOCK_HEDGE_BREAK_AND_RIGHT_TAIL
    severity: critical
    category: 涨跌停封板对冲中断与右尾逼空
    question: 卖方策略是否经过“标的期货连续封板导致 Delta 对冲中断”压力测试，并对低库存/深度 Backwardation 品种禁用裸卖 Call？
    required_evidence: 输出标的涨跌停封板情景下的裸 Gamma 亏损分布与远端买翼保护配置表。
    failure_consequence: 遭遇低库存逼仓或地缘冲击时无法通过期货对冲 Delta，卖 Call 组合瞬间穿仓。
    linked_data_fields:
      - optcomm_underlying_all_futures_contracts
      - optcomm_iv_surface_and_margin_rules
  - check_id: OPTCOMM_CHK_05_LIQUIDITY_AND_BID_ASK_EXEC
    severity: critical
    category: 虚实值流动性与实盘滑点
    question: 策略是否限制在主力月份高流动性 Delta 区间（如 0.15-0.85），并以真实买卖一档价差撮合而非理论结算价/中间价？
    required_evidence: 给出全链路过滤后的平均相对买卖价差与成交量覆盖统计。
    failure_consequence: 在非主力月或深虚值流动性荒漠中产生无法实盘成交的纸面利润。
    linked_data_fields:
      - optcomm_full_chain_quotes_and_calendar
authoritative_reports:
  - doc_id: arxiv_2609_27138
    role: 商品期权波动率曲面随机波动率与微笑动力学前沿实证
    takeaway: Rice University（2026）基于 12 年大豆期权波动率曲面证实商品 IV 水平、偏度比与凸度均为正且右偏，最优动力学为 log-OU 而非标准 CIR，揭示商品期权右偏与 Vol-of-Vol 结构。
  - doc_id: arxiv_2610_28071
    role: 商品期货、香草期权与跨期价差期权（CSO）算术型定价模型
    takeaway: 哥本哈根大学（2026）构建可分离算术型（Bachelier）多因子随机波动率 HJM 期限结构框架，自然兼容 2020 负油价与跨月波动率驼峰结构。
  - doc_id: gh_svi_vol_surface_python_2026
    role: 无套利波动率曲面构建与高阶 Greeks 工程审计
    takeaway: 详审 SVI/SSVI 静态无套利约束与数值稳定高阶 Greeks 计算实现，适用于商品期权分到期月曲面拟合。
  - doc_id: wx_panda_options_p3_greeks_emm
    role: Greeks 交易台实务与流动性挤压机制
    takeaway: 拆解做市商在低流动性虚实值翼部定价与极端行情下的 Delta/Vega 挤压风险。
  - doc_id: gh_pfhedge_pfnet
    role: 交易成本与无交易带宽深度对冲框架（PFHedge）
    takeaway: 审计 Whalley-Wilmott 渐近最优无交易带宽与神经网络深度对冲，直接解决商品期权高价差下的动态 Delta 对冲频率权衡。
  - doc_id: paper_schneider_tavin_2015_seasonal_sv
    role: 商品季节性随机波动率与萨缪尔森到期效应理论基石
    takeaway: 解析刻画农产品与能源期货的季节性方差周期与到期波动率放大效应，是商品期权期限结构建模必读基础。
exchange_rulebooks:
  - exchange: SHFE / INE
    title: 上海期货交易所与上海国际能源交易中心期权交易管理办法及各品种期权合约细则
    url_or_ref: https://www.shfe.com.cn/ · https://www.ine.cn/
    key_clauses: 现行全品种均为美式期权（铜/黄金期权已于 2021-11-16 起由欧式统调为美式）；SHFE 交割月前1月倒数第5交易日到期、INE SC 原油为交割月前1月倒数第13交易日（期货最后交易日前第12日）到期；实值额>行权费自动行权；到期日 15:30 申请截止。
  - exchange: DCE / CZCE / GFEX
    title: 大商所、郑商所、广期所期权交易管理办法与行权/自对冲细则
    url_or_ref: https://www.dce.com.cn/ · https://www.czce.com.cn/ · https://www.gfex.com.cn/
    key_clauses: 全美式期权；DCE 常规前1月第12交易日（系列期权前2月第12日）、CZCE 常规前1月第15日历日前倒数第3交易日（PX/AP/CJ 等前2月最后日历日前倒数第3日）、GFEX 前1月第5交易日到期（GFEX 无夜盘）；盘后 15:15-15:30 取消自动行权与自对冲申报规则。
dossier_rel_path: asset_dossiers/options_commodity.md
---

# 中国商品期货期权（五大期货所：行权 / 提前到期 / 保证金穿透）标的机理与建模必查手册

> **核心警示**：商品期权与股指/ETF 期权是两类截然不同的生物——它的标的是**单一到期月的期货合约**、到期日**比期货交割月提前约 1–2 个月且五大所及分品种各不相同**、**现行全市场统一为美式可随时提前行权**、且到期实值自动行权直接变成**需要 10–30 倍保证金的期货头寸**。本地目前尚无五大所商品期权历史全链数据（`missing_critical`），**正式策略研发前必须先补采全链数据与精确到期日主表**。

---

## 1. 合约物理与交易所制度规则

### 1.1 五大商品期货交易所期权核心规则对照表

| 交易所 | 代表期权品种 | 行权方式（现行） | 最后交易日 / 到期日（核心差异！） | 盘后行权/放弃窗口 | 夜盘与特殊制度 |
| :--- | :--- | :---: | :--- | :---: | :--- |
| **SHFE 上期所** | `AU, CU, AL, ZN, NI, SN, RU, RB, AG, AO` | **全美式**（`AU/CU` 2021-11-16 起由欧式统调为美式） | 标的期货交割月前一个月的**倒数第 5 个交易日** | 至 `15:30`（期货公司常前置至 `15:15-15:20`） | 同步对应期货夜盘（23:00/01:00/02:30） |
| **INE 上期能源** | `SC, LU, NR, BC` | **全美式** | `SC` 原油为交割月前第一月**倒数第 13 个交易日**（期货最后交易日前第 12 日）；`LU` 倒数第 10 日；`BC/NR` 倒数第 5 日 | 至 `15:30` | `SC` 夜盘至 `02:30` |
| **DCE 大商所** | `M, C, I, P, PG, L, V, PP, EG, EB, LH` | **全美式** | 常规：交割月前一个月的**第 12 个交易日**（系列期权：前两个月第 12 日） | 至 `15:15-15:30`（支持自对冲） | 多数至 `23:00`；`LH` 等无夜盘 |
| **CZCE 郑商所** | `SR, CF, TA, MA, RM, OI, SA, FG, PX` | **全美式** | 常规：前 1 月第 15 日历日（含）前**倒数第 3 交易日**；**`PX/AP/CJ` 等**：前 2 月最后日历日（含）前倒数第 3 交易日 | 至 `15:15-15:30`（对冲可设长期有效） | 多数至 `23:00`；`AP/UR` 等无夜盘 |
| **GFEX 广期所** | `SI, LC, PS, PT, PD` | **全美式** | 标的期货交割月前一个月的**第 5 个交易日** | `15:00-15:15` 取消自动行权窗 | **全品种无夜盘** |

### 1.2 自动行权与“保证金穿透”致命机制
- **自动行权触发条件**：到期日收盘后，若未在截单时间前提交放弃行权申请，凡满足**实值额（Call: `Settle_fut - K`；Put: `K - Settle_fut`）> 交易所行权手续费**的持仓均被交易所**自动行权**。
- **后果**：期权并非现金差价结算，而是 **1:1 直接转化为对应月份的标的期货多头或空头持仓**，所需期货保证金常为原期权权利金的 **10–30 倍**！账户资金不足直接触发强平甚至隔夜穿仓。

---

## 2. 一阶与二阶定价锚及核心驱动因素

1. **一阶锚 — 分到期月期货绑定（Black-76 / 美式 BAW / 算术 Bachelier）**：
   - 严禁跨月共用“主力连续期货价格”：`M2505` 期权必须严格锚定 `M2505` 期货、`M2509` 期权严格锚定 `M2509` 期货！
   - 与权益期权“怕跌左偏”不同，商品期权因**低库存断货暴涨风险**天然呈现显著**右偏微笑**（Call IV > Put IV，`arxiv_2609_27138`）；能源等品种需用算术型 Bachelier/HJM 模型防范负价边界崩溃（`arxiv_2610_28071`）。
2. **一阶锚 — 强季节性波动与供需事件脉冲**：农产品北美/国内生长期（6–8 月）、USDA 月报、OPEC+ 会议与中国法定长假前均存在显著的确定性 IV 溢价与落地后 IV Crush（`paper_schneider_tavin_2015_seasonal_sv`）。
3. **二阶锚 — 美式随机提前行权指派 & 标的期货封板对冲中断**：
   - 美式深度实值空头随时可能在盘后被买方提前行权指派变为裸期货持仓；
   - 当标的期货封死涨跌停板时，期货端无法成交致使 Delta 动态对冲瞬间瘫痪，期权盘面合成期货大幅偏离停板价。

---

## 3. 历史真实踩坑案例与非对称死亡陷阱

1. **买方忘弃实值期权遭自动行权保证金穿透强平**：仅花数千元权利金买轻度实值期权，误以为现金结算或错过 `15:15` 放弃截单，盘后自动变成百万元名义市值期货头寸，风险度飙破 200%，次日开盘惨遭强平穿仓。
2. **混淆五大所提前 1 个月到期日**：按期货交割月或股指期权“第三周五”错算到期日，既把剩余期限 $T$ 算错 20–35 天摧毁全链 IV/Greeks，又造成到期漏平仓事故。
3. **低库存逼空右尾爆炸 + 期货封板对冲失灵**：2020 原油、2022 沪镍三连涨停与 2024 黄金/碳酸锂暴动中，卖 Call 面临无上限上涨风险叠加期货封板买不到对冲腿，裸卖方瞬间穿仓。
4. **虚值/非主力月流动性荒漠陷阱**：80%+ 成交集中于唯一主力月平值 3–5 档，其余合约点差高达 15%–50%，中间价回测利润实盘全部被冲击吞噬。

---

## 4. 实盘必接字段清单（Mandatory Data Contract）

| 字段 ID | 数据内容 | 级别 | 本地状态 | 本地数据湖路径 | 核心校验列 | 口径说明与缺口警示 |
| :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| `optcomm_full_chain_quotes_and_calendar` | 五大期货所商品期权全链行情、买卖一档、OI、精确到期日与美/欧式属性 | **Mandatory** | **`missing_critical`** | `MISSING_LOCALLY`（待采买） | `option_id, exchange_id, underlying_futures_id, exercise_style, strike, expiry_date, bid1, ask1, volume, open_interest` | **强阻塞项**：缺真实全链与官方精确到期日严禁上线商品期权策略 |
| `optcomm_underlying_all_futures_contracts` | 单一到期月份标的期货全合约日行情（配套逐日参数表） | **Mandatory** | **`live`** | `/home/xav/project/commodity_daily_data/commodity_futures_daily.parquet` | `TradingDay, ExchangeID, ProductID, InstrumentID_Std, SettlementPrice, ClosePrice, PreSettlementPrice, VolumeSingleSide, OpenInterestSingleSide` | 本地已备齐 1,374,296 行 80 品种全合约，配套 `commodity_exchange_params_daily.parquet`（1,138,708 行官方逐日保证金与涨跌停）；严禁用主力连线替代单月标的 |
| `optcomm_iv_surface_and_margin_rules` | 美式无套利 IV 曲面、Greeks、提前行权溢价与保证金参数 | **Mandatory** | **`missing_critical`** | `MISSING_LOCALLY`（待全链入库后构建） | `iv_mid, delta, gamma, vega, theta, early_exercise_premium, seller_margin_cny` | **强阻塞项**：全美式合约须用 BAW/二叉树而非欧式 Black-76 估深实值 |
| `optcomm_event_calendar_and_rf` | 无风险利率、中美假日日历与 USDA/OPEC+ 供需报告日历 | Recommended | **`partial`** | `/home/xav/project/macro_cross_asset_data/risk_free_rates_daily.parquet` | `trading_day, SHIBOR_3M, DR007_fixing, rf_benchmark_daily` | 利率与 `trading_calendars_cn_hk_us.parquet` 假日本地已完备；USDA/OPEC+ 历史事件日历待补 |

---

## 5. Regime 极端分位风控护栏建议

1. **杜绝意外自动行权强平（`OPTCOMM_GR_NO_EXPIRY_AUTO_EXERCISE_SURPRISE`）**：所有无接期货意图头寸最迟在到期日 `14:30` 前二级市场清仓（常规在 `DTE >= 2` 移仓）；需行权户事前硬核验 `1.5x` 期货保证金冗余并启用自对冲。
2. **低库存逼空禁裸卖 Call（`OPTCOMM_GR_LOW_INVENTORY_NO_NAKED_CALL`）**：深度 Backwardation（年化展期 `>+15%`）、库存处于历史 `<10%` 低位或单边市扩板品种严禁裸卖看涨期权，强制带买翼封顶。
3. **流动性与点差硬滤网（`OPTCOMM_GR_LIQUIDITY_AND_SPREAD_GATE`）**：限定主力月、`0.15 <= |Delta| <= 0.85`、相对买卖价差 `<3%`；深实值平仓流动性极差时改用 RFQ 询价或美式行权+期货自对冲退出。
4. **长假与事件窗卖方降权（`OPTCOMM_GR_PRE_HOLIDAY_AND_EVENT_SHORT_VOL`）**：中国长假前 2 日及 USDA/OPEC+ 报告前 24 小时将净 Short Vega/Gamma 压至常规 40%–50% 并配齐远翼保护。

---

## 6. 权威溯源研报与交易所手册索引

### 6.1 Research_KB 库内核心锚定研报
- [`arxiv_2609_27138`] Rice University（2026）：*Surface-Driven Stochastic Volatility for Commodity Options* —— 商品期权右偏微笑与 log-OU 波动率动力学实证。
- [`arxiv_2610_28071`] 哥本哈根大学（2026）：*Arithmetic Models for Commodity Futures, Vanilla, and Calendar Spread Options* —— 兼容负价的算术型商品期权与跨期价差期权定价。
- [`paper_schneider_tavin_2015_seasonal_sv`] 商品季节性随机波动率与萨缪尔森到期效应理论基石；[`gh_svi_vol_surface_python_2026`] 无套利曲面源码审计；[`gh_pfhedge_pfnet`] PFHedge 无交易带宽深度对冲；[`wx_panda_options_p3_greeks_emm`] 交易台 Greeks 与流动性挤压。

### 6.2 官方交易所规则手册
- 上期所（`shfe.com.cn`）、上期能源（`ine.cn`）、大商所（`dce.com.cn`）、郑商所（`czce.com.cn`）、广期所（`gfex.com.cn`）最新《期权交易管理办法》与各品种期权合约细则。
