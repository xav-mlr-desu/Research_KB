---
schema_version: "2.0"
dossier_id: dossier_options_equity
asset_id: options_equity
title_zh: 中国股指与 ETF 期权（IO/HO/MO & 沪深 ETF 期权）标的机理与建模必查手册
title_en: China Equity Index & ETF Options (CFFEX IO/HO/MO & SSE/SZSE ETF Options) Asset Dossier
status: active
version: "1.0.0"
last_verified_date: "2026-12-27"
market_region: cn_onshore
exchanges:
  - SSE
  - SZSE
  - CFFEX
instruments:
  - SSE_50ETF_OPT
  - SSE_300ETF_OPT
  - SSE_500ETF_OPT
  - SSE_STAR50_OPT
  - SZSE_300ETF_OPT
  - SZSE_500ETF_OPT
  - SZSE_CHINEXT_OPT
  - CFFEX_IO
  - CFFEX_HO
  - CFFEX_MO
target_desks:
  - options
  - cn_equity
  - multi_asset
sub_sectors:
  - 沪深 ETF 期权（欧式实物交割、第四周三到期、分红调整合约单位与行权价）
  - 中金所股指期权 IO/HO/MO（欧式现金交割、第三周五到期、最后 2 小时算术平均结算）
summary: >-
  中国权益期权分“沪深 ETF 期权（欧式实物交割、第 4 周三到期）”与“中金所 IO/HO/MO 股指期权（欧式现金交割、第 3 周五到期）”两大体系，
  本质是对隐含波动率曲面（IV Surface：水平、偏度 Skew、期限结构与曲率）、二阶凸性（Gamma/Vanna/Charm）及尾部方差风险溢价（VRP）的非线性定价。
  建模必须彻底杜绝四大致命盲区：(1) 忽视 ETF 现金分红会同时调大合约单位并产生流动性极差的“A 字头非标准合约”及备兑补券强平；
  (2) 忽视 Short Gamma 在极端拉升/暴跌（如 2019-02-25 192 倍末日轮、2024-09-24 暴力拉升）下的非线性无限亏损；
  (3) 忽视组合策略保证金在到期日前自动解除引发的保证金瞬时暴增；(4) 忽视 Pin Risk 与 ETF 实物行权 E+1/E+2 隔夜标的跳空风险。
contract_mechanics:
  settlement_type: >-
    (1) 沪深 ETF 期权（50ETF/300ETF/500ETF/科创50/创业板等）：欧式期权、实物交割（行权日 E 日申报，E+1 日交收，认购行权所得 ETF 自 E+2 日起方可卖出！）；
    (2) 中金所股指期权（IO 沪深300 / HO 上证50 / MO 中证1000）：欧式期权、现金交割（行权交割结算价为到期日标的指数最后 2 小时算术平均价，同股指期货）。
  multiplier_and_tick: >-
    ETF 期权：标准合约单位 10,000 份 ETF（除息调整后变为非整数万份！），最小变动价位 0.0001 元（1 元/跳）；
    股指期权 IO/HO/MO：合约乘数 100 元/指数点（为股指期货 IF/IH 的 1/3、IC/IM 的 1/2），最小变动价位 0.2 点（20 元/跳）。
  trading_hours: 日盘 09:30-11:30、13:00-15:00（开盘集合竞价 09:15-09:25，收盘集合竞价 14:57-15:00；ETF 期权行权申报可延至 15:30）；无夜盘。
  price_limits: >-
    ETF 期权与股指期权均有严格涨跌停公式（如 IO 最大涨幅/跌幅围绕上一交易日标的指数收盘价 ±10% 与合约前结算价核算）；
    ETF 期权设盘中熔断机制（价格较参考价波动 >=50% 且 >=5 个最小报价单位触发 3 分钟集合竞价熔断）。
  expiry_delivery_rules: >-
    ETF 期权：合约月份为当月、下月及随后两个季月（4 个月），到期日/最后交易日/行权日为到期月第四个星期三（遇假日顺延）；
    股指期权 IO/HO/MO：合约月份为当月、下 2 个月及随后 3 个季月（6 个月！），到期日/最后交易日为到期月第三个星期五（遇假日顺延）。
  dividend_adjustment_rules: >-
    核心中国特色规则（经 SSE 官网直接核验）：ETF 发生现金分红除息时，未到期合约同时调整合约单位与行权价：
    新合约单位 = round(原合约单位 * 除息前收盘价 / (除息前收盘价 - 现金红利))；
    新行权价 = round(原行权价 * 原合约单位 / 新合约单位, 3)；
    调整后合约代码第 12 位由 M 变为 A（再次分红变 B），同时加挂一套全新 10,000 份标准 M 合约；
    备兑开仓（Covered Call）持有人必须在除息日当天补足新增 ETF 份数，否则面临备兑证券不足强行平仓！
  margin_and_portfolio_margin: >-
    买方仅付权利金无保证金；卖方缴纳履约保证金（随标的价格与虚实值非线性动态计算，实盘券商再加系数）；
    沪深交易所与中金所均支持组合策略保证金（牛/熊市垂直价差、跨式/宽跨式空头、认购备兑等大幅降低保证金占用），
    但组合保证金在到期日前自动解除恢复单腿计收（极易在到期周引发账户保证金率瞬间爆表触发强平！）。
  t_plus_rule: 权利金二级市场 T+0 双向回转交易（买开/卖开/买平/卖平）；注意 ETF 实物行权所得股票仍受 T+1 限制（E+2 方可卖）。
  fee_notes: ETF 期权双边固定按张收费（典型 1.7-5 元/张，券商卖开常免经手费鼓励流动性）；深度虚值低价合约（如 0.0010 元 = 10 元/张）固定手续费占比极高（可高达 20%-50%！）。
  special_mechanics: >-
    (1) 沪深 ETF 期权支持“行权指令合并申报”，节省一买一卖资金与证券占用；
    (2) 非标准 A/B 字头合约不再加挂新行权价且日终持仓归零次日摘牌，流动性极差、买卖价差远宽于标准 M 合约；
    (3) 个人投资者实行三级交易权限分级管理（一级仅备兑/保险、二级买方、三级卖方裸开仓）。
