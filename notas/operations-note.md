# Operations note: nightly dispute filing

_Draft. To be updated if our questions are answered. One page at most, for readers who do not read code._

## What was wrong

- **Accounts that were off kept filing.** The accounts list said "false" for NG-07, but the service took any text there as "on", and any account missing from the list too. On 3 December it filed F-2005, F-2006 and F-2007. Re-running that night shows that it also filed F-2008 (NG-09), which nobody had reported.
- **An item could be filed twice.** When the portal did not answer in time, the service filed the item again the next night without checking first. That is how F-2003 got two disputes.

## What the service does differently from tomorrow night

- An account files only if its switch says "true". Anything else counts as off.
- Before filing an item, the service asks the portal whether it already has it. If it does, the item is not filed again.
- `HELD_DATA_STALE`: the data for the account is more than 7 days old, or we have no date for it. The item is checked again every night, and filed once the data is fresh.
- `HELD_TOO_OLD`: the item was identified more than 30 days ago. It shows up every night, but it is not filed. Somebody has to decide what to do with it.

## What might surprise you

- Fewer items will be filed. With the new rules, only F-2001 would have been filed on 3 and 4 December. F-2003, F-2004 and F-2012 ($2,680.24) would have been held for old data, and F-2002 and F-2011 ($8.50) for waiting too long.
- NG-09 is not in the accounts list, so nothing is filed for it.
- An item can show as filed with a dispute number from an earlier night, because the portal already had it.
- An item on hold may already be in the portal. Look for it there before filing it by hand.
- Nothing is withdrawn. F-2005 to F-2008 ($1,047.10) and the second dispute for F-2003 stay in the portal until somebody withdraws them.

## Questions we asked, and the answers

Sent on 31 December, no answer yet: how many days make the data out of date; how many days an item may wait, what to call that outcome and which reason to show first; and whether to do something about what was already filed by mistake.

## Decisions we made ourselves

- Data is out of date after 7 days. The request said "about a week".
- An item may wait 30 days from the day it was identified. The request gave no number.
- When there are several reasons, we show the first of these: account off, waited too long, old data.
- An item the portal already has is recorded as filed, with the number from the portal.

## What we assumed or could not check

- That the portal always answers when we ask what it already has. We could only check the test portal.

## Before this goes live

- Confirm the two limits: 7 days for the data and 30 days of waiting.
- Check whether NG-09 should be in the accounts list.
- Check in the real portal whether F-2008 was filed on 3 December.
