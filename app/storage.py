"""Загрузка и сохранение реестра договоров."""

from __future__ import annotations

import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "contracts.json"


def load_contracts() -> list[dict]:
    """Возвращает список договоров из JSON-файла."""
    with DATA_FILE.open(encoding="utf-8") as file:
        return json.load(file)


def save_contracts(contracts: list[dict]) -> None:
    """Сохраняет список договоров в JSON-файл."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(contracts, file, ensure_ascii=False, indent=2)
