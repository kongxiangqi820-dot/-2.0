from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from content import (
    BOOSTERS,
    BOOSTER_MAP,
    BOOSTER_NAMES,
    CURRICULUM,
    INTERVIEW_BANK,
    INTERVIEW_TOPICS,
    PROJECT_COURSE_OVERRIDES,
    TOTAL_DAYS,
)

ROOT = Path(__file__).resolve().parent
LESSONS_DIR = ROOT / "lessons"
TRAINING_DIR = ROOT / "training-ground"
BOOSTERS_DIR = ROOT / "boosters"
PROJECTS_DIR = ROOT / "projects"
PROJECT_COURSES_DIR = ROOT / "project-courses"
STATE_FILE = ROOT / "state" / "progress.json"


def get_lesson(day: int) -> dict[str, Any]:
    if day < 1 or day > TOTAL_DAYS:
        raise ValueError(f"Day 必须在 1 到 {TOTAL_DAYS} 之间。")
    return CURRICULUM[day - 1]


def week_name(week: int) -> str:
    return f"week-{week:02d}"


def day_name(day: int) -> str:
    return f"day-{day:02d}"


def lesson_path(lesson: dict[str, Any]) -> Path:
    return LESSONS_DIR / week_name(lesson["week"]) / f"{day_name(lesson['day'])}.md"


def training_path(lesson: dict[str, Any]) -> Path:
    return TRAINING_DIR / week_name(lesson["week"]) / day_name(lesson["day"])


def get_booster(name: str) -> dict[str, Any]:
    if name not in BOOSTER_MAP:
        raise ValueError(
            f"没有找到补强模块 `{name}`。可用名称: {', '.join(BOOSTER_NAMES)}"
        )
    return BOOSTER_MAP[name]


def booster_doc_path(booster: dict[str, Any]) -> Path:
    return BOOSTERS_DIR / f"{booster['name']}.md"


def booster_training_path(booster: dict[str, Any]) -> Path:
    return TRAINING_DIR / "boosters" / booster["name"]


def project_sort_key(name: str) -> tuple[int, str]:
    parts = name.split("-")
    if len(parts) > 1 and parts[1].isdigit():
        return (int(parts[1]), name)
    return (9999, name)


def available_project_names() -> list[str]:
    names: list[str] = []
    if not PROJECTS_DIR.exists():
        return names
    for project_file in PROJECTS_DIR.glob("project-*/PROJECT.md"):
        names.append(project_file.parent.name)
    return sorted(names, key=project_sort_key)


def project_blueprint_path(name: str) -> Path:
    return PROJECTS_DIR / name / "PROJECT.md"


def project_course_doc_path(project: dict[str, Any]) -> Path:
    return PROJECT_COURSES_DIR / f"{project['name']}.md"


def project_training_path(project: dict[str, Any]) -> Path:
    return TRAINING_DIR / "projects" / project["name"]


def default_project_course(name: str, title: str, blueprint: Path) -> dict[str, Any]:
    insert_after = (
        "建议按主线对应阶段推进。"
        if name in {
            "project-1-enterprise-rag",
            "project-2-workflow-agent",
            "project-3-business-agent",
        }
        else "建议在 Day 45 后作为扩展项目或项目 3 方向推进。"
    )
    return {
        "name": name,
        "title": f"项目课程：{title}",
        "blueprint_title": title,
        "blueprint_path": blueprint,
        "goal": f"把 {title} 从项目蓝图推进成一个可执行、可展示、可面试表达的项目。",
        "insert_after": insert_after,
        "why": [
            "项目蓝图解决的是方向感，项目课程解决的是如何真正落地。",
            "把项目拆成阶段、交付物和起手文件后，更适合按训练方式持续推进。",
        ],
        "prerequisites": [
            "完成对应主线阶段的基础训练。",
            "能独立完成最小 API、工具函数或脚本模块。",
            "愿意先做最小闭环，再逐步扩展。",
        ],
        "stages": [
            "阶段 1：明确业务目标、用户、边界和最小版本范围。",
            "阶段 2：准备数据、接口、工具和基础目录结构。",
            "阶段 3：实现核心工作流或核心交互闭环。",
            "阶段 4：补日志、badcase、README、架构图和演示材料。",
        ],
        "deliverables": [
            "一份需求与架构说明。",
            "一个可运行的项目主流程。",
            "一套展示材料：README、架构图、测试样例或截图。",
        ],
        "starter_files": [
            "submission/requirements.md",
            "submission/architecture.md",
            "submission/roadmap.md",
            "submission/demo_cases.md",
        ],
        "interview_points": [
            "这个项目解决了什么真实问题？",
            "为什么这样拆模块和工作流？",
            "如果继续迭代，你下一步会补什么？",
        ],
    }


