# GitHub 与海外开源量化研报/论文精选与落地全景索引（2026）

> **生成日期**：2026-12-20（**前沿靶向增强更新**：2026-12-24，Wave G1–G18）  
> **来源范围**：16 个已浅克隆 GitHub 仓库（记录于 [github_sources_manifest.jsonl](../catalog/github_sources_manifest.jsonl)）+ 32 篇已校验开放获取 arXiv PDF（原件统一落盘于 `.gitignore` 忽略目录 `raw_sources/github/`，共 627 份 PDF、101 个 Notebook）。  
> **本次入库成果**：Wave G1–G18 合计新增 **308 篇 Tier-1 代码/图表核验精读**（G1–G7: 109 + G8: 19 + G9–G12: 80 + G13: 20 + G14: 16 + G15: 17 + G16: 17 + G17: 18 + G18: 12），全库研报升至 **391 篇 Tier-1 精读**（203 篇 `broker_pdf` + 81 篇开源证券微信 + 104 篇 `academic_paper` + 3 篇 `internal_synthesis`；**124 篇**重叠历史 `rpt_*` 已动态去重升级）；同期产出 **1,106 张**核验因子/策略/模型卡，经 `curated_digest` 溯源台账（累计 `1,422` 张，含 `391` 期货主标 / `1,144` 可迁移期货）与 `broker_extracted`（`2,404` 张，含 `83` 张同源去重）、`factor_calendar`（`913` 张）平权汇入统一跨资产库（共 **`4,739` 张**，去重有效 **`4,656` 张**，按 `empirical_status` 统一分级；当前 `catalog_revision = kb2-836e40c83118`）。  
> **上游仓库高价值精髓收口 + 前沿靶向增强（Wave G1–G18）**：(1) **arXiv 开放 PDF 32/32 精读**（含 Wave G18 新增 12 篇 2025–2026 做市/LOB/CFM 微结构/期货曲线/非高斯风险前沿论文）；(2) **`CTA-Quant-Papers` 100% 清零**（100 份 PDF 全量核验，拦截 33 篇错标非金融论文）；(3) **`QuantsPlaybook` 100% 高价值专题与代码审计清零**；(4) **`SellSide-Multifactor-Replication` 100% 清零**；(5) **`Quant-Report` 100% 高价值全仓收口**（财通星火、海通高频 L2、Barra、光大、北向、舆情、广发多因子情景/非线性/执行/SLP 全收口，跳过 9 份中特估主题报告）；(6) **`huatai-finengi-report` 100% 高价值精髓收口**。  
> **防风控背景**：微信 `appmsgpublish` 处于 48–72 小时冷却期，本轮全部数据均来自公开 GitHub 仓库与 arXiv 官方开放资源，零触碰微信接口。

---

## 一、全量数据源清单与核验审计（16 仓库 + 20 篇 arXiv PDF）

### 1.1 Track A：期货 CTA / HFT 限价订单簿 / 最优做市
| 仓库 | Commit | 文件数 | PDF / Notebook | 入库状态与说明 |
| :--- | :---: | ---: | :---: | :--- |
| `CTA-Quant-Papers` | `0c30ae8` | 103 | 100 / 0 | **100% 清零（Wave G1–G13）**：全部 100 份 PDF 逐首页/图像核验完毕，**拦截 33 篇文件名错标非金融 PDF**，全部 67 篇真品金融/CTA/组合优化论文（联合 `arxiv_pdfs` 去重）已悉数入库 |
| `skill-futures-cta-alpha` | `a9c1fed` | 23 | 0 / 0 | 已全量精读 7 大类 **22 个** 商品期货 CTA 因子（含 Newey-West HAC 显著性警示） |
| `vnpy-cpv-cta` | `358bd4a` | 8 | 4 / 0 | 已精读仓库代码与附带的 4 份**东吴证券**原版 PDF（股票版 + CTA 1.0/2.0/3.0 测谎机） |
| `MTH9879-Market-Microstructure-Models` | `b64e006` | 66 | 2 / 31 | 已解析 `HW01–HW10` 全部源码/Notebook 与 R 脚本，产出 11 张微观结构与执行模型卡 |
| `High-Frequency` | `d5047fc` | 12 | 0 / 0 | 已审计 A 股十档 3s L2 代码与结果图（缺失原始 `.pkl` 数据，回测指标标 `未报告`） |
| `hft_papers` | `f7f543c` | 10 | 0 / 0 | 作为论文索引源，已配合 arXiv 官方 Atom API 精确核验并下载 8 篇开放 HFT/LOB/RL PDF |

### 1.2 Track B：国内非开源券商金工研报原件与代码复现
| 仓库 | Commit | 文件数 | PDF / Notebook | 入库状态与说明 |
| :--- | :---: | ---: | :---: | :--- |
| `SellSide-Multifactor-Replication` | `494ddfc` | 773 | 35 / 0 | **100% 清零（Wave G1–G14）**：方正 15 高频量价因子 + 华泰 6 大类日频复现（67 列）+ 2021–2025 统一实证论文与回测代码全审计（`fct_backtest改进版.py` / `paper_analysis.py`）悉数入库（clone 使用 `--filter=blob:limit=15m`） |
| `Huatai-AlphaNet` | `fd7875b` | 8 | 1 / 4 | 已联合原版 PDF（`ai32`）逐行审计社区复现 4 处缺陷 |
| `huatai-finengi-report` | `cbbd4dd` | 186 | 186 / 0 | **100% 高价值收口（Wave G1–G17，70 篇 Tier-1 精读）**：AI1–45 进阶全系 + 协方差/风险预算 CCD/周期拐点/情绪 21 指标/低开高开/农历效应/债券压力测试/行业轮动/FOF 选基全收口；仅留 2016–2019 入门科普/周期哲学/定期点评长尾未硬清仓 |
| `Quant-Report` | `d02e461` | 191 | 182 / 0 | **100% 高价值收口（Wave G1–G16，80 篇 Tier-1 精读）**：海通高频 L2/LOB、财通星火全系、Barra CNE5/6、光大多因子全系、广发多因子情景/非线性/执行/SLP、北向与新闻舆情全收口；跳过 9 份中特估主题报告与早期入门篇 |
| `QuantsPlaybook` | `3906182` | 2,184 | 83 / 65 | **100% 高价值清零（Wave G1–G14，50 篇含代码审计 Tier-1 精读）**：涵盖 RSRS/QRS/LLT/STR/CYQ/HHT/RRG/ICU/SAE/金股/行业量价/UBL/高质量动量/IVR/罗伯·瑞克 FCF/开源评论 91 等全部高价值专题与逐行代码排雷（clone 使用 `--filter=blob:limit=15m`） |

### 1.3 Track C：海外系统化交易 / AI-LLM 挖因子 / 稀疏因子建模
| 仓库 | Commit | 文件数 | PDF / Notebook | 入库状态与说明 |
| :--- | :---: | ---: | :---: | :--- |
| `factorlasso` | `ddd1ebe` | 359 | 0 / 0 | 已基于源码与文档完成 HCGL/FCGL/UniLasso/Cooperative LASSO/残差球性检验精读 |
| `Awesome-LLM-Quantitative-Trading-Papers` | `4ff669d` | 4 | 0 / 0 | 作为 LLM 量化论文索引源，已下载并核验 `RD-Agent-Quant`/`FactorMiner`/`QuantaAlpha`/`Alpha-R1`/`QuantHarness` 等 PDF |
| `awesome-quant-ai` | `8b8ad2e` | 36 | 2 / 1 | 作为 AI 量化论文索引源，已下载 `Kronos`/`DL StatArb`/`Deep Hedging`/`CAST` 等 PDF |
| `awesome-systematic-trading` | `1178398` | 72 | 0 / 0 | 策略与回测链接索引源（无本地 PDF，保留作外链参考索引） |
| `awesome-quant` | `c285428` | 53 | 0 / 0 | 量化工具/文献母索引（无本地 PDF，保留作外链参考索引） |

### 1.4 关键质量勘误与代码审计警示（避免下游踩坑）
1. **PDF 错标拦截**：`CTA-Quant-Papers` 中多份文件名为经典 NBER 论文，实际正文为无关论文；`QuantsPlaybook` 中 `QRS择时信号` 实为**中金公司**（非国盛证券），`LLT` 原报告实际日期为 `2013-07-26`（非 `20170303`），`STR` 文件夹将方正误标为“方大证券”。
2. **开源复现代码缺陷审计**：
   - `Huatai-AlphaNet`：`ts_decaylinear` 权重反置、`ts_corr` 未除 `d-1`、标签误取单日收益、回测漏标准化且取负号；
   - `QuantsPlaybook/STR`：`scr/core.py` `calc_weight()` 误用 `axis=1` 截面排名，违背 Cosemans & Frehen (2021) 时序排名定义；
   - `QuantsPlaybook/筹码`：`calc_uniform_pdf` 误传 `loc=close`、`get_ckdw` 用 `idxmin/idxmax`、`turn_coeff` 用 `high` 列；
   - `vnpy-cpv-cta`：`bar.volume` 累计/增量不匹配、未初始化 `entry_price`、死参数 `mean_standard`；
   - `SellSide-Multifactor-Replication`：主回测未做行业/市值中性化；`协同效应` 成交量协同符号相反、`激流勇进` 多空失效、`暗流涌动` 流动性弹性失效；
   - `High-Frequency`：`analysis_unit.py` 第 73 行 `bidV` 索引 Bug，且回测用 `close` 替代 `askP1/bidP1`。

### 1.5 `raw_sources/github/` 剩余长尾池状态（Wave G17 收口后）
- **高价值精髓池**：**100% 收口完成**（Wave G1–G17 已全数覆盖 `arXiv`、`CTA-Quant-Papers`、`QuantsPlaybook`、`SellSide-Multifactor-Replication`、`Quant-Report` 与 `huatai-finengi-report` 全部非重复高价值方法论、策略与代码审计专题）。
- **明确不硬清仓的低边际长尾**：`CTA-Quant-Papers` 33 篇错标非金融 PDF；`Quant-Report` 9 份“中特估”主题报告与 2012–2014 早期单因子入门篇；`huatai-finengi-report` 中 2016–2019 早期单因子入门（`多因子 3/7/8/9`、`基本面选股 1–10`、`基金定投 1–4`）、`周期起源 1–10` 物理哲学论述、`基本面轮动 1–5` 行业画像/聚类综述、定期 ETF/FOF 季报与年度展望、以及被后续升级篇完整涵盖的旧版本（已逐批记录早停跳过审计清单）。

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

## 二（再续）、Wave G6–G7 新增 Tier-1 精读总览（32 篇 / 141 卡）

### Wave G6：海外 CTA / HMM / 风险预算 / 量化 Transformer（12 篇 / 56 卡，commit `1997450`）
| `doc_id` | 日期 | 机构 | 区域 | 因子卡 | 标题 / 核验要点 |
| :--- | :---: | :--- | :---: | ---: | :--- |
| `arxiv_2302_10175` | 2023-02-20 | `Oxford_Man` | `us_global` | 5 | Spatio-Temporal Momentum（时空动量联合学习） |
| `arxiv_2307_05522` | 2023-07-07 | `Oxford_Man` | `us_global` | 5 | Deep Inception Networks（多资产端到端框架，纠偏 Exhibit 4 核尺寸） |
| `arxiv_2501_07135` | 2025-01-14 | `Imperial_College_London` | `us_global` | 5 | Follow the Leader（网络动量增强趋势跟踪） |
| `arxiv_2505_05595` | 2025-05-08 | `Ohio_State_University` | `cn_onshore` | 4 | FutureQuant Transformer（上期所白银 `Ag2312` 500ms 快照，警示未扣费外推） |
| `arxiv_1811_01916` | 2018-11-06 | `Univ_Washington` | `us_global` | 4 | Schwartz 双因子 HJB 随机控制管理期货组合 |
| `arxiv_2106_08420` | 2021-11-05 | `Insper` | `us_global` | 5 | Dynamic Momentum Learning（56 期货 1980–2020 TVP-DMS 净费 `SR=1.23`） |
| `arxiv_2007_14874` | 2020-07-30 | `Bielefeld_Univ` | `us_global` | 5 | HHMM 双尺度牛熊状态识别 |
| `arxiv_2309_00875` | 2024-09-23 | `Univ_Bari` | `us_global` | 5 | Brent–INE（上海原油）–WTI 协整 HMM 统计套利 |
| `arxiv_1902_05710` | 2019-02-15 | `Amundi_Roncalli` | `us_global` | 5 | Constrained Risk Budgeting Portfolios（带约束风险预算） |
| `arxiv_2107_04636` | 2021-07-09 | `Princeton_ORFE` | `us_global` | 4 | End-to-End Risk Budgeting Neural Networks |
| `arxiv_2410_00288` | 2024-09-30 | `CMU_Eng` | `us_global` | 4 | GARCH-Informed Neural Networks（126 格图像表转录核验） |
| `arxiv_2404_00424` | 2025-08-18 | `BNU_HKBU_UIC` | `cn_onshore` | 5 | Quantformer（A 股 4,601 股，标注多处表格/LIBOR 差异） |

