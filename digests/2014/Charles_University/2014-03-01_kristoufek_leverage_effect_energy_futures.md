---
schema_version: '2.0'
doc_id: paper_kristoufek_2014_energy_leverage
title: Leverage effect in energy futures（能源期货中的杠杆效应与波动率长记忆检验）
source_type: academic_paper
institution: Charles_University
institution_type: academic
source_channel: arXiv:1403.0064v1 [q-fin.ST] / Energy Economics preprint
series: Energy Economics Preprint
authors:
- Ladislav Kristoufek
report_date: '2014-03-01'
year: '2014'
publish_date: '2014-03-01'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- futures_commodity
applicable_assets:
- futures_commodity
- futures_index
- options_commodity
- equity
migration_matrix:
  cn_equity: direct
  futures_commodity: native
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: direct
research_domain: timing_regime
strategy_tracks:
- cta_trend_momentum
- signal_processing_timing
economic_l1:
- volatility_higher_moments
economic_l2:
- realized_vol_idiosyncratic
- range_amplitude
input_freq: daily
holding_horizon: multi_horizon
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- statistical_econometric
- time_series_signal
- signal_processing
kb_status: tier1_verified
external_report_ids: []
source_url: https://arxiv.org/abs/1403.0064
digest_rel_path: digests/2014/Charles_University/2014-03-01_kristoufek_leverage_effect_energy_futures.md
abstract: 论文采用非参数 Garman-Klass 极差方差估计量剥离模型误设偏误，系统检验 2000-01-01 至 2013-06-30 期间 Brent 原油、WTI 原油、取暖油（Heating Oil）与天然气（Natural Gas）主力期货的杠杆效应与长记忆特征。Lo 修正 R/S 与重标度方差检验及 Local Whittle/GPH 估计显示四品种对数波动率 Hurst 指数均接近 1（1.0248–1.0997，处于平稳与非平稳边界）。采用抗非平稳与月度展期季节性的 DCCA 与 DMCA 互相关系数（s=λ=20）检验发现：Brent 与 WTI 原油呈现显著标准杠杆效应（ρ_DCCA=-0.1704 / -0.1934），取暖油不显著（-0.0755），天然气呈现显著反向杠杆效应（+0.1110）；重标度协方差检验表明四者均不存在长程幂律互相关。
---

# Leverage effect in energy futures（能源期货中的杠杆效应与波动率长记忆检验）

## 1. 元数据与来源说明

