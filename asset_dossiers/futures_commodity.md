---
schema_version: "2.0"
dossier_id: dossier_futures_commodity
asset_id: futures_commodity
title_zh: 中国商品期货（五大板块：黑色/有色/能化/农产品/贵金属）标的机理与建模必查手册
title_en: "China Commodity Futures (5 Sub-Sectors: Ferrous/Non-Ferrous/Energy-Chem/Agriculture/Precious) Asset Dossier"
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
  - RB
  - HC
  - I
  - J
  - JM
  - CU
  - AL
  - ZN
  - NI
  - SN
  - AO
  - LC
  - SI
  - SC
  - FU
  - LU
  - TA
  - MA
  - EG
  - PP
  - L
  - V
  - SA
  - FG
  - PX
  - RU
  - M
  - Y
  - P
  - OI
  - C
  - A
  - B
  - CF
  - SR
  - AP
  - LH
  - AU
  - AG
target_desks:
  - futures_commodity
  - hft_maker
  - multi_asset
sub_sectors:
  - 黑色（RB/HC/I/J/JM/SF/SM/SS）
  - 有色（CU/AL/ZN/PB/NI/SN/AO/BC/LC/SI）
  - 能化（SC/FU/LU/BU/TA/MA/EG/EB/PP/L/V/PX/RU/NR/SP/FG/SA/SH/UR/PG）
  - 农产品（M/RM/Y/P/OI/C/CS/A/B/CF/SR/AP/CJ/JD/LH/PK）
  - 贵金属（AU/AG）
summary: >-
  中国五大商品期货交易所（SHFE/INE/DCE/CZCE/GFEX，本地规格库覆盖 82 品种）横跨黑色、有色、能化、农产品、贵金属五大板块，
  底层由实物交割、仓储便利收益（Convenience Yield）、产业链加工利润与不同步的交易时段/交割月制度共同驱动。
  跨板块异质性极强：黑色锚定中国地产基建与焦化/高炉利润；有色锚定全球显性库存与 LME 隔夜跳空；能化锚定原油裂解价差与煤化工替代；
  农产品受种植/收获强季节性与天气/地缘脉冲驱动；贵金属本质为无息金融资产（锚定美债实际利率与美元）。
  严禁在未复权主力连线上训练预测模型（换月幻觉）、忽略 SHFE/INE 平今高费与平昨优先路由、忽视自然人禁入交割月与连续三板强平风险。
contract_mechanics:
  settlement_type: >-
    绝大多数为实物交割（标准仓单仓库/厂库交割或车船板交割），仅极少数如欧线集运（EC）为现金交割；
    自然人（个人）投资者严禁持仓进入交割月（上期所/能源中心通常须于最后交易日前第 5/8 日清零，大商所/郑商所/广期所须于交割月前一月最后一个交易日清零，违规强平盈利没收、亏损自担）。
  trading_hours: >-
    日盘统一 09:00-10:15、10:30-11:30、13:30-15:00（集合竞价 08:55-09:00）；
    夜盘（20:55-21:00 集合竞价，法定节假日前一交易日取消夜盘）分四档：
    (1) 21:00-23:00：黑色、化工、农产品主力；
    (2) 21:00-次日01:00：有色金属（CU/AL/ZN/PB/NI/SN/AO/SS）；
    (3) 21:00-次日02:30：贵金属（AU/AG）及原油（SC）；
    (4) 无夜盘：广期所全品种（LC/SI/PS 等）、生猪（LH）、苹果（AP）、红枣（CJ）、鸡蛋（JD）、尿素（UR）、硅铁/锰硅（SF/SM）等。
  price_limits: >-
    常规品种 ±4%~±9%（以交易所每日动态公告为准，详见 commodity_exchange_params_daily.parquet）；
    连续同方向涨跌停（单边市）触发“扩板+加保”机制（如 D1 板 -> D2 扩板 +3% 并提保 -> D3 再扩板，若三板仍封死可触发暂停交易或强制减仓/三板强平）。
  margin_rules: >-
    常规投机保证金 7%-15%（期货公司再加 2%-5%）；临近交割月前一个月起分梯度提保（如上期所交割月前一月第 10/15 日提至 10%/15%，交割月提至 20%）；
    法定长假前交易所普遍临时扩板并提高保证金 2%-5%，严禁满杠杆过节。
  expiry_delivery_rules: >-
    不同板块主力月份惯例迥异：SHFE 工业品常逐月/逢单双月轮动（RB/HC/FU/RU 主力 01/05/10 或 01/05/09，CU/AL/ZN 逐月滚动）；
    DCE/CZCE 高度集中在 01/05/09 三大主力合约（部分农产品如 JD/LH/AP/CF 紧跟产销季）；
    多品种设有强制仓单注销日（如 RU 每年 11 月老胶强制注销、LC/SI 定期集中注销），导致跨注销月合约出现结构性巨幅价差跳变。
  t_plus_rule: T+0 双向回转交易（每日无负债盯市结算，以结算价而非收盘价计算当日盯市盈亏与次日涨跌停板基准）
  fee_notes: >-
    核心陷阱：SHFE 与 INE 严格区分平今仓与平昨仓（指令层面须显式路由 CloseToday vs CloseYesterday），且波动放大时交易所频繁对热点品种加收数倍至十倍平今仓手续费；
    DCE/CZCE/GFEX 也动态调整日内平今收费（详见 commodity_exchange_params_daily.parquet 中 close_today_fee_val 与 trade_fee_val）。
  special_mechanics: >-
    (1) 双边 vs 单边成交量口径：2020-01-01 前 SHFE/DCE/CZCE 历史公开成交量/持仓量为双边口径（除以 2 才是单边），2020 年起统一改单边；
    (2) 结算价（全天成交量加权均价 VWAP）决定次日涨跌停板基准与保证金占用，而非 15:00 收盘价；
    (3) 实际控制关系账户组合并计算限仓与异常交易（自成交/频繁报撤单/大额报撤单阈值）。
