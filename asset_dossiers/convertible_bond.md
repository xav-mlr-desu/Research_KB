---
schema_version: "2.0"
dossier_id: dossier_convertible_bond
asset_id: convertible_bond
title_zh: 中国可转债（条款博弈 / 2022 新规 / 信用破刚兑）标的机理与建模必查手册
title_en: China Onshore Convertible Bonds (Clause Game Theory / Credit & Delisting Risk) Asset Dossier
status: active
version: "1.0.0"
last_verified_date: "2026-12-27"
market_region: cn_onshore
exchanges:
  - SSE
  - SZSE
instruments:
  - SSE_CBOND_11XXXX
  - SZSE_CBOND_12XXXX
target_desks:
  - convertible_bond
  - cn_equity
  - multi_asset
sub_sectors:
  - 偏股型转债（Delta高、转股溢价率低、直面强赎计数风险）
  - 平衡型转债（股债双性、双低/估值定价主战场）
  - 偏债型转债（高转股溢价率、锚定纯债价值与下修/回售博弈、信用与退市雷区）
summary: >-
  中国可转债本质是“公司信用债 + 嵌入强赎/下修/回售三大路径依赖奇异条款的股票看涨期权”，实行 T+0 交易且 2022-08 新规后次日起设 ±20% 涨跌幅。
  定价绝不能套用静态欧式 Black-Scholes 模型：向上被发行人“15/30 >= 130% 强赎条款”封顶（2025-2026 发行人强赎意愿飙升，未及时卖出/转股将被按 ~100 元面值强行赎回致巨亏）；
  向下曾被误信“下有债底保底”，但 2023-2025 搜特/蓝盾/鸿达/广汇/岭南转债破刚兑与正股面值退市彻底击穿纯债底，使无信用排雷的传统“低价/双低策略”沦为接飞刀死亡陷阱。
contract_mechanics:
  settlement_type: 证券与资金 T+0 回转交易（买入当日即可卖出，或转股期内当日买入当日申报转股 -> 次一交易日股票到账可卖）；全价交易（盘面报价已含应计利息，仅在强赎/回售/到期兑付时加计当期利息）
  lot_size_and_tick: 面值 100 元/张，最小交易单位 1 手 = 10 张（面值 1,000 元），最小变动价位 0.001 元（深市/沪市统一）
  trading_hours: 日盘 09:30-11:30、13:00-15:00（开盘集合竞价 09:15-09:25，收盘集合竞价 14:57-15:00）；新规下最后交易日证券简称前加挂 "Z" 风险警示标识
  price_limits: >-
    2022-08-01《可转换公司债券交易实施细则》（2025-03 续修）统一规范：
    上市首日开盘集合竞价有效申报范围为发行价 ±30%（70-130 元），全日涨跌幅限制为 -43.3% 至 +57.3%，盘中设两档临时停牌：
    首次涨跌达 ±20% 临停 30 分钟，首次涨跌达 ±30% 直接临停至当日 14:57（复牌匹配/尾盘交易，若开盘即涨 30% 将直停至 14:57！）；
    上市次日起实行每日 ±20% 涨跌幅限制（此前无涨跌幅，历史数据 2022-08 前后存在显著分布断层！）。
  core_four_clauses: >-
    (1) 有条件强赎条款：转股期内连续 30 个交易日至少 15 日正股收盘 >= 当期转股价 130%（或余额 <3,000 万），发行人有权按面值+应计利息（~100-101元）强制赎回；
    (2) 下修条款：存续期内连续 30 日至少 15 日正股收盘 < 转股价 85%（或 80%/90%），董事会可提议下修转股价，但受底价硬约束（不得低于股东大会前 20 日均价、前 1 日均价、最近一期每股净资产与股票面值 1 元，破净股无法下修至市价！）；
    (3) 有条件回售条款：最后两个计息年度连续 30 日正股收盘 < 转股价 70%，持有人有权按面值+利息回售（逼迫发行人提前下修）；
    (4) 到期赎回条款：常见 6 年期，到期按面值 106%-118%（含最后一年利息）兑付，前提是发行人未违约。
  eligibility_and_delisting: >-
    2022 新规新增个人适当性门槛（2 年股票交易经验 + 10 万元资产）；正股触发交易类（1 元面值退市）/财务类退市时，可转债同步终止上市转入老三板（退市板块），流动性断崖萎缩并面临实质违约重组。
  t_plus_rule: 二级市场 T+0 双向回转（不可卖空）；转股为 T 日申报、T+1 正股到账可卖（套利承受隔夜正股跳空风险）
  fee_notes: 免收印花税；券商佣金极低（通常 0.5-2bp，部分券商低至十万分之几且无 5 元门槛或低门槛）；债息个人所得税 20%（转股/二级卖出不涉及利息税）。
  special_mechanics: >-
    (1) “不行使强赎承诺期”与“不向下修正承诺期”公告动态重塑条款计数窗口（例如公告未来 3/6 个月不行使强赎或不下修）；
    (2) 转股期通常自发行结束满 6 个月后启动（未进转股期的新债无法转股套利，折价亦不可瞬时兑现）；
    (3) 低余额（<3 亿元）转债极易沦为 T+0 游资脱离基本面炒作的“妖债/异动债”。
