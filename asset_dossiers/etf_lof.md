---
schema_version: "2.0"
dossier_id: dossier_etf_lof
asset_id: etf_lof
title_zh: 中国场内 ETF 与 LOF（含跨境 QDII / 债券 / 商品 ETF）标的机理与建模必查手册
title_en: China Onshore Exchange-Traded Funds & LOFs (Equity / Bond / Commodity / QDII) Asset Dossier
status: active
version: "1.0.0"
last_verified_date: "2026-12-27"
market_region: cross_border
exchanges:
  - SSE
  - SZSE
instruments:
  - EQUITY_ETF_T1
  - BOND_ETF_T0
  - GOLD_COMM_ETF_T0
  - QDII_ETF_T0
  - CURRENCY_ETF_T0
  - LOF_ONSHORE_AND_QDII
target_desks:
  - etf_lof
  - cn_equity
  - multi_asset
sub_sectors:
  - 宽基与行业股票ETF（T+1，实物篮子申赎）
  - 债券ETF（T+0，无强制实时IOPV，多采用抽样复制与回购质押）
  - 黄金与商品期货ETF（T+0，受期货展期与仓位/现金比例影响）
  - 跨境QDII ETF（T+0，受外汇额度/时差/汇率三重约束，高溢价杀伤区）
  - 上市开放式基金LOF（场内T+1/现金申赎未知价/跨系统转托管时滞/退市新规）
summary: >-
  沪深场内 ETF 与 LOF 表面上与股票同屏撮合（且免征卖出印花税），但底层存在一二级市场套利机制、T+0 与 T+1 品种分流、
  PCF 现金替代条款、IOPV 延迟（及多数债券 ETF 不强制披露 IOPV）、QDII 外汇额度停申与跨时区汇率错位，以及 LOF 场内外转托管 T+2/T+3 延迟与 2026 退市新规等截然不同的交易物理。
  严禁把二级市场收盘价直接等同于基金净值（NAV），严禁在高溢价 QDII-ETF 上做无溢价护栏的动量追高，亦严禁在低流动性迷你 ETF/LOF 上假设无冲击成交。
contract_mechanics:
  settlement_type: >-
    二级市场竞价买卖：债券 ETF、黄金/商品 ETF、跨境 QDII ETF、货币 ETF 实行 T+0 日内回转交易；
    A 股股票型 ETF（宽基/行业/主题/主动）与境内 LOF 实行 T+1 交易（但具备一级市场篮子申赎权限的机构可通过“买篮子申购 ETF -> 当日卖出 ETF”实现变相 T+0）。
  lot_size_and_tick: 最小变动价位 0.001 元（区别于股票 0.01 元！）；二级市场买卖最小单位 100 份；一级市场 ETF 申赎门槛为最小申购赎回单位（典型 50 万-300 万份）。
  trading_hours: 日盘 09:30-11:30、13:00-15:00（开盘集合竞价 09:15-09:25，收盘集合竞价 14:57-15:00）；跨境 ETF 在 A 股交易时段对应美股/欧股休市期，仅依赖期货与汇率隐含定价。
  price_limits: >-
    普通宽基/行业/债券/商品/跨境 ETF 涨跌停 ±10%；跟踪创业板/科创板指数的 ETF 涨跌停 ±20%（含双创成分占比超标品种）；
    LOF 常规 ±10%（跨境高溢价炒作期交易所频繁盘中临时停牌 1 小时至全天）。
  pcf_and_creation_redemption: >-
    ETF 每日开市前披露 PCF（申购赎回清单），含组合证券清单、现金差额、预估现金及现金替代标志（禁止/可以/必须现金替代，溢价比例用于覆盖涨跌停/停牌/跨市成分股冲击）；
    LOF 采用场内/场外现金未知价申赎（按当日收市后净值确认），跨系统转托管存在 T+2/T+3 价格裸露风险，无法实时平抑折溢价。
  delisting_and_liquidation: >-
    常规发起式/普通公募基金设 5,000 万元规模 / 200 户持有人连续 20-60 个工作日清盘触发线；
    2026-08 沪深交易所就 LOF 退市新规征求意见：商品期货 LOF、QDII LOF 及连续 60 个交易日场内资产净值低于 1,000 万元的小规模 LOF 纳入常态化终止上市范围（退市不等于清盘，但场内高溢价瞬间归零）。
  t_plus_rule: 债券/跨境/黄金/商品/货币 ETF = T+0；A 股股票 ETF / 境内 LOF = T+1
  fee_notes: 二级市场买卖免收印花税与过户费，仅付券商佣金（机构低至 0.3-1bp）；持有期间按日从基金净值中隐性计提管理费（0.15%-0.60%/年）与托管费（0.05%-0.15%/年）。
  special_mechanics: >-
    (1) IOPV 每 15 秒更新一次，存在明显报价滞后且遇停牌/涨跌停成分股时失真；
    (2) 多数债券 ETF 监管不强制披露实时 IOPV（仅存在相对中债估值/收盘净值的升贴水率，见 rpt_8202056）；
    (3) 跨境 QDII-ETF 净值存在 T+1/T+2 披露滞后，盘中公允价值必须结合“前日官方 NAV × 标的海外期货/现货涨跌 × 汇率（USDCNY/HKDCNY）变动”实时估算（est_iopv_causal）。