pricing_anchors:
  - order: first_order
    name: 仓储理论、便利收益与期限结构展期收益（Term Structure & Roll Yield）
    formula_or_mechanism: >-
      F(t, T) = S_t * exp((r + u - y_conv) * (T - t))；
      年化展期收益 RollYieldAnn = ln(Settle_near / Settle_far) * (12 / MonthDiff)。
      低库存 -> 高断货风险 -> 高便利收益 y_conv -> 现货升水（Backwardation，正向 Roll Yield）；
      高库存 -> 仓储费主导 -> 期货升水（Contango，负向 Roll Yield）。
    primary_drivers:
      - 交易所注册仓单与社会显性库存（I/I* 相对历史常态水位）
      - 现货基差（现货价 - 主力期货）与主力-次主力月差结构
      - 强制仓单注销节点（如 RU 09-01 跨老胶注销月、农产品新旧作切换月）
    blind_spot_if_ignored: >-
      (1) 把跨“仓单注销月”或“新旧作交割月”的自然贴水误判为纯基本面 Backwardation Alpha；
      (2) 在未复权主力连线上训练预测模型，被机械换月跳空（Roll Gap）制造虚假高预测力（参见 arxiv_2612_04031 换月偏差定理）。
  - order: first_order
    name: 五大子板块核心定价锚与异质性驱动（Sector Heterogeneity）
    formula_or_mechanism: >-
      黑色：中国地产新开工/基建需求 + 钢厂高炉/电炉利润（RB - 1.6*I - 0.5*J）+ 环保限产/供给侧政策；
      有色：全球制造业 PMI/新能源需求 + LME/SHFE 显性库存与沪伦比值进口盈亏 + 矿端冶炼加工费 TC/RC；
      能化：国际原油（Brent/WTI）成本传导 + 炼厂/PX-PTA/烯烃裂解与煤制烯烃替代利润 + 装置检修周期；
      农产品：南北美/国内主产区天气、种植面积与 USDA/供需平衡表 + 压榨利润（M/Y vs 大豆）+ 强季节性库存周期；
      贵金属：金融货币属性压倒商品属性 -> 锚定 10Y 美债实际利率（TIPS）、美元指数、全球央行购金与地缘避险（AU/AG 金银比二阶弹性）。
    primary_drivers:
      - 跨品种产业链利润均值回归与上下游传导时滞
      - 外盘隔夜定价权（CU/AU/AG/SC/M/Y/P 高度受 LME/COMEX/CBOT/BMD 隔夜驱动）
      - 宏观名义增长与通胀周期（CPI/PPI/社融脉冲）
    blind_spot_if_ignored: >-
      将 50+ 品种视为同质截面做纯价格动量/反转，忽视贵金属与黑色/农产品完全不同的方差结构与外盘跳空规律，
      在非板块中性组合中单板块相关性飙升时遭遇集中回撤；且外盘休市/隔夜跳空使纯日盘开盘入场模型系统性滑点。
  - order: second_order
    name: 萨缪尔森到期波动效应、季节性波动率与品种限仓/席位拥挤
    formula_or_mechanism: >-
      Samuelson Effect：随到期时间 (T - t) 缩短，近月合约波动率按 exp(-lambda*(T-t)) 放大；
      农产品/能源兼具显著季节性波动率（北美生长期 6-8 月、冬季取暖季）；前 20 席位净持仓集中度与全市场持仓量 OI 异动刻画资金拥挤与逼仓风险。
    primary_drivers:
      - 临近交割月交割品级紧缺导致的虚实盘比（持仓量 / 可交割注册仓单）飙升
      - 能源期货存在反杠杆/正偏跳跃与波动率长记忆（Hurst ~ 1.0）
    blind_spot_if_ignored: >-
      用静态常数波动率或未剔除临近交割合约做波动率目标缩放，在虚实盘比极高的软逼仓行情中被瞬时跳空击穿止损。
  - order: second_order
    name: 交易所动态风控参数（平今费率、涨跌停板、保证金）的逆周期调节
    formula_or_mechanism: >-
      当某品种投机过热时，交易所会在盘后突然发布“提高保证金 + 扩板 + 提高平今手续费 3-10 倍 + 限制日内开仓手数”组合拳，
      直接改变策略微观流动性、冲击成本与短周期反转特征。
    primary_drivers:
      - 交易所防过度投机监管窗口（2016 黑色、2021 动力煤/双焦、2023-2024 欧线/碳酸锂/纯碱）
    blind_spot_if_ignored: >-
      用静态默认费率与静态 5% 涨跌停板跑 10 年 CTA/高频回测，完全漏掉实盘中最致命的平今手续费突袭与涨跌停板锁死无法平仓成本。
