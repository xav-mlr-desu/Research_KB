# Research_KB (v2.0) — 统一跨资产量化研报与因子知识中台

独立的机构级量化投研知识库，采用从第一性原理设计的 **9 轴正交 MECE 分类体系（v2.0）**，统一收纳全部微信/PDF 精读研报、`2015–2026` 十二年卖方历史研报库、`extracted_broker_factors` 券商因子卡与《因子日历 2023–2026》审计因子库。零旧分类包袱，供 `Ashare_LFT`、`Futures` 等下游项目统一对接。

---

## 一、库内资产规模

| 资产 | 文件路径 | 规模 | 说明 |
| :--- | :--- | ---: | :--- |
| **统一研报 SQLite + CJK FTS5 引擎** | `catalog/kb.sqlite` | `16,852` 篇 | 含 `reports`/`factors`/`factor_desk_status`(`9,469`)/`doc_aliases`(`16,897`，含 `132` 重叠历史 ID 与外部 ID 解析)/`archetypes`/`syntheses`/`asset_dossiers`(`8` 册 + `asset_dossiers_fts`)、统一排序视图与中文分词 BM25 全文检索（当前 `catalog_revision = kb2-6ff9392d0805`，`dossiers_fingerprint = 3bacf425df4298fc`） |
| **一等标的手册（Asset Dossiers）** | `asset_dossiers/*.md` | `8` 册 | 覆盖 `futures_treasury` / `futures_index` / `futures_commodity`（含黑/有/能/农/贵 5 大子板块）/ `equity` / `etf_lof` / `convertible_bond` / `options_equity` / `options_commodity`；每册含 6 大必查章节、结构化 YAML（合约规则、一二阶定价锚、历史真实非对称陷阱、本地数据湖 Mandatory Data Contract、Regime 护栏、Pre-Design Mandatory Gate 清单与库内研报外键校验） |
| **Tier-1 图表/代码核验精读** | `digests/**/*.md` & `catalog/reports_curated.jsonl` | `456` 篇 | `203` `broker_pdf`（33 家机构，含华泰 74/光大 26/海通 22/广发 13/财通 12/方正 5/招商 4/中泰 4/东方 4/浙商 3/国信 3/华创 3/东吴 3 等）+ `95` `wechat_mp`（含开源证券 92 + 湖畔公寓28号《熊猫讲期权》15 篇合辑 3 卷）+ `155` `academic_paper`（113 家机构；按机构类型：`sellside_broker` 293 / `academic` 95 / `buy_side_quant` 34 / `independent_research` 31 / `futures_institute` 2 / `unknown` 1）+ `3` `internal_synthesis`；按领域分布：策略/择时/轮动/配置/套利/事件/风控/执行合计 **`266` 篇**（含 `asset_allocation_fof` `28`、`timing_regime` `82`、`sector_style_rotation` `36`、`derivatives_arb` `24`、`microstructure_execution` `25`）+ `alpha_factor` `119` 篇 + `ai_ml_infrastructure` `62` 篇 + `market_survey` `9` 篇；Wave G1–G20 及开源专题增补 **373 篇**，**132 篇**重叠历史 `rpt_*` 已动态去重升级 |
| **全量统一研报目录** | `catalog/reports_unified.jsonl.gz` | `16,852` 篇 | `456` Tier-1 + `1` 因子日历合集 + `16,395` 历史卖方研报（自动补回 `2,677` 篇缺失机构名） |
| **统一跨资产因子/模型卡片库** | `catalog/factors_unified.jsonl.gz` | `4,920` 张 | 去重活跃 **`4,854` 张**，可执行 DSL **`699` 张**（100% 活跃；原 `17` 张已被 Tier-1 `curated_digest` 替代的 `broker_extracted` 旧 DSL 卡已于 2026-12-26 清理移出，涉及 11 篇报告；其余 `66` 张非 DSL 同源旧卡保留溯源）。**全局默认**状态（跨交易台零污染基准）：`127` `local_oos_verified_strong` / `91` `local_oos_verified_weak` / `3,957` `broker_reported` / `578` `blocked_data` / `98` `local_falsified` / `17` `local_redundant` / `27` `impl_bug_flagged` / `25` `untested`；**`cn_equity` 独立交易台实证状态**（叠加 `factor_desk_overrides.jsonl` 后）：`161` `local_oos_verified_strong` / `283` `local_oos_verified_weak` / `3,549` `broker_reported` / `641` `blocked_data` / `217` `local_falsified` / `17` `local_redundant` / `27` `impl_bug_flagged` / `25` `untested`。三路平权溯源通道：`broker_extracted` `2,387`（`66` 张非 DSL 同源重复已标去重）、`curated_digest` `1,620`（含开源专题 Batch 1+2 `+40` 张；含 `476` 期货主标/`1,301` 可迁移期货）、`factor_calendar` `913`（含 `69` 期货原生因子）。*注：`Tier-1/2/3` 仅适用于研报正文颗粒度（`reports.curation_tier`），不作为因子分级；`catalog/factors_curated.jsonl` 仅为新精读报告的 ETL 增量输入台账。* |
| **分交易台实证覆盖台账** | `catalog/factor_desk_overrides.jsonl` | `408` 条 | 幂等按 `(factor_id, desk)` 隔离写入：当前含 `Ashare_LFT` post-`08de569` `desk="cn_equity"` 全量实证回写包（`34` strong / `192` weak / `119` falsified / `63` blocked_data），严禁污染 `futures_*` / `hft_maker` 等其他交易台（其余 7 个交易台均保持 100% `broker_reported`） |
| **策略原型库与护栏** | `catalog/strategy_archetypes.json` | `33` 类 | 映射至 v2.0 `strategy_track` / `research_domain`，附实证休眠/证伪护栏 |
| **全景专题综述与门禁 SOP** | `syntheses/*.md` | `6` 篇 | 2015–2026 十二年方向全景、挖掘报告、2020–2026 金工目录、2024–2026 券商增量综述、2026 GitHub/海外量化全景索引与 **跨资产标的手册 Pre-Design Mandatory Gate SOP 及三仓补丁提示词** |
| **GitHub/arXiv/机构 上游源清单** | `catalog/github_sources_manifest.jsonl` | `24` 项 | `21` 个已浅克隆 GitHub 仓库 + `48` 篇开放 arXiv PDF + `31` 篇 Global Research Hub 封箱 PDF（原件存于 `.gitignore` 忽略目录 `raw_sources/`） |
| **实证基准台账** | `catalog/empirical_benchmarks/*.json` | `3` 份 | `calendar_107_orth34_l2.json`（34 因子全栈正交 + 严苛 L2 消融）、`p0_p1_ashare_oos_20261220.json` 与 `ashare_lft_cn_equity_master_bundle_20261225.json`（post-`08de569` 408 卡分波次汇总与 34 strong 亮点） |

