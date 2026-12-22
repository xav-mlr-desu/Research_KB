---
schema_version: '2.0'
doc_id: pdf_htsc_ind13_cov_cond_2020
title: 不同协方差估计方法对比分析（二）——华泰行业轮动系列报告之十三
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券研究所
series: 华泰行业轮动系列报告
authors:
- 林晓明
- 李聪
- 韩晳
- 王佳星
report_date: '2020-10-27'
year: '2020'
publish_date: '2020-10-27'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cross_border
primary_assets:
- multi_asset
applicable_assets:
- multi_asset
- equity
- futures_commodity
- futures_index
- futures_treasury
- rates_bond
- etf_lof
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: direct
  options: adapt_needed
research_domain: portfolio_risk
strategy_tracks:
- allweather_risk_parity
- industry_rotation
- cs_multifactor
- treasury_rates_curve
economic_l1:
- volatility_higher_moments
- macro_cross_asset
economic_l2:
- realized_vol_idiosyncratic
- style_risk_beta
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- statistical_econometric
- convex_portfolio_opt
- closed_form_formula
kb_status: tier1_verified
external_report_ids:
- '4359622'
source_url: local://raw_sources/github/track_b/huatai-finengi-report/【华泰金工】行业轮动之十三：不同协方差估计方法对比分析（二）.pdf
digest_rel_path: digests/2020/华泰证券/2020-10-27_htsc_ind13_cov_conditional.md
abstract: 华泰行业轮动系列第 13 篇（林晓明/李聪/韩晳/王佳星，2020-10-27）承接系列之十，从“久远样本反映现状无效性”出发，系统横评两类条件（时变）协方差模型——指数加权移动平均（RiskMetrics1996、多频双曲衰减 RiskMetrics2006、方差/相关分离半衰期 Barra USE4S(84,504) 与 USE4L(252,504)）及多元 GARCH（AR(3)-GARCH(1,1) + CCC/DCC(1,1)），并与无条件 SampleCov 及线性压缩 LsI/LsCORR 在海内外 7 大真实资产池（国内 50 股/28 行业/14 大类资产 + 全球 7 股指/6 国债期货/3 商品指数/全球大类，2007–2020.05，窗宽 252/504/756 日）上对比最小波动与 5%/8% 目标波动样本外表现。核心发现：(1) Barra 半衰期模型在条件模型中适用面最广（方差短半衰期+相关长半衰期分离估计是核心胜因），构建最小波动组合时估计误差不随窗宽拉长而恶化（50 股 n=756 限空降至 25.01% vs SampleCov 26.12%；28 行业无卖空限制降至 17.10% vs 17.76%）；(2) RiskMetrics1996/2006 在股票与目标波动场景灾难性失效（50 股目标 8% 波动飙升至 45%–48%）；(3) 目标波动组合按资产分化显著：股票/行业/全球股指/全球大类仍以线性压缩（LsI/LsCORR）为王；而【全球商品指数】与【全球国债期货】场景下多元 GARCH（尤其 DCC）夺冠（全球商品 8% 目标波动 n=504 限空 DCC 8.42% vs SampleCov 8.96%；国内 14 大类限空最小波动 DCC 将波动率从 1.92%–1.99% 砍至 1.06%–1.09%！）。【审计发现】图表 3 误将 RM1996 印作 RM1994，正文多处将 GARCH 拼作 GRACH。
---

# 不同协方差估计方法对比分析（二）——华泰行业轮动系列报告之十三

## 1. 条件（时变）协方差两大阵营与关键公式
承接《行业轮动之十》解决“样本不足（$p/n$ 过高）”，本篇专攻“**久远历史样本不能反映当前市场时变波动与相关性**”痛点，测试 6 种条件模型 + 3 种无条件对照（`SampleCov`, `LsI`, `LsCORR`）：

