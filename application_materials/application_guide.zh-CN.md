# Financial 10-K Text Agent 申请材料使用指南

本目录是独立的海外硕士申请材料包，不属于网站展示内容。材料面向
Quantitative Finance、Financial Engineering、FinTech、Data Science 和
Applied Machine Learning 等授课型硕士申请。

## 目录内容

- `financial-10k-text-agent-application-brief.pdf`：可作为 optional
  supporting material 的两页英文项目简报。
- `application_project_brief.md`：可编辑的英文项目摘要与证据边界。
- `application_copy_blocks.md`：CV 精简版、CV 技术版、SOP 段落、方向适配句、
  60 秒面试回答和禁用表述。
- `evidence_index.md`：每个主要申请表述对应的公开证据路径。
- `financial-10k-text-agent-application-kit.zip`：上述材料的完整压缩包。

## 三种合规定位

### Quantitative Finance / MFE

重点展示前瞻标签、滚动时间切分、防泄漏、bootstrap 不确定性，以及预测排序与
投资收益之间的区别。核心信号是实证研究设计和风险度量，而不是“做出了盈利策略”。

### FinTech

重点展示端到端金融机器学习系统、数据溯源、模型清单、自动审计、公开产物和
负责任的结论边界。

### Data Science / Applied ML

重点展示仅在训练窗口拟合的文本表示、滚动样本外评估、特征消融、聚类推断、
自动测试、CI 和可复现模型状态。

## 四种使用方式

1. **CV**：空间有限时使用一条精简表述；将项目作为核心经历时使用两条。
2. **SOP**：使用英文证据段落后，必须补充与目标项目具体课程、培养方式或能力
   缺口有关的最后一句。
3. **可选附件**：只有项目明确接受 supporting work 时，才上传两页 PDF。
4. **面试**：用“问题 - 设计 - 结果 - 收获”的结构回答，不要逐字背诵。

## 面试追问准备

至少能够解释：

- Rank IC 衡量什么，以及为什么不等于点预测准确率。
- 20-trading-day embargo 如何降低标签窗口泄漏风险。
- 为什么 TF-IDF/SVD 必须只在训练窗口拟合。
- 为什么只有四个样本外 split 簇会限制 split bootstrap 推断。
- 为什么正向波动率排序结果不等于组合能够产生 alpha。
- 固定 50 家公司面板和 FMP/Yahoo 混合数据带来哪些边界。

## 禁止越界的表述

- 不写 `peer-reviewed publication`；SSRN 上的是 working paper。
- 不写 `profitable strategy` 或 `generated alpha`；预注册组合检验没有建立
  可交易 alpha。
- 不写 `survivorship-free` 或 `institutional-grade data`；公开实验使用固定
  面板和混合公开数据。
- 不写 `accurately predicts volatility`；Rank IC 支持排序，不证明点预测精度。
- 不写 `independently validated`；公开产物可审计，但尚无独立外部采用或评审证据。

文案优化只提高表达的清晰度和可追问性，不增加项目事实本身的证据等级。