pricing_anchors:
  - order: first_order
    name: 实时因果公允净值（Causal Fair NAV / est_iopv）与一二级市场折溢价率
    formula_or_mechanism: >-
      Premium_t = (Price_ETF,t - FairNAV_t) / FairNAV_t；
      对跨境 QDII ETF（如 513100 纳指 / 513500 标普500 / 510900 H股）：
      est_iopv_causal(t) = UnitNAV_{t-k} * (Bench_{t_avail} / Bench_{t-k}) * (FX_t / FX_{t-k})。
      正常开放申赎时，做市商与套利盘将折溢价锚定在 ±0.2%-0.5%（覆盖申赎冲击成本）以内。
    primary_drivers:
      - 标的指数真实收益（含汇率敞口与隔夜美股/港股期货联动）
      - 基金公司申赎状态（开放 / 单日限购 / 暂停申购）与 QDII 外汇额度余量
      - 做市商报价义务与一二级市场套利通道畅通度
    blind_spot_if_ignored: >-
      (1) 用“当日收盘价 / 当日事后发布的 unit_nav”算折溢价会在美股 QDII ETF 上构成严重未来函数（当日美股尚未开盘！）；
      (2) 忽略折溢价直接按 ETF 二级市场 K 线做动量/轮动，会在 QDII 额度锁死高溢价（+15%~+50%）顶部接盘，一旦放开申购或资金撤退即承受纯溢价崩塌腰斩。
  - order: first_order
    name: 底层资产结构性损耗与跟踪误差（Tracking Difference）
    formula_or_mechanism: >-
      ETF_Ret = Index_TRI_Ret - MgmtFee - RollDrag(Commodity) - CashDrag - CashSubSlippage；
      商品期货 ETF（如 159985 豆粕 / 159980 有色）底层滚动持有期货主力合约并承受 Contango 展期损耗；
      债券 ETF 采用抽样复制并具组合久期/信用利差暴露（且与质押式回购套息需求强相关）。
    primary_drivers:
      - 管理费+托管费率、成分股停牌/现金替代导致的跟踪偏离
      - 商品 ETF 的期货展期结构（Contango vs Backwardation）
      - 股票 ETF 基金份额大幅申赎带来的反向情绪/资金流反转效应（rpt_5906922）
    blind_spot_if_ignored: >-
      把商品期货 ETF 当现货长期持有忽略 Contango 展期失血，或把债券 ETF 当无风险货币基金忽略其 5Y/10Y/30Y 利率久期（如 511090 30年国债 ETF 久期高达 ~18 年）。
  - order: second_order
    name: QDII 额度上限导致的“单边套利断裂”与游资情绪溢价泡沫
    formula_or_mechanism: >-
      当基金公司外汇额度耗尽并暂停一级市场申购（或单日限购极低额度）时，做空溢价的“申购->卖出”平抑机制彻底断裂，
      二级市场沦为封闭式筹码博弈；而此时一旦基金公告新增额度或盘中临时停牌警示，溢价在数日内暴力坍塌。
    primary_drivers:
      - 外管局 QDII 额度审批与基金公司每日申购限额公告
      - 场内 T+0 游资筹码换手率与停牌提示频率
    blind_spot_if_ignored: >-
      全天候或跨资产动量策略若不把 premium_vs_est_iopv_causal 作为买入硬熔断，会在 513100/513500/日经/标普消费 ETF 情绪过热期高价买入 20% 空气溢价。
  - order: second_order
    name: 成分股涨跌停/停牌引发的 ETF 伪折溢价与流动性替代套利（Event Arbitrage）
    formula_or_mechanism: >-
      当重仓成分股一字跌停或长期停牌时，IOPV 仍按停牌前/跌停价僵化估值，而二级市场 ETF 价格已提前计入真实预期跌幅，表现为“表面大幅折价”；
      同理若大权重股连续涨停买不到，资金涌入 ETF 推升“表面溢价”。
    primary_drivers:
      - PCF 清单中停牌/涨跌停股票的现金替代标志（必须现金替代 vs 可以现金替代）与补退款结算规则
    blind_spot_if_ignored: >-
      把停牌暴雷股导致的 ETF 折价当成无风险折价套利机会买入，等成分股复牌连续补跌后才发现折价本就是理性折价。
