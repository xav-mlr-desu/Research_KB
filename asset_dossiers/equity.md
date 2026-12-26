---
schema_version: "2.0"
dossier_id: dossier_equity
asset_id: equity
title_zh: 中国 A 股现货（沪深北交 + 沪深港通 AH 跨境）标的机理与建模必查手册
title_en: China Onshore A-Share Equity (SSE / SZSE / BSE + Stock Connect AH) Asset Dossier
status: active
version: "1.0.0"
last_verified_date: "2026-12-27"
market_region: cn_onshore
exchanges:
  - SSE
  - SZSE
  - BSE
  - HKEX
instruments:
  - SSE_MAIN
  - STAR_688
  - SZSE_MAIN
  - CHINEXT_300
  - BSE_920
  - AH_CONNECT_212
target_desks:
  - cn_equity
  - hft_maker
  - multi_asset
sub_sectors: []
summary: >-
  中国 A 股市场由严格 T+1 交易制度、分板块涨跌停板（5%/10%/20%/30%）、做空受限（融券高成本 ~8.5%/年且券源稀缺）、
  高散户占比引发的极端反转/处置效应/隔夜低开高走异象，以及严苛的财务/面值退市与 PIT 财报披露时点机制共同塑造。
  一阶风险由 CNE6 风格（市值/微盘、流动性、波动率、Beta）与申万一级行业暴露主导；二阶非线性陷阱高度集中于：
  微盘股流动性踩踏（2024-02）、跌停锁死无法卖出、三套复权口径混算与北交所晚间披露同日标注导致的 1 日未来函数、
  以及 AH 跨境港股通红利税差异（H 股 20% vs 红筹股 28%）与港股休市停牌错位。
