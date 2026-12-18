# Build-along sheet · Chapter 13 · Serve the Model

| Field | |
|---|---|
| **Block added** | The service · *a fraud API* · joblib, model cards, HTTP, FastAPI, validation |
| **Where it lives** | Course map: Station 2, served to the world |
| **Today's phrase** | Train once. Serve many. |

## You do (one action per line)

1. `python3 -m fraudkit train`: F1 0.381 again; read the model card.
2. `python3 -m fraudkit predict ...`: 0.933 vs 0.013.
3. `python3 -m fraudkit serve`; open `/docs`.
4. Call it from Python, curl or PowerShell; send garbage and get a 422.

## Checkpoint

`python3 check.py 13` says **✅ passed** (or `make check` in this folder). Tick it off in [PROGRESS.md](../../PROGRESS.md).

## Stuck?

| You see | Do this |
|---|---|
| `no model in artifacts/` | Train first: `python3 -m fraudkit train` |
| `address already in use` | A server is already running: stop it with `Ctrl + C`, or use `--port 8001` |

## Recall question (opens Chapter 14)

*Why load the model once?* → Loading is slow and the model doesn't change between requests.
