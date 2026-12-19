# 全量研报策略级自动化挖掘报告（2015–2026）

> 语料来源：`/home/zack/project/reports_corpus` | SQLite 全文索引：`已启用`

## 一、严格互斥漏斗实测

| 阶段 | 篇数 | 说明 |
|---|---:|---|
| 原始总行数 (`reports_meta`) | 30,818 | 唯一 report_id = 30,817 |
| 金融工程原始总篇数 | 9,251 | 剔除显性周期 `3,004` + 隐蔽周期 `107` + 产品路演 `343` + AI评测 `52` + 短篇 `2` |
| 金融工程实质深研留存 | **5,605** | 高纯度量化方法论/因子/策略深研 |
| 非金工量化策略找回 (`投资策略/基金/宏观`) | **1,934** | 打破旧版金工类别单一封杀 |
| 保留海外学术精译 | 194 | 学海拾珠 / 西学东渐 / 海外文献 / 他山之石 |
| 有效入挖掘池总计 | **7,539** | 已抽取卡片 `7,539`（未聚类残差 `2,037`） |

## 二、正交策略原型聚簇与 Wave 2–4 门控重排

| Wave | 原型 ID | 方向 | 策略原型名称 | 研报数(券商数) | 数据就绪度 | 仓库现状 | 代表锚点 (`doc_id`) |
|---|---|---|---|---:|---|---|---|
| Wave 2 | `D01_IND_MULTIDIM_ROTATION` | D01 | 多维行业轮动（景气度/资金流/热度之外/变盘指数/图谱） | 747 (64) | `LIVE_READY` | UNMINED_GAP | `8576557`(海通证券)、`9410758`(中信证券)、`8567621`(广发证券) |
| Wave 2 | `D01_SMARTBETA_DIVIDEND_TECH_THEME` | D01 | 红利低波+成长双轮、科创板20cm、概念主题与治理ESG选股 | 435 (60) | `LIVE_READY` | UNMINED_GAP | `8919682`(N/A)、`8522245`(国泰海通证券)、`8349073`(兴业证券经济) |
| Wave 2 | `D01_STYLE_MICROCAP_ROTATION` | D01 | 微盘双维择时、创业板/红利拥挤度与成长价值微观轮动 | 228 (45) | `LIVE_READY` | UNMINED_GAP | `8320111`(N/A)、`9178818`(华福证券)、`9453893`(N/A) |
| Wave 2 | `D01_AI_RL_DL_EXEC_ENGINE` | D01 | AI时空序列/深度学习/RL择时与双CVaR/冲击成本引擎 | 211 (53) | `LIVE_READY` | UNMINED_GAP | `9516662`(广发证券发展)、`9244542`(东吴证券研究)、`9534135`(中国银河证券) |
| Wave 2 | `D01_BEHAVIOR_VOLMANAGED_CALENDAR` | D01 | 波动率管理组合、凸显理论/CGO筹码与日历季节性轮动 | 199 (31) | `LIVE_READY` | UNMINED_GAP | `9246002`(兴业证券经济)、`8423531`(太平洋证券股)、`9347826`(兴业证券研究) |
| Wave 2 | `D01_TECH_BREAKOUT_MORPHOLOGY` | D01 | 系统化平台突破、均线发散与形态学右侧顺势组合 | 137 (35) | `LIVE_READY` | UNMINED_GAP | `8543977`(东吴证券研究)、`8887412`(华福证券)、`9319811`(N/A) |
| Wave 2 | `D12_FUND_HOLDING_CROWDING_EQUITY` | D12 | 公募重仓偏离基准、基金共持溢出与科技抱团缩圈选股 | 113 (38) | `LIVE_READY` | UNMINED_GAP | `9328263`(兴业证券)、`8758017`(N/A)、`8373399`(国联民生证券) |
| Wave 2 | `D01_TIMING_DRAGON_TIGER_FLOW` | D01 | 龙虎榜机构/游资席位与主动资金流大盘择时 | 74 (12) | `LIVE_READY` | UNMINED_GAP | `8596896`(中信建投证券)、`9028579`(中信建投)、`5964380`(N/A) |
| Wave 2 | `D09_MACRO_COMMODITY_EQUITY_GOLD` | D09 | 商品价格跨A股行业映射与黄金/美债单品择时 | 61 (14) | `LIVE_READY` | UNMINED_GAP | `9347839`(N/A)、`9377627`(N/A)、`9333884`(N/A) |
| Wave 2 | `D01_TIMING_VMD_SIGNAL_PROCESS` | D01 | 因果VMD-HHT、RSRS、扩散指数与LPPL泡沫预警择时 | 34 (16) | `LIVE_READY` | UNMINED_GAP | `8782349`(N/A)、`9130626`(N/A)、`8353752`(兴业证券经济) |
| Wave 2 | `D01_FUND_MASTER_MOAT_DISTRESSED` | D01 | 基本面大师CANSLIM/护城河、困境反转与财务信用排雷 | 33 (17) | `LIVE_READY` | UNMINED_GAP | `9149569`(N/A)、`9497383`(国联民生证券)、`9450984`(N/A) |
| Wave 2 | `D02_EV_PREDISCLOSURE_CALENDAR` | D02 | 财报预披露日历时间差、定期财报事件与PEAD漂移 | 30 (11) | `LIVE_READY` | UNMINED_GAP | `6440090`(华安证券)、`6019327`(东方证券)、`6322657`(海通证券) |
| Wave 2 | `D01_NETWORK_SPILLOVER_SIMILARITY` | D01 | 6维股票关联溢出（行业市值/共持/供应链）与相似历史行情 | 28 (15) | `LIVE_READY` | UNMINED_GAP | `9350261`(兴业证券经济)、`8738730`(东方证券研究)、`9133973`(兴业证券经济) |
| Wave 2 | `D02_EV_SPO_MA_INCENTIVE_SUBNEW` | D02 | 并购重组、预案定增破发、高管增持、次新股与高送转/分红事件 | 111 (29) | `LIVE_READY` | PARTIAL (EquityIncentive/ESOP W1; SPO/M&A/SubNew unused) | `9275439`(华福证券)、`8597892`(国信证券经济)、`9515637`(华创证券) |
| Wave 2 | `D01_TIMING_CORR_NET_SPECTRUM` | D01 | 个股收益相关网络谱特征双轨择时（风险闸口+机会） | 3 (3) | `LIVE_READY` | UNMINED_GAP | `9341501`(华安证券研究)、`6163381`(华安证券)、`3982704`(广发证券) |
| Wave 2 | `D01_TRAD_ALPHA_FACTORS` | D01 | 截面多因子选股与指增扩展因子（基本面/量价混合） | 779 (90) | `LIVE_READY` | ACTIVE_CORE (Core-300/Core-1000/Trinity-1000) | `8321411`(东吴证券研究)、`9283294`(N/A)、`9283310`(国信证券) |
| Wave 2 | `D11_L3_MBO_INTRADAY_ALPHA` | D11 | 逐笔MBO/L2订单簿微结构、集合竞价直买与打板/分歧低吸 | 46 (19) | `LIVE_READY` | ACTIVE_CORE (Factor-LU + Track A/B 3 capsules) | `8898676`(广发证券)、`8358222`(华泰研究（金)、`8526253`(华安证券) |
| Wave 3 | `D02_EV_ANALYST_SURPRISE` | D02 | 分析师一致预期偏离、业绩预告与盈利修正专题 | 139 (38) | `ETL_FIX` | UNMINED_GAP | `9306704`(国金证券研究)、`9275389`(N/A)、`9319622`(中信建投证券) |
| Wave 3 | `D03_CBOND_TIERED_FACTOR` | D03 | 可转债分类型多因子与动态双低排雷 | 130 (29) | `NEED_NEW_DATA` | UNMINED_GAP | `9163878`(华福证券)、`8943759`(国泰海通证券)、`9461109`(N/A) |
| Wave 3 | `D01_TIMING_MARGIN_CSFC` | D01 | 全市场两融账户、维持担保比例与融资行为极端择时 | 104 (26) | `NEED_NEW_DATA` | UNMINED_GAP | `9272844`(广发证券)、`8437788`(中信建投证券)、`6077774`(中银国际证券) |
| Wave 3 | `D08_RATES_TIMING_CURVE` | D08 | 利率债资金面/机构行为/宏观择时与国债期货曲线套利 | 81 (23) | `NEED_NEW_DATA` | UNMINED_GAP | `8916820`(N/A)、`8995000`(N/A)、`9520621`(N/A) |
| Wave 3 | `D04_ETF_BOND_ARB_PCF` | D04 | 场内债券ETF升贴水套利与主动ETF每日PCF穿透 | 79 (30) | `NEED_NEW_DATA` | UNMINED_GAP | `8771335`(国泰海通证券)、`9423114`(中国银河证券)、`8452391`(兴业证券) |
| Wave 3 | `D06_IDX_FUT_BASIS_SENTIMENT` | D06 | 股指期货深贴水、跨品种配对与情绪套保择时 | 60 (17) | `NEED_NEW_DATA` | UNMINED_GAP | `8896010`(中信建投)、`6501176`(民生证券)、`6552123`(湘财证券) |
| Wave 3 | `D05_CTA_INVENTORY_FUNDAMENTAL` | D05 | 商品CTA库存/仓单与产业链利润基差 | 44 (19) | `ETL_FIX` | SIBLING_REPO (Futures/ 20-asset base) | `8985899`(东吴证券)、`8298642`(湘财证券)、`6251924`(华泰证券) |
| Wave 3 | `D05_CTA_SEAT_MICRO_TREND` | D05 | 期货会员持仓席位拥挤度、高频CPV与自适应趋势CTA | 42 (15) | `ETL_FIX` | SIBLING_REPO (Futures/ 17 capsules) | `9164953`(兴业证券经济)、`8554358`(中信建投证券)、`6919225`(湘财证券) |
| Wave 3 | `D03_CBOND_CLAUSE_PRICING_REGIME` | D03 | 可转债下修/强赎条款博弈、NN定价残差与状态轮动 | 12 (7) | `NEED_NEW_DATA` | UNMINED_GAP | `9271932`(兴业证券经济)、`8652605`(天风证券研究)、`8203916`(广发证券) |
| Wave 3 | `D04_ETF_ROTATION_INTRADAY` | D04 | 场内ETF时点动量聚类轮动与原生T+0日内突破 | 107 (25) | `NEED_NEW_DATA` | REWORK_QUEUE (REWORK_02 / PEND_04) | `8305226`(金融街证券)、`9283292`(国信证券)、`9418774`(海通国际证券) |
| Wave 4 | `D12_FOF_FIXED_INCOME_PLUS` | D12 | 主动FOF/私募FOF选基与量化固收+资产组合架构 | 560 (65) | `NEED_NEW_DATA` | UNMINED_GAP | `9121110`(广发证券)、`8536465`(N/A)、`9296550`(N/A) |
| Wave 4 | `D09_MACRO_ALLWEATHER_CLOCK` | D09 | 四维宏观周期Clock、双层ERC全天候与EPO尾部控险 | 492 (61) | `NEED_NEW_DATA` | UNMINED_GAP | `9458261`(中信建投)、`8414546`(N/A)、`9527704`(N/A) |
| Wave 4 | `D10_HK_STANDALONE_CROSS` | D10 | 港股多因子/红利成长哑铃与北向托管机构拆分 | 184 (43) | `NEED_NEW_DATA` | UNMINED_GAP | `9461862`(N/A)、`9471615`(N/A)、`8335003`(N/A) |
| Wave 4 | `D07_OPT_SURFACE_SYNTH_SKEW` | D07 | 期权隐波曲面套利、合成多空替代与IV/情绪择时 | 130 (26) | `NEED_NEW_DATA` | UNMINED_GAP | `8512586`(华泰研究（金)、`8782438`(华泰研究（金)、`6676285`(民生证券) |
| Wave 4 | `D01_AI_NLPTEXT_IR_FILINGS` | D01 | 公告贝叶斯、年报MD&A冲突、附注拆解与互动易/舆情NLP | 49 (20) | `NEED_NEW_DATA` | UNMINED_GAP | `8671598`(江海证券研究)、`8697380`(中国银河证券)、`8945110`(国金证券研究) |
| Wave 4 | `D07_OPT_VRP_COVERED` | D07 | 期权波动率风险溢价(VRP)卖方与备兑增强 | 20 (9) | `NEED_NEW_DATA` | UNMINED_GAP | `6436787`(N/A)、`6691137`(湘财证券)、`5572278`(信达证券) |