pricing_anchors:
  - order: first_order
    name: 无套利隐含波动率曲面（IV Surface：ATM Level、Skew、Term Structure）与 VRP
    formula_or_mechanism: >-
      Black-76 / SVI / SSVI 参数化曲面须严格满足日历无套利与蝶式无套利（局部总方差单调与密度非负，见 gh_svi_vol_surface_python_2026）；
      方差风险溢价 VRP = E^Q[RV] - E^P[RV] ≈ IV^2 - RV^2（中国版 C-VIX 与 SKEW 指数刻画全市场恐慌与左尾偏度溢价）。
    primary_drivers:
      - 标的已实现波动率（RV）与未来重大宏观/政策事件预期（隐含事件跳空方差）
      - 买方保险需求（机构买 Put 防暴跌 / 散户抢购虚值 Call 赌暴涨引发中国独有的“右偏/微笑双翼翘起”现象）
      - 场外雪球/定制衍生品对冲盘向场内传导的 Vega 与 Skew 供需失衡
    blind_spot_if_ignored: >-
      (1) 用单一平值 BS 常数波动率给全链定价会制造严重静态套利假信号；
      (2) 照搬美股“永久左偏（Put IV >> Call IV）”假设到中国 ETF 期权会彻底错判：A 股牛市/政策暴涨期经常出现“正偏/右偏（Call IV 远高于 Put IV）”！
  - order: first_order
    name: 一阶与二阶希腊字母 PnL 归因（Delta / Gamma / Theta / Vega / Rho）
    formula_or_mechanism: >-
      dV ≈ Delta*dS + 0.5*Gamma*(dS)^2 + Theta*dt + Vega*dσ + Vanna*dS*dσ + 0.5*Volga*(dσ)^2 + Charm*dS*dt；
      动态复制本质决定 Short Gamma = 赚取 Theta 时间价值但暴露于 (RV^2 - IV^2) 的二次变差风险（熊猫讲期权上篇核心定理）。
    primary_drivers:
      - 剩余到期天数 DTE（临近到期平值 Gamma 趋向无穷大、Theta 衰减加速）
      - 标的波动率与涨跌方向的相关性（Spot-Vol Correlation / Vanna 效应）
    blind_spot_if_ignored: >-
      只看 Delta 中性而忽略 Gamma 爆炸与 Vanna/Volga 交叉风险的卖方策略，在平时稳赚 Theta 小钱，遇到一次单日 4%-8% 跳空即亏光数年全部权利金。
  - order: second_order
    name: 做市商 Gamma 暴露（GEX）与到期周 Pin Risk（钉住风险）
    formula_or_mechanism: >-
      当做市商整体处于 Net Long Gamma（正 GEX）时，做市商“跌买涨卖”动态对冲压制标的日内波动；
      当处于 Net Short Gamma（负 GEX）时，做市商“追涨杀跌”放大标的日内趋势与尾部踩踏；
      到期日标的收盘悬停在主力行权价附近（Pin Risk）导致卖方无法提前确定是否会被指派行权，进而暴露于 E+1 跳空风险。
    primary_drivers:
      - 各行权价未平仓合约分布（OI by Strike）与做市商净头寸方向
      - 临近到期最后 3 个交易日平值附近 Gamma 高度集中
    blind_spot_if_ignored: >-
      在到期日持有平值附近空头期权硬扛至 15:00，即便收盘看似虚值 0.1%，仍可能因盘中指派不确定性或 ETF 实物交收次日暴跌遭受意外巨额方向性敞口。
  - order: second_order
    name: 期货/合成远期隐含贴水（Forward Price）与股息除权映射
    formula_or_mechanism: >-
      看涨看跌平价：C - P = exp(-rT) * (F_synth - K)；
      必须从同到期日平值 Call-Put 平价反推出真实合成远期价格 F_synth（隐含了市场定价的贴水与预期分红），再反解每张合约的 IV，
      而绝不能直接拿现货指数 S 算 IV（否则深贴水期 Put IV 被严重虚高、Call IV 被严重虚低！）。
    primary_drivers:
      - 股指期货/ETF 融券贴水结构（IM/IC 深贴水直接映射至 MO/500ETF 期权合成期货）
      - ETF 预期现金分红日与合约 A 字头调整前后价差摩擦
    blind_spot_if_ignored: >-
      直接拿现货价 S 代替合成远期 F_synth 反算 IV，在 IC/IM 年化 -10% 贴水环境下会算出完全错误的 Delta（偏差 0.05-0.15）与假 Skew 套利信号。
