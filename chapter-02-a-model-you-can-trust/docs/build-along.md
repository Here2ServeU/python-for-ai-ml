# Build-along sheet · Chapter 02 · A Model You Can Trust

| Field | |
|---|---|
| **Block added** | The honest scoreboard · *a fair test, not a flattering one* · train/test split, `fit`/`predict`, accuracy vs F1 |
| **Where it lives** | Course map, block 2: **prediction out** |
| **Today's phrase** | Don't trust the Desert Forecaster. |

## You do (one action per line)

1. Activate `.venv` (back in the box).
2. Look before you train: fraud rate by merchant, with pandas.
3. Run `python3 chapter-02-a-model-you-can-trust/stage-1-local/train.py` (or `make local`).
4. Find the three verbs in the code: `fit`, `predict`, `f1_score`.
5. Read the scoreboard like a skeptic: the do-nothing model gets 0.973 accuracy and F1 0.000.
6. Write down the number to beat: the best F1.

## Checkpoint

`metrics.json` is saved, and `make check` (or `python3 -m unittest discover -s tests -k test_2`) says **OK**.

## Stuck?

| You see | Do this |
|---|---|
| `No module named pandas` or `sklearn` | Activate `.venv`, then `pip install -r requirements.txt` |
| `data/transactions.csv not found` | Run it from the repo root (`pwd` ends in `python-for-ai-ml`) |

## Recall question (opens Chapter 03)

*How can a model that never says "fraud" score 97%?* → Only 2.7% are fraud, so "not fraud" every time is right 97.3% of the time while catching nothing.
