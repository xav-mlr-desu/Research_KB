---
schema_version: '2.0'
doc_id: bis_wp1395_marco_bis_agentic_econ
title: 'MaRCo@BIS: AI-agentic econometric analysis for central bankers'
source_type: academic_paper
institution: BIS
institution_type: independent_research
source_channel: BIS Working Papers
series: BIS Working Papers No 1395
authors:
- Marco Lombardi
- Taejin Park
- Fernando Perez-Cruz
report_date: '2026-11-01'
year: '2026'
publish_date: '2026-11-01'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- rates_bond
applicable_assets:
- rates_bond
- futures_treasury
- futures_commodity
- futures_index
- fx_crypto
- multi_asset
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: adapt_needed
  futures_index: adapt_needed
  futures_treasury: adapt_needed
  etf_lof: adapt_needed
  convertible_bond: not_applicable
  options: not_applicable
research_domain: ai_ml_infrastructure
strategy_tracks:
- macro_cycle_clock
- treasury_rates_curve
- dl_rl_gp_mining
economic_l1:
- ml_composite_meta
- macro_cross_asset
economic_l2:
- multi_factor_combiner
- growth_inflation_credit
- liquidity_rates_fx
input_freq: monthly_quarterly
holding_horizon: multi_horizon
data_tiers:
- rates_macro_indicators
- alt_text_nlp_graph
reproducibility: needs_feature_eng
methodology:
- nlp_llm
- symbolic_gp_agent
- statistical_econometric
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- BIS:WP1395
source_url: https://www.bis.org/publications/working-paper-1395-marcobis-ai-agentic-econometric-analysis-central-bankers
digest_rel_path: digests/2026/BIS/2026-11-01_bis_wp1395_marco_bis_agentic_econ.md
abstract: 国际清算银行（BIS）发布开源宏观计量智能体框架 MaRCo@BIS（MAcroeconometric Research Companion，Apache-2.0 协议），旨在将过去半个世纪停留在“估计自动化”的计量软件推进到受治理的“模型设定层自动化”。框架由三层纯文本与经测试代码资产组成：12 个工作流技能（skills）、30 条对照原文逐页核验的经典结构化模型字典（涵盖 Sims 1980、Litterman 1986、Uhlig 2005、Kilian 2009、Jordà 2005 LP、Primiceri 2005 TVP-VAR、Diebold-Yilmaz 2012 等）与 24 个经过独立交叉验证的估计参考库模块。核心治理设计是“随机推理与确定性组件严格分离”：AI 负责经济推理与提案，固定代码与字典负责精确复现，每个关键决策点设人类确认门控（gate），强制经济合理性优先于统计拟合，禁用统计准则挑选变量与识别方案，并全程披露设定搜索修订次数。基准测试显示，Kilian (2009) 在确定性数据上复现误差仅 10⁻¹²，Uhlig (2005) 集合识别形状一致，Peersman (2026) 因缺少私人食品工具变量降级为能源子通道验证（一阶段 F=24.2 vs 原文 23.1）。配对实验对比裸 Claude Code 揭示，框架的核心增量在于数据来源门控、字典核验防止暗中塞入常数项、完整残差诊断与可审计研究日志，但 token 成本不一定降低（A-2 场景加权 token 消耗约 3.7M vs 2.2M）。
---

# MaRCo@BIS: AI-agentic econometric analysis for central bankers

## 1. 元数据与来源说明

- **标题**：MaRCo@BIS: AI-agentic econometric analysis for central bankers
- **作者**：Marco Lombardi、Taejin Park、Fernando Perez-Cruz（Bank for International Settlements, Monetary and Economic Department）
- **机构归属**：`BIS`（`independent_research`）
- **系列与日期**：**BIS Working Papers No 1395**，PDF 封面及第 3 页仅印制 **`November 2026`**（按规范取 **`2026-11-01`**；注：PDF `creationDate` 为 `2026-11-09`、`modDate` 为 `2026-11-11`，BIS 官网发布日期提示为 `2026-11-12`；共 36 页）
- **来源链接**：<https://www.bis.org/publications/working-paper-1395-marcobis-ai-agentic-econometric-analysis-central-bankers>
- **核验方式**：全文 36 页提取文本逐节通读，并用视觉图像渲染核验 Page 23（Figure 4: 三项经典 SVAR 复现基准曲线对比），确保全部数字、模型清单与 token 成本核算精确无误。

