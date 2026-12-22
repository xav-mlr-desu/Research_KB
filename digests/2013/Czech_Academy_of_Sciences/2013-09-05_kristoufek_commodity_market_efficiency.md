---
schema_version: '2.0'
doc_id: arxiv_1309_1492
title: Commodity futures and market efficiency（基于长记忆、分形维数与近似熵的 25 品种商品期货市场有效性指数）
source_type: academic_paper
institution: Czech_Academy_of_Sciences
institution_type: academic
source_channel: arXiv:1309.1492v1 [q-fin.ST]
series: Energy Economics Preprint
authors:
- Ladislav Kristoufek
- Miloslav Vosvrda
report_date: '2013-09-05'
year: '2013'
publish_date: '2013-09-09'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: us_global
primary_assets:
- futures_commodity
applicable_assets:
- futures_commodity
- futures_index
- futures_treasury
- equity
- fx_crypto
migration_matrix:
  cn_equity: direct
  futures_commodity: native
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: adapt_needed
  options: adapt_needed
research_domain: timing_regime
strategy_tracks:
- cta_trend_momentum
- signal_processing_timing
economic_l1:
- momentum_trend
- reversal_mean_reversion
- behavioral_crowding
economic_l2:
- ts_momentum
- short_term_reversal
- herding_attention_noise
input_freq: daily
holding_horizon: multi_horizon
data_tiers:
- price_daily_ohlcv
reproducibility: ready_formula
methodology:
- signal_processing
- statistical_econometric
- closed_form_formula
kb_status: tier1_verified
external_report_ids: []
source_url: https://arxiv.org/abs/1309.1492
digest_rel_path: digests/2013/Czech_Academy_of_Sciences/2013-09-05_kristoufek_commodity_market_efficiency.md
abstract: 论文利用综合市场有效性指数（Efficiency Index, EI）——将全局长记忆 Hurst 指数（Local Whittle 与 GPH 均值）、局部分形维数 D（Hall-Wood 与 Genton 均值）与近似熵（Approximate Entropy, ApEn）距有效市场基准（H*=0.5, D*=1.5, ApEn*=1）的欧氏距离合成——系统评估五大板块 25 个全球商品期货主力合约（2000-01-01 至 2013-07-22）的市场有效性。实证显示：能源板块最有效（取暖油 EI=0.0280、WTI 原油 0.0309），次为软商品、谷物与金属，畜牧等其他农产品最无效（育肥牛 EI=0.3500、活牛 0.2985、瘦肉猪 0.2161，黄金亦达 0.2277）；更关键的是，商品期货打破了股票指数常见的自相似关系 D=2-H，反而呈现 D 与 H 正相关——即“局部持续性（D<1.5，短期趋势可预测）+ 全局反持续性（H<0.5，长期向基本面均值回归）”的双尺度结构。
---

# Commodity futures and market efficiency（基于长记忆、分形维数与近似熵的 25 品种商品期货市场有效性指数）

## 1. 元数据与来源说明