historical_traps:
  - trap_id: COMM_TRAP_2016_DOUBLE11_FLASH_CRASH
    event_date: "2016-11-11 夜盘（21:00-23:00）"
    title: 2016 年“双十一”夜盘全市场商品期货从涨停瞬砸跌停（棉花/PTA/橡胶等）
    mechanism: >-
      前期多头趋势极度拥挤且交易所连发提保/提平今降温通知；2016-11-11 夜盘 21:00 后多品种封涨停，21:40 起巨量获利盘与程序化止损踩踏引发连锁强平，
      棉花、PTA、菜粕、橡胶、塑料等数十个品种在短短 15-30 分钟内从涨停板直线砸死至跌停板（振幅 10%-14%），多头根本无法在盘中按止损价成交。
    asymmetric_loss_profile: >-
      趋势追高 + 高杠杆 CTA 与日内突破策略在单夜回撤 15%-30%，大量高杠杆账户触发穿仓强平。
    prevention_rule: >-
      全市场组合必须设置品种+板块双重相关性风险上限与总杠杆上限；监控交易所连续提保/提平今政策信号与品种短期振幅/成交持仓比极值，严禁拥挤趋势尾部继续加仓。
  - trap_id: COMM_TRAP_2020_NEG_OIL_AND_OVERSEAS_GAP
    event_date: "2020-04-20（WTI 负油价 -37.63 美元/桶）"
    title: 极端库存枯竭库容耗尽触发负油价与内外盘休市隔夜跳空
    mechanism: >-
      疫情导致全球原油库容枯竭，2020-04-20 CME WTI 2005 合约在交割前夕暴跌至 -37.63 美元/桶；国内原油 SC、燃料油、沥青与能化链在节假日/夜盘开盘大幅跳空跌停，
      传统几何布朗运动与对数收益率模型在零价边界彻底崩溃（中行“原油宝”穿仓事件）。
    asymmetric_loss_profile: >-
      抄底近月高贴水（Contango）并试图被动移仓的多头策略承受巨额负展期损耗与穿仓风险。
    prevention_rule: >-
      严禁持有高仓储压力品种进入交割前最后 2 周；节假日前强制降杠杆应对外盘连续交易期间的跳空缺口（国内休市 3-7 天而 LME/COMEX/CBOT 正常开盘）。
  - trap_id: COMM_TRAP_2021_COAL_REGULATORY_LIMIT_DOWN
    event_date: "2021-10-19 至 2021-10-29（动力煤 ZC 连续一字跌停）"
    title: 2021 年动力煤/黑色政策强干预与连续无量一字跌停锁死
    mechanism: >-
      发改委强力保供稳价干预煤炭价格，郑商所连续大幅上调动力煤（ZC）保证金至 20%-40%、收紧单日开仓限额至数十手、扩板至 ±10%；
      动力煤连续多个交易日一字跌停毫无流动性，随后 ZC 长期丧失流动性沦为僵尸品种（焦煤/焦炭同步腰斩）。
    asymmetric_loss_profile: >-
      回测中假设“触及止损即按收盘价成交”的 CTA 策略在实盘连续一字跌停下根本卖不出去，实际亏损是止损线的 3-5 倍，且三板强平规则强制削减盈利方/亏损方仓位。
    prevention_rule: >-
      回测撮合引擎必须接入真实每日涨跌停板（is_limit_up / is_limit_down）：封死跌停禁止卖出、封死涨停禁止买入，顺延至次日开板成交；严禁交易交易所限制开仓与流动性枯竭品种。
  - trap_id: COMM_TRAP_2022_LME_NICKEL_SQUEEZE
    event_date: "2022-03-07 至 2022-03-09（LME 伦镍暴涨至 10 万美元 + 沪镍 NI 三连涨停）"
    title: 2022 年伦镍史诗级逼仓与跨市场停牌取消成交（沪镍连续三板强平）
    mechanism: >-
      俄乌冲突触发低显性库存下的史诗级逼空，LME 镍两日暴涨 250% 后史无前例暂停交易并作废 3 月 8 日成交；
      沪镍 NI 连续三个交易日一字涨停触及上期所“三板”风险处置，内外盘套利空头面临单边爆仓且对冲腿被 LME 取消成交的双重灾难。
    asymmetric_loss_profile: >-
      跨市场无脑做空高波动低库存金属、或做多空配对却忽视虚实盘比与外盘交易规则风险的策略，单品种即可击穿整个产品净值。
    prevention_rule: >-
      建立交易所显性库存/仓单与持仓比监控（虚实盘比极高品种降权或禁空）；内外盘套利必须设定单品种硬敞口上限并考虑境外交易所极端熔断与保证金追缴流。
  - trap_id: COMM_TRAP_ACTIVE_QUOTE_ROLL_ILLUSION
    event_date: "跨全历史回测常见工程致命陷阱（2015-2026）"
    title: 未复权主力合约换月跳空幻觉与 SHFE 平今高费遗漏
    mechanism: >-
      (1) 直接在未复权主力收盘价上计算收益率或评估 ML 预测 MSE，模型学到的只是“可预测的换月跳空方向”而非真实交易利润（arxiv_2612_04031 严格证明）；
      (2) 2020 年前历史成交量/持仓量未做双边转单边归一导致换手与 OI 特征在 2020-01-01 断崖折半；
      (3) 回测未接入 SHFE/INE 逐日平今仓手续费与平昨优先路由，实盘手续费吞噬全部短周期收益。
    asymmetric_loss_profile: >-
      纸面回测夏普 2.5+，实盘上线三个月净值单边阴跌且无任何解释力。
    prevention_rule: >-
      必须统一使用严格因果换月 + 比例/价差复权收益（AdjCloseBack / Ret1D）与单边口径（VolumeSingleSide / OpenInterestSingleSide），
      并逐日对接 commodity_exchange_params_daily.parquet 中的平今/开仓费率与涨跌停板。
