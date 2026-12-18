# Build-along sheet · Chapter 10 · Make It Explain Itself

| Field | |
|---|---|
| **Block added** | The meter · *an AI explanation with its cost* · LLM APIs, keys in environment variables, tokens, retries |
| **Where it lives** | Course map: Station 3: **summary back** |
| **Today's phrase** | Check the meter. |

## You do (one action per line)

1. Run `explain.py --offline`: 88 in, 77 out, $0.00142.
2. Read the prompt you're paying for.
3. Optional: set `ANTHROPIC_API_KEY` and make one real call.
4. Try `--max-tokens 60` and other prices.

## Checkpoint

`python3 check.py 10` says **✅ passed** (or `make check` in this folder). Tick it off in [PROGRESS.md](../../PROGRESS.md).

## Stuck?

| You see | Do this |
|---|---|
| `metrics.json not found` | Run Chapter 09's `train.py` first |
| `ANTHROPIC_API_KEY is not set` | Use `--offline`, or set the key in this terminal |

## Recall question (opens Chapter 11)

*Which two numbers decide what an AI call costs?* → Input tokens and output tokens, each times its price.
