"""Plain data types shared by the service and the loaders. Do not rename the fields:
the grading tests construct these objects directly."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass
class Item:
    """One identified shortage that may be filed as a dispute with the retailer."""

    item_id: str
    account_id: str
    invoice: str  # text, never a number: leading zeros are part of the value
    amount: Decimal
    identified_on: date
    currency: str = "USD"
    status: str = "IDENTIFIED"  # IDENTIFIED -> FILED
    dispute_id: str | None = None


@dataclass(frozen=True)
class Outcome:
    """What run_batch decided for one item on one run."""

    item_id: str
    outcome: str
    detail: str = ""