historical_traps:
  - trap_id: OPTEQ_TRAP_2019_192X_LOTTERY_BLOWUP
    event_date: "2019-02-25（50ETF购2月2800 单日暴涨 192 倍）"
    title: 2019-02-25 末日轮虚值认购单日暴涨 192 倍与裸卖虚值 Call 穿仓事故
    mechanism: >-
      2019 年 2 月 25 日（2 月合约到期前 2 天）A 股放量暴涨逾 5%，上证 50ETF 暴涨 7.56%，
      原本仅值 0.0003 元（3 元/张）的深度虚值末日认购合约“50ETF购2月2800”单日飙升至 0.0581 元，单日暴涨 192.67 倍！
      大量“捡烟蒂”裸卖深度虚值认购赚取微薄权利金的账户在一天内保证金击穿爆仓、强平盘踩踏进一步推升买价。
    asymmetric_loss_profile: >-
      卖方最大盈利仅 3 元/张，单日实际亏损却达 580+ 元/张（赔率近 1:200），且熔断与流动性枯竭令盘中止损根本买不回。
    prevention_rule: >-
      严禁任何无保护的裸卖深度虚值末日轮（DTE <= 5）；所有期权卖方策略必须强制配买远端保护翼（构建价差/铁鹰封死最大亏损）或严格遵守 Kelly/VIX 仓位缩放与强止损。
  - trap_id: OPTEQ_TRAP_2024_924_RIGHT_SKEW_EXPLOSION
    event_date: "2024-09-24 至 2024-10-08（924 暴涨与 10 月 8 日期权升波杀双边）"
    title: 2024 年 924 史诗级暴涨触发“标的大涨 + IV 飙破 60%-100% + 右偏暴走”卖方爆仓
    mechanism: >-
      常规美股经验认为“市场大涨 -> IV 下降（反杠杆效应）”，但 2024 年 9 月末至 10 月 8 日 A 股暴涨期间，
      500ETF/创业板/科创50 期权隐含波动率反向狂飙至 60%-100%+，Call IV 远超 Put IV 形成极端右偏，
      卖 Call 与跨式空头承受“Delta 反向 + Gamma 爆炸 + Vega 翻倍”三重连击瞬间爆仓；随后 10 月 9 日大跌叠加 IV 坍塌，高位追买 Call 者亦惨遭“杀波动率 + 杀方向”双杀。
    asymmetric_loss_profile: >-
      颠覆“涨市降波”教科书假设，中国市场政策牛市同样触发暴涨升波（Spot-Vol 正相关），双卖宽跨式与备兑裸卖 Call 在极端行情下同时失血。
    prevention_rule: >-
      波动率卖方策略严禁押注“上涨必降波”；当 IV 突破历史 90% 分位或 5 日涨幅 > 15 vol pts 时，强制切换为保护性价差并锁定组合最大 Vega/Gamma 敞口。
  - trap_id: OPTEQ_TRAP_ETF_DIVIDEND_ADJUSTMENT
    event_date: "每年 11-12 月 50ETF/300ETF 分红除息窗口（常态化机构踩坑点）"
    title: ETF 现金分红触发“A 字头非标准合约”流动性断层与备兑开仓强平事故
    mechanism: >-
      50ETF 等分红除息时，上交所同时按比例调增旧合约的合约单位（例如由 10,000 份变为 10,250 份）并调低行权价，将旧合约改标为 A 字头同时挂牌新标准 M 合约。
      (1) 备兑开仓（Covered Call）账户原本刚好锁仓 10,000 份 ETF，除息日瞬间变成备兑证券缺口 250 份，若当日未补券即遭券商/交易所强平；
      (2) 流动性迅速迁往新标准 M 合约，A 字头合约盘口点差骤扩至数倍，平仓冲击成本飙升。
    asymmetric_loss_profile: >-
      策略若未识别合约代码第 12 位 A/B 标识并错误按 10,000 份核算 Delta/备兑持仓，将直接导致对冲错配或备兑强平。
    prevention_rule: >-
      所有 ETF 期权引擎必须逐日动态读取每张合约真实 contract_unit 与调整标识（M/A/B）；在分红股权登记日前提前移仓或为备兑户自动预留补券额度，禁止新策略开仓非标准 A 合约。
  - trap_id: OPTEQ_TRAP_PORTFOLIO_MARGIN_UNWIND
    event_date: "每个到期周（ETF 第 4 周三 / 股指第 3 周五前夕）"
    title: 组合策略保证金到期自动解除导致账户保证金率瞬时爆表强平
    mechanism: >-
      交易员用低保证金占用构建大规模牛/熊市垂直价差或宽跨式组合，但临近到期日交易所系统会自动解除组合保证金优惠并按单腿裸卖方全额计收保证金，
      若账户现金余额仅够维持组合保证金，会在自动解除瞬间风险度突破 100% 遭到风控无差别市价强平。
    asymmetric_loss_profile: >-
      原本风险封顶的垂直价差在到期前夕因资金管理疏漏被拆腿强平，白白承受滑点与裸露单腿风险。
    prevention_rule: >-
      组合保证金策略必须在到期自动解除前至少 2 个交易日主动平仓/移仓，或按单腿最坏情景核算账户可用保证金冗余。
