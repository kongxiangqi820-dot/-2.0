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