pricing_anchors:
  - order: first_order
    name: 转股平价（Parity）、转股溢价率与纯债信用价值（Bond Floor）
    formula_or_mechanism: >-
      转股平价 Parity = (100 / ConversionPrice) * StockPrice；
      转股溢价率 ConvPrem = (CB_Price - Parity) / Parity；
      纯债价值 BondFloor = sum_t CF_t / (1 + y_credit(Rating, TTM))^t；
      传统双低值 = CB_Price + 100 * ConvPrem。
      当信用违约概率 p_default > 0 时，真实债底 = (1 - p_default) * BondFloor + p_default * RecoveryValue（低至 20-50 元）。
    primary_drivers:
      - 正股价格走势与隐含/历史波动率（驱动内嵌看涨期权价值）
      - 发行人信用资质、正股退市概率（面值/财务/现金流覆盖比）与同评级信用利差
      - 全市场可转债百元平价溢价率中枢（反映固收+资金配置供需周期）
    blind_spot_if_ignored: >-
      (1) 沿用同评级无违约假设的静态纯债底，在正股逼近 1 元面值退市或财务暴雷时把“垃圾违约债”错当成“超高 YTM 低价黄金坑”；
      (2) 忽视 2022-08-01 涨跌幅新规前后的结构性断层，把 2020-2021 无涨跌幅妖债行情外推至新规时代。
  - order: first_order
    name: 四大路径依赖条款博弈与发行人行为概率（PPDE / 赎回-下修调整定价）
    formula_or_mechanism: >-
      中国可转债的强赎（15/30 >= 130%）与下修（15/30 < 85%）为严格滚动窗口路径依赖条款（PPDE，参见 arxiv_2605_12189）；
      发行人赎回意愿（促转股还债 vs 规避稀释）与下修意愿（避回售压力、是否破净受每股净资产底价锁死）直接决定转债合理溢价率。
    primary_drivers:
      - 强赎/下修实时计数进度（如已满足 10/30 日，距触发仅差 5 日）
      - 发行人历史公告承诺（是否处于“不行使强赎/不下修”窗口）
      - 市净率 PB < 1（破净股受每股净资产底价限制，客观无法充分下修转股价！）
      - 剩余期限与是否进入最后 2 年回售保护期
    blind_spot_if_ignored: >-
      用普通 Black-Scholes 给转债定价会系统性高估临近强赎的高平价转债（忽略顶部截断效应），同时低估临近回售且未破净民营转债的下修期权价值；
      买入已发强赎公告的高溢价转债会在最后交易日前溢价骤归零并承受 15%-40% 断崖暴跌。
  - order: second_order
    name: “双低策略”的双面结构性陷阱（低价=信用雷，低溢价=临强赎）
    formula_or_mechanism: >-
      传统静态双低（Price + 100*ConvPrem 最低 Top N）天然同时吸纳两类极端高危券：
      (A) 价格跌破 90-100 元的信用违约/面值退市边缘券；
      (B) 溢价率压缩至 0% 附近甚至负值的“即将强赎或已公告强赎”券（2025-2026 强赎浪潮下多头频繁接盘溢价归零，见 rpt_9271932）。
    primary_drivers:
      - 强赎公告前 30 日转股溢价率加速压缩规律
      - 发行人退市/现金偿付风险评分与剩余规模
    blind_spot_if_ignored: >-
      照搬 2018-2022 黄金期的裸“双低等权轮动”代码不做退市排雷与强赎计数剔除，在 2024 信用危机与 2025-2026 强赎潮中两头挨打。
  - order: second_order
    name: T+0 低余额游资异动与正股-转债微观领先滞后/负溢价套利限制
    formula_or_mechanism: >-
      低剩余规模（<3 亿元）转债在 T+0 机制下常出现单日换手率 >500% 脱离正股的异动炒作；
      此外负转股溢价率仅在“已进入转股期 + 正股有融券可锁或次日不跌停”时才可套利，若正股封死跌停则转股次日根本卖不出。
    primary_drivers:
      - 转债剩余未转股余额、单日换手率与正股涨跌停状态
      - 未进入转股期的新券不可转股物理隔离
    blind_spot_if_ignored: >-
      把“未进转股期”或“正股一字跌停”导致的表面 -5% 负溢价当成无风险搬砖套利，结果转股次日遭遇正股连续跌停巨亏。
