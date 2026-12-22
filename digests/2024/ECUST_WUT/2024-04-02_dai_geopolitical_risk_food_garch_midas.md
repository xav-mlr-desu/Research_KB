---
schema_version: '2.0'
doc_id: arxiv_2404_01641
title: 'The impact of geopolitical risk on the international agricultural market: Empirical analysis based on the GJR-GARCH-MIDAS model（基于随机矩阵与 GJR-GARCH-MIDAS 的地缘政治风险对国际农产品期货波动率冲击研究）'
source_type: academic_paper
institution: ECUST_WUT
institution_type: academic
source_channel: arXiv:2404.01641v1 [econ.EM]
series: arXiv Preprint
authors:
- Yun-Shi Dai
- Peng-Fei Dai
- Wei-Xing Zhou
report_date: '2024-04-02'
year: '2024'
publish_date: '2024-04-02'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- futures_commodity
applicable_assets:
- futures_commodity
- options_commodity
- multi_asset
migration_matrix:
  cn_equity: not_applicable
  futures_commodity: native
  futures_index: adapt_needed
  futures_treasury: adapt_needed
  etf_lof: adapt_needed
  convertible_bond: not_applicable
  options: direct
research_domain: timing_regime
strategy_tracks:
- cta_fundamental_inventory
- options_vrp_covered
- macro_cycle_clock
economic_l1:
- volatility_higher_moments
- macro_cross_asset
economic_l2:
- realized_vol_idiosyncratic
- growth_inflation_credit
input_freq: daily
holding_horizon: long_term
data_tiers:
- price_daily_ohlcv
- rates_macro_indicators
- alt_text_nlp_graph
reproducibility: needs_alt_or_external_data
methodology:
- statistical_econometric
- signal_processing
- time_series_signal
kb_status: tier1_verified
external_report_ids: []
source_url: https://arxiv.org/abs/2404.01641
digest_rel_path: digests/2024/ECUST_WUT/2024-04-02_dai_geopolitical_risk_food_garch_midas.md
abstract: 论文结合随机矩阵理论（RMT）第一特征向量特征组合与混频 GJR-GARCH-MIDAS 模型（K=36 月滞后，固定窗 vs 22 日滚动窗），系统刻画全球、六大地理区域及前十大主产/进口/出口国地缘政治风险（Caldara-Iacoviello GPR/GPT/GPA 及 44 国分项，2000-01 至 2023-10）对 CBOT 小麦、玉米、大豆、糙米四大主粮期货（N=6,003 日）长短期波动率的影响。实证发现：(1) 滚动窗模型在 LLF/AIC/BIC 上全面优于固定月度窗；(2) 四大主粮短期均呈强波动聚集与高持久性（α+β≈1），但短期杠杆非对称项 γ 均统计不显著；(3) 长期波动率呈现显著品种异质性——玉米受东北欧/全球 RMT-GPR 显著负向影响（VR 达 33.03%/23.42%），大豆受北美 GPR 强负向影响（单因子 VR 64.74%，叠加 RV 双因子 VR 高达 82.19%），而糙米受北美 GPR 显著正向放大、受中东非洲 GPR 显著负向抑制（双因子 VR 76.83%）。
---

# The impact of geopolitical risk on the international agricultural market: Empirical analysis based on the GJR-GARCH-MIDAS model（基于随机矩阵与 GJR-GARCH-MIDAS 的地缘政治风险对国际农产品期货波动率冲击研究）

## 1. 元数据与来源说明

