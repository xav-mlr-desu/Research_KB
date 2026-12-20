# GitHub 与海外开源量化研报/论文精选与落地全景索引（2026）

> **生成日期**：2026-12-20  
> **来源范围**：16 个已浅克隆 GitHub 仓库（记录于 [github_sources_manifest.jsonl](../catalog/github_sources_manifest.jsonl)）+ 20 篇已校验开放获取 arXiv PDF（原件统一落盘于 `.gitignore` 忽略目录 `raw_sources/github/`，共 615 份 PDF、101 个 Notebook）。  
> **本次入库成果**：Wave G1–G5 合计新增 **77 篇 Tier-1 代码/图表核验精读** + **380 张核验因子/算子/模型卡**；连同原有 83 篇精读（81 篇开源证券微信 + 2 篇华泰期货 PDF）与 316 张因子卡，全库升至 **160 篇 Tier-1 精读、696 张精读因子卡**。  
> **arXiv PDF 清零**：已下载的 **20/20 篇**开放获取 arXiv 论文 PDF 已 **100% 完成 Tier-1 精读**。  
> **防风控背景**：微信 `appmsgpublish` 处于 48–72 小时冷却期（静默至 2026-12-22 晚），本轮全部数据均来自公开 GitHub 仓库与 arXiv 官方开放资源，零触碰微信接口。

---

## 一、全量数据源清单与核验审计（16 仓库 + 20 篇 arXiv PDF）

### 1.1 Track A：期货 CTA / HFT 限价订单簿 / 最优做市
| 仓库 | Commit | 文件数 | PDF / Notebook | 入库状态与说明 |
| :--- | :---: | ---: | :---: | :--- |
| `CTA-Quant-Papers` | `0c30ae8` | 103 | 100 / 0 | 已精读 5 篇真品（经 `pdftotext` 首页核验，**拦截多篇文件名错标 PDF**，如 `23_Time_Series_Momentum`、`25_Value_Momentum`、`37_`、`53_`、`57_`）；其余真品保留在待办池 |
| `skill-futures-cta-alpha` | `a9c1fed` | 23 | 0 / 0 | 已全量精读 7 大类 **22 个** 商品期货 CTA 因子（含 Newey-West HAC 显著性警示） |
| `vnpy-cpv-cta` | `358bd4a` | 8 | 4 / 0 | 已精读仓库代码与附带的 4 份**东吴证券**原版 PDF（股票版 + CTA 1.0/2.0/3.0 测谎机） |
| `MTH9879-Market-Microstructure-Models` | `b64e006` | 66 | 2 / 31 | 已解析 `HW01–HW10` 全部源码/Notebook 与 R 脚本，产出 11 张微观结构与执行模型卡 |
| `High-Frequency` | `d5047fc` | 12 | 0 / 0 | 已审计 A 股十档 3s L2 代码与结果图（缺失原始 `.pkl` 数据，回测指标标 `未报告`） |
| `hft_papers` | `f7f543c` | 10 | 0 / 0 | 作为论文索引源，已配合 arXiv 官方 Atom API 精确核验并下载 8 篇开放 HFT/LOB/RL PDF |

### 1.2 Track B：国内非开源券商金工研报原件与代码复现
| 仓库 | Commit | 文件数 | PDF / Notebook | 入库状态与说明 |
| :--- | :---: | ---: | :---: | :--- |
| `SellSide-Multifactor-Replication` | `494ddfc` | 773 | 35 / 0 | 已精读 **15/15 方正证券（曹春晓）高频量价因子**（含 3 项 ⚠️ 部分复现警示）；6 类华泰大类因子复现保留在待办池（clone 使用 `--filter=blob:limit=15m`） |
| `Huatai-AlphaNet` | `fd7875b` | 8 | 1 / 4 | 已联合原版 PDF（`ai32`）逐行审计社区复现 4 处缺陷 |
| `huatai-finengi-report` | `cbbd4dd` | 186 | 186 / 0 | 已精读 5 篇核心（AI32/AI34/AI26/AI42/CTA 风险平价，3 篇动态去重升级历史 `rpt_*`）；其余 181 份经典报告保留在待办池 |
| `Quant-Report` | `d02e461` | 191 | 182 / 0 | 已精读 4 篇经典（海通高频 59/64/69 + 光大 K 线最短路径 07，2 篇动态去重升级历史 `rpt_*`）；其余 178 份保留在待办池 |
| `QuantsPlaybook` | `3906182` | 2,184 | 83 / 65 | 已精读 5 大非开源专题（光大 RSRS、中金 QRS、广发 LLT、STR 凸显、CYQ 筹码；clone 使用 `--filter=blob:limit=15m`）；其余百余专题保留在待办池 |