---

## 二、9 轴正交 MECE 分类体系（[schema/taxonomy.py](schema/taxonomy.py)）

| 轴 | 字段 | 受控枚举/说明 |
| :---: | :--- | :--- |
| **1. 来源与机构** | `source_type` · `institution` · `institution_type` | `wechat_mp` / `broker_pdf` / `broker_archive` / `factor_calendar` / `academic_paper` / `internal_synthesis`；机构名统一归一化（券商/期货研究院/独立研究） |
| **2. 内容体裁与精读深度** | `content_genre` · `curation_tier` | 显式区分 `deep_research` / `factor_compendium` / `overseas_digest` / `periodic_monitor` / `product_roadshow` / `macro_outlook` / `tool_news_note` 与三层深度 `tier1_chart_verified` / `tier2_structured_mined` / `tier3_catalog_abstract` |
| **3. 标的与地域** | `market_region` · `primary_assets` · `applicable_assets` · `migration_matrix` | 纯工具维度（13 类标的：`equity`/`etf_lof`/`convertible_bond`/`rates_bond`/`credit_bond`/`futures_commodity`/`futures_index`/`futures_treasury`/`options_equity`/`options_commodity`/`fund_public_private`/`fx_crypto`/`multi_asset`）；7 个交易台迁移矩阵（`native`/`direct`/`approx_500ms`/`adapt_needed`/`blocked_l3`/`not_applicable`/`unassessed`） |
| **4. 研究领域与策略赛道** | `research_domain` · `strategy_tracks` | 10 大领域 + 37 条受控 `snake_case` 赛道 |
| **5. 统一跨资产经济分类** | `economic_l1` · `economic_l2` | **12 个 L1 经济家族 → 53 个 L2 子机制**（统一股票与期货，零分裂） |
| **6. 时间频率** | `input_freq` · `holding_horizon` | 输入频率（`tick_l3` → `monthly_quarterly`/`event_irregular`）与持仓/预测周期解耦 |
| **7. 数据依赖与复现度** | `data_tiers` · `reproducibility` | 16 类标准化数据需求层 + 复现状态 |
| **8. 方法论** | `methodology` | 14 类（`closed_form_formula`/`statistical_econometric`/`deep_learning`/`reinforcement_learning`/`symbolic_gp_agent`/`tree_boosting`/`nlp_llm`/`graph_network` 等） |
| **9. 实证与生命周期** | `kb_status` · `source_collection` · `empirical_status` | 因子/模型卡按 `empirical_status` 统一分级排序（`local_oos_verified_strong` → `local_oos_verified_weak` → `broker_reported` → `untested` → `local_redundant` / `blocked_data` → `impl_bug_flagged` / `local_falsified`）；`source_collection` 仅作平权溯源通道（provenance），不参与质量/排序特权 |

