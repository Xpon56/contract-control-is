"""Правила контроля исполнения договоров."""

from __future__ import annotations

from datetime import date


def is_overdue(contract: dict, today: date | None = None) -> bool:
    """Проверяет, просрочен ли договор на указанную дату."""
    current = today or date.today()
    deadline = date.fromisoformat(contract["deadline"])
    return contract["status"] != "исполнен" and deadline < current


def stage_progress(contract: dict) -> float:
    """Возвращает долю выполненных этапов договора."""
    stages = contract.get("stages", [])
    if not stages:
        return 0.0
    done = sum(1 for stage in stages if stage.get("done"))
    return done / len(stages)


def build_report(contracts: list[dict], today: date | None = None) -> dict:
    """Формирует сводку по статусам и просрочкам."""
    current = today or date.today()
    overdue = [item for item in contracts if is_overdue(item, current)]
    by_status: dict[str, int] = {}
    for item in contracts:
        by_status[item["status"]] = by_status.get(item["status"], 0) + 1
    return {
        "total": len(contracts),
        "overdue": len(overdue),
        "by_status": by_status,
        "overdue_numbers": [item["number"] for item in overdue],
    }
