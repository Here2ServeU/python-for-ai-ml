# Build-along sheet · Chapter 02 · Values and Variables

| Field | |
|---|---|
| **Block added** | Values and types · *one payment described in code* · variables, `int` `float` `str` `bool` `None`, conversion, f-strings |
| **Where it lives** | Course map: Before the line: the shape of one value |
| **Today's phrase** | Name it. Type it. Convert it. |

## You do (one action per line)

1. Run `01_variables.py`; spot `8.304400000000001` and explain it.
2. Run `02_types.py`: five types, and `"2" + "3"`.
3. Run `03_fstrings.py`.
4. Run `transaction_card.py`, then change it to describe T00098.

## Checkpoint

`python3 check.py 2` says **✅ passed** (or `make check` in this folder). Tick it off in [PROGRESS.md](../../PROGRESS.md).

## Stuck?

| You see | Do this |
|---|---|
| `TypeError: can't multiply sequence` | You did math on text: convert with `float()` first |
| `ValueError: could not convert string to float: ''` | A blank cell: check for `""` before converting |

## Recall question (opens Chapter 03)

*Is a blank amount the same as $0?* → No. Blank is `None`: unknown, not zero.
