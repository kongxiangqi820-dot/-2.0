# 项目课程：项目 6：电商客服 / 导购 Agent

- 项目名：`project-6-ecommerce-service-agent`
- 对应蓝图：`D:\学习智能体\projects\project-6-ecommerce-service-agent\PROJECT.md`
- 建议开始时间：建议作为项目 3 方向或电商业务扩展项目，在 Day 45 之后推进。
- 训练目录：`D:\学习智能体\training-ground\projects\project-6-ecommerce-service-agent`
- 目标：把电商客服 / 导购 Agent 做成商品问答、FAQ、意图分流、推荐建议和售前售后边界闭环。

## 为什么值得做

- 这个项目很贴近电商 AI 应用、智能客服、导购智能体和零售场景工具类岗位，业务辨识度强。
- 它能同时承接 RAG、FAQ、意图识别、推荐解释、Tool Calling 和 workflow，比泛知识库项目更像真实电商系统。

## 前置要求

- 完成项目 1 或项目 3 的主线训练。
- 能独立写 FAQ / 检索链路、基础推荐逻辑和工具调用函数。
- 理解售前咨询、售后问题、推荐建议和业务边界控制。

## 阶段推进

- 阶段 1：实现商品知识问答与 FAQ 双路线，区分商品信息问题、通用规则问题和业务动作请求。
- 阶段 2：实现意图分流与导购建议链路，支持商品推荐理由、候选比较和基础用户偏好输入。
- 阶段 3：加入售前 / 售后分流、订单或售后查询模拟工具、拒答与转人工策略。
- 阶段 4：整理商品问答样例、推荐样例、异常样例和 badcase 记录，用于展示与面试表达。

## 阶段交付物

- 一个商品知识问答 + FAQ 的双路线主流程。
- 一个导购推荐样例，包含候选商品比较和推荐理由。
- 一份售前 / 售后分流说明，体现业务场景边界而不是统一回答。
- 一份异常问题与转人工策略说明，体现电商客服系统的风险控制。

## 建议起手文件

- submission/intent_router.py
- submission/product_retriever.py
- submission/recommendation_flow.md
- submission/service_boundary.md

## 面试会追问

- 为什么这个项目不是普通商品知识库问答，而是电商客服 / 导购 Agent？
- 你怎么区分商品问答、FAQ、推荐建议和售后处理请求？
- 为什么推荐理由、拒答和转人工边界对电商业务很重要？
