# Test log

What the tests looked like when we received the repository, and every change we made since.

## As received

One file, `tests/test_service.py`, with 3 tests. All 3 pass on the original code. Commit `eb5af1c` holds the repository exactly as we received it.

| Test | What it checks |
|---|---|
| `test_files_item_for_enabled_account` | With the account on (`true`), the item is filed and the portal holds one dispute |
| `test_skips_item_for_disabled_account` | With the account off (`false`), the item is skipped and nothing reaches the portal |
| `test_timeout_before_accept_is_retried_later` | When the request never reaches the portal, the item is reported as `RETRY_LATER` and stays `IDENTIFIED` |

They miss both reported problems. None of them uses the text `"false"` or an account that is not in the file, none runs a second night, and none covers a timeout that happens after the portal accepted the filing.

<details>
<summary>The original file, word for word</summary>

```python
"""The tests that exist today. They pass on the code as shipped."""

from datetime import date
from decimal import Decimal

from dispute_queue.models import Item
from dispute_queue.portal import FakePortal
from dispute_queue.service import run_batch

TODAY = date(2026, 12, 4)


def make_item(item_id="T-1", account_id="NG-01", amount="100.00"):
    return Item(item_id, account_id, "0000001", Decimal(amount), date(2026, 11, 20))


def test_files_item_for_enabled_account():
    item = make_item()
    portal = FakePortal()
    outcomes = run_batch([item], {"NG-01": {"enabled": True}}, portal, TODAY)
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
    outcomes = run_batch([item], {"NG-01": {"enabled": True}}, portal, TODAY)
    assert [o.outcome for o in outcomes] == ["RETRY_LATER"]
    assert item.status == "IDENTIFIED"
```

</details>

## Changes

### 1. Tests for Report A and Report B (2026-12-31)

Commit `9f8d112`. Added two files and left `tests/test_service.py` untouched. `service.py` is not fixed yet, so 16 tests fail in the repository today.

**`tests/test_account_switch.py`, for Report A**

| Test | Rule in the brief | On the original code |
|---|---|---|
| `test_any_value_other_than_true_is_off` (8 values) | "Anything else is off" | 8 fail: the item is filed |
| `test_account_with_nothing_recorded_is_off` (account missing, value missing) | "Anything else is off" | 2 fail: the item is filed |
| `test_sample_item_of_an_account_that_is_off_is_not_filed` (F-2005 to F-2008) | Same rule, on the sample data. F-2008 is in no report | 4 fail: the item is filed |
| `test_true_in_any_capitalisation_files` (4 values) | "the text `"true"` in any capitalisation" | 4 pass |

**`tests/test_duplicate_disputes.py`, for Report B**

| Test | Rule in the brief | On the original code |
|---|---|---|
| `test_filing_accepted_before_a_timeout_is_not_repeated_the_next_night` | "must never be filed again" | Fails: 2 disputes |
| `test_item_that_a_previous_run_lost_track_of_is_not_filed_again` | "even if a previous run lost track of it" | Fails: 2 disputes |
| `test_request_that_never_reached_the_portal_is_filed_once_the_next_night` | No direct quote. It follows from the outcome name `RETRY_LATER` | Passes |

**Result on the original code: 16 failed, 8 passed.** The 8 are the 3 original tests and 5 new ones. Those 5 are not evidence that a fix works. They are there to catch a fix that goes too far, such as one that switches off NG-02 or one that loses F-2012.

We also ran the tests on separate copies of the code. A correct fix passes all 24. Each of these wrong fixes fails at least one:

| Wrong fix | Tests that fail |
|---|---|
| Switch off NG-07 by name | 11, F-2008 among them |
| Treat everything except `"false"` as on | 9 |
| Accept only the boolean `true` | 3 |
| Keep a missing account on | 3 |
| Compare with `== True`, which also accepts the number 1 | 1 |
| Ignore spaces around the text | 1 |
| Take every timeout as filed | 3 |
| Ask the portal only after a timeout | 1 |

## Not tested yet, and why

- **What the service reports when the portal already holds the item.** The brief only says it must not be filed again. Question 6 in `decisiones.md`.
- **Stale data.** Its tests come with that change. The exact limit in days needs an answer first (question 1).
- **Items that have waited too long.** The number of days, the outcome name and the priority are not defined (questions 2, 3 and 4).
- **Two of the 3 original tests will need a change.** They call `run_batch` without scrape data, and the brief says an account with no scrape record is held. The third one, `test_skips_item_for_disabled_account`, stays as it is, because account off beats stale data. We will record the change here when we make it.
