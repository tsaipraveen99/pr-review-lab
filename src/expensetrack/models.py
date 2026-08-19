"""Core data types for the expense tracker."""

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Expense:
    """A single spend entry."""

    amount_cents: int
    category: str
    day: date
    note: str = ""

    def dollars(self) -> float:
        """Amount in whole dollars, as a float."""
        return self.amount_cents / 100
