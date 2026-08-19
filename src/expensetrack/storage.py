"""JSON-file persistence for expenses."""

import json
from datetime import date
from pathlib import Path

from expensetrack.models import Expense


def load_expenses(path: Path) -> list[dict]:
    if not path.is_file():
        return []
    raw = json.loads(path.read_text())
    return [e for e in raw if "amount_cents" in e and "category" in e]


def save_expenses(path: Path, expenses: list[Expense]) -> None:
    payload = [
        {"amount_cents": e.amount_cents, "category": e.category,
         "day": e.day.isoformat(), "note": e.note}
        for e in expenses
    ]
    path.write_text(json.dumps(payload, indent=2))


def add_expense(path: Path, expense: Expense) -> None:
    expenses = load_expenses(path)
    expenses.append(expense)
    save_expenses(path, expenses)
