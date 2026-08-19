"""Command-line interface: add expenses and print reports."""

import argparse
from datetime import date
from pathlib import Path

from expensetrack.models import Expense
from expensetrack.report import format_report
from expensetrack.storage import add_expense

DEFAULT_STORE = Path("expenses.json")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="expensetrack")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="record an expense")
    add.add_argument("amount", type=float, help="amount in dollars (must be positive)")
    add.add_argument("category")
    add.add_argument("--note", default="")

    sub.add_parser("report", help="print spending by category")

    args = parser.parse_args(argv)
    if args.command == "add":
        add_expense(DEFAULT_STORE, Expense(
            amount_cents=round(args.amount * 100), category=args.category,
            day=date.today(), note=args.note))
        print("recorded.")
    else:
        print(format_report(DEFAULT_STORE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
