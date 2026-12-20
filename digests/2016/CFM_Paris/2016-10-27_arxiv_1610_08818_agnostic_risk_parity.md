---
schema_version: '2.0'
doc_id: arxiv_1610_08818
title: 不可知风险平价：驯服已知未知与未知未知（Agnostic Risk Parity）
source_type: academic_paper
institution: CFM_Paris
institution_type: buy_side_quant
source_channel: arXiv / Capital Fund Management (CFM)
series: CFM Portfolio Construction & Symmetry Series
authors:
- Raphael Benichou
- Yves Lempérière
- Emmanuel Sérié
- Julien Kockelkoren
- Philip Seager
- Jean-Philippe Bouchaud
- Marc Potters
report_date: '2016-10-27'
year: '2016'
publish_date: '2016-10-27'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- futures_commodity
- futures_index
- futures_treasury
- fx_crypto
applicable_assets:
- futures_commodity
- futures_index
- futures_treasury
- equity
- etf_lof
- convertible_bond
- fx_crypto
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: not_applicable
research_domain: portfolio_risk
strategy_tracks:
- allweather_risk_parity
- cta_trend_momentum
economic_l1:
- ml_composite_meta
- momentum_trend
economic_l2:
- multi_factor_combiner
- ts_momentum
input_freq: daily
holding_horizon: long_term
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- convex_portfolio_opt
- time_series_signal
kb_status: tier1_verified
external_report_ids:
- arXiv:1610.08818v1
source_url: https://arxiv.org/abs/1610.08818
digest_rel_path: digests/2016/CFM_Paris/2016-10-27_arxiv_1610_08818_agnostic_risk_parity.md
abstract: 针对传统 Markowitz 组合优化依赖收益预测相关性且易在高噪声小特征值模式上过度对冲/集中、最大分散化组合（MDP/PRP）依赖“基本资产基底”选择而不具备旋转不变性的根本缺陷，CFM 团队仅从旋转不变性与各向同性（Isotropy）对称性出发，推导出闭式“特征风险平价”（Eigenrisk Parity, ERP）配置公式 π = ω C^{-1/2} Q^{-1/2} p。当指标协方差取 Q∝C 时退化为 Markowitz 最优组合 π = ω C^{-1} p；当承认未来收益预测相关性极度不可靠、取最不可知假设 Q = σ_p I 时，得到核心闭式解“不可知风险平价”（Agnostic Risk Parity, ARP）：π* = ω C_RIE^{-1/2} p，该组合在指标相关性完全崩塌的最坏情境下仍使协方差矩阵所有主成分实现等风险配置，并支持通过收缩 Q∝φC_RIE+(1-φ)I 在 Markowitz 与 ARP 间平滑插值。在 1998 年以来 110 个全球期货（商品/FX/股指/国债/利率）的 1 年平权均线趋势策略实证中（Figure 2 定性展示），ARP（配合 RIE 清洗相关阵）净值曲线显著优于 1/N、原始 Markowitz 及 RIE-Markowitz（原文未报告具体夏普数值）。
---

# 不可知风险平价：驯服已知未知与未知未知（Agnostic Risk Parity）

## 1. 元数据与来源说明

- **论文标题**：Agnostic Risk Parity: Taming Known and Unknown-Unknowns
- **作者**：Raphael Benichou, Yves Lempérière, Emmanuel Sérié, Julien Kockelkoren, Philip Seager, Jean-Philippe Bouchaud, Marc Potters
- **机构**：Capital Fund Management (CFM), 23 rue de l'Université, 75007 Paris, France
- **版本与日期**：`arXiv:1610.08818v1 [q-fin.PM]`, 2016-10-27（共 12 页）
- **原始 PDF**：`48_Agnostic_Risk_Parity_Benichou2016.pdf`
- **来源链接**：`https://arxiv.org/abs/1610.08818`
- **核验方式**：全文 `pdftotext -layout` 逐式核验，并对第 6、7、8、9 页（式 6–11、Figure 1、Figure 2）使用 `read_file` `page_image` 目视核验。**重要实证披露**：Figure 2 的纵轴无数值刻度，正文亦未给出年化收益/夏普/回撤的具体数值，故本摘要严格标注定量指标“未报告”。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 对称性与基不变性缺陷（Introduction & Symmetries）

