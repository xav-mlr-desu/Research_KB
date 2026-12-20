---
schema_version: '2.0'
doc_id: pdf_htsc_ai45_cgan_alloc
title: 人工智能 45：cGAN 应用于资产配置
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券研究所
series: 华泰人工智能系列
authors:
- 林晓明
- 李子钰
- 何康
- 王晨宇
report_date: '2021-04-19'
year: '2021'
publish_date: '2021-04-19'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- multi_asset
applicable_assets:
- multi_asset
- equity
- rates_bond
- futures_commodity
- futures_index
- etf_lof
migration_matrix:
  cn_equity: adapt_needed
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: adapt_needed
research_domain: ai_ml_infrastructure
strategy_tracks:
- dl_rl_gp_mining
- allweather_risk_parity
economic_l1:
- ml_composite_meta
- volatility_higher_moments
- macro_cross_asset
economic_l2:
- dl_sequence_embedding
- realized_vol_idiosyncratic
- style_risk_beta
input_freq: daily
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- rates_macro_indicators
reproducibility: needs_feature_eng
methodology:
- deep_learning
- convex_portfolio_opt
- statistical_econometric
kb_status: tier1_verified
external_report_ids:
- '4487959'
source_url: local://raw_sources/github/track_b/huatai-finengi-report/【华泰金工】人工智能45：cGAN应用于资产配置.pdf
digest_rel_path: digests/2021/华泰证券/2021-04-19_htsc_ai45_cgan_asset_allocation.md
abstract: 华泰金工从贝叶斯视角重新定义资产风险：用基于一维卷积自编码生成器+WGAN-GP判别器的条件生成对抗网络（cGAN），以过去40日多资产对数收益率（3σ标准化）为条件、结合拉丁超立方采样（LHS）得到的1000组隐状态随机数，生成未来20日多资产收益率后验分布并计算前瞻协方差矩阵，输入CCD风险平价模型。2012.01-2021.03滚动回测（无交易成本，沪深300+国债总财富+黄金9999）下，基础cGAN（600代）年化收益5.95% vs 传统风险平价4.73%，夏普1.62 vs 1.41，最大回撤-4.98% vs -7.86%，Calmar 1.19 vs 0.60，且在300-600训练代数、随机种子、起点延后10日及全球股指组合上均跑赢传统方法。
---

# 人工智能 45：cGAN 应用于资产配置

## 1. 元数据与来源说明

- **报告标题**：人工智能 45：cGAN 应用于资产配置（Page 1 核验）
- **作者**：林晓明（SAC: S0570516010001 / SFC: BPY421）、李子钰（SAC: S0570519110003）、何康（SAC: S0570520080004）、王晨宇（SAC: S0570119110038）
- **机构**：华泰证券（华泰研究）
- **发布日期**：**2021-04-19**（Page 1 核验“2021 年 4 月 19 日”，共 35 页）
- **本地 PDF**：`raw_sources/github/track_b/huatai-finengi-report/【华泰金工】人工智能45：cGAN应用于资产配置.pdf`
- **库内重叠映射**：`external_report_ids: ["4487959"]`（对应 `kb.sqlite` 中 `rpt_4487959` / `doc_aliases.alias_id = 4487959`）。
- **核心参考文献**：Mariani et al. (2019), *PAGAN: Portfolio analysis with generative adversarial networks*, arXiv:1909.10578；Gulrajani et al. (2017), *Improved training of Wasserstein GANs*, arXiv:1704.00028；Bai et al. (2018), TCN, arXiv:1803.01271。
- **校验方式**：`pdftotext -layout` 全文提取 + `read_file` 图像核验 Page 1、Page 9-11（网络结构图、图表 3/5/6、WGAN-GP 损失公式与后验协方差公式）。

## 2. 核心逻辑、精确公式与实现口径

### 2.1 贝叶斯风险定义与优化框架（p.6-8）

