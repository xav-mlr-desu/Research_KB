---
schema_version: "2.0"
dossier_id: dossier_futures_treasury
asset_id: futures_treasury
title_zh: 中国国债期货（TS / TF / T / TL）标的机理与建模必查手册
title_en: China CGB Treasury Futures (TS / TF / T / TL) Asset Dossier
status: active
version: "1.0.0"
last_verified_date: "2026-12-27"
market_region: cn_onshore
exchanges:
  - CFFEX
instruments:
  - TS
  - TF
  - T
  - TL
target_desks:
  - futures_treasury
  - cn_equity
  - multi_asset
sub_sectors: []
summary: >-
  中金所国债期货（2Y TS、5Y TF、10Y T、30Y TL）以票面利率 3% 名义国债为标的，采用实物交割与一篮子可交割券转换因子（CF）机制。
  一阶风险由最便宜可交割券（CTD）修正久期与 DV01 决定（TL 久期可达 ~18.4 年，约 TS 的 10.8 倍），二阶风险由隐含交割期权（转换/时机期权）、
  低利率下 CTD 切换凸性翻转（收益率 < 3% 时短久期券成为 CTD，负凸性显著）及资金面（DR007/R001）与 IRR/净基差驱动。
  严禁仅以收盘价/等名义市值做股债配权或忽略利率历史极低分位下的不对称上行回撤风险。
contract_mechanics:
  settlement_type: 实物交割（卖方拥有交割券选择权与交割时机选择权，支持滚动交割与集中交割；无国债托管户的自然人严禁进入交割月）
  face_value_and_tick: >-
    TS=面值200万元、最小变动0.002元（40元/跳）；TF=面值100万元、最小变动0.005元（50元/跳）；
    T=面值100万元、最小变动0.005元（50元/跳）；TL=面值100万元、最小变动0.01元（100元/跳）。均为百元净价报价（不含应计利息）。
  deliverable_basket_rules: >-
    名义票面利率统一3%。合约到期月首日剩余期限与发行期限要求：TS 剩余1.5-2.25年（发行<=5年）；TF 剩余4-5.25年（发行<=7年）；
    T 剩余>=6.5年（发行<=10年）；TL 剩余>=25年（发行<=30年，含符合条件的超长期特别国债）。
  trading_hours: 日盘 09:30-11:30、13:00-15:15（无夜盘；最后交易日仅 09:30-11:30）
  price_limits: TS ±0.5%，TF ±1.2%，T ±2.0%，TL ±3.5%（上市首日通常翻倍，极端单边市扩板加保）
  margin_rules: >-
    交易所最低保证金：TS 0.5%、TF 1.0%、T 2.0%、TL 3.5%（期货公司通常加收 1%-2%）；
    临近交割月分梯度提保（交割月前两交易日起提至更高档，如 TL 提至 5%）；支持跨品种单边大边保证金优惠。
  expiry_delivery_rules: >-
    合约月份为最近三个季月（3/6/9/12月）；最后交易日为到期月第二个星期五，最后交割日为最后交易日后第三个交易日；
    移仓窗口集中于交割月前一个月下旬（距到期 2-3 周前主力已切至次季）。
  t_plus_rule: T+0 双向回转交易
  fee_notes: 平今仓免收或极低（中金所按手收取极低固定费，实盘滑点主要来自盘口宽度与移仓跨期价差，TL 盘口深度显著薄于 T/TF）
  special_mechanics: >-
    转换因子 CF 将不同票面与剩余期限现券折算至 3% 收益率基准；交割发票价格 = 交割结算价 × CF + 应计利息；
    期货价格天然嵌入卖方空头转换期权（Quality Option）与月末/时机期权（End-of-Month / Timing Option）。