### 1.3 Track C：海外系统化交易 / AI-LLM 挖因子 / 稀疏因子建模
| 仓库 | Commit | 文件数 | PDF / Notebook | 入库状态与说明 |
| :--- | :---: | ---: | :---: | :--- |
| `factorlasso` | `ddd1ebe` | 359 | 0 / 0 | 已基于源码与文档完成 HCGL/FCGL/UniLasso/Cooperative LASSO/残差球性检验精读 |
| `Awesome-LLM-Quantitative-Trading-Papers` | `4ff669d` | 4 | 0 / 0 | 作为 LLM 量化论文索引源，已下载并核验 `RD-Agent-Quant`/`FactorMiner`/`QuantaAlpha`/`Alpha-R1`/`QuantHarness` 等 PDF |
| `awesome-quant-ai` | `8b8ad2e` | 36 | 2 / 1 | 作为 AI 量化论文索引源，已下载 `Kronos`/`DL StatArb`/`Deep Hedging`/`CAST` 等 PDF |
| `awesome-systematic-trading` | `1178398` | 72 | 0 / 0 | 策略与回测索引源（待办池） |
| `awesome-quant` | `c285428` | 53 | 0 / 0 | 量化工具/文献母索引（待办池） |

### 1.4 关键质量勘误与代码审计警示（避免下游踩坑）
1. **PDF 错标拦截**：`CTA-Quant-Papers` 中多份文件名为经典 NBER 论文，实际正文为无关论文；`QuantsPlaybook` 中 `QRS择时信号` 实为**中金公司**（非国盛证券），`LLT` 原报告实际日期为 `2013-07-26`（非 `20170303`），`STR` 文件夹将方正误标为“方大证券”。
2. **开源复现代码缺陷审计**：
   - `Huatai-AlphaNet`：`ts_decaylinear` 权重反置、`ts_corr` 未除 `d-1`、标签误取单日收益、回测漏标准化且取负号；
   - `QuantsPlaybook/STR`：`scr/core.py` `calc_weight()` 误用 `axis=1` 截面排名，违背 Cosemans & Frehen (2021) 时序排名定义；
   - `QuantsPlaybook/筹码`：`calc_uniform_pdf` 误传 `loc=close`、`get_ckdw` 用 `idxmin/idxmax`、`turn_coeff` 用 `high` 列；
   - `vnpy-cpv-cta`：`bar.volume` 累计/增量不匹配、未初始化 `entry_price`、死参数 `mean_standard`；
   - `SellSide-Multifactor-Replication`：主回测未做行业/市值中性化；`协同效应` 成交量协同符号相反、`激流勇进` 多空失效、`暗流涌动` 流动性弹性失效；
   - `High-Frequency`：`analysis_unit.py` 第 73 行 `bidV` 索引 Bug，且回测用 `close` 替代 `askP1/bidP1`。

### 1.5 `raw_sources/github/` 剩余高价值待办池（Backlog）
- **已下载 arXiv PDF**：**0 篇剩余**（20/20 全部完成 Tier-1 精读！）。
- **已克隆精选 PDF/Notebook（可继续拓展下一波）**：`huatai-finengi-report` 其余 170+ 篇（人工智能 41/43/45、周期/基本面选股/多因子 1–13 系列）；`Quant-Report` Barra 01–08 系列与光大证券多因子 10/12/17/26/31/36；`QuantsPlaybook` 的 `C-择时类`（扩散指标/情绪指数/小波/Trader-Company）与 `B-因子构建类`（上下影线/纯粹波动率/买卖压力/隔夜网络）；`CTA-Quant-Papers` 中已核验未读真品（如 `47_Introduction_Risk_Parity_Budgeting_Roncalli2014.pdf`、`06_Enhanced_Momentum_Transformers_Mason2024.pdf` 等）。

