# 补强 6：Multi-Agent 协作实战 训练任务

- 模块名：`multi-agent-lab`
- 目标：把多 Agent 从概念和选型，推进到真正的角色分工、调度、共享状态和结果仲裁实战。
- 建议插入时间：建议插入在第 5 周后半段，最好在项目 2 完成后、项目 15 启动前进行。

## 你要完成什么

- 实现一个最小多 Agent 闭环：Supervisor + 2 个 Specialist + Reviewer。
- 为每个 Agent 定义输入、输出和失败处理策略。
- 保存共享状态，并让每个 Agent 只读取自己必要的上下文。
- 记录一次失败重分派或 Reviewer 打回重做的流程。

## 提交要求

- 交付物：一个真正跑通的最小多 Agent 协作示例，包含角色定义、共享状态和一次完整任务执行记录。
- 代码、文档、测试、架构图和截图都放进 `submission/`。
- 完成后直接在当前对话里告诉我：`我完成了补强模块 xxx，请检查。`

## 起手文件建议

- submission/supervisor.py
- submission/agents.py
- submission/shared_state.md
- submission/coordination_diagram.md

## 自检清单

- 我知道这个模块为什么会影响真实求职竞争力。
- 我完成的不是纯笔记，而是至少有一段真实可运行代码或配置。
- 我能说清它和我现有项目的关系。

## 我检查时会追问

- 为什么这套实现是真多 Agent，而不是单 Agent 套壳？
- 你的共享状态为什么这样设计？
- 如果某个 Specialist 连续失败，你会如何重试或重新分派？
