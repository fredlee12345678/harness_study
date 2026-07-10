# AI Agent 术语卡片

## Agent

由 LLM、工具、状态、控制循环组成的任务执行系统。

## Agent Loop

Agent 持续判断、调用工具、观察结果、更新状态直到完成任务的循环。

## Tool Calling

模型根据工具 schema 生成参数，由外部程序执行工具，再把结果回传模型。

## ReAct

Reason + Act + Observe。模型边推理边行动，根据观察结果继续下一步。

## RAG

Retrieval-Augmented Generation。先检索外部资料，再让模型基于资料回答。

## Embedding

把文本转成向量，用于语义检索。

## Vector Database

存储和检索向量的数据库，用于根据语义相似度找到相关文本。

## Memory

Agent 用来保留上下文、历史信息和长期知识的工程机制。

## Trace

Agent 每一步决策、工具调用和结果的记录。

## Structured Output

让模型按固定 JSON/schema 输出，便于程序解析和校验。

## Evaluations

用固定任务集评估 agent 是否稳定、正确、安全。

