# Build-along sheet · Chapter 07 · Files, Errors and the Box

| Field | |
|---|---|
| **Block added** | The box · *a project anyone can rebuild* · `csv`, `try/except`, `argparse`, `.venv` + pinned `requirements.txt` |
| **Where it lives** | Course map: Station 1: **data in** |
| **Today's phrase** | Box it. Pin it. Rebuild it. |

## You do (one action per line)

1. `git pull` and look around.
2. **Box it:** `python3 -m venv .venv`, then activate it (look for `(.venv)`).
3. **Rebuild it:** `pip install -r requirements.txt`.
4. Run `inspect_data.py` (or `make local`).
5. Break it on purpose: `--input data/missing.csv` must fail loudly, with no Traceback.
6. Read the numbers: 5,000 rows, 83 missing amounts, 137 fraud rows (2.74%).

## Checkpoint

`python3 check.py 7` says **✅ passed** (or `make check` in this folder). Tick it off in [PROGRESS.md](../../PROGRESS.md).

## Stuck?

| You see | Do this |
|---|---|
| `No module named ...` | You're outside the box: activate `.venv` again |
| Windows: running scripts is disabled | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, then activate again |

## Recall question (opens Chapter 08)

*What three steps let a stranger run your project?* → Box it (`venv`), pin it (`pip freeze`), rebuild it (`pip install -r`).