mandatory_data_contract:
  - field_id: opteq_full_chain_quotes_and_specs
    name: 沪深 ETF 期权与中金所 IO/HO/MO 全期权链日频/分钟行情、持仓量 OI、真实合约单位与调整标志（M/A/B）
    importance: mandatory
    local_status: missing_critical
    local_lake_path: MISSING_LOCALLY（本地尚无场内期权链历史行情与合约主表；仅在 Research_KB 沉淀了定价/GEX/C-VIX 研报与开源曲面代码审计）
    exact_columns:
      - option_code
      - trading_day
      - underlying_code
      - call_put
      - strike
      - expiry_date
      - contract_unit
      - adj_version_flag
      - close
      - settle
      - bid1
      - ask1
      - volume
      - open_interest
    update_freq: daily
    caveat: 设计任何股指/ETF 期权策略前的绝对头号数据采买阻塞项（必须含真实买卖一档价差与 contract_unit 变更历史，严禁仅用理论 BS 价格模拟）。
  - field_id: opteq_synth_forward_iv_greeks
    name: 基于 Call-Put 平价的合成远期价格、无套利 IV 曲面、Greeks（Delta/Gamma/Vega/Theta/Vanna）与 C-VIX/SKEW
    importance: mandatory
    local_status: missing_critical
    local_lake_path: MISSING_LOCALLY（依赖 opteq_full_chain_quotes_and_specs 本地物化后通过无套利 SVI/SSVI 引擎因果构建）
    exact_columns:
      - trading_day
      - underlying_code
      - expiry_date
      - synth_forward_px
      - iv_mid
      - delta
      - gamma
      - vega
      - theta
      - cvix_30d
      - skew_25d
    update_freq: daily
    caveat: 严禁用现货价替代合成远期 F_synth 反解 IV，且须严格过滤静态套利违例报价。
  - field_id: opteq_underlying_and_rf
    name: 标的指数全收益/价格行情（配套无风险利率与股指期货贴水对照）
    importance: mandatory
    local_status: live
    local_lake_path: /home/xav/project/macro_cross_asset_data/csi_total_return_indices_daily.parquet
    exact_columns:
      - trading_day
      - fut_product
      - pri_close
      - tri_close
      - div_pts_1d
      - ttm_div_yield_causal
    update_freq: daily
    caveat: 标的四宽基指数 PRI/TRI（4,124 个经核验交易日，16,496 行）本地已完备，配套 risk_free_rates_daily.parquet（SHIBOR_3M / DR007_fixing）与 cffex_index_futures_dominant_causal.parquet；缺 50ETF/300ETF/500ETF/科创50/创业板 ETF 全量日频及分红公告表（须随期权链同步采买）。
  - field_id: opteq_margin_and_dividend_events
    name: 交易所单腿/组合保证金参数、ETF 现金分红除息调整公告与熔断记录
    importance: mandatory
    local_status: missing_critical
    local_lake_path: MISSING_LOCALLY（需 SSE/SZSE/CFFEX 每日结算保证金参数与合约调整公告表）
    exact_columns:
      - trading_day
      - option_code
      - maint_margin_cny
      - ex_div_adj_date
      - old_unit
      - new_unit
      - portfolio_margin_unwind_date
    update_freq: daily
    caveat: 期权卖方与备兑策略强依赖真实保证金占用与除息补券日期，缺失将导致爆仓风险完全隐形。