def get_project_course(name: str) -> dict[str, Any]:
    blueprint = project_blueprint_path(name)
    if not blueprint.exists():
        available = ", ".join(available_project_names())
        raise ValueError(f"没有找到项目 `{name}`。可用项目: {available}")
    first_line = blueprint.read_text(encoding="utf-8").splitlines()[0].strip()
    title = first_line.lstrip("# ").strip() if first_line else name
    project = default_project_course(name, title, blueprint)
    project.update(PROJECT_COURSE_OVERRIDES.get(name, {}))
    return project


def load_progress() -> dict[str, list[int]]:
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not STATE_FILE.exists():
        save_progress({"completed_days": []})
    with STATE_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)
    completed = sorted({int(day) for day in data.get("completed_days", [])})
    return {"completed_days": completed}


def save_progress(progress: dict[str, list[int]]) -> None:
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with STATE_FILE.open("w", encoding="utf-8") as file:
        json.dump(progress, file, ensure_ascii=False, indent=2)


def render_section(title: str, items: list[str]) -> str:
    lines = [f"## {title}", ""]
    lines.extend([f"- {item}" for item in items])
    lines.append("")
    return "\n".join(lines)


def render_lesson_markdown(lesson: dict[str, Any]) -> str:
    practice_dir = training_path(lesson)
    parts = [
        f"# Day {lesson['day']:02d} - {lesson['title']}",
        "",
        f"- 周次：第 {lesson['week']} 周",
        f"- 建议时长：{lesson['duration']}",
        f"- 今日目标：{lesson['goal']}",
        f"- 项目聚焦：{lesson['project_focus']}",
        f"- 训练目录：`{practice_dir}`",
        "",
        render_section("核心理论", lesson["theory"]).rstrip(),
        "",
        render_section("学习动作", lesson["learn"]).rstrip(),
        "",
    ]
    if lesson.get("support_note"):
        parts.extend(
            [
                "## 小白支撑",
                "",
                f"- {lesson['support_note']}",
                "",
            ]
        )
    parts.extend(
        [
        render_section("实操任务", lesson["practice"]).rstrip(),
        "",
        ]
    )
    if lesson.get("starter_files"):
        parts.extend(
            [
                render_section("建议起手文件", lesson["starter_files"]).rstrip(),
                "",
            ]
        )
    parts.extend(
        [
        "## 今日交付物",
        "",
        f"- {lesson['deliverable']}",
        "",
        render_section("复盘问题", lesson["review"]).rstrip(),
        "",
        render_section("知识记忆", lesson["memory"]).rstrip(),
        "",
        ]
    )
    return "\n".join(parts)


def render_task_markdown(lesson: dict[str, Any]) -> str:
    parts = [
        f"# Day {lesson['day']:02d} 训练任务",
        "",
        f"- 主题：{lesson['title']}",
        f"- 目标：{lesson['goal']}",
        f"- 建议时长：{lesson['duration']}",
        "",
        "## 你今天要完成什么",
        "",
    ]
    parts.extend([f"- {item}" for item in lesson["practice"]])
    if lesson.get("support_note"):
        parts.extend(
            [
                "",
                "## 卡住时先这样做",
                "",
                f"- {lesson['support_note']}",
            ]
        )
    if lesson.get("starter_files"):
        parts.extend(
            [
                "",
                "## 建议起手文件",
                "",
            ]
        )
        parts.extend([f"- {item}" for item in lesson["starter_files"]])
    parts.extend(
        [
            "",
            "## 提交要求",
            "",
            f"- 交付物：{lesson['deliverable']}",
            "- 把代码、笔记、截图、设计稿等都放进 `submission/` 目录。",
            "- 完成后在聊天里告诉我：`我完成了 Day XX，请检查。`",
            "",
            "## 自检清单",
            "",
            "- 我能解释今天的核心理论，而不是只会复制代码。",
            "- 我知道今天的产出为什么对后续项目有用。",
            "- 我已经把关键问题和卡点写进 `reflection.md`。",
            "",
            "## 今日复盘题",
            "",
        ]
    )
    parts.extend([f"- {item}" for item in lesson["review"]])
    parts.append("")
    return "\n".join(parts)


