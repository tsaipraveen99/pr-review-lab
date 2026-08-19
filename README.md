# expensetrack

A tiny expense tracker CLI: record expenses, get category and monthly reports.

```bash
python -m expensetrack.cli add 12.50 food --note "lunch"
python -m expensetrack.cli report
```

This repository doubles as a live evaluation ground for the
[pr-reviewer](https://github.com/tsaipraveen99/pr-reviewer) GitHub App:
pull requests here are staged scenarios that test intent-vs-execution review.

## Data format

Expenses are stored as a JSON list in `expenses.json`, one object per entry
with `amount_cents`, `category`, `day` (ISO date), and an optional `note`.