regime_guardrails:
  - guardrail_id: OPTEQ_GR_NO_NAKED_SHORT_EXPIRY_GAMMA
    indicator: 卖方合约剩余到期日 DTE 与单日最大极端情景亏损（Spot ±10% × IV +25 vol pts 压力测试）
    normal_regime: 卖方组合 DTE > 7 且全部配置远端保护翼（净风险封顶），压力测试最大亏损 <= 账户净值 15%
    extreme_threshold: 存在任何 DTE <= 5 的无保护裸卖虚值期权，或压力测试情景亏损 > 25% 净值 / 触发保证金追缴
    action_rule: 绝对禁止裸卖 DTE <= 5 末日轮；所有空头策略强制配买保护翼并按 VIX/压力测试动态缩放仓位（参见 arxiv_2508_16598 混合风控框架）。
    rationale: 杜绝 2019-02-25 单日 192 倍末日轮与 2024-09-24 暴涨升波导致的穿仓爆雷。
  - guardrail_id: OPTEQ_GR_RIGHT_SKEW_AND_VOL_SPIKE
    indicator: 30 日 C-VIX 历史分位与 25D Call-Put Skew（右偏/左偏翻转信号）
    normal_regime: C-VIX 处于历史 20%-80% 分位且 Spot-Vol 负相关常态
    extreme_threshold: C-VIX 突破历史 90% 分位，或 5 日暴涨 > 15 vol pts，或 Call IV 显著高于 Put IV（极端右偏牛市逼空态）
    action_rule: 暂停裸卖 Call / 裸双卖宽跨式，将备兑策略改为更高虚值行权价或临时平仓释放上行敞口，并设置硬性组合 Vega 上限。
    rationale: 应对中国市场独有的“暴涨升波”与右偏挤空结构。
  - guardrail_id: OPTEQ_GR_DIVIDEND_ADJ_AND_MARGIN_UNWIND
    indicator: 距 ETF 分红除息日天数 & 距组合保证金自动解除日天数
    normal_regime: 仅交易标准 M 合约，远离除息日与组合保证金解除窗口
    extreme_threshold: 距 ETF 除息日 <= 3 个交易日（备兑/持仓），或距到期组合保证金自动解除 <= 2 个交易日
    action_rule: 除息前提前移仓至下季或为备兑户锁定补券资金，禁止新开 A/B 字头非标准合约；到期前 2 日主动平仓或备足单腿全额保证金，规避 Pin Risk 与自动解除强平。
    rationale: 彻底消除 A 字头流动性断层、备兑缺券强平与到期拆腿强平三大实盘操作事故。
design_checklist:
  - check_id: OPTEQ_CHK_01_SYNTH_FORWARD_AND_ARB_FREE_IV
    severity: blocker
    category: 定价锚与无套利曲面
    question: IV 反解与 Greeks 计算是否基于 Call-Put 平价合成远期价格 F_synth（而非直接用现货 S），并通过蝶式/日历静态无套利检验？
    required_evidence: 输出合成远期与现货基差对照及无套利曲面残差审计（参考 gh_svi_vol_surface_python_2026 / arxiv_2610_25671）。
    failure_consequence: 在深贴水期算出严重错误的 Delta 与虚假 Skew 交易信号。
    linked_data_fields:
      - opteq_full_chain_quotes_and_specs
      - opteq_synth_forward_iv_greeks
  - check_id: OPTEQ_CHK_02_STRESS_TEST_SHORT_GAMMA
    severity: blocker
    category: 极端非线性尾部风控
    question: 策略（尤其任何净卖方/VRP/备兑策略）是否执行了 Spot ±10% × IV +25 vol pts 联合压力测试，并硬性禁止 DTE <= 5 裸卖末日轮？
    required_evidence: 提供 2019-02-25 192 倍末日轮与 2024-09-24 暴涨升波两类情景的净值回撤与保证金峰值占用测算表。
    failure_consequence: 正常市场胜率 90% 的卖方策略在一次黑天鹅事件中穿仓清盘。
    linked_data_fields:
      - opteq_full_chain_quotes_and_specs
      - opteq_margin_and_dividend_events
  - check_id: OPTEQ_CHK_03_DIVIDEND_UNIT_ADJ_AND_COVERED
    severity: blocker
    category: 除权除息与合约调整
    question: 交易与回测引擎是否动态读取每张 ETF 期权实时 contract_unit 与 M/A/B 版本号，并处理分红除息日备兑补券与非标准合约流动性过滤？
    required_evidence: 代码中禁止硬编码 contract_unit = 10000；明确给出分红日前备兑补券与剔除 A/B 合约规则。
    failure_consequence: 除息日 Delta 对冲错位、备兑缺券遭强平，或在 A 字头合约上承受数倍买卖价差冲击。
    linked_data_fields:
      - opteq_full_chain_quotes_and_specs
      - opteq_margin_and_dividend_events
  - check_id: OPTEQ_CHK_04_PORTFOLIO_MARGIN_AND_PIN_RISK
    severity: critical
    category: 保证金与到期交收风险
    question: 是否计入组合策略保证金在到期日前自动解除引发的保证金跳升、到期平值 Pin Risk 及 ETF 实物行权 E+2 可卖隔夜跳空风险？
    required_evidence: 明确列出到期周提前平仓/移仓时点、行权合并申报逻辑与单腿保证金最坏冗余比例。
    failure_consequence: 到期周拆腿爆仓强平或实物交收次日遭遇标的大幅跳空亏损。
    linked_data_fields:
      - opteq_margin_and_dividend_events
      - opteq_underlying_and_rf
  - check_id: OPTEQ_CHK_05_BID_ASK_AND_FIXED_FEE_RATIO
    severity: critical
    category: 实盘成交摩擦与低价合约陷阱
    question: 回测撮合是否基于真实买一/卖一价差（而非中间价/理论 BS 价），并检验深度虚值低价合约上固定按张手续费的惊人占比？
    required_evidence: 按行权价虚实度分层披露平均买卖价差（bp）与手续费占权利金比例，剔除无深度远虚值合约。
    failure_consequence: 中间价回测盈利的买方/价差策略在实盘被宽价差与固定按张费吃光本金。
    linked_data_fields:
      - opteq_full_chain_quotes_and_specs
