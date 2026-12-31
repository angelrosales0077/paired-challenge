"""Readers for the files the service consumes."""

from __future__ import annotations

import csv
import json
from datetime import date
from decimal import Decimal
from pathlib import Path

from dispute_queue.models import Item


def load_accounts(path: str | Path) -> dict:
    """accounts.json: {account_id: {"enabled": ...}}, exactly as it sits on disk."""
    return json.loads(Path(path).read_text(encoding="utf-8"))


def load_scrape_status(path: str | Path) -> dict[str, date]:
    """scrape_status.json: {account_id: "YYYY-MM-DD"} -> {account_id: date}."""
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    return {account: date.fromisoformat(day) for account, day in raw.items()}


def load_items_csv(path: str | Path) -> list[Item]:
    """The Fernhill items export. Read as text so leading zeros survive."""
    items = []
    with open(path, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            items.append(
                Item(
                    item_id=row["item_id"],
                    account_id=row["account_id"],
                    invoice=row["invoice"],
                    amount=Decimal(row["amount"]),
                    identified_on=date.fromisoformat(row["identified_on"]),
                    currency=row["currency"],
                    status=row["status"],
                    dispute_id=row["dispute_id"] or None,
                )
            )
    return items