mandatory_data_contract:
  - field_id: comm_dominant_enriched_causal
    name: 全市场商品期货因果主力连续（含复权、展期、官方涨跌停与参数富化）
    importance: mandatory
    local_status: live
    local_lake_path: /home/xav/project/commodity_daily_data/commodity_futures_dominant_enriched_causal.parquet
    exact_columns:
      - TradingDay
      - ExchangeID
      - ProductID
      - DominantContract
      - SubDominantContract
      - IsRollDay
      - OpenPrice
      - ClosePrice
      - SettlementPrice
      - PreSettlementPrice
      - VolumeSingleSide
      - OpenInterestSingleSide
      - RollYieldAnn
      - Ret1D
      - AdjCloseForward
      - AdjCloseBack
      - UpperLimitPrice
      - LowerLimitPrice
      - is_limit_up
      - is_limit_down
      - spec_margin_ratio
      - trade_fee_val
      - close_today_fee_val
      - param_source
    update_freq: daily
    caveat: 覆盖五大所 80 个活跃历史交易品种（含 B 与 PX；contract_specs 另列 2 个无日频数据的极低流动性品种 BB/FB 共 82 条规格）共 143,078 行，严格因果换月 + 单边量仓统一口径 + 310 次涨停 / 228 次跌停精确标记；全合约明细见 commodity_futures_daily.parquet（1,374,296 行，80 品种）。
  - field_id: comm_exchange_params_daily
    name: SHFE / INE / CZCE 官方逐日保证金、涨跌停板、手续费与平今费率表
    importance: mandatory
    local_status: partial
    local_lake_path: /home/xav/project/commodity_daily_data/commodity_exchange_params_daily.parquet
    exact_columns:
      - TradingDay
      - ExchangeID
      - ProductID
      - InstrumentID_Std
      - spec_margin_ratio
      - hedge_margin_ratio
      - trade_fee_val
      - trade_fee_mode
      - limit_up_pct
      - limit_down_pct
      - close_today_fee_val
      - close_today_fee_mode
      - position_limit
    update_freq: daily
    caveat: SHFE(2,421日)/INE(2,123日)/CZCE(2,421日) 合计 1,138,708 行全量官方逐日真值；DCE 与 GFEX 无免阻拦公开 10 年逐日归档，在富化表中以 param_source='rule_inferred_static' 诚实标注并采用权威静态规则值。
  - field_id: comm_contract_specs
    name: 82 品种合约乘数、最小变动价位与默认风控参数主表
    importance: mandatory
    local_status: live
    local_lake_path: /home/xav/project/commodity_daily_data/commodity_contract_specs.parquet
    exact_columns:
      - ProductID
      - ExchangeID
      - multiplier
      - tick_size
      - default_limit_pct
      - default_margin_pct
    update_freq: quarterly
    caveat: 覆盖 SHFE(21)/INE(5)/DCE(23)/CZCE(28)/GFEX(5) 共 82 品种。
  - field_id: comm_macro_fx_and_rf
    name: 人民币汇率（USDCNY）、无风险利率与跨市场交易日历（对接外盘跳空/贵金属/有色）
    importance: recommended
    local_status: live
    local_lake_path: /home/xav/project/macro_cross_asset_data/fx_cny_daily.parquet
    exact_columns:
      - trading_day
      - USDCNY_mid
      - USDCNY_best
      - usdcny_ret_1d
    update_freq: daily
    caveat: 配合 risk_free_rates_daily.parquet 与 trading_calendars_cn_hk_us.parquet（检测中国长假外盘开盘日）。
  - field_id: comm_seat_oi_and_warehouse_receipts
    name: 五大交易所前 20 会员席位持仓龙虎榜、标准注册仓单与现货基差/社会库存
    importance: recommended
    local_status: partial
    local_lake_path: /home/xav/project/Futures/Futures_CTA_Adapted（SHFE/INE 局部公开席位；全市场 10Y 现货/社会库存缺失）
    exact_columns:
      - trading_day
      - product_id
      - top20_long_oi
      - top20_short_oi
      - warehouse_receipt_vol
      - spot_price
    update_freq: daily
    caveat: 仅 SHFE/INE 局部已对接前 20 席位；全市场 10 年现货价格、注册仓单注销日历与社会库存（钢联/隆众/卓创/USDA）在本地数据湖尚未全量物化，设计纯基本面库存/基差策略时须先补采。
  - field_id: comm_intraday_l2_and_overseas_benchmarks
    name: 500ms L2 盘口 Tick（高频做市/执行）与 LME/COMEX/CBOT 隔夜基准行情
    importance: recommended
    local_status: partial
    local_lake_path: /home/xav/project/tick_batch_store/（局部期货/股票批存储；外盘连续夜盘基准缺失）
    exact_columns:
      - timestamp
      - instrument_id
      - bid_px1
      - ask_px1
      - lme_close
      - comex_close
    update_freq: intraday
    caveat: 日频 CTA 不阻塞；跨市场套利与 <10us HFT 做市策略强依赖对应品种全时段 500ms/Tick 切片与外盘锚。
regime_guardrails:
  - guardrail_id: COMM_GR_LIMIT_LOCK_AND_3BOARD
    indicator: is_limit_up / is_limit_down 与连续同向涨跌停天数
    normal_regime: 连续封板天数 = 0，日内成交量与持仓量处于常规水位
    extreme_threshold: 品种收盘封死涨跌停（D1）或连续 2 日同向封板（逼近三板强平与扩板加保）
    action_rule: >-
      回测严格禁止在封死跌停日卖出或封死涨停日买入；实盘进入 D1 封板立即停止逆势加仓并预留 +5% 扩板加保现金缓冲；
      D2 封板启动强制风险隔离与次日集合竞价优先降仓，严防 D3 三板强平。
    rationale: 2016 双十一、2021 动力煤与 2022 沪镍均证明连续板环境下静态止损完全失效。
  - guardrail_id: COMM_GR_DELIVERY_MONTH_AND_RETAIL_BAN
    indicator: 距合约交割月交易日数 & 交易所仓单注销月份标记
    normal_regime: 交易主力/次主力非交割月合约，自然人距离清零红线 > 15 个交易日
    extreme_threshold: 距离自然人持仓清零截止日 <= 5 个交易日，或跨 RU 11月 / LC / SI 强制仓单注销月
    action_rule: >-
      主力切换须遵循严格因果 OI/成交量滞回规则并在交割月前至少 10 个交易日完成全部平仓/移仓；
      对跨强制仓单注销月的月差展期信号施加截断或哑变量剥离，禁止把注销折价当纯基本面 Carry。
    rationale: 规避自然人违规进交割月盈利没收、临近交割流动性枯竭与仓单注销月差假信号。
  - guardrail_id: COMM_GR_PRE_HOLIDAY_MARGIN_GAP
    indicator: 距中国法定长假（春节/国庆/五一）交易日数与交易所节前提保扩板公告
    normal_regime: 非长假前 3 日，常规保证金比例
    extreme_threshold: 长假前最后 2 个交易日（外盘 LME/COMEX/CBOT 仍正常交易 3-7 天且国内夜盘取消）
    action_rule: 强制按节前提保后保证金（常规 +3%~5%）核算组合风险度，对高外盘相关性品种（AU/AG/CU/SC/Y/P/M）将节前隔夜敞口压缩至常规的 50%-70%。
    rationale: 防止长假期间外盘大幅波动导致节后开盘一字板穿仓。
  - guardrail_id: COMM_GR_SECTOR_CAP_AND_VOL_TARGET
    indicator: 五大子板块风险预算占比与单品种年化波动率/成交额流动性
    normal_regime: 五大板块风险贡献均衡，单品种日均成交额 > 5 亿元人民币、持仓量充足
    extreme_threshold: 单一板块风险贡献 > 35%，或单品种日均成交额跌破 1 亿元（僵尸化如 2021 后 ZC）或平今费率骤升 > 3 倍
    action_rule: 强制执行板块中性/板块风险上限（<=30%-35%）与流动性准入门槛动态踢出僵尸合约；平今费率飙升期自动切换为低频隔夜或平昨优先执行。
    rationale: 防止单一板块（如黑色或能化）在宏观冲击中主宰整个 CTA 组合回撤，同时杜绝在流动性枯竭品种上纸面盈利。
