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

Commit `9f8d112`. Added two files and left `tests/test_service.py` untouched. At this point `service.py` was not fixed yet, so 16 tests failed in the repository.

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

### 2. One more test for Report B, and both fixes (2026-12-31)

Commits `50a8098` (the fix for Report A) and `10be794` (the fix for Report B, with this test).

Added `test_item_the_portal_already_holds_is_reported_with_its_existing_dispute` to `tests/test_duplicate_disputes.py`. It checks our own decision about what to report: `FILED`, with the dispute number the portal already has (decision 2 in `decisiones.md`). It is separate from the tests for the rule in the brief. If the answer to question 6 is different, only this test changes.

On the original code it fails: the item is filed again and gets `D-0002` instead of the existing `D-0001`.

The same 25 tests at each step:

| Code | Failed | Passed |
|---|---|---|
| Original | 17 | 8 |
| Report A fixed | 3, all about Report B | 22 |
| Reports A and B fixed | 0 | 25 |

Commit `50a8098` does not have the new test yet, so running the tests there gives 2 failed and 22 passed.

### 3. Stale data (2026-12-31)

Commit `420d537`. Added `tests/test_stale_data.py` and updated two of the 3 original tests.

**`tests/test_stale_data.py`**

| Test | Rule in the brief | On the original code |
|---|---|---|
| `test_item_is_held_when_its_account_has_no_scrape_record` (no scrape data at all, account not in it) | "there is no scrape record for the account" | 2 fail: the item is filed |
| `test_data_is_out_of_date_after_seven_days` (7 and 8 days) | "older than *about a week*". The exact number is our own decision (decision 3 in `decisiones.md`) | 8 days fails: the item is filed. 7 days passes |
| `test_account_off_beats_stale_data` | "Account off beats stale data" | Passes |
| `test_held_item_is_filed_on_the_next_run_if_its_account_has_fresh_data` | Held items "are considered again on the next run" | Fails: the item is filed on the first night |
| `test_sample_item_of_an_account_with_old_data_is_held` (F-2003, F-2004, F-2012) | "older than *about a week*", on the sample data | 3 fail: the item is filed |

If the answer to question 1 is a different number, only the second and the last test change.

**The original tests**

`test_files_item_for_enabled_account` and `test_timeout_before_accept_is_retried_later` called `run_batch` without scrape data. The brief says that an account with no scrape record is held, so both got `HELD_DATA_STALE`. Now they pass a scrape record from the day before. What they check is the same, and they still pass on the original code.

```python
# Before
outcomes = run_batch([item], {"NG-01": {"enabled": True}}, portal, TODAY)

# After
SCRAPE_STATUS = {"NG-01": date(2026, 12, 3)}
outcomes = run_batch([item], {"NG-01": {"enabled": True}}, portal, TODAY, SCRAPE_STATUS)
```

`test_skips_item_for_disabled_account` did not change, because account off beats stale data.

**Results**

The same 34 tests at each step:

| Code | Failed | Passed |
|---|---|---|
| Original | 24 | 10 |
| Reports A and B fixed (`10be794`) | 7, all about stale data | 27 |
| With the rule for stale data | 0 | 34 |

We also tried wrong versions of the rule on separate copies of the code. Each one fails at least one test:

| Wrong version | Tests that fail |
|---|---|
| Also hold data of exactly 7 days | 1 |
| A limit of 8 or of 10 days | 3 |
| Skip the rule when no scrape data is given | 1 |
| File when the account has no scrape record | 2 |
| Check stale data before account off | 3 |
| Change the status of a held item | 3 |

With this rule F-2003 is held on both nights, so the replay no longer shows whether the duplicate is fixed. The tests for Report B use fresh data for that reason: without the fix for Report B, 3 of them still fail.

### 4. Items that have waited too long (2026-12-31)

Commit `9920e21`. Added `tests/test_long_wait.py`. No other test changed.

The brief asks for the rule but leaves open the number of days, the name and the rank, so all of these tests check our own decisions (4 to 7 in `decisiones.md`).

| Test | What it checks | On the original code |
|---|---|---|
| `test_item_is_too_old_after_thirty_days` (30 and 31 days) | The limit | 31 days fails: the item is filed. 30 days passes |
| `test_item_that_waited_too_long_is_reported_every_night_and_never_filed` | It stays `IDENTIFIED` and shows up again the next night | Fails: the item is filed |
| `test_reason_shown_when_the_data_is_stale_too` (account off, account on) | The rank: account off, waited too long, stale data | Account on fails: the item is filed. Account off passes |
| `test_sample_item_that_waited_too_long_is_held` (F-2002, F-2011) | The limit, on the sample data | 2 fail: the item is filed |

We also tried wrong versions of the rule on separate copies of the code. Each one fails at least one test:

| Wrong version | Tests that fail |
|---|---|
| Also hold an item of exactly 30 days | 1 |
| A limit of 45 days | 2 |
| A limit of 7 days | 5 |
| Check stale data before the wait | 1 |
| Check the wait before account off | 1 |
| Change the status of a held item | 1 |

### All the tests against each commit

The same 41 tests, on the code as it was at each step:

| Commit | Code | Failed | Passed |
|---|---|---|---|
| `eb5af1c` | Original | 29 | 12 |
| `50a8098` | Report A fixed | 15 | 26 |
| `10be794` | Report B fixed | 12 | 29 |
| `420d537` | Rule for stale data | 5 | 36 |
| `9920e21` | Rule for long waits | 0 | 41 |

## Not tested, and why

- **An item on hold that the portal already has.** The service shows the reason it is held (decision 8 in `decisiones.md`). It is not filed twice, because nothing is filed while it is held.