authoritative_reports:
  - doc_id: wx_panda_options_p1_foundations_gamma
    role: 期权动态复制、Itô 二次变差与 Gamma 交易核心直觉
    takeaway: 从交易台一线视角厘清 P/Q 测度分野与 Gamma 作为流动性价格的底层逻辑，奠定反静态公式思维。
  - doc_id: wx_panda_options_p2_gamma_strategies_cases
    role: Short/Long Gamma 极端踩踏与 2024 雪球复盘
    takeaway: 系统复盘 Short Gamma 顺周期错向风险、2024 雪球敲入踩踏与 2024-08-05 VIX 报价失真等真实交易台血案。
  - doc_id: wx_panda_options_p3_greeks_emm
    role: Vega / Theta / Delta / Rho 与做市商资产负债表视角
    takeaway: 穿透静态希腊字母公式，从做市商资产负债表与监管规则摩擦理解波动率曲面扭曲与挤压。
  - doc_id: gh_svi_vol_surface_python_2026
    role: SVI/SSVI 无套利波动率曲面与 Heston COS 源码审计
    takeaway: 逐行审计开源波动率曲面构建、蝶式/日历静态无套利硬约束与高阶 Greeks 数值稳定性实现。
  - doc_id: gh_qp_cvix_options_vol
    role: 中国版 C-VIX 与 SKEW 无模型编制手册与实证
    takeaway: 完整复现上证 50ETF 期权无模型 VIX 与 SKEW 指数，提供中国市场恐慌与偏度风控标准度量尺。
  - doc_id: arxiv_2610_25671
    role: 架构级严格无套利隐含波动率曲面重构（AddMart）
    takeaway: 提出单次前向严格满足蝶式与日历静态无套利的神经网络曲面重构方法，杜绝传统插值套利违例。
  - doc_id: arxiv_2508_16598
    role: 短期限看跌期权卖方 Kelly/VIX 混合仓位风控实证
    takeaway: 实证证明固定比例裸卖超短期 Put 风险极高，必须结合 VIX/Kelly 混合仓位缩放抵御尾部冲击。
  - doc_id: rpt_3521664
    role: 50ETF 分红对期权合约调整与持仓影响专论
    takeaway: 财通证券系统梳理 50ETF 分红除息对行权价、合约单位调整及持仓损益换算的实务细节。
  - doc_id: rpt_5572278
    role: 公募备兑开仓（Covered Call）收益增强实证
    takeaway: 信达证券剖析备兑认购策略在中国市场震荡市与单边牛市中的非对称收益结构与操作要点。
  - doc_id: arxiv_2612_30542
    role: 因子中性更新门控深度对冲（FNUG）
    takeaway: 前沿交易成本感知期权动态对冲框架，抑制高频无谓再平衡滑点。
exchange_rulebooks:
  - exchange: SSE / SZSE
    title: 上海/深圳证券交易所股票期权试点交易规则与合约调整/组合保证金业务指南
    url_or_ref: https://www.sse.com.cn/lawandrules/ · https://www.szse.cn/lawrules/
    key_clauses: 欧式实物交割、第四周三到期、分红同时调整新合约单位与新行权价（M->A/B）、备兑除息日补券义务、组合保证金自动解除规则与盘中 50% 熔断机制。
  - exchange: CFFEX
    title: 中金所沪深300 / 上证50 / 中证1000 股指期权合约与交易细则
    url_or_ref: http://www.cffex.com.cn/cn/hs300gzqq.html (raw_sources/exchange_rulebooks/cffex_cn_hs300gzqq.html)
    key_clauses: 欧式现金交割、100 元/点乘数、0.2 点最小变动、6 个合约月份（当月/下2月/后3季月）、第三周五到期、最后 2 小时算术平均结算价。
dossier_rel_path: asset_dossiers/options_equity.md
---

# 中国股指与 ETF 期权（`IO/HO/MO` & 沪深 ETF 期权）标的机理与建模必查手册