historical_traps:
  - trap_id: ETF_TRAP_2024_QDII_PREMIUM_CRASH
    event_date: "2024-01（日经ETF）与 2024-12..2025-01（标普消费ETF 159529 / 沙特ETF）"
    title: QDII 额度枯竭引发 20%-52% 离谱高溢价与复牌连续跌停双杀
    mechanism: >-
      因外管局 QDII 额度紧张暂停申购叠加 T+0 游资爆炒，日经 ETF（513520）2024 年 1 月溢价飙破 23%，
      标普消费 ETF（159529）2025 年 1 月溢价更一度飙升至 >50%！交易所连续实施盘中临停及全天停牌核查，随后资金撤退引发多个跌停板，
      期间标的海外指数并未下跌，高位追入者纯粹因溢价回归亏损 20%-35%。
    asymmetric_loss_profile: >-
      向上受基金公司临时增额/交易所停牌压制，向下溢价可在一周内瞬间归零，呈极端左尾不对称风险。
    prevention_rule: >-
      对一切跨境 QDII ETF 与 LOF 设立硬溢价拦截线：当 premium_vs_est_iopv_causal > +3.0%（保守 +2.0%）时硬禁止买入/调入，
      存量持仓若溢价飙破 +5% 强制止盈切换至同标的低溢价替代品或场外/期货代理。
  - trap_id: ETF_TRAP_2020_CRUDE_LOF_AND_QDII_SUSPEND
    event_date: "2020-03 至 2020-05（华宝油气 / 南方原油 / 嘉实原油 LOF）"
    title: 2020 年原油暴跌期 QDII-LOF 暂停申购与 50%+ 高溢价套杀抄底盘
    mechanism: >-
      2020 年原油崩盘期间国内抄底资金狂涌入场内原油 LOF，基金外汇额度瞬间用罄暂停申购，场内溢价一度突破 50%-100%；
      与此同时原油底层合约面临剧烈 Contango 展期失血，最终抄底资金承受“油价反弹但高溢价崩塌 + 展期损耗”双重亏损。
    asymmetric_loss_profile: >-
      即便看对底层资产方向（油价大涨），仍可能因买在高溢价与巨额 Contango 损耗上实亏 30%+。
    prevention_rule: >-
      严禁通过高溢价 LOF 抄底海外大宗商品；2026 LOF 退市新规背景下，对高溢价商品/QDII LOF 更需防终止上市触发溢价一夜归零。
  - trap_id: ETF_TRAP_BOND_ETF_NO_IOPV_AND_DURATION
    event_date: "2024-09 至 2025-03（30年国债 ETF 511090 剧烈波动期）"
    title: 债券 ETF 无强制实时 IOPV 盲区与超长久期剧烈贴水冲击
    mechanism: >-
      多数债券 ETF 监管不要求披露实时 IOPV（仅盘后公布净值，见 rpt_8202056），且 30 年国债 ETF（511090）有效久期 ~18 年；
      在 2024-09-24 股债跷跷板日内恐慌抛售中，做市商退避导致二级市场价格相对盘后真实净值骤现大幅瞬时贴水，止损盘在极端贴水处割肉。
    asymmetric_loss_profile: >-
      一方面低估债券 ETF 的真实利率久期（如 511090 单周回撤 5%-6%），另一方面在缺乏实时公允净值锚的情况下于流动性真空点恐慌卖出额外损失 50-100bp 贴水。
    prevention_rule: >-
      交易债券 ETF 必须锚定同期国债期货（TL/T/TF）与现券收益率实时推导盘中公允净值并显式计量久期；仅在升贴水极端偏离且具备基本面护栏时择机分批执行。
  - trap_id: ETF_TRAP_SAME_DAY_NAV_LOOKAHEAD
    event_date: "跨资产量化回测高频工程错误"
    title: 用收盘价对比当日事后发布的 QDII unit_nav 制造伪折溢价未来函数
    mechanism: >-
      A 股 15:00 收盘时，美股当日尚未开盘（夏令时 21:30 才开盘），因此标普500/纳指 ETF 在 T 日的官方 unit_nav 实际包含 T 日晚间美股收盘价（T+1 晚间才公告）！
      若在回测中用 Close_T / UnitNAV_T - 1 作为 T 日盘中信号，等于提前偷看了当晚美股涨跌。
    asymmetric_loss_profile: >-
      纸面折溢价反转策略夏普高达 4.0+，实盘完全无法复现。
    prevention_rule: >-
      必须严格使用因果估算净值 est_iopv_causal 与 premium_vs_est_iopv_causal（仅使用 T 日 15:00 前已落盘的前期 NAV、隔夜美股/港股收盘及当日汇价），严禁将同日官方 unit_nav 用作 T 日决策输入。