### Wave G7：国内多券商经典深化（20 篇 / 85 卡）
| `doc_id` | 日期 | 机构 | 因子卡 | 历史 `rpt_*` 合并 | 标题 / 核验要点 |
| :--- | :---: | :--- | ---: | :---: | :--- |
| `pdf_htsec_hf11_l2_intro` | 2016-06-06 | `海通证券` | 4 | — | 选股因子 11：Level2 行情选股因子初探 |
| `pdf_htsec_hf47_trade_intent` | 2019-05-09 | `海通证券` | 4 | `3752822` | 选股因子 47：捕捉投资者的交易意愿（纠正机构错标） |
| `pdf_htsec_hf57_active_buy` | 2020-01-12 | `海通证券` | 5 | `4138313` | 选股因子 57：基于主动买入行为的选股因子（纠正机构错标） |
| `pdf_htsec_hf66_tick_info` | 2020-06-21 | `海通证券` | 5 | `4268230` | 选股因子 66：寻找逐笔交易中的有效信息（纠正机构错标） |
| `pdf_ebscn_mf17_ebqc_quality` | 2018-11-03 | `光大证券` | 5 | `3538471` | 多因子 17：以质取胜——EBQC 综合质量因子详解 |
| `pdf_fzzq_spark01_barra_style` | 2018-01-06 | `方正证券` | 4 | — | 星火 01：Barra 模型初探——A 股市场风格解析 |
| `pdf_fzzq_spark02_barra_risk` | 2018-03-03 | `方正证券` | 4 | — | 星火 02：Barra 模型进阶——多因子风险预测 |
| `pdf_ctsec_spark03_pure_factor` | 2019-02-14 | `财通证券` | 4 | `3651067` | 星火 03：Barra 模型深化——纯因子组合构建 |
| `pdf_ctsec_spark06_cov_alpha_test` | 2019-08-27 | `财通证券` | 4 | — | 星火 06：Alpha 因子重构——协方差矩阵因子有效性检验 |
| `pdf_ctsec_spark08_cov_estimators` | 2019-10-15 | `财通证券` | 4 | — | 星火 08：组合风险控制——协方差矩阵估计方法比较 |
| `pdf_htsc_ai14_tscv` | 2018-11-28 | `华泰证券` | 4 | `3524863` | 人工智能 14：对抗过拟合——从时序交叉验证谈起 |
| `pdf_htsc_ai22_pbo_cscv` | 2019-06-17 | `华泰证券` | 4 | `3785067` | 人工智能 22：基于 CSCV 框架的回测过拟合概率（PBO） |
| `pdf_htsc_ai29_alt_label` | 2020-03-19 | `华泰证券` | 4 | `4191626` | 人工智能 29：另类标签和集成学习 |
| `pdf_htsc_ai41_bert_analyst` | 2021-01-18 | `华泰证券` | 4 | `4421172` | 人工智能 41：基于 BERT 的分析师研报情感因子（调和衰减权重） |
| `pdf_htsc_mf10_factor_combine` | 2019-01-04 | `华泰证券` | 4 | `3508854` | 多因子 10：因子合成方法实证分析（修正 Ledoit-Wolf 笔误） |
| `gh_qp_dfzq_buy_sell_pressure` | 2019-10-29 | `东方证券` | 4 | — | 基于量价关系度量股票的买卖压力（APB；审计复现偏差） |
| `gh_qp_dwzq_pure_ivol` | 2020-05-28 | `东吴证券` | 4 | — | 纯真波动率因子（**拦截跨时间回归前视 Bug**） |
| `gh_qp_hxzq_stock_network_centrality` | 2021-03-16 | `华西证券` | 4 | — | 股票网络与网络中心度因子（SCC/TCC；含 Qlib 2017–2025 回测） |
| `gh_qp_overnight_daytime_leadlag` | 2025-09-16 | `Oxford_Man_Turing_UCLA` | 5 | — | 隔夜 vs 日间领先滞后网络与聚类（**拦截复现脚本前视/错写收益 Bug**） |
| `gh_qp_etf_intraday_momentum` | 2024-08-09 | `西部证券` | 5 | — | ETF 日内动量噪音区域（**拦截 `SignalMaker` 缺 `.shift(1)` 前视 Bug**） |

### Wave G8：海通 L2/LOB、华泰 AI/风控、海外 CTA/执行与 QuantsPlaybook 代码审计（19 篇新入库 / 80 卡）
*注：`arxiv_2201_06635`（Valeyre 2022）已于前序批次入库，本轮自动去重跳过；同时将新入库 `rpt_5022263` 的历史错标（开源小单反向）纠偏为海通小买单主动成交度正向 Alpha。*

| `doc_id` | 日期 | 机构 | 因子卡 | 历史 `rpt_*` 合并 | 标题 / 核验与代码审计要点 |
| :--- | :---: | :--- | ---: | :---: | :--- |
| `pdf_htsec_hf70_intraday_micro` | 2020-08-29 | `海通证券` | 5 | — | 选股因子 70：日内市场微观结构与高频因子（开盘 30m 放大主动买/知情因子） |
| `pdf_htsec_hf71_tick_bigorder` | 2020-12-18 | `海通证券` | 4 | — | 选股因子 71：逐笔大单因子与大资金行为（与龙虎榜/公募持仓强相关） |
| `pdf_htsec_hf72_bigorder_refine` | 2021-01-20 | `海通证券` | 4 | — | 选股因子 72：大单的精细化处理与重构（对数 `μ+1σ` 动态阈值） |
| `pdf_htsec_hf75_lob_recon` | 2021-12-27 | `海通证券` | 9 | `4707633` | 选股因子 75：限价订单簿（LOB）的还原和应用（`SheetDiff`/`OrderDiff`/`CancelDiff`） |
| `pdf_htsec_hf85_active_trade_hidden` | 2022-10-24 | `海通证券` | 5 | `5022263` | 选股因子 85：买卖单主动成交中的隐藏信息（**纠偏历史库错标**） |
| `pdf_htsc_ai24_fake_series` | 2019-09-02 | `华泰证券` | 3 | `3895799` | 人工智能 24：真假序列识别研究（双通道 CNN；单换手率 F1=0.93） |
| `pdf_htsc_ai25_weak_efficiency` | 2019-11-17 | `华泰证券` | 4 | `4016882` | 人工智能 25：市场弱有效性检验与择时战场选择（商品 1m F1 0.65–0.87） |
| `pdf_htsc_ai30_causal_inference` | 2020-04-24 | `华泰证券` | 3 | `4223547` | 人工智能 30：从关联到逻辑——因果推断初探（RCM + DoWhy PSW） |
| `pdf_htsc_higher_moment_mvo` | 2020-05-25 | `华泰证券` | 3 | `4249973` | 引入高阶矩改进马科维茨组合表现（PGP 多目标偏度优化；峰度惩罚反而降夏普） |
| `pdf_htsc_risk_budget_measure` | 2019-11-08 | `华泰证券` | 4 | `3974363` | 风险预算模型如何度量风险更有效？（EWMA 下半方差与 VaR(0.90) 隐含收益倾斜审计） |
| `paper_nber_erb_harvey_2006_comm` | 2005-03-01 | `TCW_Duke_NBER` | 5 | — | The Strategic and Tactical Value of Commodity Futures（NBER WP 11222） |
| `paper_schneider_tavin_2015_seasonal_sv` | 2015-06-19 | `EMLYON_CEFRA` | 4 | — | Seasonal Stochastic Volatility & Samuelson Effect（`arXiv:1506.05911`） |
| `arxiv_2009_07892` | 2020-10-03 | `Univ_Duisburg_Essen` | 4 | — | Optimal Order Execution in Intraday Markets（60GB 订单生命周期 LOB） |
| `arxiv_2309_11400` | 2023-09-20 | `Imperial_College_London` | 3 | — | Transformers vs LSTMs for Electronic Trading（10 档 LOB 快照；标注原文笔误与 0.2bp 填充假设） |
| `gh_qp_ebscn_mf22_revisit_mom` | 2019-06-15 | `光大证券` | 5 | `3783321` | 多因子 22：再论动量因子（**拦截 `lstsq` 误取 RSS 当残差等 5 处 Bug**） |
| `gh_qp_gtja_trend_momentum_def` | 2015-08-10 | `国泰君安` | 4 | `1338959` | 数量化专题 64：趋与势的量化定义（**拦截 `None` 崩溃、`N*(3/2)` 误写与忽略方向 Bug**） |
| `gh_qp_zts_tech_pattern_framework` | 2021-08-03 | `中泰证券` | 4 | `4579547`/`4578825` | 破解“看图”之谜：技术分析算法框架（**拦截 `watch_date=p2+3` 前视与 `ll`/`h_cv` 偏差**） |
| `gh_qp_xyzq_point_efficiency_timing` | 2021-10-07 | `兴业证券` | 4 | — | 花开股市系列三：点位效率量化择时体系（**拦截 `PEAK/VALLEY` 回溯前视与拼写死代码**） |
| `gh_qp_hfzq_nhnl_sentiment` | 2023-03-02 | `华福证券` | 3 | `5129367` | 市场情绪指标专题五：净新高占比 NH-NL%（**拦截 `tradition` 布尔反转与 `limit=252` 日历日 Bug**） |

### Wave G9：纯策略专场——DRL/统计套利/资产配置/轮动/择时/事件驱动（20 篇 / 80 卡，零单因子选股报告）
| `doc_id` | 日期 | 机构 | 领域 | 卡片 | 历史 `rpt_*` 合并 | 标题 / 策略亮点与代码审计要点 |
| :--- | :---: | :--- | :--- | ---: | :---: | :--- |
| `arxiv_1911_10107` | 2019-11-22 | `Oxford_Man` | `ai_ml_infrastructure` | 4 | — | Deep RL for Trading（50 期货品种；DQN SR 1.288 / A2C 1.050，抗 25bp 成本） |
| `paper_nigro_2025_natgas_drl` | 2025-01-08 | `Predictive_Layer` | `ai_ml_infrastructure` | 4 | — | NatGas 期货分布强化学习风控（C51/QR-DQN/IQN_α；零成本假设预警） |
| `paper_neufeld_2024_dnn_statarb` | 2024-02-27 | `NTU_NUS` | `derivatives_arb` | 3 | — | 1-Wasserstein 鲁棒 DNN 统计套利（`arXiv:2203.03179v4`；熊市 S&P/SX5E SR 0.99） |
| `arxiv_2402_00515` | 2024-09-10 | `HKU` | `portfolio_risk` | 4 | — | MASA 多智能体自适应 DRL 动态组合风控（CSI300/DJIA/S&P500；零成本预警） |
| `arxiv_1803_04094` | 2019-03-31 | `Univ_Toronto` | `microstructure_execution` | 4 | — | 不完全信息平均场博弈算法交易（FBSDE/Riccati 闭式 ε-Nash 均衡） |
| `pdf_htsc_cyc13_bl_alloc` | 2018-11-18 | `华泰证券` | `asset_allocation_fof` | 4 | `3530041` | 周期系列 13：周期轮动 BL 资产配置（17 指数 SR 1.03–1.35；零费用预警） |
| `pdf_htsc_multi_risk_premia_alloc` | 2020-05-19 | `华泰证券` | `asset_allocation_fof` | 4 | — | 基于多种风险溢价的配置组合（16 全球期货×3 风格，10% 目标波动 SR 1.78） |
| `pdf_htsc_fund_rot06_macro_ind` | 2020-08-04 | `华泰证券` | `portfolio_risk` | 5 | `4299143` | 基本面轮动 06：宏观因子视角行业配置（5 资产化宏观因子模拟组合） |
| `pdf_htsc_fund_rot07_trend_ind` | 2020-08-31 | `华泰证券` | `sector_style_rotation` | 5 | `4327183` | 基本面轮动 07：趋势追踪视角行业配置（41 趋势指标 + CSCV PBO<50% 筛选） |
| `pdf_htsc_ind11_io_supply_chain` | 2019-12-23 | `华泰证券` | `sector_style_rotation` | 4 | `4117330` | 行业轮动 11：投入产出表产业链分析（27 行业 Leontief/Ghosh，仅 14 对稳定领先） |
| `gh_qp_zszq_trader_company` | 2022-05-17 | `浙商证券` | `timing_regime` | 4 | — | Trader-Company 集成算法交易（**拦截 `Pool` 丢状态、GMM `n_components=1` 等 8 处 Bug**） |
| `gh_qp_cms_alligator_timing_rot` | 2024-05-07 | `招商证券` | `timing_regime` | 6 | — | 鳄鱼线指数择时及轮动（**拦截组合策略缺 `.shift(1)` 前视及 AO `(H-L)/2` 笔误**） |
| `gh_qp_hczq_lhb_dist_timing01` | 2022-06-17 | `华创证券` | `timing_regime` | 2 | — | 特征分布建模择时一：龙虎榜机构（**拦截重复计入、漏做空端与零手续费**） |
| `gh_qp_hczq_vol_dist_timing02` | 2022-08-05 | `华创证券` | `timing_regime` | 3 | — | 特征分布建模择时二：成交量做空（2020–2022 样本外失效；**拦截 `trade_long` 反转等 Bug**） |
| `gh_qp_sws_ma_channel_timing` | 2018-04-10 | `申万宏源` | `timing_regime` | 4 | `2153325` | 均线交叉结合通道突破择时（**拦截 `>=` 出场反转、HIGH 止损与夏普漏 `√250` 虚高 15.8×**） |
| `pdf_ctsec_spark13_rating_upgrade_event` | 2020-05-12 | `财通证券` | `event_driven` | 5 | — | 星火 13：分析师评级上调事件驱动 Alpha（审计原文笔误“单边 3%”） |
| `pdf_ctsec_spark14_event_in_multifactor` | 2020-06-02 | `财通证券` | `event_driven` | 3 | — | 星火 14：将事件驱动融入因子选股与指数增强组合 |
| `pdf_axzq_multiasset05_northbound_flow` | 2021-12-09 | `安信证券` | `sector_style_rotation` | 5 | `4692482` | 多资产策略之五：北向+主力资金流（审计表 3/表 5 冲突与样本内网格过拟合） |
| `gh_qp_tfzq_adaptive_risk_enh` | 2018-07-05 | `天风证券` | `portfolio_risk` | 4 | — | 自适应风控指数增强（**拦截 `RankIC` 漏 `.shift(1)` 及不可行约束致 129 期全退回基准等 7 处 Bug**） |
| `gh_qp_gtja_cck_herding_timing` | 2018-11-28 | `国泰君安` | `timing_regime` | 3 | `3524636` | CCK 羊群效应择时（**拦截截面误替滚动时序回归与全样本前视阈值等 7 处 Bug**） |

