# WOP 工作输出协议

**不简化知识本身，而是简化获取知识的过程。**

面向工程、科研与智能体交接，将结果、变更、证据、边界、行动和交付物分层组织。模型无关，不要求改变模型的谨慎表达习惯；让限定条件明确关联其所限制的结论。

版本 v0.1.0-alpha：未经实证验证的设计提案。

| 模块 | 用户问题 | 媒介 |
|---|---|---|
| 摘要 | 做了什么，核心思路是什么？ | 通俗正文 |
| 变更 | 与之前有何区别？ | 对照表、源头索引 |
| 证据 | 为什么相信？ | 实验、论证、图表 |
| 边界 | 能相信到什么程度？ | 限定关系图、风险矩阵 |
| 行动 | 接下来怎么办？ | 优先级、决策树 |
| 交付物 | 如何检查和复现？ | 文件及版本索引 |

先识别预期范围，再选择输出深度；简单问题直接回答。关键限制必须紧贴核心结论，不得藏入附录。图表不得制造虚假精确性。
 
将 [Skill 目录](skill/work-output-protocol/) 复制到 Codex 支持的技能位置，并按需调用 work-output-protocol；其他模型可直接采用 SKILL.md 及相关引用文件。

[详细规范](specification/protocol.md) · [理论基础](specification/design-principles.md) · [可视化规则](skill/work-output-protocol/references/visualization.md) · [工程示例](examples/software-engineering.md) · [科研示例](examples/scientific-research.md) · [数学示例](examples/mathematical-research.md) · [评估](evaluation/methodology.md)

MIT 许可。