## 2. 核心数学框架、精确公式与实现口径

### 2.1 三层受治理智能体架构与五项设计原则（Sec. 3.1–3.2）

MaRCo@BIS 基于现成智能体编码环境（实验使用 Claude Code 运行 Claude Opus 4.8 与 Fable 5，2026 年 5–7 月），无自建服务端或专用模型，全部知识沉淀为纯文本文件与经测试参考库：
1. **工作流层（12 个 Skills，Table 1）**：Orchestrator（七阶段人机协同编排）、Model dictionary、Knowledge base、Model selection、Specification、Data retrieval、Diagnostics、Results presentation、Research log，外加三大横切质控技能：Benchmarking、Advisor protocol（复杂推导升级至更强推理模型）与 Consistency audit（防三层漂移）。
2. **模型字典层（30 条已核验经典设定，Table 2）**：每条记录变量与变换、识别约束与理由、样本期、先验超参、原文页码引用与数值验证契约，并配可一键重跑的复现脚本。
3. **参考估计库层（24 个已测试模块）**：覆盖 VAR / BVAR / LP / LP-IV、Cholesky / 长端 / 符号 / 叙事 / 代理变量 / 异方差识别、TVP-VAR、FAVAR、混频 VAR、动态因子、面板 VAR、Hamilton/BN 滤波、Diebold-Yilmaz 溢出与预测评估。持续与 `statsmodels` 交叉校验，开发期对标 `BVAR_` 与 `VAR-Toolbox` MATLAB 工具箱。

**五项设计原则**：(1) **引导式门控工作流**（模型类、变量、识别、样本、数据替代均须人类确认）；(2) **经济合理性优先于统计拟合**（严禁以统计准则选择变量与识别方案，统计准则仅用于滞后阶/先验等调参）；(3) **无环前向级联修订**（修订仅重跑受影响阶段并记录版本）；(4) **全透明披露**（强制披露合理性驱动修订次数，首轮与终轮结果并列，标注置信带为搜索条件分布）；(5) **随机与确定性分工**（能固化的绝不交给大模型自由发挥）。

### 2.2 三种入口模式与知识/数据优先级阶梯（Sec. 3.2）

- **Mode A**：复现字典已有论文（及扩展样本/迁移国家）；**Mode B**：摄入新 PDF 论文→带页码提取设定→数据可获得性审计→部分或完整复现；**Mode C**：从零为开放研究问题设计设定。
- **设定知识优先级**：研究者指令 > 模型字典 > 经济体本地知识库 > AI 通用参数知识 > 统计调参（仅限滞后阶与先验）。
- **数据来源优先级**：预收集已核验面板（FRED-MD / FRED-QD）> 本地知识库数据源 > 运行时 API 连接器 > 用户暂存作者存档（缺失则停止询问，**绝不擅自替代或编造**）。

### 2.3 30 条经典宏观计量字典全景（Table 2 精要）

| 类别 | 数量 | 收录经典论文（代表） |
|---|---:|---|
| 贝叶斯 VAR（BVAR） | 5 | Litterman (1986)、Bańbura et al. (2010, 2015)、Giannone et al. (2015)、Lenza & Primiceri (2022 疫情波动率缩放) |
| 结构识别 SVAR / Proxy-SVAR | 14 | Sims (1980)、Blanchard & Quah (1989)、CEE (1996, 1999)、Galí (1999)、Rigobon (2003)、Romer & Romer (2004)、Uhlig (2005)、Kilian (2009)、Mertens & Ravn (2013)、Gertler & Karadi (2015)、Lanne et al. (2017 非高斯)、Antolín-Díaz & Rubio-Ramírez (2018)、Andrade et al. (2023 高阶矩) |
| 局部投影与非线性模型 | 3 | Jordà (2005)、Auerbach & Gorodnichenko (2012)、Stock & Watson (2018 LP-IV) |
| 因子 / 面板 / 混频模型 | 4 | Bernanke et al. (2005 FAVAR)、Canova & Ciccarelli (2013)、Bańbura & Modugno (2014)、Schorfheide & Song (2015) |
| 时变 / 溢出 / 趋势周期分解 | 4 | Primiceri (2005 TVP-VAR)、Diebold & Yilmaz (2012)、Hamilton (2018)、Kamber et al. (2018 BN 滤波) |

