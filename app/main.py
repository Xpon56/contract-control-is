"""Консольный интерфейс системы контроля исполнения договоров."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.control import build_report, is_overdue, stage_progress
from app.storage import load_contracts


def print_list(contracts: list[dict]) -> None:
    """Печатает реестр договоров."""
    for item in contracts:
        progress = int(stage_progress(item) * 100)
        print(
            f"{item['number']}: {item['counterparty']} | "
            f"{item['status']} | срок {item['deadline']} | этапы {progress}%"
        )


def print_overdue(contracts: list[dict]) -> None:
    """Печатает просроченные договоры."""
    found = [item for item in contracts if is_overdue(item)]
    if not found:
        print("Просроченных договоров нет")
        return
    for item in found:
        print(
            f"{item['number']}: {item['subject']} | "
            f"ответственный {item['responsible']}"
        )


def print_report(contracts: list[dict]) -> None:
    """Печатает сводный отчёт."""
    report = build_report(contracts)
    print(f"Всего договоров: {report['total']}")
    print(f"Просрочено: {report['overdue']}")
    for status, count in report["by_status"].items():
        print(f"{status}: {count}")


def main() -> None:
    """Точка входа приложения."""
    command = sys.argv[1] if len(sys.argv) > 1 else "list"
    contracts = load_contracts()
    if command == "list":
        print_list(contracts)
    elif command == "overdue":
        print_overdue(contracts)
    elif command == "report":
        print_report(contracts)
    else:
        raise SystemExit("Используйте команды: list, overdue, report")


if __name__ == "__main__":
    main()