---

## 三、下游项目调用方式

### 1. Python SDK（零第三方依赖）
```python
import sys
sys.path.insert(0, "/home/xav/project/Research_KB/tools")
from kb_client import ResearchKB

with ResearchKB() as kb:
    # 1) 默认自动过滤周报/路演/工具评测，按 Tier 优先 + CJK BM25 排序
    hits = kb.search_reports(q="聪明钱", migration_desk="futures_commodity", limit=10)

    # 2) 查询原生期货因子（三路溯源通道平权，按实证等级 + DSL + 年份排序）
    fut_factors = kb.search_factors(asset="futures_commodity", limit=20)

    # 3) 查询通过本地 OOS 正交强验证且有可执行 DSL 的股票因子
    strong_dsl = kb.search_factors(empirical_status="local_oos_verified_strong", dsl_only=True)

    # 4) 无缝解析旧 Ashare_LFT report_id -> 命中最优 Tier-1 精读全文
    md = kb.read_digest("8370385")

    # 5) 策略设计前必过 Pre-Design Mandatory Gate（标的机理手册 + 数据契约自检）
    dossiers = kb.list_asset_dossiers()
    ts_dossier = kb.get_asset_dossier("futures_treasury")
    gate = kb.check_design_checklist("futures_treasury", addressed_check_ids=[...], strict=True)
```

### 2. CLI 查询（`tools/query.py`）
```bash
# 全局统计概览
python3 /home/xav/project/Research_KB/tools/query.py --summary

# 浏览 8 册标的手册 / 检索特定陷阱或机制 / 执行设计前硬门禁
python3 /home/xav/project/Research_KB/tools/query.py --dossiers
python3 /home/xav/project/Research_KB/tools/query.py --dossiers --q "自动行权"
python3 /home/xav/project/Research_KB/tools/query.py --dossier futures_treasury --full
python3 /home/xav/project/Research_KB/tools/query.py --check-design futures_treasury --enforce

# 中文全文检索（默认过滤周报/路演）
python3 /home/xav/project/Research_KB/tools/query.py --q "聪明钱" --limit 5

# Futures 窗口：筛选可原生/直接/500ms 近似落地的商品期货研报
python3 /home/xav/project/Research_KB/tools/query.py --migration-desk futures_commodity --limit 10

# 检索全部期货原生因子卡片
python3 /home/xav/project/Research_KB/tools/query.py --factors --asset futures_commodity --limit 15

# 检索本地实证强且带可执行 DSL 的因子卡片
python3 /home/xav/project/Research_KB/tools/query.py --factors --empirical-status local_oos_verified_strong --dsl-only --limit 10

# 读取任意研报（支持 doc_id 或历史 report_id 别名）
python3 /home/xav/project/Research_KB/tools/query.py --read 8370385
```

