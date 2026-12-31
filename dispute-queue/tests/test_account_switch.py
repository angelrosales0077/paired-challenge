"""Report A: account NG-07 was switched off and the service still filed its items.

The rule in the brief: an account files only if its `enabled` value is the boolean true, or the
text "true" in any capitalisation. Anything else is off.
"""

from datetime import date
from decimal import Decimal
from pathlib import Path

import pytest

from dispute_queue.loaders import load_accounts, load_items_csv, load_scrape_status
from dispute_queue.models import Item
from dispute_queue.portal import FakePortal
from dispute_queue.service import run_batch

DATA = Path(__file__).resolve().parent.parent / "data"
NIGHT = date(2026, 12, 3)


def run_one_item(accounts):
    """Run one item whose account was scraped the day before, so that only the switch decides."""
    item = Item("T-1", "NG-01", "0000001", Decimal("100.00"), date(2026, 12, 1))
    portal = FakePortal()
    outcomes = run_batch([item], accounts, portal, NIGHT, {"NG-01": date(2026, 12, 2)})
    return item, portal, [o.outcome for o in outcomes]


@pytest.mark.parametrize("value", ["false", "False", "off", "no", "0", "yes", " true ", 1])
def test_any_value_other_than_true_is_off(value):
    item, portal, outcomes = run_one_item({"NG-01": {"enabled": value}})
    assert outcomes == ["SKIPPED_ACCOUNT_OFF"]
    assert portal.disputes == []
    assert item.status == "IDENTIFIED"


@pytest.mark.parametrize("accounts", [{}, {"NG-01": {}}], ids=["no account", "no enabled value"])
def test_account_with_nothing_recorded_is_off(accounts):
    item, portal, outcomes = run_one_item(accounts)
    assert outcomes == ["SKIPPED_ACCOUNT_OFF"]
    assert portal.disputes == []
    assert item.status == "IDENTIFIED"


@pytest.mark.parametrize("item_id", ["F-2005", "F-2006", "F-2007", "F-2008"])
def test_sample_item_of_an_account_that_is_off_is_not_filed(item_id):
    """Operations reported the first three. F-2008 was filed too and nobody reported it: its
    account, NG-09, is not in accounts.json."""
    items = load_items_csv(DATA / "items_fernhill.csv")
    accounts = load_accounts(DATA / "accounts.json")
    scrape_status = load_scrape_status(DATA / "scrape_status.json")
    portal = FakePortal()
    outcomes = run_batch(items, accounts, portal, NIGHT, scrape_status)
    assert [o.outcome for o in outcomes if o.item_id == item_id] == ["SKIPPED_ACCOUNT_OFF"]
    assert portal.find_disputes(item_id) == []


@pytest.mark.parametrize("value", [True, "true", "True", "TRUE"])
def test_true_in_any_capitalisation_files(value):
    """Passes before and after the fix, on purpose. It stops a fix that is too strict from
    switching off accounts such as NG-02, whose value is the text "true"."""
    item, portal, outcomes = run_one_item({"NG-01": {"enabled": value}})
    assert outcomes == ["FILED"]
    assert portal.find_disputes("T-1") == [item.dispute_id]