- **原始标题**：*Commodity futures and market efficiency*
- **作者与机构**：Ladislav Kristoufek、Miloslav Vosvrda（Institute of Information Theory and Automation, Academy of Sciences of the Czech Republic & Institute of Economic Studies, Charles University in Prague）。
- **发表/上传日期**：`2013-09-05`（`arXiv:1309.1492v1 [q-fin.ST]`；Preprint submitted to *Energy Economics*, September 9, 2013）。
- **来源链接**：[arXiv:1309.1492](https://arxiv.org/abs/1309.1492) / 原始 PDF：`raw_sources/github/track_a/CTA-Quant-Papers/35_Commodity_Futures_Market_Efficiency_Kristoufek2013.pdf`（20 页）。
- **核验口径**：`pdftotext -layout` 全文 20 页通读，完整核对 Eqs. (1)–(17) 与 Tables 1–2 全部 25 品种实证数值。

---

## 2. 核心逻辑、精确公式与实现口径

### 2.1 三维非有效性度量（Section 3）

令对数价格 $S_{i,t} = \log P_{i,t}$（用于估计局部分形维数 $D$），对数收益率 $r_{i,t} = S_{i,t} - S_{i,t-1}$（用于估计全局长记忆 $H$ 与近似熵 $\text{ApEn}$）：

1. **全局长记忆 Hurst 指数 $H$**（取 Local Whittle 与 GPH 半参数频域估计量均值，截断带宽 $m = T^{0.6}$，规避短记忆偏误）：
   - **Local Whittle**：$\hat{H}_{LW} = \arg\min_{0 \le H < 1} \left[\log\left(\frac{1}{m}\sum_{j=1}^m \lambda_j^{2H-1} I(\lambda_j)\right) - \frac{2H-1}{m}\sum_{j=1}^m \log \lambda_j\right]$，渐近分布 $\sqrt{m}(\hat{H}_{LW} - H^0) \xrightarrow{d} \mathcal{N}(0, 1/4)$；
   - **GPH 回归**：$\log I(\lambda_j) \propto -(H - 0.5)\log(4\sin^2(\lambda_j/2))$（仅用前 $m$ 个低频周期图点）；
   - 有效市场基准 $M_H^* = 0.5$，量程 $R_H = 1$（$H>0.5$ 全局持续趋势，$H<0.5$ 全局反持续均值回归）。
2. **局部分形维数 $D$**（衡量局部粗糙度/短期相关性，取 Hall-Wood 与 Genton 估计量均值，固定 $L=2$ 以最小化偏误）：
   - **Hall-Wood**（盒计数绝对偏差）：$\widehat{A}(l/n) = \frac{l}{n}\sum_{i=1}^{\lfloor n/l \rfloor} |x_{i\lfloor l/n \rfloor} - x_{(i-1)\lfloor l/n \rfloor}|$，
     $$\widehat{D}_{HW} = 2 - \frac{\log \widehat{A}(2/n) - \log \widehat{A}(1/n)}{\log 2}$$
   - **Genton**（稳健变差函数）：$\widehat{V}_2(l/n) = \frac{1}{2(n-l)}\sum_{i=l}^n (x_{i/n} - x_{(i-l)/n})^2$（注：原文 Eq. (10) 下标 `x_{(i-l)l/n}` 为轻微排版笔误），
     $$\widehat{D}_G = 2 - \frac{\log \widehat{V}_2(2/n) - \log \widehat{V}_2(1/n)}{2\log 2}$$
   - 有效市场基准 $M_D^* = 1.5$，量程 $R_D = 1$（$D<1.5$ 局部平滑/短期趋势持续，$D>1.5$ 局部粗糙/短期反转）。
3. **近似熵 $\text{ApEn}$**（Pincus 1991，衡量序列复杂度与可预测性）：
   - 构造嵌入向量 $X_i \in \mathbb{R}^m$，按切比雪夫（Takens）距离 $d[X_i, X_j] = \max_{k=1..m}|u_{i+k-1} - u_{j+k-1}|$ 统计近邻率 $\chi_i^m(r)$，计算 $\Phi^m(r) = \frac{1}{T-m+1}\sum_{i=1}^{T-m+1}\log \chi_i^m(r)$ 与 $\text{ApEn} = \Phi^m(r) - \Phi^{m+1}(r)$（原文 Eq. (14) 前文字把 $T-m+1$ 笔误写为 $N-m+1$）；
   - 按独立均匀分布极限 $-\log(r/\sqrt{3})$ 重标度至 $[0,1]$（有限样本下偶有微超 1，如天然气 `1.1140`），有效市场基准 $M_{AE}^* = 1$，量程 $R_{AE} = 2$。
4. **综合市场有效性指数（Efficiency Index, Eq. 17）**：
   $$EI = \sqrt{\left(\frac{\hat{H} - 0.5}{1}\right)^2 + \left(\frac{\hat{D} - 1.5}{1}\right)^2 + \left(\frac{\widehat{AE} - 1}{2}\right)^2}$$
   $EI$ 越接近 0 表示市场越有效，越大表示结构性偏离随机游走越强（潜在可挖掘 Alpha 越大）。

### 2.2 25 品种实证排名与核心双尺度发现（Table 2，`2000-01-01 ~ 2013-07-22`）

| 排名区间 | 品种（板块） | $\widehat{AE}$ | $\widehat{D}_{HW}$ | $\widehat{D}_G$ | $\hat{H}_{LW}$ | $\hat{H}_{GPH}$ | **EI** |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | ---: |
| **最有效 Top 5** | Heating Oil（能源） | 0.9568 | 1.4943 | 1.4916 | 0.5081 | 0.4592 | **0.0280** |
| | WTI Crude Oil（能源） | 0.9427 | 1.5243 | 1.4987 | 0.5466 | 0.4499 | **0.0309** |
| | Cotton（软商品） | 0.9564 | 1.4702 | 1.4564 | 0.5057 | 0.4735 | **0.0439** |
| | Wheat（谷物） | 0.9133 | 1.5129 | 1.4829 | 0.4626 | 0.5117 | **0.0453** |
| | Coffee（软商品） | 0.9680 | 1.4948 | 1.4606 | 0.4575 | 0.4665 | **0.0469** |
| **代表中游** | Natural Gas（能源） | 1.1140 | 1.5246 | 1.4781 | 0.5210 | 0.5204 | 0.0607 |
| | Brent Crude Oil（能源） | 0.8919 | 1.5307 | 1.5084 | 0.5620 | 0.5986 | 0.0988 |
| | Copper（金属） | 0.8264 | 1.5613 | 1.4974 | 0.6205 | 0.6992 | 0.1843 |
| **最无效 Bottom 5** | Oats（谷物） | 0.9365 | 1.3926 | 1.3696 | 0.4105 | 0.2364 | **0.2152** |
| | Lean Hogs（畜牧） | 0.7081 | 1.3894 | 1.3584 | 0.3795 | 0.4256 | **0.2161** |
| | Gold（金属） | 0.5759 | 1.5161 | 1.4707 | 0.4278 | 0.4067 | **0.2277** |
| | Live Cattle（畜牧） | 0.4527 | 1.4206 | 1.3773 | 0.4433 | 0.4306 | **0.2985** |
| | Feeder Cattle（畜牧） | 0.3857 | 1.3498 | 1.3166 | 0.5751 | 0.3882 | **0.3500** |

- **板块平均有效性排序**：能源（最有效）$>$ 软商品 $>$ 谷物 $>$ 金属 $\gg$ 畜牧/木材（最无效）。
- **核心非标准发现（Figure 5）**：自相似过程满足 $D = 2 - H$（负相关），股指实证亦如此；但商品期货中 **$D$ 与 $H$ 呈正相关**——绝大多数商品同时具有 **$D < 1.5$（局部平滑/短期趋势持续）** 与 **$H < 0.5$（全局反持续/长期均值回归）**，唯有铜（`0.62/0.70`）、钯（`0.56/0.60`）、铂（`0.55/0.55`）、糖（`0.55/0.55`）呈现全局持久性。经济机制在于：商品短期受库存/资金/投机推动呈趋势外推，但长期受边际生产成本与供需均衡牵引回归基本面均值。
- **局限性**：本文为纯统计诊断与市场结构测度，未构建交易策略回测（年化收益/夏普均`未报告`），且全样本静态估计未展示滚动时变 EI 轨迹。

---

## 3. 多资产迁移与落地评估

- **A 股低频/中频（`Ashare_LFT`）**：
  - *直接适用*：滚动计算行业指数/风格因子/个股的 $EI_t$ 及其分项 $(H_t, D_t, \text{ApEn}_t)$，可作为**市场状态门控（Regime Gate）**——在高无效期（$EI$ 升高）提高量价策略权重，在低 $D$（局部平滑）切趋势、高 $D$（局部粗糙）切反转。
- **商品期货 / 股指期货 / 国债期货（`Futures`）**：
  - *可直接用于分钟/日频 CTA*：**极具实战价值的 CTA 战场选择与双尺度策略设计罗盘**！
    1. **品种池与策略匹配**：对高 $EI$ 且低 $D$ 品种（如国内生猪、鸡蛋、红枣、小众农产品）优先部署**短期趋势跟踪**；对 $H<0.5$ 品种配置**中长期基本面/期限结构均值回归**；对高 $H$ 工业品（铜等有色金属）拉长趋势持仓周期；
    2. **动态风险预算加权**：用滚动窗口（如 250 日）的 $EI_t$ 或 $(1.5 - D_t)$ 对 CTA 多品种风险预算做温和倾斜（与华泰 `pdf_htsc_ai25_weak_efficiency` 弱有效性战场选择高度互补！）；
    3. **无前视改造**：实盘必须严格使用向后滚动窗口 $W \in \{120, 250\}$ 估计 $(H, D, \text{ApEn})$，并注意 `ApEn` 对样本长度与阈值 $r$ 敏感（可参考 Sample Entropy 降偏）。
  - *可用 500ms 五档快照近似替代 L3*：无微观盘口依赖。
  - *依赖逐笔委托无法直接复现*：无。
- **高频做市/执行（`hft_maker`）**：在日内 1 分钟/5 分钟序列上滚动计算 Hall-Wood/Genton 分形维数 $D$，当 $D \ll 1.5$（局部强单边趋势）时主动拉宽做市价差、缩减库存容忍度以防范逆向选择。
- **可直接落地的候选因子/信号表达式清单**：
  1. `efficiency_index_ei = sqrt((H_avg - 0.5)^2 + (D_avg - 1.5)^2 + ((ApEn_norm - 1.0)/2.0)^2)`（综合非有效性/可预测性评分）；
  2. `local_trend_roughness_D = 0.5 * (D_HW(log_price, L=2) + D_Genton(log_price, L=2))`（局部分形维数，$D<1.5$ 对应短期趋势持续状态）；
  3. `global_memory_H = 0.5 * (H_LocalWhittle(ret, m=T^0.6) + H_GPH(ret, m=T^0.6))`（全局长记忆指数，$H<0.5$ 对应长期均值回归，$H>0.5$ 对应长期趋势）；
  4. `dual_scale_regime_spread = (1.5 - D_avg) - (H_avg - 0.5)`（商品特有的“短趋势-长回归”双尺度分离度）。