> **核心警示**：期权不是“带杠杆的线性资产”，而是**对波动率曲面、二次变差（Gamma）与做市商流动性不对称定价的非线性契约**。本地目前尚无完整场内期权链与保证金历史数据湖（`missing_critical`），**正式策略研发前必须先补采真实全链含买卖价差与合约单位变更历史，严禁仅用 BS 理论价模拟实盘**。

---

## 1. 合约物理与交易所制度规则

### 1.1 两大体系核心合约制度对照（经 SSE & CFFEX 官网核验）

| 维度 | 沪深 ETF 期权（50/300/500/科创50/创业板） | 中金所股指期权（`IO / HO / MO`） |
| :--- | :--- | :--- |
| **行权与交割方式** | **欧式、实物交割**（E 日行权，E+1 交收，所得 ETF **E+2 可卖**） | **欧式、现金交割**（到期日最后 2 小时指数算术平均价） |
| **合约单位 / 乘数** | 标准 `10,000` 份（**现金分红除息后动态调整为非整数万份！**） | `100` 元 / 指数点（IF/IH 期货的 1/3，IC/IM 的 1/2） |
| **最小变动价位** | `0.0001` 元（1 元/跳） | `0.2` 指数点（20 元/跳） |
| **合约月份与到期日** | 4 个月（当月/下月/后两季月）；**第四个星期三** | **6 个月**（当月/下 2 月/后 3 季月）；**第三个星期五** |
| **盘中特殊风控** | 波动 `>=50%` 且 `>=5` 跳触发 **3 分钟集合竞价熔断** | 涨跌停锚定标的指数前收盘价 `±10%` |
| **保证金优化陷阱** | 支持垂直价差/跨式/备兑组合保证金，**到期前自动解除恢复单腿** | 同支持组合策略保证金及到期前自动解除 |

### 1.2 必须铭记的 SSE/SZSE 现金分红合约调整公式（官方原文核验）
当标的 ETF 发生现金分红除息时，**并非只调行权价，合约单位同步放大**以维持名义价值守恒：
$$\text{新合约单位} = \text{round}\!\left(\frac{\text{原合约单位} \times P_{\text{close, pre-ex}}}{P_{\text{close, pre-ex}} - D_{\text{cash}}}\right), \qquad \text{新行权价} = \text{round}\!\left(K_{\text{old}} \times \frac{\text{原合约单位}}{\text{新合约单位}},\,3\right)$$
- 旧合约代码第 12 位由 `M` 变为 **`A`**（二次调整变 `B`），同时加挂全新 `10,000` 份标准 `M` 合约；
- **备兑开仓（Covered Call）持有人必须在除息日当天补足新增 ETF 份数**，否则触发备兑证券不足强行平仓！且流动性迅速迁往 `M` 合约，`A` 合约沦为宽点差流动陷阱。

---

## 2. 一阶与二阶定价锚及核心驱动因素

1. **一阶锚 — 合成远期价格与无套利 IV 曲面**：必须由同到期日平值 Call-Put 平价 $C - P = e^{-rT}(F_{\text{synth}} - K)$ 反解合成远期 $F_{\text{synth}}$ 后再计算各行权价 IV（在 `IC/IM` 深贴水环境下直接拿现货指数 $S$ 反算会导致 Delta 偏移 0.05–0.15 与严重假 Skew），并强制满足蝶式与日历无套利约束（`gh_svi_vol_surface_python_2026`、`arxiv_2610_25671`）。
2. **一阶锚 — Greeks 动态复制与 VRP**：Short Gamma 赚取 Theta 本质是在做空已实现方差 $RV^2 - IV^2$（`wx_panda_options_p1_foundations_gamma`），且中国市场在政策牛市期频现“**暴涨升波 + 极端右偏**（Call IV > Put IV）”，彻底打破美股“涨市降波左偏”教科书惯性。
3. **二阶锚 — 做市商 GEX（Gamma Exposure）与 Pin Risk**：正 GEX 压制波动、负 GEX 放大追涨杀跌踩踏；到期日平值附近 Pin Risk 使卖方暴露于交割指派不确定性与次日跳空风险。

---

## 3. 历史真实踩坑案例与非对称死亡陷阱

1. **2019-02-25 `50ETF购2月2800` 单日暴涨 192.67 倍**：到期前 2 日上证 50ETF 大涨 7.56%，原价仅 3 元/张的深度虚值认购飙至 581 元/张，裸卖末日轮“捡烟蒂”账户单日穿仓爆雷。
2. **2024-09-24 至 10-08 暴涨升波 + 极端右偏双杀**：指数暴涨期间 500ETF/双创期权 IV 飙破 60%–100%+，卖 Call 与宽跨式空头惨遭 Delta + Gamma + Vega 三重暴击；随后 10 月 9 日大跌伴随降波，追高买 Call 者同遭双杀。
3. **ETF 除息 `A` 字头合约断层与备兑补券强平**：硬编码 `contract_unit = 10000` 或忘在除息日补券导致备兑缺券被强平，或在流动枯竭的 `A` 合约上承受数倍点差冲击。
4. **到期周组合保证金自动解除强平**：未在自动解除前提前平仓或备足单腿保证金，导致风险封顶的垂直价差瞬间触发账户风控无差别强平。

