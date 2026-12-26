# 跨资产标的机理手册（Asset Dossiers）与 Pre-Design Mandatory Gate SOP 接入规范

> **定位**：消除“过度关注因子/算子/模型而忽视标的一二阶物理机理、交易所制度与非对称陷阱”的系统性盲区。  
> **机制**：在任何新策略、新跨资产配置或新标的扩展进入代码实现与回测之前，强制通过 `Research_KB` 一等资产 [`asset_dossiers/`](../asset_dossiers/) 与 `ResearchKB.check_design_checklist()` 的 **Pre-Design Mandatory Gate**。

---

## 一、8 大标的手册全景与本地数据契约就绪度（截至 `2026-12-27`）

| 标的 `asset_id` | 手册文件 | 核心覆盖范围 | 陷阱数 | 必查项（Blocker） | 本地数据契约状态（`live / partial / missing_critical`） | 现阶段策略设计准入判定 |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| **`futures_treasury`** | `asset_dossiers/futures_treasury.md` | 中金所 `TS / TF / T / TL` | 4 | 6（3 Blocker） | `5 live / 0 partial / 1 missing_critical*`（个券实价仅套利阻塞） | ✅ 久期/趋势/大类配置**全字段就绪**；基差套利待补 CFETS 逐券实价 |
| **`futures_index`** | `asset_dossiers/futures_index.md` | 中金所 `IF / IH / IC / IM` | 4 | 6（3 Blocker） | `3 live / 1 partial / 0 missing_critical`（CSI TRI 4 指数全量就绪） | ✅ 基差/展期/对冲/多头替代**核心就绪**；前瞻未公告分红需策略层模型补齐 |
| **`futures_commodity`** | `asset_dossiers/futures_commodity.md` | 五大所 82 规格 / 80 活跃交易品种（**黑色/有色/能化/农产品/贵金属**） | 5 | 6（3 Blocker） | `3 live / 3 partial / 0 missing_critical` | ✅ 全市场日频 CTA **核心就绪**；DCE/GFEX 逐日参数以 `rule_inferred_static` 显式标注 |
| **`equity`** | `asset_dossiers/equity.md` | 沪深北 A 股 + 212 对 AH 港股通 | 4 | 6（3 Blocker） | `5 live / 1 partial / 0 missing_critical` | ✅ 5 象限全栈**核心就绪**；内网 PIT 财报按需物化，停更 `dyes_ai` 改用 `ANALSENTI` |
| **`etf_lof`** | `asset_dossiers/etf_lof.md` | 宽基/债券/黄金/商品/跨境 QDII ETF & LOF | 4 | 5（3 Blocker） | `2 live / 0 partial / 1 missing_critical` | ⚠️ 10 只核心跨资产 ETF 可运行；全市场行业 ETF 轮动/PCF 套利/LOF 策略**数据阻塞** |
| **`convertible_bond`** | `asset_dossiers/convertible_bond.md` | 沪深可转债（四大条款 + 2022 新规 + 退市破刚兑） | 4 | 6（3 Blocker） | `0 live / 1 partial / 2 missing_critical` | 🔴 **数据强阻塞**：缺全历史（含强赎/退市）行情与 PIT 条款计数表，禁直接立项回测 |
| **`options_equity`** | `asset_dossiers/options_equity.md` | 沪深 ETF 期权 & 中金所 `IO/HO/MO` | 4 | 5（3 Blocker） | `1 live / 0 partial / 3 missing_critical` | 🔴 **数据强阻塞**：缺真实全链买卖一档、合约单位调整与保证金历史，禁 BS 纸面模拟 |
| **`options_commodity`** | `asset_dossiers/options_commodity.md` | 五大期货所商品期权（提前 1–2 月到期 / 自动行权 / 现行全美式） | 4 | 5（3 Blocker） | `1 live / 1 partial / 2 missing_critical` | 🔴 **数据强阻塞**：缺全链买卖一档与五大所精确到期日表，禁在缺数据下上线策略 |

---

## 二、标准 CLI 与 Python SDK 门禁调用方式

