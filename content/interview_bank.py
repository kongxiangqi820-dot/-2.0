INTERVIEW_BANK = [
    {
        "topic": "python",
        "question": "Python 里列表和字典最常在 Agent 项目中分别承担什么角色？",
        "key_points": [
            "列表常存消息序列、检索结果、步骤集合。",
            "字典常存结构化状态、工具参数、JSON 响应。",
            "重点不是背数据结构，而是说明它们如何承载业务数据。",
        ],
    },
    {
        "topic": "python",
        "question": "为什么 AI 应用后端经常会用到异步？",
        "key_points": [
            "大量时间消耗在等待外部 I/O，比如模型 API、数据库、第三方工具。",
            "异步可以减少等待时的阻塞，提高吞吐。",
            "CPU 密集任务并不会天然因为异步变快。",
        ],
    },
    {
        "topic": "python",
        "question": "异常处理为什么是 Agent 工程的必修课？",
        "key_points": [
            "外部 API、文件、数据库、模型调用都可能失败。",
            "异常处理决定系统能否优雅降级而不是直接崩掉。",
            "要区分可恢复和不可恢复错误。",
        ],
    },
    {
        "topic": "fastapi",
        "question": "为什么很多 AI Agent 岗都要求 FastAPI？",
        "key_points": [
            "类型提示友好，开发速度快，接口文档自动生成。",
            "适合做 Python 服务入口，承接前端、IM、第三方系统。",
            "和 Pydantic 结合后结构化输入输出很清晰。",
        ],
    },
    {
        "topic": "fastapi",
        "question": "Pydantic 在 AI 应用里最核心的价值是什么？",
        "key_points": [
            "做输入输出校验，减少脏数据进入系统。",
            "帮助定义工具参数和结构化响应。",
            "让接口和代码边界更清楚。",
        ],
    },
    {
        "topic": "fastapi",
        "question": "SSE 和 WebSocket 的区别是什么？",
        "key_points": [
            "SSE 更适合服务端单向流式文本推送。",
            "WebSocket 适合双向实时交互。",
            "选择取决于交互模式，不是技术越重越好。",
        ],
    },
    {
        "topic": "llm",
        "question": "系统消息和用户消息为什么要分开？",
        "key_points": [
            "系统消息定义规则和边界，用户消息表达具体任务。",
            "分开后更易维护和调试。",
            "混在一起会让控制力变差。",
        ],
    },
    {
        "topic": "llm",
        "question": "Token 为什么对 AI 应用工程师重要？",
        "key_points": [
            "影响成本、上下文长度和延迟。",
            "决定是否需要摘要、裁剪和分层调用。",
            "很多工程优化最终都和 token 管理有关。",
        ],
    },
    {
        "topic": "llm",
        "question": "模型选型时你会考虑哪些因素？",
        "key_points": [
            "任务难度和准确性要求。",
            "成本和响应速度。",
            "是否需要多模态、结构化输出、长上下文等能力。",
        ],
    },
    {
        "topic": "prompt",
        "question": "什么样的 Prompt 更稳定？",
        "key_points": [
            "目标清楚、约束清楚、输出格式清楚。",
            "必要时给示例。",
            "知道什么时候 Prompt 已经不足以解决问题。",
        ],
    },
    {
        "topic": "prompt",
        "question": "什么时候不该继续调 Prompt，而该引入工具或 RAG？",
        "key_points": [
            "需要外部事实、实时信息或精确执行时。",
            "需要严格结构化输出或业务约束时。",
            "仅靠 Prompt 已经无法稳定达标时。",
        ],
    },
    {
        "topic": "tools",
        "question": "Function Calling 的本质是什么？",
        "key_points": [
            "模型负责决定调用哪个工具并生成参数。",
            "代码负责真正执行动作和处理结果。",
            "不要把决策和执行混为一谈。",
        ],
    },
    {
        "topic": "tools",
        "question": "好的工具 Schema 应该具备哪些特点？",
        "key_points": [
            "名称明确、描述准确、参数清晰、边界清楚。",
            "字段要便于模型理解，也便于代码校验。",
            "返回结构要统一，错误信息要可消费。",
        ],
    },
    {
        "topic": "tools",
        "question": "工具调用为什么容易失败？",
        "key_points": [
            "工具描述模糊、参数设计差、异常处理不足。",
            "第三方接口不稳定或返回不规范。",
            "缺少超时、重试和 fallback 机制。",
        ],
    },
    {
        "topic": "rag",
        "question": "RAG 解决的是哪类问题？",
        "key_points": [
            "需要引用外部知识、知识更新快、对事实要求高的问题。",
            "先检索再生成，减少幻觉。",
            "不是所有任务都该上 RAG。",
        ],
    },
    {
        "topic": "rag",
        "question": "Chunk 切分为什么会直接影响 RAG 效果？",
        "key_points": [
            "太小会语义断裂，太大又会带入过多噪声。",
            "切分方式影响召回粒度和证据质量。",
            "要结合文档结构和问题类型决定。",
        ],
    },
    {
        "topic": "rag",
        "question": "为什么很多场景建议做混合检索？",
        "key_points": [
            "向量检索擅长语义相似，关键词检索擅长精确词命中。",
            "业务问题往往同时需要两者。",
            "混合检索通常比单一路线更稳。",
        ],
    },
    {
        "topic": "rag",
        "question": "Rerank 的作用是什么？",
        "key_points": [
            "对初步召回结果再排序，让更相关证据排前面。",
            "它解决的是排序问题，不是召回问题。",
            "经常能明显改善最终回答质量。",
        ],
    },
    {
        "topic": "rag",
        "question": "你会怎么做 RAG badcase 复盘？",
        "key_points": [
            "先判断是召回、排序、Prompt 还是生成问题。",
            "记录问题、期望、现状、分类和改进动作。",
            "做小步调优并对比结果。",
        ],
    },
    {
        "topic": "agent",
        "question": "ReAct、Planner-Executor、Router 分别适合什么场景？",
        "key_points": [
            "ReAct 适合短流程探索式任务。",
            "Planner-Executor 适合多步依赖清晰的任务。",
            "Router 适合多场景入口和能力分流。",
        ],
    },
    {
        "topic": "agent",
        "question": "为什么工作流在企业 Agent 项目里很常见？",
        "key_points": [
            "任务边界清晰，可控性强，容易排错和监控。",
            "更方便加入审批、重试、降级。",
            "成本和行为都更好控制。",
        ],
    },
    {
        "topic": "agent",
        "question": "什么时候不该上多智能体？",
        "key_points": [
            "单 Agent 或工作流已经足够解决问题时。",
            "角色边界不清、上下文同步成本过高时。",
            "为了炫复杂度而不是解决业务问题时。",
        ],
    },
    {
        "topic": "multi-agent",
        "question": "Supervisor、Router、Reviewer 在多 Agent 系统里分别承担什么职责？",
        "key_points": [
            "Supervisor 负责目标拆解、阶段汇总和推进判断。",
            "Router 负责把不同任务或子任务分发给合适角色。",
            "Reviewer 负责质量把关、补证据和必要时打回重做。",
        ],
    },
    {
        "topic": "multi-agent",
        "question": "你如何证明一个系统是真多 Agent，而不是单 Agent 套壳？",
        "key_points": [
            "有清晰角色边界，而不是一个 Agent 包办所有决策和执行。",
            "有结构化任务交接、共享状态和调度逻辑。",
            "最终结果依赖多个角色协作，而不是单一链条换名字。",
        ],
    },
    {
        "topic": "multi-agent",
        "question": "多 Agent 里的共享状态为什么难设计？",
        "key_points": [
            "共享太多会造成上下文膨胀和耦合，太少又会缺关键信息。",
            "要区分全局任务态和局部角色可见态。",
            "结构化中间结果和清晰字段定义是避免混乱的关键。",
        ],
    },
    {
        "topic": "memory",
        "question": "Context、State、Memory 的区别是什么？",
        "key_points": [
            "Context 是当前模型可见信息。",
            "State 是系统运行中的结构化状态。",
            "Memory 是跨轮或跨任务保留的信息。",
        ],
    },
    {
        "topic": "memory",
        "question": "为什么长期记忆容易污染？",
        "key_points": [
            "把低价值、临时性、错误信息长期保存。",
            "缺少写入规则和清理策略。",
            "导致后续决策被无关历史干扰。",
        ],
    },
    {
        "topic": "memory",
        "question": "摘要压缩的核心目标是什么？",
        "key_points": [
            "用更小成本保留对后续决策有价值的信息。",
            "不是简单缩短文字，而是提取关键状态与事实。",
            "常用于多轮对话和长任务。",
        ],
    },
    {
        "topic": "mcp",
        "question": "MCP 的工程价值是什么？",
        "key_points": [
            "标准化工具暴露和调用方式。",
            "降低客户端与工具服务之间的接入摩擦。",
            "有利于跨语言和多工具生态协作。",
        ],
    },
    {
        "topic": "mcp",
        "question": "MCP 和普通 HTTP API 的关系可以怎么理解？",
        "key_points": [
            "HTTP API 是传输与接口形式的一种常见承载。",
            "MCP 更强调面向模型和工具生态的标准化交互。",
            "二者不是绝对对立，可以共存。",
        ],
    },
    {
        "topic": "model-serving",
        "question": "为什么应用层 Agent 工程师也值得理解模型部署与推理优化？",
        "key_points": [
            "模型后端的时延、吞吐和成本会直接影响业务体验。",
            "需要知道什么时候继续用托管 API，什么时候考虑自部署。",
            "即使不亲自维护模型服务，也要能和平台或算法同学对齐问题来源。",
        ],
    },
    {
        "topic": "model-serving",
        "question": "如果模型服务的时延或成本突然恶化，你会先看什么？",
        "key_points": [
            "先区分是应用层问题还是模型服务层问题。",
            "重点看请求量、上下文长度、首 token 延迟、吞吐和错误率。",
            "再判断是否需要裁剪上下文、换模型、调并发或做服务扩缩容。",
        ],
    },
    {
        "topic": "system",
        "question": "为什么 request_id 对 AI 系统排错很重要？",
        "key_points": [
            "能把一次请求涉及的模型调用、工具调用和错误串起来。",
            "方便日志检索和问题定位。",
            "是最小可观测性的基础字段。",
        ],
    },
    {
        "topic": "system",
        "question": "为什么重试不是越多越好？",
        "key_points": [
            "可能放大下游压力，造成雪崩。",
            "不可重试错误重试也没意义。",
            "高风险动作还要考虑幂等性。",
        ],
    },
    {
        "topic": "system",
        "question": "Fallback 在 Agent 系统里通常怎么设计？",
        "key_points": [
            "主模型失败切换低风险响应或备用工具。",
            "高风险场景转人工。",
            "保持用户体验和系统安全边界。",
        ],
    },
    {
        "topic": "system",
        "question": "日志、Tracing、指标分别更适合看什么？",
        "key_points": [
            "日志看离散事件和细节。",
            "Tracing 看单次请求全链路。",
            "指标看总体趋势和异常波动。",
        ],
    },
    {
        "topic": "system",
        "question": "为什么 Redis 常出现在 Agent 岗 JD 里？",
        "key_points": [
            "适合会话态、缓存、任务状态、限流计数等高频场景。",
            "读写快，适合临时状态管理。",
            "但不适合作为所有持久化的替代。",
        ],
    },
    {
        "topic": "queue",
        "question": "为什么仅有 WebSocket 或轮询，还不等于真正解决了长任务问题？",
        "key_points": [
            "它们只解决反馈通道，不自动解决后台执行、恢复和削峰。",
            "长任务仍需要任务状态、worker、重试和失败处理。",
            "真正的关键是把执行链路和接口响应解耦。",
        ],
    },
    {
        "topic": "queue",
        "question": "你会如何设计一个大文档导入或批量分析的后台任务系统？",
        "key_points": [
            "至少包含任务提交、状态存储、worker 执行和状态查询。",
            "状态要能表示 pending、running、succeeded、failed、retrying。",
            "要考虑超时、幂等、重试和失败后的人工接管。",
        ],
    },
    {
        "topic": "resume",
        "question": "为什么简历里写‘熟悉 LangChain’通常不够有说服力？",
        "key_points": [
            "没体现你用它解决了什么问题。",
            "岗位更看成果和工程落地。",
            "应改成具体项目、功能和优化结果。",
        ],
    },
    {
        "topic": "resume",
        "question": "项目介绍最有效的结构是什么？",
        "key_points": [
            "背景、目标、方案、难点、结果、反思。",
            "优先讲你真正负责和做过的部分。",
            "技术词汇要和业务价值连接起来。",
        ],
    },
    {
        "topic": "behavioral",
        "question": "面试里如何回答‘你遇到过最难的问题是什么’？",
        "key_points": [
            "用具体场景，不要空泛。",
            "讲你如何定位、尝试、取舍和修复。",
            "最后补上反思和方法论。",
        ],
    },
    {
        "topic": "behavioral",
        "question": "如果被问‘为什么想做 AI Agent 方向’，怎么答更好？",
        "key_points": [
            "结合你的项目经历和成就感来源。",
            "说明你喜欢工程落地而不是空谈概念。",
            "把兴趣和岗位需求连起来。",
        ],
    },
    {
        "topic": "system",
        "question": "如果让你从零设计一个企业知识库 Agent，你会先考虑什么？",
        "key_points": [
            "业务目标和用户问题类型。",
            "文档来源、更新机制、权限、检索链路。",
            "引用、评测、日志、失败处理和部署方式。",
        ],
    },
    {
        "topic": "agent",
        "question": "Agent 为什么会循环调用工具？你怎么防？",
        "key_points": [
            "目标不清、退出条件不清、工具返回信息不足。",
            "限制最大步数、增加终止条件、优化工具结果和计划结构。",
            "必要时加入人工确认。",
        ],
    },
    {
        "topic": "rag",
        "question": "如何判断一个问题更适合工具调用还是 RAG？",
        "key_points": [
            "需要实时外部动作或实时数据时更偏工具。",
            "需要基于文档知识作答时更偏 RAG。",
            "复杂任务可能同时需要两者。",
        ],
    },
    {
        "topic": "system",
        "question": "如果线上 Agent 偶尔答得很好、偶尔很差，你如何排查？",
        "key_points": [
            "先收集 request_id 和 badcase。",
            "看输入、检索、工具、模型参数、上下文差异。",
            "从日志、Tracing、评测记录中找波动来源。",
        ],
    },
    {
        "topic": "testing",
        "question": "AI Agent 项目为什么仍然需要测试？",
        "key_points": [
            "很多基础能力是可测的，如工具函数、接口结构、异常处理、检索链路。",
            "测试能防止修一个 badcase 时引入新的回归。",
            "AI 项目不是不能测，而是要区分自动化部分和人工评测部分。",
        ],
    },
    {
        "topic": "testing",
        "question": "你会如何给 Tool Calling 写测试？",
        "key_points": [
            "测试工具 Schema、参数校验、工具返回结构和异常路径。",
            "必要时 mock 模型决策，重点测执行层稳定性。",
            "把典型 badcase 固化成回归用例。",
        ],
    },
    {
        "topic": "ci",
        "question": "为什么个人项目里也值得加 CI？",
        "key_points": [
            "说明你有工程纪律，不是只在本地跑通一次。",
            "可以自动跑测试、lint 或基础检查。",
            "对求职作品集是一种质量信号。",
        ],
    },
    {
        "topic": "db",
        "question": "PostgreSQL 和 Redis 在 Agent 项目里通常如何分工？",
        "key_points": [
            "PostgreSQL 管结构化持久化数据。",
            "Redis 管高频临时状态、缓存、会话态或任务态。",
            "关键是按数据生命周期分层。",
        ],
    },
    {
        "topic": "db",
        "question": "你会如何设计聊天消息和会话表？",
        "key_points": [
            "至少区分 session 和 message 两层。",
            "消息表需要角色、内容、时间、关联 session_id 等字段。",
            "设计要服务后续查询、追溯和状态管理。",
        ],
    },
    {
        "topic": "langgraph",
        "question": "LangGraph 这类图编排框架相比普通链式调用多了什么价值？",
        "key_points": [
            "更适合表达多节点、多分支、共享状态和条件路由。",
            "更容易做可控执行、回溯和插入人工确认点。",
            "本质价值在状态和流程控制，不只是换个框架名。",
        ],
    },
    {
        "topic": "langgraph",
        "question": "工作流里的状态对象为什么重要？",
        "key_points": [
            "状态对象承载节点间共享信息，是调试和扩展的基础。",
            "字段设计差会导致耦合、混乱和难以排错。",
            "状态越清晰，流程越可维护。",
        ],
    },
    {
        "topic": "websocket",
        "question": "什么时候你会优先用 WebSocket，而不是普通接口或 SSE？",
        "key_points": [
            "需要双向实时交互时优先考虑 WebSocket。",
            "只有服务端单向流式推送时，SSE 往往更轻量。",
            "选型取决于交互模式，不是技术复杂度。",
        ],
    },
    {
        "topic": "websocket",
        "question": "为什么长任务不适合一直阻塞一个普通 HTTP 请求？",
        "key_points": [
            "会占用连接和服务资源，影响用户体验。",
            "不利于失败恢复和状态反馈。",
            "更适合拆成后台任务加状态查询或推送。",
        ],
    },
    {
        "topic": "integration",
        "question": "真实业务系统接入最容易踩的坑有哪些？",
        "key_points": [
            "鉴权、签名校验、幂等、重试和回调处理。",
            "第三方接口不稳定或限流。",
            "只关注调通功能，忽略安全边界和错误处理。",
        ],
    },
    {
        "topic": "integration",
        "question": "为什么企业更看重业务集成能力而不只是聊天界面？",
        "key_points": [
            "业务价值通常产生在流程接入和系统联动，而不只是聊天窗口。",
            "真正落地需要工具、权限、状态和业务 API 集成。",
            "这更接近企业对 Agent 工程师的真实期待。",
        ],
    },
]

INTERVIEW_TOPICS = sorted({item["topic"] for item in INTERVIEW_BANK})