## 3. 实证数据口径、关键指标与审计警示

### 3.1 五大实战演练与三项基准复现精度（Sec. 4.1–4.4 & Figure 4）

- **A-1（Uhlig 2005 原版）**：端到端复现，产出与货币紧缩后 1–24 个月 90% 置信带均跨零（不可知论结论成立）。
- **A-2（Uhlig 2005 美国更新数据）**：框架主动拒绝直接跑“算术上不可能”的朴素扩展（非借入准备金在 2008 年有 11 个月为负、低至 `-$333.5 bn` 无法取对数；联邦基金利率 109 个月卡零下界、标准差仅 0.04 pct；总准备金 QE 期间暴涨 95 倍）。研究者覆写保留总准备金后，框架在**合理性门控拦下最大特征根 `1.0002`（正式发散）**，诊断出系原文“无常数项”设定在新变量组合下失稳，经 1 次有界修订加常数项后恢复稳定，并将失败首轮并列披露。
- **A-3（Uhlig 2005 英国迁移）**：自动识别机制断点与缺失大宗商品价格指数，从 ONS/BoE 拉取 Krippner (2015) 影子利率与 PPI 投入品价格并缩减样本至 2008-12 起。
- **B（Peersman 2026 新论文 PDF 摄入）**：仅给 30 页 PDF（2026 年 1 月版本，靠近模型训练截点），自动抽出 14 变量美欧联合 SVAR-IV 设定并做数据审计，发现食品供给收成工具变量无公开版本，经确认收缩为 9 变量美国能源通道部分复现；**一阶段 F 统计量 = 24.2**（对比原文 **23.1**）。
- **C（开放式财政政策问题，无军费新闻数据）**：主动提示财政前瞻预期（fiscal foresight）偏误，给出 Blanchard-Perotti 递归、Mountford-Uhlig 正交符号约束及外部工具三条路线。

**Figure 4 三项基准复现对比**：
- **Panel A（Uhlig 2005 集合识别）**：中位数依赖先验与旋转抽样，形态与结论一致（复制峰值 ~0.19% vs 原文视觉近似 ~0.16%），但不要求小数点精确一致。
- **Panel B（Peersman 2026 部分私人数据）**：峰值幅度相近（~0.16%），但 9 变量美国能源子模型持续性高于原文 14 变量曲线。
- **Panel C（Kilian 2009 确定性识别 + 作者存档数据）**：**全部 9 条脉冲响应曲线复现误差约 `10⁻¹²`**，证明参考库独立重算完全准确。

### 3.2 配对实验：有 vs 无 MaRCo@BIS 框架（Table 4 & 脚注 6）

同日、同模型（Claude Code）、同提示词双盲对比 A-1 与 A-2：裸 Claude Code 亦能复现 Uhlig 核心结论，但暴露四大治理缺陷：(1) **数据无门控**（直接网上搜索并下载第三方重建数据，未核验许可与版本）；(2) **隐性设定漂移**（A-1 随重建文件暗中加入了原文**明确不含的常数项**）；(3) **零残差诊断**（两次均未跑自相关/正态性/异方差检验）；(4) **仅留代码和 README**，决策轨迹湮没在聊天记录中。
- **Token 加权成本核算（脚注 6）**：**A-1** 两者均约 **1.6M weighted tokens**（框架少写代码、多读指令相抵）；**A-2** 框架约 **3.7M** vs 裸模型 **2.2M**（高约 2/3，部分源于机构网络封锁导致重试，其余来自诊断/日志/报告额外步骤）。

### 3.3 Mode C 财政乘数设定敏感性与异议实录（Tables 5–6）

样本 `1981Q4–2019Q4`（6 变量递归季度 VAR，含专业预测前瞻控制）：

| 设定 | 当期冲击乘数 | 8 季度累计乘数 | 8 季产出 (%) | 12 季平减指数 (%) |
|---|---:|---:|---:|---:|
| OLS, 1 lag | 0.43 | −0.05 | −0.070 | −0.014 |
| OLS, 2 lags | 0.70 | −0.14 | −0.098 | +0.056 |
| OLS, 4 lags（初始基准） | 0.84 | −0.56 | −0.116 | +0.064 |
| OLS, 8 lags | 1.11 | +0.58 | −0.065 | +0.104 |
| **Minnesota BVAR, 4 lags** | **0.87** | **+1.04** | **+0.158** | **−0.039** |

