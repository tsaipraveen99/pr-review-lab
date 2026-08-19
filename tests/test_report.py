from datetime import date
from pathlib import Path

from expensetrack.models import Expense
from expensetrack.report import monthly_total, top_category, total_by_category
from expensetrack.storage import save_expenses


def sample(path: Path) -> None:
    save_expenses(path, [
        Expense(1250, "food", date(2026, 8, 1)),
        Expense(800, "food", date(2026, 8, 3)),
        Expense(4000, "rent", date(2026, 7, 1)),
    ])


def test_total_by_category(tmp_path):
    store = tmp_path / "e.json"
    sample(store)
    assert total_by_category(store) == {"food": 2050, "rent": 4000}


def test_monthly_total(tmp_path):
    store = tmp_path / "e.json"
    sample(store)
    assert monthly_total(store, 2026, 8) == 2050


def test_top_category(tmp_path):
    store = tmp_path / "e.json"
    sample(store)
    assert top_category(store) == "rent"


def test_top_category_empty(tmp_path):
    assert top_category(tmp_path / "missing.json") is None
