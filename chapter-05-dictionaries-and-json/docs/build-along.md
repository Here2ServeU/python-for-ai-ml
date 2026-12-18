# Build-along sheet · Chapter 05 · Dictionaries and JSON

| Field | |
|---|---|
| **Block added** | Records and JSON · *a merchant report* · dicts, list of dicts, grouping, `json.dumps`/`loads` |
| **Where it lives** | Course map: Before the line: the shape real data and APIs use |
| **Today's phrase** | Label it. Group it. Send it. |

## You do (one action per line)

1. Run the three lesson files.
2. Run `merchant_report.py` and read the JSON.
3. Add a fraud rate per merchant.

## Checkpoint

`python3 check.py 5` says **✅ passed** (or `make check` in this folder). Tick it off in [PROGRESS.md](../../PROGRESS.md).

## Stuck?

| You see | Do this |
|---|---|
| `KeyError` | The label isn't there: use `.get(key, fallback)` |
| JSON shows `true`/`null` | That's normal: JSON's spelling of `True`/`None` |

## Recall question (opens Chapter 06)

*How do you count by group?* → `counts[k] = counts.get(k, 0) + 1`.