```bash
# 1. 浏览全量 8 册标的手册概览
/home/xav/project/venv/bin/python /home/xav/project/Research_KB/tools/query.py --dossiers

# 2. 按关键词跨标的手册检索陷阱/规则（支持中文 FTS5）
/home/xav/project/venv/bin/python /home/xav/project/Research_KB/tools/query.py --dossiers --q "自动行权"

# 3. 查看某标的完整机理手册（支持别名：treasury / index_futures / commodity / ashare / etf / cbond / options_eq / options_comm）
/home/xav/project/venv/bin/python /home/xav/project/Research_KB/tools/query.py --dossier futures_treasury --full

# 4. Pre-Design Mandatory Gate 门禁预检（空自证默认输出所有 Blocker / Critical 与缺失数据）
/home/xav/project/venv/bin/python /home/xav/project/Research_KB/tools/query.py --check-design futures_treasury

# 5. 提交设计自证并启用 --enforce 硬门禁（未通过返回退出码 2）
/home/xav/project/venv/bin/python /home/xav/project/Research_KB/tools/query.py \
  --check-design futures_treasury \
  --addressed TS_CHK_01_DV01_WEIGHTING,TS_CHK_02_LOW_YIELD_REGIME_CAP,TS_CHK_03_CAUSAL_ROLL_SPLICE,TS_CHK_04_DELIVERY_AND_MARGIN_RULE,TS_CHK_05_CTD_APPROX_BOUNDARY \
  --enforce
```

```python
import sys
sys.path.insert(0, "/home/xav/project/Research_KB/tools")
from kb_client import ResearchKB

with ResearchKB() as kb:
    dossier = kb.get_asset_dossier("futures_treasury")
    gate = kb.check_design_checklist(
        "futures_treasury",
        addressed_check_ids=[
            "TS_CHK_01_DV01_WEIGHTING",
            "TS_CHK_02_LOW_YIELD_REGIME_CAP",
            "TS_CHK_03_CAUSAL_ROLL_SPLICE",
            "TS_CHK_04_DELIVERY_AND_MARGIN_RULE",
            "TS_CHK_05_CTD_APPROX_BOUNDARY",
        ],
        use_local_data_status=True,
        strict=True,
    )
    assert gate["passed"], gate["blocking_reasons"]
    # 返回结果内置 catalog_revision 与 dossiers_fingerprint 便于直接写入实验台账
    print(gate["catalog_revision"], gate["dossiers_fingerprint"], gate["gate_verdict"])
```

---

## 三、下游三仓可直接复制粘贴的 Pre-Design Mandatory Gate SOP 补丁提示词

> 以下三段提示词均为**开箱即用的跨仓交接指令**（遵循严格单仓隔离边界，未在 `Research_KB` 任务中越界修改任何下游仓库）。

---

### 3.1 `Ashare_LFT` 接入补丁提示词（Copy-Paste Ready）