pricing_anchors:
  - order: first_order
    name: CTD 久期与合约 DV01（利率水平敏感度）
    formula_or_mechanism: >-
      DV01_fut_cny = (FaceValue / 100) * (P_dirty_CTD * ModDur_CTD) / (10000 * CF_CTD)；
      Fut_Eff_ModDur = (P_dirty_CTD * ModDur_CTD) / (SettlePrice * CF_CTD)。
      2026-12-22 实测主力：TS(2703) eff_dur=1.71 / DV01=351元；TF(2703) eff_dur=4.17 / DV01=446元；
      T(2703) eff_dur=6.38 / DV01=705元；TL(2703) eff_dur=18.44 / DV01=2,205元。
    primary_drivers:
      - 中债国债即期收益率曲线水平（CGB 2Y/5Y/10Y/30Y）
      - 货币政策与财政发债节奏（超长期特别国债供给冲击）
      - 经济增长/通胀/社融脉冲与名义利率中枢
    blind_spot_if_ignored: >-
      按名义市值或简单波动率倒数配权时，TL 1% 的名义价格变动背后隐含 ~18.4 年久期，单手利率风险是 T 的 3.13 倍、TS 的 6.28 倍；
      在全天候/股债风险平价中若仅看过去 60 天低波环境而忽略久期与绝对收益率低位，会在债市反转时承受灾难性杠杆亏损。
  - order: first_order
    name: 收益率曲线形态（斜率 10Y-2Y / 30Y-10Y 与曲率 Butterfly）
    formula_or_mechanism: >-
      Carry + Roll-down ≈ (y_CTD - r_repo) + (-ModDur * Δy_rolldown)；
      曲线牛平/熊陡直接改变跨期限价差（如 2*TF - T、3*T - TL 等 DV01 中性配比）。
    primary_drivers:
      - 资金面松紧（DR007/R001 锚定短端）与长端通胀/供需预期分化
      - 险资长久期配置需求 vs 30Y 特别国债供给节奏
      - 美债供给与中美利差跨境溢出（主要集中于 10Y 长端）
    blind_spot_if_ignored: >-
      曲线策略若按等手数（1:1）而非 DV01 中性配比做陡/做平，策略实际上退化为隐性方向性做多或做空长端利率；
      且 2022 年以来 30Y-10Y 利差 56% 以上月份由 30Y 单腿波动主导，不能沿用历史 10Y-2Y 经验。
  - order: second_order
    name: CTD 切换、隐含交割期权与负凸性（Yield < 3% 结构性反转）
    formula_or_mechanism: >-
      F_imp = (P_dirty * (1 + r_repo * tau) - FV_cpns - AI_del) / CF；
      净基差 NetBasis = GrossBasis - Carry = 交割期权价值。
      因名义票面利率固定 3%：当市场利率 > 3% 时长久期券为 CTD；当市场利率 < 3%（中国 2023-2026 常态！）时短久期券成为 CTD；
      利率在 3% 附近震荡时 CTD 频繁切换，期货价格相对现券呈现显著负凸性（涨得慢、跌得快）。
    primary_drivers:
      - 市场利率与 3% 名义票面利率的距离
      - 可交割券篮子结构（新发低票息券 vs 老高票息券，以及交割券流动性贴水）
      - 隐含回购利率 IRR 与银行间 3M/隔夜回购利率利差
    blind_spot_if_ignored: >-
      (1) 用理论曲线估算 CTD 虽能精确对齐久期，但实盘交割检验显示仅约 42.9% 合约 Top-1 命中（T 仅 15.2%，老券流动性与现券借贷摩擦导致市场常交割次便宜券）；
      (2) 当收益率远低于 3% 且接近历史绝对下限（如 10Y=1.55%、30Y=1.96%）时，利率下行空间物理受限而上行无顶，期货收益分布严重左偏。
  - order: second_order
    name: 移仓展期基差结构与跨季 Carry 损耗
    formula_or_mechanism: >-
      近月临近交割时净基差向 0 收敛；在正斜率曲线且利率 < 3% 环境下，远季合约因贴水/CTD 券更长而常表现为深贴水（或特定时期升水），
      移仓价差（近月-次季）受空头集中移仓踩踏与净基差重新定价双重影响。
    primary_drivers:
      - 银行间回购资金利率（DR007/FR007）相对现券票息的正/负 Carry
      - 公募/券商自营套保空头在交割前 2-3 周集中展期流
      - 节假日前空头避险减仓与节后返场的日历效应
    blind_spot_if_ignored: >-
      直接用未复权主力收盘价拼接做动量/趋势或直接把 RollYield 当纯 Carry，会把移仓跳空和净基差变化误判为价格 Alpha。
historical_traps:
  - trap_id: TS_TRAP_2016_Q4_REPO_DELEVERAGE
    event_date: "2016-10 至 2016-12"
    title: 2016 年末债市去杠杆与“萝卜章”流动性危机（T 合约跌停）
    mechanism: >-
      2016 年 10 月中旬起 10Y 国债收益率从 ~2.64% 历史低位骤升至 3.35%+，央行收紧短端流动性（拉长逆回购期限、DR007 飙升）叠加国海证券代持违约事件，
      2016-12-15 十债期货 T1703 盘中历史首次触及 -2% 跌停板、五债 TF1703 触及 -1.2% 跌停，基差剧烈走阔（期货跌幅远超现券）。
    asymmetric_loss_profile: >-
      此前 2 年多低波牛市诱导风险平价与固收+策略将债券仓位拉至极高杠杆，短短 40 个交易日 T 主力回撤逾 7%（等价现货十倍以上日常波动），跌停锁死导致止损失灵。
    prevention_rule: >-
      必须监控 10Y/30Y 绝对收益率的历史扩张分位与 DR007-OMO 资金面利差；当收益率处于极低分位且资金面收紧时，强制下调目标久期与杠杆上限，禁止纯依赖历史低波放大债券权重。
  - trap_id: TS_TRAP_2022_Q4_WMP_REDEMPTION
    event_date: "2022-11 至 2022-12"
    title: 2022 年末防疫优化 + 地产“十六条”引发银行理财负反馈踩踏
    mechanism: >-
      宏观预期骤变引发利率快速上行，银行理财净值化后触发居民大规模赎回 -> 理财抛售信用债与利率债 -> 机构紧急卖空 T/TF 期货套保 ->
      期货贴水大幅走阔、基差剧烈扩张，短债与长债同步暴跌。
    asymmetric_loss_profile: >-
      纯债/股债平价组合在股票尚未企稳前遭遇债券端单月急跌 3%-4%，且期货套保盘踩踏导致“买现券+空期货”与单边多期货双向承压。
    prevention_rule: >-
      对宏观政策拐点与资金面利率飙升设立独立风控因子（DR007 5日均值突破政策利率 +30bp 或 10Y 收益率 20 日快速上行 >25bp 触发减仓），严禁线性趋势模型满杠杆硬扛反转。
  - trap_id: TS_TRAP_2024_2025_TL_ULTRA_LOW_YIELD
    event_date: "2024-08 至 2025-03"
    title: 超低利率时代 30Y 国债期货 TL 的央行干预与 924 股债跷跷板剧烈回撤
    mechanism: >-
      2024-2025 年 10Y 收益率跌破 1.7%、30Y 跌破 2.0%，但 TL 有效修正久期高达 ~18.4 年：
      (1) 2024-08 央行提示长债风险并借入国债卖出预期引发 TL 快速回调；
      (2) 2024-09-24 政治局政策组合拳引爆权益暴涨，股债跷跷板致 TL 在 5 个交易日内暴跌逾 6%（单日逼近 -3.5% 跌停）；
      (3) 2025-Q1 资金面收敛（DR007 倒挂 10Y 收益率）引发负 Carry 杀估值，TL 两个月回撤近 8%。
    asymmetric_loss_profile: >-
      在 1.5%-2.0% 极低利率区间，利率每反弹 50bp 导致 TL 价格下跌约 9.2%，而利率从 1.9% 跌至 1.4% 的空间受零利率与央行合意曲线约束严重收窄，呈典型“捡钢镚、吐大钱”左偏结构。
    prevention_rule: >-
      任何使用 TL/T 的大类资产或纯债择时模型必须接入实时 CGB 收益率分位与 CTD DV01；当 CGB_10Y_pct_expanding < 5% 或出现 DR007 > CGB_10Y（收益率倒挂负 Carry）时，
      强制削减长久期暴露并设置久期天花板（如组合有效久期上限压降至常规的 40%-50%）。
  - trap_id: TS_TRAP_CTD_MODEL_VS_ACTUAL_DELIVERY
    event_date: "2015-09 至 2026-12（147 个已到期合约实证审计）"
    title: 理论收益率曲线 CTD 推定与实际交割券偏离陷阱
    mechanism: >-
      本地 147 个到期合约审计表明：仅用中债插值曲线按最低隐含期货价推算 CTD，全品种 Top-1 命中率仅 42.86%（TL 73.3%、TS 63.6%、TF 45.3%、T 仅 15.2%），
      落入实际交割篮子命中率 57.14%。原因是银行间现券存在个券流动性溢价（活跃新券 vs 老券）、融券/借券可得性与托管户交割成本差异。
    asymmetric_loss_profile: >-
      若将理论曲线推算的净基差/IRR 直接用于高精度期现套利（Basis Trading / IRR 套利），会系统性高估无风险套利空间，实盘买入“理论 CTD”后可能无法按估值成交或临近交割被迫换券止损。
    prevention_rule: >-
      理论曲线 CTD 可安全用于宏观久期管理与 DV01 风险预算（跨券久期误差小），但严禁在未接入银行间个券实时成交/中债逐券估值与借券成本前，直接上线高精度期现基差套利。
