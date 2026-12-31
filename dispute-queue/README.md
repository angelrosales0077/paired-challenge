# dispute-queue

A small, fictional version of a nightly service we run for real: it takes shortages that have
been identified for a vendor (Northgate Outdoor Supply) and files them as disputes with the
retailer's portal. All names, accounts and figures are invented for this exercise.

```
dispute_queue/service.py   run_batch(): decides, per item, whether to file
dispute_queue/portal.py    a fake retailer portal (do not change its behaviour)
dispute_queue/loaders.py   file readers
dispute_queue/models.py    Item, Outcome (do not change)
data/                      sample inputs
scripts/replay.py          replays two nights on the sample data
tests/                     the tests that exist today
```

Run it:

```
python -m pytest            # 3 tests pass today
python scripts/replay.py    # two nights on the sample data
```

Python 3.10+ and pytest. Nothing else is required; use any library you like.

The exercise itself (what is wrong, what to change, what to send back) is in the brief:
`Take-Home Brief - Dispute Queue.html`.

Tip: `git init` and commit the repo before you change anything. Seeing a new test fail on the
untouched code is the most convincing evidence that the test is worth having.