mandatory_data_contract:
  - field_id: etf_daily_ohlcv_nav_iopv
    name: 场内代表性 10 只跨资产 ETF（跨境/债/金/商品）日行情、官方 NAV 与严格因果估算 IOPV
    importance: mandatory
    local_status: live
    local_lake_path: /home/xav/project/macro_cross_asset_data/etf_daily.parquet
    exact_columns:
      - trading_day
      - etf_code
      - exchange
      - etf_name
      - etf_kind
      - open_raw
      - close_raw
      - close_hfq
      - amount_cny
      - unit_nav
      - acc_nav
      - ret_hfq_1d
      - est_iopv_causal
      - premium_vs_est_iopv_causal
      - iopv_source
    update_freq: daily
    caveat: 覆盖 513500/513100/510900/518880/511010/511260/511090/511520/159985/159980 共 10 只核心跨资产 ETF（24,059 行）；注意严禁将诊断列 premium_vs_same_day_nav 用作 T 日交易信号。
  - field_id: etf_cross_market_cal_and_fx
    name: 中/港/美三地官方交易日历、海外基准收盘与人民币中间价/即期汇率
    importance: mandatory
    local_status: live
    local_lake_path: /home/xav/project/macro_cross_asset_data/trading_calendars_cn_hk_us.parquet
    exact_columns:
      - trading_day
      - is_cn_open
      - is_hk_open
      - is_us_open
      - hsi_close
      - spx_close
      - ndx_close
      - hsi_ret_1d
      - spx_ret_1d
      - ndx_ret_1d
    update_freq: daily
    caveat: 配套 fx_cny_daily.parquet（5,266 行 USDCNY/HKDCNY/USDCNH），是因果构造跨境 ETF 实时公允净值的底层锚。
  - field_id: etf_full_universe_pcf_and_shares
    name: 全市场沪深 ETF/LOF 完整列表、每日 PCF 申赎清单、场内份额变动与暂停申购公告
    importance: mandatory
    local_status: missing_critical
    local_lake_path: MISSING_LOCALLY（本地仅覆盖 10 只核心跨资产 ETF，缺全市场 1,000+ 股票/行业 ETF 日频、PCF 清单、每日份额变动与 QDII 限购/停申状态流）
    exact_columns:
      - etf_code
      - trading_day
      - shares_outstanding
      - pcf_cash_sub_flag
      - creation_allowed
      - daily_purchase_cap_cny
      - official_iopv_15s
    update_freq: daily
    caveat: 10 只跨资产 ETF 配置已可运行；但若要上线“全市场行业 ETF 轮动、ETF 申赎资金流反转、或一二级 PCF 套利”，必须先补采全量 ETF 行情、份额与 PCF/申购限制状态表。
  - field_id: etf_intraday_l2_and_spread
    name: ETF 日内分钟线与 L2 买卖盘口价差/厚度（T+0 日内动量与大额冲击估算）
    importance: recommended
    local_status: missing_optional
    local_lake_path: MISSING_LOCALLY（需交易所 ETF 分钟/L2 快照）
    exact_columns:
      - timestamp
      - etf_code
      - bid_px1
      - ask_px1
      - bid_vol1
      - ask_vol1
      - iopv_live
    update_freq: intraday
    caveat: 低频轮动/大类配置不阻塞；日内 T+0 动量与债券 ETF 盘中升贴水套利强依赖。