mandatory_data_contract:
  - field_id: ts_dominant_ohlcv_causal
    name: 国债期货 TS/TF/T/TL 因果主力连续与全合约日行情
    importance: mandatory
    local_status: live
    local_lake_path: /home/xav/project/cffex_daily_data/cffex_treasury_dominant_ctd_causal.parquet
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
      - RatioClose
      - RollYieldAnn
      - DaysToExpiry
    update_freq: daily
    caveat: 覆盖 2013-09-06 至 2026-12-22（9,004 行），严格因果换月零前视；若需未复权全合约明细见 cffex_treasury_futures_daily.parquet（27,012 行）。
  - field_id: ts_ctd_duration_dv01
    name: 逐日因果 CTD 转换因子、修正久期、凸性与单手 DV01
    importance: mandatory
    local_status: live
    local_lake_path: /home/xav/project/cffex_daily_data/cffex_treasury_dominant_ctd_causal.parquet
    exact_columns:
      - ctd_bond_code_ib
      - ctd_cf
      - ctd_ttm_years
      - ctd_ytm
      - ctd_clean_price
      - ctd_dirty_price
      - ctd_mod_duration
      - ctd_convexity
      - dv01_fut_per100_dirty
      - dv01_fut_cny
      - fut_eff_mod_duration
      - ctd_switch_flag
      - gross_basis
      - net_basis
      - implied_repo_rate
    update_freq: daily
    caveat: 基于中债收益率曲线插值 + CFFEX 官方 159 合约 1,825 行可交割券表计算（前缀截断因果误差 0.0）；用于久期/DV01/风控完全合格，但不替代个券实盘成交价做精细基差套利。
  - field_id: ts_cgb_yield_curve
    name: 中债国债即期收益率曲线与历史因果分位数（2010-2026）
    importance: mandatory
    local_status: live
    local_lake_path: /home/xav/project/cffex_daily_data/cgb_yield_curve_daily.parquet
    exact_columns:
      - trading_day
      - CGB_3M
      - CGB_1Y
      - CGB_2Y
      - CGB_5Y
      - CGB_10Y
      - CGB_30Y
      - slope_10y_2y_bps
      - slope_30y_10y_bps
      - CGB_10Y_pct_expanding
      - CGB_10Y_pct_750d
      - CGB_30Y_pct_expanding
      - CGB_30Y_pct_750d
    update_freq: daily
    caveat: 覆盖 2010-01-04 至 2026-12-25（4,244 行，零缺失），2026-12-25 最新 10Y=1.55%（扩张分位 0.35%）、30Y=1.96%（扩张分位 3.32%）。
  - field_id: ts_funding_repo_rates
    name: 银行间资金面与无风险回购利率（DR007 / R001 / FR007 / SHIBOR）
    importance: mandatory
    local_status: live
    local_lake_path: /home/xav/project/macro_cross_asset_data/risk_free_rates_daily.parquet
    exact_columns:
      - trading_day
      - DR007_fixing
      - R001_fixing
      - FR007
      - FDR007
      - GC001
      - SHIBOR_3M
      - rf_benchmark_daily
    update_freq: daily
    caveat: 覆盖 2010-2026（4,237 行）；用于度量资金面 Carry（CGB_10Y - DR007）与负 Carry 预警。
  - field_id: ts_deliverable_and_actual_delivery
    name: CFFEX 官方可交割国债清单与历史实际交割审计表
    importance: recommended
    local_status: live
    local_lake_path: /home/xav/project/cffex_daily_data/cffex_deliverable_bonds.parquet
    exact_columns:
      - ProductID
      - InstrumentID
      - delivery_date
      - bond_code_ib
      - issue_date
      - expire_date
      - coupon_rate
      - cf_pub
    update_freq: quarterly
    caveat: 159 合约全部 XML 校验入库（1,825 行），配合 cffex_actual_deliveries.parquet（147 到期合约、448 行实交明细）。
  - field_id: ts_cash_bond_quote_and_repo_lending
    name: 银行间个券实时成交净价/中债逐券估值与现券借贷费率
    importance: recommended
    local_status: missing_critical
    local_lake_path: MISSING_LOCALLY（需 CFETS 银行间现券行情 / 中债逐券估值接口）
    exact_columns:
      - bond_code_ib
      - cash_clean_price_actual
      - chinabond_valuation_ytm
      - bond_lending_fee_bps
    update_freq: intraday
    caveat: 宏观趋势/久期轮动/股债配置不阻塞；但若设计期现基差套利或 IRR 正反套策略，本字段升级为强阻塞（缺少则严禁实盘）。