### Wave G10：纯策略专场二——拥挤度轮动/固收+/cGAN配置/DRL/协整配对/尾部风险/择时（20 篇 / 81 卡）
| `doc_id` | 日期 | 机构 | 领域 | 卡片 | 历史 `rpt_*` 合并 | 标题 / 策略亮点与代码审计要点 |
| :--- | :---: | :--- | :--- | ---: | :---: | :--- |
| `pdf_gfzq_crowd_ind_mom_2021` | 2021-07-09 | `广发证券` | `sector_style_rotation` | 4 | — | 考虑拥挤度的细分行业动量策略（102 申万二级，年化 `41.46%` / IR `1.35`，注全样本过拟合提示） |
| `pdf_cindasc_crowd_ind_rot_2022` | 2022-06-09 | `信达证券` | `sector_style_rotation` | 5 | `4871239` | 基于拥挤度判断的行业轮动（PCA 吸收率中心度 + 95 分位预警；日频 vs 月频差异） |
| `pdf_htsc_fund_rot08_prosperity_ind` | 2020-11-05 | `华泰证券` | `sector_style_rotation` | 6 | `4372213` | 基本面轮动 08：景气度视角行业配置（190→17 信号，月度年化 `19.26%` / 胜率 `68.22%`） |
| `pdf_htsc_fi_plus_2021` | 2021-03-12 | `华泰证券` | `asset_allocation_fof` | 3 | `4456910` | 固收+：跨越牛熊的一站式投资工具 v3.3（四因子选基与筛选漏斗；审计 Hurst 缺项） |
| `pdf_htsc_ai45_cgan_alloc` | 2021-04-19 | `华泰证券` | `ai_ml_infrastructure` | 4 | `4487959` | 人工智能 45：cGAN 应用于资产配置（WGAN-GP + LHS 后验协方差 → 风险平价） |
| `arxiv_2011_09607` | 2022-03-02 | `Columbia_AI4Finance_NYUSH` | `ai_ml_infrastructure` | 4 | — | FinRL DRL 自动股票交易框架（TD3/DDPG + 湍流门禁；多股 SR `1.38/1.28`） |
| `paper_tadi_2021_coint_pairs` | 2021-09-22 | `CY_Cergy_Paris_University` | `derivatives_arb` | 4 | — | 动态协整配对/篮子交易（BitMEX 1m Johansen SR `7.94`，**揭示返佣占利润 56.25%**） |
| `paper_bayraktar_2009_illiquid_exec` | 2009-02-15 | `UMich_UCSB` | `microstructure_execution` | 4 | — | 非流动性市场脉冲控制最优执行（隐马尔可夫贝叶斯信念更新） |
| `arxiv_2111_04311` | 2023-02-17 | `XJTLU_TexasTech` | `portfolio_risk` | 3 | — | Mean-CVaR-Skewness 闭式 QP（NMVM 分布，CVaR 相对误差 `<0.09%`） |
| `paper_ahmadi_2017_evar_portfolio` | 2017-08-18 | `Amirkabir_University_of_Technology` | `portfolio_risk` | 3 | — | Entropic VaR（EVaR-PD）样本规模无关凸组合优化求解器 |
| `gh_qp_zts_rounding_bottom_pattern` | 2021-12-31 | `中泰证券` | `timing_regime` | 3 | — | 技术分析算法二：识别“圆弧底”（**拦截 `abs(mean)` 抵消波动、`ll`/`EMA200` 偏差**） |
| `gh_qp_gfzq_higher_moment_timing` | 2015-05-20 | `广发证券` | `timing_regime` | 3 | — | 指数高阶矩择时（**拦截 `cum90rate` 1 日前视、`EMA[-1]` 回绕与死止损**） |
| `gh_qp_hczq_vol_price_resonance_timing` | 2019-02-21 | `华创证券` | `timing_regime` | 3 | `3657034` | 成交量的奥秘：另类价量共振择时（**审计 HMA 替代与 IR 漏 `√252`、大小写列 Bug**） |
| `gh_qp_nesc_diffusion_timing01` | 2019-09-24 | `东北证券` | `timing_regime` | 4 | `3930103` | 扩散指标择时研究之一（**拦截 `2020-04-30` 幸存者偏差与 5 处复制粘贴 Bug**） |
| `gh_qp_guosen_tv_sharpe_timing` | 2012-07-26 | `国信证券` | `timing_regime` | 4 | — | 时变夏普率择时（**拦截年化 rf 减月收益、`shift(-1)` 前视致 `R²=-1695.134`**） |
| `pdf_htsc_cyc_timing03_global_alloc` | 2017-06-13 | `华泰证券` | `asset_allocation_fof` | 3 | `4036656` | 周期择时 3：全球多市场择时配置（11 国股指投票，年化 `7.32%` / SR `0.8359`） |
| `pdf_htsc_rp_pitfalls_2020` | 2020-11-16 | `华泰证券` | `asset_allocation_fof` | 4 | — | 风险平价常见理解误区剖析（完整协方差尾部均衡；国债 28× 杠杆零融资费预警） |
| `pdf_htsc_rb_budget_alloc_2020` | 2020-02-25 | `华泰证券` | `timing_regime` | 5 | `4170481` | 风险预算分配方式研究（TB 容忍偏差 + Target2/Target4 动态预算） |
| `pdf_htsc_vol_turn_bullbear_2019` | 2019-09-27 | `华泰证券` | `timing_regime` | 4 | `3933138` | 波动率与换手率构造牛熊指标（`BB_250` 配 20/60 双均线，沪深300 年化 `15.81%`） |
| `pdf_gfzq_northbound_strategy_2022` | 2022-03-04 | `广发证券` | `alpha_factor` | 8 | — | 北向选股全攻略：因子与三大策略组合（提示 2024 披露规则变更后迁移路径） |

### Wave G11：因子拥挤度、行业轮动落地、风险模型与海外商品/波动率（20 篇 / 80 卡）
| `doc_id` | 日期 | 机构 | 领域 | 卡片 | 历史 `rpt_*` 合并 | 标题 / 策略亮点与审计要点 |
| :--- | :---: | :--- | :--- | ---: | :---: | :--- |
| `pdf_htsec_hf43_crowding_improve` | 2019-01-29 | `海通证券` | `portfolio_risk` | 6 | `3646552` | 选股因子 43：因子拥挤度的改进（**纠偏历史库误标华泰证券**） |
| `pdf_htsec_hf44_crowding_extend` | 2019-02-01 | `海通证券` | `portfolio_risk` | 4 | `3647559` | 选股因子 44：因子拥挤度的扩展（**纠偏历史库误标华泰证券**；图像核验 `|EV|`） |
| `pdf_csc_cne7_factor_crowding_2022` | 2022-02-22 | `中信建投` | `portfolio_risk` | 5 | — | 多因子拥挤度模型（基于 CNE7 经典版；审计 p.11 正文与图表 7 符号矛盾） |
| `pdf_ebscn_northbound01_profile_2021` | 2021-08-27 | `光大证券` | `sector_style_rotation` | 4 | — | 量化策略一：逐层画像拆解北向资金（标 2024 披露规则变更警示） |
| `pdf_ebscn_northbound03_granular_2022` | 2022-12-12 | `光大证券` | `sector_style_rotation` | 6 | `5073095` | 量化策略三：细“颗粒度”北向配置能力（合并未知机构 `rpt_5073095`；修正 p.13 阈值笔误） |
| `pdf_htsc_fund_rot09_crowding_ind` | 2020-11-27 | `华泰证券` | `sector_style_rotation` | 5 | — | 基本面轮动 09：拥挤度视角行业配置（景气 Top5+日度拥挤监控年化 `24.31%`） |
| `pdf_htsc_fund_rot11_ind_enh` | 2021-01-25 | `华泰证券` | `sector_style_rotation` | 4 | `4426419` | 基本面轮动 11：行业配置落地指数增强篇(2)（HS300/ZZ500 超额 `8.74%/14.25%`） |
| `pdf_htsc_cyc12_ml_return_pred` | 2018-05-29 | `华泰证券` | `asset_allocation_fof` | 4 | `3601594` | 周期系列 12：周期理论与 ML 资产收益预测（Softmax-Bagging；核验真实回测起止） |
| `pdf_htsc_timing01_risk_ret_consist` | 2017-05-03 | `华泰证券` | `timing_regime` | 4 | `3728542` | 择时 1：风险收益一致性择时（逆用 CAPM，纯多+MA20 夏普 `1.4425`） |
| `pdf_htsc_bullbear_timing_rot_2020` | 2020-04-07 | `华泰证券` | `timing_regime` | 5 | `4206857` | 牛熊指标在择时轮动中的应用探讨（`mean(turn)/std(ret)`，上证50 PBO `0.33`） |
| `paper_goncu_2021_cn_comm_covid` | 2021-06-17 | `XJTLU` | `timing_regime` | 3 | — | 中国商品期货疫情冲击研究（32 品种；图像修正表 1 负号错位） |
| `arxiv_2302_08002` | 2023-10-17 | `USyd_UNSW` | `ai_ml_infrastructure` | 4 | — | Deep Learning Enhanced Realized GARCH（上证 SSEC OOS MSE `0.205`；附开源代码） |
| `paper_sen_2022_hrp_minvar` | 2021-10-23 | `Praxis_Business_School` | `portfolio_risk` | 2 | — | HRP vs 最小方差组合设计（OOS 7/8 胜；提示 CLA 实为蒙特卡洛近似） |
| `paper_markov_2023_beyond_mvo` | 2023-11-13 | `Ecole_Polytechnique` | `portfolio_risk` | 5 | — | 超越均值方差的组合优化规则（38 全球股指 ALD 标度律与 GSPME 稀疏精度矩阵） |
| `arxiv_2411_11059` | 2024-11-17 | `Unnikrishnan_arXiv` | `ai_ml_infrastructure` | 3 | — | 新闻驱动 LLM-RL 组合管理（**警示：248 日训 2000 步过拟合，标 `conceptual_only`**） |
| `gh_qp_guosen_asym_vol_diff_timing` | 2015-10-22 | `国信证券` | `timing_regime` | 3 | — | 相对强弱下单向波动差值（**拦截双 `shift(-1)` 与 RPS 错替波动率 Bug**） |
| `gh_qp_pingan_wavelet_svm_timing` | 2012-02-20 | `平安证券` | `timing_regime` | 3 | — | 小波分析与 SVM 择时（**拦截参数错位致小波去噪从未运行，全样本全局前视**） |
| `gh_qp_guosen_sentiment_index_timing` | 2014-08-04 | `国信证券` | `timing_regime` | 2 | — | 国信投资者情绪指数 GSISI（**拦截收益率喂入 `talib.BETA` 与奇偶分支反转**） |
| `gh_qp_dfzq_dfq2020_risk_model` | 2020-05-28 | `东方证券` | `portfolio_risk` | 5 | — | 东方 A 股因子风险模型 DFQ-2020（**标注同目录 `.ipynb` 实为旧篇基金经理错位代码**） |
| `gh_qp_htsec_hf68_fund_overweight` | 2020-07-07 | `海通证券` | `alpha_factor` | 3 | — | 选股因子 68：基金重仓超配与指增（**拦截分页步长 Bug 每季只抓 3,000 条与幽灵持仓**） |