regime_guardrails:
  - guardrail_id: ETF_GR_QDII_PREMIUM_HARD_CAP
    indicator: premium_vs_est_iopv_causal（相对严格因果公允净值的溢价率）
    normal_regime: 跨境 QDII ETF 折溢价处于 [-1.0%, +1.5%]，国内宽基/债券/黄金 ETF 处于 [-0.3%, +0.3%]
    extreme_threshold: 跨境 ETF/LOF 因果溢价率 > +3.0%（国内 ETF > +1.0%）或基金发布暂停申购/高溢价临停提示
    action_rule: 硬禁止新增买入或轮动调入；存量持仓溢价突破 +5.0% 时强制减仓/切换至同标的低溢价 ETF 或股指/商品期货替代腿。
    rationale: 杜绝在 2024 日经 ETF / 标普消费 ETF 式情绪泡沫顶部买入 20%-50% 纯溢价。
  - guardrail_id: ETF_GR_LIQUIDITY_AND_LOF_DELIST_FLOOR
    indicator: 20 日均成交额（amount_cny）与基金场内最新资产规模（AUM）
    normal_regime: 日均成交额 >= 3,000 万元且场内规模 >= 2 亿元
    extreme_threshold: 20 日均成交额 < 500 万元，或 LOF 场内规模逼近 1,000-5,000 万元退市/清盘红线，或属商品/QDII LOF 退市过渡清单
    action_rule: 自动移出可交易池（禁止开新仓），存量持仓在流动性尚存时限价分批退出，禁止市价单扫盘。
    rationale: 规避迷你 ETF 宽价差冲击与 2026 LOF 退市新规引发的场内高溢价归零与流动性踩踏。
  - guardrail_id: ETF_GR_T_PLUS_RULE_ENFORCEMENT
    indicator: etf_kind 与交易所 T+0 / T+1 名单属性
    normal_regime: 严格按品种区分回转权限
    extreme_threshold: 策略对 A 股股票型 ETF（非一级申赎机构户）尝试日内买入再卖出
    action_rule: 回测与执行引擎按白名单硬拦截股票 ETF 日内卖出，仅对债券/黄金/商品/跨境/货币 ETF 放行二级市场 T+0。
    rationale: 防止把海外美股 ETF（全 T+0）或日内动量框架误用于 A 股 T+1 股票 ETF。
design_checklist:
  - check_id: ETF_CHK_01_CAUSAL_IOPV_NO_LOOKAHEAD
    severity: blocker
    category: 防前视与公允净值
    question: 折溢价计算是否严格使用因果公允净值（est_iopv_causal），杜绝将跨境 ETF 当日事后公布的 unit_nav 用作 T 日交易信号？
    required_evidence: 校验代码仅读取 est_iopv_causal / premium_vs_est_iopv_causal，并通过前缀截断因果校验；禁止引用 premium_vs_same_day_nav 入模。
    failure_consequence: 在美股 QDII ETF 上构成偷看当晚美股收盘价的严重未来函数。
    linked_data_fields:
      - etf_daily_ohlcv_nav_iopv
      - etf_cross_market_cal_and_fx
  - check_id: ETF_CHK_02_PREMIUM_HARD_GATE
    severity: blocker
    category: 高溢价尾部风控
    question: 买入/轮动逻辑是否内置溢价率硬熔断（如跨境 >+3% 禁买、国内 >+1% 禁买），并监控 QDII 暂停申购与临停风险？
    required_evidence: 在策略规则与回测统计中输出最高成交溢价率分位数及 2024 日经/标普消费式高溢价情景测试。
    failure_consequence: 在额度锁死高溢价顶部接盘，遭遇溢价崩塌 20%-35% 剧烈双杀。
    linked_data_fields:
      - etf_daily_ohlcv_nav_iopv
      - etf_full_universe_pcf_and_shares
  - check_id: ETF_CHK_03_T0_T1_AND_COST_CALIBER
    severity: blocker
    category: 交易制度与物理口径
    question: 回测引擎是否严格区分 T+0 品种（债/金/商品/跨境/货币）与 T+1 品种（A 股股票 ETF/境内 LOF），且按 0.001 元最小价位、免印花税与真实成交额容量建模？
    required_evidence: 明确标注每个标的的 T+0/T+1 属性、涨跌停幅度（10% vs 双创 20%）与 20 日成交额准入下限。
    failure_consequence: 在 T+1 股票 ETF 上做出无法实盘执行的日内策略，或在低流动性迷你 ETF 上严重低估冲击成本。
    linked_data_fields:
      - etf_daily_ohlcv_nav_iopv
  - check_id: ETF_CHK_04_UNDERLYING_PHYSICS_DRAG
    severity: critical
    category: 底层资产属性透视
    question: 策略是否透视底层资产真实风险：债券 ETF 久期与无实时 IOPV、商品 ETF 期货 Contango 展期损耗、跨境 ETF 汇率敞口与杠杆/反向 ETF 波动率损耗？
    required_evidence: 按资产大类输出久期/汇率/展期归因表；禁止将债券 ETF 视为零久期现金或将商品 ETF 当无展期现货。
    failure_consequence: 在 511090（30年国债 ETF）承受股债跷跷板 6% 急跌或在原油/豆粕 Contango 周期持续失血。
    linked_data_fields:
      - etf_daily_ohlcv_nav_iopv
      - etf_cross_market_cal_and_fx
  - check_id: ETF_CHK_05_LOF_DELAY_AND_DELISTING
    severity: warning
    category: LOF 特殊机制
    question: 若标的池包含 LOF，是否计入场内外转托管 T+2/T+3 价格裸露风险、现金未知价申赎与 2026 LOF 退市新规（商品/QDII/迷你 LOF）？
    required_evidence: LOF 池过滤规则及转托管套利敞口对冲方案（若纯用 ETF 则注明排除 LOF）。
    failure_consequence: LOF 退市公告触发场内溢价一夜归零或跨系统转托管途中标的暴跌。
    linked_data_fields:
      - etf_full_universe_pcf_and_shares
