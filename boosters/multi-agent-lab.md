# 补强 6：Multi-Agent 协作实战

- 模块名：`multi-agent-lab`
- 建议插入时间：建议插入在第 5 周后半段，最好在项目 2 完成后、项目 15 启动前进行。
- 训练目录：`D:\学习智能体\training-ground\boosters\multi-agent-lab`
- 目标：把多 Agent 从概念和选型，推进到真正的角色分工、调度、共享状态和结果仲裁实战。

## 为什么要补

- 很多岗位写多 Agent，不是在问你会不会背 Supervisor、Router、Reviewer 名词，而是在看你会不会把它们做成系统。
- 如果没有真正实现一次角色分工、调度和共享状态，多 Agent 很容易停留在概念层。
- 这是你从‘知道什么时候该上多 Agent’走向‘真的会做多 Agent 协作’的关键桥梁。

## 核心理论

- 多 Agent 的收益来自职责切分和结构化交接，成本来自状态同步、调度、仲裁和额外 token 开销。
- Supervisor 负责目标拆解和汇总，Router 负责分发，Specialist 负责局部任务，Reviewer 负责质量把关。
- 共享状态和中间结果如果设计不清，多 Agent 会迅速陷入重复上下文、循环调用和结果冲突。
- 多 Agent 不该追求‘角色越多越高级’，而应该追求职责边界清晰、协作链路可解释。

## 学习动作

- 明确 Supervisor、Router、Specialist、Reviewer 的职责边界。
- 设计一份共享状态对象，定义哪些信息对所有角色可见，哪些只给局部角色使用。
- 学习如何用结构化结果在 Agent 之间交接任务。
- 思考在什么情况下应该重试、重分派或转人工。

## 实操任务

- 实现一个最小多 Agent 闭环：Supervisor + 2 个 Specialist + Reviewer。
- 为每个 Agent 定义输入、输出和失败处理策略。
- 保存共享状态，并让每个 Agent 只读取自己必要的上下文。
- 记录一次失败重分派或 Reviewer 打回重做的流程。

## 交付物

- 一个真正跑通的最小多 Agent 协作示例，包含角色定义、共享状态和一次完整任务执行记录。

## 我检查时会追问

- 为什么这套实现是真多 Agent，而不是单 Agent 套壳？
- 你的共享状态为什么这样设计？
- 如果某个 Specialist 连续失败，你会如何重试或重新分派？

## 面试高频点

- 多 Agent 相比单 Agent 最大的收益和成本分别是什么？
- Supervisor 和 Router 在你的系统里分别做了什么？
- 你如何避免多 Agent 相互空转或重复上下文？

## 建议起手文件

- submission/supervisor.py
- submission/agents.py
- submission/shared_state.md
- submission/coordination_diagram.md