---

## 4. 实盘必接字段清单（Mandatory Data Contract）

| 字段 ID | 数据内容 | 级别 | 本地状态 | 本地数据湖路径 | 核心校验列 | 口径说明与缺口警示 |
| :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| `opteq_full_chain_quotes_and_specs` | 沪深 ETF 期权 & 中金所 `IO/HO/MO` 全链行情、买卖一档、OI、实时合约单位与 `M/A/B` 标志 | **Mandatory** | **`missing_critical`** | `MISSING_LOCALLY`（待采买） | `option_code, call_put, strike, expiry_date, contract_unit, adj_version_flag, bid1, ask1, volume, open_interest` | **强阻塞项**：严禁仅用理论 BS 价替代真实全链与买卖价差 |
| `opteq_synth_forward_iv_greeks` | 合成远期、无套利 IV 曲面、Greeks 与 C-VIX / SKEW | **Mandatory** | **`missing_critical`** | `MISSING_LOCALLY`（待由全链因果重构） | `synth_forward_px, iv_mid, delta, gamma, vega, theta, cvix_30d, skew_25d` | **强阻塞项**：须基于 Call-Put 平价合成远期反解 |
| `opteq_underlying_and_rf` | 标的指数 PRI/TRI（配套无风险利率与期指对照） | **Mandatory** | **`live`** | `/home/xav/project/macro_cross_asset_data/csi_total_return_indices_daily.parquet` | `trading_day, fut_product, pri_close, tri_close, div_pts_1d, ttm_div_yield_causal` | 四指数（4,124 交易日）与配套 `risk_free_rates_daily.parquet` / `cffex_index_futures_dominant_causal.parquet` 已完备；具体 ETF 分红及日行情随期权链同步补齐 |
| `opteq_margin_and_dividend_events` | 单腿/组合保证金参数、除息合约调整日与组合解除日 | **Mandatory** | **`missing_critical`** | `MISSING_LOCALLY`（待采买） | `maint_margin_cny, ex_div_adj_date, old_unit, new_unit, portfolio_margin_unwind_date` | **强阻塞项**：卖方与备兑策略缺失将导致爆仓与强平风险隐形 |

---

## 5. Regime 极端分位风控护栏建议

1. **末日轮裸卖硬禁令与极端压力测试（`OPTEQ_GR_NO_NAKED_SHORT_EXPIRY_GAMMA`）**：绝对禁止 `DTE <= 5` 裸卖无保护虚值合约；所有卖方组合须配买保护翼并满足 `Spot ±10% × IV +25 vol pts` 情景亏损 `<=15%` 净值。
2. **暴涨升波与极端右偏护栏（`OPTEQ_GR_RIGHT_SKEW_AND_VOL_SPIKE`）**：C-VIX 突破 90% 分位、5 日升波 `>15 vol pts` 或极端右偏（Call IV 显著高于 Put IV）时暂停裸卖 Call 与宽跨式。
3. **除息与组合保证金解除提前撤离（`OPTEQ_GR_DIVIDEND_ADJ_AND_MARGIN_UNWIND`）**：除息前 3 日处理备兑补券/移仓且禁新开 `A/B` 合约；组合保证金到期自动解除前 2 日主动平仓或备足单腿现金保证金。

---

## 6. 权威溯源研报与交易所手册索引

### 6.1 Research_KB 库内核心锚定研报
- [`wx_panda_options_p1_foundations_gamma`] / [`wx_panda_options_p2_gamma_strategies_cases`] / [`wx_panda_options_p3_greeks_emm`] 《熊猫讲期权》上/中/下三卷 —— 交易台视角动态复制、Gamma 踩踏、雪球复盘与资产负债表 Greeks 直觉。
- [`gh_svi_vol_surface_python_2026`] SVI/SSVI 无套利曲面源码审计；[`arxiv_2610_25671`] AddMart 架构级无套利曲面重构；[`gh_qp_cvix_options_vol`] 中国版 C-VIX 与 SKEW 编制手册。
- [`arxiv_2508_16598`] 短期卖 Put 的 Kelly/VIX 混合风控；[`arxiv_2612_30542`] FNUG 成本感知深度对冲；[`rpt_3521664`] 财通证券《50ETF 分红对期权影响》；[`rpt_5572278`] 信达证券《备兑策略收益增强》。

### 6.2 官方交易所规则手册
- 上交所/深交所《股票期权试点交易规则》《合约调整与组合策略保证金业务指南》；中金所《沪深 300/上证 50/中证 1000 股指期权合约及交易细则》（`raw_sources/exchange_rulebooks/cffex_cn_hs300gzqq.html`）。
