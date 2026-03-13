# 项目课程：项目 15：多 Agent 任务调度与协作平台

- 项目名：`project-15-multi-agent-collaboration-platform`
- 对应蓝图：`D:\学习智能体\projects\project-15-multi-agent-collaboration-platform\PROJECT.md`
- 建议开始时间：建议在 Day 35 之后，配合多 Agent 专题模块启动。
- 训练目录：`D:\学习智能体\training-ground\projects\project-15-multi-agent-collaboration-platform`
- 目标：把多 Agent 蓝图推进成一个真正具备调度、分工、仲裁和回放能力的平台型项目。

## 为什么值得做

- 这是你对准多 Agent 岗位最有识别度的项目。
- 它最能体现 Supervisor、Router、Reviewer、共享状态这些关键概念是否真的被你做出来。

## 前置要求

- 完成项目 2 或 LangGraph 真代码补强。
- 能清楚解释单 Agent、workflow、多 Agent 的边界。
- 理解状态传递、结构化输出和失败处理。

## 阶段推进

- 阶段 1：定义任务对象、共享状态和最小任务协议，做 Supervisor + 2 个 Specialist 的最小闭环。
- 阶段 2：补 Router、结构化交接和角色隔离，明确每个 Agent 的输入输出边界。
- 阶段 3：补 Reviewer、失败重分派、日志追踪和任务回放记录。
- 阶段 4：扩展到至少 2 类复杂任务，并整理架构图、演示脚本和面试表达。

## 阶段交付物

- 一个真正跑通的多 Agent 主流程，能展示调度、分工和结果汇总。
- 一份共享状态设计说明，解释为什么每个 Agent 只看必要上下文。
- 一份失败重分派或 Reviewer 打回重做的执行记录。
- 一份多 Agent 架构讲稿，能说明它为什么不是单 Agent 套壳。

## 建议起手文件

- submission/supervisor.py
- submission/agents.py
- submission/shared_state.py
- submission/coordination_diagram.md

## 面试会追问

- Supervisor、Router、Reviewer 在你的实现里分别做了什么？
- 为什么这个系统是真多 Agent，而不是单 Agent 调多个函数？
- 你如何控制共享状态、避免重复上下文和空转？