### 1.1 指数加权移动平均（EWMA）家族
1. **`RiskMetrics1996`**：$\hat{\Sigma}_t = (1-\lambda)\epsilon_{t-1}\epsilon'_{t-1} + \lambda\hat{\Sigma}_{t-1}$，日频固定 $\lambda=0.94$（仅前 `75` 日即占 99% 权重，过短导致高维矩阵秩亏/剧烈震荡！）。
2. **`RiskMetrics2006`**：多尺度时间间隔 $\tau_i = \tau_1 \rho^{i-1}$（$\tau_1=4, \tau_{\max}=512, \rho=\sqrt{2}$）以对数衰减权重 $w_i \propto 1 - \ln(\tau_i)/\ln(1560)$ 混合为**双曲衰减**（前 `619` 日占 99% 权重）。
3. **Barra 半衰期模型（`USE4S` / `USE4L`，核心赢家）**：**方差与相关系数分离估计 + 不同半衰期**（$\lambda = 2^{-1/\tau}$）：
   $$\sigma_{j,t}^2 = (1-\lambda_\sigma)\epsilon_{j,t-1}^2 + \lambda_\sigma\sigma_{j,t-1}^2,\qquad Q_t = (1-\lambda_\rho)\epsilon_{t-1}\epsilon'_{t-1} + \lambda_\rho Q_{t-1},\qquad \Sigma_t = D_t (H_t^{-1}Q_t H_t^{-1}) D_t$$
   - 方差估计误差小、需灵敏跟踪短期波动聚集，故半衰期短；相关系数误差大、需更多历史平滑，故半衰期长：`USE4S` 取 $(\tau_\sigma, \tau_\rho) = (84, 504)$ 日、`USE4L` 取 $(252, 504)$ 日。

### 1.2 多元 GARCH 家族（自带均值回复 $\alpha_0$）
剔除不保正定的 `VEC` 与参数维数爆炸的 `BEKK`（50 股需估 6,275 参数），实证 `AR(3)-GARCH(1,1)` 单变量方差 + 两种相关结构：
- **`CCC`**（常相关）：$\Sigma_t = D_t R D_t$；
- **`DCC(1,1)`**（动态相关）：$Q_t = (1-\theta_1-\theta_2)\bar{Q} + \theta_1 u_{t-1}u'_{t-1} + \theta_2 Q_{t-1}$，$R_t = \text{diag}(Q_t)^{-1/2} Q_t \text{diag}(Q_t)^{-1/2}$。

## 2. 七大海内外真实资产池实证精华（2007–2020.05，窗宽 $n \in \{252, 504, 756\}$ 日）