对于可自由做多做空线性组合的期货/多资产组合，传统分散化惩罚（熵、Herfindahl 指数、MDP）严重依赖“原始资产基底”选择：
- 例如在股票等权组合 $w_i = 1/N$ 上，物理资产基底下熵与 Herfindahl 最优，但旋转到主成分（PC）基底后几乎全部权重压在第一主成分（市场模式），分散度最差；
- 同理，利率曲线交易究竟应以各期限实物合约为基，还是以某合约+日历价差为基，存在根本任意性。

作者提出消除任意性的**双白化各向同性化（Isotropization）**步骤（先将所有资产收益 $r_i$ 与所有预测指标 $p_i$ 分别归一化至单位方差，使 $C$ 为相关矩阵）：

1. **合成不相关资产变换（式 1–2）**：
   $$\hat{r}_i = \sum_j (C^{-1/2})_{ij} r_j, \qquad C^{-1/2} = \sum_a \frac{1}{\sqrt{\lambda_a}} u_a u_a^\top$$
   其中 $\lambda_a, u_a$ 为 $C$ 的特征值与特征向量。满足 $\mathbb{E}[\hat{r}_i \hat{r}_j] = \delta_{ij}$。在 Appendix 式 (12) 中证明：在所有正交旋转 $R C^{-1/2} r$ 中，$R = I$ 唯一最小化马氏距离 $d(R) = \mathbb{E}[(\hat{r}-r)^\top C^{-1}(\hat{r}-r)]$，即合成资产与原始资产最接近（例如 $\widehat{\mathrm{SPX}} \approx \mathrm{SPX}$），保留金融可解释性。

2. **合成不相关指标变换（式 3）**：设指标协方差阵为 $Q_{ij} = \mathbb{E}[p_i p_j]$（注意：不包含静态纯多头信号，因静态信号协方差退化，脚注 4）：
   $$\hat{p}_i = \sum_j (Q^{-1/2})_{ij} p_j$$

### 2.2 旋转不变组合与特征风险平价（ERP，式 4–10）

在合成不相关资产 $\alpha$ 上按 $\hat{p}_\alpha$ 比例配权，实现收益为标量内积（式 4–5）：
$$\mathcal{G} = \sum_{\alpha=1}^N \hat{p}_\alpha \cdot \hat{r}_\alpha := \sum_{\alpha=1}^N \mathcal{G}_\alpha$$
对任意同时施加于资产与指标的正交旋转 $R$（$RR^\top = I$），总收益严格不变：$\mathcal{G}_R \equiv \mathcal{G}$；且各合成资产风险相等 $\mathbb{E}[\mathcal{G}_\alpha^2] = 1$、彼此不相关 $\mathbb{E}[\mathcal{G}_\alpha \mathcal{G}_\beta] = \delta_{\alpha,\beta}$。

映射回可交易物理合约权重 $\pi_i$（$\mathcal{G} = \sum_i \pi_i r_i$），得到**中心闭式公式（Eigenrisk Parity Portfolio, ERP，式 8）**：
$$\boldsymbol{\pi} = \omega\, C^{-1/2}\, Q^{-1/2}\, \mathbf{p}$$
其中 $\omega$ 为控制整体目标风险的缩放常数。在假设 $\mathbb{E}[\mathbf{p}\mathbf{p}^\top] = Q$ 下，第 $a$ 个主成分上的期望风险（式 9–10）满足严格等风险：
$$\mathcal{R}_a = \mathbb{E}[(\boldsymbol{\pi}\cdot \mathbf{v}_a)^2]\lambda_a = \omega^2 \left(\frac{1}{\sqrt{\lambda_a}}\right)^2 \mathbb{E}[(\mathbf{v}_a\cdot Q^{-1/2}\mathbf{p})^2]\lambda_a = \omega^2 \quad \forall a$$

### 2.3 不可知风险平价（ARP）与收缩插值（式 11）