```markdown
请在 `/home/xav/project/Ashare_LFT/` 仓库内接入 `Research_KB` 新增的一等资产 `asset_dossiers/`（《标的机理、核心驱动因素与建模必查清单》）Pre-Design Mandatory Gate，严格遵守 ADR-0001 单向分层与只读访问 `Research_KB` 边界（严禁修改 `Research_KB/`、`Futures/` 或 MySQL）：

1. **薄适配层扩展（`engine/research/reports/kb_adapter.py` & `__init__.py`）**：
   - 在 `ResearchKBClient` 中薄委托新增 4 个方法（零 SQL 复制，直接转发至 `<kb_root>/tools/kb_client.py`）：
     `list_asset_dossiers(...)`、`get_asset_dossier(...)`、`search_asset_dossiers(...)`、`check_design_checklist(...)`。
   - 导出模块级便捷函数 `get_kb_asset_dossier(asset_id)` 与 `check_kb_design_gate(asset_id, ...)`。
   - 严禁破坏既有 `tests/unit/test_layering.py` 与 `tests/unit/test_research_reports_kb.py`。

2. **Pre-Design Gate CLI 接入（`tools/check_kb_updates.py` 或新增 `tools/check_asset_design_gate.py`）**：
   - 支持 `--asset equity|futures_treasury|futures_index|futures_commodity|etf_lof|convertible_bond|options_equity|options_commodity`（多资产策略支持多标的依次校验，例如 TPA 组合同时校验 `equity + futures_treasury + futures_index + futures_commodity + etf_lof`）。
   - 支持 `--addressed <check_ids>`、`--enforce`（`BLOCKED` 返回非零退出码 2）与 `--json` 输出，并自动打印当前 `catalog_revision` + `dossiers_fingerprint` 便于回写实验台账。

3. **SOP 文档与 Agent 规则升级**：
   - 更新 `AGENTS.md` 第 1 节：在“Pre-Research Research_KB Delta Check”旁新增 **Pre-Design Asset Dossier Mandatory Gate**，明确规定：任何涉及新标的、跨资产配置（Q5/TPA）、衍生品对冲（期指/国债期货/期权）或新机制策略的设计方案，开写代码前必须运行 `check_kb_design_gate` 逐项回应所有 `blocker`/`critical` 检查点，并核对 `Mandatory Data Contract` 中 `missing_critical` 项（缺失严禁硬编代理指标，直接登记 `Batch D` 数据采买清单）。
   - 更新 `docs/ASHARE_RESEARCH_ITERATION_SOP.md` 工序 1 与工序 2：在测试计划 YAML/设计文档模板中要求记录 `asset_dossier_gate`（涵盖所涉及的 `asset_id`、`addressed_check_ids` 与 `regime_guardrails` 对照结论）。

4. **单元测试与验证**：
   - 在 `tests/unit/test_research_reports_kb.py` 新增对 `list_asset_dossiers`、`get_asset_dossier("equity")`、`get_asset_dossier("futures_treasury")` 与 `check_design_checklist`（空自证 `BLOCKED` vs 全自证 `PASS`）的单测；
   - 运行 `/home/xav/project/venv/bin/pytest tests/unit/test_layering.py tests/unit/test_research_reports_kb.py -q` 确保全绿。
```

---

### 3.2 `Futures` 接入补丁提示词（Copy-Paste Ready）

```markdown
请在 `/home/xav/project/Futures/` 仓库内接入 `Research_KB` 新增的一等资产 `asset_dossiers/` Pre-Design Mandatory Gate，严格遵守只读引用 `Research_KB` 与 `Futures_CTA_Adapted` 十层 DAG 隔离门禁（严禁修改 `Research_KB/`、`Ashare_LFT/` 或 MySQL）：

1. **桥接器扩展（`factor_mining/kb_bridge.py` & `Futures_CTA_Adapted/engine/kb_refs.py`）**：
   - 在 `factor_mining/kb_bridge.py` 中新增薄封装：
     - `list_asset_dossiers(desk=None)`、`get_asset_dossier(asset_id)`、`check_design_checklist(asset_id, ...)`；
     - 新增 CLI 子参数 `--dossier <asset_id>` 与 `--check-design <asset_id> [--addressed ...] [--enforce]`，默认优先覆盖 `futures_commodity`、`futures_index`、`futures_treasury`、`options_commodity` 四册期货/期权标的手册。
   - 在 `Futures_CTA_Adapted/engine/kb_refs.py` 中保持零反向导入（满足 `test_layering.py` AST 门禁），新增只读 `resolve_asset_dossier_ref(asset_id)` 供策略胶囊文档与校验脚本引用手册版本及必查项 ID。

2. **研究与上线前强制门禁写入文档（`README.md` / `Futures_CTA_Adapted/docs/ALGORITHM_AUDIT_FUTURES.md` / 新建 `AGENTS.md`）**：
   - 规定新增任何 CTA、套利、展期、国债久期或商品期权策略胶囊前，必须先通过 `Research_KB` 对应标的手册的 Pre-Design Gate：
     - **`futures_commodity`**：强制核验五大子板块（黑色/有色/能化/农产品/贵金属）异质性、因果复权零换月跳空、涨跌停锁死拦截、SHFE/INE 平今高费与平昨优先路由、自然人交割月清零与仓单注销月过滤；明确区分 SHFE/INE/CZCE 官方逐日参数 vs DCE/GFEX `rule_inferred_static` 静态降级。
     - **`futures_treasury`**：强制核验因果 CTD DV01 久期配权、极低收益率分位（`CGB_10Y_pct_expanding < 5%`）久期上限、DR007 负 Carry 倒挂熔断，并严格区分理论 CTD（适久期）与银行间实价（基差套利阻塞）。
     - **`futures_index`**：强制核验分红修正基差（对接 `csi_total_return_indices_daily.parquet`）、平今 10 倍手续费、500 手投机开仓限额与 2024 雪球敲入压力测试。
     - **`options_commodity`**：全链行情本地 `missing_critical` 强阻塞，补采前严禁立项；上线须硬锁五大所提前 1 个月到期日与到期自动行权保证金穿透防护。

3. **回归测试**：
   - 新增针对 `kb_bridge.py` 的 `asset_dossiers` 与 `check_design_checklist` 单元测试；
   - 运行 `pytest Futures_CTA/tests Futures_CTA_Adapted/tests -q` 确保全部通过（含 `test_layering.py`）。
```