contract_mechanics:
  settlement_type: 股票 T+1 交收（资金 T+0 可用、T+1 可取）；严格遵循 A 股 T+1 卖出物理约束（当日买入 shares 严禁当日卖出，须拆分 overnight_sellable 与 bought_today）
  lot_size_and_tick: >-
    最小变动价位 0.01 元；主板/创业板/北交所买入须为 100 股整数倍（零股可一次性卖出）；
    科创板（688xxx）单笔申报须 >= 200 股（可按 1 股递增，如 201 股）。
  trading_hours: >-
    开盘集合竞价 09:15-09:25（09:15-09:20 可撤单伪单高发区，09:20-09:25 不可撤单真实撮合区）；
    连续竞价 09:30-11:30、13:00-14:57；收盘集合竞价 14:57-15:00（深市/沪市/北交所均设 3 分钟尾盘集合竞价）。
  price_limits: >-
    沪深主板 ±10%、风险警示 ST/*ST ±5%（注：创业板/科创板 ST 仍为 ±20%）；创业板（300/301xxx）与科创板（688xxx）±20%（新股前 5 日不设涨跌停）；
    北交所（920xxx）±30%（新股首日不设涨跌停）。收盘真封死涨跌停状态码为 LIMIT_STATUS ∈ {+2, -2}（{+1, -1} 为炸板/翘板）。
  short_selling_and_margin: >-
    两融标的仅覆盖部分股票；融券年化费率基准约 850bp/年且热门空头券源严重匮乏，叠加转融通阶段性暂停/收紧，纯多空股票市场中性高度依赖股指期货空头对冲而非个股融券。
  delisting_and_st_rules: >-
    常态化退市新规覆盖四类：交易类（连续 20 个交易日收盘价 < 1 元面值退市或总市值低于红线，无退市整理期）、财务类（扣非亏损+营收不达标、净资产为负、非标审计）、
    规范类与重大违法类；基本面与行情面板必须做严格 PIT 退市僵尸股屏蔽，禁止幸存者偏差。
  t_plus_rule: 严格 T+1（次日方可卖出）；A 股日年化口径统一按 243 个交易日计算
  fee_notes: >-
    卖出单边印花税 0.05%（2023-08-28 起减半，之前为 0.1%）；过户费双边 0.001%（0.1bp）；券商佣金双边约 1-3bp（最低 ¥5/笔）；
    股息红利个人所得税按持股期分档（<=1个月 20%、1个月-1年 10%、>1年 0%）；港股通南向股息税 H 股 20%、红筹股 28%（企业持有满 12 个月可免企业所得税但个人/公募通常按 20%/28% 扣缴）。
  special_mechanics: >-
    (1) 沪深 L2 协议差异：深市逐笔含撤单码 "4"，沪市 2021-05 起上线逐笔委托但与深市存在微观协议差，跨市微观特征入模前须执行 demean_by_exchange_board；
    (2) 三套复权口径不可混算：后复权（上市首日=1.0）仅用于收益率/因子计算，不复权价（RAW_CLOSE）用于整手股数与股价水平，ADJ_VWAP 必须由 raw_vwap * adj_close / raw_close 重构；
    (3) 财报 PIT 红线：北交所 920xxx 100% 财报在收盘后 16:50-21:00 上传却标当天为 PUBLISH_DATE，必须按 ACT_PUBTIME < T 09:15 严格截断并顺延至 T+1。
pricing_anchors:
  - order: first_order
    name: CNE6 风险风格暴露与行业 Beta（多因子截面一阶风险分解）
    formula_or_mechanism: >-
      r_i = sum_k (X_{i,k} * f_k) + u_i；其中风格因子涵盖 Size（市值/非线性中市值）、Beta、Momentum、Volatility、
      Liquidity（换手率）、Earnings Yield（EP）、Book-to-Price（BP）、Growth、Leverage、Sentiment（ANALSENTI）与申万 21/31 行业哑变量。
      纯 Alpha 必须在 CNE6 + SW 行业正交后评估其独立信息比。
    primary_drivers:
      - 大小盘风格周期（微盘/中证 1000 vs 沪深 300/红利）与公募/量化/国家队资金结构切换
      - 申万一级行业景气度与宏观信用/利率脉冲
      - 指数成分股权重约束（如指增组合相对 HS300/ZZ500/ZZ1000 跟踪误差与行业偏离盒）
    blind_spot_if_ignored: >-
      未做市值/流动性/波动率中性化的选股因子往往只是“隐性微盘/低价/低换手风格赌注”，在 2017 蓝筹白马牛、2021 茅指数切换或 2024-02 微盘踩踏中瞬间回撤 20%-35%。
  - order: first_order
    name: 行为金融、流动性与短期反转/量价微观结构 Alpha
    formula_or_mechanism: >-
      A 股散户成交占比高且做空受限，催生三大结构性特征：(1) 5-20 日强短期反转与处置效应（CGO）；
      (2) 日内高频聪明钱切割、盘口失衡、开盘集合竞价 09:20-09:25 不可撤买压与低振幅切割动量；
      (3) 全市场显著“隔夜低开高走”异象（隔夜负收益、日内正收益，华泰 2019 经典发现）。
    primary_drivers:
      - 零售资金羊群效应、两融杠杆流与龙虎榜游资短线博弈
      - 涨停板制度制造的次日溢价与排单排队微观动力学
    blind_spot_if_ignored: >-
      (1) 简单按海外 12-1 动量规律做多 A 股过去 1 个月涨幅冠军会承受严重负收益；
      (2) 日频因子若未区分多头排序 Alpha（LONG_ALPHA）与尾部排雷（SHORT_VETO），用线性排序混入黑名单毒因子反而伤害纯多头收益；
      (3) 忽略日内冲击成本与 09:24:53 真实集合竞价撮合容量会导致高频/打板策略回测严重高估。
  - order: second_order
    name: 拥挤度、相关性扩散与量化同质化流动性反身性
    formula_or_mechanism: >-
      高换手/高 PCA 吸收率（同涨同跌度）/微盘股相对全 A 成交占比极值，反映多头筹码高度拥挤；
      一旦触发量化基金集中降杠杆或赎回，流动性最差的小微盘率先遭遇无承接抛压并形成“净值回撤 -> 强平/赎回 -> 抛售同质因子股”负反馈。
    primary_drivers:
      - 全市场量化私募/公募指增与 DMA 杠杆规模同质化程度
      - 行业/主题成交额占比历史分位（>90%-95% 拥挤预警）
    blind_spot_if_ignored: >-
      在微盘/高换手因子历史夏普最高的尾部放宽风格暴露约束，将在类似 2024-02 的流动性黑天鹅中遭遇 10 天抹平 3 年超额的毁灭性打击。
  - order: second_order
    name: PIT 财报重述、机构持仓滞后披露与 AH 跨境税制/休市摩擦
    formula_or_mechanism: >-
      财报披露存在次年比较列重述与北交所收盘后上传同日标期陷阱；公募半年报/年报重仓（7/1月中）与全持仓（8/4月底）错峰披露长达 45-90 天；
      AH 双重上市 212 对股票存在显著港股通红利税差（205 只 H 股 20% vs 7 只红筹股 28%）、汇率敞口与港股独立停牌/休市错位。
    primary_drivers:
      - 上市公司公告时间戳（ACT_PUBTIME）与法定披露窗口
      - 沪深港通标的名单动态进出与两地交易日历非重叠日
    blind_spot_if_ignored: >-
      直接用 PUBLISH_DATE 或 MIN(PUBLISH_DATE)+SUM(HOLD_VOL) 或未剥离红利税算 AH 价差，会在回测中悄悄注入 1 天至 90 天不等的未来函数或虚构 1%-3% 年化套利收益。
historical_traps:
  - trap_id: EQ_TRAP_2016_CIRCUIT_BREAKER
    event_date: "2016-01-04 与 2016-01-07"
    title: 2016 年初熔断机制磁吸效应（开盘 15 分钟全市场停摆）
    mechanism: >-
      沪深 300 设 5% 暂停 15 分钟、7% 全天休市两档熔断，阈值过窄激发剧烈“磁吸效应”，1 月 4 日与 1 月 7 日全市场流动性瞬间真空，
      1 月 7 日开盘仅交易 14 分钟即触发 7% 全天休市，公募/量化调仓与止损完全无法执行。
    asymmetric_loss_profile: >-
      依赖盘中动态止损或日内 VWAP 均匀拆单的执行算法在流动性瞬间消失时完全失灵，被迫承受次日巨幅跳空亏损。
    prevention_rule: >-
      组合必须按极端日跳空 -7%~-10% 做隔夜压力测试，严禁假定盘中随时可按历史平均冲击成本平仓。
  - trap_id: EQ_TRAP_2024_FEB_MICROCAP_STAMPEDE
    event_date: "2024-01-29 至 2024-02-08（crash2401）"
    title: 2024 年初量化微盘股流动性踩踏与超额断崖回撤
    mechanism: >-
      大量指增与 DMA 量化中性策略长期超配微盘股（市值下沉获取高 Alpha），2024 年 1 月末遭遇雪球敲入 + 国家队托底大盘沪深 300 抽血效应，
      引发微盘股连续跌停锁死与 DMA 强平踩踏：万得微盘股指数 7 个交易日暴跌逾 40%，中证 500/1000 指增超额单周暴跌 10%-15%。
    asymmetric_loss_profile: >-
      正常年份温和赚取 15%-20% 年化超额的“市值下沉”组合，在两周内回吐 2-3 年全部超额，且个股收盘封死 -10%/-20% 跌停导致优化器根本无法调仓换股。
    prevention_rule: >-
      严格锁定 CNE6 市值与流动性风格暴露硬盒约束（禁止无约束市值下沉），严禁缩池重训牺牲截面泛化，并强制将 crash2401（2024-01..02）与 rev924（2024-09..10）纳入标配压力测试窗。
  - trap_id: EQ_TRAP_2024_924_V_REVERSAL
    event_date: "2024-09-24 至 2024-10-08（rev924）"
    title: 2024 年“924”史诗级政策 V 型暴涨与择时/反转策略踏空双杀
    mechanism: >-
      2024-09-24 央行/证监会/政治局政策组合拳在极度悲观底部引爆逼空式暴涨，沪深 300 短短 6 个交易日飙升逾 30%，
      10 月 8 日开盘千股竞价一字涨停（全市场买不到），随后 10 月 9 日起剧烈回调 15%。
    asymmetric_loss_profile: >-
      (1) 线性择时降仓模型在极度低迷时仓位最低，100% 踏空最关键的 30% V 型反弹且在涨停板买不回；
      (2) 市场中性空头因期指升水暴走+保证金瞬间耗尽面临强平，而 10 月 8 日追高买入者则在次日承受 T+1 无法止损的暴跌。
    prevention_rule: >-
      禁止在满仓指增主线上叠加粗糙离散择时仓位开关（相关性扩散/情绪指标定位为 MONITOR_ONLY）；中性策略必须预留应对单周指数暴涨 +25% 的期指保证金冗余。
  - trap_id: EQ_TRAP_DATA_PIT_AND_ADJ_POISON
    event_date: "Ashare_LFT 底层代码审计实证发现（14 类污染前缀与跨源陷阱）"
    title: 三套复权混算、.fea 去前导零丢失深市 26% 标的与北交所财报 1 日未来函数
    mechanism: >-
      (1) 上游 .fea 列名剥离前导零（'1' 而非 '000001'），直接与 SQL 取交集将静默丢失 1,494 只深市主板/中小板股（26.4%）；
      (2) 直接用不复权 VWAP_FD 除以后复权 ADJ_CLOSE_FD 会退化为上万倍复权乘数噪音；
      (3) 北交所 920xxx 100% 财报盘后上传却标当日 PUBLISH_DATE，且上游 VRET_/SOD_EVENTS_/SOD_HALT_ 等 14 类 .fea 含隐性未来函数；
      (4) dyes_ai 一致预期库已停更于 2024-09-15。
    asymmetric_loss_profile: >-
      回测呈现出极其平滑的虚假 Alpha，一旦上线实盘（实时无未来信息）IC 瞬间归零甚至反号。
    prevention_rule: >-
      强制通过 PreprocessedPanelSource 统一执行 zfill(6)、后复权 VWAP 重构、ACT_PUBTIME < 09:15 顺延、盘后批量 .fea 强制 shift(1)、
      14 类污染前缀硬黑名单拦截及前缀截断因果校验（max abs diff < 1e-10）。
mandatory_data_contract:
  - field_id: eq_daily_ohlcv_adj_status
    name: 全市场 A 股日频后复权/原始 OHLCV、VWAP、ST 与五态涨跌停状态面板
    importance: mandatory
    local_status: live
    local_lake_path: /home/xav/project/fea_mirror/basic/ (+ /home/xav/project/fea_self_computed/)
    exact_columns:
      - ADJ_OPEN_FD
      - ADJ_HIGH_FD
      - ADJ_LOW_FD
      - ADJ_CLOSE_FD
      - CLOSE_FD
      - VWAP_FD
      - AMOUNT_FD
      - ISOPEN_FD
      - ST_FD
      - LIMIT_STATUS_FD
    update_freq: daily
    caveat: 加载入口必须 zfill(6) 剔除 B 股（200xxx/900xxx），按 VWAP_FD * ADJ_CLOSE_FD / CLOSE_FD 重构后复权 VWAP，收盘真封板拦截仅看 LIMIT_STATUS ∈ {+2, -2}；严禁读取 VRET_/SOD_EVENTS_ 等 14 类黑名单前缀。
  - field_id: eq_cne6_sw_risk_and_weights
    name: CNE6 风格风险暴露、申万行业分类与宽基指数成分股权重
    importance: mandatory
    local_status: live
    local_lake_path: /home/xav/project/fea_mirror/pulled/risk_exposure/ (+ /home/xav/project/fea_mirror/basic/index/)
    exact_columns:
      - CNE6_EXPOSURE_SIZE
      - CNE6_EXPOSURE_BETA
      - CNE6_EXPOSURE_MOMENTUM
      - CNE6_EXPOSURE_LIQUIDITY
      - CNE6_EXPOSURE_VOLATILITY
      - CNE6_EXPOSURE_ANALSENTI
      - SW21_IND_1ST_FD
      - CALC_WEIGHT_HS300_FD
      - CALC_WEIGHT_ZZ500_FD
      - CALC_WEIGHT_ZZ1000_FD
    update_freq: daily
    caveat: 全部为盘后落盘特征，T 日盘前/盘中必须 .shift(1)；ANALSENTI 偶发少 1 行须取日期交集。
  - field_id: eq_csi_tri_benchmarks
    name: 宽基全收益基准指数（H00300 / H00016 / H00905 / H00852）与股息拖累
    importance: mandatory
    local_status: live
    local_lake_path: /home/xav/project/macro_cross_asset_data/csi_total_return_indices_daily.parquet
    exact_columns:
      - trading_day
      - pri_code
      - tri_code
      - pri_close
      - tri_close
      - div_ret_1d
      - ttm_div_yield_causal
    update_freq: daily
    caveat: 2010-01-04 至 2026-12-25 全量 4,124 个经核验 CN 交易日（16,496 行）四宽基全收益，用于消除 PRI 基准 1%-2.9% 年化分红漏计偏差。
  - field_id: eq_intraday_l2_and_auc924
    name: 日内 1m/L2 盘口切片与真实 09:24:53 集合竞价撮合面板（SmartAuc / Tick-LOB）
    importance: mandatory
    local_status: live
    local_lake_path: /home/xav/project/fea_mirror/l2/ (+ /home/xav/project/fea_self_computed/kb_p1_intraday & tick_batch_store)
    exact_columns:
      - L2EX_SPREAD_MED_BP
      - OB_THICKNESS
      - IS_ADVSEL_FD
      - auc924_dir
      - bid_px1
      - ask_px1
    update_freq: intraday
    caveat: 真实 09:24:53 文件缺失时严禁回退至 09:25 或收盘价代理（主底线恒定 Cont_VWAP）；沪深微结构面板入模前须 demean_by_exchange_board。
  - field_id: eq_pit_fundamentals_and_flow
    name: PIT 财务三表、分红公告与干净日频四档资金流（MySQL 物化面板）
    importance: recommended
    local_status: partial
    local_lake_path: /home/xav/project/fea_self_computed/mysql_wave1bc/ (+ 内网 dyes_stock 只读物化)
    exact_columns:
      - MERGED_FLAG
      - END_DATE_REP
      - ACT_PUBTIME
      - NET_INFLOW_S
      - NET_INFLOW_L
      - NET_INFLOW_XL
    update_freq: daily
    caveat: 本地已物化高频使用面板，全库 807GB 位于内网 MySQL；dyes_ai 一致预期停更于 2024-09-15，新研究改用 CNE6_EXPOSURE_ANALSENTI；严禁使用 mkt_equn_mf 滚动窗口做 1 日差分。
  - field_id: eq_ah_cross_border_tax_status
    name: 212 对 AH 跨境配对主表（20% vs 28% 红利税）、港股停牌状态与历年分红
    importance: recommended
    local_status: live
    local_lake_path: /home/xav/project/macro_cross_asset_data/ah_pair_master.parquet
    exact_columns:
      - hk_code
      - a_code
      - hk_dividend_tax_rate
      - tax_classification_basis
      - is_southbound_connect_asof_latest
      - reg_place
    update_freq: daily
    caveat: 配套 /home/xav/project/macro_cross_asset_data/ah_hk_daily_trading_status.parquet（543,917 行，含 is_hk_suspended 5,521 停牌行及 hk_ttm_div_yield）与 ah_dividends_history.parquet（4,869 行）；注意 is_southbound_connect_asof_latest 为 2026-12-25 截面快照而非历史 PIT 港股通名单。
regime_guardrails:
  - guardrail_id: EQ_GR_STYLE_AND_MICROCAP_BOX
    indicator: 组合相对基准 CNE6 Size / Liquidity / Volatility 主动暴露与微盘股（后 10% 市值）权重
    normal_regime: 指增组合风格暴露锁在硬盒内（如 |Size| <= 0.3-0.5σ，行业偏离 <= 2%-3%）
    extreme_threshold: 未约束市值下沉导致微盘权重 > 15% 或 CNE6 Size 负暴露深于 -1.0σ，且微盘成交占比突破历史 90% 分位
    action_rule: 在二阶锥优化器层强制锁定 CNE6 风格盒与单股/流动性换手约束，严禁放宽市值盒追逐高历史回测超额。
    rationale: 2024-02 微盘股踩踏证明无约束市值下沉的风险收益呈极端负偏态。
  - guardrail_id: EQ_GR_CROWDING_AND_TURNOVER_REGIME
    indicator: 单行业/风格拥挤度历史 5 年分位（换手率 + PCA 前 2 主成分吸收率）
    normal_regime: 拥挤度分位 < 85%
    extreme_threshold: 单行业拥挤度突破 95% 分位，或全市场 60 日换手率与相关性扩散同时突破 95% 分位
    action_rule: 行业轮动组合剔除最拥挤 Top 行业递补次优；满仓指增主线保持满仓但将相关性扩散指标作为风险侧监控（MONITOR_ONLY），避免粗糙离散降仓踏空 924 式 V 反。
    rationale: 参见华泰（pdf_htsc_fund_rot09_crowding_ind）与信达（pdf_cindasc_crowd_ind_rot_2022）拥挤度风控实证及 Ashare_LFT 924 复盘。
  - guardrail_id: EQ_GR_LIMIT_AND_T1_EXEC_LOCK
    indicator: 个股 LIMIT_STATUS_FD ∈ {+2, -2}、ST_FD 与 T+1 可卖股数 overnight_sellable
    normal_regime: 非涨跌停、非停牌、满足整手规则与 T+1 可卖额度
    extreme_threshold: 目标买入股收盘封涨停（+2）或目标卖出股收盘封跌停（-2）或停牌（ISOPEN=0）
    action_rule: 物理撮合硬拒绝涨停买入与跌停/停牌卖出，未成交卖单顺延至下一可交易日；对高毒尾部股（SHORT_VETO）通过风险侧 dvar_extra（作用于绝对持仓 w）压权而非污染多头排序。
    rationale: 保障回测与实盘物理成交完全一致，防止纸面卖出跌停股虚增回撤控制能力。
  - guardrail_id: EQ_GR_PIT_CAUSALITY_GATE
    indicator: 前缀截断因果误差 max_abs_diff 与上游污染前缀扫描
    normal_regime: max_abs_diff < 1e-10，零污染前缀，全量盘后 .fea 已 shift(1)
    extreme_threshold: 任意新增特征前缀截断误差 >= 1e-10 或命中 14 类污染 .fea 黑名单（如 VRET_/SOD_EVENTS_）
    action_rule: 直接熔断阻断入模并拒绝进入 Stage B 回测。
    rationale: 杜绝未来函数污染 OOS 测试预算（oos_test_budget_seq）。
design_checklist:
  - check_id: EQ_CHK_01_ASHARE_PHYSICS_AND_COST
    severity: blocker
    category: 交易物理与成本
    question: 回测是否严格执行 ASHARE_STD_V1（T+1 可卖拆分、主创 100 股/科创 >=200 股、分板块 5%/10%/20%/30% 涨跌停封板锁、卖出 5bp 印花税+最低¥5佣金、243 交易日年化）？
    required_evidence: 回测报告带有 ASHARE_STD_V1 口径印章，并并排输出 Cont_VWAP 与真实 09:24:53 SmartAuc（严禁代理回退）。
    failure_consequence: 忽略跌停锁死、T+1 或真实 L2 冲击成本将使短周期/高换手策略回测严重失真。
    linked_data_fields:
      - eq_daily_ohlcv_adj_status
      - eq_intraday_l2_and_auc924
  - check_id: EQ_CHK_02_PIT_CAUSALITY_AND_ADJ
    severity: blocker
    category: 防前视与数据卫生
    question: 特征工程是否通过前缀截断因果校验（<1e-10）、三套复权口径零混算（ADJ_VWAP 重构）、北交所 ACT_PUBTIME < 09:15 顺延、盘后 .fea shift(1) 及 14 类黑名单拦截？
    required_evidence: 自动化因果单测日志与数据清单校验通过证明；禁止使用停更的 dyes_ai 与错误的 mkt_equn_mf 差分。
    failure_consequence: 静默丢失 26.4% 深市股票、引入 1-90 天未来函数或产生上万倍复权噪音。
    linked_data_fields:
      - eq_daily_ohlcv_adj_status
      - eq_pit_fundamentals_and_flow
  - check_id: EQ_CHK_03_CNE6_BOX_AND_STRESS_WINDOWS
    severity: blocker
    category: 风格暴露与极端压力窗
    question: 组合是否在优化器层锁定 CNE6 风格/行业盒并同步披露 crash2401（微盘踩踏）与 rev924（924 暴涨）极端窗口表现？
    required_evidence: 消融结果表同时展示 Full OOS、crash2401、rev924、主动回撤 actMDD、换手与风险归因。
    failure_consequence: 隐性市值下沉策略在微盘踩踏期崩盘，或粗糙择时策略在 924 踏空 V 型反弹。
    linked_data_fields:
      - eq_cne6_sw_risk_and_weights
      - eq_csi_tri_benchmarks
  - check_id: EQ_CHK_04_FULL_UNIVERSE_TRAINING
    severity: critical
    category: 机器学习建模纪律
    question: 非线性树/深度学习模型是否在全市场流动性截面训练（成分股约束留给下游优化器层），并区分 LONG_ALPHA 与 SHORT_VETO 角色路由？
    required_evidence: 确认未缩池至 HS300/ZZ500 单独重训导致过拟合，且 SHORT_VETO 走绝对持仓 dvar_extra 风险侧。
    failure_consequence: 缩池重训已实证因样本不足导致 OOS 严重退化；毒因子混入多头线性排序会拉低头部选股纯度。
    linked_data_fields:
      - eq_daily_ohlcv_adj_status
      - eq_cne6_sw_risk_and_weights
  - check_id: EQ_CHK_05_SH_SZ_L2_PROTOCOL_NORM
    severity: critical
    category: 跨交易所微结构协议
    question: 使用沪深逐笔/L2 快照构造的微观特征是否剔除深市撤单码 "4"、隔离 09:15-09:20 伪单区并在入模前执行 demean_by_exchange_board？
    required_evidence: 输出沪深主板/双创截面均值差审计（sh_sz_gap -> 0）与盘中非跨午休验证。
    failure_consequence: 模型学到的是“沪深协议差异”而非真实订单簿信息，导致组合偏向单一交易所。
    linked_data_fields:
      - eq_intraday_l2_and_auc924
  - check_id: EQ_CHK_06_AH_TAX_AND_CALENDAR
    severity: warning
    category: 跨境 AH 相对价值（如适用）
    question: 若策略涉及港股通/AH 溢价交易，是否按 H 股 20% vs 红筹股 28% 差异化扣缴红利税并剔除港股单边停牌/休市日？
    required_evidence: 接入 ah_pair_master.parquet 与 ah_hk_daily_trading_status.parquet，并声明南向名单非历史 PIT 的局限。
    failure_consequence: 高估高股息红筹股港股腿净收益 1%-2%/年，或在港股停牌日出现幽灵成交。
    linked_data_fields:
      - eq_ah_cross_border_tax_status
authoritative_reports:
  - doc_id: pdf_htsc_low_open_anomaly_2019
    role: A 股隔夜低开高走结构异象经典实证
    takeaway: 华泰证券证明 A 股与美股截然不同，存在跨越十余年的显著隔夜负收益、日内正收益结构，深刻影响开盘/收盘执行与日内反转建模。
  - doc_id: pdf_htsc_index_enh_guide_2018
    role: A 股指数增强三层框架与偏离度约束指南
    takeaway: 华泰证券证明行业/个股偏离度解释跟踪误差 R² 达 0.42 但几乎不解释超额，论证风格与行业硬盒约束的必要性。
  - doc_id: pdf_htsc_fund_rot09_crowding_ind
    role: 行业/板块拥挤度门限风控框架
    takeaway: 华泰证券通过门限回归筛选出稳健的拥挤度历史分位预警指标，识别筹码过热尾部风险。
  - doc_id: pdf_cindasc_crowd_ind_rot_2022
    role: PCA 吸收率与全市场双拥挤度风控实证
    takeaway: 信达证券构造单行业 PCA 集中度 + 全市场 5 年 95% 分位换手/扩散预警体系，显著压降抱团瓦解回撤。
  - doc_id: pdf_htsec_hf75_lob_recon
    role: 沪深 L2/L3 订单簿还原与执行冲击实证
    takeaway: 海通证券系统对比沪深逐笔接口差异并揭示限价 TWAP 在低流动性下分钟末强制吃单堆积的真实执行陷阱。
  - doc_id: wx_3255612153_2247535580_1
    role: A 股四档资金流恒等式陷阱与散户羊群效应
    takeaway: 开源证券揭露同步大/小单相关性实为资金流恒等式约束下的伪动力学，唯有错位领先滞后结构才携带真实散户羊群 Alpha。
  - doc_id: gh_qp_gfzq_cgo_disposition_2017
    role: A 股处置效应与资本利得突出量（CGO）实证
    takeaway: 广发证券将 CGO 日频换手衰减改造落地 A 股，验证高散户市场行为金融因子的显著月度 IC（-0.063）。
  - doc_id: pdf_htsc_ai22_pbo_cscv
    role: CSCV 回测过拟合概率（PBO）多重检验门禁
    takeaway: 华泰证券引入组合对称交叉验证框架量化策略试错导致的回测过拟合概率，构成多重检验防过拟合理论底座。
exchange_rulebooks:
  - exchange: SSE / SZSE / BSE
    title: 沪深北证券交易所交易规则、退市实施办法与集合竞价细则
    url_or_ref: https://www.sse.com.cn/lawandrules/ · https://www.szse.cn/lawrules/ · https://www.bse.cn/
    key_clauses: T+1 交收、主创 100 股/科创 >=200 股、5%/10%/20%/30% 分板块涨跌停、09:20-09:25 不可撤单竞价、面值/财务四类强制退市规则。
  - exchange: SSE / SZSE / HKEX
    title: 沪深港通业务实施办法与财政部港股通红利税公告（财税〔2014〕81号 / 〔2016〕127号）
    url_or_ref: /home/xav/project/Ashare_LFT/docs/UPSTREAM_DATA.md & /home/xav/project/macro_cross_asset_data/ah_pair_master.parquet
    key_clauses: H 股个人/公募红利税 20%、红筹股综合股息税 28%（企业代扣 10% + 港股通 20%）；沪深港交易日历错位与港股单边停牌规则。
dossier_rel_path: asset_dossiers/equity.md
---

# 中国 A 股现货（沪深北交 + 沪深港通 AH 跨境）标的机理与建模必查手册

> **核心警示**：A 股量化研发最隐蔽的败因往往不是“模型不够复杂”，而是**物理交易制度误设（T+1/涨跌停锁死/平庸滑点）**、**PIT 财报与复权数据静默污染**、以及**把微盘市值下沉风格误当成纯选股 Alpha**。

---

## 1. 合约物理与交易所制度规则

### 1.1 四大板块核心微观与交易制度对照

| 板块 | 代码前缀 | 涨跌停幅度（常规 / ST / 新股） | 买入整手单位 | 集合竞价时段 | 核心特殊规则 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **沪深主板** | `600/601/603/605` / `000/001/002/003` | `±10%` / `±5%` / 前5日不限 | `100` 股整数倍 | `09:15-09:25` · `14:57-15:00` | `09:15-09:20` 可撤伪单区、`09:20-09:25` 不可撤 |
| **创业板** | `300/301` | `±20%` / `±20%` / 前5日不限 | `100` 股整数倍 | 同上 | 连续竞价价格笼子（±2% 有效申报范围） |
| **科创板** | `688` | `±20%` / `±20%` / 前5日不限 | **`>=200` 股起**（可 1 股递增） | 同上（盘后另有固定价格交易） | 最低 200 股门槛，小资金组合易触发整手截断 |
| **北交所** | `920`（原 `8/4`） | **`±30%`** / — / 首日不限 | `100` 股整数倍 | 同上 | **100% 财报在收盘后上传却标当天 `PUBLISH_DATE`** |

### 1.2 成本、做空与退市制度红线
- **严格 T+1 与 243 日年化**：当日买入股数必须记入 `bought_today` 不可日内卖出；A 股策略统一按 **243 交易日/年**年化。
- **摩擦成本**：卖出单边印花税 `0.05%`（2023-08-28 起减半），过户费双边 `0.1bp`，佣金双边约 `1–3bp`（最低 ¥5/笔）；融券年化成本基准 `~850bp/年` 且券源匮乏。
- **常态化退市**：包含交易类（连续 20 日收盘 `<1 元` 面值退市，无整理期）、财务类、规范类与重大违法类；面板必须严格屏蔽退市僵尸股。
- **沪深港通 AH 跨境税制**：南向个人/公募持仓中，**H 股红利税 20%**（205 只）、**红筹股综合红利税 28%**（7 只，含企业层面 10% + 港股通 20% 阶梯代扣）。

---

## 2. 一阶与二阶定价锚及核心驱动因素

### 2.1 一阶定价锚
1. **CNE6 风险风格与申万行业暴露**：Size（市值/非线性中市值）、Liquidity、Volatility、Beta、Momentum、Valuation（EP/BP）、Growth、ANALSENTI 及申万一级行业构成 A 股横截面收益的绝大多数方差。任何宣称高夏普的因子必须先过 CNE6 + 行业正交检验。
2. **高散户结构下的行为金融与量价微观 Alpha**：强短期反转（5–20 日）、处置效应 `CGO`（`gh_qp_gfzq_cgo_disposition_2017`）、全市场跨越十余年的**隔夜低开高走异象**（`pdf_htsc_low_open_anomaly_2019`）、以及集合竞价 `09:20–09:25` 不可撤买压与 L2/L3 订单簿聪明钱切割。

### 2.2 二阶非线性与工程陷阱
1. **量化同质化拥挤与流动性反身性**：当全市场资金涌向微盘股或单一拥挤赛道（PCA 吸收率与 5 年换手分位 `>95%`），流动性会在突发冲击中瞬间抽干，形成不可逆的螺旋踩踏。
2. **数据工程三类致命静默污染**（源自 `Ashare_LFT` 全栈审计）：
   - `.fea` 列名剥离前导零（`'1'` vs `'000001'`），未做 `zfill(6)` 将静默丢失 **1,494 只深市股票（26.4%）**；
   - 三套复权体系混算（不复权 `VWAP_FD` 直接除以后复权 `ADJ_CLOSE_FD` 退化为最高上万倍复权乘数噪音）；
   - PIT 泄露：北交所收盘后财报标当日、公募季报与半年报/年报全持仓跨批次聚合提前 45–90 天泄密、`dyes_ai` 停更于 `2024-09-15`、以及上游 `VRET_` / `SOD_EVENTS_` / `SOD_HALT_` 等 14 类污染 `.fea` 黑名单。

---

## 3. 历史真实踩坑案例与非对称死亡陷阱

1. **2016-01 熔断磁吸停摆**：5%/7% 过窄熔断触发磁吸效应，2016-01-07 开盘仅 14 分钟全天休市，日内 VWAP 与动态止损彻底失灵。
2. **2024-01..02 微盘股流动性踩踏（`crash2401`）**：雪球敲入 + 国家队托底大盘抽血 + 量化 DMA 强平三重共振，万得微盘股 7 日暴跌逾 40%，市值下沉指增一周回吐 2–3 年超额，跌停封板锁死令优化器无法调仓。
3. **2024-09-24 政策逼空 V 型暴涨（`rev924`）**：沪深 300 在 6 个交易日暴涨逾 30%，10 月 8 日千股一字涨停买不到、次日即大跌；线性择时降仓模型踏空 30% 反弹，空头中性策略保证金爆仓。
4. **A 股上游 ETL 静默数据毒药**：未重构 `ADJ_VWAP`、未顺延北交所 `ACT_PUBTIME >= 09:15`、误用 `mkt_equn_mf` 5 日滚动窗口做一阶差分（混入 5 日前反向回声）等均已在工程实战中证实会制造无法复现的虚假回测收益。

---

## 4. 实盘必接字段清单（Mandatory Data Contract）

| 字段 ID | 数据内容 | 级别 | 本地状态 | 本地数据湖路径 | 核心校验列 | 口径说明与缺口警示 |
| :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| `eq_daily_ohlcv_adj_status` | A 股日频后复权/原始 OHLCV、VWAP、ST、五态涨跌停 | **Mandatory** | **`live`** | `/home/xav/project/fea_mirror/basic/` (+ `fea_self_computed/`) | `ADJ_CLOSE_FD, CLOSE_FD, VWAP_FD, AMOUNT_FD, ISOPEN_FD, ST_FD, LIMIT_STATUS_FD` | 入口强制 `zfill(6)`、重构 `ADJ_VWAP`、封板仅判 `{+2,-2}`、硬拦 14 类污染前缀 |
| `eq_cne6_sw_risk_and_weights` | CNE6 风险风格、申万行业与宽基成分权重 | **Mandatory** | **`live`** | `/home/xav/project/fea_mirror/pulled/risk_exposure/` | `CNE6_EXPOSURE_*, SW21_IND_1ST_FD, CALC_WEIGHT_{HS300,ZZ500,ZZ1000}_FD` | 全部盘后落盘，T 日盘前/盘中强制 `.shift(1)` |
| `eq_csi_tri_benchmarks` | 宽基全收益基准（`H00300/H00016/H00905/H00852`） | **Mandatory** | **`live`** | `/home/xav/project/macro_cross_asset_data/csi_total_return_indices_daily.parquet` | `trading_day, pri_close, tri_close, div_ret_1d, ttm_div_yield_causal` | `2010-01-04..2026-12-25` 4,124 个经核验交易日全量完备，消除 PRI 基准分红虚增偏差 |
| `eq_intraday_l2_and_auc924` | 日内 1m/L2 盘口与真实 `09:24:53` 竞价快照 | **Mandatory** | **`live`** | `/home/xav/project/fea_mirror/l2/` (+ `kb_p1_intraday` & `tick_batch_store`) | `L2EX_SPREAD_MED_BP, OB_THICKNESS, IS_ADVSEL_FD, auc924_dir` | 缺真 `09:24:53` 时禁代理回退，主底线恒为 `Cont_VWAP`；跨市须 `demean_by_exchange_board` |
| `eq_pit_fundamentals_and_flow` | PIT 财报三表、分红公告与四档资金流 | Recommended | **`partial`** | `/home/xav/project/fea_self_computed/mysql_wave1bc/` (+ 内网 MySQL) | `MERGED_FLAG, END_DATE_REP, ACT_PUBTIME, NET_INFLOW_{S,M,L,XL}` | `dyes_ai` 停更于 `2024-09-15`，用 `CNE6_EXPOSURE_ANALSENTI` 替代；禁用 `mkt_equn_mf` 差分 |
| `eq_ah_cross_border_tax_status` | 212 对 AH 配对（20%/28% 税）、港股停牌与历年分红 | Recommended | **`live`** | `/home/xav/project/macro_cross_asset_data/ah_pair_master.parquet` | `hk_code, a_code, hk_dividend_tax_rate, tax_classification_basis, is_southbound_connect_asof_latest` | 配套 `ah_hk_daily_trading_status.parquet`（543,917 行含 `is_hk_suspended` 5,521 停牌行及 `hk_ttm_div_yield`）与 `ah_dividends_history.parquet`；南向标志为最新截面快照 |

---

## 5. Regime 极端分位风控护栏建议

1. **CNE6 风格与微盘硬盒（`EQ_GR_STYLE_AND_MICROCAP_BOX`）**：在优化器层锁死市值/流动性/波动率主动暴露（如 `|Size| <= 0.3–0.5σ`），禁止无约束市值下沉。
2. **拥挤度与 924 踏空双防护（`EQ_GR_CROWDING_AND_TURNOVER_REGIME`）**：行业轮动层对 95% 分位过热行业硬剔除；满仓指增层将相关性扩散指标设为 `MONITOR_ONLY`，严禁粗糙离散降仓踏空政策 V 反。
3. **物理 T+1 与封板拦截（`EQ_GR_LIMIT_AND_T1_EXEC_LOCK`）**：封死 `+2/-2` 硬拒成交；尾部排雷因子（`SHORT_VETO`）经风险侧 `dvar_extra` 作用于绝对持仓 $w$。
4. **前缀截断因果门禁（`EQ_GR_PIT_CAUSALITY_GATE`）**：任何新特征必须通过 `<1e-10` 截断一致性校验与 14 类污染前缀扫描方准入模。

---

## 6. 权威溯源研报与交易所手册索引

### 6.1 Research_KB 库内核心锚定研报
- [`pdf_htsc_low_open_anomaly_2019`] 华泰证券（2019）：《A 股市场低开现象研究》—— 揭示 A 股独有隔夜负收益、日内正收益异象。
- [`pdf_htsc_index_enh_guide_2018`] 华泰证券（2018）：《指数增强方法汇总及实例》—— 论证偏离度约束与三层增强框架。
- [`pdf_htsc_fund_rot09_crowding_ind`] 华泰（2020）& [`pdf_cindasc_crowd_ind_rot_2022`] 信达（2022）—— 单行业与全市场双拥挤度风控框架。
- [`pdf_htsec_hf75_lob_recon`] 海通证券（2021）：《限价订单簿（LOB）的还原和应用》—— 沪深逐笔协议差与限价 TWAP 尾部吃单陷阱。
- [`wx_3255612153_2247535580_1`] 开源证券（2022）：《资金流动力学与散户羊群效应》；[`gh_qp_gfzq_cgo_disposition_2017`] 广发证券（2017）：《资本利得突出量 CGO》；[`pdf_htsc_ai22_pbo_cscv`] 华泰证券（2019）：《基于 CSCV 框架的回测过拟合概率》。

### 6.2 官方交易所规则手册与工程规范
- 沪深北交易所《股票交易规则》《上市公司退市实施办法》与沪深港通红利税公告（财税〔2014〕81号 / 〔2016〕127号）。
- 本地工程口径铁律：`/home/xav/project/Ashare_LFT/docs/UPSTREAM_DATA.md` 与 `ASHARE_RESEARCH_ITERATION_SOP.md`（只读引用）。
