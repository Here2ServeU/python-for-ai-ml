# Build-along sheet · Chapter 03 · Making Decisions

| Field | |
|---|---|
| **Block added** | Decisions · *a rule-based fraud checker* · comparisons, `if/elif/else`, `and/or/not/in`, `is None` |
| **Where it lives** | Course map: Before the line: the first, hand-written model |
| **Today's phrase** | Ask a question. Choose a path. |

## You do (one action per line)

1. Run the three lesson files.
2. Run `rule_checker.py`: T00007 gets 2 points → FLAG.
3. Try T00004, T00098 and T00003. Find the false alarm.
4. Break the indentation on purpose and read the error.

## Checkpoint

`python3 check.py 3` says **✅ passed** (or `make check` in this folder). Tick it off in [PROGRESS.md](../../PROGRESS.md).

## Stuck?

| You see | Do this |
|---|---|
| `IndentationError` | Indent the block 4 spaces under the line ending in `:` |
| `TypeError: '>' not supported ... 'NoneType'` | Check `if amount is None:` first |

## Recall question (opens Chapter 04)

*What's the difference between `=` and `==`?* → `=` stores a value; `==` asks if two are equal.
