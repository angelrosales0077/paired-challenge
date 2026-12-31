# Status, questions and decisions

Updated, with the date, whenever something changes. `CLAUDE.md` loads this file at the start of every AI session.

## Status on 2026-12-31

| Part | Status |
|---|---|
| Reading the brief and setting up | Done |
| Commit of the original code, before any change | Done: `eb5af1c`, on branch `part-1` |
| Questions to The Hawkers Club | Not sent yet |
| Part 1, Report A (account switch) | Reproduced, tests written, not fixed yet |
| Part 1, Report B (duplicates) | Reproduced, tests written, not fixed yet |
| Part 2, stale data | Not started |
| Part 2, items that have waited too long | Not started, needs answers |
| Operations note | Not started |
| AI log | In progress, `ai-log.md` |
| Test log | In progress, `tests-log.md` |

## Open questions

None of these is decided, and this file suggests no values. What the brief leaves open goes neither into the code nor into the tests until there is an answer. If no answer comes, the brief asks us to make the call that fails toward not filing, and to say so in the operations note.

### Left open by the brief

| # | Question | What the brief says | Why the answer matters |
|---|---|---|---|
| 1 | How many days make an account's data out of date? Is data of exactly that age still good enough to file? | "older than *about a week*" | On the night of 3 December the data for NG-02 was 8 days old. A limit of 7 days holds F-2003 and F-2012 ($2,580.25). A limit of 8 files them. |
| 2 | How many days of waiting are too many, and counted from which date? | Not said | Counted from the day they were identified, on 4 December F-2002 had waited 64 days and F-2011 had waited 45. The answer decides whether both, one or neither is held. |
| 3 | What is that outcome called? | "A name for the second case does not exist yet." | Operations will read it every night. |
| 4 | How does it rank against account off and stale data? | Only that "account off beats stale data" | None of the three files the item, so the ranking only changes the reason shown. |

### Found while reading the code and the data

| # | Question | What the brief says | Why the answer matters |
|---|---|---|---|
| 5 | An item that has waited too long never gets younger. Is it reported every night from then on, or does somebody review it and close it? | Held items "stay `IDENTIFIED` and are considered again on the next run" | Unless somebody closes them, the list of these items only grows. |
| 6 | When the portal already holds the item, what does the service report? Does that change if the account was switched off or its data went stale in the meantime? | Only that it "must never be filed again" | The item is not filed twice in any case, but operations sees something different. |
| 7 | Is NG-09 missing from the accounts file by mistake or on purpose? | "Anything else is off", so it counts as off | If it is a mistake, its items are blocked. In the sample data that is F-2008 ($310.00). |
| 8 | Who withdraws what was already filed by mistake (F-2005 to F-2008, and the extra dispute for F-2003)? What happens to those items in our records? | Not said | The fix prevents new cases. It does not undo the ones already in the portal. |
| 9 | How many items are filed on a typical night? Does the real portal limit how many lookups we can make, or offer one lookup for many items? | Not said. The portal we were given looks up one item at a time | Asking the portal before every filing adds one lookup per item to be filed, which can double the calls. With a very large volume that could be too slow or hit a limit. |

## Answers received

None yet.

## Decisions made

None yet. Each one will have its date, its reason, and whether it came from an answer or was our own call.