### 4. 自适应下游接入契约（API v2.1，兼容 `schema_version="2.0"`）
- **确定性水位线与版本指纹**：`kb.version_info()` 返回与构建路径无关的 `catalog_revision`（`kb2-<sha256[:12]>`）及 `reports_fingerprint` / `factors_fingerprint` / `desk_status_fingerprint` / `archetypes_fingerprint` / `dossiers_fingerprint`（`migrate_to_v2.py` 与 `--rebuild-sqlite` 产出完全一致）。
- **Pre-Design Mandatory Gate（防标的盲区机制）**：`kb.list_asset_dossiers()` / `kb.get_asset_dossier(asset_id)` / `kb.search_asset_dossiers(q)` / `kb.check_design_checklist(asset_id, ...)` 为下游 `Ashare_LFT`、`Futures`、`hft_maker` 提供设计前强制自检，自动拦截未回应 `blocker/critical` 必查项与本地 `missing_critical` 必接数据缺口（详见 [`syntheses/ASSET_DOSSIERS_PRE_DESIGN_GATE_SOP.md`](syntheses/ASSET_DOSSIERS_PRE_DESIGN_GATE_SOP.md)）。
- **差量同步（不再硬编码总数 `== N`）**：`kb.diff_since(since_revision=..., known_factor_ids=..., known_doc_ids=..., assets=..., desk=..., migration_desk=...)` 自动返回新增因子/研报、`revision_changed` 与已去重/缺失的旧 ID。
- **O(1) 精确查询与无截断拉取**：`kb.get_factor(factor_id, desk=...)` 直查主键；`search_factors()` / `search_reports()` 支持 `limit=None`（CLI `--limit 0`）避免隐性截断；`iter_factors()` / `iter_reports()` 提供全量迭代。
- **按交易台隔离实证状态（防跨市场串扰）**：SQLite 内置 `factor_desk_status(factor_id, desk, empirical_status, source_project, updated_at, metrics_json)` 表（可选受控回写台账 `catalog/factor_desk_overrides.jsonl`）。`cn_equity` 保留 A 股/因子日历实证状态；`futures_commodity` / `futures_index` / `futures_treasury` / `hft_maker` 等交易台均独立从 `broker_reported` 起算，**不再继承 A 股 `blocked_data`**。
- **SQLite 统一排序视图**：`v_factors_ranked`、`v_factor_desk_ranked`、`v_reports_ranked` 将排序规则下沉至库层，任意语言客户端无需重复维护 `ORDER BY`。
- **v2.x“只增不破”承诺**：只增列、增枚举、增卡片，不删旧列、不改旧 `factor_id`（合并/去重走 `doc_aliases` / `superseded_by_curated`）。

### 5. 重建与校验
```bash
# 新克隆仓库一键独立重建 kb.sqlite（仅依赖本仓 catalog/ 与 syntheses/，无需外部 Ashare_LFT）
python3 /home/xav/project/Research_KB/tools/migrate_to_v2.py --rebuild-sqlite

# 从上游源（Ashare_LFT + 本地 digests）幂等重跑全量统一迁移并原子重建 kb.sqlite
python3 /home/xav/project/Research_KB/tools/migrate_to_v2.py

# 全量校验（YAML / 9轴枚举 / 外键完整性 / SQLite完整性 / CJK FTS5 / 密钥卫生）
python3 /home/xav/project/Research_KB/tools/validate_kb.py
```

---

## 四、目录结构
```text
Research_KB/
├── schema/                 # v2.0 9 轴 MECE 受控词表、机构归一化与 Asset Dossier schema
├── asset_dossiers/         # 8 册一等标的机理、定价锚、历史陷阱、数据契约与设计必查手册（YAML + Markdown）
├── digests/                # 446 篇 Tier-1 图表/代码核验精读 Markdown（v2.0 YAML frontmatter）
├── syntheses/              # 6 篇跨资产专题全景综述与 Pre-Design Gate SOP 下游补丁指南
├── tests/                  # Asset Dossier & Pre-Design Gate 单元与边界回归测试
├── catalog/
│   ├── kb.sqlite           # 统一 SQLite + CJK FTS5 查询库（.gitignore 忽略，可随时一键重建）
│   ├── reports_curated.jsonl
│   ├── reports_unified.jsonl.gz
│   ├── factors_curated.jsonl # 新精读报告增量入库 ETL 台账（非独立因子分类，汇入 factors_unified.jsonl.gz）
│   ├── factors_unified.jsonl.gz
│   ├── factor_desk_overrides.jsonl
│   ├── strategy_archetypes.json
│   ├── empirical_benchmarks/
│   ├── raw_manifest.jsonl
│   └── links_frontier.jsonl
├── tools/
│   ├── kb_client.py        # 零依赖 Python SDK（含 Asset Dossier & Pre-Design Gate API）
│   ├── query.py            # CLI 查询与设计门禁入口
│   ├── migrate_to_v2.py    # 幂等统一迁移与 SQLite 构建器
│   ├── validate_kb.py      # 严格质量门禁校验器
│   ├── import_desk_writeback.py
│   └── crawl_wechat_batch.py
└── raw_sources/            # 原始 PDF / 交易所规则网页快照等附件（.gitignore 忽略）
```
