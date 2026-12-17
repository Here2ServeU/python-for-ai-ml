# Python for AI/ML

**From a raw CSV, to a model you can trust, to a plain-English summary with the cost written down.**

A three-chapter course by **Emmanuel Naweji** · Transformed 2 Succeed (T2S).

📚 **Part of the T2S course library at [transformed2succeed.com/membership](https://www.transformed2succeed.com/membership).**
Subscribe once and get access to **all** T2S courses.

Everything here is written in plain, everyday language. If a smart
12-year-old couldn't follow it, we wrote it wrong.

---

## The one picture to keep in your head

**Your program is a small assembly line with three stations.** One dataset goes in one end;
a summary anyone can read comes out the other.

```text
  data/transactions.csv
          │
   [01 Data in]          inspect_data.py  →  summary.json   Box it. Pin it. Rebuild it.
          │
   [02 Prediction out]   train.py         →  metrics.json   Don't trust the Desert Forecaster.
          │
   [03 Summary back]     explain.py       →  summary.md     Check the meter.
```

The same dataset is used in every chapter: `data/transactions.csv`, 5,000 card transactions
(made up, but messy like real data). See the [course map](COURSE_MAP.md).

## The three promises

1. **It runs anywhere.** A stranger can rebuild your project from `requirements.txt` and get your numbers.
2. **It is honest.** The model is scored on a fair test, and it must beat the do-nothing model.
3. **It is explained, with the price written down.** Every AI call records its tokens and its cost.

## The journey (3 chapters)

| Ch | Chapter | Phrase | You build | Saves |
|:-:|---|---|---|---|
| 01 | [Python That Runs Anywhere](chapter-01-python-that-runs-anywhere) | *Box it. Pin it. Rebuild it.* | A dataset inspector in plain Python | `summary.json` |
| 02 | [A Model You Can Trust](chapter-02-a-model-you-can-trust) | *Don't trust the Desert Forecaster.* | Two fraud models, scored honestly | `metrics.json` |
| 03 | [Make It Explain Itself](chapter-03-make-it-explain-itself) | *Check the meter.* | An AI explanation, with tokens and cost | `summary.md` |

The videos and slides call them **Module 1, 2 and 3**. Tick each one off in [PROGRESS.md](PROGRESS.md).

### Every chapter, the same two stages

| Stage | Question | Where | Cost |
|---|---|---|---|
| **1. Do the lab** | Does my script run and save its file? | Your laptop | Free (Chapter 03's real API call is optional; `--offline` is free) |
| **2. Check it** | Does every number match what the slides promise? | Your laptop | Free |

Every chapter has the same layout (see the [chapter template](docs/CHAPTER_TEMPLATE.md)).
On Mac, Linux and WSL, the same `make` shortcuts work everywhere: `make local`, `make check`.
**`make` is the shortcut, not the lesson.** Each README shows the plain `python3` / `py`
commands first, and Windows PowerShell users use those.

This is a foundations course. Stages 3 and 4 (ship to a real cloud, then harden it) begin in
*Zero to AI/ML Systems Engineering*, Chapter 07.

## Prerequisites

No IT experience needed. Watch the setup video for your computer first. It installs
everything this course needs:

| Your computer | Video | Length |
|---|---|---|
| Mac | [How to Install Git, Python and Visual Studio Code on Mac](https://www.youtube.com/watch?v=8ZIiXg4XOY0) | about 16 min |
| Windows | [How to Install Git, Python and Visual Studio Code on Windows](https://www.youtube.com/watch?v=f091sbQSv7I) | about 28 min |

## Start here: set up once (about 10 minutes)

New to the terminal? The full walk-through is in [START-HERE.md](START-HERE.md).

You need **Python 3.11+**, **Git** and a **terminal**.

| macOS · Terminal | Windows · PowerShell |
|---|---|
| `brew install python git` | `winget install Python.Python.3.12` |
| `brew install --cask visual-studio-code` | `winget install Git.Git` |
| `python3 --version && git --version` | `py --version; git --version` |

Official pages: [python.org/downloads](https://www.python.org/downloads/) · [git-scm.com/downloads](https://git-scm.com/downloads) · [venv docs](https://docs.python.org/3/library/venv.html)

## Quick start: box it, pin it, rebuild it

**macOS / Linux**

```bash
git clone https://github.com/Here2ServeU/python-for-ai-ml && cd python-for-ai-ml
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**Windows (PowerShell)**

```powershell
git clone https://github.com/Here2ServeU/python-for-ai-ml; cd python-for-ai-ml
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Your prompt now starts with `(.venv)`. That's how you know you're inside the box.

> **Windows tip:** if `Activate.ps1` is blocked, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then try again. Use `py` wherever the slides say `python3`.

## Run the whole course in one line

```bash
python3 chapter-01-python-that-runs-anywhere/stage-1-local/inspect_data.py && \
python3 chapter-02-a-model-you-can-trust/stage-1-local/train.py && \
python3 chapter-03-make-it-explain-itself/stage-1-local/explain.py --offline
```

You should see three files saved, in order: `summary.json` → `metrics.json` → `summary.md`. If a step fails, `&&` stops the rest, so you never pay to explain broken data.

### What you should see

Everyone has the same data file and the same versions, so everyone gets the same numbers.

**Chapter 01**
```
rows                       5000
missing_amount             83
fraud_rows                 137
fraud_rate_pct             2.74
fraud_rate_by_merchant_pct {'electronics': 4.6, 'fuel': 2.1, 'grocery': 2.1, 'online': 3.2, 'travel': 1.7}
saved -> summary.json
```

**Chapter 02**
```
loaded 5000 rows; 83 missing amounts
3933 train rows · 984 test rows
always_not_fraud       accuracy 0.973   f1 0.000
logistic_regression    accuracy 0.887   f1 0.302
random_forest          accuracy 0.921   f1 0.381
saved -> metrics.json
```

**Chapter 03 (offline)**
```
usage: input_tokens=88 output_tokens=77 · cost $0.00142  (offline estimate)
saved -> summary.md
```

## When something goes wrong

| You see | Fix |
|---|---|
| `ModuleNotFoundError: No module named 'pandas'` | You're outside the box. Activate `.venv`, then `pip install -r requirements.txt`. |
| `error: data/transactions.csv not found. Are you in the repo root?` | `cd` into the `python-for-ai-ml` folder (`pwd` must end in `python-for-ai-ml`). |
| `error: metrics.json not found` | Run Chapter 02 first: `python3 chapter-02-a-model-you-can-trust/stage-1-local/train.py`. |
| `error: ANTHROPIC_API_KEY is not set` | Use `--offline`, or set your key (see Chapter 03). |
| Numbers differ slightly from the slides | Reinstall inside the box: `pip install -r requirements.txt`. |
| `transactions.csv` got changed or deleted | Rebuild it: `python3 data/make_data.py`. |

## When something goes wrong

| You see | Fix |
|---|---|
| `ModuleNotFoundError: No module named 'pandas'` | You're outside the box. Activate `.venv`, then `pip install -r requirements.txt`. |
| `error: data/transactions.csv not found. Are you in the repo root?` | `cd` into the `python-for-ai-ml` folder (`pwd` must end in `python-for-ai-ml`). |
| `error: metrics.json not found` | Run Chapter 02 first: `python3 chapter-02-a-model-you-can-trust/stage-1-local/train.py`. |
| `error: ANTHROPIC_API_KEY is not set` | Use `--offline`, or set your key (see Chapter 03). |
| Numbers differ slightly from the slides | Reinstall inside the box: `pip install -r requirements.txt`. |
| `transactions.csv` got changed or deleted | Rebuild it: `python3 data/make_data.py`. |

## Check everything works (Stage 2, all chapters)

```bash
python3 -m unittest discover -s tests -v     # or: make check
```

This runs all three chapters in a temporary folder and checks every number the slides promise.

## Capstone

Pick any CSV with a yes/no column you care about (churn, loan approval, spam). Make it:

- **Reproducible:** venv + `requirements.txt`; a stranger can rebuild it.
- **Honest:** a fair quiz (train/test split); F1 beats the do-nothing model.
- **Explained:** a plain-English summary from an AI, with its cost written down.

## How to read this repo

```
python-for-ai-ml/
├── START-HERE.md             # set up your computer, once
├── COURSE_MAP.md             # the assembly line: every station, its picture, its real name
├── PROGRESS.md               # tick each chapter as it turns green
├── GLOSSARY.md               # where every new word is explained
├── CHANGELOG.md              # what changed, and when
├── Makefile                  # make box · make run · make check
├── data/
│   ├── transactions.csv      # 5,000 rows: txn_id, amount, merchant, hour, is_fraud
│   └── make_data.py          # rebuilds transactions.csv exactly (fixed seed)
├── chapter-01-python-that-runs-anywhere/
│   ├── README.md             # the lesson, step by step
│   ├── Makefile              # make local · make check
│   ├── stage-1-local/        # inspect_data.py
│   └── docs/build-along.md   # one-page sheet: steps, checkpoint, stuck cards, recall
├── chapter-02-a-model-you-can-trust/    # same layout · train.py
├── chapter-03-make-it-explain-itself/   # same layout · explain.py
├── tests/test_course.py      # Stage 2: checks every number the slides promise
├── docs/CHAPTER_TEMPLATE.md  # the layout every chapter follows
├── modules/                  # old paths from the videos; they run the chapter scripts
├── requirements.txt          # the recipe card: every tool + exact version
├── .env.example              # where your API key goes (never in code)
└── .gitignore                # keeps .venv, outputs and secrets out of Git
```

## Get every course

This repo is one course in the **Transformed 2 Succeed (T2S)** membership.
Subscribe at **[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**
for all T2S courses, and new chapters and courses as they're released.

---

Created by Emmanuel Naweji · [Here2ServeU](https://github.com/Here2ServeU) · Transformed2Succeed (T2S)