design_checklist:
  - check_id: COMM_CHK_01_CAUSAL_SPLICE_AND_UNIT
    severity: blocker
    category: 防前视与数据口径
    question: 连续合约拼接是否严格因果（无未来主力切换泄露）、收益使用比例/价差复权（杜绝换月跳空幻觉），且 2020 年前后量仓统一为单边口径？
    required_evidence: 对接 commodity_futures_dominant_enriched_causal.parquet，明确声明使用 Ret1D / AdjCloseBack 及 VolumeSingleSide / OpenInterestSingleSide。
    failure_consequence: 未复权跳空造成虚假 ML 预测力（arxiv_2612_04031），双边/单边混用令 2020-01-01 出现 2 倍特征断层。
    linked_data_fields:
      - comm_dominant_enriched_causal
  - check_id: COMM_CHK_02_LIMIT_LOCK_AND_EXEC_PRICE
    severity: blocker
    category: 物理撮合与涨跌停
    question: 回测撮合是否拦截涨跌停板封死（is_limit_up / is_limit_down）且计入 T+1 开盘/TWAP 滑点而非当日收盘价理想成交？
    required_evidence: 回测日志明确统计被涨跌停延迟成交的订单数，并对比收盘撮合 vs T+1 早盘 TWAP（09:03-09:06）净收益。
    failure_consequence: 在 2016 双十一、2021 动力煤、2022 沪镍等行情中严重低估真实尾部亏损与冲击滑点。
    linked_data_fields:
      - comm_dominant_enriched_causal
  - check_id: COMM_CHK_03_SHFE_CLOSE_TODAY_AND_PARAMS
    severity: blocker
    category: 交易所动态成本与保证金
    question: 成本与资金模型是否接入交易所逐日平今/开仓手续费（SHFE/INE 平昨优先路由）与动态保证金比例，并标注 DCE/GFEX 静态降级口径？
    required_evidence: 读取 commodity_exchange_params_daily.parquet（trade_fee_val / close_today_fee_val / spec_margin_ratio）及 param_source 分布审计。
    failure_consequence: 高换手/日内策略被交易所临时 5-10 倍平今费突袭打爆，杠杆模型低估节前/临近交割提保需求。
    linked_data_fields:
      - comm_exchange_params_daily
      - comm_contract_specs
  - check_id: COMM_CHK_04_FIVE_SUBSECTOR_HETEROGENEITY
    severity: critical
    category: 跨板块结构与风险预算
    question: 组合与因子设计是否显式处理五大板块（黑色/有色/能化/农产品/贵金属）异质性、夜盘收盘时段差异与板块风险上限？
    required_evidence: 提供五大子板块独立归因表（收益/夏普/相关性/风险贡献）及板块上限约束（如单板块 <=35%），并注明无夜盘品种的信号对齐规则。
    failure_consequence: 跨板块相关性暴增时组合退化为单一宏观赌注（如满仓黑色或贵金属），且夜盘/日盘时间戳错位引发伪领先滞后。
    linked_data_fields:
      - comm_dominant_enriched_causal
      - comm_macro_fx_and_rf
  - check_id: COMM_CHK_05_DELIVERY_AND_ROLL_CANCEL
    severity: critical
    category: 交割与仓单注销规则
    question: 移仓与展期因子是否强制规避自然人禁入交割月红线，并对跨强制仓单注销月（如 RU 11月、LC/SI）及季节性新旧作月差做异常处理？
    required_evidence: 明确列出合约过滤/强制换月阈值与跨注销月展期收益的稳健性消融。
    failure_consequence: 实盘触发自然人进交割月强平没收盈利，或展期因子持续系统性错配高折价注销合约。
    linked_data_fields:
      - comm_dominant_enriched_causal
      - comm_seat_oi_and_warehouse_receipts
  - check_id: COMM_CHK_06_LIQUIDITY_AND_PRE_HOLIDAY
    severity: warning
    category: 流动性与长假风控
    question: 品种池是否基于因果滚动成交额/持仓量动态准入（自动屏蔽僵尸合约），并内置法定长假前降杠杆规则？
    required_evidence: 列出日均成交额/OI 准入阈值、节前风险度上限及外盘休市跳空压力测试。
    failure_consequence: 流动性枯竭品种滑点爆表或国庆/春节长假后开盘一字板穿仓。
    linked_data_fields:
      - comm_dominant_enriched_causal
      - comm_macro_fx_and_rf