def render_reflection_template(lesson: dict[str, Any]) -> str:
    return "\n".join(
        [
            f"# Day {lesson['day']:02d} 复盘",
            "",
            "## 我今天完成了什么",
            "",
            "- ",
            "",
            "## 我卡住了什么",
            "",
            "- ",
            "",
            "## 我如何解决",
            "",
            "- ",
            "",
            "## 我还需要 Codex / 面试教练帮我检查什么",
            "",
            "- ",
            "",
            "## 今天写入长期记忆的 3 点",
            "",
            "- ",
            "- ",
            "- ",
            "",
        ]
    )


def render_booster_section(title: str, items: list[str]) -> str:
    lines = [f"## {title}", ""]
    lines.extend([f"- {item}" for item in items])
    lines.append("")
    return "\n".join(lines)


def render_project_section(title: str, items: list[str]) -> str:
    lines = [f"## {title}", ""]
    lines.extend([f"- {item}" for item in items])
    lines.append("")
    return "\n".join(lines)


def render_booster_markdown(booster: dict[str, Any]) -> str:
    parts = [
        f"# {booster['title']}",
        "",
        f"- 模块名：`{booster['name']}`",
        f"- 建议插入时间：{booster['insert_after']}",
        f"- 训练目录：`{booster_training_path(booster)}`",
        f"- 目标：{booster['goal']}",
        "",
        render_booster_section("为什么要补", booster["why"]).rstrip(),
        "",
        render_booster_section("核心理论", booster["theory"]).rstrip(),
        "",
        render_booster_section("学习动作", booster["learn"]).rstrip(),
        "",
        render_booster_section("实操任务", booster["practice"]).rstrip(),
        "",
        "## 交付物",
        "",
        f"- {booster['deliverable']}",
        "",
        render_booster_section("我检查时会追问", booster["review"]).rstrip(),
        "",
        render_booster_section("面试高频点", booster["interview_points"]).rstrip(),
        "",
        render_booster_section("建议起手文件", booster["starter_files"]).rstrip(),
        "",
    ]
    return "\n".join(parts)


def render_booster_task_markdown(booster: dict[str, Any]) -> str:
    parts = [
        f"# {booster['title']} 训练任务",
        "",
        f"- 模块名：`{booster['name']}`",
        f"- 目标：{booster['goal']}",
        f"- 建议插入时间：{booster['insert_after']}",
        "",
        "## 你要完成什么",
        "",
    ]
    parts.extend([f"- {item}" for item in booster["practice"]])
    parts.extend(
        [
            "",
            "## 提交要求",
            "",
            f"- 交付物：{booster['deliverable']}",
            "- 代码、文档、测试、架构图和截图都放进 `submission/`。",
            "- 完成后直接在当前对话里告诉我：`我完成了补强模块 xxx，请检查。`",
            "",
            "## 起手文件建议",
            "",
        ]
    )
    parts.extend([f"- {item}" for item in booster["starter_files"]])
    parts.extend(
        [
            "",
            "## 自检清单",
            "",
            "- 我知道这个模块为什么会影响真实求职竞争力。",
            "- 我完成的不是纯笔记，而是至少有一段真实可运行代码或配置。",
            "- 我能说清它和我现有项目的关系。",
            "",
            "## 我检查时会追问",
            "",
        ]
    )
    parts.extend([f"- {item}" for item in booster["review"]])
    parts.append("")
    return "\n".join(parts)


def render_booster_reflection_template(booster: dict[str, Any]) -> str:
    return "\n".join(
        [
            f"# {booster['title']} 复盘",
            "",
            "## 我补了什么能力",
            "",
            "- ",
            "",
            "## 我在哪个项目上落地了这项能力",
            "",
            "- ",
            "",
            "## 我还卡在哪",
            "",
            "- ",
            "",
            "## 我希望 Codex 检查什么",
            "",
            "- ",
            "",
            "## 这项补强未来怎么写进简历",
            "",
            "- ",
            "",
        ]
    )