---

## 二、Wave G1–G3 全量新增 Tier-1 精读总览（42 篇 / 223 卡）

| `doc_id` | 日期 | 机构 | 区域 | 输入频率 | 因子卡 | 历史 `rpt_*` 合并 | 标题 |
| :--- | :---: | :--- | :---: | :---: | ---: | :---: | :--- |
| `gh_repro_cta_alpha_22factors` | 2026-08-06 | `quantskills` | `cn_onshore` | `daily` | 22 | — | skill-futures-cta-alpha：中国商品期货 CTA 22 因子库与实证方向校准 |
| `gh_repro_dwzq_cpv_cta` | 2025-03-07 | `东吴证券` | `cn_onshore` | `intraday_1m` | 11 | — | 东吴证券 CPV 因子期货版系列（1.0/2.0/3.0）与 vnpy-cpv-cta 开源复现核验 |
| `paper_nber_19325_carry` | 2013-08-01 | `Chicago_AQR_CBS` | `us_global` | `monthly_quarterly` | 5 | `NBER:w19325` | Carry |
| `paper_nber_13249_comm_fundamentals` | 2007-07-01 | `Wharton_Yale` | `us_global` | `monthly_quarterly` | 5 | `NBER:w13249` | The Fundamentals of Commodity Futures Returns |
| `paper_hong_yogo_2012_oi` | 2012-06-28 | `Princeton_Fed` | `us_global` | `monthly_quarterly` | 5 | `NBER:w16712` | What Does Futures Market Interest Tell Us about the Macroeconomy and Asset Prices? |
| `arxiv_2201_06635` | 2022-01-17 | `Valeyre_Research` | `us_global` | `daily` | 4 | `arXiv:2201.06635` | Optimal trend following portfolios |
| `paper_cn_ferrous_spillover_2022` | 2022-06-30 | `USST_China` | `cn_onshore` | `daily` | 4 | — | Unique Futures in China: Volatility Spillover Effects of Ferrous Metal Futures |
| `gh_mth9879_microstructure` | 2018-05-10 | `Baruch_MFE` | `us_global` | `tick_l3` | 11 | — | MTH9879 市场微观结构模型全集（Baruch MFE） |
| `gh_l2_high_frequency` | 2024-05-20 | `yudai_il_HF` | `cn_onshore` | `snapshot_3s` | 5 | — | 基于 A 股 Level-2 十档限价订单簿的盘口失衡、买卖压力与回归实证研究 |
| `arxiv_1011_6402` | 2011-04-13 | `Columbia_Cornell` | `us_global` | `snapshot_500ms` | 4 | `arXiv:1011.6402v3` | The price impact of order book events |
| `arxiv_1907_06230` | 2019-10-26 | `Oxford_Man` | `us_global` | `tick_l3` | 4 | `arXiv:1907.06230v2` | Multi-Level Order-Flow Imbalance in a Limit Order Book |
| `arxiv_2112_13213` | 2023-06-13 | `Oxford_Man` | `us_global` | `intraday_1m` | 4 | `arXiv:2112.13213v4` | Cross-Impact of Order Flow Imbalance in Equity Markets |
| `arxiv_1105_3115` | 2012-08-03 | `Paris_Dauphine_CA` | `us_global` | `tick_l3` | 4 | `arXiv:1105.3115v5` | Dealing with the Inventory Risk: A solution to the market making problem |
| `arxiv_1808_03668` | 2020-01-23 | `Oxford_Man` | `us_global` | `tick_l3` | 4 | `arXiv:1808.03668v6` | DeepLOB: Deep Convolutional Neural Networks for Limit Order Books |
| `gh_fz_hf_group1_tide_venture_coin` | 2022-08-04 | `方正证券` | `cn_onshore` | `intraday_1m` | 7 | — | 方正高频量价复现（一）：适度冒险、完整潮汐、勇攀高峰、球队硬币、云开雾散 |
| `gh_fz_hf_group2_moth_boat_flower_wait_game` | 2023-11-29 | `方正证券` | `cn_onshore` | `intraday_1m` | 6 | — | 方正高频量价复现（二）：飞蛾扑火、水中行舟、花隐林间、待著而救、多空博弈 |
| `gh_fz_hf_group3_synergy_equal_surge_under_drop` | 2025-12-17 | `方正证券` | `cn_onshore` | `intraday_1m` | 7 | — | 方正高频量价复现（三）：协同效应、一视同仁、激流勇进、暗流涌动、滴水穿石 |
| `pdf_htsc_ai32_alphanet_v1` | 2020-06-14 | `华泰证券` | `cn_onshore` | `daily` | 5 | `4263797` | AlphaNet：因子挖掘神经网络（人工智能 32） |
| `pdf_htsc_ai34_alphanet_v2` | 2020-08-24 | `华泰证券` | `cn_onshore` | `daily` | 4 | `4315999` | 再探 AlphaNet：结构和特征优化（人工智能 34） |
| `pdf_htsc_ai26_gp_cta` | 2019-11-25 | `华泰证券` | `cn_onshore` | `intraday_1m` | 5 | `4026117` | 遗传规划在 CTA 信号挖掘中的应用（人工智能 26） |
| `pdf_htsc_ai42_gnn_qlib` | 2021-02-21 | `华泰证券` | `cn_onshore` | `daily` | 4 | — | 图神经网络选股与 Qlib 实践（人工智能 42） |
| `pdf_htsc_cta_risk_parity` | 2020-07-20 | `华泰证券` | `cn_onshore` | `daily` | 4 | — | 基于风险平价的 CTA 组合策略 |
| `gh_qp_ebscn_rsrs` | 2019-11-17 | `光大证券` | `cn_onshore` | `daily` | 5 | — | RSRS 阻力支撑相对强度市场择时与回顾改进 |
| `gh_qp_gszq_qrs` | 2021-01-21 | `中金公司` | `cn_onshore` | `daily` | 4 | — | QRS 指标拆解、归一化与动态阈值择时 |
| `gh_qp_gfzq_llt` | 2013-07-26 | `广发证券` | `cn_onshore` | `daily` | 4 | — | 低延迟趋势线（LLT）与交易性择时 |
| `gh_qp_str_salience` | 2023-03-23 | `广发/招商/方正` | `cn_onshore` | `daily` | 4 | — | 凸显理论因子全景：STR、STV/STT2 与“草木皆兵” |
| `gh_qp_chip_distribution` | 2023-04-12 | `广发证券` | `cn_onshore` | `daily` | 5 | — | 筹码分布（CYQ）与换手率半衰期衰减筹码因子（CGO） |
| `pdf_htsec_hf69_reality_illusion` | 2020-07-30 | `海通证券` | `cn_onshore` | `tick_l3` | 6 | `4295517` | 选股因子系列（六十九）：高频因子的现实与幻想 |
| `pdf_htsec_hf64_ml_lowfreq` | 2020-04-24 | `海通证券` | `cn_onshore` | `tick_l3` | 6 | — | 选股因子系列（六十四）：高频数据低频化应用 |
| `pdf_htsec_hf59_tick_review` | 2020-02-23 | `海通证券` | `cn_onshore` | `tick_l3` | 6 | — | 选股因子系列（五十九）：逐笔成交高频因子梳理 |
| `pdf_ebscn_mf07_kline_illiq` | 2017-11-22 | `光大证券` | `cn_onshore` | `intraday_multi_min` | 4 | `3987196` | 多因子系列（七）：K 线最短路径非流动性因子 |
| `arxiv_1904_04912` | 2020-09-27 | `Oxford_Man` | `us_global` | `daily` | 4 | `arXiv:1904.04912` | Enhancing Time Series Momentum Using Deep Neural Networks |
| `arxiv_2112_08534` | 2022-11-22 | `Oxford_Man` | `us_global` | `daily` | 4 | `arXiv:2112.08534` | Trading with the Momentum Transformer |
| `arxiv_2601_05975` | 2026-01-09 | `Oxford_Man` | `us_global` | `daily` | 5 | `arXiv:2601.05975` | DeePM: Regime-Robust Deep Learning for Systematic Macro PM |
| `arxiv_2106_04028` | 2022-09-25 | `Stanford_MS&E` | `us_global` | `daily` | 4 | `arXiv:2106.04028` | Deep Learning Statistical Arbitrage |
| `gh_factorlasso_sepp_2026` | 2026-12-19 | `ArturSepp_Quant` | `us_global` | `monthly_quarterly` | 4 | `SSRN:6785958` | factorlasso: Sparse Multi-Output Regression & Covariance Assembly |
| `arxiv_2306_12964` | 2023-05-25 | `ICT_CAS` | `cn_onshore` | `daily` | 4 | `arXiv:2306.12964` | AlphaGen: Synergistic Formulaic Alpha Collections via RL |
| `arxiv_2505_15155` | 2025-09-25 | `CMU_MSRA` | `cn_onshore` | `daily` | 4 | `arXiv:2505.15155` | R&D-Agent-Quant: Multi-Agent Factor & Model Co-Optimization |
| `arxiv_2602_14670` | 2026-08-19 | `Tsinghua_Univ` | `cn_onshore` | `intraday_multi_min` | 5 | `arXiv:2602.14670` | FactorMiner: Self-Evolving Agent with Experience Memory |
| `arxiv_2602_07085` | 2026-12-13 | `SUFE` | `cn_onshore` | `daily` | 4 | `arXiv:2602.07085` | QuantaAlpha: Evolutionary LLM-Driven Alpha Mining |
| `arxiv_2508_02739` | 2025-08-02 | `Tsinghua_Kronos` | `us_global` | `intraday_multi_min` | 4 | `arXiv:2508.02739` | Kronos: Foundation Model for Financial K-lines |
| `arxiv_2509_09995` | 2026-07-27 | `Stony_Brook_Univ` | `us_global` | `intraday_multi_min` | 3 | `arXiv:2509.09995` | QuantHarness: Price-Driven Multi-Agent LLMs for HFT |

