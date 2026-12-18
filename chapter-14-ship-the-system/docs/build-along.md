# Build-along sheet · Chapter 14 · Ship the System

| Field | |
|---|---|
| **Block added** | Ship it · *the whole system in one command* · quality gate, smoke test, drift, retries, p95 |
| **Where it lives** | Course map: The finished line |
| **Today's phrase** | Gate it. Smoke it. Watch it. |

## You do (one action per line)

1. Run `01_simulate_drift.py`: the alarm goes off.
2. Run the retry and latency lessons.
3. `python3 -m fraudkit ship`: `shipped: true`.
4. Make the gate say no with `FRAUDKIT_MIN_F1=0.9`.
5. `python3 check.py all`: 14 of 14.

## Checkpoint

`python3 check.py 14` says **✅ passed** (or `make check` in this folder). Tick it off in [PROGRESS.md](../../PROGRESS.md).

## Stuck?

| You see | Do this |
|---|---|
| `model NOT saved` | The gate refused it: read the reasons in the message |
| `NOT shipped` | Open `artifacts/ship_report.json` to see which check failed |

## Recall question (for your capstone)

*Name the three checks before `shipped: true`.* → Quality gate, smoke test, drift check.
