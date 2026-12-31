"""Stale data: items are not filed when the data for their account is out of date.

The rule in the brief: hold the item if the account's last scrape is older than "about a week", or
if there is no scrape record for the account. Account off beats stale data. Held items stay
IDENTIFIED and are considered again on the next run.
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


def make_item():
    return Item("T-1", "NG-01", "0000001", Decimal("100.00"), date(2026, 12, 1))


def run_one_item(scrape_status, enabled=True):
    item, portal = make_item(), FakePortal()
    outcomes = run_batch([item], {"NG-01": {"enabled": enabled}}, portal, NIGHT_1, scrape_status)
    return item, portal, [o.outcome for o in outcomes]


@pytest.mark.parametrize("scrape_status", [None, {}], ids=["no scrape data", "account not in it"])
def test_item_is_held_when_its_account_has_no_scrape_record(scrape_status):
    item, portal, outcomes = run_one_item(scrape_status)
    assert outcomes == ["HELD_DATA_STALE"]
    assert portal.disputes == []
    assert item.status == "IDENTIFIED"


@pytest.mark.parametrize("days, expected", [(7, "FILED"), (8, "HELD_DATA_STALE")])
def test_data_is_out_of_date_after_seven_days(days, expected):
    """The brief says "about a week" and gives no exact number. Seven is our own decision."""
    _, _, outcomes = run_one_item({"NG-01": NIGHT_1 - timedelta(days=days)})
    assert outcomes == [expected]


def test_account_off_beats_stale_data():
    """Passes before and after the change, on purpose. It stops the two checks from being swapped."""
    _, portal, outcomes = run_one_item({}, enabled=False)
    assert outcomes == ["SKIPPED_ACCOUNT_OFF"]
    assert portal.disputes == []


def test_held_item_is_filed_on_the_next_run_if_its_account_has_fresh_data():
    item, portal, accounts = make_item(), FakePortal(), {"NG-01": {"enabled": True}}
    a_month_old, fresh = {"NG-01": date(2026, 11, 3)}, {"NG-01": NIGHT_2}
    first = run_batch([item], accounts, portal, NIGHT_1, a_month_old)
    second = run_batch([item], accounts, portal, NIGHT_2, fresh)
    assert [o.outcome for o in first + second] == ["HELD_DATA_STALE", "FILED"]
    assert len(portal.disputes) == 1


@pytest.mark.parametrize("item_id", ["F-2003", "F-2004", "F-2012"])
def test_sample_item_of_an_account_with_old_data_is_held(item_id):
    """On 3 December the data for NG-02 (F-2003 and F-2012) was 8 days old, and the data for NG-03
    (F-2004) was 11."""
    items = load_items_csv(DATA / "items_fernhill.csv")
    accounts = load_accounts(DATA / "accounts.json")
    scrape_status = load_scrape_status(DATA / "scrape_status.json")
    portal = FakePortal()
    outcomes = run_batch(items, accounts, portal, NIGHT_1, scrape_status)
    assert [o.outcome for o in outcomes if o.item_id == item_id] == ["HELD_DATA_STALE"]
    assert portal.find_disputes(item_id) == []
