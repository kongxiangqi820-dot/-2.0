# 项目课程：项目 15：多 Agent 任务调度与协作平台 训练任务

- 项目名：`project-15-multi-agent-collaboration-platform`
- 目标：把多 Agent 蓝图推进成一个真正具备调度、分工、仲裁和回放能力的平台型项目。
- 建议开始时间：建议在 Day 35 之后，配合多 Agent 专题模块启动。

## 你要完成什么

- 先完成阶段 1 的需求、边界和最小版本定义。
- 再把项目拆成可执行的 4 个阶段，不要一上来就猛写代码。
- 在 `submission/` 里提交你的项目路线图和第一阶段产出。

## 阶段推进参考

- 阶段 1：定义任务对象、共享状态和最小任务协议，做 Supervisor + 2 个 Specialist 的最小闭环。
- 阶段 2：补 Router、结构化交接和角色隔离，明确每个 Agent 的输入输出边界。
- 阶段 3：补 Reviewer、失败重分派、日志追踪和任务回放记录。
- 阶段 4：扩展到至少 2 类复杂任务，并整理架构图、演示脚本和面试表达。

## 建议起手文件

- submission/supervisor.py
- submission/agents.py
- submission/shared_state.py
- submission/coordination_diagram.md

## 提交要求

- 把项目路线图、需求说明、架构图、代码和截图放进 `submission/`。
- 完成后直接在当前对话里告诉我：`我完成了项目课程 xxx 的第一阶段，请检查。`

## 第一阶段最低标准

- 我已经说明了项目服务谁、解决什么问题。
- 我已经定义了共享状态或任务对象，而不是让 Agent 互相传大段自然语言。
- 我已经知道第一版里 Supervisor 和两个 Specialist 分别负责什么。