### Wave G12：风险平价/能源期货/因子投资时钟/黄金/MSCI拥挤度与多券商代码审计（20 篇 / 90 卡）
| `doc_id` | 日期 | 机构 | 领域 | 卡片 | 历史 `rpt_*` 合并 | 标题 / 策略亮点与审计要点 |
| :--- | :---: | :--- | :--- | ---: | :---: | :--- |
| `arxiv_1403_1889` | 2014-03-07 | `Amundi_Roncalli` | `portfolio_risk` | 6 | — | Introduction to Risk Parity and Budgeting（151 页配套习题解集，覆盖 ERC/ES-RB/BAB） |
| `paper_noguer_2020_drl_asset_alloc` | 2020-10-09 | `NYU_Courant_Wright` | `ai_ml_infrastructure` | 4 | — | 美股 DRL 资产配置（PVM+5bp 扣费，LSTM SR `0.63`；标样本数/Ticker 笔误） |
| `paper_bodnar_2020_bayesian_quantile_port` | 2020-12-03 | `Stockholm_University` | `portfolio_risk` | 4 | — | 贝叶斯分位数投资组合（Student-t 后验预测降 VaR 突破率 45%–55%） |
| `paper_kristoufek_2014_energy_leverage` | 2014-03-01 | `Charles_University` | `timing_regime` | 4 | — | 能源期货杠杆效应（Brent/WTI 负杠杆，天然气显著**反杠杆 `+0.1110`**） |
| `paper_wu_2021_price_graphs_gnn` | 2021-11-01 | `Beihang_University` | `ai_ml_infrastructure` | 4 | — | 价格图谱（**纠正文件名误标：实为 VG+`struc2vec`+DARNN+CAAN，沪深300 `cn_onshore`**） |
| `pdf_htsc_factor_cyc02_clock_2018` | 2018-10-11 | `华泰证券` | `sector_style_rotation` | 4 | `2232037` | 因子周期 2：周期视角下的因子投资时钟（定性框架，无回测指标） |
| `pdf_htsc_ind08_cycle_asset_rot_2019` | 2019-07-02 | `华泰证券` | `asset_allocation_fof` | 5 | `3797118` | 行业轮动 08：再探周期视角资产轮动（Lowess 股债金年化 `10.13%` / SR `2.00`） |
| `pdf_htsc_bl_ind_alloc_2016` | 2016-08-30 | `华泰证券` | `sector_style_rotation` | 3 | — | BL 模型行业配置实证（审计 `Q` 量纲与正文符号笔误） |
| `pdf_htsc_gold_short_term_2020` | 2020-05-06 | `华泰证券` | `asset_allocation_fof` | 5 | `4236135` | 黄金短期价格影响因素与规律（四层框架含 COMEX 资金空头低位） |
| `pdf_htsc_index_enh_guide_2018` | 2018-05-31 | `华泰证券` | `portfolio_risk` | 6 | `9338096` | 指数增强方法汇总及实例（纠偏摘要 `3.91%` vs 表 44 `4.76%` 冲突） |
| `pdf_ebscn_mf10_ortho_timing_2018` | 2018-03-10 | `光大证券` | `timing_regime` | 4 | — | 多因子 10：因子正交与分类模型动态权重择时（修正 GS 正交公式笔误） |
| `pdf_ebscn_mf23_hs300_enh_2019` | 2019-08-04 | `光大证券` | `portfolio_risk` | 4 | `3862975` | 多因子 23：沪深 300 指数增强（纠偏表 6 绝对/相对最大回撤列头对调） |
| `pdf_ebscn_mf34_analyst_rec_2020` | 2020-06-07 | `光大证券` | `event_driven` | 5 | `4258154` | 多因子 34：卖方分析师推荐选股策略（PNG 核验表 2 分位与表 13 冲突） |
| `paper_msci_integrated_crowding` | 2018-06-01 | `MSCI` | `portfolio_risk` | 6 | — | MSCI Integrated Factor Crowding 白皮书（五维合成；注权重未公开） |
| `pdf_hbzq_private_enh_barra_2022` | 2022-11-29 | `华宝证券` | `portfolio_risk` | 4 | — | 主动暴露的得与失：Barra 到私募指增分析方法 |
| `gh_qp_cms_firm_lifecycle_2022` | 2022-02-25 | `招商证券` | `alpha_factor` | 6 | — | 企业生命周期因子有效性（**拦截 `Sales2EV` 误加现金、`strong_factor` 全样本前视**） |
| `gh_qp_dfzq_fund_mgr_alpha_2019` | 2019-11-27 | `东方证券` | `alpha_factor` | 3 | `4028303` | 优秀基金经理超额收益（**拦截行业映射覆盖全局、`qcut` 前视与夏普漏年化**） |
| `gh_qp_gfzq_cgo_disposition_2017` | 2017-07-07 | `广发证券` | `alpha_factor` | 4 | `3739511`/`3742105` | CGO 处置效应与风险偏好（**拦截 `expanding(15)`+`high.min()` 与 `iloc[1:]` 误删 `CGO_20`**） |
| `gh_qp_axzq_northbound_ability_2020` | 2020-06-24 | `安信证券` | `timing_regime` | 5 | — | 北向资金交易能力检验（**拦截阈值反转致滞回死区塌缩、无 `shift(-1)` 前视**） |
| `gh_qp_htsc_ffscore_value_2017` | 2017-02-09 | `华泰证券` | `alpha_factor` | 4 | `3732699` | 华泰 FFScore 基本面量化（**拦截 `end_date!="2200-01-01"` 反转滤除活跃股、`roa2` 缺括号**） |

### Wave G13：`CTA-Quant-Papers` 全仓清零（13 篇）+ `QuantsPlaybook` 7 大专题代码审计（20 篇 / 47 卡）
*清零说明：`CTA-Quant-Papers` 全部 100 份 PDF 经逐首页/PNG 视觉核验完毕——共 33 篇文件名错标无关论文（含 `23_/25_/30_/31_–34_/36_–37_/39_–43_/45_–46_/51_/53_/56_–57_/65_/69_/77_/79_–83_/85_/88_/90_/95_/97_/99_`，其中扫描件 `42_` 实为 NBER WP 6310 宏观赤字论文）已明确跳过不入库；全部真品金融论文已 100% 清零。*

| `doc_id` | 日期 | 机构 | 领域 | 卡片 | 历史 `rpt_*` 合并 | 标题 / 策略亮点与代码审计要点 |
| :--- | :---: | :--- | :--- | ---: | :---: | :--- |
| `paper_mason_2024_enhanced_mom_tft` | 2024-05-01 | `Columbia_University` | `ai_ml_infrastructure` | 2 | — | Enhanced Momentum Transformers（多尺度回看 + 局部卷积 + 软切换，50 期货组合） |
| `arxiv_1603_08604` | 2016-07-18 | `Illinois_Tech_Northwestern` | `ai_ml_infrastructure` | 3 | — | Classification-Based Financial Markets Prediction Using DNNs（43 CME 期货 5m 分类） |
| `arxiv_2501_16697` | 2025-02-25 | `Peking_University` | `derivatives_arb` | 3 | — | 中国花生期货（郑商所 PK）与跨品种关联网络溢出分析 |
| `arxiv_1309_1492` | 2013-09-05 | `Czech_Academy_of_Sciences` | `timing_regime` | 4 | — | Commodity Futures and Market Efficiency（25 全球商品长记忆 Hurst 与效率指数） |
| `arxiv_2404_01641` | 2024-04-02 | `ECUST_WUT` | `timing_regime` | 3 | — | RMT + GJR-GARCH-MIDAS 地缘政治风险对 CBOT 四大主粮波动率冲击 |
| `arxiv_1802_05016` | 2019-02-14 | `Oxford_Maths` | `portfolio_risk` | 2 | — | Multilevel Nested Simulation for VaR/CVaR（自适应样本分配降复杂度至 $O(\varepsilon^{-2})$） |
| `paper_sato_2019_modelfree_rl_portfolios` | 2019-05-03 | `Independent_Quant_Sato` | `portfolio_risk` | 2 | — | Model-Free RL for Financial Portfolios 综述（状态/奖励/过拟合系统盘点） |
| `arxiv_2408_10255` | 2024-08-22 | `IDEA_Research` | `ai_ml_infrastructure` | 1 | — | Large Investment Model（LIM：多模态投资大模型架构与范式综述） |
| `arxiv_2201_01770` | 2022-01-05 | `Westlake_Univ_UCD` | `event_driven` | 2 | — | NumHTML：面向电话会议多模态（文本+音频）数值感知层级 Transformer |
| `arxiv_2204_02623` | 2023-02-22 | `Nankai_Univ_OrientSec` | `ai_ml_infrastructure` | 1 | — | AttCLX 混合模型审计（**反面警示：单股拟价无策略、表 III/IV 错标、R² 错写**） |
| `paper_zuo_2024_emoji_crypto_sentiment` | 2024-03-01 | `Fudan_NYCU_Humboldt` | `timing_regime` | 2 | — | Emoji Driven Crypto Reactions（GPT-4 转译+BERT 情绪；**警示语料时间穿越**） |
| `arxiv_2402_12659` | 2024-06-19 | `TheFinAI_WHU_Manchester` | `ai_ml_infrastructure` | 2 | — | FinBen 36 数据集金融 LLM 全景评测（界定 IE/SA 强 vs 直接预测/表格风控失效边界） |
| `arxiv_1912_04492` | 2019-11-14 | `Quantigic_Solutions` | `market_survey` | 4 | — | 151 Trading Strategies（闭式公式百科：商品展期/价值/偏度/COT/OU/期货反转与久期对冲） |
| `gh_qp_zts_icu_ma_timing` | 2023-04-12 | `中泰证券` | `timing_regime` | 2 | — | ICU 均线择时（**反证真实费率下 N=5 彻底失效退化为 N=120，拦截同日收益前视 Bug**） |
| `gh_qp_hyzq_sae_index_timing` | 2026-02-02 | `华源证券` | `timing_regime` | 2 | — | 稀疏自编码器 SAE 宽基择时（**揭示 reflect 小波边界要点；复现中证 500 多空降为 28.5%/SR 1.33**） |
| `gh_qp_zszq_gold_stock_beta_2022` | 2022-08-20 | `浙商证券` | `event_driven` | 2 | — | 金股 Beta 胜率增强（**拦截表 3 错算、当月收益滚入后验致命前视及行业价误读个股价 Bug**） |
| `gh_qp_hxzq_ind_volprice_rot_2022` | 2022-08-22 | `华西证券` | `sector_style_rotation` | 4 | `4960769` | 11 行业量价轮动（**拦截 2 项符号反转 Bug；审计全 ETF 池正 IC 却惨亏 -70%/-82% 陷阱**） |
| `gh_qp_dwzq_shadow_ubl_2020` | 2020-06-19 | `东吴证券` | `alpha_factor` | 3 | — | 上下影线综合因子 UBL（纯净 UBL 复现稳健 IC -0.028；**拦截除零 inf 污染与基准错位 1 月**） |
| `gh_qp_hq_momentum_2021` | 2021-01-27 | `QuantsPlaybook` | `alpha_factor` | 2 | — | 高质量动量中证 500 实证（Mom+换手std+MAX+剔涨停；**审计 1 日错配与 2017–2018 失效**） |
| `gh_qp_vol_ivr_timing_2021` | 2021-03-17 | `QuantsPlaybook` | `timing_regime` | 1 | — | FF3 特异度 IVR 择时审计（**拦截 6 个月成分股前视、非时序 CV 过拟合、阈值倒挂与旧变量串台**） |