historical_traps:
  - trap_id: CB_TRAP_2023_2024_CREDIT_DELISTING
    event_date: "2023-05（搜特/蓝盾）与 2024-06..08（广汇/岭南/鸿达等低价转债崩盘）"
    title: 搜特/广汇/岭南转债破刚兑退市与 2024 年中低价转债流动性危机
    mechanism: >-
      2023 年搜特转债因正股连续 20 日 <1 元触发面值退市成为历史首单退市转债（跌破 20 元）；
      2024 年中全面退市新规趋严叠加广汇转债（大额高评级转债面值退市后实质回售违约重组）与岭南转债到期违约退市，
      彻底打破中国可转债三十年“零违约、下有债底”信仰，低价/弱资质偏债转债集体暴跌 20%-50%。
    asymmetric_loss_profile: >-
      单只退市违约转债可从 95 元“看似安全债底”暴跌至 20-40 元并转入老三板丧失流动性，一次踩雷即可抹平组合全年全部票息与双低收益。
    prevention_rule: >-
      构建强制退市与信用排雷硬滤网：剔除正股收盘价 < 1.5-2.0 元、ST/*ST、高财务退市概率、低现金短债比与评级连续下调标的；严禁裸做“最低价/最高 YTM”排序。
  - trap_id: CB_TRAP_FORCED_CALL_ZEROING
    event_date: "2020-03（泰晶转债单日 -47%）及 2025-2026 强赎密集浪潮"
    title: 高溢价转债触发强赎公告致溢价瞬时归零与忘转股直接按 100 元赎回
    mechanism: >-
      (1) 高溢价炒作转债（如 2020 泰晶转债市价 365 元、平价 190 元）一旦公告强赎，溢价率在次日开盘瞬间抹零，单日暴跌近 50%（2022 新规后表现为连续一字 -20% 跌停）；
      (2) 若持有人在最后交易日/最后转股日未卖出也未转股，发行人按 ~100.5 元强行赎回市价 150-300 元的转债，直接永久性损失 33%-67% 本金。
    asymmetric_loss_profile: >-
      向上已无期权时间价值，向下一次强赎公告即引发 -20% 连续跌停，漏处理到期赎回更导致不可逆本金腰斩。
    prevention_rule: >-
      实时跟踪强赎计数（如满足 >=10/30 日且高溢价即强制预警减仓）；凡已公告强赎的转债必须自动移出买入池，存量持仓必须在最后交易日前至少 3 个交易日全部清仓或完成转股指令。
  - trap_id: CB_TRAP_PB_BELOW_ONE_RESET_ILLUSION
    event_date: "2023-2026 博弈下修策略常见误区"
    title: 博弈“破净股”下修转股价却忽视每股净资产底价硬约束
    mechanism: >-
      绝大多数国企/传统行业转债募集说明书规定“修正后的转股价格不得低于最近一期经审计的每股净资产（BVPS）”。
      当正股深度破净（如 PB = 0.5）时，即便满足 15/30 下修条件，发行人最多也只能下修到 BVPS，远高于正股市价，所谓“下修到位变偏股”在法律条款上根本不可能发生。
    asymmetric_loss_profile: >-
      押注破净深跌转债“必定下修救场”，最终等来“不下修”或“象征性微调至净资产”，转债长期滞涨且直面信用风险。
    prevention_rule: >-
      下修博弈因子必须检查募集说明书底价条款并过滤 PB < 1.05（存在净资产硬底约束）及处于“不向下修正承诺期”的转债。
  - trap_id: CB_TRAP_PRE2022_NO_LIMIT_BACKTEST_BIAS
    event_date: "2022-08-01 交易实施细则切换分界点"
    title: 混用 2022-08 新规前后无涨跌幅妖债历史与未扣退市幸存者偏差
    mechanism: >-
      2022-08-01 前可转债无日涨跌幅限制，低余额小盘债高频出现单日 +50%~+100% 极端收益；新规后封顶 ±20% 且新增 10 万+2 年适当性门槛，游资生态与日内动量/异动分布发生永久性结构偏移。
    asymmetric_loss_profile: >-
      在 2018-2022 数据上过拟合高换手/小余额追涨因子，在 2022-08 后 OOS 彻底失效。
    prevention_rule: >-
      转债策略回测必须把 2022-08-01 作为核心制度分界点做分期稳健性检验，且面板必须包含全部已强赎、到期及退市历史转债（零幸存者偏差）。
mandatory_data_contract:
  - field_id: cb_daily_quotes_and_underlying
    name: 全市场可转债（含已强赎/退市全历史）日频全价 OHLCV、成交额、转股余额及对应正股行情
    importance: mandatory
    local_status: missing_critical
    local_lake_path: MISSING_LOCALLY（本地 Ashare_LFT 与隔离数据湖均尚未物化全量可转债行情与历史退市表；仅在 Research_KB 存有研报框架）
    exact_columns:
      - cb_code
      - trading_day
      - open
      - high
      - low
      - close
      - amount_cny
      - remaining_size_cny
      - stock_code
      - stock_close
      - stock_limit_status
      - stock_is_st
    update_freq: daily
    caveat: 设计任何可转债实盘或正式回测策略前的第一优先级数据采买阻塞项（严禁仅用现存未退市快照导致幸存者偏差）。
  - field_id: cb_clauses_and_event_counters
    name: 可转债募集条款主表与每日 PIT 强赎/下修/回售计数进度及公告承诺状态
    importance: mandatory
    local_status: missing_critical
    local_lake_path: MISSING_LOCALLY（需 Wind / 聚源 / 同花顺 / 交易所公告解析表）
    exact_columns:
      - cb_code
      - conversion_price
      - conv_start_date
      - maturity_date
      - redeem_price_maturity
      - call_trigger_count_30d
      - call_announced_flag
      - last_trading_day_call
      - call_waiver_end_date
      - reset_trigger_count_30d
      - reset_floor_bvps_flag
      - reset_waiver_end_date
      - put_window_active_flag
    update_freq: daily
    caveat: 无实时强赎计数、最后交易日与不强赎/不下修承诺期字段，任何可转债策略均存在毁灭性条款踩雷风险，强阻塞！
  - field_id: cb_credit_and_delisting_risk
    name: 发行人主体/债项信用评级、正股 PB（破净校验）、面值/财务退市风险指标与无违约利率曲线
    importance: mandatory
    local_status: partial
    local_lake_path: /home/xav/project/cffex_daily_data/cgb_yield_curve_daily.parquet
    exact_columns:
      - trading_day
      - CGB_1Y
      - CGB_3Y
      - CGB_5Y
      - CGB_10Y
    update_freq: daily
    caveat: 无风险国债即期曲线（cgb_yield_curve_daily.parquet，4,244 行）与 A 股正股财务/股价（fea_mirror）本地已就绪；但目标所需的发行人主体/债项信用评级（issuer_credit_rating / bond_credit_rating）、评级变动与 AA-/A+/A 中债信用债收益率曲线（credit_curve_ytm）及退市评分（delisting_risk_score）本地缺失，须随转债数据补齐。
  - field_id: cb_intraday_1m_and_l2
    name: 可转债日内分钟线与正股同步盘口（T+0 异动监控与折价转股套利）
    importance: recommended
    local_status: missing_optional
    local_lake_path: MISSING_LOCALLY
    exact_columns:
      - timestamp
      - cb_code
      - cb_price
      - stock_price
      - intraday_turnover_pct
    update_freq: intraday
    caveat: 周频/日频多因子与估值择券不阻塞；日内 T+0 异动与转股套利必需。
regime_guardrails:
  - guardrail_id: CB_GR_FORCED_CALL_HARD_EXIT
    indicator: call_announced_flag（已公告强赎）与 call_trigger_count_30d（强赎进度）+ 转股溢价率
    normal_regime: 未公告强赎且 30 日强赎计数 < 10 日，或处于明确“不行使强赎承诺期”内
    extreme_threshold: call_announced_flag == True，或（call_trigger_count_30d >= 10 且无不强赎承诺 且 ConvPrem > +10%）
    action_rule: 已公告强赎标的硬禁买，存量必须在 last_trading_day_call 前 >= 3 个交易日强制卖出或转股；高溢价逼近强赎计数 >=10 日即减仓 50%-100%。
    rationale: 杜绝溢价单日归零暴跌与忘转股被按 100 元面值强行赎回的致命操作事故。
  - guardrail_id: CB_GR_CREDIT_AND_DELISTING_VETO
    indicator: 正股股价（面值退市距离）、ST/*ST 状态、信用评级与财务退市评分
    normal_regime: 正股非 ST、股价 >= 2.0 元、主体评级 >= A+、现金短债比健康
    extreme_threshold: 正股 ST/*ST、正股收盘 < 1.5 元、主体评级 <= A 或被列入信用观察/负面、或纯债价格跌破 85 元且伴随信用舆情
    action_rule: 一票否决强制剔除可投资池（严禁因“价格低/YTM 高”被双低策略买入），存量持仓触发即无条件止损清仓。
    rationale: 2023-2024 搜特/广汇/岭南退市违约已彻底证伪低价转债“刚兑债底”假设。
  - guardrail_id: CB_GR_MARKET_VALUATION_CROWDING
    indicator: 全市场百元平价转股溢价率中位数（或等权价格中位数）历史分位
    normal_regime: 百元平价溢价率处于 15%-28% 合理区间
    extreme_threshold: 百元平价溢价率 > 35%（全市场转债极度高估拥挤）或信用利差单月急扩 > 150bp
    action_rule: 压缩高溢价平衡/偏债仓位，提升正股动量/纯债性价比权重，防止固收+资金撤离引发全市场杀溢价（估值压缩回撤）。
    rationale: 可转债存在独立的“全市场杀估值”周期（正股不跌但溢价率系统性压缩 10-15 个百分点）。
  - guardrail_id: CB_GR_MINI_BOND_SPECULATION_CAP
    indicator: remaining_size_cny（剩余规模）与当日换手率
    normal_regime: 剩余规模 >= 3 亿元、日换手率 < 100%
    extreme_threshold: 剩余规模 < 2 亿元且日换手率 > 200% 或单日振幅 > 15%（妖债异动）
    action_rule: 量化组合剔除极小余额异动妖债（避免流动性操纵与监管异动停牌），严格按广发异动分类规则隔离非条款驱动的高换手暴涨券。
    rationale: 参见 rpt_8203916：T+0 极小余额异动债往往呈现极端急涨急跌与极差容量。
design_checklist:
  - check_id: CB_CHK_01_NO_SURVIVORSHIP_AND_POST2022_SPLIT
    severity: blocker
    category: 数据完整性与制度断层
    question: 回测面板是否包含全部已强赎、到期及退市历史转债（零幸存者偏差），并按 2022-08-01 ±20% 新规分界点做分期检验？
    required_evidence: 面板统计中列明已强赎/退市券数量，并分别披露 2022-08 前与 2022-08 后 OOS 绩效。
    failure_consequence: 缺失退市与强赎样本会掩盖最致命的尾部亏损，混用无涨跌幅妖债期导致实盘失效。
    linked_data_fields:
      - cb_daily_quotes_and_underlying
  - check_id: CB_CHK_02_FOUR_CLAUSES_AND_CALL_GUARD
    severity: blocker
    category: 条款博弈与强赎硬闸
    question: 定价与选券逻辑是否显式纳入 PIT 强赎/下修/回售计数、不强赎/不下修承诺期与“已公告强赎提前 3 日强制清仓/转股”硬闸？
    required_evidence: 提供条款计数状态机说明与强赎前 30 日溢价压缩压力测试，禁止静态 BS 定价忽略条款。
    failure_consequence: 高溢价强赎单日 -20% 连续跌停或忘转股遭 100 元面值强赎永久巨亏。
    linked_data_fields:
      - cb_clauses_and_event_counters
  - check_id: CB_CHK_03_CREDIT_AND_DELISTING_FILTER
    severity: blocker
    category: 信用与退市排雷
    question: 选券池（尤其双低/偏债策略）是否内置硬性正股退市与主体信用排雷滤网，并在定价中折减信用违约概率下的真实债底？
    required_evidence: 明确列出正股股价下限、ST/财务退市指标与评级黑名单，并复盘 2023-2024 搜特/广汇/岭南危机期组合表现。
    failure_consequence: 传统双低/低价策略精准踩中退市违约雷，单券亏损 60%-80% 击穿组合。
    linked_data_fields:
      - cb_daily_quotes_and_underlying
      - cb_credit_and_delisting_risk
  - check_id: CB_CHK_04_RESET_BVPS_FLOOR_CHECK
    severity: critical
    category: 下修条款约束
    question: 下修博弈因子是否校验了募集说明书中的“每股净资产底价约束”（剔除深度破净股 PB < 1）及不下修承诺期？
    required_evidence: 展示破净股过滤逻辑与下修条款实盘触发命中率统计。
    failure_consequence: 错把法律上无法下修至市价的破净国企债当成下修博弈标的，资金长期沉淀且承担信用风险。
    linked_data_fields:
      - cb_clauses_and_event_counters
      - cb_credit_and_delisting_risk
  - check_id: CB_CHK_05_CONVERSION_WINDOW_AND_T0_RULES
    severity: critical
    category: 交易物理与套利限制
    question: 回测是否校验转股期生效日（发行满 6 个月）、转股 T+1 到账隔夜风险、正股跌停锁死与 2022 新规 ±20% 涨跌幅封板拦截？
    required_evidence: 确认负溢价转股套利仅对已进转股期且正股未封跌停标的生效，计入次日正股开盘/TWAP 滑点。
    failure_consequence: 将未进转股期新债或正股跌停导致的假负溢价误判为无风险套利。
    linked_data_fields:
      - cb_daily_quotes_and_underlying
      - cb_clauses_and_event_counters
  - check_id: CB_CHK_06_MINI_BOND_LIQUIDITY_FILTER
    severity: warning
    category: 容量与异动妖债过滤
    question: 是否对剩余规模 <2-3 亿元、日成交额过低或无条款支撑的高换手异动转债设立容量上限与剔除规则？
    required_evidence: 给出单券持仓占剩余余额与日成交额上限约束。
    failure_consequence: 小余额妖债实盘冲击成本极高且频繁触发交易所异动监控。
    linked_data_fields:
      - cb_daily_quotes_and_underlying
authoritative_reports:
  - doc_id: arxiv_2605_12189
    role: 路径依赖强赎与下修条款 PPDE / 深度动态规划定价基石
    takeaway: 首次将中国可转债“30 日内 15 日”滚动窗口强赎与下修统一建模为路径依赖偏微分方程（PPDE）并证明“强赎优先”传输算子单调性。
  - doc_id: arxiv_2610_33453
    role: 中国可转债跨债面板机器学习防泄露现实检验
    takeaway: 同济大学在 2022-2025 严格无泄露切分下对转债次日价格深度预测进行 Reality Check，警示边界泄露与朴素预测在扣费后的真实边界。
  - doc_id: rpt_6715197
    role: 融合三大条款与退市/信用风险的可转债综合定价框架
    takeaway: 广发证券将赎回/下修/回售三大条款解析定价与正股退市及信用违约风险债底折减深度整合，显著优于传统 BS 模型。
  - doc_id: rpt_9271932
    role: 2025-2026 可转债强赎浪潮事件分析与风控专论
    takeaway: 兴业证券量化 2025 年以来发行人强赎意愿系统性抬头背景下，公告前 30 日转股溢价率压缩规律及强赎风险隔离方案。
  - doc_id: rpt_5684990
    role: 可转债正股财务类与交易类退市风险量化专论
    takeaway: 国盛证券从财务退市与面值退市双维度构建转债退市风险量化模型，成为后刚兑时代排雷核心工具。
  - doc_id: rpt_5513347
    role: 赎回概率调整定价模型（发行人行为异质性）
    takeaway: 国盛证券改进传统 CCB 模型，纳入发行人差异化赎回意愿概率对转债估值的直接定价影响。
  - doc_id: rpt_5098948
    role: 2022 转债新规下的定价模型更新与策略改进
    takeaway: 银河证券针对 2022-08 涨跌幅与新规落地更新蒙特卡洛定价与绝对收益风控框架。
  - doc_id: rpt_5665608
    role: 动态调整双低策略与条款估值因子实证
    takeaway: 长江证券验证结合二叉树定价溢价率动态优化传统双低策略，显著压降回撤。
  - doc_id: rpt_8203916
    role: 组合中异动可转债识别与分类应对框架
    takeaway: 广发证券按涨跌幅、换手与条款计数期对异动转债系统分类，给出差异化止盈/隔离纪律。
exchange_rulebooks:
  - exchange: SSE / SZSE
    title: 上海/深圳证券交易所可转换公司债券交易实施细则（2022-08 施行 / 2025-03 修订）
    url_or_ref: https://www.sse.com.cn/lawandrules/ · https://www.szse.cn/lawrules/
    key_clauses: 上市首日开盘 ±30%、全日 -43.3%/+57.3%，盘中 ±20% 临停 30 分钟、±30% 直停至 14:57；次日起 ±20% 涨跌幅；T+0 回转；10万+2年个人适当性门槛；最后交易日 "Z" 标识；正股退市同步摘牌。
dossier_rel_path: asset_dossiers/convertible_bond.md
---

# 中国可转债（条款博弈 / 2022 新规 / 信用破刚兑）标的机理与建模必查手册

> **核心警示**：2023 年之前“可转债下有债底保底、闭眼买双低稳赚”的时代已彻底终结。今日中国可转债是**上方有“强赎 100 元截断刀”、下方有“正股面值退市击穿债底”、中间嵌入“30 日 15 日路径依赖条款博弈”的高复杂度奇异衍生品**。当前本地数据湖尚未物化全量可转债行情与条款计数表（`missing_critical`），**正式策略研发前必须先补采数据，严禁凭空假设**。

---

## 1. 合约物理与交易所制度规则

### 1.1 2022 新规核心交易物理（2022-08-01 施行，2025-03 续修）
- **涨跌幅与临停**：上市首日开盘集合竞价有效范围 `±30%`（70–130 元），全日 **`-43.3%` 至 `+57.3%`**；盘中首次涨跌达 **`±20%` 临停 30 分钟**，首次涨跌达 **`±30%` 直接临停至当日 `14:57`**（若开盘即触 +30% 将全天停牌至 `14:57`！）；**上市次日起实行 `±20%` 日涨跌幅限制**（2022-08 前无涨跌幅，回测存在显著制度断层）。
- **T+0 与报价**：二级市场实行 **T+0 回转交易**（不可卖空），全价报价（含应计利息），面值 100 元/张，最小交易单位 1 手 = 10 张（1,000 元面值），最小变动 `0.001` 元，**免印花税**。
- **转股与最后交易日警示**：发行结束满 6 个月方进入转股期；T 日申报转股，**T+1 正股到账方可卖出**；最后交易日证券简称前强制加挂 **`Z`** 风险警示标识；个人适当性门槛为 **2 年交易经验 + 10 万元资产**。

### 1.2 四大核心条款博弈矩阵

| 条款 | 典型触发条件 | 经济实质与博弈方向 | 关键隐藏硬约束 |
| :--- | :--- | :--- | :--- |
| **有条件强赎** | 转股期内连续 30 日 `>=15` 日正股收盘 `>=130%` 转股价 | **顶部截断**：逼迫持有人转股或卖出，消除转股溢价 | 公告强赎后高溢价瞬时归零；忘转股按 `~100.5` 元强制赎回致不可逆巨亏 |
| **向下修正** | 连续 30 日 `>=15` 日正股收盘 `<85%`（或 `80%/90%`）转股价 | **发行人看涨期权重置**：调低转股价抬升平价、激活股性 | **底价硬锁**：不得低于股东大会前 20 日/前 1 日均价、**最近一期每股净资产（BVPS）**与面值 1 元——**破净股客观无法下修至市价** |
| **有条件回售** | 最后 2 个计息年度连续 30 日正股收盘 `<70%` 转股价 | **持有人看跌保护**：按面值+利息回售，倒逼发行人提前下修 | 若发行人现金枯竭则演变为实质回售违约（如 2024 广汇转债） |
| **到期赎回** | 通常 6 年期满按 `106%–118%` 面值兑付 | 构成纯债价值终值 | **前提是未违约未退市**；正股面值/财务退市则转债同步摘牌入老三板 |

---

## 2. 一阶与二阶定价锚及核心驱动因素

1. **一阶锚 — 转股平价、违约调整纯债底与全市场溢价中枢**：
   $$\text{Parity} = \frac{100}{K_{\text{conv}}} \cdot S_t, \qquad \text{ConvPrem} = \frac{P_{\text{CB}} - \text{Parity}}{\text{Parity}}, \qquad \text{TrueFloor} = (1 - p_{\text{def}})\,\text{BondFloor} + p_{\text{def}}\,\text{Recovery}$$
   - 忽视违约概率 $p_{\text{def}}$ 会把退市边缘垃圾债当成“超高 YTM 黄金坑”。
2. **一阶锚 — 路径依赖条款 PPDE 与发行人意愿概率**：
   - `arxiv_2605_12189` 将中国“30 日内 15 日”滚动计数强赎与下修统一为路径依赖偏微分方程（PPDE）；`rpt_5513347` 与 `rpt_9271932` 证实发行人的真实赎回/下修意愿及公告承诺期（如“未来 6 个月不行使强赎/不下修”）直接决定定价折溢价。
3. **二阶锚 — 传统“双低策略”的双面死亡陷阱**：
   - 机械买 `价格 + 100×溢价率` 最低的券，会同时踩中两颗地雷：**极低价端 = 信用退市雷，极低溢价端 = 即将强赎雷**。

---

## 3. 历史真实踩坑案例与非对称死亡陷阱

1. **2023–2024 搜特/蓝盾/广汇/岭南转债破刚兑与退市危机**：2023 年搜特转债因正股面值退市成为历史首单强制退市转债（跌破 20 元）；2024 年大额高评级广汇转债随正股退市转入老三板（汇车退债）并爆发实质违约债务重组，岭南转债到期违约退市，低价转债集体暴跌 20%–50%，彻底打破三十年刚兑信仰。
2. **高溢价强赎单日溢价归零（泰晶转债 & 2025–2026 强赎浪潮）**：2020 年泰晶转债公告强赎次日暴跌 -47%；2025–2026 年发行人强赎意愿飙升（`rpt_9271932`），未设强赎计数过滤的压缩/低估组合频繁承接连续 -20% 跌停或忘转股遭 100 元面值强赎本金腰斩。
3. **破净国企债“下修幻觉”**：押注 PB = 0.5 的深跌转债必定下修，却忽视募集说明书中“不低于每股净资产”的法定底价红线，最终下修空间被锁死。
4. **2022-08 新规前无涨跌幅历史过拟合**：直接把 2020–2021 无涨跌幅妖债高换手暴涨特征外推至 ±20% 新规时代，样本外彻底失效。

---

## 4. 实盘必接字段清单（Mandatory Data Contract）

| 字段 ID | 数据内容 | 级别 | 本地状态 | 本地数据湖路径 | 核心校验列 | 口径说明与缺口警示 |
| :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| `cb_daily_quotes_and_underlying` | 全市场可转债（含已强赎/退市全历史）日频全价 OHLCV、余额与正股行情 | **Mandatory** | **`missing_critical`** | `MISSING_LOCALLY`（待采买） | `cb_code, trading_day, close, amount_cny, remaining_size_cny, stock_code, stock_close, stock_limit_status, stock_is_st` | **强阻塞项**：缺历史退市/强赎券将产生致命幸存者偏差 |
| `cb_clauses_and_event_counters` | 募集条款主表 + 每日 PIT 强赎/下修/回售计数、承诺期与最后交易日 | **Mandatory** | **`missing_critical`** | `MISSING_LOCALLY`（待采买） | `conversion_price, conv_start_date, call_trigger_count_30d, call_announced_flag, last_trading_day_call, call_waiver_end_date, reset_floor_bvps_flag` | **强阻塞项**：缺条款计数与公告状态严禁上线任何可转债策略 |
| `cb_credit_and_delisting_risk` | 发行人主体/债项评级、正股 PB、退市评分与各评级中债信用曲线 | **Mandatory** | **`partial`** | `/home/xav/project/cffex_daily_data/cgb_yield_curve_daily.parquet`（**缺信用评级与信用曲线**） | `trading_day, CGB_1Y, CGB_3Y, CGB_5Y, CGB_10Y`（缺 `issuer_credit_rating, credit_curve_ytm, delisting_risk_score`） | 国债无风险曲线与正股财务本地已有；主体评级与 AA-/A+ 信用曲线缺失 |
| `cb_intraday_1m_and_l2` | 转债分钟线与正股同步盘口 | Recommended | **`missing_optional`** | `MISSING_LOCALLY` | `timestamp, cb_code, cb_price, stock_price, intraday_turnover_pct` | 低频多因子不阻塞；T+0 异动与转股套利必需 |

---

## 5. Regime 极端分位风控护栏建议

1. **强赎公告一票清仓红线（`CB_GR_FORCED_CALL_HARD_EXIT`）**：已公告强赎硬禁买，存量必须在最后交易日前 `>=3` 个交易日全部卖出或转股；高溢价（`>+10%`）且强赎计数 `>=10/30` 日无承诺豁免即减仓 50%–100%。
2. **信用与正股退市一票否决（`CB_GR_CREDIT_AND_DELISTING_VETO`）**：正股 `ST/*ST`、股价 `<1.5 元`、主体评级 `<=A` 或高财务退市分一票剔除，严禁被双低策略误买。
3. **全市场杀溢价拥挤护栏（`CB_GR_MARKET_VALUATION_CROWDING`）**：百元平价溢价率中位数 `>35%` 或信用利差急扩 `>150bp` 时压缩高溢价敞口。
4. **迷你妖债异动隔离（`CB_GR_MINI_BOND_SPECULATION_CAP`）**：剔除剩余规模 `<2 亿元` 且日换手 `>200%` 的非条款驱动游资妖债。

---

## 6. 权威溯源研报与交易所手册索引

### 6.1 Research_KB 库内核心锚定研报
- [`arxiv_2605_12189`] SLUAF/BNBU（2026）：*A deep learning approach for pricing convertible bonds with path-dependent reset and call provisions* —— 路径依赖强赎/下修 PPDE 定价基石。
- [`arxiv_2610_33453`] 同济大学（2026）：*Cross-Bond Panel Learning for Next-Day Price Forecasting of Chinese Convertible Bonds: A Reality Check*。
- [`rpt_6715197`] 广发证券（2025）：《可转债定价研究：考虑赎回、下修及回售条款与退市、信用风险》。
- [`rpt_9271932`] 兴业证券（2026）：《可转债强赎：事件分析、因子构建与风险管理》。
- [`rpt_5684990`] 国盛证券（2024）：《可转债退市风险的量化与应用》；[`rpt_5513347`] 国盛证券（2024）：《可转债的赎回概率调整定价模型》。
- [`rpt_5098948`] 银河证券（2023）：《转债新规下的定价模型更新和绝对收益策略改进》；[`rpt_5665608`] 长江证券：《基于动态调整的双低策略》；[`rpt_8203916`] 广发证券（2025）：《如何应对组合中的异动可转债》。

### 6.2 官方交易所规则手册
- 《上海/深圳证券交易所可转换公司债券交易实施细则》（2022-08 施行，2025-03 修订）与证监会《可转换公司债券管理办法》。
