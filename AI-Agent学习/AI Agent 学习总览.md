# AI Agent 学习总览

## 学习目标

把 AI Agent 从“会用工具”学到“能设计、实现、评估一个可靠的 agent 系统”。

核心判断标准：
- 能解释 [[AI Agent 的底层原理]]
- 能手写一个 [[Agent Loop]]
- 能设计安全的 [[Tool Calling]]
- 能用 [[RAG 与 Memory]] 补充外部知识
- 能用 [[Agent 可靠性与评估]] 判断结果是否可信

## 学习主线

1. 先理解 LLM 的能力边界
2. 再理解 agent 的运行循环
3. 然后掌握工具调用和状态管理
4. 接着学习 RAG、memory、planning
5. 最后补上可靠性、权限、安全和评估

## 推荐顺序

| 阶段 | 主题 | 目标 |
| --- | --- | --- |
| 1 | [[LLM 基础]] | 知道模型能做什么、不能做什么 |
| 2 | [[Agent Loop]] | 理解 agent 如何一步步完成任务 |
| 3 | [[Tool Calling]] | 让 agent 调用真实工具做事 |
| 4 | [[RAG 与 Memory]] | 让 agent 获取外部知识和上下文 |
| 5 | [[Planning 与任务分解]] | 让 agent 拆解复杂任务 |
| 6 | [[Agent 可靠性与评估]] | 判断 agent 是否真的可靠 |
| 7 | [[多 Agent 协作]] | 理解多角色协作的适用边界 |

## 实践项目

按难度递增：

1. [[项目 1：URL 总结 Agent]]
2. [[项目 2：个人知识库问答 Agent]]
3. [[项目 3：本地文件操作 Agent]]
4. [[项目 4：代码仓库分析 Agent]]

## 学习原则

- 不要只看框架教程，要手写一次最小 agent loop。
- 不要过早学习多 agent，大多数任务单 agent 足够。
- 不要把 memory 当魔法，记忆质量差会污染判断。
- 可靠性来自工具、约束、日志、验证和评估，不是来自“让模型多想”。

## 待补充

- [ ] 选择 Python 还是 JavaScript 作为主实践语言
- [ ] 选择 OpenAI API / Anthropic API / 本地模型
- [ ] 建立第一个最小 agent demo
- [ ] 建立固定评测问题集

