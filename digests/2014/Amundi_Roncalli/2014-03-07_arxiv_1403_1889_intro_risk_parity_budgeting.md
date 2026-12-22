---
schema_version: '2.0'
doc_id: arxiv_1403_1889
title: Introduction to Risk Parity and Budgeting（风险平价与风险预算导论——习题解答伴读本）
source_type: academic_paper
institution: Amundi_Roncalli
institution_type: buy_side_quant
source_channel: arXiv:1403.1889v1 [q-fin.PM]
series: Risk Parity and Budgeting Companion
authors:
- Thierry Roncalli
report_date: '2014-03-07'
year: '2014'
publish_date: '2014-03-07'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- multi_asset
- equity
- rates_bond
- futures_commodity
applicable_assets:
- multi_asset
- equity
- etf_lof
- rates_bond
- futures_commodity
- futures_index
- futures_treasury
migration_matrix:
  cn_equity: direct
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: adapt_needed
research_domain: asset_allocation_fof
strategy_tracks:
- allweather_risk_parity
- fof_fund_selection
economic_l1:
- ml_composite_meta
- volatility_higher_moments
- macro_cross_asset
economic_l2:
- multi_factor_combiner
- skewness_kurtosis_jump
- style_risk_beta
input_freq: daily
holding_horizon: multi_horizon
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- closed_form_formula
- convex_portfolio_opt
kb_status: tier1_verified
external_report_ids: []
source_url: https://arxiv.org/abs/1403.1889
digest_rel_path: digests/2014/Amundi_Roncalli/2014-03-07_arxiv_1403_1889_intro_risk_parity_budgeting.md
abstract: arXiv:1403.1889v1 为 Thierry Roncalli 专著《Introduction to Risk Parity and Budgeting》(Chapman & Hall/CRC, 2013, 410页) 附录 B 全部教程习题的官方完整解答本（151页）。全书涵盖现代投资组合理论（第1章）、风险预算数学体系（第2章：欧拉分解、ERC、Jacobi 幂迭代、对数障碍凸优化、因子模型风险分解、预期亏损 ES 与 Cornish-Fisher VaR 高阶矩风险平价）以及风险平价实务应用（第3章：EW/MV/MDP、国债利率曲线因子、主权债信用风险、多空风险贡献、三资产风险平价基金、Frazzini-Pedersen 杠杆约束 BAB 模型及动态风险预算）。
---

# Introduction to Risk Parity and Budgeting（风险平价与风险预算导论——习题解答伴读本）

## 1. 元数据与来源说明