- **原始标题**：*The impact of geopolitical risk on the international agricultural market: Empirical analysis based on the GJR-GARCH-MIDAS model*
- **作者与机构**：Yun-Shi Dai、Wei-Xing Zhou（华东理工大学商学院/数学学院/金融物理研究中心，ECUST）；Peng-Fei Dai（武汉理工大学管理学院，WUT）。
- **发表/上传日期**：`2024-04-02`（`arXiv:2404.01641v1 [econ.EM]`）。
- **来源链接**：[arXiv:2404.01641](https://arxiv.org/abs/2404.01641) / 原始 PDF：`raw_sources/github/track_a/CTA-Quant-Papers/94_Geopolitical_Risk_Food_GARCH_MIDAS_2024.pdf`（38 页）。
- **核验口径**：`pdftotext -layout` 完整提取 38 页，精读 Section 3 方法论公式 (1)–(16)、Section 4–5 实证与 Tables 1–11（重点核验 Panel B 滚动窗结果）。

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 RMT 特征组合合成多维度地缘政治风险指数（Section 3.4）

基于 Caldara & Iacoviello (2022) 月度全球 `GPR`/`GPT`（威胁）/`GPA`（行动）及 44 个主要经济体分项 `GPRE`，对目标国家集合（全球 44 国、六大地理区域：`NA`/`SA`/`ENE`/`ESW`/`MEA`/`AO`，以及各作物 USDA 前十大主产/进口/出口国）的标准化 `gpre_x(t)` 构造相关矩阵 $C = U\Lambda U^\top$，取最大特征值对应第一特征向量 $u_1$ 构建特征组合合成指数：

$$\text{GPR}_{\text{RMT}}(t) = \frac{\sum_{n=1}^N u_{1n}\,\text{GPRE}_n(t)}{\sum_{n=1}^N u_{1n}}$$

该加权方案自动赋予区域内共振最强的核心经济体更高权重，避免等权或主观赋权噪声。

### 2.2 单因子与双因子混频 GJR-GARCH-MIDAS 模型（Sections 3.1–3.3）

将日度对数收益 $r_{i,t}$ 的条件方差分解为短期成分 $g_{i,t}$ 与长期宏观成分 $\tau$ 的乘积：

$$r_{i,t} = \mu + \sqrt{\tau_t g_{i,t}}\,\varepsilon_{i,t}, \qquad \varepsilon_{i,t} \mid \Omega_{i-1,t} \sim \mathcal{N}(0, 1), \qquad \sigma_{i,t}^2 = \tau_t g_{i,t}$$

1. **短期 GJR-GARCH(1,1)**（捕捉可能存在的正负冲击非对称性 $\gamma$）：
   $$g_{i,t} = (1 - \alpha - \beta - 0.5\gamma) + \left(\alpha + \mathbf{1}_{\{r_{i-1,t}<0\}}\gamma\right)\frac{(r_{i-1,t} - \mu)^2}{\tau_t} + \beta g_{i-1,t}$$
2. **长期滚动窗双因子 MIDAS 滤波（Panel B 较优口径，$N'=22$ 交易日，$K=36$ 月滞后）**：
   $$\log \tau_i^{(rw)} = m^{(rw)} + \theta_{RV}^{(rw)} \sum_{k=1}^{K} \varphi_k(\omega_{2,RV}) RV_{i-k}^{(rw)} + \theta_{MV}^{(rw)} \sum_{k=1}^{K} \varphi_k(\omega_{2,MV}) MV_{i-k}^{(rw)}$$
   其中 $RV_i^{(rw)} = \sum_{j=1}^{22} r_{i-j}^2$，$MV_i^{(rw)} = \frac{1}{22}\sum_{j=1}^{22} MV_{i-j}$（实证中收益率放大 100 倍、GPR 取对数），约束 $\omega_1=1$ 保证 Beta 滞后权重单调衰减：
   $$\varphi_k(\omega_2) = \frac{(1 - k/K)^{\omega_2 - 1}}{\sum_{j=1}^K (1 - j/K)^{\omega_2 - 1}}$$
3. **长期方差解释占比（Variance Ratio, Eq. 12）**：
   $$VR = \frac{\text{Var}(\log \tau_t)}{\text{Var}(\log(\tau_t g_t))}$$

### 2.3 CBOT 四大主粮期货实证结果（`2000-01-03 ~ 2023-10-31`, $N=6,003$）

- **描述统计（Table 1）**：小麦日波 `2.10%`（峰度 `13.84`）、玉米 `1.87%`（偏度 `-2.03`，峰度 `45.10`）、大豆 `1.56%`（偏度 `-1.03`，峰度 `10.99`）、糙米 `1.82%`（峰度 `50.19`）；四品种均通过 `1%` 水平 ARCH-LM 检验。
- **核心滚动窗估计汇总（Tables 4–11 Panel B）**：

| 品种 | 短期特征（$\alpha, \beta, \gamma$） | 单因子最显著/最高 VR 宏观驱动 | 双因子（RV + GPR）关键显著项与最高 VR |
| :--- | :--- | :--- | :--- |
| **Wheat（小麦）** | 强聚集（$\alpha+\beta \approx 0.94\text{–}1.00$），$\gamma<0$ 不显著 | `RV_wh` 显著正向（$\theta=+0.0051^{***}$, `VR=36.57%`）；单 GPR 多不显著 | `RV_wh` 恒 1% 显著正向；剔除 RV 后 **`GPR_SA` 显著正向**、**`GPR_MEA` 显著负向**（中东非洲占全球小麦进口 44.18%） |
| **Maize（玉米）** | 强聚集，$\gamma<0$ 不显著 | **`GPR_ENE` 显著负向**（$\theta=-1.2290^{***}$, `VR=33.03%`，含俄乌匈波四出口大国）；`GPR_GLB` 负向（$\theta=-1.0492^{**}$, `VR=23.42%`）；`GPT` 负向（`VR=20.15%`）；`GPR_mz,exp` 优于产/进 | `GPR_GLB`、`GPR_ENE`、`GPR_ESW`、`GPR_mz,prod`、`GPR_mz,exp` 稳健显著负向；`GPR_SA` 转为显著正向 |
| **Soybean（大豆）** | 强聚集，$\gamma<0$ 不显著 | **`GPR_NA` 显著负向**（拟合最优，**`VR=64.74%`**）；`GPR_sb,prod` VR 优于进/出口 | **`RV_sb + GPR_NA`** 全局最优：$\theta_{MV}=-3.9429^{**}$, $\omega_{RV}=4.9538^{***}, \omega_{MV}=2.5165^{***}$，**`VR = 82.19%`**（LLF `-9336.73` / AIC `18690.19`） |
| **Rice（糙米）** | 强聚集，$\gamma>0$ 不显著 | **`GPR` / `GPA` / `GPR_NA` 显著正向**（与前三品种相反）；`RV` 不显著为负 | **`RV_rc + GPR_MEA`** 拟合最优：$\theta_{RV}=-0.0193^{**}, \theta_{MV}=-2.9670^{***}$，**`VR = 76.83%`**；`RV_rc + GPR_NA` 为显著正向（$\theta_{MV}=+1.6796^{*}$, `VR=36.33%`） |

- **经济直觉与审计备注**：
  1. **高 GPR 对应玉米/大豆长期波动率下降的“逆直觉”机制**：作者归因于(a) 事件落地后不确定性消散+主粮刚需导致方向预期趋同，(b) 风险厌恶上升压缩投机资金参与度（类比 Bialkowski et al. 2022 股票 EPU-波动率之谜）；
  2. **局限性**：全文为全样本内（in-sample）MLE 波动率拟合，**未做样本外（OOS）波动率预测对比（如 MCS/QLIKE）与交易策略回测**（策略收益/夏普均`未报告`）；此外 Section 6 结论中一句“major wheat exporters and major maize producers better explain volatility in the international maize and soybean markets”存在明显笔误（与 Section 5.2 实际对应的玉米出口国/大豆主产国不符）。

---

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：不直接适用于个股选股，但 **RMT 特征组合降维 + 混频 GARCH-MIDAS** 模板可直接用于将月度宏观指标（社融、PMI、通胀、海外 GPR）融入日频沪深 300/大类资产长期波动率预测与风险平价权重缩放。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - *可直接用于分钟/日频 CTA*：**强适配农产品 CTA 波动率目标化与商品期权波动率定价**！
    1. 将月度公开 **Caldara-Iacoviello GPR（尤其是 `GPR_NA`、`GPR_ENE`、`GPR_SA`）** 经 RMT 合成并纳入 **22 日滚动窗 GARCH-MIDAS**，为国内豆一/豆二/豆粕/豆油/玉米/强麦/粳米等农产品主力合约构建长短分离条件波动率 $\hat{\sigma}_{i,t} = \sqrt{\hat{\tau}_i^{(rw)} \hat{g}_{i,t}}$，用于改进 CTA 仓位波动率倒数缩放；
    2. **商品期权（`options_commodity`）直接落地**：当北美/东北欧地缘风险飙升时，模型预测玉米/大豆长期已实现波动率反而趋于回落（负向 $\theta_{MV}$），若此时大商所豆粕/玉米期权隐含波动率（IV）因恐慌过度溢价，构成高质量的 **VRP 卖波/波动率回归交易线索**（需严格做国内合约 OOS 样本外检验与尾部对冲）；
    3. 实证表明农产品短期杠杆效应 $\gamma$ 不显著，实盘部署时可简化为标准 GARCH-MIDAS（减少 1 个过拟合参数）并改用 Student-t 残差分布以应对高达 45–50 的极端峰度。
  - *可用 500ms 五档快照近似替代 L3*：无微观盘口依赖。
  - *依赖逐笔委托无法直接复现*：无。
- **高频做市/执行（`hft_maker`）**：不直接用于撮合层，仅作农产品期货/期权做市的宏观波动率体制预警（regime overlay）。
- **可直接落地的候选模型/信号清单**：
  1. `rmt_regional_gpr_index = (u1 @ GPRE_region) / sum(u1)`（基于相关矩阵第一特征向量的区域/主产国地缘政治风险合成因子）；
  2. `gjr_garch_midas_rw_vol = sqrt(tau_rw(RV_22d, GPR_region, K=36) * g_t)`（22 日滚动窗混频长短期条件波动率预测器）；
  3. `agri_gpr_vrp_spread = IV_agri - sqrt(tau_rw(RV_22d, GPR_NA_or_ENE) * g_t)`（农产品期权隐含波动率与地缘风险驱动长期均衡波动率之差）。