### Wave G14：`QuantsPlaybook` / `SellSide-Multifactor-Replication` / Barra / 财通星火 / 海通 L2 收口（16 篇 / 22 卡）
*早停跳过冗余/一致报告清单（节约约 120+ 页重复阅读）：`Quant-Report` 重复星火 01–04、`20221129-华宝证券`（G12 已读）、`20181013-东北 CNE6`（编码损坏+重叠西南 CNE6）、`20190620-渤海 CNE6`（与星火 03+西南 CNE6 一致）、`20180830-中信建投 Barra` & `20201103-中银 CNE5 上`（基础概念重叠）、`海通选股 17 正交`（被光大 10+海通 26 覆盖）、`国信深度学习时序综述`（教材级综述）、`中特估` 9 份主题研报；同时审计纠偏 `Quant-Report/量价_level2/海通证券/` 下误归类的东方证券因子选股 79。*

| `doc_id` | 日期 | 机构 | 领域 | 卡片 | 历史 `rpt_*` 合并 | 标题 / 核心亮点与审计要点 |
| :--- | :---: | :--- | :--- | ---: | :---: | :--- |
| `gh_qp_sws_master13_robert_reich_fcf_2015` | 2015-10-19 | `申万宏源` | `alpha_factor` | 1 | — | 大师系列十三：罗伯·瑞克（Robert L. Renck Jr.）自由现金流选股（**拦截 `close/fcff` $10^9$ 量纲错配、负 FCF 排序反转与跨股 `.rolling(4)` 污染**） |
| `gh_qp_kysec_comment91_ma_convergence_2024` | 2024-04-14 | `开源证券` | `alpha_factor` | 2 | `5584581` | 量化评论 91：均线收敛与发散（**审计 `src/preprocess.py` Decimal 崩溃与 1d 未中性化口径差异**） |
| `gh_ss_fz_hf_empirical_audit_2026` | 2026-01-15 | `SellSide_Multifactor_Replication` | `alpha_factor` | 2 | — | 方正 15 高频因子实证论文与回测代码全审计（`fct_backtest改进版.py` 逐行核验） |
| `paper_msci_cne5_descriptor_details_2013` | 2013-09-01 | `MSCI` | `portfolio_risk` | 1 | — | MSCI Barra CNE5 官方 10 风格 / 21 描述子权威定义圣经 |
| `pdf_swsc_barra_cne6_2019` | 2019-02-26 | `西南证券` | `portfolio_risk` | 2 | `3660259` | Barra CNE6 全面解读与残差 20 日均值/标准差特质 Alpha（`R²=33.63%`） |
| `pdf_boci_barra_cne5_critique_2020` | 2020-11-10 | `中银证券` | `portfolio_risk` | 1 | — | Barra CNE5 思考（下）：市场联动离散度 `Rho` 与 CNE5 调整 $R^2$ 强周期共振（相关 `75%`） |
| `pdf_glsc_barra_cne6_cycle_2021` | 2021-11-27 | `国联证券` | `sector_style_rotation` | 1 | `4685189` | 周期内 Barra-CNE6 适用探析：金融/经济双周期驱动规模与纯成长轮动（警示双边 HP 滤波前视） |
| `pdf_ctsec_spark04_brinson_barra_2019` | 2019-04-10 | `财通证券` | `portfolio_risk` | 2 | `3702720` | 星火 04：始于 Brinson 归于 Barra 收益归因与 Menchero $x\text{-}\sigma\text{-}\rho$ 可加风险归因 |
| `pdf_ctsec_spark07_fmp_alpha_combine_2019` | 2019-09-10 | `财通证券` | `portfolio_risk` | 1 | — | 星火 07：最小波动因子组合映射合成与 Qian 压缩 Max-ICIR 合成（IR `3.58` / 回撤 `5.10%`） |
| `pdf_ctsec_spark10_robust_beta_2020` | 2020-02-18 | `财通证券` | `portfolio_risk` | 1 | — | 星火 10：252 日 EWMA + Vasicek 行业先验贝叶斯压缩 Beta（RMSE `0.477`；标表 3 笔误） |
| `pdf_ctsec_spark11_sue_reversal_2020` | 2020-03-04 | `财通证券` | `alpha_factor` | 2 | `4178972` | 星火 11：PIT 快报+预告 SUE3（IR `3.89`）与反转双变量融合（空头 `-19.12%`；标 D0/D9 文字反写） |
| `pdf_ctsec_spark12_quality_growth_2020` | 2020-03-10 | `财通证券` | `alpha_factor` | 1 | `4183996` | 星火 12：从质量到同比质量增长（IR `2.54` / 回撤 `4.07%` / 2010–2020 全正；复合 IR `2.36`） |
| `pdf_htsec_hf26_weight_ortho_timing_2017` | 2017-10-09 | `海通证券` | `portfolio_risk` | 1 | — | 选股因子 26：Max-IC 加权、FWL 正交与 Qian 条件择时的 Fama-MacBeth OLS 统一等价定理 |
| `pdf_htsec_hf76_dl_hf_mining_2021` | 2021-12-28 | `海通证券` | `ai_ml_infrastructure` | 1 | — | 选股因子 76：30m 高频张量 GRU+NN 周度因子（正交 ICIR `9.26` / 中证 500 指增提至 `31.9%`） |
| `pdf_dfzq_factor79_bigorder_alpha_2021` | 2021-10-27 | `东方证券` | `alpha_factor` | 2 | — | 因子选股 79：逐笔还原早盘大单买入占比与主动大单涨跌幅（**纠偏海通目录误归类**；12m 平滑仍 `7.17%` IC） |
| `pdf_htsec_fintech03_factor_platform_2019` | 2019-06-17 | `海通证券` | `ai_ml_infrastructure` | 1 | `3783814` | 金融科技（三）：递归计算图因子引擎与逐笔 `TotalBidAmount`（正交 RIC IR `3.54`；标表 4 Barra 笔误） |

### Wave G15：`Quant-Report` 光大多因子全系 + 北向机构拆解 + 新闻舆情收口（17 篇 / 24 卡）
*早停跳过一致/已覆盖/基础入门报告清单（节约约 190 页阅读）：开源量化评论（7）/（20）（已于微信 Tier-1 入库 `wx_3255612153_2247486970_1`/`2247493536_1`）、光大多因子 01（测试框架入门）与 27（ESG 概述）、东北证券北向基础 8 因子（已被 2021–2022 深度北向报告及华泰 360 指标拆解覆盖）、光大多因子 14（`RROC`）与 15（`LPNP`）（100% 被光大 26 复现+15 月 OOS 跟踪+全扫描涵盖）。*

| `doc_id` | 日期 | 机构 | 领域 | 卡片 | 历史 `rpt_*` 合并 | 标题 / 核心亮点与审计要点 |
| :--- | :---: | :--- | :--- | ---: | :---: | :--- |
| `pdf_ebscn_mf06_noise_trader_2017` | 2017-11-20 | `光大证券` | `alpha_factor` | 1 | — | 多因子 06：雪球噪音交易者行为偏差 `BE_std_6`（IC `-3.2%`/熊市 `-5.2%`；标正文/表 3 与表 5 数值冲突） |
| `pdf_ebscn_mf12_growth_acc_2018` | 2018-05-27 | `光大证券` | `alpha_factor` | 2 | `3601155` | 多因子 12：成长重构去基数 `NPG_TTM_Re` 与明星稳健加速 `OP_SD`（IR `0.77`/多空夏普 `2.85`；诚实证伪复合 `Comp_G_v2`） |
| `pdf_ebscn_mf19_alpha3_2019` | 2019-04-04 | `光大证券` | `portfolio_risk` | 1 | `3698466` | 多因子 19：光大 Alpha3.0（14 板块 50% `Ind_Funda` 池+对称正交 Max-ICIR；500 增强 IR `3.34`；标表 8/14/16 排版错） |
| `pdf_ebscn_mf20_div_lowvol_2019` | 2019-04-17 | `光大证券` | `alpha_factor` | 2 | `3710078` | 多因子 20：分段日历 `预测 DP`（IR `0.56`）与 Dollar-Bar 信息时钟低波 `Value_D_STD_60`（ICIR `-0.74`/多空 `28.23%`，可直迁期货） |
| `pdf_ebscn_mf26_fin_scan_2019` | 2019-10-18 | `光大证券` | `alpha_factor` | 1 | `3946053` | 多因子 26：8 季时序 OLS 残差全扫描（涵盖 14/15/16 及 OOS `RROC` `3.85%` + 43,472 对挖掘；警示多重检验风险） |
| `pdf_ebscn_mf28_scale_roe_2020` | 2020-01-19 | `光大证券` | `alpha_factor` | 2 | `4145006` | 多因子 28：揭秘盈余公积并推导闭式 `ROE_equity_qoq`（全 A IR `0.664`/夏普 `2.05`/换手 `22%`）与大盘 `ROE_TA(adj)_reg` |
| `pdf_ebscn_mf29_value_timing_2020` | 2020-02-22 | `光大证券` | `timing_regime` | 1 | `4169683` | 多因子 29：诚实证伪 `BP_Z_120` 与估值价差循环择时，建 5 指标 6M 价值打分卡（**审计拦截表 9 vs 表 12 `STD_1000` 符号矛盾**） |
| `pdf_ebscn_mf30_interest_debt_2020` | 2020-02-24 | `光大证券` | `alpha_factor` | 2 | — | 多因子 30：有息负债线性失效但非线性排雷极强（`ILR>50% & NP_qoq<-5%` 超额 `-12.9%`）且 `ILR==0` 叠加业绩趋势年化 `38.4%` |
| `pdf_ebscn_mf31_patent_alpha_2020` | 2020-04-10 | `光大证券` | `alpha_factor` | 1 | `4210114` | 多因子 31：专利 90 因子扫描，`1Y` 发明授权数/合作数月换手 `<7%`（多头超额 `9.84%/12.7%`；单因子 500 增强 IR `0.83`） |
| `pdf_ebscn_mf32_cash_solvency_2020` | 2020-04-23 | `光大证券` | `alpha_factor` | 1 | `4222560` | 多因子 32：现金偿债 `Stability 2` 低相关增量与行业内 `M1` 后 10% 信用排雷（2016+ 年均跑输 `>4%`；标 p.12/表 6 笔误） |
| `pdf_ebscn_mf33_tech_link_2020` | 2020-04-29 | `光大证券` | `alpha_factor` | 1 | `4230727` | 多因子 33：145×145 IPC 专利共现图谱科技关联因子（**重大公式审计：V2 漏乘权重代数等价于度倒数调制反转项**） |
| `pdf_ebscn_mf36_tax_alpha_2020` | 2020-08-07 | `光大证券` | `alpha_factor` | 2 | — | 多因子 36：五大税收科目解构，剔除共线 `IT` 后 `OT_qoq_Z`/`PT2NA_Z`/`PTCF_qoq_Z` 与成长低相关且大盘 300 强劲 |
| `pdf_ebscn_mf37_shareholder_2020` | 2020-09-04 | `光大证券` | `alpha_factor` | 1 | `4331044` | 多因子 37：证伪中性化后翻负的 `IHR`，等权合成 4 维股东大类因子（全 A IC `5.03%`/IR `0.84`/多空 `19.0%`/夏普 `2.93`/10 年全胜） |
| `pdf_ebscn_mf38_fund_conc_2020` | 2020-09-15 | `光大证券` | `sector_style_rotation` | 1 | `4336369` | 多因子 38：公募重仓基尼系数板块轮动（扣滞后超额 `+8.16%`）与集中度择时 `BP`/`Mom_24M-1M`（**附 2021 抱团瓦解反面教训**） |
| `pdf_htsc_northbound_inst_2022` | 2022-10-27 | `华泰证券` | `sector_style_rotation` | 2 | `5031502` | 北向机构拆解 360 指标与 6 事件情绪择时（同比周/双周超额 `15.4%/16.2%`；**警示 2024-08 数据断源、优选名单前视与 5 处勘误**） |
| `pdf_zts_news_sentiment_2020` | 2020-08-24 | `中泰证券` | `alpha_factor` | 1 | — | 通联新闻舆情三重清洗（基本面+强相关+去重提多空至 `8.10%`；**警示 NLP 训练窗 2014–2019 样本内泄漏**） |
| `pdf_cms_news_sentiment_2022` | 2022-09-16 | `招商证券` | `alpha_factor` | 2 | — | 数库新闻情绪中性化（周频 `21.96%`/SR `3.15`；融入 Adaboost 将 300 夏普由 `0.67` 提至 `2.68`；**标日期错位与换手/费率不明**） |

