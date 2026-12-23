"""Проверки правил контроля исполнения договоров."""

from datetime import date

from app.control import build_report, is_overdue, stage_progress


def test_overdue_contract() -> None:
    contract = {"deadline": "2026-12-01", "status": "исполняется"}
    assert is_overdue(contract, date(2026, 12, 23))


def test_completed_contract_is_not_overdue() -> None:
    contract = {"deadline": "2026-10-01", "status": "исполнен"}
    assert not is_overdue(contract, date(2026, 12, 23))


def test_stage_progress() -> None:
    contract = {"stages": [{"done": True}, {"done": False}]}
    assert stage_progress(contract) == 0.5


def test_report_counts() -> None:
    contracts = [
        {"deadline": "2026-12-01", "status": "просрочен", "number": "Д-1"},
        {"deadline": "2027-01-01", "status": "исполняется", "number": "Д-2"},
    ]
    report = build_report(contracts, date(2026, 12, 23))
    assert report["total"] == 2
    assert report["overdue"] == 1
