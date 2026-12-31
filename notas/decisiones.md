# Questions and decisions

What the brief leaves open, what I asked The Hawkers Club and what I decided.

## Questions

I sent questions 1, 2, 3, 4 and 8 by email on 2026-12-31. I did not ask questions 5, 6 and 7. The brief says that, without an answer, I have to make the call that fails toward not filing, and say so in the operations note. The last column is the decision I made.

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
| 8 | Who withdraws what was already filed by mistake (F-2005 to F-2008, and the extra dispute for F-2003)? What happens to those items in the service's records? | Not said | The fix prevents new cases. It does not undo the ones already in the portal. | 10 |

## Answers received

None by the time I finished. The email said that, without an answer in time, I would go ahead with what I have, lean toward not filing and explain it in the note.

## Decisions

Decisions 3 to 10 started as proposals from the AI. I accepted them on 2026-12-31, after seeing what they do to the 12 sample items.

| # | Date | Decision | Reason | Origin |
|---|---|---|---|---|
| 1 | 2026-12-31 | Ask the portal before every filing, and not only after a timeout. | With this portal, it is the only option I compared that also covers an item a previous run lost track of. It adds one lookup per item to be filed. | My own call, after comparing the options |
| 2 | 2026-12-31 | If the portal already holds the item, mark it as `FILED` with the dispute number the portal has, and do not file it. | The dispute exists, and no other outcome name in the brief describes this case. | My own call. I did not ask question 6 |
| 3 | 2026-12-31 | Hold an item when the last scrape of its account is more than 7 days old. Data of exactly 7 days still files. | The brief says "older than about a week", and 7 days is a week. With a longer limit, the service would try to file F-2003 and F-2012 with data that was 8 days old. | My own call. I asked question 1 and got no answer |
| 4 | 2026-12-31 | Hold an item when more than 30 days have passed since it was identified. | The brief gives no number, so this one is mine. The sample items had waited either up to 14 days, or 44 and more. Any limit from 13 to 43 days gives the same result there. | My own call. I asked question 2 and got no answer |
| 5 | 2026-12-31 | Call that outcome `HELD_TOO_OLD`. | It has the same form as `HELD_DATA_STALE`. | My own call. I asked question 3 and got no answer |
| 6 | 2026-12-31 | Rank the reasons in this order: account off, waited too long, stale data. | None of the three files the item, so this only decides the reason shown. Stale data can be refreshed. A long wait does not go away by itself, so it is the one to show. | My own call. I asked question 4 and got no answer |
| 7 | 2026-12-31 | Report items that have waited too long every night, and say so in the operations note. | The brief says that held items are considered again on the next run. These never get younger, so somebody has to review them. | My own call. I did not ask question 5 |
| 8 | 2026-12-31 | An item that is held or skipped shows that reason, even if the portal already has it. | It is not filed twice: nothing is filed while it is held, and the portal is asked right before every filing. | My own call. I did not ask question 6 |
| 9 | 2026-12-31 | NG-09 counts as off. The operations note says that it is not in the accounts file. | The brief says that anything other than `true` is off. | My own call. I did not ask question 7 |
| 10 | 2026-12-31 | The service withdraws nothing from the portal. The operations note lists what was filed by mistake. | The brief does not ask for it, and the portal in the repository has no way to withdraw a dispute. | My own call. I asked question 8 and got no answer |

Order of the checks for each item: account off, waited too long, stale data, already in the portal, file.