authoritative_reports:
  - doc_id: rpt_8202056
    role: 债券 ETF 升贴水机制与无 IOPV 实务拆解
    takeaway: 申万宏源明确指出多数债券 ETF 监管不要求披露 IOPV，仅存在升贴水率，并系统拆解影响债券 ETF 升贴水的核心因素与交易策略。
  - doc_id: rpt_8452391
    role: 债券 ETF 二级市场升贴水波段套利实证
    takeaway: 兴业证券在仅依赖二级市场不涉一级申赎的前提下，验证债券 ETF 升贴水波段均值回归与跨品种轮动策略及利率择时护栏。
  - doc_id: rpt_5906922
    role: ETF 申赎资金流反转与折溢价套利解构
    takeaway: 国盛证券基于申赎份额变动证明 A 股 ETF 资金流存在显著反转特征，背后源自散户逆向申赎与做市商折溢价套利传导。
  - doc_id: rpt_9170386
    role: 2026 LOF 退市新规征求意见稿深度解读
    takeaway: 中信建投解读 2026-08 沪深交易所 LOF 退市新规，明确商品期货 LOF、QDII LOF 与小规模 LOF（连续 60 日净值 <1,000 万）终止上市标准与高溢价出清风险。
  - doc_id: rpt_8679668
    role: 信用债 ETF 的 PCF 持仓错位与调仓跟踪
    takeaway: 揭示债券 ETF 抽样复制下 PCF 申赎清单与基金实际持仓之间的结构性偏离及日减券率跟踪指标。
  - doc_id: gh_qp_etf_intraday_momentum
    role: 另类 ETF 日内动量突破与噪声区域框架
    takeaway: 西部证券构建动态 NoiseArea 与整点突破 + VWAP 止损日内动量框架（实盘部署须严格匹配 T+0 品种或期货/申赎融券通道）。
  - doc_id: gh_qp_xbzq_rrg_etf
    role: RRG 相对旋转图行业与 ETF 轮动策略
    takeaway: 西部证券结合 RRG 与成分股扩散度通过线性规划映射至行业 ETF 轮动配置。
  - doc_id: rpt_4628252
    role: ETF 与指数成分股一二级市场套利实务
    takeaway: 湘财证券系统梳理 ETF 最小申赎单位、PCF 现金替代与成分股停牌处理对套利成本的决定性影响。
  - doc_id: rpt_3877369
    role: 杠杆与反向 ETF 每日再平衡与波动率损耗机制
    takeaway: 东吴证券剖析杠反 ETF 每日固定倍数再平衡导致的长期震荡市复利磨损机理。
exchange_rulebooks:
  - exchange: SSE / SZSE
    title: 沪深交易所交易型开放式指数基金（ETF）业务实施细则及 LOF 退市新规征求意见稿
    url_or_ref: https://www.sse.com.cn/lawandrules/ · https://www.szse.cn/lawrules/
    key_clauses: 债券/跨境/黄金/商品/货币 ETF 实行 T+0、股票 ETF 实行 T+1；0.001 元最小变动价位；PCF 现金替代规则；LOF 退市触发线。
dossier_rel_path: asset_dossiers/etf_lof.md
---

# 中国场内 ETF 与 LOF（含跨境 QDII / 债券 / 商品 ETF）标的机理与建模必查手册

> **核心警示**：ETF 不是“免印花税的股票”，而是**绑定一二级市场申赎通道、跨市场汇率与底层资产久期/展期损耗的金融容器**。一旦一级市场套利通道因 QDII 外汇额度枯竭或停牌断裂，二级市场价格就会彻底脱锚净值，酿成 20%–50% 的纯溢价血案。

---

## 1. 合约物理与交易所制度规则

### 1.1 场内基金五大子类交易物理对照