regime_guardrails:
  - guardrail_id: TS_GR_EXTREME_LOW_YIELD
    indicator: CGB_10Y_pct_expanding 与 CGB_30Y_pct_expanding（历史因果扩张分位）
    normal_regime: 历史分位 15%-85%（10Y 收益率约 2.3%-3.6%），久期多头具备正向票息保护与对称波动特征
    extreme_threshold: CGB_10Y_pct_expanding < 5%（如 < 1.85%）或 CGB_30Y_pct_expanding < 5%（如 < 2.15%）
    action_rule: >-
      将债券腿目标有效久期上限强制压缩至常规的 40%-60%（或由 TL 降档切回 T/TF），禁止按过去低实现波动率继续放大名义杠杆；
      对纯多头趋势信号提高入场阈值并收紧追踪止损。
    rationale: 2026-12-25 实测 10Y 处于 0.35% 扩张分位、30Y 处于 3.32% 分位，利率下行空间物理受限而反弹无顶，不对称左尾风险处于历史极值。
  - guardrail_id: TS_GR_NEGATIVE_CARRY_INVERSION
    indicator: 资金利差 Spread_Carry = CGB_10Y - DR007_5d_MA（或 FR007_5d_MA）
    normal_regime: Spread_Carry >= +30bp（正 Carry，借短买长具备套息缓冲）
    extreme_threshold: Spread_Carry < 0bp（短端资金利率倒挂长端国债收益率）且持续 >= 3 个交易日
    action_rule: 禁止新增杠杆长债多头（尤其 TL/T），若持仓触发则梯度降仓 30%-50% 并切换到短久期 TS 或现金/货币工具。
    rationale: 2016Q4 与 2025Q1 均验证：当 DR007 倒挂 10Y 国债时，杠杆套息盘沦为持续失血方，极易引发集中平仓踩踏。
  - guardrail_id: TS_GR_CTD_3PCT_CONVEXITY_ZONE
    indicator: 活跃合约 CTD 到期收益率 ctd_ytm 与 3.0% 名义票面利率偏离度 + ctd_switch_flag
    normal_regime: "|ctd_ytm - 3.0%| > 40bp，CTD 券稳定，期现久期映射线性"
    extreme_threshold: "|ctd_ytm - 3.0%| <= 25bp 或近 10 日内出现 ctd_switch_flag 切换"
    action_rule: 曲线交易（2*TF-T / 3*T-TL）与套保比率计算必须每日重算最新 CTD DV01，禁止沿用月度固定手数比；警惕期货负凸性带来的对冲滑点。
    rationale: 3% 临界区两侧 CTD 会在最长久期券与最短久期券之间跳变，导致合约有效久期发生非连续阶跃。
  - guardrail_id: TS_GR_ROLL_AND_DELIVERY_LOCK
    indicator: DaysToExpiry（距最后交易日天数）与次季 OI 占比
    normal_regime: DaysToExpiry > 20 且主力未发生换月
    extreme_threshold: DaysToExpiry <= 15 或次季合约 OI 首次超过当季合约（且无托管户权限严禁进交割月）
    action_rule: 在进入交割月前至少 10 个交易日完成全部移仓（优先选流动性最厚窗口），自然人或无交割户产品设立系统硬锁（交割月前 5 日禁止开新仓并自动强平残仓）。
    rationale: 规避交割月流动枯竭、保证金阶梯翻倍与违约交割强平风险。
