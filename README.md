# Dispute Queue

Take-home case for The Hawkers Club, Junior Data Engineer (Automation). Both parts are done.

| Deliverable | Where |
|---|---|
| Code | [dispute-queue/](dispute-queue/). The changes are in [service.py](dispute-queue/dispute_queue/service.py) |
| Tests | [dispute-queue/tests/](dispute-queue/tests/). Every change to them is in the [test log](notas/tests-log.md) |
| Operations note | [notas/operations-note.md](notas/operations-note.md) |
| AI working log | [notas/ai-log.md](notas/ai-log.md) |

The questions we asked, and the reason for each decision, are in [notas/decisiones.md](notas/decisiones.md).

## Run it

Python 3.10+ and pytest.

```
cd dispute-queue
python -m pytest
python scripts/replay.py
```

All 41 tests pass.

## See the tests fail on the original code

Commit `eb5af1c` holds the repository exactly as we received it. From the root of the repository:

```
git checkout eb5af1c -- dispute-queue/dispute_queue/service.py
cd dispute-queue
python -m pytest
git checkout HEAD -- dispute_queue/service.py
```

29 of the 41 tests fail. The last line brings the fixed code back.
