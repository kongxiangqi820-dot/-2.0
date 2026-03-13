# 补强 3：LangGraph 真代码工作流实战 训练任务

- 模块名：`langgraph-real`
- 目标：把工作流和状态机从概念层推进到真正的代码工程实现层。
- 建议插入时间：建议插入在第 5 周中段或项目 2 初版之后。

## 你要完成什么

- 用 LangGraph 或同类图编排方式重写项目 2 的核心流程。
- 至少包含 router、planner 或 executor、tool 节点和一个 fallback 节点。
- 把每个节点输入输出写清楚，并记录到日志。
- 补一份状态字段说明和工作流图。

## 提交要求

- 交付物：一个真正基于图编排的工作流项目版本，以及对应的状态和节点设计文档。
- 代码、文档、测试、架构图和截图都放进 `submission/`。
- 完成后直接在当前对话里告诉我：`我完成了补强模块 xxx，请检查。`

## 起手文件建议

- submission/graph_workflow.py
- submission/state_schema.md
- submission/workflow_diagram.md
- submission/node_contracts.md

## 自检清单

- 我知道这个模块为什么会影响真实求职竞争力。
- 我完成的不是纯笔记，而是至少有一段真实可运行代码或配置。
- 我能说清它和我现有项目的关系。

## 我检查时会追问

- 为什么状态对象设计得差会让工作流越来越难维护？
- LangGraph 比简单链式调用真正多了什么价值？
- 你如何防止工作流循环或失控？
