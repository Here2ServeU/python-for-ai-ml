# Build-along sheet · Chapter 11 · Organize Like an Engineer

| Field | |
|---|---|
| **Block added** | The package · *fraudkit* · modules, packages, classes, dataclasses, type hints, named errors |
| **Where it lives** | Course map: The whole line, as one system |
| **Today's phrase** | One job per file. |

## You do (one action per line)

1. Run the five lesson files.
2. `python3 -m fraudkit --help`, then `inspect`.
3. `python3 -m fraudkit rules --threshold 1`, 2 and 3.
4. Read `features.py`: training/serving skew.

## Checkpoint

`python3 check.py 11` says **✅ passed** (or `make check` in this folder). Tick it off in [PROGRESS.md](../../PROGRESS.md).

## Stuck?

| You see | Do this |
|---|---|
| `No module named fraudkit` | Run from the repo root: `cd python-for-ai-ml` |
| `DataError: unknown merchant` | The schema refused bad input: that's on purpose |

## Recall question (opens Chapter 12)

*What's the difference between a module and a package?* → A file vs a folder of files with `__init__.py`.