对比两种 $Q$ 的选择：
- **Markowitz 乐观情形（$Q \propto C$）**：认为指标完美刻画真实预期收益且相关性与收益相关矩阵一致，代入式 (8) 退化为标准 Markowitz：$\boldsymbol{\pi} = \omega C^{-1} \mathbb{E}[\mathbf{r}^{\mathrm{fut}}]$。其危险在于将大量仓位压在**小特征值方向**（Figure 1 蓝线 $\mathcal{R}_a \sim 1/\lambda_a$），一旦现实相关性或信号相关性偏离历史（unknown-unknowns），样本外风险急剧爆炸。
- **物理等权风险情形（$1/N$）**：无视资产相关性，实际在第一主成分（大特征值方向）严重超配（Figure 1 黄线 $\mathcal{R}_a \sim \lambda_a$）。
- **Agnostic Risk Parity（ARP，$Q = \sigma_p \mathbb{I}$，式 11）**：承认预测方向极度嘈杂、无法在无几百年数据的条件下可靠估计长期预测指标的真实相关性矩阵 $Q$，采用最不可知假设——各指标不相关且预期夏普相同，配合随机矩阵理论**旋转不变估计量（Rotationally Invariant Estimator, RIE，Bun-Bouchaud-Potters 2016）**清洗相关性矩阵 $C_{\mathrm{RIE}}$：
  $$\boldsymbol{\pi}^* = \omega\, C_{\mathrm{RIE}}^{-1/2}\, \mathbf{p}$$
  在最坏情形（真实指标相关性崩塌为 $\sigma_p \mathbb{I}$）下，所有主成分实现严格平权风险（Figure 1 绿线 $\mathcal{R}_a \sim \mathrm{const}$）。
- **平滑收缩插值公式**：通过超参 $\varphi \in [0, 1]$ 在 ARP（$\varphi = 0$）与 Markowitz（$\varphi = 1$）之间连续插值：
  $$Q \propto \varphi C_{\mathrm{RIE}} + (1 - \varphi)\mathbb{I}$$

### 2.4 实证验证（Agnostic Trend Following，Figure 1–2）

- **资产池与信号**：110 个全球期货合约（商品、外汇、股指、国债、利率），时间起点 1998 年（终点至约 2016 年）；趋势指示器 $\mathbf{p}$ 为过去 1 年收益的平权简单移动平均；所有期货收益与预测指标均归一化至单位方差。
- **对比方案**：(1) $1/N$ 等风险配置；(2) 原始经验相关阵 Markowitz；(3) RIE 清洗相关阵 Markowitz；(4) RIE 清洗相关阵 ARP。
- **核验结果（目视核验自第 9 页 Figure 2，所有曲线缩放至相同已实现波动率）**：
  - 累计收益排序（高 → 低）：**ARP (RIE)** > **Markowitz (RIE)** > **$1/N$** $\gtrsim$ **Markowitz (raw)**；
  - 性能提升同时来自两层：(a) RIE 协方差矩阵去噪（Markowitz RIE > Markowitz raw）；(b) 放弃过度乐观的跨资产指标对冲、强制主成分风险平权（ARP RIE 显著进一步拉开与 Markowitz RIE 的差距）。
  - **定量指标声明**：原文正文及图注均**未报告**年化收益、夏普比率、最大回撤、换手率或交易成本假设的精确数值。

## 3. 多资产迁移与落地评估

### 3.1 A 股低频/中频（`Ashare_LFT`）
- **评级**：`adapt_needed`。A 股个股组合受限于**不可做空、权重非负及行业/市值暴露约束**，无约束闭式解 $\pi^* = \omega C_{\mathrm{RIE}}^{-1/2} p$ 会输出大量负权重，无法直接交易。
- **高价值迁移方式**：
  1. **多因子/多策略合成层（极佳）**：将 $\mathbf{p}$ 视为 $M$ 个已标准化的**多空 Alpha 策略/风格子组合**信号或预期敞口，使用 $C_{\mathrm{RIE}}^{-1/2}$ 对子策略/风格维度进行“不可知风险平价”配权（替代容易过拟合的 IC_IR 加权或 MVO）；
  2. **行业/ETF 轮动**：在可做多空或允许对冲掉沪深 300/中证 500 Beta 后的超额空间内应用，或将 $\pi^*$ 作为目标无约束组合再投影到 $\sum w_i = 1, w_i \ge 0$ 单纯形；
  3. 注意：原文指出**静态纯多头信号（`long-only`）**不适用于 $Q$ 白化讨论，因此必须使用零均值动态择时/横截面多空信号。