def render_project_course_markdown(project: dict[str, Any]) -> str:
    parts = [
        f"# {project['title']}",
        "",
        f"- 项目名：`{project['name']}`",
        f"- 对应蓝图：`{project['blueprint_path']}`",
        f"- 建议开始时间：{project['insert_after']}",
        f"- 训练目录：`{project_training_path(project)}`",
        f"- 目标：{project['goal']}",
        "",
        render_project_section("为什么值得做", project["why"]).rstrip(),
        "",
        render_project_section("前置要求", project["prerequisites"]).rstrip(),
        "",
        render_project_section("阶段推进", project["stages"]).rstrip(),
        "",
        render_project_section("阶段交付物", project["deliverables"]).rstrip(),
        "",
        render_project_section("建议起手文件", project["starter_files"]).rstrip(),
        "",
        render_project_section("面试会追问", project["interview_points"]).rstrip(),
        "",
    ]
    return "\n".join(parts)


def render_project_task_markdown(project: dict[str, Any]) -> str:
    parts = [
        f"# {project['title']} 训练任务",
        "",
        f"- 项目名：`{project['name']}`",
        f"- 目标：{project['goal']}",
        f"- 建议开始时间：{project['insert_after']}",
        "",
        "## 你要完成什么",
        "",
        "- 先完成阶段 1 的需求、边界和最小版本定义。",
        "- 再把项目拆成可执行的 4 个阶段，不要一上来就猛写代码。",
        "- 在 `submission/` 里提交你的项目路线图和第一阶段产出。",
        "",
        "## 阶段推进参考",
        "",
    ]
    parts.extend([f"- {item}" for item in project["stages"]])
    parts.extend(
        [
            "",
            "## 建议起手文件",
            "",
        ]
    )
    parts.extend([f"- {item}" for item in project["starter_files"]])
    parts.extend(
        [
            "",
            "## 提交要求",
            "",
            "- 把项目路线图、需求说明、架构图、代码和截图放进 `submission/`。",
            "- 完成后直接在当前对话里告诉我：`我完成了项目课程 xxx 的第一阶段，请检查。`",
            "",
            "## 第一阶段最低标准",
            "",
            "- 我已经说明了项目服务谁、解决什么问题。",
            "- 我已经定义了最小版本，不再模糊堆需求。",
            "- 我已经知道第一版先做哪几个模块。",
            "",
        ]
    )
    return "\n".join(parts)


def render_project_reflection_template(project: dict[str, Any]) -> str:
    return "\n".join(
        [
            f"# {project['title']} 复盘",
            "",
            "## 我现在推进到哪个阶段",
            "",
            "- ",
            "",
            "## 这一阶段我完成了什么",
            "",
            "- ",
            "",
            "## 我卡住了什么",
            "",
            "- ",
            "",
            "## 我希望 Codex 检查什么",
            "",
            "- ",
            "",
            "## 这个项目未来怎么写进简历",
            "",
            "- ",
            "",
        ]
    )


def export_lesson_material(lesson: dict[str, Any], force: bool = False) -> None:
    lesson_file = lesson_path(lesson)
    lesson_file.parent.mkdir(parents=True, exist_ok=True)
    if force or not lesson_file.exists():
        lesson_file.write_text(render_lesson_markdown(lesson), encoding="utf-8")

    train_dir = training_path(lesson)
    train_dir.mkdir(parents=True, exist_ok=True)
    task_file = train_dir / "TASK.md"
    if force or not task_file.exists():
        task_file.write_text(render_task_markdown(lesson), encoding="utf-8")

    reflection_file = train_dir / "reflection.md"
    if not reflection_file.exists():
        reflection_file.write_text(render_reflection_template(lesson), encoding="utf-8")

    if lesson.get("starter_files"):
        starter_file = train_dir / "starter-files.md"
        if force or not starter_file.exists():
            starter_lines = ["# 建议起手文件", ""]
            if lesson.get("support_note"):
                starter_lines.extend(["## 卡住时先这样做", "", f"- {lesson['support_note']}", ""])
            starter_lines.extend(["## 文件建议", ""])
            starter_lines.extend([f"- {item}" for item in lesson["starter_files"]])
            starter_lines.append("")
            starter_file.write_text("\n".join(starter_lines), encoding="utf-8")

    submission_dir = train_dir / "submission"
    submission_dir.mkdir(parents=True, exist_ok=True)
    placeholder = submission_dir / "PLACE_YOUR_WORK_HERE.txt"
    if not placeholder.exists():
        placeholder.write_text(
            "把你当天的代码、文档、截图、实验记录放在这个目录里。\n",
            encoding="utf-8",
        )