| 品种类别 | 代表标的（含本地数据湖） | 交易机制 | 涨跌停板 | 申赎方式与实时锚 | 核心隐藏陷阱 |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **A 股股票 ETF** | `510300 / 510500 / 588000` | **T+1**（一级申购份额当日可卖） | `±10%`（双创 `±20%`） | 实物篮子 PCF + 15s IOPV | 成分股停牌/涨跌停引发“伪折溢价”与现金替代补退款滑点 |
| **债券 ETF** | `511010 / 511260 / 511090 / 511520` | **T+0** | `±10%` | 实物/现金申赎；**多数无强制实时 IOPV** | `511090` 久期高达 ~18 年；抽样复制导致 PCF 与真实持仓错位（`rpt_8679668`） |
| **黄金 / 商品期货 ETF** | `518880 / 159985 / 159980` | **T+0** | `±10%` | 黄金现货合约 / 期货主力合约 | 商品期货 ETF 长期承受期货 **Contango 展期损耗** |
| **跨境 QDII ETF** | `513100 / 513500 / 510900` | **T+0** | `±10%` | 现金申赎 + 依赖**外汇额度** + T+1/T+2 净值滞后 | **额度耗尽停申 -> 20%–52% 情绪溢价泡沫与暴跌双杀**；同日官方 NAV 含未来函数 |
| **LOF（上市开放式）** | 各类行业/商品/QDII LOF | **T+1**（跨境部分 T+0） | `±10%` | 场内外现金**未知价**申赎 + T+2/T+3 转托管 | 无法实时套利平抑折溢价；**2026 退市新规**将商品/QDII 及 `<1,000万` LOF 纳入终止上市 |

### 1.2 费用与报价微结构
- **最小变动价位 `0.001` 元**（较股票细 10 倍，对应 1 元 ETF 盘口每跳 `10bp`），最小买卖单位 100 份；**免征卖出印花税与过户费**，仅收极低券商佣金（0.3–1bp）。
- 管理费（`0.15%–0.60%/年`）与托管费（`0.05%–0.15%/年`）每日直接从基金净值中扣减。

---

## 2. 一阶与二阶定价锚及核心驱动因素

1. **一阶锚 — 严格因果公允净值（`est_iopv_causal`）与折溢价率**：
   $$\widehat{\text{IOPV}}_{\text{causal}}(t) = \text{UnitNAV}_{t-k} \times \frac{\text{Bench}_{t_{\text{avail}}}}{\text{Bench}_{t-k}} \times \frac{\text{FX}_t}{\text{FX}_{t-k}}, \qquad \text{Premium}_t = \frac{P_{\text{ETF}, t} - \widehat{\text{IOPV}}_{\text{causal}}(t)}{\widehat{\text{IOPV}}_{\text{causal}}(t)}$$
   - 开放申赎时，做市商将折溢价压在 `±0.2%–0.5%` 内；但**严禁用当日收盘价除以当日事后公布的 `unit_nav` 作为 T 日交易信号**（对美股 QDII ETF 等于偷看当晚美股收盘价！）。
2. **一阶锚 — 底层资产真实风险透视**：管理费、股票 ETF 资金流反转（`rpt_5906922`）、债券 ETF 有效久期与回购质押率、商品 ETF 的展期 Carry、跨境 ETF 的 `USDCNY/HKDCNY` 汇率敞口。
3. **二阶锚 — 单边套利断裂（QDII 额度锁死）与 PCF 现金替代摩擦**：一旦外汇额度耗尽暂停申购，二级市场变为纯粹筹码博弈；停牌暴雷成分股会导致 IOPV 滞后并制造极具迷惑性的“表面高折价”。

---

## 3. 历史真实踩坑案例与非对称死亡陷阱

1. **2024 日经 ETF（+23%）与 2025 标普消费 ETF（+52%）高溢价血案**：QDII 额度停申叠加 T+0 游资爆炒推高离谱溢价，交易所连发盘中临停与全天停牌核查，随后溢价瞬间坍塌引发连续跌停，即便标的海外指数未跌，追高者仍实亏 20%–35%。
2. **2020 原油 LOF 高溢价 + Contango 双杀**：华宝油气/南方原油等额度用罄暂停申购致溢价飙破 50%–100%，叠加原油期货巨幅远月升水展期损耗，抄底者看对方向仍大亏。
3. **2024–2025 债券 ETF 无实时 IOPV 流动性贴水冲击**：`511090`（30 年国债 ETF）在 2024-09-24 股债跷跷板日内恐慌抛盘中，因无实时 IOPV 锚且做市商撤退，二级市场瞬间深贴水，盲目市价止损白丢 50–100bp。
4. **同日官方 `unit_nav` 未来函数陷阱**：直接用 `Close_T / UnitNAV_T - 1` 回测美股 QDII 折溢价反转，相当于偷看当晚标普/纳指收盘涨跌，纸面夏普虚高至 4.0+、实盘完全失效。

