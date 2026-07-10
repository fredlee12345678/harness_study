# 多 Agent 协作

## 核心认知

多 agent 是复杂任务组织方式，不是 agent 的默认形态。

先把单 agent 做可靠，再考虑多 agent。

## 适用场景

多 agent 适合角色边界清楚的任务：
- Planner：拆解任务
- Executor：执行计划
- Reviewer：检查问题
- Tester：验证结果
- Researcher：收集资料

## 不适用场景

不适合为了显得复杂而拆 agent。

这些场景单 agent 通常更好：
- 简单问答
- 单次工具调用
- 小型文件修改
- 明确流程任务

## 主要风险

- agent 之间互相重复工作
- 状态同步困难
- 错误难以归因
- token 成本高
- review agent 只给表面意见

## 实践建议

先实现这个最小组合：

```text
Planner -> Executor -> Reviewer
```

要求：
- Planner 只输出计划
- Executor 只执行计划
- Reviewer 只检查结果
- 最终由主流程决定是否接受