---

### 3.3 `hft_maker` 接入补丁提示词（Copy-Paste Ready）

```markdown
请在 `/home/xav/project/code/hft_maker/` 仓库内建立轻量化 **Pre-Design / Pre-Deploy Asset Dossier Gate** 核查流程（严禁改动热路径 `<10us` C++17 核心撮合逻辑或引入 Python 运行时依赖，严禁修改 `Research_KB/`）：

1. **新增投研/上线前离线校验脚本与 Runbook（建议位置：`/home/xav/project/code/hft_maker/hft_maker/docs/PRE_DEPLOY_ASSET_GATE.md` + 离线脚本 `/home/xav/project/code/hft_maker/hft_maker/scripts/verify_asset_dossier_gate.py`，不参与 C++ 编译）**：
   - 离线调用只读 `Research_KB` CLI：
     - 期货做市标的上新/调参前核查：`query.py --check-design futures_commodity`、`--check-design futures_index`、`--check-design futures_treasury`；
     - 若未来拓展股票/ETF/期权做市，同步核查 `equity`、`etf_lof`、`options_equity`、`options_commodity`。
   - 将核查通过的 `catalog_revision`、`dossiers_fingerprint` 与 `addressed_check_ids` 写入每次上线变更单 / `hft_maker/config/param.json` 旁随附的评审记录。

2. **针对 `<10us` 高频做市与盘口执行层的硬核查清单（映射自 `Research_KB` 标的手册）**：
   - **SHFE / INE 期货品种**：确认 `CloseYesterday` 平昨优先路由与当日交易所动态平今手续费（`commodity_exchange_params_daily.parquet`）已同步至费率返还/成本参数，防止交易所盘后突调平今费击穿做市边际收益；
   - **夜盘与收盘时间段硬校**：精确区分四档夜盘收盘（`23:00` / `01:00` / `02:30` / 广期所及特定品种无夜盘）与法定节假日前夜盘取消，以及中金所国债最后交易日仅 `09:30-11:30` 半日交易；
   - **涨跌停板与单边市熔断**：单边封板（`is_limit_up / is_limit_down`）或接近跌停/涨停板 3 跳内硬禁逆势被动挂单接飞刀，防范双十一夜盘式 15 分钟涨停砸跌停穿仓；
   - **交割月与临近到期硬锁**：主力换月期自动降低旧主力最大净库存上限，并在自然人/交割月红线前硬禁旧合约开仓；
   - **异常交易与自成交防护**：确认单品种日内报撤单笔数、信息量与实控组自成交隔离严格低于五大期货所及中金所异常交易红线。

3. **构建校验**：
   - 确认 `/home/xav/project/code/hft_maker/hft_maker/Makefile` 编译产物与 C++17 头文件零回归，且离线门禁脚本对 `futures_commodity` 的空自证返回 `BLOCKED`、完整自证返回 `PASS`。
```