---

## 二（续）、Wave G4–G5 新增 Tier-1 精读总览（35 篇 / 157 卡）

### Wave G4：海外待办池清零（16 篇 / 66 卡，commit `81a9c25`）
| `doc_id` | 日期 | 机构 | 区域 | 因子卡 | 标题 / 核验要点 |
| :--- | :---: | :--- | :---: | ---: | :--- |
| `arxiv_0904_0900` | 2009-04-06 | `CFM_Paris` | `us_global` | 4 | Eisler-Bouchaud-Kockelkoren 限价/市价/撤单事件冲击分解 |
| `arxiv_2402_12049` | 2024-02-20 | `SNS_Pisa` | `us_global` | 4 | Macrì-Lillo 时变流动性下的 RL 最优执行 |
| `arxiv_1802_03042` | 2018-02-08 | `JPMorgan_ETH` | `us_global` | 4 | Deep Hedging 经典奠基（交易成本下衍生品强化学习对冲） |
| `arxiv_2402_13326` | 2024-02-22 | `Concordia_Univ` | `us_global` | 4 | Deep Hedging with Market Impact（市场冲击下深度对冲） |
| `arxiv_2105_13727` | 2021-12-20 | `Oxford_Man` | `us_global` | 4 | Slow Momentum with Fast Reversion（变点检测 CPD + DMN） |
| `arxiv_2308_11294` | 2023-08-22 | `Oxford_Man` | `us_global` | 5 | Network Momentum across Asset Classes（跨资产图网络动量） |
| `arxiv_1610_08818` | 2016-10-27 | `CFM_Paris` | `us_global` | 4 | Agnostic Risk Parity（协方差白化风险平价） |
| `paper_aqr_2013_managed_futures` | 2013-07-01 | `AQR_Capital` | `us_global` | 4 | Demystifying Managed Futures（百年 CTA 趋势危机 Alpha） |
| `arxiv_2306_13661` | 2023-06-08 | `SUTD_Singapore` | `us_global` | 4 | MLT-TSMOM 多任务学习（**附 QuantsPlaybook 代码 10 项 Bug 审计，含 21 日泄漏**） |
| `arxiv_2308_00016` | 2025-09-20 | `HKUST` | `cross_border` | 4 | Alpha-GPT 人机交互挖因子 |
| `arxiv_2511_18850` | 2026-07-11 | `HKU_GIM` | `cross_border` | 5 | CogAlpha 代码进化挖因子（原文 Listings 5 因子直提） |
| `arxiv_2512_23515` | 2026-09-07 | `Finstep_SJTU` | `cross_border` | 4 | Alpha-R1 RL 语义门控筛选（标注 DSR<0.95 审慎提示） |
| `arxiv_2609_14205` | 2026-09-13 | `Univ_Sydney` | `us_global` | 4 | CAST 跨资产 Kalman 滤波 + MPC 回撤控制（无摩擦回测口径） |
| `paper_nber_10595_comm_facts` | 2006-03-01 | `Wharton_Yale` | `us_global` | 4 | Gorton-Rouwenhorst《商品期货的事实与幻想》（NBER 10595） |
| `arxiv_2303_16532` | 2023-12-19 | `SWUFE` | `cn_onshore` | 4 | Graph Portfolio 高频异构持续图网络（46 商品 + 3 股指期货） |
| `arxiv_2503_21422` | 2025-03-27 | `HKUST` | `us_global` | 4 | From Deep Learning to LLMs：量化 AI 综述（186 篇参考文献） |

