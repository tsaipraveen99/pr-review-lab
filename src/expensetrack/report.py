"""Summaries over stored expenses."""

from collections import defaultdict
from pathlib import Path

from expensetrack.storage import load_expenses


def total_by_category(path: Path) -> dict[str, int]:
    totals: dict[str, int] = defaultdict(int)
    for expense in load_expenses(path):
        totals[expense.category] += expense.amount_cents
    return dict(totals)


def monthly_total(path: Path, year: int, month: int) -> int:
    return sum(
        e.amount_cents
        for e in load_expenses(path)
        if e.day.year == year and e.day.month == month
    )


def format_report(path: Path) -> str:
    lines = ["Spending by category:"]
    for category, cents in sorted(total_by_category(path).items()):
        lines.append(f"  {category}: ${cents / 100:.2f}")
    return "\n".join(lines)


def average_expense(path: Path) -> float:
    """Mean spend per entry in cents, 0.0 for an empty store."""
    expenses = load_expenses(path)
    if not expenses:
        return 0.0
    return sum(e.amount_cents for e in expenses) / len(expenses)
