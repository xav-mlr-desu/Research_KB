---
schema_version: '2.0'
doc_id: pdf_htsc_ai13_custom_loss_2018
title: 人工智能 13：人工智能选股之损失函数的改进
source_type: broker_pdf
institution: 华泰证券
institution_type: sellside_broker
source_channel: 华泰证券研究所
series: 华泰人工智能系列
authors:
- 林晓明
- 陈烨
- 李子钰
report_date: '2018-08-02'
year: '2018'
publish_date: '2018-08-02'
content_genre: deep_research
curation_tier: tier1_chart_verified
is_overseas_translation: false
market_region: cn_onshore
primary_assets:
- equity
applicable_assets:
- equity
- futures_commodity
- futures_index
- etf_lof
migration_matrix:
  cn_equity: native
  futures_commodity: direct
  futures_index: direct
  futures_treasury: direct
  etf_lof: direct
  convertible_bond: direct
  options: adapt_needed
research_domain: ai_ml_infrastructure
strategy_tracks:
- cs_multifactor
- index_enhancement
- dl_rl_gp_mining
economic_l1:
- ml_composite_meta
- liquidity_microstructure
economic_l2:
- multi_factor_combiner
- spread_impact_exec
input_freq: monthly_quarterly
holding_horizon: medium_swing
data_tiers:
- price_daily_ohlcv
- fundamental_pit
reproducibility: ready_formula
methodology:
- tree_boosting
- convex_portfolio_opt
- closed_form_formula
kb_status: tier1_verified
external_report_ids:
- '5931042'
source_url: local://raw_sources/github/track_b/huatai-finengi-report/【华泰金工】人工智能13：人工智能选股之损失函数的改进20180802.pdf
digest_rel_path: digests/2018/华泰证券/2018-08-02_htsc_ai13_custom_loss.md
abstract: 华泰人工智能系列第 13 篇（林晓明/陈烨/李子钰，2018-08-02）直击机器学习默认损失函数与金融交易目标错配的痛点，给出 XGBoost 自定义一阶/二阶导数（grad/hess）的完整 Python 实现并系统实证两类定制损失（2011.01–2018.07）：(1) 类别不平衡加权对数损失 Weighted LogLoss（针对超额阈值 3%/4%/5% 的稀疏正样本设 beta=n1/n2，9 个月训练）：显著提高召回率（3% 阈值 47.95%->54.68%，5% 阈值 41.31%->51.25%）并把中证 500 行业中性组合超额从 18.97%/IR 2.57 提至 23.74%/IR 3.09，但报告诚实指出在严格市值中性化后优势消失；(2) 广义换手率惩罚损失 L1(y_it, y_hat_it) + lambda * L2(y_hat_{i,t-1}, y_hat_it)（72 个月训练，严格中证 500 行业+市值中性 2% 个股偏离）：lambda=0.1 时在降低月双边换手 8.21pp（154.03%->145.82%）的同时反向提升绩效（超额 16.20%->17.73%、夏普 0.71->0.81、IR 2.62->2.79、RankIC 13.49%->13.67%）；lambda=0.3 将换手砍掉 23.5pp 至 130.50%（超额仍守住 16.29%），但 2017 年后随 lambda 升高 RankIC 单调衰减（9.50%->8.99%->7.02%->6.22%），揭示高换手惩罚会锁死风格适应力。【重大审计捕获】第 6 页将 Loss1 = y log(f(x)) 错标为“假阳性 FP”、Loss2 = (1-y) log(1-f(x)) 错标为“假阴性 FN”，两者定义完全写反！
---

# 人工智能 13：人工智能选股之损失函数的改进

## 1. 两类定制损失函数与 XGBoost 自定义 `grad/hess`
XGBoost 支持传入自定义目标函数 `obj(preds, dtrain) -> (grad, hess)`，直接将业务约束前移至模型训练阶段而非事后组合优化补救：

### 1.1 类别不平衡加权对数损失（Weighted LogLoss）
当正样本设为“下期跑赢基准超额 $>3\%/4\%/5\%$”时，正负样本严重失衡（正样本数 $n_1 \ll$ 负样本数 $n_2$）。构造加权交叉熵：
$$\mathcal{L}_{\text{w}}(y, \hat{p}) = -\Big[y \ln \hat{p} + \beta (1 - y) \ln(1 - \hat{p})\Big], \quad \beta = \frac{n_1}{n_2}$$
其中 $\hat{p} = \sigma(\hat{z}) = (1+e^{-\hat{z}})^{-1}$，对 log-odds $\hat{z}$ 求导得精确梯度与海森矩阵：
$$g_i = \frac{\partial \mathcal{L}_{\text{w}}}{\partial \hat{z}_i} = \hat{p}_i \big(y_i + \beta(1-y_i)\big) - y_i, \qquad h_i = \frac{\partial^2 \mathcal{L}_{\text{w}}}{\partial \hat{z}_i^2} = \hat{p}_i(1-\hat{p}_i)\big(y_i + \beta(1-y_i)\big)$$