### Wave G5：国内头部券商经典待办池（19 篇 / 91 卡）
| `doc_id` | 日期 | 机构 | 因子卡 | 历史 `rpt_*` 合并 | 标题 |
| :--- | :---: | :--- | ---: | :---: | :--- |
| `pdf_htsc_ai21_gp_stock` | 2019-06-10 | `华泰证券` | 5 | `3779864` | 人工智能 21：基于遗传规划的选股因子挖掘 |
| `pdf_htsc_ai23_gp_stock_v2` | 2019-08-07 | `华泰证券` | 5 | `3865851` | 人工智能 23：再探基于遗传规划的选股因子挖掘 |
| `pdf_htsc_ai39_weekly_opt` | 2020-12-21 | `华泰证券` | 3 | `4403046` | 人工智能 39：周频量价选股模型的组合优化实证 |
| `pdf_htsc_mf12_risk_model` | 2019-06-12 | `华泰证券` | 4 | `3782010` | 多因子 12：桑土之防——结构化多因子风险模型 |
| `pdf_htsc_ind12_crowding` | 2020-02-09 | `华泰证券` | 5 | `4155000` | 行业轮动 12：拥挤度指标在行业配置中的应用 |
| `pdf_htsec_hf46_intraday_vol` | 2019-04-16 | `海通证券` | 6 | `3709178` | 选股因子 46：日内分时成交中的玄机（纠正机构错标） |
| `pdf_htsec_hf49_dip_support` | 2019-06-17 | `海通证券` | 5 | `3784278` | 选股因子 49：当下跌遇到托底（纠正机构错标） |
| `pdf_htsec_hf56_order_alpha` | 2019-11-07 | `海通证券` | 5 | `3971861` | 选股因子 56：买卖单数据中的 Alpha（纠正机构错标） |
| `pdf_htsec_hf58_informed_flow` | 2020-02-14 | `海通证券` | 5 | `4161524` | 选股因子 58：知情交易与主买主卖（纠正机构错标） |
| `pdf_ebscn_mf13_portfolio_opt` | 2018-08-05 | `光大证券` | 4 | — | 多因子 13：组合优化算法探析及指数增强实证 |
| `pdf_ebscn_mf24_short_cycle` | 2019-08-04 | `光大证券` | 5 | — | 多因子 24：短周期因子的挖掘与组合构建（含全部 17 个 GP 公式） |
| `pdf_ebscn_mf35_hier_ind_enh` | 2020-07-03 | `光大证券` | 4 | `4275476` | 多因子 35：分层优化体系，融合行业轮动的指数增强模型 |
| `pdf_ctsec_spark05_idio_mom` | 2019-05-21 | `财通证券` | 4 | — | 星火 05：源于动量，超越动量——特质动量因子全解析 |
| `pdf_ctsec_spark09_hf_idio_skew` | 2019-12-10 | `财通证券` | 4 | — | 星火 09：高频特质偏度因子全解析（跳跃 vs 崩盘） |
| `gh_qp_hht_timing` | 2024-12-09 | `招商证券` | 4 | — | 改进 HHT/VMD 模型与分类算法择时 |
| `gh_qp_cvix_options_vol` | 2018-07-07 | `东北证券` | 4 | — | C-VIX 中国版 VIX 与偏度 SKEW 编制及期权波动率择时 |
| `gh_qp_zszq_de_opt` | 2019-10-18 | `浙商证券` | 3 | — | 差分进化（DE）算法在 MD/CVaR 组合优化与偏债 FOF 中的应用 |
| `gh_qp_xbzq_rrg_etf` | 2026-05-25 | `西部证券` | 4 | — | 相对旋转图（RRG）扩散指标与 ETF 行业轮动增强 |
| `gh_htsc_6cat_daily_repro` | 2019-10-15 | `华泰证券` | 12 | — | 华泰 6 大类日频因子（67 列）独立复现合集（估值/动量/换手/波动/技术/分位） |

