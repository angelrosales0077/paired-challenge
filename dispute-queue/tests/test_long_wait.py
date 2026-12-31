"""Long waits: items that have been sitting for too long are not filed.

The brief asks for this rule but leaves three things open: how many days, the name of the outcome,
and how it ranks against the other rules. These are our own decisions: more than 30 days since the
item was identified, HELD_TOO_OLD, and after account off but before stale data.
"""

from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

import pytest

from dispute_queue.loaders import load_accounts, load_items_csv, load_scrape_status
from dispute_queue.models import Item
from dispute_queue.portal import FakePortal
from dispute_queue.service import run_batch

DATA = Path(__file__).resolve().parent.parent / "data"
NIGHT_1, NIGHT_2 = date(2026, 12, 3), date(2026, 12, 4)
ACCOUNT_ON, ACCOUNT_OFF = {"NG-01": {"enabled": True}}, {"NG-01": {"enabled": False}}
FRESH, NO_RECORD = {"NG-01": date(2026, 12, 2)}, {}


def make_item(days_waiting):
    identified_on = NIGHT_1 - timedelta(days=days_waiting)
    return Item("T-1", "NG-01", "0000001", Decimal("100.00"), identified_on)


@pytest.mark.parametrize("days, expected", [(30, "FILED"), (31, "HELD_TOO_OLD")])
def test_item_is_too_old_after_thirty_days(days, expected):
    outcomes = run_batch([make_item(days)], ACCOUNT_ON, FakePortal(), NIGHT_1, FRESH)
    assert [o.outcome for o in outcomes] == [expected]


def test_item_that_waited_too_long_is_reported_every_night_and_never_filed():
    item, portal = make_item(days_waiting=63), FakePortal()
    first = run_batch([item], ACCOUNT_ON, portal, NIGHT_1, FRESH)
    second = run_batch([item], ACCOUNT_ON, portal, NIGHT_2, FRESH)
    assert [o.outcome for o in first + second] == ["HELD_TOO_OLD", "HELD_TOO_OLD"]
    assert portal.disputes == []
    assert item.status == "IDENTIFIED"


@pytest.mark.parametrize(
    "accounts, expected",
    [(ACCOUNT_OFF, "SKIPPED_ACCOUNT_OFF"), (ACCOUNT_ON, "HELD_TOO_OLD")],
    ids=["account off", "account on"],
)
def test_reason_shown_when_the_data_is_stale_too(accounts, expected):
    outcomes = run_batch([make_item(days_waiting=63)], accounts, FakePortal(), NIGHT_1, NO_RECORD)
    assert [o.outcome for o in outcomes] == [expected]


@pytest.mark.parametrize("item_id", ["F-2002", "F-2011"])
def test_sample_item_that_waited_too_long_is_held(item_id):
    """On 3 December F-2002 had waited 63 days and F-2011 had waited 44."""
    items = load_items_csv(DATA / "items_fernhill.csv")
    accounts = load_accounts(DATA / "accounts.json")
    scrape_status = load_scrape_status(DATA / "scrape_status.json")
    portal = FakePortal()
    outcomes = run_batch(items, accounts, portal, NIGHT_1, scrape_status)
    assert [o.outcome for o in outcomes if o.item_id == item_id] == ["HELD_TOO_OLD"]
    assert portal.find_disputes(item_id) == []
