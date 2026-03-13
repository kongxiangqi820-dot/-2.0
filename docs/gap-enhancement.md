# 强岗位缺口补强

这份文档对应之前对课程缺口的判断。

主线 56 天课程已经足够覆盖：

- Python 后端基础
- FastAPI / Pydantic / API 设计
- Tool Calling / Agent 基本范式
- RAG 全链路
- Workflow / State / Memory
- MCP / Redis / fallback / Tracing
- 三项目作品集和面试准备

但如果你想更贴近之前那批更强的 JD，还需要补下面 8 条：

## 1. 测试与 CI

- 模块名：`testing-ci`
- 为什么要补：很多生产化 JD 会默认你至少会写最小测试和自动回归
- 建议插入：项目 1 初版完成后

## 2. PostgreSQL / Redis 深用

- 模块名：`postgres-redis`
- 为什么要补：很多 JD 不是问你“知道 Redis 吗”，而是“你会怎么在项目里用”
- 建议插入：第 2 周后或第 5 周前

## 3. LangGraph 真代码

- 模块名：`langgraph-real`
- 为什么要补：很多工作流岗位希望你不只是会画图，而是真的会写图编排代码
- 建议插入：项目 2 初版完成后

## 4. WebSocket / 长任务

- 模块名：`websocket-jobs`
- 为什么要补：很多实时交互、长任务、流式反馈场景都会问到
- 建议插入：第 2 周后或第 6 周后

## 5. 真实业务集成

- 模块名：`business-integration`
- 为什么要补：这类能力最能体现你会不会把 Agent 接进企业业务
- 建议插入：项目 3 过程中

## 6. Multi-Agent 协作实战

- 模块名：`multi-agent-lab`
- 为什么要补：很多写了 multi-agent 的岗位，不是要你会说概念，而是要你真的做过调度、分工、共享状态和结果仲裁
- 建议插入：第 5 周后半段或项目 15 启动前

## 7. 开源模型部署与推理优化

- 模块名：`model-serving`
- 为什么要补：一部分更强的 JD 已经开始要求开源模型部署、推理优化和模型服务化理解
- 建议插入：第 3 周后半段或第 6 周后

## 8. 后台任务、队列与恢复策略

- 模块名：`task-queue`
- 为什么要补：很多长任务、异步执行、分布式或实时系统岗位会在这里区分 demo 和工程化
- 建议插入：第 6 周后半段，最好在 `websocket-jobs` 之后

## 推荐补强顺序

如果你的目标是普通初级 / 实习岗位：

1. 先完成 56 天主线
2. 再补 `langgraph-real`
3. 再补 `testing-ci`

如果你的目标是正式 Python Agent 工程岗：

1. `langgraph-real`
2. `postgres-redis`
3. `testing-ci`
4. `model-serving`
5. `multi-agent-lab`
6. `task-queue`
7. `business-integration`
8. `websocket-jobs`

如果你的目标是更工程化的强岗位：

主线 56 天 + 8 个补强模块，缺一块都可能在面试里吃亏。

## 你和我的配合方式

你不用自己判断何时插入最合理。

你只需要在当前对话里说：

- “我做到第 28 天了，下一步该补哪个模块？”
- “我主攻正式岗，先带我做哪个补强？”
- “我准备做飞书集成，帮我用 business-integration 模块带练”

我会直接按你当前进度给你安排。