design_checklist:
  - check_id: TS_CHK_01_DV01_WEIGHTING
    severity: blocker
    category: 风险与仓位计量
    question: 策略仓位、风险平价权重及跨期限套利手数配比是否严格基于因果 CTD DV01 / fut_eff_mod_duration 计算，而非名义市值或等手数？
    required_evidence: 代码或配置中明确读取 dv01_fut_cny / fut_eff_mod_duration 并输出各合约有效久期贡献表。
    failure_consequence: TL 与 TS 同名义市值配置将导致实际利率风险偏差超 10 倍，风险平价名存实亡。
    linked_data_fields:
      - ts_ctd_duration_dv01
  - check_id: TS_CHK_02_LOW_YIELD_REGIME_CAP
    severity: blocker
    category: Regime 非对称风控
    question: 在 CGB 收益率处于历史极低分位（如扩张分位 <5%）或资金面负 Carry（DR007 > CGB_10Y）时，是否有显式久期上限与去杠杆护栏？
    required_evidence: 策略逻辑或风控配置中显式接入 CGB_10Y_pct_expanding / CGB_30Y_pct_expanding 与 DR007_fixing 并附压力测试结果（含 2016Q4 / 2022Q4 / 2024-09 / 2025Q1）。
    failure_consequence: 低利率+低波期自动加满杠杆，一旦利率温和反弹即发生毁灭性回撤（2022 欧美债灾与 2024-09 TL 急跌翻版）。
    linked_data_fields:
      - ts_cgb_yield_curve
      - ts_funding_repo_rates
  - check_id: TS_CHK_03_CAUSAL_ROLL_SPLICE
    severity: blocker
    category: 防前视与换月口径
    question: 回测连续合约是否采用严格因果换月与比例/价差复权收益（Ret1D / RatioClose），且无未复权跳空幻觉？
    required_evidence: 验证数据来自 cffex_treasury_dominant_ctd_causal.parquet 且前缀截断因果检验误差为 0。
    failure_consequence: 跨季移仓跳空污染动量/均线与波动率估计，导致虚假回测夏普。
    linked_data_fields:
      - ts_dominant_ohlcv_causal
  - check_id: TS_CHK_04_DELIVERY_AND_MARGIN_RULE
    severity: critical
    category: 交易所制度合规
    question: 策略是否纳入临近交割月强制移仓窗口、阶梯保证金上调与无托管户禁入交割月红线？
    required_evidence: 明确规定交割月前 N 日移仓触发条件，并按 TL 3.5%-5% / T 2%-4% 保证金留足现金缓冲。
    failure_consequence: 临近交割流动性枯竭滑点暴增、保证金追缴强平或违约交割惩罚。
    linked_data_fields:
      - ts_dominant_ohlcv_causal
      - ts_deliverable_and_actual_delivery
  - check_id: TS_CHK_05_CTD_APPROX_BOUNDARY
    severity: critical
    category: 数据边界诚实性
    question: 若策略涉及期现基差或 IRR 套利，是否已明确区分“中债曲线理论 CTD（仅适久期）”与“银行间个券实盘成交价（套利必需）”？
    required_evidence: 非基差套利策略书面声明仅用理论 CTD 久期；基差套利策略必须提供银行间实盘个券行情与借券费率数据源。
    failure_consequence: 理论曲线推算 T 合约 Top-1 交割命中率仅 15.2%，盲目上基差套利实盘必现严重滑点与选券偏差。
    linked_data_fields:
      - ts_ctd_duration_dv01
      - ts_cash_bond_quote_and_repo_lending
  - check_id: TS_CHK_06_HOLIDAY_AND_EXEC_MICRO
    severity: warning
    category: 执行与日历特征
    question: 策略调仓是否规避最后交易日半日交易（仅 09:30-11:30）及长假前后空头离场/返场异常波动（尤其 TL 薄盘口）？
    required_evidence: 交易日历与执行脚本中标注最后交易日半日闭市及节假日仓位/滑点约束。
    failure_consequence: 节后首日日内滑点放大或委托落入非交易时段拒单。
    linked_data_fields:
      - ts_dominant_ohlcv_causal
authoritative_reports:
  - doc_id: pdf_htsc_bond_trend_alloc_2020
    role: 利率趋势逆转压力测试基石报告
    takeaway: 华泰证券前瞻性证明传统股债风险平价高度依赖长期利率下行趋势项；一旦利率转为震荡或上行，未加久期/趋势护栏的债券高杠杆配置将彻底失效。
  - doc_id: aqr_ilmanen_2025_yield_curves_mean_rev
    role: 收益率曲线斜率与期限溢价百年实证
    takeaway: AQR（Ilmanen 2025）揭示收益率曲线斜率同时包含均值回归的政策利率预期与时变期限溢价，解释为何简单外推利率趋势或忽视 Carry 结构会在周期拐点失灵。
  - doc_id: rpt_9520621
    role: 30Y-10Y 超长端利差与 TL 驱动专论
    takeaway: 实证指出 2022 年以来 30Y-10Y 国债利差 56% 以上月份由 30Y 主导，核心驱动为超长期特别国债供给常态化、险资配置与 2023 年 TL 上市后的价格发现放大效应。
  - doc_id: rpt_6900301
    role: 中国利率曲线预测与国债久期轮动框架
    takeaway: 华泰证券系统构建中债即期收益率曲线动态预测与利率债久期轮动框架，明确久期维度是债市收益与风险管理的绝对核心。
  - doc_id: rpt_4551034
    role: 国债期货套保比率与展期时点实务
    takeaway: 东证期货探讨基于风险因子/久期匹配的国债期货最优套保比率计算与展期时点选择，揭示展期节奏对长期对冲成本的显著影响。
  - doc_id: wx_3255612153_2247488042_1
    role: 中国国债期货节假日效应微观实证
    takeaway: 开源证券验证 TF/T 节前 2 日空头避险离场偏涨、节后首日空头分批返场日内承压（T 约 -2.65bp），长假与普通周末隔夜表现显著分化。
  - doc_id: amro_2026_ust_supply_asean3_yields
    role: 美债供给冲击向亚洲长端利率跨境溢出
    takeaway: AMRO（2026）采用局部投影证明美债季度再融资供给冲击主要向 10Y 长端国债溢出，对 2Y 短端影响极弱。
  - doc_id: arxiv_2401_10722
    role: 2Y/5Y/10Y/30Y 国债期货跨期限微观结构对照
    takeaway: BNP Paribas 基于 2Y/5Y/10Y/30Y 国债期货全期限 L2 订单簿刻画跨久期深度、价差与冲击成本差异，印证 30Y 合约盘口远薄于 5Y/10Y。
  - doc_id: bis_2026_rmb_bond_foreign_part
    role: 人民币债市结构与外资/回购基础设施演进
    takeaway: BIS（2026）梳理人民币债市跃居全球第二（30.9 万亿美元）及 2025-2026 境外回购与境内外中国国债期货开放对长端定价结构的深远影响。