authoritative_reports:
  - doc_id: arxiv_2612_04031
    role: 换月跳空偏差与连续合约目标函数理论基石
    takeaway: 严格证明在未复权主力连线上评估商品期货预测模型会产生严重的“换月幻觉”（Proposition 1），必须基于严格因果复权收益评估经济价值。
  - doc_id: paper_nber_13249_comm_fundamentals
    role: 仓储理论、便利收益与库存风险溢价奠基文献
    takeaway: Wharton/Yale 跨 31 种商品证明便利收益是归一化库存 I/I* 的非线性递减函数，低库存组合年化跑赢高库存组合 8.06%，期限结构基差是库存稀缺的直接价格映射。
  - doc_id: paper_nber_erb_harvey_2006_comm
    role: 商品期货战术与战略配置经典文献
    takeaway: 证伪普遍“正常现货溢价”神话，揭示商品期货长期超额收益高度依赖能源/低库存品种的展期收益与再平衡分散溢价。
  - doc_id: gh_repro_cta_alpha_22factors
    role: 中国商品期货 CTA 22 因子库与实证方向校准
    takeaway: 覆盖时序/截面动量、展期 Carry、期限结构、持仓席位、库存/利润与波动率 7 大族 22 因子及比例后复权主力构建器。
  - doc_id: paper_cn_ferrous_spillover_2022
    role: 中国特色黑色金属期货跨板块与产业链溢出实证
    takeaway: 定量刻画中国独有黑色板块与化工（相关 0.505）、有色（0.455）及 A 股周期股的动态波动溢出结构。
  - doc_id: paper_kristoufek_2014_energy_leverage
    role: 能源期货波动率长记忆与杠杆效应实证
    takeaway: 证实能源期货对数波动率具极强长记忆性（Hurst ~ 1.0），波动聚类周期远超普通假设。
  - doc_id: paper_schneider_tavin_2015_seasonal_sv
    role: 商品季节性随机波动率与萨缪尔森到期效应建模
    takeaway: 将萨缪尔森到期波动衰减因子与分段连续季节性方差水平结合，刻画农产品与能源期货跨到期日非线性波动结构。
  - doc_id: pdf_htsc_gold_short_term_2020
    role: 贵金属（黄金）金融属性与美债实际利率驱动实证
    takeaway: 华泰金工证明黄金短期核心锚为美国实际利率（月度相关 -0.84，互为格兰杰因果）与美国通胀，迥异于工业品库存逻辑。
  - doc_id: rpt_3787746
    role: 中国商品期货 CTA 因子分板块适用性对比
    takeaway: 海通证券验证黑色板块对时序动量适应性最强，而部分农产品/弱趋势品种截然相反，强力支持分板块差异化建模。
  - doc_id: rpt_3766771
    role: 期限结构稳定性与展期收益策略详解
    takeaway: 天风证券结合现货溢价、对冲压力与存储理论，验证区分期限结构稳定度可显著提升展期 Carry 策略夏普。
exchange_rulebooks:
  - exchange: SHFE / INE
    title: 上海期货交易所与上海国际能源交易中心风险控制、交割及交易细则
    url_or_ref: https://www.shfe.com.cn/ & /home/xav/project/commodity_daily_data/commodity_exchange_params_daily.parquet
    key_clauses: 平今/平昨显式指令路由与差异化收费、自然人交割月前清零、单边市扩板加保与三板强平、RU 11月老胶仓单注销、夜盘分三档至 23:00/01:00/02:30。
  - exchange: DCE / CZCE / GFEX
    title: 大商所、郑商所、广期所风险控制管理办法与合约交割细则
    url_or_ref: https://www.dce.com.cn/ · https://www.czce.com.cn/ · https://www.gfex.com.cn/
    key_clauses: 自然人交割月前一月最后交易日清零、主力 01/05/09 集中结构、广期所全品种无夜盘、LC/SI 定期仓单强制注销机制。
dossier_rel_path: asset_dossiers/futures_commodity.md
---

# 中国商品期货（五大板块：黑色 / 有色 / 能化 / 农产品 / 贵金属）标的机理与建模必查手册

> **核心警示**：商品期货绝不是“82 条同质化 K 线”。五个交易所、五个子板块、四套夜盘收盘时间、迥异的仓单注销日历与动态平今费率，决定了任何“黑盒纯价量截面统一喂入模型”的方案都会在换月跳空、涨跌停板锁死、平今高费或板块同向踩踏中隐性失血。

---

## 1. 合约物理与交易所制度规则

### 1.1 五大交易所与 82 品种制度全景（对齐本地 `commodity_contract_specs.parquet`）

| 交易所 | 本地规格品种数 | 代表品种 | 夜盘时段（节假日前一日无夜盘） | 自然人禁入交割月清零节点 | 平今仓与核心特色规则 |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **SHFE 上期所** | 21 | `RB/HC/CU/AL/ZN/NI/AU/AG/RU/BU/FU/SP/AO` | 黑/化 `23:00`；有色 `01:00`；金银 `02:30` | 最后交易日前第 5 个交易日收盘前 | **强制区分平今/平昨指令**，热点期平今费骤增；`RU` 每年 11 月老胶注销 |
| **INE 上期能源** | 5 | `SC/LU/NR/BC/EC` | `SC` 至 `02:30`；`BC` 至 `01:00`；`LU/NR` 至 `23:00`；`EC` 无夜盘 | `SC` 最后交易日前第 8 日（其他第 5 日） | 同 SHFE 平今/平昨分离；`EC` 欧线为现金交割（其余实物交割） |
| **DCE 大商所** | 23 | `I/J/JM/M/Y/P/C/A/B/L/PP/V/EG/EB/PG/LH/JD` | 大多 `23:00`；`LH/JD/BB/FB` 无夜盘 | 交割月前一个月最后交易日收盘前 | 主力高度集中 `01/05/09`；`I/J/JM` 政策限仓与平今费动态高频调整 |
| **CZCE 郑商所** | 28 | `TA/MA/FG/SA/PX/CF/SR/OI/RM/AP/CJ/SF/SM/UR` | 多数 `23:00`；`AP/CJ/SF/SM/UR/PK` 无夜盘 | 交割月前一个月最后交易日收盘前 | 强季节性与交割品级升贴水敏感（苹果/红枣/棉花/白糖） |
| **GFEX 广期所** | 5 | `SI/LC/PS/PT/PD` | **全品种无夜盘** | 交割月前一个月最后交易日收盘前 | 工业硅/碳酸锂/多晶硅设有定期**仓单集中强制注销**机制 |

