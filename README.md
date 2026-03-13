# AI Agent 求职学习驾驶舱

这套本地系统不调用任何大模型。

你真正的学习 Agent 是我，当前目录负责 6 件事：

1. 提供 8 周、56 天的学习计划
2. 为每一天生成固定训练目录
3. 保存知识记忆与面试打法
4. 记录学习进度
5. 给你一个离线命令行入口，方便查看当天任务
6. 提供 8 个面向强岗位要求的补强模块

## 双层模式

这里要明确区分两件事：

- `学习智能体` 本地框架不调用任何大模型，只负责计划、训练、记录、题库和进度
- 你自己写的 `项目代码` 可以正常接入大模型 API、本地模型或兼容接口，这本来就是就业训练的一部分

换句话说：

- 我在聊天里负责讲理论、答疑、批改、检查、追问
- 你的项目在 `training-ground/` 里可以按训练要求接真实模型
- 如果某天你暂时没有 API Key，也可以先做 `mock mode` 版本，先把工程结构和流程跑通

## 目录说明

- `study_coach.py`: 命令行入口
- `content/`: 课程源数据和面试题库
- `docs/`: 路线图、知识记忆、面试打法
- `lessons/`: 自动导出的每日学习材料
- `projects/`: 课程内置的项目池，包含 3 个核心项目和多个扩展业务项目
- `project-courses/`: 项目级课程入口文档
- `training-ground/`: 每天实操训练目录
- `boosters/`: 强岗位缺口补强模块文档
- `state/progress.json`: 进度文件

## 课程本体内置的实战项目

不是“主线学完后再临时想项目”，而是课程本体里已经内置了一个项目池：

- [项目总览](/d:/学习智能体/projects/README.md)
- [项目 1：企业知识库 Agent](/d:/学习智能体/projects/project-1-enterprise-rag/PROJECT.md)
- [项目 2：工作流 Agent](/d:/学习智能体/projects/project-2-workflow-agent/PROJECT.md)
- [项目 3：业务场景 Agent](/d:/学习智能体/projects/project-3-business-agent/PROJECT.md)
- [项目 4：飞书 / 企业微信 IM 助手](/d:/学习智能体/projects/project-4-feishu-im-assistant/PROJECT.md)
- [项目 5：营销内容 Agent](/d:/学习智能体/projects/project-5-marketing-content-agent/PROJECT.md)
- [项目 6：电商客服 / 导购 Agent](/d:/学习智能体/projects/project-6-ecommerce-service-agent/PROJECT.md)
- [项目 7：HR 简历筛选 / 推荐 Agent](/d:/学习智能体/projects/project-7-hr-resume-agent/PROJECT.md)
- [项目 8：研究助理 / 浏览器执行 Agent](/d:/学习智能体/projects/project-8-research-browser-agent/PROJECT.md)
- [项目 9：差旅规划 Agent](/d:/学习智能体/projects/project-9-travel-planning-agent/PROJECT.md)
- [项目 10：AI 行政助理](/d:/学习智能体/projects/project-10-ai-admin-assistant/PROJECT.md)
- [项目 11：物流问答与查询 Agent](/d:/学习智能体/projects/project-11-logistics-qa-agent/PROJECT.md)
- [项目 12：课程咨询与推荐 Agent](/d:/学习智能体/projects/project-12-course-consulting-agent/PROJECT.md)
- [项目 13：跨境电商选品与投放运营 Agent](/d:/学习智能体/projects/project-13-cross-border-ecommerce-agent/PROJECT.md)
- [项目 14：短视频运营 Agent](/d:/学习智能体/projects/project-14-short-video-operations-agent/PROJECT.md)
- [项目 15：多 Agent 任务调度与协作平台](/d:/学习智能体/projects/project-15-multi-agent-collaboration-platform/PROJECT.md)

其中：

- 3 个核心项目是主线必做
- 其余项目是扩展业务项目池，用来让你的课程更像真实业务训练营，也方便你按岗位方向加做项目

这些项目不是装饰，而是主线课程真正的落脚点和业务扩展池。

## 项目级课程入口

除了项目蓝图，现在还给重点项目补了“项目课程入口”。

你可以直接：

1. 运行 `python study_coach.py projects`
2. 选择一个项目，比如 `python study_coach.py project project-14-short-video-operations-agent`
3. 去对应的 `training-ground/projects/<name>/` 里推进项目
4. 在当前对话里让我按阶段检查

这一步的意义是：

- 项目不再只是蓝图
- 而是有阶段、交付物、起手文件的训练入口

## 你和我的配合方式

1. 运行 `python study_coach.py today`
2. 查看当天学习内容和训练目录
3. 去对应的 `training-ground/week-xx/day-xx/` 里完成当天任务
4. 在聊天里告诉我“我完成了 Day X，请检查”
5. 我会直接检查目录里的代码、文档和结果
6. 我给你修改建议
7. 你改完后，我确认通过，再继续下一天

补强模块也按同样方式进行：

1. 运行 `python study_coach.py boosters`
2. 选择一个模块，比如 `python study_coach.py booster langgraph-real`
3. 去对应的 `training-ground/boosters/<name>/` 里完成任务
4. 在当前对话里告诉我“我完成了补强模块 xxx，请检查”

## 常用命令

```bash
python study_coach.py status
python study_coach.py today
python study_coach.py show 12
python study_coach.py week 4
python study_coach.py prep 12
python study_coach.py done 12
python study_coach.py undo 12
python study_coach.py topics
python study_coach.py boosters
python study_coach.py projects
python study_coach.py booster testing-ci
python study_coach.py project project-14-short-video-operations-agent
python study_coach.py interview rag --count 5
python study_coach.py export
python study_coach.py export --force
```

## 使用原则

- 不要先追完整课程，再做项目
- 每天都必须有可检查产出
- 没通过检查，不建议标记完成
- 面试准备从第 1 周就开始积累，不是最后一周临时背题
- `done` 应按顺序标记，别跳过前面的天数
- 你写在 `TASK.md` 或课件里的个人批注，默认不会被重新导出覆盖
- 这套系统不是只讲理论：每天和每个补强模块都要求你在本地文档、代码和项目里动手

## 重要说明

- 本地系统不会调用 OpenAI、Claude、DeepSeek 或任何外部模型
- 项目训练从第 3 周开始会逐步进入“项目代码接模型”的阶段，但这是你写的项目能力，不是本地学习系统本身在调用模型
- 代码训练、笔记、项目、演示素材都放在 `training-ground/` 对应日期目录里
- 你随时可以让我检查任何一天或任何项目的完成情况
- 如果你确实需要整包刷新材料，可手动运行 `python study_coach.py export --force`

## 当前已补上的 8 个强岗位模块

- `testing-ci`: pytest、回归测试与 CI
- `postgres-redis`: PostgreSQL、Redis 与状态持久化
- `langgraph-real`: LangGraph 真代码工作流实战
- `websocket-jobs`: WebSocket、异步任务与长任务反馈
- `business-integration`: 真实业务集成与第三方系统接入
- `multi-agent-lab`: Multi-Agent 协作实战
- `model-serving`: 开源模型部署与推理优化
- `task-queue`: 后台任务、队列与恢复策略
