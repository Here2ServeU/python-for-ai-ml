# Build-along sheet · Chapter 09 · A Model You Can Trust

| Field | |
|---|---|
| **Block added** | The honest scoreboard · *two models + your rules, scored fairly* · train/test split, `fit`/`predict`, accuracy vs precision/recall/F1 |
| **Where it lives** | Course map: Station 2: **prediction out** |
| **Today's phrase** | Don't trust the Desert Forecaster. |

## You do (one action per line)

1. Run `train.py`: the forest's F1 is 0.381.
2. Run `rules_vs_model.py`: your rules score 0.356 and beat logistic regression.
3. Read the confusion matrix: caught, missed, false alarms.
4. Write down 0.381: the number to beat.

## Checkpoint

`python3 check.py 9` says **✅ passed** (or `make check` in this folder). Tick it off in [PROGRESS.md](../../PROGRESS.md).

## Stuck?

| You see | Do this |
|---|---|
| Numbers differ slightly | Reinstall inside the box: `pip install -r requirements.txt` |
| `No module named sklearn` | Activate `.venv` |

## Recall question (opens Chapter 10)

*How can a model that never says fraud score 97%?* → Fraud is 2.7% of rows, so "never" is right 97.3% of the time.