exchange_rulebooks:
  - exchange: CFFEX
    title: 中国金融期货交易所 2Y/5Y/10Y/30Y 国债期货合约及交易/交割细则
    url_or_ref: http://www.cffex.com.cn/cn/30tl.html (raw_sources/exchange_rulebooks/cffex_cn_{2ts,5tf,10t,30tl}.html)
    key_clauses: 名义票面 3%、TS 200万/0.002元、TF/T 100万/0.005元、TL 100万/0.01元；可交割券剩余期限区间；转换因子与应计利息公式；最后交易日第二周五 09:30-11:30。
  - exchange: CFFEX
    title: 中国金融期货交易所风险控制管理办法
    url_or_ref: http://www.cffex.com.cn/ywgz/
    key_clauses: 最低保证金 TS 0.5%/TF 1%/T 2%/TL 3.5% 与交割月前阶梯提保、跨品种单边大边保证金优惠、单边市扩板加保与强平制度。
dossier_rel_path: asset_dossiers/futures_treasury.md
---

# 中国国债期货（`TS / TF / T / TL`）标的机理与建模必查手册

> **核心警示**：国债期货不是“波动率更低的股票”，而是**高杠杆、受 3% 名义票面与 CTD 转换因子非线性约束的利率衍生品**。忽略有效久期（`TL ~18.4y` vs `TS ~1.7y`）与绝对利率历史极低分位（2026 年末 10Y 处于 `0.35%` 历史扩张分位）而直接套用价格动量或简单风险平价，属于致命模型误设。

---

## 1. 合约物理与交易所制度规则

### 1.1 四大品种核心合约参数（经 CFFEX 官网合约表直接核验）

| 品种 | 标的期限 | 名义面值 | 最小变动价位 | 每跳盈亏 | 每日涨跌停板 | 交易所最低保证金 | 可交割国债要求（到期月首日） | 2026-12-22 实测有效久期 / 单手 DV01 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| **`TS`** | 2 年期 | **200 万元** | **0.002 元** | 40 元 | `±0.5%` | `0.5%` | 发行 `<=5年`，剩余 `1.5–2.25年` | `1.71年` / `¥351` |
| **`TF`** | 5 年期 | 100 万元 | 0.005 元 | 50 元 | `±1.2%` | `1.0%` | 发行 `<=7年`，剩余 `4–5.25年` | `4.17年` / `¥446` |
| **`T`** | 10 年期 | 100 万元 | 0.005 元 | 50 元 | `±2.0%` | `2.0%` | 发行 `<=10年`，剩余 `>=6.5年` | `6.38年` / `¥705` |
| **`TL`** | 30 年期 | 100 万元 | **0.01 元** | **100 元** | `±3.5%` | `3.5%` | 发行 `<=30年`，剩余 `>=25年`（含超长期特别国债） | **`18.44年` / `¥2,205`** |

### 1.2 交易时间、报价与交割制度关键细节
- **交易时间**：`09:30–11:30`、`13:00–15:15`（**无夜盘**；较 A 股现货晚收盘 15 分钟，常出现 `15:00–15:15` 尾盘情绪定价）；**最后交易日仅 `09:30–11:30` 半日交易**。
- **百元净价报价**：期货盘面不含应计利息，交割发票价为 $\text{InvoicePrice} = P_{\text{settle}} \times \text{CF} + \text{AI}_{\text{delivery}}$。
- **实物交割与移仓**：合约月份为最近 3 个季月（`3/6/9/12` 月），最后交易日为到期月**第二个星期五**，最后交割日为最后交易日后第 3 个交易日。自然人及未申报国债托管户（中债登/中证登）的机构**严禁持仓进入交割月**；主力通常在交割月前一个月下旬（到期前 2–3 周）切换至次季。
- **保证金优惠与阶梯提保**：中金所对国债期货跨品种双向持仓实行**单边大边保证金优惠**（大幅降低曲线交易占用），但临近交割月（前一个月下旬及交割月前 2 日）会逐级提保（如 TL 提至 5%），期货公司另行加收 1%–2%。

---

## 2. 一阶与二阶定价锚及核心驱动因素

### 2.1 一阶定价锚（决定 85%+ 收益与风险暴露）
1. **CTD 修正久期与单手 DV01（Level 因子）**：
   $$\text{DV01}_{\text{fut, CNY}} = \frac{\text{FaceValue}}{100} \cdot \frac{P_{\text{dirty, CTD}} \cdot D_{\text{mod, CTD}}}{10000 \cdot \text{CF}_{\text{CTD}}}, \qquad D_{\text{eff, fut}} = \frac{P_{\text{dirty, CTD}} \cdot D_{\text{mod, CTD}}}{P_{\text{settle}} \cdot \text{CF}_{\text{CTD}}}$$
   - 单手 `TL` 的利率敏感度（`¥2,205/bp`）是 `T`（`¥705/bp`）的 **3.13 倍**、是 `TS`（`¥351/bp`）的 **6.28 倍**；同等名义市值下，`TL` 久期是 `TS` 的 **10.8 倍**！任何股债配置、CTA 风险预算或跨期限套利若未用 `DV01` 归一，都会造成严重的隐性久期倾斜。
