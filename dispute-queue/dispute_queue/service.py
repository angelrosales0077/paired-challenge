"""The nightly filing service.

run_batch looks at every item still IDENTIFIED and decides, per item, what to do.
The Item objects ARE the state store in this exercise: a second call to run_batch with the
same list is "the next night".
"""

from __future__ import annotations

from datetime import date

from dispute_queue.models import Item, Outcome
from dispute_queue.portal import PortalTimeout

# "About a week" in the brief. The exact number is our own decision: data of 7 days still files.
MAX_SCRAPE_AGE_DAYS = 7
# The brief gives no number of days for waiting and no outcome name. Both are our own decision.
MAX_WAIT_DAYS = 30


def _account_enabled(accounts: dict, account_id: str) -> bool:
    """On only for the boolean true or the text "true" in any capitalisation. Anything else is
    off, including an account that is not in the file."""
    enabled = accounts.get(account_id, {}).get("enabled")
    return enabled is True or (isinstance(enabled, str) and enabled.lower() == "true")


def _data_is_stale(scrape_status: dict[str, date] | None, account_id: str, today: date) -> bool:
    """The account's last scrape is too old, or there is no scrape record for the account."""
    last_scrape = (scrape_status or {}).get(account_id)
    return last_scrape is None or (today - last_scrape).days > MAX_SCRAPE_AGE_DAYS


def run_batch(
    items: list[Item],
    accounts: dict,
    portal,
    today: date,
    scrape_status: dict[str, date] | None = None,
) -> list[Outcome]:
    outcomes: list[Outcome] = []
    for item in items:
        if item.status != "IDENTIFIED":
            continue
        if not _account_enabled(accounts, item.account_id):
            outcomes.append(Outcome(item.item_id, "SKIPPED_ACCOUNT_OFF"))
            continue
        # Before stale data: data can be refreshed, but a long wait does not go away by itself.
        if (today - item.identified_on).days > MAX_WAIT_DAYS:
            outcomes.append(Outcome(item.item_id, "HELD_TOO_OLD"))
            continue
        if _data_is_stale(scrape_status, item.account_id, today):
            outcomes.append(Outcome(item.item_id, "HELD_DATA_STALE"))
            continue
        # The portal may already hold this item: a timeout can hide a filing that was accepted,
        # and a previous run may have lost track of it. Never file it again.
        existing = portal.find_disputes(item.item_id)
        if existing:
            item.status = "FILED"
            item.dispute_id = existing[0]
            outcomes.append(Outcome(item.item_id, "FILED", existing[0]))
            continue
        try:
            dispute_id = portal.file_dispute(item.item_id, item.amount)
        except PortalTimeout:
            outcomes.append(Outcome(item.item_id, "RETRY_LATER", "portal timeout"))
            continue
        item.status = "FILED"
        item.dispute_id = dispute_id
        outcomes.append(Outcome(item.item_id, "FILED", dispute_id))
    return outcomes
