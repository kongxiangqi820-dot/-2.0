from __future__ import annotations

from typing import Any


def lesson(
    *,
    day: int,
    week: int,
    title: str,
    goal: str,
    theory: list[str],
    learn: list[str],
    practice: list[str],
    deliverable: str,
    review: list[str],
    memory: list[str],
    project_focus: str,
    duration: str = "3-4 小时",
) -> dict[str, Any]:
    return {
        "day": day,
        "week": week,
        "title": title,
        "goal": goal,
        "theory": theory,
        "learn": learn,
        "practice": practice,
        "deliverable": deliverable,
        "review": review,
        "memory": memory,
        "project_focus": project_focus,
        "duration": duration,
    }