2. **收益率曲线斜率与曲率（Slope & Curvature）**：
   - 持有收益拆解为 $\text{TotalReturn} \approx (y_{\text{CTD}} - r_{\text{repo}}) + \text{RollDown} - D_{\text{eff}}\,\Delta y + \tfrac{1}{2} C_{\text{eff}}(\Delta y)^2$。
   - 短端（`TS`）高度锚定央行 OMO 政策利率与银行间回购资金（`DR007/R001`）；超长端（`TL`）受超长期特别国债供给节奏、险资负债久期匹配与风险偏好（股债跷跷板）主导（`rpt_9520621` 显示 2022 年以来 30Y–10Y 利差 56% 以上月份由 30Y 主导）。

### 2.2 二阶定价锚（最容易被量化模型忽视的非线性项）
1. **3% 名义票面下的 CTD 切换与负凸性（Quality & Timing Option）**：
   - 当市场利率 **高于 3%** 时，久期**最长**的可交割券最便宜（CTD）；当市场利率 **低于 3%**（中国 2023–2026 年全面常态！）时，久期**最短**的可交割券成为 CTD。
   - 在 3% 阈值附近，利率小幅上下波动即可触发 CTD 在长短券之间跳变；同时卖方持有转换期权与时机期权，使净基差 $\text{NetBasis} = \text{GrossBasis} - \text{Carry} > 0$（代表交割期权价值），导致国债期货在临界区呈现显著**负凸性**（上涨时久期变短涨得慢、下跌时久期变长跌得快）。
2. **跨季展期价差与负 Carry 失血**：
   - 当短端资金利率 `DR007` 逼近或高于 `10Y` 现券收益率（资金倒挂 / 负 Carry）时，多头展期与现券杠杆持有均面临持续负套息，市场情绪极其脆弱。
3. **跨市场与日历效应**：
   - 美债季度再融资供给冲击显著向亚洲 10Y 长端溢出（`amro_2026_ust_supply_asean3_yields`）；中国国债期货存在显著节前空头避险偏强、节后首日空头返场日内承压的日历效应（`wx_3255612153_2247488042_1`）。

---

## 3. 历史真实踩坑案例与非对称死亡陷阱

1. **2016 年末债市去杠杆与“萝卜章”跌停（`2016-10..12`）**：央行收紧短端资金叠加代持违约事件，10Y 收益率从 ~2.64% 飙升至 3.35%+，`2016-12-15` 十债 `T` 历史首次跌停（`-2%`）、五债 `TF` 跌停（`-1.2%`）。此前两年低波牛市诱导的风险平价高杠杆债券仓位在 40 天内遭受毁灭性回撤，跌停板导致止损无法成交。
2. **2022 年末银行理财净值化赎回负反馈（`2022-11..12`）**：防疫优化与地产“十六条”引爆预期反转，理财赎回迫使机构狂卖现券并用 `T/TF` 期货恐慌套保，导致期货贴水暴走、单月急跌 3%–4%，传统“股跌债涨”对冲失效。
3. **2024–2025 年超低利率区间 `TL` 的政策与跷跷板暴击**：在 30Y 收益率跌破 2.0%、有效久期高达 `~18.4` 年的背景下，2024-09-24 政策组合拳触发 `TL` 5 日急跌逾 6%（逼近跌停），2025-Q1 资金面收紧引发 `DR007` 倒挂 10Y 现券、两个月回撤近 8%。低利率区的数学本质是**收益上界受限、上行回撤无顶**的严重左偏分布。
4. **理论 CTD 推定 vs 实盘交割偏差（本地 147 合约审计）**：在 `/home/xav/project/cffex_daily_data/ctd_manifest.json` 对 147 个历史到期合约的真实交割回测中，仅用中债曲线推算的理论 CTD 全品种 Top-1 命中率仅 **42.86%**（`T` 仅 **15.22%**，虽 `TL` 达 73.33%），落入实际交割篮子命中率 **57.14%**。**结论**：理论 CTD 完全胜任久期/DV01 风控，但**严禁直接用于高精度期现基差/IRR 套利**。

---

## 4. 实盘必接字段清单（Mandatory Data Contract）