### Wave G16：`Quant-Report` 广发多因子终局清仓（6 篇）+ `huatai-finengi-report` 进阶 AI 系列 100% 收口（11 篇）（17 篇 / 21 卡）
*早停跳过一致/被后续完全涵盖/基础入门报告清单（节约约 300+ 页重复阅读）：(a) 广发多因子：`12/20`（早期 2012–2014 风格均值回归被海通 26/光大 29 覆盖）、`15/17`（2013 样本分类事件表）、`16`（传统 KDJ 指标）及早期基础篇 `1–10/19/21/22/24`；(b) 华泰 AI 系列：`AI15`（早期表格 CNN 已被 AlphaNet AI32/34 全面超越）、`AI16`（分组 TSCV 结论已由本批 `AI19` 全文复验并收编）、`AI18`（调仓频率已由已入库 `AI39` 周频实证延伸）、`AI28`（AI1–27 概览汇总）、`AI35/AI36/AI38`（单/多资产 WGAN/RGAN 已被本批 `AI44` W-DCGAN 9+5 程式化事实横向评测完整涵盖与超越）及早期算法科普 `AI1–9/31/33/40`。*

| `doc_id` | 日期 | 机构 | 领域 | 卡片 | 历史 `rpt_*` 合并 | 标题 / 核心亮点与审计要点 |
| :--- | :---: | :--- | :--- | ---: | :---: | :--- |
| `pdf_gfzq_mf11_turnover_halflife_2012` | 2012-06-29 | `广发证券` | `portfolio_risk` | 1 | `1096079` | 多因子 11：10 因子半衰期实测与信号层最优衰减平滑（EP/SP/BP 换手降 35–37% 保 90–92% IR；股息率 T=9m 换手砍半） |
| `pdf_gfzq_mf13_nonlinear_alpha_2012` | 2012-09-19 | `广发证券` | `alpha_factor` | 2 | — | 多因子 13：三类因子非线性形态识别，三次多项式映射（6 因子 IR `0.86->1.48`）与 10 组条件哑变量交互（换手年化 `22%->36%`） |
| `pdf_gfzq_mf14_contextual_alpha_2012` | 2012-11-16 | `广发证券` | `alpha_factor` | 1 | — | 多因子 14：千股千面情景加权矩阵 $f_i=F_i' C d_i$（分层强度 DEV 拆 12 情景，2007–2012 连续 6 年全胜等权；标 3 处排版勘误） |
| `pdf_gfzq_mf18_attr_dynamic_2013` | 2013-09-02 | `广发证券` | `portfolio_risk` | 1 | — | 多因子 18：有效分档 $F_i$ vs 组合实际分档 $G_i$ 暴露稀释归因与逐步回试挽回（多头 IR `1.47->1.65`/胜率 `65.6%->71.9%`） |
| `pdf_gfzq_mf23_hedge_timing_gap_2015` | 2015-04-14 | `广发证券` | `microstructure_execution` | 1 | — | 多因子 23：亿元级 Alpha 对冲 30 种期现同步执行矩阵（异步 VaR 达 `-2.45%`，全天同步 `S9-F3` 最省、收盘同步 `S10-F2` 波动最小） |
| `pdf_gfzq_mf25_slp_reversal_2015` | 2015-08-27 | `广发证券` | `alpha_factor` | 1 | `1347695` | 多因子 25：因果分段斜率反转 `SLP`（多空 `67.24%`/IR `3.36` 碾压 5 日反转；**审计拦截 p.21 误加绝对值与缺失 $\delta_P$ 参数**） |
| `pdf_htsc_ai10_cycle_rf_2018` | 2018-03-20 | `华泰证券` | `ai_ml_infrastructure` | 1 | — | AI10：证明线性模型因 $z_1\cdot x_i=0$ 无法宏观择时，深 RF + 6m 短窗融合三周期（N=4 超额 `22.51%`/IR `3.18`；警示零费/端点漂移） |
| `pdf_htsc_ai11_stacking_2018` | 2018-05-03 | `华泰证券` | `ai_ml_infrastructure` | 1 | `5931044` | AI11：异质算法×异质窗口 Stacking（`XGB72m+LR6m`，S=Sharpe/Corr；MDD `23.28%->8.92%`/IR `3.70`/多空 SR `5.03`；标 2m 空窗缺陷） |
| `pdf_htsc_ai12_feat_sel_2018` | 2018-07-25 | `华泰证券` | `ai_ml_infrastructure` | 1 | `5931043` | AI12：6 大特征选择实证，`F+FPR` 提 500 增强至 `17.78%`/IR `2.78`（证伪 L1-SVM/RF 给树做前置筛选，精选池增益 `<3%`） |
| `pdf_htsc_ai13_custom_loss_2018` | 2018-08-02 | `华泰证券` | `ai_ml_infrastructure` | 2 | `5931042` | AI13：自定义 XGBoost `grad/hess` 换手惩罚损失（$\lambda=0.1$ 降换手 `8.2pp` 且超额升至 `17.73%`；**捕获 p.6 FP/FN 定义完全写反**） |
| `pdf_htsc_ai17_labeling_2019` | 2019-03-13 | `华泰证券` | `ai_ml_infrastructure` | 2 | `3676160` | AI17：100 种子标注实证，XGBR 胜 XGBC、风险标签精准对齐、多标签 `XGBR-Combine` 1% 偏离 IR `3.16`/Calmar `3.87`/种子方差降 21% |
| `pdf_htsc_ai19_bootstrap_2019` | 2019-04-22 | `华泰证券` | `ai_ml_infrastructure` | 1 | `3713163` | AI19（收编 AI16）：分组 TSCV + 三层 Bootstrap RM-ANOVA（月份抽样 Top std `13.45%`；**捕获图 55 夏普算高 5 倍至 `3.13` 重大 Bug**） |
| `pdf_htsc_ai20_randseed_2019` | 2019-04-29 | `华泰证券` | `ai_ml_infrastructure` | 1 | `3722628` | AI20：4 模型×100 种子（ANN 极差 `>1.5–2%` 必须多因子集成）与 XGB 四源 CV 全景（回测期 `63.34%` >> 种子 `1.25%`） |
| `pdf_htsc_ai27_xai_shap_2020` | 2020-02-06 | `华泰证券` | `ai_ml_infrastructure` | 2 | `4157154` | AI27：6 大 XAI 与 TreeSHAP 解剖黑箱（`return_12m` 非对称 U、`rating_average` 反转追涨交互、`6` 零贡献剪枝；标图 15 笔误） |
| `pdf_htsc_ai37_news_bert_2020` | 2020-10-22 | `华泰证券` | `alpha_factor` | 1 | `4356032` | AI37：清洗新闻 30d 衰减因子（300 RankIC `6.13%`/多空 `18.73%`）+ 轻量 `RoBERTa-tiny-clue`（28.3MB/Acc `0.9826`）+ Google LIT |
| `pdf_htsc_ai43_factor_view_rf_2021` | 2021-03-10 | `华泰证券` | `ai_ml_infrastructure` | 1 | `4455714` | AI43：Cython 魔改 sklearn 顶层先验深度约束随机森林（800 价值/成长/质量 d=3 年化 `14.1–14.6%`；**审计缺失 d=0 无约束对照**） |
| `pdf_htsc_ai44_wdcgan_2021` | 2021-04-13 | `华泰证券` | `ai_ml_infrastructure` | 1 | `4482314` | AI44（收编 AI35/36/38）：去 Tanh 全卷积 `W-DCGAN` 9+5 程式化事实严测唯一通过 Hurst>0.5（**捕获伪代码 3 Bug + 图 38 漏开根号**） |

### Wave G17：`huatai-finengi-report` 非 AI 经典终局收口（协方差/风控/周期/择时/行业轮动/FOF，18 篇 / 24 卡）
*早停跳过已精读/一致/被后续升级篇涵盖/非量化长尾清单（节约约 280+ 页重复阅读）：(a) 经 SQLite 标题精准核对跳过 **28 篇已精读原件**（BL 行业配置、周期择时 3、周期 13、因子周期 2、多种风险溢价、CTA 风险平价、基本面轮动 6/7/8/9/11、FFScore、多因子 2/4/5/6/10/11/12/13、高阶矩 MVO、指增汇总、牛熊指标、行业轮动 8/11/12、风险平价误区、风险预算度量/分配、黄金短期）；(b) 读首页目录即早停跳过被后续升级篇完整涵盖或高度重叠的报告：`行业轮动 9：景气度`（被已精读 `基本面轮动 8` 取代）、`基本面轮动 10：指数增强(1)`（被已精读 `基本面轮动 11(2)` 覆盖）、`行业轮动 6`（被本批 `行业轮动 7` 全面升级收编）、`基钦周期的长度会缩短吗？`（被本批 `如何有效判断真正的周期拐点？` 深化取代）、`阳历月份效应(1)`（被本批 `农历月份效应(2)` 对比涵盖）、`Brinson 归因`（与 G14 `财通星火 04` 重叠）、`多因子 7 资金流向`（被海通 59/69/76、东方 79、方正 15 覆盖）、`MOM/基金筛选全流程框架`（宏观工作流综述，不如本批 4 篇定量 FOF 建模硬核）及 `基本面轮动 1–5`、`基本面选股 1–10`、`基金定投 1–4`、`周期起源 1–10` 与定期市场回顾。*