### 1.2 四条必须写入底层引擎的物理红线
1. **结算价盯市而非收盘价**：次日涨跌停板基准与保证金占用由当日全天 VWAP **结算价**决定；2020-01-01 前历史成交量/持仓量为双边统计，必须统一换算为**单边口径**（`VolumeSingleSide` / `OpenInterestSingleSide`）。
2. **连续涨跌停（单边市）扩板、加保与三板强平**：D1 封板 -> D2 扩板加保 -> D3 仍封死可触发暂停交易或**交易所强制减仓（盈利方与亏损方按比例对冲强平）**。
3. **自然人严禁进交割月**：违规强平遵循**盈利没收、亏损自担**的极端不对称惩罚规则。
4. **SHFE / INE 平今仓手续费与平昨优先路由**：交易系统必须显式发送 `CloseYesterday` 优先平昨再平今（参见 `Futures/Futures_CTA_Adapted/cpp_executor/`），回测必须逐日读取 `close_today_fee_val`。

---

## 2. 一阶与二阶定价锚及核心驱动因素

### 2.1 一阶通用定价锚：仓储理论与展期收益
$$F(t, T) = S_t \cdot \exp\big((r + u - y_{\text{conv}})(T - t)\big), \qquad \text{RollYieldAnn} = \ln\left(\frac{\text{Settle}_{\text{near}}}{\text{Settle}_{\text{far}}}\right)\cdot\frac{12}{\text{MonthDiff}}$$
- **低库存 -> 高便利收益 $y_{\text{conv}}$ -> 现货升水（Backwardation）**：做多期货天然获取正向展期 Carry；**高库存 -> 仓储费主导 -> 期货升水（Contango）**：做多持续失血（`paper_nber_13249_comm_fundamentals` 实证低库存组合年化跑赢高库存组合 **+8.06%**）。

### 2.2 五大子板块核心定价锚与异质性对照（核心防盲区表）

| 子板块 | 核心品种 | 一阶定价锚（核心基本面） | 二阶驱动与独有陷阱 | 外盘依赖度 |
| :--- | :--- | :--- | :--- | :---: |
| **1. 黑色系** | `RB, HC, I, J, JM, SF, SM` | 中国地产新开工/基建需求、高炉/电炉利润（`RB - 1.6*I - 0.5*J`）、限产与供给侧政策 | 政策强干预与行政限仓高发（2021 煤炭连续跌停）；与化工（相关 0.51）、有色（0.46）强波动溢出（`paper_cn_ferrous_spillover_2022`） | 低（中国主导定价） |
| **2. 有色金属** | `CU, AL, ZN, PB, NI, SN, AO, LC, SI` | 全球制造业 PMI、能源转型需求、LME/SHFE 显性库存与沪伦比值进口盈亏、冶炼加工费 TC/RC | 极低显性库存极易引发逼仓（2022 伦镍事件）；`CU/NI` 深度锚定 LME 隔夜价格；`LC/SI` 受仓单强制注销与高弹性产能出清驱动 | **极高**（LME 定价） |
| **3. 能源化工** | `SC, FU, LU, TA, MA, EG, PP, L, V, PX, SA, FG, RU` | 国际原油（Brent/WTI）成本传导 + 裂解/PX-PTA/MTO 煤化工替代利润 + 装置检修 | 能源波动率具极强长记忆（`Hurst ≈ 1.0`，`paper_kristoufek_2014_energy_leverage`）；`RU` 11 月老胶注销制造跨月悬崖；`SA/FG` 投机高拥挤频繁被提平今费 | 高（Brent/WTI） |
| **4. 农产品** | `M, RM, Y, P, OI, C, A, B, CF, SR, AP, LH` | 主产区天气（拉尼娜/厄尔尼诺）、USDA 供需报告、油脂油料压榨利润、生猪能繁母猪周期 | 极强**季节性波动率与新旧作交割月切换**（`paper_schneider_tavin_2015_seasonal_sv`）；`AP/CJ/LH` 交割品级争议与升贴水巨大；受地缘/关税冲击显著（`arxiv_2404_01641`） | 高（CBOT/ICE/BMD） |
| **5. 贵金属** | `AU, AG` | **金融货币属性压倒商品属性**：10Y 美债实际利率（TIPS，月相关 `-0.84`）、美元指数、全球央行购金与避险 | 黄金趋势平滑且近无仓储逼仓逻辑；白银兼具工业属性与极高 Beta，金银比极端扩张期常现剧烈补涨/补跌；国内夜盘至 `02:30` 紧盯 COMEX 与 FOMC 数据 | **极高**（COMEX/LBMA） |

---

## 3. 历史真实踩坑案例与非对称死亡陷阱

1. **2016-11-11 “双十一”夜盘全市场涨停砸跌停**：多头趋势极度拥挤遇交易所连发降温通知，21:40 起程序化止损踩踏致棉花、PTA、橡胶、塑料等数十品种 15–30 分钟内从涨停板直线砸死跌停板，单夜击穿高杠杆 CTA 账户。
2. **2020-04-20 WTI 负油价（`-37.63` 美元/桶）**：库容耗尽击穿零价下界，国内节假日休市叠加外盘暴跌导致开盘无量跳空，对数价格模型与近月抄底多头全面崩盘。
3. **2021-10 动力煤（`ZC`）行政保供连续一字跌停**：交易所连续提保至 20%–40% 并大幅收紧开仓限额，`ZC` 连续无量一字跌停令“收盘止损”假设彻底作废，随后该品种永久僵尸化。
4. **2022-03 伦镍逼仓与沪镍（`NI`）三连涨停强平**：低库存叠加俄乌冲突致 LME 停牌并史无前例作废成交，沪镍触发三板强平，跨市场套利空头遭遇“盈利腿被取消 + 亏损腿连续涨停锁死”的毁灭性打击。
5. **未复权主力连线的“换月幻觉”与平今高费漏计**：`arxiv_2612_04031` 严格证明未复权主力连线上的机器学习预测增益往往仅是对可预测换月跳空的机械拟合；叠加 2020 前双边量仓未归一与 SHFE 平今高费漏计，极易产出“回测夏普 2.5、实盘阴跌”的伪策略。

---

## 4. 实盘必接字段清单（Mandatory Data Contract）

