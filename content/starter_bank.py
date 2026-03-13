LESSON_STARTERS = {
    1: {
        "starter_files": [
            "submission/hello_agent.py",
            "submission/setup-notes.md",
            "submission/first-commit.txt",
        ],
        "support_note": "先只做最小可运行版本：环境、目录、一个能运行的 Python 文件，不要一开始就想着做完整框架。",
    },
    2: {
        "starter_files": [
            "submission/text_utils.py",
            "submission/merge_results.py",
            "submission/main.py",
        ],
        "support_note": "先把函数写小、写清楚，再考虑模块拆分。每个函数先只做一件事。",
    },
    3: {
        "starter_files": [
            "submission/config.py",
            "submission/utils.py",
            "submission/main.py",
        ],
        "support_note": "这一天的重点不是写很多代码，而是第一次学会把代码分文件、加异常处理。",
    },
    4: {
        "starter_files": [
            "submission/api_demo.py",
            "submission/request_payload.json",
            "submission/http-notes.md",
        ],
        "support_note": "先调通一个公开 API，再去理解请求参数和返回结构，不要先啃抽象概念。",
    },
    5: {
        "starter_files": [
            "submission/.gitignore",
            "submission/git-commands.md",
            "submission/terminal-notes.md",
        ],
        "support_note": "这一天重点是形成命令行和 Git 手感，先会用，再慢慢理解更深的协作流程。",
    },
    6: {
        "starter_files": [
            "submission/async_demo.py",
            "submission/logging_demo.py",
            "submission/.env.example",
        ],
        "support_note": "异步、日志、配置三件事不要同时深挖，先各跑通一个最小示例。",
    },
    7: {
        "starter_files": [
            "submission/cli_helper.py",
            "submission/week1-review.md",
            "submission/knowledge-cards.md",
        ],
        "support_note": "CLI 小工具先保证能运行，功能少一点没关系，关键是把这一周知识串起来。",
    },
    8: {
        "starter_files": [
            "submission/main.py",
            "submission/routes.py",
            "submission/run-notes.md",
        ],
        "support_note": "从今天开始，优先养成“先写一个最小路由”的习惯，不要一开始就做复杂聊天接口。",
    },
    9: {
        "starter_files": [
            "submission/schemas.py",
            "submission/main.py",
            "submission/payload_examples.md",
        ],
        "support_note": "把 Pydantic 当成接口表单来理解最容易上手：先定义输入，再让接口接收它。",
    },
    10: {
        "starter_files": [
            "submission/response_schema.py",
            "submission/errors.py",
            "submission/api_contract.md",
        ],
        "support_note": "统一返回结构先从一个接口开始，不要试图一次把所有接口规范全设计完。",
    },
    11: {
        "starter_files": [
            "submission/streaming_api.py",
            "submission/chunk_generator.py",
            "submission/sse-vs-websocket.md",
        ],
        "support_note": "流式输出先用假数据或固定文本模拟，先理解分段返回，再接模型。",
    },
    12: {
        "starter_files": [
            "submission/sqlite_demo.py",
            "submission/schema.sql",
            "submission/query_examples.md",
        ],
        "support_note": "今天只要真正把一条消息写进库、再查出来，就已经达标。",
    },
    13: {
        "starter_files": [
            "submission/Dockerfile",
            "submission/.env.example",
            "submission/docker-run.md",
        ],
        "support_note": "Docker 不用一开始就精简镜像，先让服务能在容器里跑起来。",
    },
    14: {
        "starter_files": [
            "submission/main.py",
            "submission/schemas.py",
            "submission/db.py",
            "submission/week2-review.md",
        ],
        "support_note": "先把服务主干连起来：接口、校验、存储、运行方式。别急着优化结构。",
    },
    15: {
        "starter_files": [
            "submission/llm_client.py",
            "submission/mock_llm.py",
            "submission/demo_messages.py",
            "submission/token_notes.md",
        ],
        "support_note": "第 3 周先走最小路径：先用 `mock_llm.py` 跑通消息结构，再替换成真实模型或兼容接口。",
    },
    16: {
        "starter_files": [
            "submission/prompts/base_prompt.txt",
            "submission/prompts/json_prompt.txt",
            "submission/prompt_compare.md",
        ],
        "support_note": "Prompt 先做两版对照就够了：一版普通，一版结构化。别一开始就追求复杂技巧。",
    },
    17: {
        "starter_files": [
            "submission/output_schema.py",
            "submission/eval_cases.json",
            "submission/eval_table.md",
        ],
        "support_note": "先做一个最小结构化输出示例，把字段跑通，再谈评估表和 badcase。",
    },
    18: {
        "starter_files": [
            "submission/tools.py",
            "submission/tool_schemas.py",
            "submission/tool_contract.md",
        ],
        "support_note": "工具层今天只需要两个工具就够了。先把名称、描述、参数模型写清楚，比堆工具数量更重要。",
    },
    19: {
        "starter_files": [
            "submission/agent_loop.py",
            "submission/router_demo.py",
            "submission/loop_notes.md",
        ],
        "support_note": "先写一个最小 decision loop，不要追求一次做出完整 Agent 框架。",
    },
    20: {
        "starter_files": [
            "submission/workflow_sketch.md",
            "submission/plan_execute_demo.py",
            "submission/mode_choice.md",
        ],
        "support_note": "今天重点是选型，不是工程堆料。先画清楚单 Agent、workflow、多 Agent 的边界。",
    },
    21: {
        "starter_files": [
            "submission/week3-review.md",
            "submission/min_agent_demo.py",
            "submission/llm-layer-summary.md",
        ],
        "support_note": "这一周的交付重点是形成最小 LLM 应用层闭环，不是功能多，而是链路完整。",
    },
}