---

## 三、按三大下游项目拆分的 P0 / P1 落地实施清单

### 3.1 `Futures`（商品 / 股指 / 国债期货 CTA）
- **P0 — 可直接用于日频 / 1 分钟频 CTA**：
  1. `gh_repro_cta_alpha_22factors`：优先接入有样本证据且通过 HAC 检验的子集（基差/展期、持仓变动、截面动量等）；对未测的 9 个仓单/席位/库存因子补做国内期货 OOS 检验。
  2. `paper_nber_19325_carry` + `paper_nber_13249_comm_fundamentals` + `paper_hong_yogo_2012_oi`：构造「期限结构 Carry + 去前视库存（严禁双边 HP 滤波）+ 持仓量变化」三柱基本面-仓位底仓。
  3. `gh_repro_dwzq_cpv_cta`：东吴 CPV 1.0/2.0/3.0“退谷还峰” T+0/T+1 拆解（修复 `bar.volume` 增量口径后再回测）。
  4. `pdf_htsc_ai26_gp_cta` + `pdf_htsc_cta_risk_parity`：1 分钟 GP 信号挖掘与多策略逆波动率风险预算配置。
  5. `gh_qp_ebscn_rsrs` / `gh_qp_gszq_qrs` / `gh_qp_gfzq_llt`：直接迁移至股指（IF/IM/IC）与高趋势商品主力连续合约日线/60m 择时。
  6. `arxiv_2201_06635` + `arxiv_1904_04912` + `arxiv_2112_08534` + `arxiv_2601_05975`：最优趋势组合（ToRP/ARP）及 Deep Momentum / Momentum Transformer / DeePM 仓位缩放器。