---

## 4. 实盘必接字段清单（Mandatory Data Contract）

| 字段 ID | 数据内容 | 级别 | 本地状态 | 本地数据湖路径 | 核心校验列 | 口径说明与缺口警示 |
| :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| `etf_daily_ohlcv_nav_iopv` | 10 只核心跨资产 ETF（跨境/债/金/商品）日行情、NAV 与因果 IOPV | **Mandatory** | **`live`** | `/home/xav/project/macro_cross_asset_data/etf_daily.parquet` | `trading_day, etf_code, etf_kind, close_raw, close_hfq, amount_cny, unit_nav, est_iopv_causal, premium_vs_est_iopv_causal` | 24,059 行（`513500/513100/510900/518880/511010/511260/511090/511520/159985/159980`）；禁以 `premium_vs_same_day_nav` 入模 |
| `etf_cross_market_cal_and_fx` | 中/港/美交易日历、海外基准指数与 CNY 汇率 | **Mandatory** | **`live`** | `/home/xav/project/macro_cross_asset_data/trading_calendars_cn_hk_us.parquet` | `is_cn_open, is_hk_open, is_us_open, hsi_close, spx_close, ndx_close` (+ `fx_cny_daily.parquet`) | 4,431 日全量跨市日历 + 5,266 日汇率 |
| `etf_full_universe_pcf_and_shares` | 全市场 1,000+ ETF/LOF 日行情、每日 PCF 清单、份额变动与停申限购公告 | **Mandatory** | **`missing_critical`** | `MISSING_LOCALLY` | `etf_code, shares_outstanding, pcf_cash_sub_flag, creation_allowed, daily_purchase_cap_cny, official_iopv_15s` | 10 只大类配置 ETF 可运行；**全市场行业 ETF 轮动、申赎资金流策略、PCF 套利与 LOF 监控强阻塞，须先补采** |
| `etf_intraday_l2_and_spread` | ETF 日内分钟线与 L2 买卖盘口厚度 | Recommended | **`missing_optional`** | `MISSING_LOCALLY` | `timestamp, bid_px1, ask_px1, bid_vol1, ask_vol1, iopv_live` | 低频轮动不阻塞；T+0 日内动量与债券 ETF 盘中升贴水套利必需 |

---

## 5. Regime 极端分位风控护栏建议

1. **高溢价买入硬熔断（`ETF_GR_QDII_PREMIUM_HARD_CAP`）**：跨境 QDII ETF/LOF 因果溢价率 `> +3.0%`（国内 ETF `> +1.0%`）硬禁止新买；存量突破 `+5.0%` 强制止盈切换至低溢价替代品或期货代理。
2. **流动性与 2026 LOF 退市下限（`ETF_GR_LIQUIDITY_AND_LOF_DELIST_FLOOR`）**：20 日均成交额 `< 500 万元`、迷你基金规模逼近清盘线或命中商品/QDII LOF 退市清单的一律禁入池。
3. **T+0 / T+1 白名单强校验（`ETF_GR_T_PLUS_RULE_ENFORCEMENT`）**：仅债券/黄金/商品/跨境/货币 ETF 放行日内回转，A 股股票 ETF 硬锁 T+1。

---

## 6. 权威溯源研报与交易所手册索引

### 6.1 Research_KB 库内核心锚定研报
- [`rpt_8202056`] 申万宏源（2025）：《债券 ETF：折溢价探讨与产品投资策略分析》；[`rpt_8452391`] 兴业证券（2026）：《论债券 ETF 的升贴水波段套利》。
- [`rpt_5906922`] 国盛证券（2025）：《解构 ETF 资金流的反转现象：投资者结构与折溢价套利》。
- [`rpt_9170386`] 中信建投（2026）：《LOF 退市新规征求意见稿解读》。
- [`rpt_8679668`] 《信用债 ETF 研究系列二：PCF 持仓分析篇》；[`rpt_4628252`] 湘财证券（2021）：《ETF 与指数成分股套利研究》；[`rpt_3877369`] 东吴证券（2019）：《杠反 ETF》。
- [`gh_qp_etf_intraday_momentum`] 西部证券（2024）：《另类 ETF 交易策略：日内动量》；[`gh_qp_xbzq_rrg_etf`] 西部证券（2026）：《RRG 框架下的行业和 ETF 轮动策略》。

### 6.2 官方交易所规则手册
- 上交所/深交所《交易型开放式指数基金业务实施细则》与 2026-08《关于完善上市开放式基金相关安排公开征求意见的通知》。