| `doc_id` | 日期 | 机构 | 领域 | 卡片 | 历史 `rpt_*` 合并 | 标题 / 核心亮点与审计要点 |
| :--- | :---: | :--- | :--- | ---: | :---: | :--- |
| `pdf_htsc_ind01_pcr_rotation_2017` | 2017-11-07 | `华泰证券` | `sector_style_rotation` | 1 | `3988611` | 行业轮动 01：六板块周频交叉传导 PCR（242w 多空 `28.68%`/SR `1.51`/纯 Alpha `17.32%`，Top1 超额 `16.55%`；标零费与星号图例反写） |
| `pdf_htsc_lunar_month_effect_2018` | 2018-03-27 | `华泰证券` | `timing_regime` | 1 | — | 月份效应 02（收编阳历对照）：Newey-West HAC 证实农历春节月（腊月十八–正月十八 500 `+7.86%`, p=0.00）与农历五月全线暴跌（8 指数全 p<0.10）；标图 8 终止日笔误 |
| `pdf_htsc_cyc11_turning_point_2018` | 2018-05-07 | `华泰证券` | `timing_regime` | 1 | — | 周期 11：严证差分相位领先定理 $\Delta n=(T-2n)/4$（同比精准领先 42m 基钦拐点 `4.5m`，高斯/交叉谱验证 <5% 偏差；**捕获 p.13 $n=1\to 9$m 算术 Bug**） |
| `pdf_htsc_ind03_fin_quality_2018` | 2018-08-17 | `华泰证券` | `sector_style_rotation` | 2 | `3571826` | 行业轮动 03：98 行业财务因子 PIT 扫描；不对齐个股合成 `ROE_TTM_QoQ×负债率同比` 超额飙至 **`12.06%`/IR `1.67`/胜率 `84%`**，对齐营收×不对齐毛利率 **`9.44%`/IR `1.29`** |
| `pdf_htsc_fund_pos_reg_2018` | 2018-10-18 | `华泰证券` | `asset_allocation_fof` | 1 | — | 回归法公募仓位测算（30d 窗收敛；Lasso/逐步精度最优、岭回归严重高估 `+13%–19%`；**捕获图 4/5 与 11/12 Lasso 差值算术冲突与缺失非负约束**） |
| `pdf_htsc_ind04_mom_enhance_2018` | 2018-10-23 | `华泰证券` | `sector_style_rotation` | 2 | `3547053` | 行业轮动 04：证伪普通行业动量（OOS `-1.88%`/留存 `7.92%`）；连续性复合 `Sharpe(160d)×LowMaxR(58d)` OOS 超额 **`7.92%`/IR `1.27`/留存 `85.1%`**，`DistMom(49d)×LowMstd(31d)` 留存 `77.0%` |
| `pdf_htsc_ind05_val_rotation_2018` | 2018-11-29 | `华泰证券` | `sector_style_rotation` | 1 | `3524334` | 行业轮动 05：诚实证伪 9/10 单行业估值（BP `-5.6%/-6.4%`）及 PB-ROE（59.9% 负斜率）；规则二×营收超额 `7.35%`（**重大审计：拦截规则二/三 2010–2018 全样本前视偏差**） |
| `pdf_htsc_factor_cyc03_smb_macro_2019` | 2019-03-25 | `华泰证券` | `sector_style_rotation` | 1 | `3688171` | 因子周期 03：SMB 200m 长波主导（$R^2=0.7317$ vs 42m `0.0067`）、7 国 10Y 利率全球流动性驱动，揭示 `HS300/ZZ500` 受 35.55% 金融权重畸变非纯 SMB |
| `pdf_htsc_low_open_anomaly_2019` | 2019-05-13 | `华泰证券` | `timing_regime` | 2 | `3760630` | A 股低开异象：现货 T+1 隔夜 `-19.3%~-25.1%`（500/创 ETF 半仓 T+0 超额 `+10.46%/+14.78%` @3bp），而 IF/IH/IC 逆向**高开 `+16.7%–17.0%`**（SR `1.33–1.71`）；警示微盘 ETF 价差陷阱 |
| `pdf_htsc_ind07_cycle_fof_v2_2019` | 2019-05-14 | `华泰证券` | `asset_allocation_fof` | 2 | — | 行业轮动 07（升级收编 06）：Roncalli 凸风险预算 **Newton(`0.25s`)/CCD(`0.35s`)** 碾压 SQP(`>2000s`) + 无杠杆目标波动（7.5% 版年化 `12.39%`/SR `2.19`/MDD `-6.61%`/15 年全正） |
| `pdf_htsc_cyc_true_turn_2019` | 2019-07-11 | `华泰证券` | `timing_regime` | 1 | `3807681` | 周期深化篇（收编《基钦周期会缩短吗》）：19 国 6 轮实测 `42.0m±7.9m` 强均值回复（65%–76%），预警中短周期反向叠加 `~34m` 伪底双底陷阱（前瞻印证 2020-03） |
| `pdf_htsc_ind10_cov_uncond_2019` | 2019-11-05 | `华泰证券` | `portfolio_risk` | 1 | `3970141` | 行业轮动 10：13 种无条件协方差按 $p/n$ 阈值横评（多资产目标波动 `LsI` 第一，高维个股 `LsMARKET/NLsQuEST/POET-W1` 将 200 股波动从 37.5% 砍至 18.5%；标图 43 数值尖峰） |
| `pdf_htsc_bond_trend_alloc_2020` | 2020-05-25 | `华泰证券` | `asset_allocation_fof` | 1 | `4249280` | 债券趋势反事实压力测试：斜率 $k:1\to -1$ 使 RP 崩至 `0.31%/SR 0.12`、CPPI 死亡螺旋 `-0.80%`、周期轮动免疫稳居 `8.44%–9.69%`（标回测起止与 3 倍回撤警示） |
| `pdf_htsc_fund_ability_boot_2020` | 2020-07-29 | `华泰证券` | `asset_allocation_fof` | 1 | `4294691` | 基金选股择时定量（T-M/H-M/C-L + FF5 残差 Bootstrap，中位 Alpha `2.2%`；**重大审计：条件显著分母陷阱、日频 `t(alpha)` 虚高至 98–113、独立抽样夸大实力占比与 4 处公式笔误**） |
| `pdf_htsc_fund_persist_2020` | 2020-10-15 | `华泰证券` | `asset_allocation_fof` | 1 | `4351001` | 基金业绩持续性：发现半年度 0.5y 最强、Alpha/Sharpe 呈 U 型（中庸 20%–80% 最稳），三类 FOF 年化 `16.4%–17.6%`（**重大审计：样本内外重叠、2 月披露前视、MDD 符号与 p.23 夏普矛盾**） |
| `pdf_htsc_fund_style_sds_2020` | 2020-10-21 | `华泰证券` | `asset_allocation_fof` | 1 | `4355140` | 双轴风格稳定选基（RBSA SDS + HBSA 板块不漂移，3/1 & 9/1 滞后调仓，8 池全胜基准；**重大审计：次新基垄断前 20 中 14 席、Sharpe 漏非负约束、p.9 自相矛盾与缺失量化统计表**） |
| `pdf_htsc_ind13_cov_cond_2020` | 2020-10-27 | `华泰证券` | `portfolio_risk` | 1 | `4359622` | 行业轮动 13：条件协方差 7 大全球资产池横评——`Barra USE4S` 赢最小波动、`LsI/LsCORR` 赢权益目标波动、**`DCC-GARCH` 赢全球商品/全球国债与国内 14 大类限空最小波动** |
| `pdf_htsc_sentiment_timing_2021` | 2021-02-04 | `华泰证券` | `timing_regime` | 3 | `4583076` | 情绪面 21 指标择时横评：`IC00/IF00` 年化基差 Aberration（SR **`1.93`/MDD `2.60%`/PBO `10%`** & SR `1.56`）、`50ETF` OI PCR YOY（`13.75%`/SR `1.09`）与成交额广度 CMO/DMA 胜出（标图 17/37 勘误） |

### Wave G18：2025–2026 前沿靶向增强（做市逆向选择 / CFM 微结构与 Tick Size 短趋势失效 / 商品曲线价差 / 非高斯协方差与四阶矩风险，12 篇 / 36 卡）
| `doc_id` | 日期 | 机构 | 领域 | 卡片 | 外部 ID | 标题 / 核心实证与落地亮点 |
| :--- | :---: | :--- | :--- | ---: | :---: | :--- |
| `arxiv_2502_18625` | 2025-02-25 | `Oxford_Man` | `microstructure_execution` | 3 | `arXiv:2502.18625v2` | The Market Maker's Dilemma（Binance BTCUSDT 实盘实验揭示成交率与逆向选择负相关；朴素做市 SR `-109.0`，反向反转 LR/RF 提至 `+11.97/+26.12`，标依赖 `0.5bp` 返佣与 §7.1 笔误） |
| `arxiv_2610_21510` | 2026-10-15 | `nuconstruct` | `microstructure_execution` | 3 | `arXiv:2610.21510v1` | How Much Screening Buys a Second?（厚尾跳空下 12s 场所须筛选 `84.5%–87.8%` 知情流才能追平 1s，顺逆趋势差 `-11.1 bps`；可预测漂移应重定中心而非加宽价差） |
| `arxiv_2510_26438` | 2025-10-30 | `UCL_JPMorgan` | `microstructure_execution` | 3 | `arXiv:2510.26438v2` | Impulse Control MM in Hawkes LOB（双网络 PPO+SIL 模拟 SR `31.54/28.81` 但 4bp 成本崩至 `-5.67/-25.22`；揭示指数核 MO-Hawkes 诱发 Pump & Dump 套利漏洞） |
| `arxiv_2507_06345` | 2025-07-08 | `ETH_Zurich` | `microstructure_execution` | 3 | `arXiv:2507.06345v2` | RL Execution with Market & Limit Orders（Logistic-Normal Actor-Critic 联合配市价/5 档限价/撤单，胜 TWAP `+0.33~+1.68` ticks/手，高适配 CTP 500ms 快照） |
| `arxiv_2607_01550` | 2026-07-02 | `CFM_Paris` | `microstructure_execution` | 3 | `arXiv:2607.01550` | Is Trend Still Your Friend?（101 期货 1995–2025 含中国商品：**归一化 Tick Size `ρ̄` 是短趋势生死分水岭**——ST 品种崩塌至 ~0，LT 稳守 `1.0–1.2`，被动挂单无法挽救） |
| `arxiv_2506_07711` | 2025-06-09 | `CFM_Paris` | `microstructure_execution` | 3 | `arXiv:2506.07711` | Square-root Impact, Order Imbalance & Vol（广义幂次失衡 `I^a` 峰值在股票 `a*≈0.5` vs 大 Tick 期货 `a*≈1.0`；跨元订单记忆 `γ_×=1-2β≈0.6`） |
| `arxiv_2509_21244` | 2025-09-25 | `CFM_Paris` | `microstructure_execution` | 3 | `arXiv:2509.21244` | Multivariate Quadratic Hawkes II（仅用 1m OHLC 即可校准！发现 E-mini 跨 Zumbach、股油 `-0.28~-0.30` 与股债 `+0.14~+0.19` 同步实现协方差反馈） |
| `arxiv_2612_31148` | 2026-12-18 | `Wells_Fargo` | `ai_ml_infrastructure` | 3 | `arXiv:2612.31148` | Beyond DeepLOB: PVSLOB & VGLOB（FiLM 原始价差+OBI 门控领跑 `k=10/50` 达 `81.38%/90.91%`，三流 BiN 量价分离领跑 `k=100` 达 `92.41%` 且反转误差降 `58%`） |
| `arxiv_2610_28071` | 2026-10-20 | `Univ_Copenhagen` | `derivatives_arb` | 3 | `arXiv:2610.28071` | Arithmetic Commodity Futures & CSO（WTI 算术 HJM 状态降半支持负油价与 CSO 半闭式；VC3 降 CSO MAE `37.6%→14.5%`，无模型 Bachelier 去相关性直迁 CTA） |
| `arxiv_2509_13923` | 2025-09-17 | `CFM_Paris` | `portfolio_risk` | 3 | `arXiv:2509.13923` | Holdout CV for Non-Gaussian Cov（Weingarten 积分揭示厚尾惩罚放大 `(3γ-1)/2` 倍，`k_opt ~ c√n`；高 `γ` 市场严禁默认 10% 测试切分；标 Eq.91–93 笔误） |
| `arxiv_2612_04096` | 2026-12-08 | `Valeyre_Research` | `portfolio_risk` | 3 | `arXiv:2612.04096` | Correlation Matrix Diffusion（10–50d 相关扩散由特征向量旋转主导；固定长期相关阵 `C_p0`+OU 因子方差 FCL 平均排名 **`1.2`** 碾压 Wishart `4.5`/WF `5.3`） |
| `arxiv_2612_01061` | 2026-12-01 | `UNSW_UTAustin` | `portfolio_risk` | 3 | `arXiv:2612.01061` | Portfolio Fourth Moments in Sign-Sym Basis（去对角无偏 `U`-统计量；但 1970–2026 实证单参数椭圆基准 `κ̂(w'Sw)^2` 在 `T≤4000` 排第 1 达 16/24 次，警示短块 MoM 负偏） |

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

### 3.4 Wave G6–G17 收口增量高 ROI 落地补全（2026-12-22 终局收口）
- **`Futures`（期货 CTA / 多资产配置）**：
  - `pdf_htsc_ind07_cycle_fof_v2_2019` + `pdf_htsc_ind13_cov_cond_2020`：Roncalli 凸风险预算 CCD 求解器（29 资产 `0.35s`）搭配 `DCC-GARCH` 条件协方差（全球商品/国债组第一）与 `LsI` 无条件收缩；
  - `pdf_htsc_sentiment_timing_2021` + `pdf_htsc_low_open_anomaly_2019`：`IC00/IF00` 年化基差 Aberration 择时（SR `1.93` / PBO `10%`）与股指期货隔夜高开异象在 2019 降费后的 OOS 衰减检验；
  - `gh_qp_zts_icu_ma_timing` + `pdf_ebscn_mf20_div_lowvol_2019` + `arxiv_2106_08420` + `arxiv_2309_00875`：Siegel 重复中位数在线滤波器（期货低费端）、Dollar-Bar 信息时钟波动率、TVP-DMS 动态动量学习与 Brent–INE–WTI 协整 HMM；
  - `pdf_htsc_cyc11_turning_point_2018` + `pdf_htsc_cyc_true_turn_2019` + `pdf_htsc_bond_trend_alloc_2020`：$\Delta n=(T-2n)/4$ 同比相位领先定理与去债券趋势依赖压力测试。