def export_booster_material(booster: dict[str, Any], force: bool = False) -> None:
    doc_file = booster_doc_path(booster)
    doc_file.parent.mkdir(parents=True, exist_ok=True)
    if force or not doc_file.exists():
        doc_file.write_text(render_booster_markdown(booster), encoding="utf-8")

    train_dir = booster_training_path(booster)
    train_dir.mkdir(parents=True, exist_ok=True)

    task_file = train_dir / "TASK.md"
    if force or not task_file.exists():
        task_file.write_text(render_booster_task_markdown(booster), encoding="utf-8")

    reflection_file = train_dir / "reflection.md"
    if force or not reflection_file.exists():
        reflection_file.write_text(
            render_booster_reflection_template(booster), encoding="utf-8"
        )

    starter_file = train_dir / "starter-files.md"
    if force or not starter_file.exists():
        starter_lines = [
            "# 建议起手文件",
            "",
            "下面这些不是硬性要求，但很适合你把训练落成代码：",
            "",
        ]
        starter_lines.extend([f"- {item}" for item in booster["starter_files"]])
        starter_lines.append("")
        starter_file.write_text("\n".join(starter_lines), encoding="utf-8")

    submission_dir = train_dir / "submission"
    submission_dir.mkdir(parents=True, exist_ok=True)
    placeholder = submission_dir / "PLACE_YOUR_WORK_HERE.txt"
    if force or not placeholder.exists():
        placeholder.write_text(
            "把这个补强模块的代码、配置、文档、截图放在这里。\n",
            encoding="utf-8",
        )


def export_project_course_material(project: dict[str, Any], force: bool = False) -> None:
    doc_file = project_course_doc_path(project)
    doc_file.parent.mkdir(parents=True, exist_ok=True)
    if force or not doc_file.exists():
        doc_file.write_text(render_project_course_markdown(project), encoding="utf-8")

    train_dir = project_training_path(project)
    train_dir.mkdir(parents=True, exist_ok=True)

    task_file = train_dir / "TASK.md"
    if force or not task_file.exists():
        task_file.write_text(render_project_task_markdown(project), encoding="utf-8")

    reflection_file = train_dir / "reflection.md"
    if force or not reflection_file.exists():
        reflection_file.write_text(
            render_project_reflection_template(project), encoding="utf-8"
        )

    starter_file = train_dir / "starter-files.md"
    if force or not starter_file.exists():
        starter_lines = ["# 建议起手文件", ""]
        starter_lines.extend([f"- {item}" for item in project["starter_files"]])
        starter_lines.append("")
        starter_file.write_text("\n".join(starter_lines), encoding="utf-8")

    submission_dir = train_dir / "submission"
    submission_dir.mkdir(parents=True, exist_ok=True)
    placeholder = submission_dir / "PLACE_YOUR_WORK_HERE.txt"
    if force or not placeholder.exists():
        placeholder.write_text(
            "把这个项目课程的路线图、代码、文档、架构图和截图放在这里。\n",
            encoding="utf-8",
        )


def export_all(force: bool = False) -> None:
    for lesson in CURRICULUM:
        export_lesson_material(lesson, force=force)
    for booster in BOOSTERS:
        export_booster_material(booster, force=force)
    for name in available_project_names():
        export_project_course_material(get_project_course(name), force=force)


def ensure_day_material(day: int) -> dict[str, Any]:
    lesson = get_lesson(day)
    export_lesson_material(lesson, force=False)
    return lesson


def next_day(progress: dict[str, list[int]]) -> int | None:
    completed = set(progress["completed_days"])
    for day in range(1, TOTAL_DAYS + 1):
        if day not in completed:
            return day
    return None