| 字段 ID | 数据内容 | 级别 | 本地状态 | 本地数据湖路径 | 核心校验列 | 口径说明与缺口警示 |
| :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| `comm_dominant_enriched_causal` | 全市场 80 活跃交易品种因果主力连续（含复权/展期/涨跌停/参数） | **Mandatory** | **`live`** | `/home/xav/project/commodity_daily_data/commodity_futures_dominant_enriched_causal.parquet` | `TradingDay, ProductID, DominantContract, SettlementPrice, VolumeSingleSide, OpenInterestSingleSide, RollYieldAnn, Ret1D, AdjCloseBack, is_limit_up, is_limit_down, spec_margin_ratio, trade_fee_val, close_today_fee_val, param_source` | 143,078 行、80 品种（含 `B` 与 `PX`，不含无日频数据的 `BB/FB`），已标记 310 次涨停 / 228 次跌停；全合约见 `commodity_futures_daily.parquet`（1,374,296 行） |
| `comm_exchange_params_daily` | SHFE/INE/CZCE 官方逐日保证金/涨跌停/手续费/平今费 | **Mandatory** | **`partial`** | `/home/xav/project/commodity_daily_data/commodity_exchange_params_daily.parquet` | `TradingDay, ExchangeID, ProductID, spec_margin_ratio, limit_up_pct, trade_fee_val, close_today_fee_val, position_limit` | SHFE/INE/CZCE 1,138,708 行官方逐日真值；**DCE/GFEX 无公开 10 年归档**，富化表中以 `param_source='rule_inferred_static'` 显式标明 |
| `comm_contract_specs` | 82 品种合约乘数与最小变动价位 | **Mandatory** | **`live`** | `/home/xav/project/commodity_daily_data/commodity_contract_specs.parquet` | `ProductID, ExchangeID, multiplier, tick_size, default_limit_pct, default_margin_pct` | 覆盖五大所 82 品种 |
| `comm_macro_fx_and_rf` | 人民币汇率、无风险利率与跨市场假日日历 | Recommended | **`live`** | `/home/xav/project/macro_cross_asset_data/fx_cny_daily.parquet` | `USDCNY_mid, USDCNY_best, usdcny_ret_1d` (+ `trading_calendars_cn_hk_us.parquet`) | 用于长假外盘风险检测与贵金属/有色汇率折算 |
| `comm_seat_oi_and_warehouse_receipts` | 前 20 席位持仓、标准仓单与现货基差/社会库存 | Recommended | **`partial`** | `/home/xav/project/Futures/Futures_CTA_Adapted`（局部 SHFE/INE 席位） | `top20_long_oi, top20_short_oi, warehouse_receipt_vol, spot_price` | 全市场 10 年现货价格、仓单注销日历与社会库存尚未全量物化 |
| `comm_intraday_l2_and_overseas_benchmarks` | 500ms L2 盘口 Tick 与 LME/COMEX/CBOT 隔夜行情 | Recommended | **`partial`** | `/home/xav/project/tick_batch_store/`（局部切片） | `timestamp, bid_px1, ask_px1, lme_close, comex_close` | 日频 CTA 不阻塞；跨市套利与高频做市强依赖 |

---

## 5. Regime 极端分位风控护栏建议

1. **涨跌停锁死与三板强平防护（`COMM_GR_LIMIT_LOCK_AND_3BOARD`）**：回测强制拦截 `is_limit_up`/`is_limit_down` 成交；实盘 D1 封板停止逆势加仓并预留 `+5%` 扩板加保缓冲，D2 封板次日集合竞价优先降仓。
2. **自然人交割月清零与仓单注销月过滤（`COMM_GR_DELIVERY_MONTH_AND_RETAIL_BAN`）**：交割月前至少 10 日完成因果换月；对跨 `RU` 11 月及 `LC/SI` 强制仓单注销月的展期信号做剥离。
3. **长假外盘跳空降杠杆（`COMM_GR_PRE_HOLIDAY_MARGIN_GAP`）**：春节/国庆/五一前 2 个交易日按提保后保证金重算风险度，将外盘强关联品种（`AU/AG/CU/SC/Y/P/M`）隔夜风险暴露压至常规的 **50%–70%**。
4. **五大板块风险上限与僵尸合约熔断（`COMM_GR_SECTOR_CAP_AND_VOL_TARGET`）**：单板块风险预算上限 `<=30%–35%`；动态剔除 20 日均成交额 `<1 亿元` 的僵尸合约与受限仓管控品种。

---

## 6. 权威溯源研报与交易所手册索引

### 6.1 Research_KB 库内核心锚定研报
- [`arxiv_2612_04031`] Independent Research（2026）：*Contract Rolls Change the Persistence Benchmark for Commodity Futures Forecasts* —— 严格证明未复权主力连线的换月跳空幻觉。
- [`paper_nber_13249_comm_fundamentals`] Wharton/Yale（2007）：*The Fundamentals of Commodity Futures Returns* —— 仓储理论、便利收益与库存溢价实证。
- [`paper_nber_erb_harvey_2006_comm`] TCW/Duke NBER（2005）：*The Tactical and Strategic Value of Commodity Futures*。
- [`gh_repro_cta_alpha_22factors`] quantskills（2026）：中国商品期货 CTA 22 因子库与实证方向校准。
- [`paper_cn_ferrous_spillover_2022`] 黑色金属期货跨板块溢出；[`paper_kristoufek_2014_energy_leverage`] 能源波动率长记忆；[`paper_schneider_tavin_2015_seasonal_sv`] 季节性波动率与萨缪尔森效应；[`pdf_htsc_gold_short_term_2020`] 华泰黄金短期实际利率定价；[`rpt_3787746`] 海通分板块 CTA 因子适用性；[`rpt_3766771`] 天风期限结构展期策略。

### 6.2 官方交易所规则手册
- 上期所/上期能源（`shfe.com.cn`）、大商所（`dce.com.cn`）、郑商所（`czce.com.cn`）、广期所（`gfex.com.cn`）最新《风险控制管理办法》《交割细则》及每日交易参数公告。
