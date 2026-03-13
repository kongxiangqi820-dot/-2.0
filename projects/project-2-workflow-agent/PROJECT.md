# 项目 2：工作流 Agent

## 业务定位

这不是“再做一个聊天机器人”，而是做一个能拆任务、调工具、记录状态、处理失败的工作流 Agent。

推荐场景三选一：

1. 差旅助手
2. 办公自动化助手
3. 多步查询 / 执行助手

## 解决的问题

- 任务需要多步完成
- 单次问答无法稳定执行
- 需要工具联动
- 需要人工确认和失败兜底

## 核心技术

- Tool Calling
- 工具 Schema
- workflow
- Planner-Executor
- Context / State / Memory
- Human-in-the-loop
- fallback
- LangGraph
- 日志

## 推荐技术路线

- 服务层：FastAPI
- 工具层：原生工具函数或协议化工具
- 编排层：先状态机，再升级 LangGraph
- 状态层：数据库 + Redis 或轻量缓存层

## 最小版本必须有

1. 至少 2 个工具
2. 任务分解
3. 工具执行
4. 状态记录
5. 基础日志
6. 架构图

## 进阶版本建议有

1. LangGraph 图编排
2. 人工确认点
3. retry / fallback
4. request_id
5. 超时与异常恢复
6. 测试与回归样例

## 你做完后，我会重点看

- 为什么这是 workflow，而不是单轮问答
- 状态对象设计是否清楚
- 工具调用是否稳定
- 有没有失败路径
- LangGraph 是否真的帮助了工程组织

## 简历关键词

- Tool Calling
- workflow
- Planner-Executor
- LangGraph
- 状态管理
- fallback