def print_lesson(lesson: dict[str, Any]) -> None:
    print(f"Day {lesson['day']:02d} | 第 {lesson['week']} 周 | {lesson['title']}")
    print(f"目标: {lesson['goal']}")
    print(f"建议时长: {lesson['duration']}")
    print(f"项目聚焦: {lesson['project_focus']}")
    print(f"学习材料: {lesson_path(lesson)}")
    print(f"训练目录: {training_path(lesson)}")
    print("")
    print("核心理论:")
    for item in lesson["theory"]:
        print(f"- {item}")
    print("")
    print("学习动作:")
    for item in lesson["learn"]:
        print(f"- {item}")
    print("")
    print("实操任务:")
    for item in lesson["practice"]:
        print(f"- {item}")
    print("")
    print("今日交付物:")
    print(f"- {lesson['deliverable']}")
    if lesson.get("starter_files"):
        print("")
        print("建议起手文件:")
        for item in lesson["starter_files"]:
            print(f"- {item}")
    if lesson.get("support_note"):
        print("")
        print("卡住时先这样做:")
        print(f"- {lesson['support_note']}")
    print("")
    print("知识记忆:")
    for item in lesson["memory"]:
        print(f"- {item}")
    print("")
    print("复盘问题:")
    for item in lesson["review"]:
        print(f"- {item}")


def command_status() -> None:
    progress = load_progress()
    completed = progress["completed_days"]
    ratio = f"{len(completed)}/{TOTAL_DAYS}"
    print(f"当前进度: {ratio}")
    if completed:
        print(f"已完成: {', '.join(f'Day {day:02d}' for day in completed)}")
    else:
        print("已完成: 暂无")
    day = next_day(progress)
    if day is None:
        print("你已经完成全部 56 天训练。")
        return
    lesson = ensure_day_material(day)
    print("")
    print(f"下一天: Day {day:02d} - {lesson['title']}")
    print(f"学习材料: {lesson_path(lesson)}")
    print(f"训练目录: {training_path(lesson)}")
    print("建议命令: python study_coach.py today")


def command_today() -> None:
    progress = load_progress()
    day = next_day(progress)
    if day is None:
        print("你已经完成全部 56 天训练。")
        return
    lesson = ensure_day_material(day)
    print_lesson(lesson)


def command_show(day: int) -> None:
    lesson = ensure_day_material(day)
    print_lesson(lesson)


def command_week(week: int) -> None:
    if week < 1 or week > 8:
        raise ValueError("周次必须在 1 到 8 之间。")
    progress = load_progress()
    completed = set(progress["completed_days"])
    print(f"第 {week} 周安排:")
    for lesson in CURRICULUM:
        if lesson["week"] != week:
            continue
        ensure_day_material(lesson["day"])
        marker = "已完成" if lesson["day"] in completed else "未完成"
        print(f"- Day {lesson['day']:02d} [{marker}] {lesson['title']}")
        print(f"  训练目录: {training_path(lesson)}")


def command_done(day: int) -> None:
    get_lesson(day)
    progress = load_progress()
    expected_day = next_day(progress)
    if expected_day is not None and day > expected_day:
        print(f"当前应先完成 Day {expected_day:02d}，暂不建议跳过前面直接标记 Day {day:02d}。")
        print("如果你确实已经完成前面的内容，请先逐天补标，或直接让我来检查后再继续。")
        return
    completed = set(progress["completed_days"])
    completed.add(day)
    progress["completed_days"] = sorted(completed)
    save_progress(progress)
    print(f"已标记 Day {day:02d} 完成。")


def command_undo(day: int) -> None:
    get_lesson(day)
    progress = load_progress()
    completed = set(progress["completed_days"])
    completed.discard(day)
    progress["completed_days"] = sorted(completed)
    save_progress(progress)
    print(f"已取消 Day {day:02d} 的完成标记。")


def command_prep(day: int) -> None:
    lesson = ensure_day_material(day)
    print(f"Day {day:02d} 训练目录已准备好:")
    print(training_path(lesson))
    print("请在该目录下查看 TASK.md，并把你的实际产出放进 submission/。")


def command_topics() -> None:
    print("可用面试主题:")
    for topic in INTERVIEW_TOPICS:
        print(f"- {topic}")


def command_boosters() -> None:
    print("可用补强模块:")
    for booster in BOOSTERS:
        export_booster_material(booster, force=False)
        print(f"- {booster['name']}: {booster['title']}")
        print(f"  建议插入时间: {booster['insert_after']}")
        print(f"  文档路径: {booster_doc_path(booster)}")
        print(f"  训练目录: {booster_training_path(booster)}")


