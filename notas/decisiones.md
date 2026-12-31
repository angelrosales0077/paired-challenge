# Status, questions and decisions

Updated, with the date, whenever something changes. `CLAUDE.md` loads this file at the start of every AI session.

## Status on 2026-12-31

| Part | Status |
|---|---|
| Reading the brief and setting up | Done |
| Commit of the original code, before any change | Done: `eb5af1c`, on branch `part-1` |
| Questions to The Hawkers Club | Sent by email on 2026-12-31, no answer yet |
| Part 1, Report A (account switch) | Fixed in `50a8098`, all its tests pass |
| Part 1, Report B (duplicates) | Fixed in `10be794`, all its tests pass |
| Part 2, stale data | Done in `420d537`, all its tests pass |
| Part 2, items that have waited too long | Done in `9920e21`, all its tests pass |
| Operations note | Draft, `operations-note.md` |
| AI log | In progress, `ai-log.md` |
| Test log | In progress, `tests-log.md` |

## Open questions

Questions 1, 2, 3, 4 and 8 went out by email on 2026-12-31. Questions 5, 6 and 7 were not asked. The brief says that, without an answer, we make the call that fails toward not filing and say so in the operations note. The last column is the decision we are working with. An answer would replace it.

### Left open by the brief

| # | Question | What the brief says | Why the answer matters | Decision |
|---|---|---|---|---|
| 1 | How many days make an account's data out of date? Is data of exactly that age still good enough to file? | "older than *about a week*" | On the night of 3 December the data for NG-02 was 8 days old. A limit of 7 days holds F-2003 and F-2012 ($2,580.25). With a limit of 8, the service tries to file both that night. | 3 |
| 2 | How many days of waiting are too many, and counted from which date? | Not said | Counted from the day they were identified, on 4 December F-2002 had waited 64 days and F-2011 had waited 45. The answer decides whether both, one or neither is held. | 4 |
| 3 | What is that outcome called? | "A name for the second case does not exist yet." | Operations will read it every night. | 5 |
| 4 | How does it rank against account off and stale data? | Only that "account off beats stale data" | None of the three files the item, so the ranking only changes the reason shown. | 6 |

### Found while reading the code and the data

| # | Question | What the brief says | Why the answer matters | Decision |
|---|---|---|---|---|
| 5 | An item that has waited too long never gets younger. Is it reported every night from then on, or does somebody review it and close it? | Held items "stay `IDENTIFIED` and are considered again on the next run" | Unless somebody closes them, the list of these items only grows. | 7 |
| 6 | When the portal already holds the item, what does the service report? Does that change if the account was switched off or its data went stale in the meantime? | Only that it "must never be filed again" | The item is not filed twice in any case, but operations sees something different. | 2 and 8 |
| 7 | Is NG-09 missing from the accounts file by mistake or on purpose? | "Anything else is off", so it counts as off | If it is a mistake, its items are blocked. In the sample data that is F-2008 ($310.00). | 9 |
| 8 | Who withdraws what was already filed by mistake (F-2005 to F-2008, and the extra dispute for F-2003)? What happens to those items in our records? | Not said | The fix prevents new cases. It does not undo the ones already in the portal. | 10 |

## Answers received

None yet. The email said that, without an answer in time, we would go on with the information we have and our own decisions.

## Decisions made

Decisions 3 to 10 started as proposals from the AI. They were accepted on 2026-12-31, after seeing what they do to the 12 sample items.

| # | Date | Decision | Reason | Origin |
|---|---|---|---|---|
| 1 | 2026-12-31 | Ask the portal before every filing, and not only after a timeout. | With this portal, it is the only option we found that also covers an item a previous run lost track of. It adds one lookup per item to be filed. | Our own call, after comparing the options |
| 2 | 2026-12-31 | If the portal already holds the item, mark it as `FILED` with the dispute number the portal has, and do not file it. | The dispute exists, and no other outcome name in the brief describes this case. | Our own call. Question 6 was not asked |
| 3 | 2026-12-31 | Hold an item when the last scrape of its account is more than 7 days old. Data of exactly 7 days still files. | The brief says "older than about a week", and 7 days is a week. With a longer limit, the service would try to file F-2003 and F-2012 with data that was 8 days old. | Our own call. Question 1 was asked, no answer yet |
| 4 | 2026-12-31 | Hold an item when more than 30 days have passed since it was identified. | The brief gives no number, so this one is ours. The sample items had waited either up to 14 days, or 44 and more. Any limit from 13 to 43 days gives the same result there. | Our own call. Question 2 was asked, no answer yet |
| 5 | 2026-12-31 | Call that outcome `HELD_TOO_OLD`. | It has the same form as `HELD_DATA_STALE`. | Our own call. Question 3 was asked, no answer yet |
| 6 | 2026-12-31 | Rank the reasons in this order: account off, waited too long, stale data. | None of the three files the item, so this only decides the reason shown. Stale data can be refreshed. A long wait does not go away by itself, so it is the one to show. | Our own call. Question 4 was asked, no answer yet |
| 7 | 2026-12-31 | Report items that have waited too long every night, and say so in the operations note. | The brief says that held items are considered again on the next run. These never get younger, so somebody has to review them. | Our own call. Question 5 was not asked |
| 8 | 2026-12-31 | An item that is held or skipped shows that reason, even if the portal already has it. | It is not filed twice: nothing is filed while it is held, and the portal is asked right before every filing. | Our own call. Question 6 was not asked |
| 9 | 2026-12-31 | NG-09 counts as off. The operations note says that it is not in the accounts file. | The brief says that anything other than `true` is off. | Our own call. Question 7 was not asked |
| 10 | 2026-12-31 | The service withdraws nothing from the portal. The operations note lists what was filed by mistake. | The brief does not ask for it, and the portal we were given has no way to withdraw a dispute. | Our own call. Question 8 was asked, no answer yet |

Order of the checks for each item: account off, waited too long, stale data, already in the portal, file.
