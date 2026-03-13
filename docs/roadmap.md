# 8 周路线图

## 总目标

8 周后，你要达到的状态不是“学过很多概念”，而是：

- 能拿出 3 个核心项目，并根据岗位方向补 2 个扩展业务项目
- 能解释 Python 后端、RAG、Tool Calling、Workflow、Memory、MCP、可观测性
- 能应对 AI Agent 初级岗、正式应用工程岗，以及一部分更强工程化岗位的常见面试问题

## 学习系统与项目代码的边界

- `学习系统`：纯离线，不负责调用任何大模型
- `项目代码`：允许也鼓励你在训练中接入真实模型 API、本地模型或兼容接口

这是就业导向训练的一部分，因为真正的项目能力本来就包括：

- 模型接入
- 模型封装
- 参数配置
- 失败处理
- 成本与延迟意识

如果某一阶段你暂时没有模型 API，可先做两种降级：

1. `mock mode`
2. 规则或假数据驱动

优先把工程结构、接口、工作流、日志、状态和检索链路跑通。

## 不是纯理论

这套路线不是“先看完理论再说”。

它的设计原则是：

- 每天都有理论，但每天也都有代码或文档产出
- 每周都要形成一个可运行的小成果
- 主线 56 天之外，还有 8 个可执行补强模块
- 你所有实操都在本地完成，我在当前对话里负责检查、追问和纠偏

## 每周主题

### 第 1 周：工程地基

- 目标：补齐 Python、HTTP、Linux、Git、日志、配置这些基础
- 周成果：一个最小命令行学习助手

### 第 2 周：服务化能力

- 目标：掌握 FastAPI、Pydantic、接口设计、数据库、Docker
- 周成果：一个最小聊天 API 服务

### 第 3 周：LLM 应用层

- 目标：掌握 Prompt、结构化输出、Tool Calling、Agent 基本范式
- 周成果：一个工具型问答助手
- 执行方式：优先推荐项目代码接真实模型；没有条件时可先做 mock 版本

### 第 4 周：RAG 全链路

- 目标：掌握文档摄取、切分、检索、引用、评测、调优
- 周成果：项目 1 企业知识库 Agent
- 执行方式：检索链路必须亲手实现；回答阶段可用真实模型或临时 mock

### 第 5 周：工作流与状态

- 目标：掌握 Context、State、Memory、工作流、Planner-Executor、人工确认
- 周成果：项目 2 工程版工作流 Agent
- 执行方式：工作流、状态、工具执行必须亲手实现；规划或汇总节点可接模型

### 第 6 周：协议与工程化

- 目标：掌握 MCP、缓存、超时重试、fallback、日志、Tracing、安全
- 周成果：给项目 1/2 做可靠性增强

### 第 7 周：项目冲刺

- 目标：完成三项目包装和系统设计总结
- 周成果：3 个核心项目 + 至少 1 个扩展业务项目雏形 + 作品集素材
- 执行方式：项目 3 优先做真实业务闭环，允许按资源情况选择真实模型或 mock 回退

### 第 8 周：面试与投递

- 目标：完成简历、项目讲稿、面试题训练、模拟面试
- 周成果：完整求职包

## 三个核心项目

### 项目 1：企业知识库 Agent

- 关键词：RAG、引用回答、检索评测、FastAPI、日志
- 作用：证明你会知识库和服务化
- 蓝图：[PROJECT.md](/d:/学习智能体/projects/project-1-enterprise-rag/PROJECT.md)

### 项目 2：工具调用工作流 Agent

- 关键词：Tool Calling、Workflow、Planner-Executor、状态、fallback
- 作用：证明你会 Agent 编排和工程控制
- 蓝图：[PROJECT.md](/d:/学习智能体/projects/project-2-workflow-agent/PROJECT.md)

### 项目 3：业务场景 Agent

- 关键词：业务落地、上下文、状态、日志、产品化
- 作用：证明你能把 Agent 放进真实场景
- 蓝图：[PROJECT.md](/d:/学习智能体/projects/project-3-business-agent/PROJECT.md)

## 扩展业务项目池

为了让课程不只是 3 个固定项目，现在还补了多个扩展业务项目蓝图。你不需要全做，但建议按目标岗位再选 2 个。

- 项目 4：飞书 / 企业微信 IM 助手
- 项目 5：营销内容 Agent
- 项目 6：电商客服 / 导购 Agent
- 项目 7：HR 简历筛选 / 推荐 Agent
- 项目 8：研究助理 / 浏览器执行 Agent
- 项目 9：差旅规划 Agent
- 项目 10：AI 行政助理
- 项目 11：物流问答与查询 Agent
- 项目 12：课程咨询与推荐 Agent
- 项目 13：跨境电商选品与投放运营 Agent
- 项目 14：短视频运营 Agent
- 项目 15：多 Agent 任务调度与协作平台

项目总览见：[projects/README.md](/d:/学习智能体/projects/README.md)

## 强岗位补强模块

额外提供 8 个模块，用来补之前 JD 里更强的要求：

- `testing-ci`
- `postgres-redis`
- `langgraph-real`
- `websocket-jobs`
- `business-integration`
- `multi-agent-lab`
- `model-serving`
- `task-queue`

详见 [gap-enhancement.md](/d:/学习智能体/docs/gap-enhancement.md)

如果你希望看更细的执行版本和业务映射，请继续看：

- [final-study-order-detailed.md](/d:/学习智能体/docs/final-study-order-detailed.md)
- [business-practice-map.md](/d:/学习智能体/docs/business-practice-map.md)

## 训练区规则

所有实操都在：

`training-ground/week-xx/day-xx/`

每一天目录下至少会有：

- `TASK.md`: 当天训练要求
- `reflection.md`: 复盘模板
- `submission/`: 你当天实际提交的代码、笔记、截图、文档

## 通过标准

一天学习通过，至少满足下面 4 条中的 3 条：

1. 代码或文档产出完整
2. 能解释当天核心理论
3. 能回答当天复盘问题
4. 产出能被下一天继续复用