- **智能体主动提出反对意见（Dissent）**：指出 Minnesota 先验强行将最大根推至 **0.9999**，使支出冲击近乎永久、人为制造 ~1 的长期乘数；研究者强行覆写后，智能体仍忠实执行但把 OLS 对照置于首张稳健图并标注“先验束缚”。
- **稳健性检验（Table 6）**：加入 10Y 美债或替换影子利率后，识别出的支出冲击序列与基准相关性高达 **0.996–0.998**（2010 后 **0.995–0.999**）。
- **追问纠错**：在历史分解追问中主动警示“税收冲击未识别（加税反而推高产出、2009Q1 现近 5 SD 伪冲击）”；**更关键的是，智能体自曝首次影子利率解析器误读了 Excel 中“有效联邦基金利率”列**（若未发现将制造“伪零差异”），随后修复为按列名严格匹配否则拒绝运行。

### 3.4 审计警示与原文瑕疵

- **设定搜索与自动化偏误**：智能体大幅降低重跑成本，可能诱发“反复迭代至显著”的偷窥风险；框架的日志/计数机制**无法阻止用户另开新会话只报告挑选后的结果**。同时存在人类对流畅报告产生盲信的 automation bias。
- **跨文件维护漂移**：拆分大量短文本 skills 后，开发期频繁出现计数、交叉引用与行为描述失步，须配自动化一致性测试。
- **原文口径细节**：(1) Table 5 为点估计而 Fig. 5 为 bootstrap 中位数，两者数字略有差异；(2) 正文仅印刷 `November 2026`，无具体日；(3) 开源包以 Apache-2.0 "as is" 释放，作者明确免责声明仍可能残存代码/字典错误；(4) `A-1` 对比中受限于机构防火墙，token 成本样本仅 2 个短会话，不具普遍外推性。

## 4. 跨交易台迁移与落地评估

| 交易台 | 迁移评级 | 数据依赖与可复现性 | 落地建议与核心警示 |
|---|---|---|---|
| **Ashare_LFT / 量化投研平台工程** | `adapt_needed` | 无需境外专有数据；框架本身为 Apache-2.0 开源纯文本 skills + Python 参考库架构（`needs_feature_eng` 仅需适配本地 Wind/Choice/Parquet 连接器）。 | **一级研究基础设施参考蓝图（与本 `Research_KB` 理念高度同源）**：(1) 固化“**随机 LLM 推理 + 确定性已验证参考库 + 带页码/公式出处的核验字典**”三分法，绝不允许 Agent 每次从头手写回测/计量/因子算子；(2) 引入 **Research Log 与设定搜索计数披露**（每次调整窗口/超参/过滤规则均入日志，最终绩效标注条件置信带）；(3) 数据解析器强制“按列名严格匹配 + 校验失败硬中止”，防范错列导致的伪零差异；(4) 在宏观/因子研究上线前设置 **Consistency Audit** 自动检测文档与代码漂移。 |
| **Futures（国债/商品/股指宏观量化 CTA）** | `adapt_needed` | 可直接迁移 30 条字典中的 Kilian (2009) 原油供需分解 SVAR、Diebold-Yilmaz (2012) 溢出指数、Jordà (2005) 局部投影、Lenza-Primiceri (2022) 疫情波动缩放 BVAR 至中国商品/利率/股指期货数据。 | 可优先用 **Kilian (2009)** 框架对原油/能化与铜期货做需求/供给/预防性冲击拆解，用 **Diebold-Yilmaz (2012)** 测度跨板块波动溢出网络，并严格遵循“经济机制约束变量选择、禁止统计准则挑变量”的防过拟合纪律。 |
| **hft_maker（高频做市）** | `adapt_needed` | 仅可借鉴“确定性参考库 + 自动化参数恢复测试 + 68%/90% 覆盖率仿真验证”的工程质控标准。 | 低频宏观计量模型（月/季频）不直接用于盘口做市，但其“把高频犯错环节从模型移至经测试确定性组件”的原则完全适用于高频研究流水线。 |
