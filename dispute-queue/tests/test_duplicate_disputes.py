"""Report B: the portal ended up with two disputes for F-2003.

The rule in the brief: an item the portal already holds must never be filed again, even if a
previous run lost track of it. When a call times out, the call alone does not say whether the
filing was accepted.
"""

from datetime import date
from decimal import Decimal

from dispute_queue.models import Item
from dispute_queue.portal import FakePortal
from dispute_queue.service import run_batch

NIGHT_1, NIGHT_2 = date(2026, 12, 3), date(2026, 12, 4)
ACCOUNTS = {"NG-01": {"enabled": True}}
# Recent on both nights, so that the stale-data rule never hides what these tests check.
SCRAPE_STATUS = {"NG-01": date(2026, 12, 2)}


def make_item():
    return Item("T-1", "NG-01", "0000001", Decimal("100.00"), date(2026, 12, 1))


def test_filing_accepted_before_a_timeout_is_not_repeated_the_next_night():
    item = make_item()
    portal = FakePortal(timeout_after={"T-1"})
    run_batch([item], ACCOUNTS, portal, NIGHT_1, SCRAPE_STATUS)
    run_batch([item], ACCOUNTS, portal, NIGHT_2, SCRAPE_STATUS)
    assert len(portal.find_disputes("T-1")) == 1


def test_item_that_a_previous_run_lost_track_of_is_not_filed_again():
    item = make_item()
    portal = FakePortal()
    portal.file_dispute(item.item_id, item.amount)  # a previous run; the item still says IDENTIFIED
    run_batch([item], ACCOUNTS, portal, NIGHT_1, SCRAPE_STATUS)
    assert len(portal.find_disputes("T-1")) == 1


def test_item_the_portal_already_holds_is_reported_with_its_existing_dispute():
    """The brief does not say what to report in this case. This is our own decision: FILED, with
    the dispute number the portal already has."""
    item = make_item()
    portal = FakePortal()
    existing = portal.file_dispute(item.item_id, item.amount)
    outcomes = run_batch([item], ACCOUNTS, portal, NIGHT_1, SCRAPE_STATUS)
    assert [(o.outcome, o.detail) for o in outcomes] == [("FILED", existing)]
    assert (item.status, item.dispute_id) == ("FILED", existing)


def test_request_that_never_reached_the_portal_is_filed_once_the_next_night():
    """Passes before and after the fix, on purpose. It stops a fix that takes every timeout as
    filed, which would lose items such as F-2012."""
    item = make_item()
    portal = FakePortal(timeout_before={"T-1"})
    run_batch([item], ACCOUNTS, portal, NIGHT_1, SCRAPE_STATUS)
    run_batch([item], ACCOUNTS, portal, NIGHT_2, SCRAPE_STATUS)
    assert len(portal.find_disputes("T-1")) == 1
    assert item.status == "FILED"