### 3.2 商品期货 / 股指期货 / 国债期货（`Futures`）
- **可直接用于分钟/日频 CTA**：**是（`direct`）**！这是全球头部 CTA（CFM）的经典工业级**组合构建层**配方，**直接替换**传统 CTA 中脆弱的 $1/N$ 波动率平价或 MVO 配权：
  - 输入为任意已波动率归一化的趋势/反转/Carry/席位持仓因子得分向量 $\mathbf{p}_t$（单品种单位方差标准化）；
  - 使用 RIE（Bun-Bouchaud-Potters 2016 闭式特征值收缩，或实用替代 Ledoit-Wolf / 指数加权相关阵收缩）清洗得到 $C_{\mathrm{RIE}}$；
  - 一行矩阵平方根逆即可输出权重：$\boldsymbol{\pi}^*_t = \omega C_{\mathrm{RIE}}^{-1/2} \mathbf{p}_t$；
  - **国内商品期货特别提示**：黑色系、油脂油料、能化板块内部相关性极高，传统 $1/N$ 会将风险严重集中于“宏观通胀/地产链”第一主成分（Figure 1 黄线），而原始 Markowitz 会在价差噪音小特征值上疯狂加杠杆（蓝线）。ARP 天然平衡各大板块主成分风险且**无需优化求解器、极低换手**。可将 $\varphi$ 在 $\{0, 0.25, 0.5\}$ 上做样本外网格测试以决定是否保留部分跨品种对冲。
- **可用 500ms 五档快照近似替代 L3**：无需 L3，ARP 仅需日频/小时频收益相关矩阵与信号向量。
- **依赖逐笔委托无法直接复现**：无。

### 3.3 高频做市/执行（`hft_maker`）
- **映射思路**：面向多品种关联期货/期权做市台（如同板块金属 CU/AL/ZN/NI 或股指 IF/IH/IC/IM），传统逐品种独立 Avellaneda-Stoikov 库存控制忽略相关风险，而 Markowitz 对冲易因日内瞬时相关阵噪声而过度对冲。可将各合约库存偏差向量 $\mathbf{q}_t$ 或高频 Alpha 向量 $\mathbf{p}_t$ 经 $C_{\mathrm{RIE}}^{-1/2}$ 映射为**正交主成分库存风险** $\hat{\mathbf{q}}_t = C_{\mathrm{RIE}}^{-1/2}\mathbf{q}_t$，在 PC 空间实施均等风险惩罚与报价偏斜（inventory skew），避免跨品种对冲失灵（unknown-unknown correlation break）。

### 3.4 可直接落地的候选因子/信号表达式清单
1. **`ARP_RIE_ALLOC`（不可知风险平价闭式权重）**：`pi_star = omega * inv_sqrtm(C_rie) @ p`，其中 `r_norm` 与 `p` 均须先做单位方差归一化，`C_rie` 为 RIE（或 Ledoit-Wolf 替代）清洗后的相关矩阵。
2. **`ERP_ALLOC`（广义特征风险平价权重）**：`pi = omega * inv_sqrtm(C) @ inv_sqrtm(Q) @ p`，适用于已知稳定指标协方差阵 $Q$ 的多策略合成。
3. **`SHRINK_ERP_Q`（ARP–Markowitz 收缩插值）**：`Q = phi * C_rie + (1 - phi) * I; pi = omega * inv_sqrtm(C_rie) @ inv_sqrtm(Q) @ p`，推荐实盘测试 $\varphi \in [0, 0.5]$。
4. **`AGNOSTIC_TREND_1Y`（1 年平权趋势指示器）**：`p_i = mean(r_norm_i[t-252:t]) / std_p_i`，可直接作为多资产 ARP 框架基准趋势输入。
