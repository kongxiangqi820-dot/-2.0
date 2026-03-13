# 项目课程：项目 9：差旅规划 Agent

- 项目名：`project-9-travel-planning-agent`
- 对应蓝图：`D:\学习智能体\projects\project-9-travel-planning-agent\PROJECT.md`
- 建议开始时间：建议作为工作流 / 多工具集成方向扩展项目，在 Day 45 之后推进。
- 训练目录：`D:\学习智能体\training-ground\projects\project-9-travel-planning-agent`
- 目标：把差旅规划 Agent 做成信息收集、工具查询、行程汇总、失败兜底和人工确认闭环。

## 为什么值得做

- 这个项目很适合对准 workflow Agent、多工具集成、企业效率工具和办公自动化类岗位。
- 它能自然展示 Planner-Executor、Tool Calling、结构化输出、fallback 和人工确认，比单工具 demo 更像业务工作流。

## 前置要求

- 完成项目 2 或 workflow 主线训练。
- 能独立封装天气、日期、路线等至少 2 个工具函数。
- 理解多步信息收集、工具失败兜底和结构化计划输出。

## 阶段推进

- 阶段 1：实现出发地、目的地、日期等输入收集与状态对象定义，明确最小规划流程。
- 阶段 2：实现天气、时间、路线等工具查询链路，并输出结构化差旅建议而不是零散结果。
- 阶段 3：加入预算 / 偏好输入、往返行程、失败兜底和人工确认节点，体现真实规划流程。
- 阶段 4：整理工作流图、工具错误样例、行程样例和展示材料，说明系统如何处理多步规划。

## 阶段交付物

- 一个可执行的差旅信息收集与规划主流程。
- 一份结构化差旅方案样例，包含路线、时间和建议说明。
- 一份工具失败兜底与人工确认说明，体现工作流可靠性。
- 一份多工具协作与状态管理说明，体现项目的 workflow 价值。

## 建议起手文件

- submission/trip_state.py
- submission/planner_workflow.py
- submission/toolbox.py
- submission/fallback_cases.md

## 面试会追问

- 为什么这个项目是工作流 Agent，而不是几个工具函数拼起来？
- 规划流程里的状态、工具查询和人工确认各自承担什么角色？
- 如果天气接口或路线接口失败，你怎么兜底？
