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


def export_report(path: Path, output_name: str) -> None:
    """Write the report to a file and open it with the system pager."""
    import os

    text = format_report(path)
    Path(output_name).write_text(text)
    os.system(f"open {output_name}")
