# Build-along sheet · Chapter 12 · Code That Stays Working

| Field | |
|---|---|
| **Block added** | Safety nets · *tests, logs, settings* · `unittest`, unhappy paths, `logging`, environment variables |
| **Where it lives** | Course map: Every station, protected |
| **Today's phrase** | Test it. Log it. Configure it. |

## You do (one action per line)

1. Run the four lesson files.
2. Run fraudkit's unit tests.
3. Try `--log-level DEBUG` and `WARNING`.
4. Break the night rule; write the missing test that catches it.

## Checkpoint

`python3 check.py 12` says **✅ passed** (or `make check` in this folder). Tick it off in [PROGRESS.md](../../PROGRESS.md).

## Stuck?

| You see | Do this |
|---|---|
| A test you expected to fail passes | The test is missing a case: add one at the edge |
| `bad setting in environment` | Fix or clear the `FRAUDKIT_...` variable |

## Recall question (opens Chapter 13)

*Why do settings live outside the code?* → So the same code runs everywhere, and secrets are never written down.
