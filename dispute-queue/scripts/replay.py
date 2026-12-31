"""Replay two nights on the sample data, the way operations saw them.

    python scripts/replay.py

Night 1 is 2026-12-03, night 2 is 2026-12-04, same item list both nights (the list is the state).
On night 1 the portal times out for two items: F-2003 (filing accepted, then the call timed out)
and F-2012 (the request never landed).  It prints what each night did and how many disputes the
portal ends up holding per item.
"""

from __future__ import annotations

import sys
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from dispute_queue.loaders import load_accounts, load_items_csv, load_scrape_status  # noqa: E402
from dispute_queue.portal import FakePortal  # noqa: E402
from dispute_queue.service import run_batch  # noqa: E402


def show(title, outcomes):
    print(f"\n{title}")
    for o in outcomes:
        print(f"  {o.item_id:8} {o.outcome:22} {o.detail}")


def main() -> None:
    items = load_items_csv(ROOT / "data" / "items_fernhill.csv")
    accounts = load_accounts(ROOT / "data" / "accounts.json")
    scrape = load_scrape_status(ROOT / "data" / "scrape_status.json")

    portal = FakePortal(timeout_after={"F-2003"}, timeout_before={"F-2012"})
    show("Night 1 (2026-12-03)", run_batch(items, accounts, portal, date(2026, 12, 3), scrape))
    show("Night 2 (2026-12-04)", run_batch(items, accounts, portal, date(2026, 12, 4), scrape))

    print("\nDisputes held by the portal, per item:")
    for item_id, n in sorted(Counter(i for _, i, _ in portal.disputes).items()):
        print(f"  {item_id:8} {n}{'   <-- duplicate' if n > 1 else ''}")


if __name__ == "__main__":
    main()