- **P1 — 可用 500ms 五档快照近似替代 L3**：
  - `arxiv_1011_6402`（一档 OFI）、`arxiv_1907_06230`（五档加权 MLOFI）、`arxiv_2112_13213`（跨品种 Cross-Impact OFI，如黑色系 RB-HC-I-J 联动）、`gh_l2_high_frequency`（五档加权买卖压力 `Press`，注意大 Tick 品种 `HR_2..5` 退化为零）、`pdf_htsec_hf69_reality_illusion`（净委买增额与主动成交代理）。
- **阻塞 — 依赖 L3 逐笔委托/订单 ID 无法在国内期货直接复现**：
  - `gh_mth9879_microstructure` 的 `SFGK` 撤单率与精确排队位置 `Q`、`pdf_htsec_hf59_tick_review` 的母单合并大单与 `HHI` 买单集中度、`pdf_htsec_hf64_ml_lowfreq` 的 `Alpha2`、`gh_l2_high_frequency` 注释掉的深市订单号匹配主动买卖。

### 3.2 `hft_maker`（高频做市与盘口执行）
- **P0 — 状态变量与报价核心**：
  1. `arxiv_1105_3115`（Guéant-Lehalle）：Avellaneda-Stoikov 闭式库存偏斜做市报价（含库存上限 $Q$、逆向选择项 $e^{\frac{k}{4}\xi}$ 与 $\alpha,\beta$ 终端惩罚映射）。
  2. `arxiv_1011_6402` + `arxiv_1907_06230` + `arxiv_2112_13213`：将一档/五档 OFI 与跨合约 Cross-Impact OFI 接入短期公允价偏置（Fair-Value Skew）与撤单避险阈值。
  3. `gh_mth9879_microstructure`：Obizhaeva-Wang 瞬时/衰减冲击、Almgren-Chriss 执行轨迹、`Roll`/`Stoll`/microprice 状态特征、`HAR-RV`/`KRVTH` 高频波动率实时估计。