def command_booster(name: str) -> None:
    booster = get_booster(name)
    export_booster_material(booster, force=False)
    print(f"{booster['title']}")
    print(f"模块名: {booster['name']}")
    print(f"目标: {booster['goal']}")
    print(f"建议插入时间: {booster['insert_after']}")
    print(f"文档路径: {booster_doc_path(booster)}")
    print(f"训练目录: {booster_training_path(booster)}")
    print("")
    print("为什么要补:")
    for item in booster["why"]:
        print(f"- {item}")
    print("")
    print("核心理论:")
    for item in booster["theory"]:
        print(f"- {item}")
    print("")
    print("实操任务:")
    for item in booster["practice"]:
        print(f"- {item}")
    print("")
    print("交付物:")
    print(f"- {booster['deliverable']}")


def command_projects() -> None:
    print("可用项目课程:")
    for name in available_project_names():
        project = get_project_course(name)
        export_project_course_material(project, force=False)
        print(f"- {project['name']}: {project['blueprint_title']}")
        print(f"  项目蓝图: {project['blueprint_path']}")
        print(f"  课程文档: {project_course_doc_path(project)}")
        print(f"  训练目录: {project_training_path(project)}")


def command_project(name: str) -> None:
    project = get_project_course(name)
    export_project_course_material(project, force=False)
    print(project["title"])
    print(f"项目名: {project['name']}")
    print(f"对应蓝图: {project['blueprint_path']}")
    print(f"课程文档: {project_course_doc_path(project)}")
    print(f"训练目录: {project_training_path(project)}")
    print(f"目标: {project['goal']}")
    print(f"建议开始时间: {project['insert_after']}")
    print("")
    print("阶段推进:")
    for item in project["stages"]:
        print(f"- {item}")
    print("")
    print("建议起手文件:")
    for item in project["starter_files"]:
        print(f"- {item}")


def command_interview(topic: str, count: int) -> None:
    if topic == "all":
        questions = INTERVIEW_BANK
    else:
        questions = [item for item in INTERVIEW_BANK if item["topic"] == topic]
        if not questions:
            raise ValueError(f"没有找到主题 `{topic}`，可先运行 `python study_coach.py topics`。")
    chosen = questions[:count]
    print(f"面试训练主题: {topic}")
    print(f"题目数量: {len(chosen)}")
    print("")
    for index, item in enumerate(chosen, start=1):
        print(f"{index}. {item['question']}")
        for point in item["key_points"]:
            print(f"   - {point}")
        print("")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="AI Agent 求职学习驾驶舱")
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("status")
    subparsers.add_parser("today")
    subparsers.add_parser("topics")
    subparsers.add_parser("boosters")
    subparsers.add_parser("projects")
    export_parser = subparsers.add_parser("export")
    export_parser.add_argument("--force", action="store_true")

    show_parser = subparsers.add_parser("show")
    show_parser.add_argument("day", type=int)

    week_parser = subparsers.add_parser("week")
    week_parser.add_argument("week", type=int)

    done_parser = subparsers.add_parser("done")
    done_parser.add_argument("day", type=int)

    undo_parser = subparsers.add_parser("undo")
    undo_parser.add_argument("day", type=int)

    prep_parser = subparsers.add_parser("prep")
    prep_parser.add_argument("day", type=int)

    interview_parser = subparsers.add_parser("interview")
    interview_parser.add_argument("topic", nargs="?", default="all")
    interview_parser.add_argument("--count", type=int, default=5)

    booster_parser = subparsers.add_parser("booster")
    booster_parser.add_argument("name")

    project_parser = subparsers.add_parser("project")
    project_parser.add_argument("name")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    try:
        if args.command in (None, "status"):
            command_status()
        elif args.command == "today":
            command_today()
        elif args.command == "show":
            command_show(args.day)
        elif args.command == "week":
            command_week(args.week)
        elif args.command == "done":
            command_done(args.day)
        elif args.command == "undo":
            command_undo(args.day)
        elif args.command == "prep":
            command_prep(args.day)
        elif args.command == "topics":
            command_topics()
        elif args.command == "boosters":
            command_boosters()
        elif args.command == "projects":
            command_projects()
        elif args.command == "interview":
            command_interview(args.topic, args.count)
        elif args.command == "booster":
            command_booster(args.name)
        elif args.command == "project":
            command_project(args.name)
        elif args.command == "export":
            export_all(force=args.force)
            if args.force:
                print("已强制重导全部学习材料和训练目录。")
            else:
                print("已导出全部学习材料和训练目录。已存在的学习材料和 TASK 不会被覆盖。")
        else:
            parser.print_help()
    except ValueError as error:
        print(f"输入错误: {error}")


if __name__ == "__main__":
    main()
