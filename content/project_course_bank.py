PROJECT_COURSE_OVERRIDES = {
    "project-1-enterprise-rag": {
        "insert_after": "建议在 Day 22 - Day 28 期间同步推进。",
        "goal": "把企业知识库蓝图推进成一个可展示、可评测、可讲述的 RAG 项目。",
        "why": [
            "这是你证明自己会 RAG 全链路和服务化能力的核心项目。",
            "它最适合承接第 4 周的知识摄取、检索、引用回答和评测训练。",
        ],
        "prerequisites": [
            "完成 Day 1 - Day 21 主线。",
            "至少会用 FastAPI 暴露一个接口。",
            "理解文档切分、检索、引用回答的基本概念。",
        ],
        "stages": [
            "阶段 1：确定知识范围、准备文档和数据结构。",
            "阶段 2：做文档摄取、切分、检索和回答链路。",
            "阶段 3：补评测、badcase 和引用展示。",
            "阶段 4：补 README、架构图、演示素材和面试讲稿。",
        ],
        "starter_files": [
            "submission/app.py",
            "submission/ingest.py",
            "submission/retriever.py",
            "submission/eval_cases.md",
        ],
    },
    "project-2-workflow-agent": {
        "insert_after": "建议在 Day 29 - Day 35 期间同步推进。",
        "goal": "把工作流蓝图推进成一个可调度、可解释、能讲失败路径的 Agent 项目。",
        "why": [
            "这是你证明自己会 workflow、状态管理和工具编排的核心项目。",
            "它最适合承接第 5 周状态、记忆、工作流的训练内容。",
        ],
        "prerequisites": [
            "完成第 1 - 4 周主线。",
            "能解释 Context、State、Memory 的区别。",
            "至少实现过 2 个可复用工具函数。",
        ],
        "stages": [
            "阶段 1：确定业务任务和状态对象。",
            "阶段 2：实现 planner-executor 或 router-specialist 主流程。",
            "阶段 3：补人工确认、fallback 和日志。",
            "阶段 4：整理工作流图、状态说明和展示脚本。",
        ],
        "starter_files": [
            "submission/workflow.py",
            "submission/state_schema.py",
            "submission/toolbox.py",
            "submission/failure_paths.md",
        ],
    },
    "project-3-business-agent": {
        "insert_after": "建议在 Day 45 之后作为项目 3 主体推进。",
        "goal": "把业务场景蓝图推进成一个真正带业务价值的闭环项目。",
        "why": [
            "这是你证明自己能把 Agent 放进真实场景的主战场。",
            "它最适合承接第 7 周的选题、业务拆解、集成和包装。",
        ],
        "prerequisites": [
            "完成项目 1 或项目 2 其中至少一个。",
            "能独立写基础 API、日志和状态记录。",
            "能把一个业务问题拆成最小可交付版本。",
        ],
        "stages": [
            "阶段 1：确定业务方向、用户、指标和范围。",
            "阶段 2：实现最小业务闭环。",
            "阶段 3：补日志、badcase、集成和状态记录。",
            "阶段 4：补作品集材料和项目讲稿。",
        ],
        "starter_files": [
            "submission/requirements.md",
            "submission/architecture.md",
            "submission/flow_diagram.md",
            "submission/demo_cases.md",
        ],
    },
    "project-4-feishu-im-assistant": {
        "insert_after": "建议作为项目 3 方向或企业集成扩展项目，在 Day 45 之后推进。",
        "goal": "把飞书 / 企业微信 IM 助手做成消息接入、知识问答、工具调用、权限控制和人工确认闭环。",
        "why": [
            "这个项目最贴近你之前那批 JD 里反复出现的企业系统集成、IM 接入、内部效率工具和业务工作流能力。",
            "它能同时体现消息协议理解、Webhook 处理、RAG、Tool Calling、状态管理和权限边界，不是普通聊天页换皮。",
        ],
        "prerequisites": [
            "完成项目 1 或项目 2 的主线训练。",
            "能独立写 FastAPI 接口、基础状态存储和工具函数。",
            "理解 Webhook、消息体解析、用户会话和人工确认边界。",
        ],
        "stages": [
            "阶段 1：实现消息接入层，支持群聊 / 私聊消息解析、用户标识提取和基础回调验证。",
            "阶段 2：实现知识问答与工具调用双路线，区分普通问答、知识检索和业务动作请求。",
            "阶段 3：加入权限规则、人工确认点、错误兜底和 request_id / tracing 级别日志。",
            "阶段 4：整理群聊场景、私聊场景、工具执行场景和失败场景的展示材料与面试讲稿。",
        ],
        "deliverables": [
            "一个可接入 IM 消息结构的入口层，能展示消息解析、用户识别和会话路由。",
            "一个知识问答 + 工具调用的主闭环，能区分查询型请求和执行型请求。",
            "一份权限与人工确认说明，体现高风险动作为什么不能直接执行。",
            "一份日志与 badcase 样例，能解释你如何排查消息接入或工具执行问题。",
        ],
        "interview_points": [
            "为什么这个项目不是普通聊天机器人，而是企业 IM 助手？",
            "群聊、私聊、知识问答、工具执行在你的系统里是怎么分流的？",
            "为什么企业场景必须加入权限边界和人工确认点？",
        ],
        "starter_files": [
            "submission/webhook_handler.py",
            "submission/message_router.py",
            "submission/tool_adapter.py",
            "submission/permission_rules.md",
        ],
    },
    "project-5-marketing-content-agent": {
        "insert_after": "建议作为项目 3 方向或营销内容扩展项目，在 Day 45 之后推进。",
        "goal": "把营销内容 Agent 做成素材检索、平台适配、多版本生成、人工审核和复盘闭环。",
        "why": [
            "这个项目非常贴近营销内容、增长智能体和内容生产类 JD，能直接体现业务价值而不是停留在生成演示。",
            "它适合承接 Prompt、结构化输出、RAG / 素材库、workflow 和 badcase 复盘这几条主线能力。",
        ],
        "prerequisites": [
            "完成项目 1 或项目 2 的主线训练。",
            "能独立写 Prompt 模板、结构化输出和基础状态 / 版本记录。",
            "理解平台风格差异、人工审核边界和业务指标意识。",
        ],
        "stages": [
            "阶段 1：定义内容 brief 输入结构，明确标题、正文、标签、评论建议等输出 schema。",
            "阶段 2：实现素材检索与平台模板层，支持至少 2 个平台的内容风格适配和多版本输出。",
            "阶段 3：加入审核规则、人工确认、badcase 分类和内容版本对比，避免只会一键生成。",
            "阶段 4：补效果复盘说明，整理内容样例、平台差异、改稿记录和业务指标讲法。",
        ],
        "deliverables": [
            "一套结构化内容生成链路，支持产品 / 活动 brief 输入和多字段输出。",
            "一个素材检索或知识辅助模块，能解释为什么不是纯 Prompt 硬写。",
            "一份多版本或 A/B 候选样例，体现平台适配和人工审核边界。",
            "一份 badcase 与业务指标说明，体现内容系统如何迭代而不是只出稿。",
        ],
        "interview_points": [
            "为什么这个项目不应该只做成一个文案生成器？",
            "你怎么处理不同平台的内容风格差异和输出结构差异？",
            "如果内容表现不好，你会怎么做 badcase 归因和下一轮优化？",
        ],
        "starter_files": [
            "submission/content_brief.py",
            "submission/material_retriever.py",
            "submission/platform_templates.py",
            "submission/review_rules.md",
        ],
    },
    "project-6-ecommerce-service-agent": {
        "insert_after": "建议作为项目 3 方向或电商业务扩展项目，在 Day 45 之后推进。",
        "goal": "把电商客服 / 导购 Agent 做成商品问答、FAQ、意图分流、推荐建议和售前售后边界闭环。",
        "why": [
            "这个项目很贴近电商 AI 应用、智能客服、导购智能体和零售场景工具类岗位，业务辨识度强。",
            "它能同时承接 RAG、FAQ、意图识别、推荐解释、Tool Calling 和 workflow，比泛知识库项目更像真实电商系统。",
        ],
        "prerequisites": [
            "完成项目 1 或项目 3 的主线训练。",
            "能独立写 FAQ / 检索链路、基础推荐逻辑和工具调用函数。",
            "理解售前咨询、售后问题、推荐建议和业务边界控制。",
        ],
        "stages": [
            "阶段 1：实现商品知识问答与 FAQ 双路线，区分商品信息问题、通用规则问题和业务动作请求。",
            "阶段 2：实现意图分流与导购建议链路，支持商品推荐理由、候选比较和基础用户偏好输入。",
            "阶段 3：加入售前 / 售后分流、订单或售后查询模拟工具、拒答与转人工策略。",
            "阶段 4：整理商品问答样例、推荐样例、异常样例和 badcase 记录，用于展示与面试表达。",
        ],
        "deliverables": [
            "一个商品知识问答 + FAQ 的双路线主流程。",
            "一个导购推荐样例，包含候选商品比较和推荐理由。",
            "一份售前 / 售后分流说明，体现业务场景边界而不是统一回答。",
            "一份异常问题与转人工策略说明，体现电商客服系统的风险控制。",
        ],
        "interview_points": [
            "为什么这个项目不是普通商品知识库问答，而是电商客服 / 导购 Agent？",
            "你怎么区分商品问答、FAQ、推荐建议和售后处理请求？",
            "为什么推荐理由、拒答和转人工边界对电商业务很重要？",
        ],
        "starter_files": [
            "submission/intent_router.py",
            "submission/product_retriever.py",
            "submission/recommendation_flow.md",
            "submission/service_boundary.md",
        ],
    },
    "project-7-hr-resume-agent": {
        "insert_after": "建议作为招聘 / 文档解析方向扩展项目，在 Day 45 之后推进。",
        "goal": "把 HR 简历筛选 / 推荐 Agent 做成简历解析、岗位匹配、结构化评分和候选排序闭环。",
        "why": [
            "这个项目很贴近 HR Tech、文档解析、结构化抽取和推荐类岗位，能直接体现文档处理和业务决策能力。",
            "它不是单纯做信息抽取，而是把简历解析、岗位匹配、评分解释和结果导出串成闭环，适合求职展示。",
        ],
        "prerequisites": [
            "完成项目 1 或文档 / 结构化输出相关主线训练。",
            "能独立写文档解析、结构化 schema 和评分解释逻辑。",
            "理解候选筛选的业务边界，知道系统给的是辅助判断而不是最终录用决定。",
        ],
        "stages": [
            "阶段 1：实现简历文本提取和岗位要求输入，统一候选人和岗位的结构化字段。",
            "阶段 2：实现岗位匹配与评分链路，输出维度分数、匹配说明和风险提示，而不是只给总分。",
            "阶段 3：加入多候选排序、结果导出和 badcase 分类，处理格式差异、字段缺失和模糊经历描述。",
            "阶段 4：整理结构化对比样例、评分解释样例和导出样例，用于项目展示与面试表达。",
        ],
        "deliverables": [
            "一个简历解析与岗位要求结构化模块。",
            "一个可解释的匹配结果样例，包含评分维度和匹配理由。",
            "一份多候选排序或导出样例，体现业务可使用性。",
            "一份文档解析 badcase 说明，体现工程边界和后续优化方向。",
        ],
        "interview_points": [
            "为什么这个项目不是简历文本提取 demo，而是 HR 筛选 Agent？",
            "你怎么设计匹配维度和评分解释，避免结果不可用？",
            "多格式简历、字段缺失和模糊经历在系统里怎么处理？",
        ],
        "starter_files": [
            "submission/resume_parser.py",
            "submission/job_schema.py",
            "submission/match_scorer.py",
            "submission/ranking_export.md",
        ],
    },
    "project-8-research-browser-agent": {
        "insert_after": "建议作为扩展项目或多步调研方向项目，在 Day 45 之后推进。",
        "goal": "把研究助理 / 浏览器执行 Agent 做成搜索、网页读取、信息抽取、结构化汇总和失败恢复闭环。",
        "why": [
            "这个项目很贴近 Research Agent、浏览器工具型 Agent 和多步信息收集系统类岗位，识别度很高。",
            "它能承接 Tool Calling、Planner-Executor、浏览器工具、结构化输出和失败处理，比普通搜索 demo 更像正式项目。",
        ],
        "prerequisites": [
            "完成项目 2 或工具 / workflow 主线训练。",
            "能独立封装搜索、网页读取或数据提取工具函数。",
            "理解引用来源、结构化结果和失败恢复为什么是研究类 Agent 的核心。",
        ],
        "stages": [
            "阶段 1：定义研究任务输入、查询计划和结构化输出格式，明确最小闭环只做搜索 + 读取 + 汇总。",
            "阶段 2：实现搜索、网页读取、信息提取和来源去重，保证结果可追溯而不是口头总结。",
            "阶段 3：加入 Planner-Executor 或等价工作流，支持多步收集、结构化汇总和失败回退。",
            "阶段 4：整理引用样例、失败样例、导出样例和面试材料，解释为什么它不是普通搜索脚本。",
        ],
        "deliverables": [
            "一个能执行搜索、网页读取和信息提取的主流程。",
            "一份带来源引用和结构化字段的研究结果样例。",
            "一份失败恢复或人工确认说明，体现复杂网页和信息冲突如何处理。",
            "一份任务规划与结果输出说明，体现 Research Agent 的业务边界。",
        ],
        "interview_points": [
            "为什么这个项目是 Research Agent，而不是搜索工具 demo？",
            "来源去重、引用追溯和结构化输出为什么是核心能力？",
            "什么时候需要 Planner-Executor，什么时候只要固定 workflow 就够了？",
        ],
        "starter_files": [
            "submission/research_plan.py",
            "submission/page_reader.py",
            "submission/source_table.md",
            "submission/failure_cases.md",
        ],
    },
    "project-9-travel-planning-agent": {
        "insert_after": "建议作为工作流 / 多工具集成方向扩展项目，在 Day 45 之后推进。",
        "goal": "把差旅规划 Agent 做成信息收集、工具查询、行程汇总、失败兜底和人工确认闭环。",
        "why": [
            "这个项目很适合对准 workflow Agent、多工具集成、企业效率工具和办公自动化类岗位。",
            "它能自然展示 Planner-Executor、Tool Calling、结构化输出、fallback 和人工确认，比单工具 demo 更像业务工作流。",
        ],
        "prerequisites": [
            "完成项目 2 或 workflow 主线训练。",
            "能独立封装天气、日期、路线等至少 2 个工具函数。",
            "理解多步信息收集、工具失败兜底和结构化计划输出。",
        ],
        "stages": [
            "阶段 1：实现出发地、目的地、日期等输入收集与状态对象定义，明确最小规划流程。",
            "阶段 2：实现天气、时间、路线等工具查询链路，并输出结构化差旅建议而不是零散结果。",
            "阶段 3：加入预算 / 偏好输入、往返行程、失败兜底和人工确认节点，体现真实规划流程。",
            "阶段 4：整理工作流图、工具错误样例、行程样例和展示材料，说明系统如何处理多步规划。",
        ],
        "deliverables": [
            "一个可执行的差旅信息收集与规划主流程。",
            "一份结构化差旅方案样例，包含路线、时间和建议说明。",
            "一份工具失败兜底与人工确认说明，体现工作流可靠性。",
            "一份多工具协作与状态管理说明，体现项目的 workflow 价值。",
        ],
        "interview_points": [
            "为什么这个项目是工作流 Agent，而不是几个工具函数拼起来？",
            "规划流程里的状态、工具查询和人工确认各自承担什么角色？",
            "如果天气接口或路线接口失败，你怎么兜底？",
        ],
        "starter_files": [
            "submission/trip_state.py",
            "submission/planner_workflow.py",
            "submission/toolbox.py",
            "submission/fallback_cases.md",
        ],
    },
    "project-10-ai-admin-assistant": {
        "insert_after": "建议作为企业效率 / 行政支持方向扩展项目，在 Day 45 之后推进。",
        "goal": "把 AI 行政助理做成制度问答、流程指引、通知 / 邮件生成和常见行政任务辅助闭环。",
        "why": [
            "这个项目很贴近企业内部助手、行政提效、制度问答和办公支持类岗位，和你前面那批 JD 的企业落地方向非常一致。",
            "它能同时体现 RAG、意图识别、模板生成、工作流和企业使用习惯，不是泛化知识库问答。",
        ],
        "prerequisites": [
            "完成项目 1 或项目 3 的主线训练。",
            "能独立写知识检索、模板生成和简单工具动作。",
            "理解行政问题、制度问答、通知生成和流程指引的业务边界。",
        ],
        "stages": [
            "阶段 1：实现员工手册 / 制度知识库和问题分类，区分制度问答、流程指引和通知生成请求。",
            "阶段 2：实现通知 / 邮件 / 行政说明模板生成链路，支持结构化输入和固定输出格式。",
            "阶段 3：加入简单流程引导、表单辅助或审批信息查询模拟，并记录 badcase 和使用边界。",
            "阶段 4：整理制度问答样例、通知样例、流程样例和展示材料，突出效率提升与企业可用性。",
        ],
        "deliverables": [
            "一个制度问答与流程指引双路线主流程。",
            "一个通知 / 邮件生成样例，体现模板化输出和企业书写习惯。",
            "一份流程引导或表单辅助样例，体现从问答到动作的延伸。",
            "一份行政场景 badcase 与边界说明，体现系统不会无限泛化承诺。",
        ],
        "interview_points": [
            "为什么这个项目不是普通企业知识库，而是 AI 行政助理？",
            "制度问答、流程指引和通知生成为什么要分层设计？",
            "行政场景下你怎么控制输出风格、边界和错误风险？",
        ],
        "starter_files": [
            "submission/intent_classifier.py",
            "submission/policy_retriever.py",
            "submission/notice_templates.py",
            "submission/process_guides.md",
        ],
    },
    "project-11-logistics-qa-agent": {
        "insert_after": "建议作为企业问答 / 客服方向扩展项目，在 Day 45 之后推进。",
        "goal": "把物流问答与查询 Agent 做成知识问答、状态查询、异常解释和客服边界闭环。",
        "why": [
            "这个项目很贴近物流、供应链、客服和企业知识系统类岗位，能同时体现 RAG 和工具查询双路线能力。",
            "它天然适合讲意图识别、FAQ、状态查询、异常处理和人工接管，不是只做一个物流 FAQ 页。",
        ],
        "prerequisites": [
            "完成项目 1 或 RAG 主线训练。",
            "能独立封装一个查询工具和一个 FAQ / 检索链路。",
            "理解客服边界、拒答策略和异常物流场景的重要性。",
        ],
        "stages": [
            "阶段 1：实现 FAQ / 规则知识库和意图判断，先区分知识问答与状态查询请求。",
            "阶段 2：实现运单 / 订单查询模拟工具，输出结构化物流状态和解释字段。",
            "阶段 3：加入异常物流场景处理，比如延误、地址异常、揽收失败，并设计转人工边界。",
            "阶段 4：整理评测样例、异常样例、拒答策略和客服闭环材料，用于项目展示与面试表达。",
        ],
        "deliverables": [
            "一个知识问答与状态查询双路线主流程。",
            "一个运单查询工具样例，能输出状态、时间和解释信息。",
            "一份异常物流处理说明，体现拒答、澄清和转人工策略。",
            "一份 FAQ / 查询混合系统的评测样例和 badcase 记录。",
        ],
        "interview_points": [
            "你怎么区分知识型问题和状态查询型问题？",
            "为什么物流客服系统一定要设计异常处理和转人工边界？",
            "RAG 与工具查询在这个项目里各自负责什么？",
        ],
        "starter_files": [
            "submission/intent_router.py",
            "submission/shipment_tool.py",
            "submission/exception_flow.md",
            "submission/eval_cases.md",
        ],
    },
    "project-12-course-consulting-agent": {
        "insert_after": "建议作为教育咨询 / 业务转化方向扩展项目，在 Day 45 之后推进。",
        "goal": "把课程咨询与推荐 Agent 做成需求收集、课程推荐、咨询摘要和业务动作闭环。",
        "why": [
            "这个项目很适合对准教育咨询、销售辅助、课程推荐和业务转化类岗位，能体现从问答到转化的完整链路。",
            "它能同时承接 RAG、状态管理、规则打分、推荐解释、表单动作和人工确认这些能力。",
        ],
        "prerequisites": [
            "完成项目 1 或项目 3 的主线训练。",
            "能独立写用户画像 / 需求状态、推荐规则和工具动作。",
            "理解推荐理由、咨询摘要和业务转化边界。",
        ],
        "stages": [
            "阶段 1：实现用户需求收集和课程知识库，定义用户画像状态与课程卡片输出格式。",
            "阶段 2：实现基于规则或简单打分的课程推荐链路，输出推荐理由而不是只给结果。",
            "阶段 3：加入咨询摘要、留资 / 预下单等业务动作，并设计人工确认或转人工节点。",
            "阶段 4：整理咨询到推荐再到动作的闭环展示材料，补业务指标和 badcase 复盘说明。",
        ],
        "deliverables": [
            "一个用户需求收集与画像状态模块，能体现多轮咨询信息沉淀。",
            "一个可解释的课程推荐样例，包含推荐理由和候选课程比较。",
            "一份咨询摘要与业务动作样例，体现从问答到转化的闭环。",
            "一份业务指标与 badcase 说明，体现推荐系统如何持续优化。",
        ],
        "interview_points": [
            "为什么这个项目不只是课程问答，而是业务转化型 Agent？",
            "你怎么把用户需求、推荐规则和业务动作串成闭环？",
            "推荐理由和人工确认边界为什么重要？",
        ],
        "starter_files": [
            "submission/need_profile.py",
            "submission/course_ranker.py",
            "submission/consult_summary.md",
            "submission/conversion_flow.md",
        ],
    },
    "project-13-cross-border-ecommerce-agent": {
        "insert_after": "建议作为项目 3 或扩展项目，在 Day 45 之后推进。",
        "goal": "把跨境电商项目做成选品、背调、创意、投放复盘的业务闭环。",
        "why": [
            "这个项目能同时体现业务理解、工具接入、数据分析和内容工作流，不是单点功能展示。",
            "它很贴近你之前收集到的电商、运营、业务落地类 Agent JD。",
        ],
        "prerequisites": [
            "完成项目 2 或项目 3 的主线训练。",
            "能独立写筛选逻辑、接口调用、结构化输出和基础日志。",
            "理解指标计算、阈值筛选、人工确认和风控边界。",
        ],
        "stages": [
            "阶段 1：实现选品筛选模块，支持预设梯度和自定义阈值，并输出结构化结果。",
            "阶段 2：实现公司背调模块，输出基础背景信息、风险标签和结构化摘要。",
            "阶段 3：实现视频生成与二次优化链路，支持版本记录、人工反馈和基础评分。",
            "阶段 4：实现投放数据统计、同比环比分析、异常预警，并整理作品集材料。",
        ],
        "deliverables": [
            "一个可配置的选品筛选模块，支持销量、增长率、客单价、利润等维度。",
            "一份公司背调报告样例，包含背景摘要和风险判断。",
            "一条视频创意与优化链路说明，展示版本迭代和评分逻辑。",
            "一份投放分析与预警样例，能体现 ROI、CTR、转化率等指标分析。",
        ],
        "interview_points": [
            "为什么这个项目不是普通数据看板，而是 Agent 业务闭环？",
            "你怎么设计预设梯度筛选和自定义阈值共存？",
            "视频生成、人工反馈、投放分析三段是如何串成工作流的？",
        ],
        "starter_files": [
            "submission/product_filter.py",
            "submission/company_check.py",
            "submission/video_plan.md",
            "submission/ads_metrics.md",
        ],
    },
    "project-14-short-video-operations-agent": {
        "insert_after": "建议作为项目 3 或内容方向扩展项目，在 Day 45 之后推进。",
        "goal": "把短视频运营项目做成热点监控、脚本生成、评论互动、轮询动作和数据预警闭环。",
        "why": [
            "这个项目很适合对准营销内容、短视频运营、评论互动和业务闭环类岗位。",
            "它天然带轮询、状态缓存、风险控制、数据复盘，比单纯文案生成更像真实工作。",
        ],
        "prerequisites": [
            "完成项目 2 或项目 3 的主线训练。",
            "能独立写调度脚本、工具函数、结构化输出和基础状态存储。",
            "理解评论自动回复、人工确认、内容去重和数据预警的风险边界。",
        ],
        "stages": [
            "阶段 1：实现主题配置、轮询策略和内容去重池，先解决抓取和新鲜度控制。",
            "阶段 2：实现脚本生成链路，支持多版本输出、平台适配和版本记录。",
            "阶段 3：实现评论监控、分类、回复候选和高风险转人工机制。",
            "阶段 4：实现运营动作开关、指标分析、异常预警，并整理项目展示材料。",
        ],
        "deliverables": [
            "一个主题轮询与去重模块，能解释为什么不会重复抓同一条内容。",
            "一套脚本生成与改稿样例，包含不同风格版本或 A/B 候选。",
            "一个评论监控与回复模块，能展示分类、回复建议和人工确认边界。",
            "一份数据预警样例，体现播放、互动、转化或异常波动分析。",
        ],
        "interview_points": [
            "你怎么避免小红书或同类平台检索总命中同一条内容？",
            "评论自动回复为什么一定要加风险分类和人工确认边界？",
            "轮询、脚本、互动、预警四段为什么适合做成 workflow 或多 Agent？",
        ],
        "starter_files": [
            "submission/topic_polling.py",
            "submission/comment_agent.py",
            "submission/script_generator.py",
            "submission/platform_cache.md",
        ],
    },
    "project-15-multi-agent-collaboration-platform": {
        "insert_after": "建议在 Day 35 之后，配合多 Agent 专题模块启动。",
        "goal": "把多 Agent 蓝图推进成一个真正具备调度、分工、仲裁和回放能力的平台型项目。",
        "why": [
            "这是你对准多 Agent 岗位最有识别度的项目。",
            "它最能体现 Supervisor、Router、Reviewer、共享状态这些关键概念是否真的被你做出来。",
        ],
        "prerequisites": [
            "完成项目 2 或 LangGraph 真代码补强。",
            "能清楚解释单 Agent、workflow、多 Agent 的边界。",
            "理解状态传递、结构化输出和失败处理。",
        ],
        "stages": [
            "阶段 1：定义任务对象、共享状态和最小任务协议，做 Supervisor + 2 个 Specialist 的最小闭环。",
            "阶段 2：补 Router、结构化交接和角色隔离，明确每个 Agent 的输入输出边界。",
            "阶段 3：补 Reviewer、失败重分派、日志追踪和任务回放记录。",
            "阶段 4：扩展到至少 2 类复杂任务，并整理架构图、演示脚本和面试表达。",
        ],
        "deliverables": [
            "一个真正跑通的多 Agent 主流程，能展示调度、分工和结果汇总。",
            "一份共享状态设计说明，解释为什么每个 Agent 只看必要上下文。",
            "一份失败重分派或 Reviewer 打回重做的执行记录。",
            "一份多 Agent 架构讲稿，能说明它为什么不是单 Agent 套壳。",
        ],
        "interview_points": [
            "Supervisor、Router、Reviewer 在你的实现里分别做了什么？",
            "为什么这个系统是真多 Agent，而不是单 Agent 调多个函数？",
            "你如何控制共享状态、避免重复上下文和空转？",
        ],
        "starter_files": [
            "submission/supervisor.py",
            "submission/agents.py",
            "submission/shared_state.py",
            "submission/coordination_diagram.md",
        ],
    },
}