### 1.2 广义换手率惩罚损失（Turnover-Penalized Loss）
直接惩罚相邻两期预测得分的跳变（将低换手目标直接写入训练梯度）：
$$\mathcal{L}_{\text{turn}} = L_1(y_{i,t}, \hat{y}_{i,t}) + \lambda \cdot L_2(\hat{y}_{i,t-1}, \hat{y}_{i,t})$$
取 $L_1$ 为标准对数损失（或 MSE）、$L_2(\hat{y}_{i,t-1}, \hat{y}_{i,t}) = \frac{1}{2}(\hat{y}_{i,t} - \hat{y}_{i,t-1})^2$（或其交叉熵等价形式），在迭代训练中直接向梯度叠加正则项 $\lambda(\hat{y}_{i,t} - \hat{y}_{i,t-1})$ 及二阶导 $+\lambda$，迫使模型学习**时间上更平滑、跨期自相关更高的预测信号**。

## 2. 核心实证结果（2011-01 至 2018-07）

### 2.1 Weighted LogLoss（9 个月滚动训练）
- **召回率提升**：正样本超额阈值 `3%` 时 Recall 由 `47.95%` 升至 **`54.68%`**；阈值 `5%` 时由 `41.31%` 升至 **`51.25%`**。
- **行业中性组合（对冲中证 500）**：在 `5%/3%` 样本配比下，年化超额由基准 `18.97%`（IR `2.57`）大幅提至 **`23.74%`**（IR **`3.09`**）。
- **诚实边界检验**：报告明确指出，一旦施加**严格市值中性化**，Weighted LogLoss 相对标准 LogLoss 的超额优势基本消失（说明高超额正样本高度集中于小盘高波股，加权放大了小市值暴露）。

### 2.2 广义换手率惩罚损失（72 个月训练，严格中证 500 行业+市值中性，2% 个股偏离）

| 惩罚系数 $\lambda$ | 月双边换手率 | 年化超额收益 | 策略夏普 | 信息比率 (IR) | 全区间 RankIC | 2017 年后 RankIC |
|---:|---:|---:|---:|---:|---:|---:|
| `0.0`（标准基准） | `154.03%` | `16.20%` | `0.71` | `2.62` | `13.49%` | **`9.50%`** |
| **`0.1`（帕累托最优）** | **`145.82%`**（`-8.21pp`） | **`17.73%`** | **`0.81`** | **`2.79`** | **`13.67%`** | `8.99%` |
| `0.2` | 下降 | 未报告细目 | 未报告 | 未报告 | 未报告 | `7.02%` |
| `0.3`（强降换手） | **`130.50%`**（`-23.53pp`） | `16.29%` | 未报告 | 未报告 | 未报告 | **`6.22%`** |

- **核心机理权衡**：适度换手惩罚（$\lambda = 0.1$）起到了**时间维正则化**作用，过滤掉了高频单月噪音翻转，实现“降换手 + 提超额 + 提 RankIC”三赢；但当 $\lambda$ 过高（$\ge 0.2$）且遭遇 2017 年风格剧烈切换时，过度强迫预测连续性会严重拖累风格转向速度，导致 2017 年后 RankIC 从 `9.50%` 单调腰斩至 `6.22%`。

## 3. 重大审计捕获与代码审核
1. **【概念完全写反（原报告第 6 页）】**：原文将 `Loss1 = y * log(f(x))` 标注为“假阳性（False Positive, FP）损失”，将 `Loss2 = (1-y) * log(1-f(x))` 标注为“假阴性（False Negative, FN）损失”——**两者彻底写反**！真实样本 $y=1$ 被误判为 0 才是**假阴性（FN）**，真实样本 $y=0$ 被误判为 1 才是**假阳性（FP）**；尽管正负样本比例推导出的权重方向（提高 $y=1$ 相对权重、压低 $y=0$ 权重 $\beta = n_1/n_2$）最终碰巧与高召回需求一致，复现时务必核对物理含义，切勿照抄原文文字定义。
2. **与组合优化层换手约束的协同**：在模型训练端加轻量 $\lambda$（如 `0.05–0.1`）+ 在组合优化端加显式交易成本惩罚，比单靠任何一端更稳健。

## 4. 跨资产 / 期货 / HFT 迁移评估
- **商品期货 / 股指期货 / 高频做市（`direct`）**：**广义换手惩罚损失 $\mathcal{L}_{\text{turn}} = L_1(y_{i,t}, \hat{y}_{i,t}) + \lambda L_2(\hat{y}_{i,t-1}, \hat{y}_{i,t})$ 是跨资产极高价值的“端到端降滑点”工具！** 在中高频期货和做市预测中，传统 MSE/LogLoss 产出的信号在盘口微噪下频繁正负抖动导致手续费与冲击成本吃光 Alpha；将时序平滑正则直接写入 XGBoost / LightGBM / PyTorch 损失函数，可在训练期就剔除“仅靠高换手博取微弱预测增益”的伪 Alpha 特征。