- **`Ashare_LFT`（A 股选股 / 行业轮动 / AI 基础设施）**：
  - 行业轮动与配置：`pdf_htsc_ind03_fin_quality_2018`（PIT 不对齐 `ROE_TTM_QoQ×负债率同比`）、`pdf_htsc_ind04_mom_enhance_2018`（`Sharpe(160d)×LowMaxR(58d)` 留存 `85.1%`）、`pdf_htsc_fund_rot08_prosperity_ind` / `09` / `11`（景气+拥挤+指增落地）；
  - AI/ML 工程基建：`pdf_htsc_ai11_stacking_2018`（异质窗口 Stacking `XGB72m+LR6m`）、`pdf_htsc_ai13_custom_loss_2018`（换手惩罚 XGBoost 损失）、`pdf_htsc_ai17_labeling_2019`（多目标标签 `Ret+IR+Calmar` 集成）、`pdf_htsc_ai19_bootstrap_2019`（分组 TSCV + 三层 Bootstrap RM-ANOVA）、`pdf_htsc_ai27_xai_shap_2020`（TreeSHAP 归因与剪枝）；
  - 因子与风控增补：`pdf_ctsec_spark07`/`10`/`11`/`12`（FMP 压缩合成/Vasicek Beta/PIT SUE3/质量增长）、`pdf_ebscn_mf12`/`28`/`30`/`37`（`OP_SD`/`ROE_equity_qoq`/有息负债排雷/股东四维）、`pdf_gfzq_mf11`/`13`/`14`/`25`（半衰期平滑/多项式非线性/情景加权/无绝对值 SLP）、`gh_ss_fz_hf_empirical_audit_2026`（2021–2025 方正 15 因子基线与 2024–2025 衰减警示）。
- **`hft_maker`（高频执行与微观结构）**：
  - `pdf_htsec_hf75_lob_recon` / `hf85` / `dfzq_factor79`（LOB 还原与逐笔主买/大单隐藏信息）、`arxiv_2309_11400` / `arxiv_2009_07892`（10 档 LOB Transformer vs LSTM 与日内订单轨迹最优执行）、`pdf_gfzq_mf23_hedge_timing_gap_2015`（期现同步执行矩阵）。
- **FOF 选基与风险护栏**：
  - `pdf_htsc_fund_ability_boot_2020` / `fund_persist_2020` / `fund_style_sds_2020` / `fund_pos_reg_2018` 均含已知审计算法缺陷（对应卡片已标 `impl_bug_flagged`）：实盘前必须改用 Fama-French (2010) 联合日期块 Bootstrap、加入 `>=3y` 存续门槛、非负约束 RBSA 与贝叶斯胜率收缩，并剔除 2 个月财报披露前视。

### 3.5 Wave G18 前沿靶向增强落地清单（2026-12-24）
- **`hft_maker`（高频做市与执行）**：
  - `arxiv_2610_21510`（无高斯假设的盈亏平衡半价差与中心重定定理：有漂移 alpha 应平移报价中心而非加宽双边价差）+ `arxiv_2502_18625`（慢周期 1–5s 反转筛选逆向选择毒流）+ `arxiv_2510_26438`（timing-gate + action 拆分 + SIL 仿真的幂律核无套利约束）；
  - `arxiv_2612_31148`（VGLOB 原始价差+OBI FiLM 门控 + PVSLOB 三流 BiN 量价分离）+ `arxiv_2507_06345`（5 档快照 Logistic-Normal 混合市价/限价执行）；
  - `arxiv_2506_07711`（大 Tick 期货改用 `a*≈1.0` 失衡，小 Tick/股票用 `a*≈0.5` 凹失衡）+ `arxiv_2509_21244`（仅 1m OHLC 即可校准的跨品种 Zumbach 与实现协方差反馈）。
- **`Futures`（CTA Tick-Size 机制筛选与商品曲线）**：
  - `arxiv_2607_01550`：立刻对国内 40+ 商品与股指/国债期货计算滚动波动率归一化 Tick Size `ρ̄`，作为短周期趋势策略准入/分仓核心开关（避开 ST 失效区）；
  - `arxiv_2610_28071`：无模型 Bachelier 跨期去相关性指标 `s_CS^2/(2*s_1^2)` 与曲线斜率协同监控月差拥挤度。
- **`Ashare_LFT`（协方差 / 相关扩散 / 尾险风控）**：
  - `arxiv_2509_13923`（按真实峰度 `γ` 调整 Holdout 测试集比例，避免高厚尾市场误用默认 10% 切分）+ `arxiv_2612_04096`（固定长期因子相关阵 + OU 因子条件方差 FCL 动态更新，避开高维相关系数过拟合）+ `arxiv_2612_01061`（滚动四阶矩首选单参数椭圆收缩基准而非短块 MoM）。

### 3.6 Wave G19 顶级买方量化与 BIS 实证论文靶向增补（2026-12-25）
> 来源：Global Research Hub（`global-research-hub.mikkozhu592122.chatgpt.site`）3,116 篇公开目录中精选去重、开放直连且经全文/图表核验的 **22 份 PDF**（跳过 ~90% 定性宏观快评与年度展望；NBER/MS/Man 因订阅墙/WAF 跳过未绕过）。`buy_side_quant` Tier-1 由 12 篇翻倍至 **26 篇**，`asset_allocation_fof` 18→**24 篇**，`timing_regime` 63→**73 篇**，`portfolio_risk` 56→**59 篇**；新增 **60 张**卡片（含 **13 张**可执行 DSL）。
- **`Futures`（国债期货 / 商品 CTA / 跨资产宏观状态）**：
  - **国债与利率曲线**：`aqr_ilmanen_2025_yield_curves_mean_rev`（10Y-3M 斜率与均值回归利率预期）、`aqr_ilmanen_2025_treasury_yields_survey`（调查数据拆解期限溢价 vs 预期实际短端利率）、`bis_2026_rmb_bond_foreign_part`（人民币债市境外参与结构与 CGB–UST 周度相关性转负）、`bis_wp1404_dollar_funding_term`（美元融资 CIP 期限结构与极端 Repo 倒挂）；
  - **商品 CTA / 黄金 / 原油 / 宏观冲击**：`aqr_2025_hold_the_dip`（196 网格证伪逢低买入 vs 熊市 SG Trend 凸性）、`aqr_2026_inflation_redux`（通胀回归下风险均衡商品+多元趋势组合与 Exhibit 11 鲁棒权重）、`cfm_2021_inflationary_regimes_assets`（7Y 滚动 CPI 水平/加速度四象限资产表现）、`bis_wp1401_china_shocks_inflation`（中国需求冲击驱动全球大宗与运价的 SVAR/LP 证据）、`bis_wp1380_gold_geopolitics_fin`（低 FCI/信用利差状态下黄金对地缘冲击的非线性响应）、`bis_wp1389_oil_discoveries_news`（大型油田发现新闻冲击与汇率制度通胀传导）；
  - **尾部与另类分散**：`aqr_ilmanen_2025_diversifying_alts`（EMN+Macro 低相关与私募后视镜警示）、`bis_wp1398_monetary_tail_events`（双隐变量学习下的尾部通胀非线性放大）、`bis_wp1406_fx_tariff_liberation`（解放日外汇高频成交与关税冲击拆解）。
- **`Ashare_LFT`（因子择时 / 组合构建 / 集中度 / 周期切换）**：
  - **因子预测与组合设计**：`twosigma_2019_forecasting_factor_returns`（5 个正溢价宏观因子与截面均值收缩预测）、`dfa_multiple_premiums_comb_vs_integ`（多因子整合 vs 混合的抵消倾斜与换手优势）、`dfa_weighting_systematic_equity`（非价格赋权隐含微盘暴露与 FF5 α 坍缩警示）、`deshaw_2026_concentration_game`（高集中度对主动 breadth 与风险贡献的压缩效应）；
  - **状态识别与跨市场配置**：`duke_harvey_2026_regimes`（7 变量欧氏距离非参数状态择时，视觉核验 CMA 失效与铜-货币政策相关）、`verdad_countercyclical_allocation`（HY 利差+利率曲线周期切换与 200DMA 趋势叠加防回撤）、`gpif_2026_term_spread_erp`（MODWT 小波分解期限利差预测 ERP 及 QE 后失效检验）、`gpif_2025_macro_news_returns_risk`（因果极差标准化宏观惊喜与协方差分解）、`gpif_2021_alt_asset_replication`（低 EV/EBITDA 公募资产复制 PE 与 Okunev-White 去平滑）。

### 3.7 Wave G20 期权/GEX/商品/转债/做市前沿与 Global Research Hub 封箱（2026-12-25）
> 通道 A + B + D 联打，新增 **29 篇 Tier-1 精读 + 83 张卡片（15 张可执行 DSL）**；`derivatives_arb` 由 14→**24 篇**、`microstructure_execution` 21→**25 篇**、`buy_side_quant` 26→**34 篇**、`academic_paper` 126→**155 篇（113 家机构）**；Global Research Hub 高信号开放 PDF 已 **100% 封箱完毕**。
- **通道 A（15 篇 arXiv 2024–2026 衍生品/商品/转债/德债微观前沿）**：
  - **G20-A1 期权 VRP/0DTE/因子动物园（5 篇/14 卡）**：`arxiv_2608_24786`（0DTE SPXW LTR + 保证金感知仓位，修正了作者旧作公式笔误）、`arxiv_2609_31263`（137 期权因子去多重共线性后 4 个存活，但警惕 `λ_s>0` 与负原始收益共存）、`arxiv_2609_19102`（v4 永续方差互换闭式进出场阈值）、`arxiv_2508_16598`（Put-Writing Kelly/VIX 仓位，视觉实锤原文 6 处公式笔误）、`arxiv_2608_20020`（共动重构溢价，非标准方差互换有效）。
  - **G20-A2 Deep Hedging / 波动率曲面 / 中国可转债（5 篇/15 卡）**：`arxiv_2605_21696`（Deep Hedging 符号蒸馏与 2022/2023 制度失效审计）、`arxiv_2612_30542`（FNUG 因子中性更新门控，零空间投影是核心增益）、`arxiv_2610_25671`（AddMart 无套利曲面重构）、`arxiv_2610_33453`（中国可转债面板预测现实检验：随机游走击败所有基线，5 只妖债占正向误差 74.4%）、`arxiv_2605_12189`（v2 路径依赖下修/强赎深度学习定价，提示未含 PB/股东大会地板）。
  - **G20-A3 商品期权/月差/换月/季节性/德债期货 LOB（5 篇/15 卡）**：`arxiv_2609_27138`（CME CVOL 大豆曲面驱动随机 Vol-of-Vol）、`arxiv_2606_25811`（层级图月差策略，品种内 `g_UU` 占 IR 的 89.6%，零成本盈亏平衡仅 `1.86 bps`）、`arxiv_2612_04031`（v2 换月连续合约令纸面夏普 `2.58–3.06` 坍缩至 `0.00–0.36`、50%–57.1% 排序翻转）、`arxiv_2609_12227`（商品季节性 SSA 0/18 通过 Holm 检验）、`arxiv_2401_10722`（Eurex 德债期货 L2+成交撤单匹配与无量纲 Tick 充裕度指标）。
- **通道 B（10 篇 Global Research Hub 封箱尾货）**：
  - **G20-B1 买方量化收口（5 篇/13 卡）**：`aqr_ilmanen_2025_objective_expected_returns`、`cfai_ilmanen_2026_return_expectations`（140 页 CFA 专著）、`aqr_asness_2024_less_efficient_mkt`、`acadian_ai_systematic_investing`、`rafi_arnott_2026_trifecta_indexing`（视觉补回全部 6 张漏提实证表）。
  - **G20-B2 机构 AI/利率溢出/离岸 FX（5 篇/14 卡）**：`arxiv_2408_02784`（Andrew Lo LLM 行为偏差效用映射）、`amundi_2026_agentic_ai_finance`（64 页智能体金融综述）、`amro_2026_ust_supply_asean3_yields`（美债供给对 ASEAN+3 国债收益率溢出）、`bis_wp1383_offshore_forwards_em_fx`（NDF 信息份额：IDR 69% / KRW 51% / CNY 18%）、`bis_wp1395_marco_bis_agentic_econ`（BIS 计量智能体复现基准）。
- **通道 D（5 个新 GitHub 仓库 → 4 篇代码级审计精读 / 12 卡，抓出多项致命 Bug）**：
  - `gh_hftbacktest_nkaz001`（Rust/Numba 队列位置+延迟+GLFT/OBI，实测 BTCUSDT OBI 收益 `1.39bp→0.86bp→0.44bp` 衰减与 `prob.is_nan()` 隐患）；
  - `gh_pfhedge_pfnet`（PyTorch Deep Hedging 框架，抓出 `rough_bergomi.py` `T!=1` 缩放 Bug 与 Heston 文档/QE-M 差异）；
  - `gh_sgx_full_orderbook_hft`（6 个核心 Python 2 Notebook，抓出 4 处标签泄漏/前视/未清洗均值填充）；
  - `gh_svi_vol_surface_python_2026`（数值实锤复现 `Arbitrage-Free-Volatility-Surface` COS Heston 5.5 倍定价错误 `57.3810` vs `10.4506` 与蝶式套利误判、`FlashAlpha` 错误 Lee 上界与方差互换漏项；相关 3 张卡诚实标记 `impl_bug_flagged`）。
