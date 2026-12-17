# Build-along sheet · Chapter 03 · Make It Explain Itself

| Field | |
|---|---|
| **Block added** | The meter · *an AI summary with its price written down* · LLM API call, keys in environment variables, input/output tokens, cost |
| **Where it lives** | Course map, block 3: **summary back** |
| **Today's phrase** | Check the meter. |

## You do (one action per line)

1. Run it offline first, free: `python3 chapter-03-make-it-explain-itself/stage-1-local/explain.py --offline` (or `make local`).
2. Read the prompt you're paying for.
3. Optional: set your key in an environment variable (see `.env.example`), then make one real call.
4. Price it with your model's real rates: `--input-rate` and `--output-rate`.
5. Run the whole pipeline end to end: Chapter 01 → 02 → 03 (`make run` from the repo root).

## Checkpoint

`summary.md` is saved with its tokens and cost, and `make check` (or `python3 -m unittest discover -s tests -k test_3`) says **OK**.

## Stuck?

| You see | Do this |
|---|---|
| `error: ANTHROPIC_API_KEY is not set` | Use `--offline`, or set your key as an environment variable |
| `error: metrics.json not found` | Run Chapter 02 first |

## Recall question (course review)

*Which two numbers decide what an AI request costs?* → Input tokens and output tokens, each times its own price.