| 字段 ID | 数据内容 | 级别 | 本地状态 | 本地数据湖路径 | 核心校验列 | 口径说明与缺口警示 |
| :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| `ts_dominant_ohlcv_causal` | `TS/TF/T/TL` 因果主力连续与全合约行情 | **Mandatory** | **`live`** | `/home/xav/project/cffex_daily_data/cffex_treasury_dominant_ctd_causal.parquet` | `TradingDay, ProductID, DominantContract, SettlementPrice, Ret1D, RatioClose, RollYieldAnn, DaysToExpiry` | `2013-09-06..2026-12-22`（9,004 行），严格因果换月零前视 |
| `ts_ctd_duration_dv01` | 逐日因果 CTD 修正久期、CF、凸性与单手 DV01 | **Mandatory** | **`live`** | `/home/xav/project/cffex_daily_data/cffex_treasury_dominant_ctd_causal.parquet` | `ctd_bond_code_ib, ctd_cf, ctd_mod_duration, ctd_convexity, dv01_fut_cny, fut_eff_mod_duration, gross_basis, net_basis, implied_repo_rate` | 前缀截断因果误差 `0.0`；用于久期配权与风控合格，套利须接个券实价 |
| `ts_cgb_yield_curve` | 中债即期收益率曲线与历史因果分位数 | **Mandatory** | **`live`** | `/home/xav/project/cffex_daily_data/cgb_yield_curve_daily.parquet` | `CGB_3M, CGB_2Y, CGB_5Y, CGB_10Y, CGB_30Y, slope_10y_2y_bps, slope_30y_10y_bps, CGB_10Y_pct_expanding, CGB_30Y_pct_expanding` | `2010-01-04..2026-12-25`（4,244 行，零缺失） |
| `ts_funding_repo_rates` | 银行间资金面与无风险回购利率 | **Mandatory** | **`live`** | `/home/xav/project/macro_cross_asset_data/risk_free_rates_daily.parquet` | `DR007_fixing, R001_fixing, FR007, FDR007, GC001, SHIBOR_3M, rf_benchmark_daily` | `2010–2026`（4,237 行），度量正/负 Carry 与资金面冲击 |
| `ts_deliverable_and_actual_delivery` | CFFEX 可交割券与历史实交明细 | Recommended | **`live`** | `/home/xav/project/cffex_daily_data/cffex_deliverable_bonds.parquet` | `ProductID, InstrumentID, bond_code_ib, coupon_rate, cf_pub` (+ `cffex_actual_deliveries.parquet`) | 159 合约（1,825 行）+ 147 到期合约实交（448 行） |
| `ts_cash_bond_quote_and_repo_lending` | 银行间个券实盘成交净价与借券费率 | Recommended* | **`missing_critical`** | `MISSING_LOCALLY`（需 CFETS / 中债逐券估值接口） | `bond_code_ib, cash_clean_price_actual, chinabond_valuation_ytm, bond_lending_fee_bps` | 趋势/大类配置不阻塞；**期现基差/IRR 套利强阻塞** |

---

## 5. Regime 极端分位风控护栏建议

1. **极低收益率分位久期天花板（`TS_GR_EXTREME_LOW_YIELD`）**：当 `CGB_10Y_pct_expanding < 5%` 或 `CGB_30Y_pct_expanding < 5%`（截至 2026-12-25 分别为 `0.35%` 与 `3.32%`）时，强制将组合债券腿目标有效久期压降至常规的 **40%–60%**，优先将 `TL` 暴露降档回 `T/TF`，**严禁**因近期低波动而由风险平价自动放大名义债券杠杆。
2. **资金面倒挂负 Carry 熔断（`TS_GR_NEGATIVE_CARRY_INVERSION`）**：监控 `CGB_10Y - DR007_5d_MA`；一旦连续 3 日 `< 0bp`（短端倒挂长端），禁止新增杠杆长债多头，存量长久期头寸梯度减仓 30%–50%。
3. **3% 临界区 CTD 切换监控（`TS_GR_CTD_3PCT_CONVEXITY_ZONE`）**：当 `|ctd_ytm - 3.0%| <= 25bp` 或触发 `ctd_switch_flag` 时，曲线套利（`2*TF-T`、`3*T-TL`）及现券套保必须每日按实时 `dv01_fut_cny` 重算配比，防范负凸性跳变。
4. **交割月硬锁（`TS_GR_ROLL_AND_DELIVERY_LOCK`）**：`DaysToExpiry <= 15` 或次季 OI 超当季即启动移仓；无交割托管户账户在交割月前 5 个交易日硬禁止开新仓并强清残仓。

---

## 6. 权威溯源研报与交易所手册索引

### 6.1 Research_KB 库内核心锚定研报
- [`pdf_htsc_bond_trend_alloc_2020`] 华泰证券（2020）：《资产配置模型对债券趋势项的依赖——若利率下行趋势改变，资产配置模型是否仍有效？》—— 揭示低利率环境下债券高杠杆配置的结构性脆弱性。
- [`aqr_ilmanen_2025_yield_curves_mean_rev`] AQR（2025）：*Bond Market Focus: Yield Curves and Mean Reverting Rate Expectations* —— 百年实证拆解收益率曲线斜率的预期均值回归与时变期限溢价。
- [`rpt_9520621`] 专题研究（2026）：《30Y–10Y 国债利差：驱动因素、量化预测与未来展望》—— 拆解 30Y 特别国债供给、险资配置与 TL 上市对超长端利差的主导作用。
- [`rpt_6900301`] 华泰证券（2024）：《利率曲线预测与利率债久期轮动策略》—— 收益率曲线形态预测与动态久期配置框架。
- [`rpt_4551034`] 东证期货（2021）：《国债期货在利率风险管理中的应用》—— 套保比率（久期/因子匹配）与展期时点优化。
- [`wx_3255612153_2247488042_1`] 开源证券（2020）：《国债期货的假期效应》—— TF/T 节前空头离场与节后首日日内承压实证。
- [`amro_2026_ust_supply_asean3_yields`] AMRO（2026）：*Spillovers from U.S. Treasury Supply Shocks to ASEAN+3 Government Bond Yields* —— 美债供给冲击向 10Y 长端溢出。
- [`arxiv_2401_10722`] BNP Paribas（2024）：*Stylized Facts and Market Microstructure: German Bond Futures* —— 2Y/5Y/10Y/30Y 全期限订单簿流动性与微观结构对照。
- [`bis_2026_rmb_bond_foreign_part`] BIS（2026）：*Foreign participation in the renminbi bond market* —— 人民币债市外资与离岸/在岸国债期货基础设施演进。

### 6.2 官方交易所规则手册
- 中金所官网合约规则页：`cffex.com.cn/cn/{2ts,5tf,10t,30tl}.html`（本地已归档至 `.gitignore` 忽略目录 `raw_sources/exchange_rulebooks/`）。
- 《中国金融期货交易所国债期货合约交割细则》与《中国金融期货交易所风险控制管理办法》（`cffex.com.cn/ywgz/`）。
