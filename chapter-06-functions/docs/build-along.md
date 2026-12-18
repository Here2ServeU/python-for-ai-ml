# Build-along sheet · Chapter 06 · Functions

| Field | |
|---|---|
| **Block added** | Functions · *tested fraud rules* · `def`, `return`, defaults, scope, `assert`, thresholds |
| **Where it lives** | Course map: Before the line: reusable, tested pieces |
| **Today's phrase** | Name it. Test it. Reuse it. |

## You do (one action per line)

1. Run the four lesson files.
2. Run `fraud_rules.py`: self-test passes, then the threshold table.
3. Break `is_night` on purpose and watch the test catch it.

## Checkpoint

`python3 check.py 6` says **✅ passed** (or `make check` in this folder). Tick it off in [PROGRESS.md](../../PROGRESS.md).

## Stuck?

| You see | Do this |
|---|---|
| `AssertionError` | A test caught a wrong answer: read which `assert` failed |
| Function prints `None` | You forgot `return` |

## Recall question (opens Chapter 07)

*What does the threshold trade off?* → Catching more fraud vs annoying more honest customers.
