# Operations note: nightly dispute filing

## What was wrong

- **Accounts that were off kept filing.** The accounts list said "false" for NG-07, but the service took any text there as "on", and any account missing from the list too. On 3 December it filed F-2005, F-2006 and F-2007. When I ran that night again, it also filed F-2008 (NG-09), which nobody had reported.
- **An item could be filed twice.** When the portal did not answer in time, the service filed the item again the next night without checking first. That is how F-2003 got two disputes.

## What the service does differently from tomorrow night

- An account files only if its switch says "true". Anything else counts as off.
- Before filing an item, the service asks the portal whether it already has it. If it does, the item is not filed again.
- `HELD_DATA_STALE`: the data for the account is more than 7 days old, or there is no date for it. The item is checked again every night, and filed once the data is fresh.
- `HELD_TOO_OLD`: the item was identified more than 30 days ago. It shows up every night, but it is not filed. Somebody has to decide what to do with it.

## What might surprise you

- Fewer items will be filed. With the new rules, only F-2001 would have been filed on 3 and 4 December. F-2003, F-2004 and F-2012 ($2,680.24) would have been held for old data, and F-2002 and F-2011 ($8.50) for waiting too long.
- NG-09 is not in the accounts list, so nothing is filed for it. If it should be there, somebody has to add it.
- An item can show as filed with a dispute number from an earlier night, because the portal already had it.
- An item on hold may already be in the portal. Look for it there before filing it by hand.
- Nothing is withdrawn. F-2005, F-2006 and F-2007 ($737.10) and the second dispute for F-2003 stay in the portal until somebody withdraws them. The same goes for F-2008 ($310.00), if it was really filed.

## Questions I asked, and the answers

I sent my questions by email on 31 December: how many days make the data out of date; how many days an item may wait, what to call that outcome and which reason to show first; and whether to do something about what was already filed by mistake. No answer had arrived when I finished this note. There was little time left, so I made the decisions below without waiting.

## Decisions I made myself

When a detail was left open, I leaned toward not filing, because a wrong claim costs more than a missed one.

- Data is out of date after 7 days. The request said "about a week".
- An item may wait 30 days from the day it was identified. The request gave no number. In the data I tested with, items had waited either up to 14 days, or 44 and more, and 30 separates the two groups. I also chose the name `HELD_TOO_OLD`.
- Both limits are easy to change if you need other numbers.
- When there are several reasons, the service shows the first of these: account off, waited too long, old data.
- An item the portal already has is recorded as filed, with the number from the portal.

## What I assumed or could not check

- I tested with a stand-in for the retailer's portal, not with the real one. I assumed that the real one also answers every time the service asks what it already has.

## Before this goes live

- Look for F-2008 in the retailer's portal. Nobody reported it. It showed up when I ran the night of 3 December again, so I have not seen whether it was really filed.
