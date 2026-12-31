"""The tests that exist today. They pass on the code as shipped."""

from datetime import date
from decimal import Decimal

from dispute_queue.models import Item
from dispute_queue.portal import FakePortal
from dispute_queue.service import run_batch

TODAY = date(2026, 12, 4)
SCRAPE_STATUS = {"NG-01": date(2026, 12, 3)}


def make_item(item_id="T-1", account_id="NG-01", amount="100.00"):
    return Item(item_id, account_id, "0000001", Decimal(amount), date(2026, 11, 20))


def test_files_item_for_enabled_account():
    item = make_item()
    portal = FakePortal()
    outcomes = run_batch([item], {"NG-01": {"enabled": True}}, portal, TODAY, SCRAPE_STATUS)
    assert [o.outcome for o in outcomes] == ["FILED"]
    assert item.status == "FILED" and len(portal.disputes) == 1


def test_skips_item_for_disabled_account():
    item = make_item()
    portal = FakePortal()
    outcomes = run_batch([item], {"NG-01": {"enabled": False}}, portal, TODAY)
    assert [o.outcome for o in outcomes] == ["SKIPPED_ACCOUNT_OFF"]
    assert portal.disputes == []


def test_timeout_before_accept_is_retried_later():
    item = make_item()
    portal = FakePortal(timeout_before={"T-1"})
    outcomes = run_batch([item], {"NG-01": {"enabled": True}}, portal, TODAY, SCRAPE_STATUS)
    assert [o.outcome for o in outcomes] == ["RETRY_LATER"]
    assert item.status == "IDENTIFIED"