针对传统历史协方差的三大缺陷（时间序列波动替代截面风险、历史不等于未来、仅含线性信息），将隐空间未来市场状态 $z \sim \mathcal{N}(0, I)$ 经历史规律（条件序列 $R_W$ 到对照序列 $R_T$ 的映射）修正为后验分布：
$$p(z \mid R_W \to R_T) \propto p(R_W \to R_T \mid z)\,p(z)$$

将生成得到的未来 $T=20$ 日多资产后验协方差矩阵 $\tilde{\Sigma}_T$ 代入标准**风险平价优化问题**（CCD 循环坐标下降求解）：
$$\arg\min_{\mathbf{w}} \sum_{i=1}^{K}\left(\frac{w_i[\tilde{\Sigma}_T \mathbf{w}]_i}{\mathbf{w}'\tilde{\Sigma}_T\mathbf{w}} - \frac{1}{K}\right)^2, \quad \text{s.t. }\sum_{i=1}^{K} w_i = 1,\; 0 \le w_i \le 1$$

### 2.2 cGAN 网络架构与相对 PAGAN 的三项关键改进（p.9-11）

相对 Mariani et al. (2019) 原版的改进：(1) 用**对数收益率**替代非平稳资产价格；(2) 每个资产压缩特征数从 1 增至 **6**；(3) **移除生成器最后一层转置卷积激活函数**（原 ReLU 会产生负值截断零值和梯度消失）。

- **$3\sigma$ 标准化（严防前视）**：对条件序列 $x_t$ 用其自身均值 $\bar{x}_t$ 和标准差 $\sigma(x_t)$ 标准化，且**对照序列、生成序列与反标准化全部复用条件序列的参数**：
  $$x_t \leftarrow \frac{x_t - \bar{x}_t}{3\sigma(x_t)}, \qquad \tilde{y}_t \leftarrow 3\tilde{y}_t\sigma(x_t) + \bar{x}_t$$

- **条件生成器 $G$（图表 3，p.10）**：
  - 输入：条件序列 $W=40$、通道数 $K$；隐状态随机数 `6K` 维 i.i.d. $\mathcal{N}(0,1)$。
  - 编码端：4 层 1D 卷积（`kernel=5, stride=2`, BatchNorm, `LeakyReLU(0.2)`），输出通道 `2K → 4K → 8K → 16K`。
  - 瓶颈层：FC1 `48K → 6K`（`LeakyReLU(0.2)`），与 `6K` 随机数拼接为 `12K`。
  - 解码端：FC2 `12K → T·K`（reshape 为 `T/4 × 4K`, `LeakyReLU(0.2)`）；2 层 1D 转置卷积（`kernel=4, stride=2`, **无 BN**），通道 `2K`（`LeakyReLU(0.2)`）$\to$ `K`（**无激活函数**）。

- **条件判别器 $D$（图表 5，p.10）**：
  - 输入：条件序列与对照/生成序列拼接，形状 `(W+T) × K`。
  - 特征提取：5 层 1D 卷积（`kernel=5, stride=2`, **无 BN**，因 WGAN-GP 对单样本独立施加梯度惩罚），输出通道 `2K → 4K → 8K → 16K → 32K`，`LeakyReLU(0.2)`。
  - 正则化：`Dropout(p=0.5)`（**仅训练 $D$ 时开启，训练 $G$ 时关闭**）。
  - 判别头：FC1 `64K → 32`（`LeakyReLU(0.2)`）$\to$ FC2 `32 → 1`（无激活）。

- **WGAN-GP 目标函数与训练参数（p.11，图表 6）**：
  $$\max_G \mathbb{E}_{z\sim p(z)}[D(G(z))]$$
  $$\max_D \mathbb{E}_{x\sim p(\text{data})}[D(x)] - \mathbb{E}_{z\sim p(z)}[D(G(z))] - \lambda\,\mathbb{E}_{\bar{x}\sim p(\epsilon x+(1-\epsilon)G(z))}\!\left[(\|\nabla_{\bar{x}} D(\bar{x})\|_2 - 1)^2\right]$$
  其中 $\epsilon \sim U(0,1)$；**未报告参数**：原 PDF **未披露梯度惩罚系数 $\lambda$ 的具体取值**（Gulrajani et al. 2017 常规默认 `10`）。
  - 优化器：Adam；`lr_G = 2e-5`，`lr_D = 5e-5`；`batch_size = 32`；`G:D 训练比 = 1:1`；`Python 3.7 + CUDA 10.0 + PyTorch 1.1.0`。
  - *原文笔误提示*：p.11 正文将 $D$ 误写为“条件生成器函数”，应为条件判别器函数。

### 2.3 拉丁超立方采样（LHS）与后验协方差估计（p.11-12）

- 为避免 $K=3$（18 维隐空间）网格采样维度灾难（$2^{18}\approx 3\times10^5$），采用 **LHS**：将每维概率空间 $[0,1]$ 等分为 $s=20$ 份并满足每轴超平面仅 1 样本，重复 $M=50$ 次共得 **`n = 1000` 组样本**，经正态逆 CDF 映射至 $z$。
- 反标准化后将对数收益率转为 $T=20$ 日累计收益率 $R_{k,T}^{(i)} = \exp\!\left(\sum_{t=1}^{20}\tilde{r}_{k,t}^{(i)}\right) - 1$，据此直接计算 $K\times K$ 样本协方差矩阵 $\tilde{\Sigma}_T$。

### 2.4 生成序列 8 维质量评价指标（p.13-16）

单资产 6 项：滞后 1-5 阶自相关均值 `AC`、偏自相关均值 `PAC`、Jarque-Bera 非正态性 `p_JB`、20 日滚动波动率中位数、绝对收益自相关幂律衰减 $\beta$（真实约 0.1-0.5）、粗细波动率差 $\Delta\rho_{cf}^\tau(t)$（唯一未能复现的指标，因转置卷积缺乏因果约束）。两资产 2 项：0/1 期交叉相关均值、20 日滚动相关系数 IQR（不稳定性）。

### 2.5 已核验实证结果（2012-01-04 ~ 2021-03-31，无交易成本）

**滚动设置**：每 `20` 个交易日调仓，每次回看调仓日前 `1000` 个交易日（生成 `941` 条 `40+20` 训练样本）；传统风险平价同样用过去 `1000` 日拆为 `50` 段非重叠 20 日收益计算协方差。主资产池：`沪深300 (000300.SH)`、`中债-国债总财富指数 (CBA00601.CS)`、`SGE黄金9999 (AU9999.SGE)`。

**表 1：不同训练代数与稳健性实验对比（p.21 图表 18、p.23 图表 25）**

| 实验组 | 方法 | 年化收益率 | 年化波动率 | 夏普比率 | 最大回撤 | Calmar 比率 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 基准（沪深300/国债/黄金） | 传统风险平价 | 4.73% | 3.36% | 1.41 | -7.86% | 0.60 |
| 训练 300 代 | cGAN | 5.40% | **2.94%** | **1.83** | -5.06% | 1.07 |
| 训练 400 代 | cGAN | 5.49% | 3.10% | 1.77 | -5.25% | 1.05 |
| 训练 500 代 | cGAN | 5.70% | 3.34% | 1.71 | **-4.92%** | 1.16 |
| **训练 600 代（基础模型）** | **cGAN** | **5.95%** | 3.68% | **1.62** | -4.98% | **1.19** |
| 训练种子 = 0（600 代） | cGAN | 5.66% | 3.09% | **1.83** | -5.98% | 0.95 |
| 生成种子 = 0（600 代） | cGAN | 5.95% | 3.71% | 1.60 | -5.05% | 1.18 |
| 起点延后 10 日（传统） | 传统风险平价 | 4.68% | 3.45% | 1.35 | -8.50% | 0.55 |
| 起点延后 10 日（600 代） | cGAN | 5.80% | 3.62% | 1.60 | -7.58% | 0.77 |
| 全球股指（中证800/富时100/标普500） | 传统风险平价 | 8.79% | 13.31% | 0.66 | -28.43% | 0.31 |
| 全球股指（600 代） | cGAN | **9.83%** | 13.48% | **0.73** | -28.23% | **0.35** |

- **机制拆解与局限提示**（p.23, p.26, p.28, p.31）：
  1. **换手率偏高且未扣费**：原报告 p.1/p.31 明确提示“cGAN 模型仓位波动更剧烈、换手率较高，回测**未考虑交易成本**”，实盘需验证成本侵蚀及换手率惩罚项（如仓位平滑/L1 惩罚）。
  2. **对训练随机种子敏感**：生成种子变化影响极小（LHS 有效弥补），但**训练种子变化导致夏普 1.62 vs 1.83、回撤 -4.98% vs -5.98%**——实盘必须对多个训练种子做 **Bagging 集成协方差平均**。
  3. **波动水平系统性高估**：图表 36 显示 cGAN 模拟波动中位数均高于真实值（沪深 300: `0.0146` vs `0.0113`；国债: `0.0014` vs `0.0011`；黄金: `0.0094` vs `0.0073`），但相对排序正确（注：风险平价权重对等比例放大不敏感）。
  4. **隐含近端加权效应**：cGAN 在生成时仅以**最近 40 日**为条件，故比等权回看 1000 日的传统协方差反应更灵敏（接近 EWMA/DCC 的非线性升级版）——**实证未与 EWMA/GARCH/Ledoit-Wolf 收缩等动态协方差基线对比**，增量 Alpha 有待与这些强基线对照确认。

## 3. 多资产迁移与落地评估

- **A 股低频/中频 (`Ashare_LFT`)**：
  - 适用于 **多资产 ETF / 风格指数 / 宏观因子风险预算配置**（`direct`），不适合直接用于 3000+ 个股（$K$ 太大导致卷积通道 `32K` 与协方差维数爆炸，需先降维至行业/风格/PCA 因子）。
  - 落地前必须：(1) 加入 **EWMA / DCC-GARCH / Ledoit-Wolf** 强基线对照；(2) 用 **5-10 个随机种子 Bagging**；(3) 加入**交易成本与换手惩罚**；(4) 尝试条件编码端 `6K` 潜特征作为时序 Alpha 嵌入（报告 p.30 建议方向）。
- **商品期货 / 股指期货 / 国债期货 (`Futures`)**：
  - **可直接用于分钟/日频 CTA 与跨资产期货组合（`direct`）**：在 `IF/IC + T/TF + AU/CU/RB/SC` 等 3-10 个主力连续合约上，可直接用 cGAN 预测未来 20 日（或分钟级未来 20 bar）协方差矩阵做风险平价/波动率目标配权，且**纯价量驱动、无需外部另类数据、无 L3 依赖**。
  - **注意点**：商品连续合约需用复权后对数收益率防换月跳空；建议评估加入成交量/持仓量通道。
- **高频做市/执行 (`hft_maker`)**：
  - 月频训练无法实时跑在毫秒级主循环，但**离线预训练条件生成器**可用于生成极端流动性/波动率压力情景（scenario stress testing），用于盘前确定多品种库存相关性惩罚与保证金缓冲（VaR/ES 后验估计）。
- **可直接落地的候选因子/信号表达式清单**：
  1. `cgan_wgangp_cov_20d`: 条件序列 $W=40$（3σ 标准化）$\to$ 1D-Conv 自编码器+WGAN-GP（训练 300-600 代，多随机种子 Bagging）$\to$ LHS 1000 采样 $\to$ 反标准化累计 20 日收益协方差 $\tilde{\Sigma}_{20}$。
  2. `lhs_sobol_latent_sampler`: 对 $6K$ 维均匀空间分 $s=20$ 层、重复 $M=50$ 次 LHS 采样再经 $\Phi^{-1}$ 映射正态隐向量。
  3. `cgan_rp_ccd_weights`: 对 $\tilde{\Sigma}_{20}$ 求解风险平价最优权重（建议叠加换手率正则 $\gamma\|\mathbf{w}-\mathbf{w}_{t-1}\|_1$）。
  4. `gen_stylized_facts_suite`: 8 维质检函数（AC/PAC/JB-p/波动中位数/幂律聚集 $\beta$/粗细波动差/交叉相关/滚动相关 IQR）。