- **P1 — 深度特征与探索**：
  - `arxiv_1808_03668`（DeepLOB 卷积+Inception+LSTM 盘口方向概率作为做市偏斜特征，注意修正原文 Eq. (2) $k+1$ 项分母笔误）、`gh_l2_high_frequency`（订单簿深度斜率与 `Press` 持续性）。

### 3.3 `Ashare_LFT`（A 股低频/中频多因子与组合优化）
- **P0 — 直接可检验的强增量信号/框架**：
  1. **方正 15 高频量价**（`gh_fz_hf_group1..3`）：优先送入 `Ashare_LFT` 做**严格行业+市值/CNE6 中性化 + 正交化 OOS 筛查**（重点：`滴水穿石`、`待著而救`、`花隐林间`、`多空博弈`、`水中行舟`、日频`球队硬币`；避坑已知 3 个部分复现缺陷）。
  2. **华泰 AlphaNet v1/v2 & 图网络**（`pdf_htsc_ai32/34/42`）：按原版 PDF 修正 `ts_decaylinear` 与 `ts_corr` 算子后作为时序端到端特征挖掘器接入。
  3. **海通高频 59/64/69 + 光大 K 线最短路径**（`pdf_htsec_hf*`、`pdf_ebscn_mf07_kline_illiq`）：补全现有开源证券体系外的高频偏度/下行波动占比/买入意愿/最短路径非流动性正交维度。
  4. **AI/RL/LLM 自动挖因子引擎**（`arxiv_2306_12964` AlphaGen 协同集合 RL 奖励、`arxiv_2505_15155` RD-Agent(Q) 因子-模型协同迭代、`arxiv_2602_14670` FactorMiner 经验记忆库防重复、`arxiv_2602_07085` QuantaAlpha 自进化、`arxiv_2508_02739` Kronos K 线基础模型）。
  5. **组合风险与择时**：`gh_factorlasso_sepp_2026`（HCGL/FCGL 聚类分组符号约束 LASSO + 马尔琴科-帕斯图尔残差对角性检验）；`gh_qp_ebscn_rsrs` / `gh_qp_gszq_qrs` / `gh_qp_gfzq_llt` 作为大盘仓位择时叠加层。
- **P1 — 行为、风险模型与期权波动率补强**：
  - `gh_qp_str_salience`（修复 `axis=1` Bug 后重跑时序凸显 STR）、`gh_qp_chip_distribution`（修复 `loc=low` 等 3 处 Bug 后测试换手率衰减筹码 CGO）；
  - `pdf_htsc_mf12_risk_model`（结构化多因子风险模型与特征值偏差调整）+ `pdf_htsc_ind12_crowding`（行业拥挤度择时）+ `pdf_htsc_ai39_weekly_opt` / `pdf_ebscn_mf13/35`（周频/分层优化指增）；
  - `pdf_ctsec_spark05_idio_mom` / `pdf_ctsec_spark09_hf_idio_skew`（残差动量与高频特质偏度/跳跃崩盘拆分）；
  - `pdf_htsec_hf46/49/56/58`（补齐海通高频前序系列）与 `gh_qp_cvix_options_vol` / `arxiv_1802_03042` / `arxiv_2402_13326`（C-VIX/SKEW 与深度对冲）；
  - `gh_qp_hht_timing` / `gh_qp_xbzq_rrg_etf` / `gh_qp_zszq_de_opt`（择时/RRG 行业轮动/DE 非凸优化）与 `arxiv_1610_08818`（Agnostic Risk Parity 协方差白化）。
