# Build-along sheet · Chapter 01 · Python That Runs Anywhere

| Field | |
|---|---|
| **Block added** | The box · *a project anyone can rebuild* · virtual environment (`.venv`) + pinned `requirements.txt` + a dataset inspector |
| **Where it lives** | Course map, block 1: **data in** |
| **Today's phrase** | Box it. Pin it. Rebuild it. |

## You do (one action per line)

1. Clone the course and `cd python-for-ai-ml`.
2. **Box it:** `python3 -m venv .venv`, then activate it (look for `(.venv)`).
3. **Rebuild it:** `pip install -r requirements.txt`.
4. Run `python3 chapter-01-python-that-runs-anywhere/stage-1-local/inspect_data.py` (or `make local`).
5. Break it on purpose: `--input data/missing.csv` must fail loudly, with no Traceback.
6. Read the numbers: 5,000 rows, 83 missing amounts, 137 fraud rows (2.74%).

## Checkpoint

`summary.json` is saved, and `make check` (or `python3 -m unittest discover -s tests -k test_0 -k test_1`) says **OK**.

## Stuck?

| You see | Do this |
|---|---|
| `No module named ...` | You're outside the box: activate `.venv` again |
| `No such file or directory` | Wrong folder: `pwd`, then `cd python-for-ai-ml` |

## Recall question (opens Chapter 02)

*What three steps let a stranger run your project?* → Box it (`venv`), pin it (`pip freeze`), rebuild it (`pip install -r`).