| 资产场景 | 关键测试口径 | `SampleCov` | `LsI` / `LsCORR` | `RM1996` / `RM2006` | `USE4S` / `USE4L` | `CCC` / `DCC` | 场景胜者与结论 |
|---|---|---:|---:|---:|---:|---:|---|
| **国内 50 股** | 最小波动（无/限空，$n=756$） | `26.19` / `26.12` | `25.52` / `25.94` (`LsCORR`) | `58.73` / `26.22` (`RM96`) | **`25.32`** / **`25.01`** (`USE4S`) | `25.86` / `25.66` (`DCC`) | 最小波动 **`USE4S`**；目标波动 **`LsCORR`** |
| **国内 50 股** | 目标 8% 波动（无空，$n=504$） | `11.05` | **`10.25`** (`LsCORR`) | `46.82` / `17.51`（崩溃） | `11.08` / `10.82` | `11.63` / `12.39` | **`LsCORR`** 胜；**`RM96/06` 禁用** |
| **国内 28 行业** | 最小波动（无空，$n=504/756$） | `17.76` / `18.22` | `17.65` / `18.12` (`LsI`) | `22.34` / `22.27` | **`17.10`** / **`17.15`** (`USE4S`) | `18.05` / `17.64` (`DCC`) | 最小波动 **`USE4S`**；目标波动无空 **`LsCORR`** / 限空 **`DCC`** (`7.96%`) |
| **国内 14 大类** | 最小波动（限空，$n=252/504/756$） | `1.94` / `1.99` / `1.92` | `1.90` / `1.90` / `1.90` | `1.98` / `2.00` / `1.97` | `1.89` / `1.87` / `1.82` | **`1.09` / `1.06` / `1.06`** (`DCC`) | 限空最小波动 **`DCC`** 断层降波近半！目标波动 `SampleCov` 已佳 |
| **全球 7 股指** | 目标 5% 波动（无空，$n=504$） | `5.46` | **`5.20`** (`LsI`) | `7.67` / `6.57` | `5.66` / `5.47` | `5.63` / `5.47` | **`LsI`** 胜（最小波动各法接近 `2.58%–2.64%`） |
| **全球 6 国债期货** | 目标 8% 波动（无空，$n=504/756$） | `8.89` / `8.28` | **`8.43`** / **`7.99`** (`LsI`) | `10.79` / `11.08` | `8.65` / `8.09` (`USE4L`) | `8.47` / **`8.05`** (`DCC`) | **`LsI`** 与 **`DCC-GARCH`** 并列最优 |
| **全球 3 商品指数** | 最小波动 / 目标 8%（无空，$n=504$） | `13.86` / `9.04` | `13.82` / `8.97` (`LsI`) | `14.04` / `10.29` | `13.63` / `8.91` | **`13.58`** / **`8.43`** (`DCC`) | **`DCC-GARCH`** 在商品最小波动与目标波动双料冠军！ |
| **全球 16 大类** | 最小波动（无空） / 目标 5%（无空，$n=504$） | `1.64` / `5.99` | `1.64` / **`5.68`** (`LsI`) | `1.86` / `9.60` | `1.61` / `5.89` | **`1.57`** / `5.84` (`DCC`) | 最小波动 **`DCC`** 胜；目标波动 **`LsI`** 胜 |

## 3. 核心方法论总结与审计发现
1. **“最小波动用条件，目标波动用压缩，商品/债券看 DCC”黄金决策树**：
   - **最小波动组合**：随着窗宽拉长（`252 -> 756` 日），无条件 `SampleCov` 受过期历史污染误差单调恶化，而 `Barra USE4S` 误差**不随窗宽变大而劣化**，稳健最优；
   - **目标波动组合**：股票、行业、全球股指与全球大类依然优先用**线性压缩（`LsI` / `LsCORR`）**；但**全球商品指数（强波动聚集+均值回复）与全球国债期货**场景下 **`DCC-GARCH(1,1)` 明显胜出**；
   - **避坑**：`RiskMetrics1996`（有效样本仅 ~75 日）在任何高维或目标波动优化中均会引发极端权重发散，严禁直接用于组合优化。
2. **【审计发现】**：
   - 图表 3 汇总表误将 `RM1996` 错印为 `RM1994`（且将 `RiskMetrics` 拼作 `riskmetrices`）；第 4 页与第 20 页多处将 `GARCH` 拼作 `GRACH`；
   - 第 10 页公式写 `R_t = diag(Q_t)^{-1} Q_t diag(Q_t)^{-1}` 漏掉了对角阵开平方根（标准 DCC 应为 `diag(Q_t)^{-1/2} Q_t diag(Q_t)^{-1/2}`！）；
   - 未测试 **DCC + 非线性压缩混合模型（Engle-Ledoit-Wolf 2017 DCC-NL）**——虽列入参考文献 3，但实证未纳入，该组合恰是高维（50–200 标的）兼顾时变与降维的工业前沿。

## 4. 跨资产 / 期货迁移评估
- **商品期货 & 国债期货 CTA（`direct`）**：本报告首次给出横跨全球商品与国债期货的直接实证证据——**商品与国债均具备显著波动聚集与均值回复特性，`DCC-GARCH(1,1)`（低维大板块/国债）与 `Barra USE4S` 分离半衰期（高维 40+ 商品品种，方差半衰期 `60–84` 日 + 相关半衰期 `252–504` 日，再叠一层 Ledoit-Wolf 压缩）** 是 `Futures` 组合风险预算与波动率目标缩放的最佳工程底座。