- **原始标题**：*Leverage effect in energy futures*
- **作者与机构**：Ladislav Kristoufek（Institute of Information Theory and Automation, Academy of Sciences of the Czech Republic；Institute of Economic Studies, Faculty of Social Sciences, Charles University in Prague）。
- **发表/上传日期**：2014-03-01（arXiv 印记 `arXiv:1403.0064v1 [q-fin.ST] 1 Mar 2014`；首页左下标注 *Preprint submitted to Energy Economics, March 4, 2014*）。
- **来源链接**：[arXiv:1403.0064](https://arxiv.org/abs/1403.0064) / 原始 PDF：`raw_sources/github/track_a/CTA-Quant-Papers/38_Leverage_Effect_Energy_Futures_Kristoufek2014.pdf`（19 页）。
- **校验口径**：通过 `pdftotext -layout` 全文提取 19 页并核对首页图像，完整摘录核心公式（式 1–12）及全部实证表格（Tables 1–5）。

---

## 2. 核心逻辑、精确公式与实现口径

论文的核心方法论贡献在于：**不预先假设任何参数化 GARCH/EGARCH 非对称波动率模型**，而是将波动率独立估计出来，并专门针对期货波动率的「边界非平稳长记忆性」和「月度换月展期季节性」选用去趋势互相关统计量，避免模型误设与伪回归。

### 2.1 无模型波动率估计：Garman-Klass（式 1）

对日内开高低收 $(O_t, H_t, L_t, C_t)$ 定义日度方差估计量：

$$\hat{\sigma}_{GK,t}^2 = \frac{\left(\log(H_t/L_t)\right)^2}{2} - (2\log 2 - 1)\left(\log(C_t/O_t)\right)^2$$

因该估计量不含隔夜跳空方差，论文同步采用**日内对数收益** $r_t = \log(C_t) - \log(O_t)$，并进一步将收益按波动率标准化为 $r_t^{\text{std}} = r_t / \hat{\sigma}_{GK,t}$，对波动率取对数 $\log(\hat{\sigma}_{GK,t})$（或 $\log(\hat{\sigma}_{GK,t}^2)$，后续分析全部基于标准化收益与对数波动率）。

### 2.2 长记忆检验与 Hurst 指数估计（式 2–9）

1. **Lo 修正重标度极差检验（Modified R/S）**：$V_T = (R/S)_T / \sqrt{T}$，其中 $S \equiv \hat{s}_{xx,q}$ 采用 Bartlett 核 HAC 方差估计，最优滞后阶数：

   $$q^* = \left\lfloor \frac{3T^{1/3}}{2}\left(\frac{2|\hat{\rho}(1)|}{1 - \hat{\rho}(1)^2}\right)^{2/3} \right\rfloor$$

2. **重标度方差检验（Giraitis et al., 2003）**：$M_T = \text{var}(X) / (T S^2)$，其中 $X$ 为去均值累积剖面序列。
3. **频域 Hurst 指数估计（截断参数 $m = T^{0.6}$）**：
   - **Local Whittle**（式 7–8）：$\hat{H} = \arg\min_H \left[\log\left(\frac{1}{m}\sum_{j=1}^m \lambda_j^{2H-1} I(\lambda_j)\right) - \frac{2H-1}{m}\sum_{j=1}^m \log \lambda_j\right]$，$\lambda_j = 2\pi j / T$。
   - **GPH**（式 9）：$\log I(\lambda_j) \propto -(H - 0.5)\log[4\sin^2(\lambda_j/2)]$。其中分数阶差分参数满足 $d = H - 0.5$。

### 2.3 抗非平稳与抗季节性的杠杆效应互相关（式 10–11）

由于期货合约约每 **20 个交易日**存在一次主力换月/展期季节性且波动率 $H \approx 1$，传统 Pearson 相关失效。论文采用窗口 $s = \lambda = 20$（过滤月度换月趋势）的两类去趋势系数：

- **DCCA 互相关系数**（Zebende, 2011）：

  $$\rho_{DCCA}(s) = \frac{F_{DCCA}^2(s)}{F_{DFA,x}(s) F_{DFA,y}(s)}$$

  （分窗线性去趋势，计算累积剖面序列的去趋势协方差与各自去趋势标准差之比。）

- **DMCA 互相关系数**（Kristoufek, 2014a）：

  $$\rho_{DMCA}(\lambda) = \frac{F_{DMCA}^2(\lambda)}{F_{x,DMA}(\lambda) F_{y,DMA}(\lambda)}$$

  （无需分箱切窗，采用长度为 $\lambda$ 的**中心移动平均**去趋势；文内显著性 $p$ 值由 **10,000 次 Fourier 随机化**保持自相关结构并打乱互相关得到。）

### 2.4 长程互相关检验：重标度协方差（式 12）

$$M_{xy,T}(q) = q^{\hat{H}_x + \hat{H}_y - 1}\frac{\widehat{\text{Cov}}(X_T, Y_T)}{T \hat{s}_{xy,q}}$$

若收益序列未检出长记忆，则设 $\hat{H}_x = 0.5$；波动率 $\hat{H}_y$ 取 Local Whittle 与 GPH 均值。通过 Moving-Block Bootstrap 计算 $p$ 值。

### 2.5 实证结果汇总（2000-01-01 至 2013-06-30 主力连续合约，Tables 2–5）

| 品种 | 对数波动率 $V_T$ ($q^*$) | 对数波动率 $M_T$ | Local Whittle $\hat{H}$ (SE) | GPH $\hat{H}$ (SE) | 均值 $\hat{H}$ | $\rho_{DCCA}(20)$ ($p$) | $\rho_{DMCA}(20)$ ($p$) | $M_{xy,T}(q)$ ($p$) | 效应结论 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Brent 原油** | 2.6776 (18)* | 0.6971* | 1.0448 (0.0437) | 1.0383 (0.0580) | 1.0415 | **-0.1704** (<0.01) | **-0.0536** (<0.01) | -70.4810 (>0.1) | **标准杠杆效应**（无长程互相关） |
| **WTI 原油** | 2.8426 (20)* | 0.5708* | 1.1008 (0.0440) | 1.0987 (0.0612) | 1.0997 | **-0.1934** (<0.01) | **-0.0811** (<0.01) | 68.5844 (>0.1) | **标准杠杆效应**（无长程互相关） |
| **取暖油** | 3.2812 (19)* | 0.8271* | 1.0803 (0.0440) | 1.1861 (0.0660) | 1.0832 | -0.0755 (0.0599) | -0.0179 (0.0240) | 117.7159 (>0.1) | 1% 水平下**不显著** |
| **天然气** | 2.6474 (15)* | 0.4882* | 1.0659 (0.0440) | 0.9838 (0.0640) | 1.0248 | **+0.1110** (<0.01) | **+0.0518** (<0.01) | -452.8543 (>0.1) | **反向杠杆效应**（无长程互相关） |

*注：`*` 表示 $p < 0.01$；原始收益对数均未检出长记忆（$p > 0.05$）；天然气标准化收益呈现弱长记忆迹象（$V_T=2.0182, p=0.0171$; $M_T=0.2520, p=0.0281$）。另外 Table 3 中取暖油 Local Whittle (1.0803) 与 GPH (1.1861) 的算术平均应为 `1.1332`，原文表格印刷为 `1.0832`（特此标注原表印刷笔误）。*

**核心实务发现**：
1. 能源期货波动率均呈极强长记忆（$H \approx 1$，处于平稳/非平稳边界），但与股票指数相比，原油杠杆效应绝对强度明显较弱。
2. **并非所有商品都是「跌时高波」**：天然气受冬季/储气库供应冲击驱动呈显著**反向杠杆效应（涨时高波）**，若盲目套用股票式非对称波动率模型（EGARCH/GJR-GARCH）做风控或期权定价将导致严重系统性偏差。
3. 杠杆效应仅停留在短期/局部尺度（无幂律长程互相关）。
4. **论文未报告**：具体样本量 $T$ 精确值、滚动窗口动态 $\rho_{DCCA}$ 演化曲线及交易策略回测绩效。

---

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：
  - *直接适用*：Garman-Klass 极差波动率（仅需日频 OHLC）可作为低成本高效波动率代理替代收盘价滚动标准差；滚动窗口 $\rho_{DCCA}(20)$ 或后向版 $\rho_{DMCA}(20)$（**注意**：实盘信号须将原文中心移动平均改为后向移动平均以消除前视偏差！）可构造个股/行业「量价波动非对称性」截面因子或指数尾部风险状态变量。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - *可直接用于分钟/日频 CTA*：**原生（Native）匹配！** 国内期货（SC 原油、FU 燃油、LU 低硫燃油、PG 液化气、ZC/JM 动力煤焦煤及农产品/黑色系）同样存在强换月展期周期与 $H\approx 1$ 波动率长记忆。落地应用有三点：
    1. **期权波动率偏度（Skew）与定价前置检验**：对商品期权标的事先检验 $\rho_{DCCA}$ 符号，区分「下跌恐慌型」（原油、股指）与「上涨逼空型」（天然气、农产品/双焦旺季）；
    2. **CTA 动态止损与仓位缩放**：正向杠杆品种下跌放波须更快缩仓，反向杠杆品种上涨放波时追涨趋势仓位需设波动率上限防止尖顶急反转；
    3. **波动率长记忆因子**：利用 $\hat{H}_{\text{vol}}$ 识别商品波动率体制转换。
  - *可用 500ms 五档快照近似替代 L3*：无 L3 依赖；若在高频分钟 bar 上计算 GK 波动率可替代 RV。
  - *依赖逐笔委托无法直接复现*：无。
- **高频做市/执行（`hft_maker`）**：
  - 可用分钟级滚动后向 $\rho_{DMCA}$ 实时识别标的当前处于「急跌放波（标准杠杆）」还是「逼空放波（反向杠杆）」，动态非对称调整买卖两侧挂单价差与库存惩罚系数（inventory risk aversion $\gamma$）。
- **可直接落地的候选因子/信号表达式清单**：
  1. `Garman-Klass 日方差估计`: $\hat{\sigma}_{GK,t}^2 = \frac{1}{2}(\ln(H_t/L_t))^2 - (2\ln 2 - 1)(\ln(C_t/O_t))^2$
  2. `波动率标准化收益`: $r_t^{\text{std}} = (\ln C_t - \ln O_t) / \hat{\sigma}_{GK,t}$
  3. `去趋势杠杆效应系数(实盘因果版)`: $\rho_{DMCA}^{\text{causal}}(\lambda=20)$ 作用于 $(r_t^{\text{std}}, \ln \hat{\sigma}_{GK,t})$（用后向 MA 替代中心 MA 杜绝前视）
  4. `波动率 Hurst 长记忆指标`: $\hat{H}_{\text{LW}}(m=T^{0.6})$ 衡量波动率持续性与非平稳风险