- **原始标题**：*Introduction to Risk Parity and Budgeting*
- **文档性质核验**：需特别说明，该 PDF **并非原书正文**，而是原书附录 B 教程习题的官方解答本（151 页正文 + 前言与目录），对应原书 *Roncalli T. (2013), Introduction to Risk Parity and Budgeting, Chapman & Hall/CRC Financial Mathematics Series, 410 pages*（简称 TR-RPB）。前言致谢 Pierre Grison、Pierre Hereil 与 Zhengwei Wu 审校。
- **作者**：Thierry Roncalli（注：本 PDF 首页及前言未标注具体任职机构；按目录与研究归属记为 `Amundi_Roncalli`，作者原书发布于 2013 年、arXiv 上传于 2014 年）。
- **发表/上传日期**：2014-03-07（arXiv 边栏印记 `arXiv:1403.1889v1 [q-fin.PM] 7 Mar 2014`；PDF 生成日期 2014-03-11）。
- **来源链接**：[arXiv:1403.1889](https://arxiv.org/abs/1403.1889) / 原始 PDF：`raw_sources/github/track_a/CTA-Quant-Papers/47_Introduction_Risk_Parity_Budgeting_Roncalli2014.pdf`（151 页）。
- **校验口径**：通过 `pdftotext -layout` 全文提取并核对首页图像，重点精读第 1 章目录及 1.1–1.2、第 2 章 2.3/2.6/2.7/2.8/2.9、第 3 章 3.4/3.8/3.9/3.10 全部核心推导与算例数值。

---

## 2. 核心逻辑、精确公式与实现口径

全书由 3 章构成：
- **第 1 章（现代投资组合理论，1.1–1.12）**：Markowitz 约束优化与对偶 QP、有效前沿、夏普比、Beta、切点组合、信息比、倾斜组合、隐含风险溢价、Black-Litterman、含交易成本优化、约束对 CAPM 的影响及 Jagannathan-Ma 收缩推广。
- **第 2 章（风险预算方法，2.1–2.9）**：风险度量、权重集中度、ERC、Cornish-Fisher VaR、非正风险预算、风险平价与因子模型、ES 风险配置、ERC 凸优化等价问题、偏度与峰度风险平价。
- **第 3 章（风险平价应用，3.1–3.10）**：启发式组合、等权 EW、最小方差 MV、最大分散化 MDP、收益率曲线因子风险配置、主权债信用风险、多空组合风险贡献、风险平价基金、Frazzini-Pedersen 模型、动态风险预算组合。

以下汇总最具落地价值的精确公式与算例验证结果：

### 2.1 欧拉风险分解与 ERC 组合（Section 2.3）

对满足齐次性并符合欧拉原理的风险度量 $\mathcal{R}(x)$，资产 $i$ 的边际风险与风险贡献定义为：

$$\mathcal{R}(x) = \sum_{i=1}^n x_i \frac{\partial \mathcal{R}(x)}{\partial x_i} = \sum_{i=1}^n RC_i, \qquad RC_i = x_i \cdot MR_i = x_i \frac{\partial \mathcal{R}(x)}{\partial x_i}$$

以组合波动率 $\sigma(x)=\sqrt{x^\top \Sigma x}$ 作为风险度量时：

$$RC_i = x_i \frac{(\Sigma x)_i}{\sqrt{x^\top \Sigma x}} = x_i \beta_i(x)\sigma(x), \qquad \beta_i(x) = \frac{(\Sigma x)_i}{x^\top \Sigma x}$$

**ERC 优化目标与等价形式**：

$$x^\star = \arg\min \sum_{i=1}^n \left(n x_i (\Sigma x)_i - \sigma^2(x)\right)^2 \quad \Longleftrightarrow \quad \arg\min \sum_{i=1}^n \sum_{j=1}^n \left(x_i (\Sigma x)_i - x_j (\Sigma x)_j\right)^2$$

**Jacobi 幂迭代算法**（Section 2.3 Q1(d)-(e)）：因 ERC 满足 $x_i \propto 1/\beta_i(x)$，从初始组合 $x^{(0)}$（如 EW）出发迭代：

$$x_i^{(k+1)} = \frac{\beta_i^{-1}(x^{(k)})}{\sum_{j=1}^n \beta_j^{-1}(x^{(k)})}$$

在 3 资产算例中，以 $\sup_i |x_i^{(k+1)} - x_i^{(k)}| \le 10^{-6}$ 为收敛判据，经过 **14 次迭代**收敛至 $x = (41.04\%, 32.19\%, 26.77\%)$，各资产 $RC_i = 4.97\%$（$RC_i^\star = 33.33\%$）。

**单因子结构下的解析单调性**（Section 2.3 Q2）：当 $\Sigma = \beta\beta^\top \sigma_m^2 + \text{diag}(\tilde{\sigma}_1^2,\dots,\tilde{\sigma}_n^2)$ 时，$RC_i = (x_i \beta_i B + x_i^2 \tilde{\sigma}_i^2)/\sigma(x)$（$B=\sum_k x_k \beta_k \sigma_m^2$）。若 $\beta$ 相同，则 $x_i$ 为特质波动率 $\tilde{\sigma}_i$ 的严格减函数；若 $\tilde{\sigma}$ 相同，则 $x_i$ 为系统性暴露 $\beta_i$ 的严格减函数。

### 2.2 ERC 的对数障碍凸优化等价问题（Section 2.8）

引入对数分散化约束 $c = \sum_{i=1}^n \ln x_i$，可构造等价凸优化：

$$\tilde{x}^\star(\lambda_c) = \arg\min \left\{ \sqrt{\tilde{x}^\top \Sigma \tilde{x}} - \lambda_c \sum_{i=1}^n \ln \tilde{x}_i \right\}, \quad \text{s.t. } \mathbf{1}^\top \tilde{x} = 1,\ \tilde{x} \ge 0$$

若取消 $\mathbf{1}^\top x = 1$ 约束，则一阶条件为 $x_i \frac{\partial \sigma(x)}{\partial x_i} = \lambda_c$，对应**非归一化（可加/减杠杆）ERC 组合**：

$$x^\star(c) = \exp\!\left(\frac{c - c_{\text{erc}}}{n}\right) x_{\text{erc}}, \qquad c_{\text{erc}} = \sum_{i=1}^n \ln (x_{\text{erc}})_i$$

算例（Section 2.8 Q2）验证：$c_{\text{erc}} = -5.7046$；当 $c=-10$ 时权重总和为 $34.17\%$（去杠杆，$\sigma(x)=3.92\%$）；当 $c=0$ 时权重总和为 $416.26\%$（加杠杆，$\sigma(x)=47.78\%$）。且因 $-\infty \le c_{\text{erc}} \le -n\ln n$，得到经典波动率夹逼不等式：

$$\sigma(x_{\text{mv}}) \le \sigma(x_{\text{erc}}) \le \sigma(x_{\text{ew}})$$

### 2.3 因子模型下的风险分解与风险预算（Section 2.6）

对于线性因子模型 $R_t = A F_t + \varepsilon_t$（$\text{cov}(F_t)=\Omega$，$\text{cov}(\varepsilon_t)=D=\text{diag}(\tilde{\sigma}_i^2)$），利用 Moore-Penrose 伪逆 $A^+ = (A^\top A)^{-1} A^\top$ 与正交补矩阵 $\tilde{B}$ 将组合权重正交分解为共同因子暴露 $y = A^\top x$ 与特质因子暴露 $\tilde{y} = \tilde{B} x$，满足 $x = B^+ y + \tilde{B}^+ \tilde{y}$，对应的边际风险为：

$$MR(F_j) = \left(A^+ \frac{\partial \sigma(x)}{\partial x}\right)_j, \qquad MR(\tilde{F}_j) = \left(\tilde{B} \frac{\partial \sigma(x)}{\partial x}\right)_j$$

Section 2.6 Q2 给出关键实务结论：在多头约束（long-only）下，第一主成分/市场因子 $F_1$ 主导了绝大多数风险（算例中达 $78.72\%$），无法将 $F_2, F_3$ 的风险预算分别压低至指定 $10\%$；必须引入**多空头寸**才能精确实现正交因子风险预算（例如 $RC^\star = (10\%, 40\%, 40\%)$ 对应组合权重含空头 $-64.47\%$、多头 $139.75\%$）。

### 2.4 预期亏损（ES）与高阶矩（Cornish-Fisher VaR）风险平价（Section 2.7 & 2.9）

高斯假设下组合预期亏损及其欧拉风险贡献为：

$$ES_\alpha(x) = -x^\top \mu + \frac{\phi(\Phi^{-1}(\alpha))}{1-\alpha}\sqrt{x^\top \Sigma x}, \qquad RC_i = -x_i \mu_i + \frac{\phi(\Phi^{-1}(\alpha))}{1-\alpha}\frac{x_i (\Sigma x)_i}{\sqrt{x^\top \Sigma x}}$$

- **多空唯一性警示**（Section 2.7 Q2(e)-(g)）：与纯多头情形不同，**多空 ES 风险预算组合解不唯一**。同一 3 资产参数下，$b=(70\%,20\%,10\%)$ 至少存在 3 组完全不同的多空解（$ES_\alpha$ 分别为 $38.81\%$、$18.20\%$ 与 $25.34\%$）。
- **偏度与峰度影响**（Section 2.9 Q2）：基于多阶中心矩张量 $\mu_r(\Pi) = x M_r \otimes_{j=1}^{r-1} x$ 计算 Cornish-Fisher VaR。在 3 资产算例中，$\alpha=95\%$ 时 CF-VaR ERC 与高斯 VaR ERC 权重差异极小（债券权重 $65.659\%$ vs $65.208\%$）；但当 $\alpha=99\%$ 时差异放大，考虑负偏度与尖峰厚尾后债券权重由 $64.950\%$ 升至 **$67.860\%$**。

### 2.5 最大分散化组合（MDP）、逆波动率近似与隐含风险溢价（Section 3.4 & 3.8）

- **MDP 分散化比率**（Section 3.4）：$DR(x) = \frac{\sum_i x_i R_i}{\mathcal{R}(x)}$。以波动率为风险度量且满足 $1 \le DR(x) \le \sqrt{\mathbf{1}^\top \Sigma^{-1}\mathbf{1}}\cdot \sup_i \sigma_i$。当各资产夏普比相等（$\pi_i = s\sigma_i$）时，最大化 $DR(x)$ 等价于最大化夏普比，无约束解析解为 $x^\star = \frac{\Sigma^{-1}\sigma}{\mathbf{1}^\top \Sigma^{-1}\sigma}$。
- **逆波动率（RP）与 ERC 偏差解析公式**（Section 3.8 Q1(d)）：对于 $x_i = \sigma_i^{-1}/\sum_j \sigma_j^{-1}$，其归一化风险贡献为：

  $$RC_i^\star = \frac{\bar{\rho}_i}{1 + (n-1)\bar{\rho}}$$

  仅当所有资产平均相关性 $\bar{\rho}_i$ 相等时 RP 才等于 ERC。三资产（股 S / 债 B / 商品 C）实证数值（1999–2010 年关键年份）：2008 年 ERC 债券权重达 **$66.39\%$**（高于 RP 的 $61.35\%$），波动率 $10.77\%$ 低于 RP 的 $11.64\%$；唯独 2005 年股债正相关性升至高位时 $\sigma(x_{\text{erc}})=6.32\% > \sigma(x_{\text{rp}})=6.26\%$。
- **风险预算的隐含风险溢价**（Section 3.8 Q2(b)-(c)）：$\tilde{\pi}_i = SR(x|r)\cdot MR_i$，满足 $x_i \tilde{\pi}_i = SR(x|r)\cdot RC_i$，即 $\tilde{\pi}_i \propto b_i / x_i$。因此**不能**直接把更高风险预算 $b_i$ 解读为更高预期风险溢价（例如债券风险预算 70% 高于股票 20%，但债券隐含风险溢价往往低于股票），横向比较须用隐含夏普比 $SR_i = \tilde{\pi}_i / \sigma_i = SR(x|r) \cdot MR_i / \sigma_i$。

### 2.6 Frazzini-Pedersen 杠杆约束与动态风险预算（Section 3.9 & 3.10）

- **BAB 均衡定价**（Section 3.9）：当投资者受保证金/杠杆约束 $m_j x_j^\top P_t \le W_j$ 时，资产均衡收益为 $\mathbb{E}[R_{i,t+1}]-r = \alpha_i + \beta_i(\mathbb{E}[R_{t+1}(\bar{x})]-r)$，其中 Jensen's alpha $\alpha_i = \psi(1-\beta_i)$ 为 $\beta_i$ 的严格减函数。
- **动态风险预算（Dynamic RB）**（Section 3.10）：资产零相关时，切点组合等价于风险预算 $b_i \propto \left(\frac{\mu_i-r}{\sigma_i}\right)^2 = SR_i^2$ 的 RB 组合。一般情形可定义动态风险预算在长期战略（$\infty$）与短期战术（$t$）间通过参数 $\theta$ 平滑插值；若直接用原始风险溢价 $\pi_i$ 替代夏普比 $SR_i$，由于股票与债券风险溢价量纲不可比，故推荐基于夏普比构造动态风险预算（Section 3.10 Q3(d)）。

---

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：
  - *直接适用*：Section 2.6 的因子风险分解（控制市值/行业/风格因子风险贡献，避免纯多头组合被第一主成分/市场 Beta 占据 80% 以上风险）；Section 2.8 对数障碍凸优化求解全市场或行业指数增强的分散化权重基准；Section 3.4 MDP 可用于行业/红利/风格 ETF 轮动底仓构建。
  - *实务提示*：多头约束下，仅靠纯多头权重无法消除市场 Beta 风险预算；如需纯因子中性风险平价，需叠加股指期货对冲或融券多空腿。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - *可直接用于分钟/日频 CTA*：全套 ERC（Jacobi 幂迭代 / 对数障碍凸优化）、逆波动率加权与动态风险预算（$b_i \propto SR_i^2$）均仅需日频/分钟频收益率协方差矩阵 $\Sigma$，**零微观数据依赖**，是跨品种 CTA（股指+国债+商品）与全天候配置的核心仓位管理模块；Section 2.9 Cornish-Fisher VaR 风险平价特别适用于尾部风险显著、负偏/厚尾的商品与国债期货，建议置信度 $\alpha=99\%$ 下启用高阶矩修正。
  - *可用 500ms 五档快照近似替代 L3*：不涉及 L3 订单簿数据。
  - *依赖逐笔委托无法直接复现*：无。
  - *多空警示*：CTA 多空组合使用 ES 或 VaR 风险预算时须注意解不唯一性（Section 2.7 Q2），工程求解中应绑定确定性初值（如纯多头解符号映射）或附加 L2 正则约束。
- **高频做市/执行（`hft_maker`）**：
  - 书中的边际风险 $MR_i = (\Sigma x)_i / \sigma(x)$ 与保证金杠杆约束 Lagrange 乘子 $\lambda_j$ 可映射至多合约做市库存风险预算：当库存组合某合约 $RC_i$ 超出预设预算时动态收紧该侧挂单宽度并倾斜报价。不直接适用于微秒级撮合延迟建模。
- **可直接落地的候选因子/信号表达式清单**：
  1. `ERC Jacobi 迭代权重`: $x_i^{(k+1)} = \beta_i^{-1}(x^{(k)}) / \sum_j \beta_j^{-1}(x^{(k)})$, $\beta_i(x)=(\Sigma x)_i/(x^\top \Sigma x)$
  2. `非归一化对数障碍 ERC`: $\arg\min \sqrt{x^\top \Sigma x} - \lambda_c \sum_i \ln x_i$
  3. `逆波动率风险贡献诊断`: $RC_i^\star = \bar{\rho}_i / (1+(n-1)\bar{\rho})$
  4. `MDP 最大分散化权重`: $x^\star = \Sigma^{-1}\sigma / (\mathbf{1}^\top \Sigma^{-1}\sigma)$
  5. `动态夏普平方风险预算`: $b_i(t) \propto SR_i^2(t)$
  6. `风险预算隐含夏普比`: $SR_i^{\text{imp}} = SR(x|r)\cdot MR_i / \sigma_i$
