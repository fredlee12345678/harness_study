# Agent Loop

Agent Loop 是 AI Agent 的核心结构。

## 基本循环

```text
User Task
-> LLM decides next action
-> Tool executes action
-> Observation returns
-> State updates
-> LLM decides again
-> Final answer or stop
```

## 最小实现

一个最小 agent loop 至少需要：

- 输入任务
- 工具列表
- 当前状态
- 最大步数
- 每一步的工具调用记录
- 停止条件
- 最终输出

## 伪代码

```text
state = init(task)

for step in range(max_steps):
    decision = llm(task, state, tools)

    if decision.type == "final":
        return decision.answer

    if decision.type == "tool_call":
        result = run_tool(decision.tool, decision.args)
        state.add(decision, result)

return "failed: max steps exceeded"
```

## 关键设计点

| 设计点 | 问题 |
| --- | --- |
| 最大步数 | 防止 agent 无限循环 |
| 工具权限 | 防止执行危险动作 |
| 状态格式 | 保证每一步可追踪 |
| 错误处理 | 工具失败后重试还是退出 |
| 停止条件 | 防止过早结束或无法结束 |

## 常见失败

- 工具参数生成错误
- 工具返回内容太长
- 模型忽略工具结果
- agent 重复执行同一步
- 没有明确完成标准
- 没有失败退出机制

## 实践建议

先手写一个只支持 2 到 3 个工具的命令行 agent。  
不要一开始使用复杂框架。手写后再学 LangGraph、LlamaIndex，会更容易理解。

