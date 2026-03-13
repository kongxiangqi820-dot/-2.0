# 项目课程：项目 8：研究助理 / 浏览器执行 Agent

- 项目名：`project-8-research-browser-agent`
- 对应蓝图：`D:\学习智能体\projects\project-8-research-browser-agent\PROJECT.md`
- 建议开始时间：建议作为扩展项目或多步调研方向项目，在 Day 45 之后推进。
- 训练目录：`D:\学习智能体\training-ground\projects\project-8-research-browser-agent`
- 目标：把研究助理 / 浏览器执行 Agent 做成搜索、网页读取、信息抽取、结构化汇总和失败恢复闭环。

## 为什么值得做

- 这个项目很贴近 Research Agent、浏览器工具型 Agent 和多步信息收集系统类岗位，识别度很高。
- 它能承接 Tool Calling、Planner-Executor、浏览器工具、结构化输出和失败处理，比普通搜索 demo 更像正式项目。

## 前置要求

- 完成项目 2 或工具 / workflow 主线训练。
- 能独立封装搜索、网页读取或数据提取工具函数。
- 理解引用来源、结构化结果和失败恢复为什么是研究类 Agent 的核心。

## 阶段推进

- 阶段 1：定义研究任务输入、查询计划和结构化输出格式，明确最小闭环只做搜索 + 读取 + 汇总。
- 阶段 2：实现搜索、网页读取、信息提取和来源去重，保证结果可追溯而不是口头总结。
- 阶段 3：加入 Planner-Executor 或等价工作流，支持多步收集、结构化汇总和失败回退。
- 阶段 4：整理引用样例、失败样例、导出样例和面试材料，解释为什么它不是普通搜索脚本。

## 阶段交付物

- 一个能执行搜索、网页读取和信息提取的主流程。
- 一份带来源引用和结构化字段的研究结果样例。
- 一份失败恢复或人工确认说明，体现复杂网页和信息冲突如何处理。
- 一份任务规划与结果输出说明，体现 Research Agent 的业务边界。

## 建议起手文件

- submission/research_plan.py
- submission/page_reader.py
- submission/source_table.md
- submission/failure_cases.md

## 面试会追问

- 为什么这个项目是 Research Agent，而不是搜索工具 demo？
- 来源去重、引用追溯和结构化输出为什么是核心能力？
- 什么时候需要 Planner-Executor，什么时候只要固定 workflow 就够了？
