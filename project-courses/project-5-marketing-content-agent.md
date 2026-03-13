# 项目课程：项目 5：营销内容 Agent

- 项目名：`project-5-marketing-content-agent`
- 对应蓝图：`D:\学习智能体\projects\project-5-marketing-content-agent\PROJECT.md`
- 建议开始时间：建议作为项目 3 方向或营销内容扩展项目，在 Day 45 之后推进。
- 训练目录：`D:\学习智能体\training-ground\projects\project-5-marketing-content-agent`
- 目标：把营销内容 Agent 做成素材检索、平台适配、多版本生成、人工审核和复盘闭环。

## 为什么值得做

- 这个项目非常贴近营销内容、增长智能体和内容生产类 JD，能直接体现业务价值而不是停留在生成演示。
- 它适合承接 Prompt、结构化输出、RAG / 素材库、workflow 和 badcase 复盘这几条主线能力。

## 前置要求

- 完成项目 1 或项目 2 的主线训练。
- 能独立写 Prompt 模板、结构化输出和基础状态 / 版本记录。
- 理解平台风格差异、人工审核边界和业务指标意识。

## 阶段推进

- 阶段 1：定义内容 brief 输入结构，明确标题、正文、标签、评论建议等输出 schema。
- 阶段 2：实现素材检索与平台模板层，支持至少 2 个平台的内容风格适配和多版本输出。
- 阶段 3：加入审核规则、人工确认、badcase 分类和内容版本对比，避免只会一键生成。
- 阶段 4：补效果复盘说明，整理内容样例、平台差异、改稿记录和业务指标讲法。

## 阶段交付物

- 一套结构化内容生成链路，支持产品 / 活动 brief 输入和多字段输出。
- 一个素材检索或知识辅助模块，能解释为什么不是纯 Prompt 硬写。
- 一份多版本或 A/B 候选样例，体现平台适配和人工审核边界。
- 一份 badcase 与业务指标说明，体现内容系统如何迭代而不是只出稿。

## 建议起手文件

- submission/content_brief.py
- submission/material_retriever.py
- submission/platform_templates.py
- submission/review_rules.md

## 面试会追问

- 为什么这个项目不应该只做成一个文案生成器？
- 你怎么处理不同平台的内容风格差异和输出结构差异？
- 如果内容表现不好，你会怎么做 badcase 归因和下一轮优化？
