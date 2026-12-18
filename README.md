# Python for AI/ML

**Never written a line of code? Start here. Finish by shipping a real AI/ML system.**

A 14-chapter course by **Emmanuel Naweji** · Transformed 2 Succeed (T2S).

📚 **Part of the T2S course library at [transformed2succeed.com/membership](https://www.transformed2succeed.com/membership).**
Subscribe once and get access to **all** T2S courses.

Everything here is written in plain, everyday language. If a smart
12-year-old couldn't follow it, we wrote it wrong.

---

## Who this is for

- **Complete beginners.** You've never heard of Python, a terminal or a variable. That's fine: Chapter 01 starts at "what is a program?".
- **People heading into AI/ML.** Every example, from the first `print()`, is about one real problem: catching card fraud.
- **Future AI/ML systems engineers.** You don't stop at "the model works". You finish with tests, logs, settings, an API, a quality gate and drift monitoring: the things that keep AI working in the real world.

## What you'll build

One dataset, one problem, all course long: **5,000 card payments, 137 of them fraud** (made up,
but messy like real data). Each chapter adds one piece, until it's a complete system:

```text
                        data/transactions.csv
                                 │
 Part 1 · Python from zero       ▼
   01 hello_ai.py         print a first report
   02 transaction_card    one payment, in code
   03 rule_checker        hand-written fraud rules  ◄── the oldest kind of AI
   04 scan_payments       ...for many payments
   05 merchant_report     ...grouped, as JSON
   06 fraud_rules         ...as tested functions
                                 │
 Part 2 · Real data              ▼
   07 inspect_data        read the real file, inside a rebuildable box   → summary.json
   08 explore_data        pandas + NumPy: find the clues                 → profile.json
                                 │
 Part 3 · Machine learning       ▼
   09 train               a model, scored honestly vs your rules         → metrics.json
   10 explain             an AI explains it, with the cost written down  → summary.md
                                 │
 Part 4 · AI/ML systems          ▼
   11 fraudkit/           a real package: modules, classes, schemas
   12   + tests, logs, settings
   13   + saved model, model card, web API         python3 -m fraudkit serve
   14   + quality gate, smoke test, drift check    python3 -m fraudkit ship  → shipped: true
```

## The journey (14 chapters, 4 parts)

| Ch | Chapter | Phrase | You build | Installs? |
|:-:|---|---|---|---|
| | **Part 1 · Python from zero** | | | |
| 01 | [Hello, Python](chapter-01-hello-python) | *Type it. Run it. Read it.* | Your first program, and reading errors | None |
| 02 | [Values and Variables](chapter-02-values-and-variables) | *Name it. Type it. Convert it.* | One payment, described in code | None |
| 03 | [Making Decisions](chapter-03-making-decisions) | *Ask a question. Choose a path.* | A rule-based fraud checker | None |
| 04 | [Lists and Loops](chapter-04-lists-and-loops) | *Write it once. Run it for every one.* | Scan ten payments, count mistakes | None |
| 05 | [Dictionaries and JSON](chapter-05-dictionaries-and-json) | *Label it. Group it. Send it.* | A merchant report, as JSON | None |
| 06 | [Functions](chapter-06-functions) | *Name it. Test it. Reuse it.* | Tested rules + the threshold trade-off | None |
| | **Part 2 · Real data** | | | |
| 07 | [Files, Errors and the Box](chapter-07-files-errors-and-the-box) | *Box it. Pin it. Rebuild it.* | Read 5,000 rows; a rebuildable project | **Build the box** |
| 08 | [pandas and NumPy](chapter-08-pandas-and-numpy) | *Look before you learn.* | A dataset profile: the clues a model can learn | Box |
| | **Part 3 · Machine learning** | | | |
| 09 | [A Model You Can Trust](chapter-09-a-model-you-can-trust) | *Don't trust the Desert Forecaster.* | Models vs your rules, scored honestly | Box |
| 10 | [Make It Explain Itself](chapter-10-make-it-explain-itself) | *Check the meter.* | An AI explanation, with tokens and cost | Box (key optional) |
| | **Part 4 · AI/ML systems engineering** | | | |
| 11 | [Organize Like an Engineer](chapter-11-organize-like-an-engineer) | *One job per file.* | The `fraudkit` package | Box |
| 12 | [Code That Stays Working](chapter-12-code-that-stays-working) | *Test it. Log it. Configure it.* | Unit tests, logging, settings | Box |
| 13 | [Serve the Model](chapter-13-serve-the-model) | *Train once. Serve many.* | A saved model + a FastAPI service | Box |
| 14 | [Ship the System](chapter-14-ship-the-system) | *Gate it. Smoke it. Watch it.* | One command: train, gate, serve, watch | Box |

**Chapters 01-07 need nothing but Python.** Chapter 07 builds your project "box" (`.venv`), and
everything after uses it. See the [course map](COURSE_MAP.md), and tick chapters off in [PROGRESS.md](PROGRESS.md).

> **Watching the videos?** They call the original lessons **Module 1, 2 and 3**. Those are now
> Chapters **07, 09 and 10**, unchanged, with every number the same. The old commands still work: see [modules/](modules/).

### Every chapter, the same two stages

| Stage | Question | Command |
|---|---|---|
| **1. Do the lab** | Does my code run and give the answer? | The `python3 ...` command at the top of each chapter |
| **2. Check it** | Did I get exactly the right numbers? | `python3 check.py 3` (any chapter number) |

Every chapter has the same layout (see the [chapter template](docs/CHAPTER_TEMPLATE.md)): a story,
new words, small lessons you run, a build, "break it on purpose", exercises **with solutions**, a
self-check, and "where this shows up in real AI systems".

## Start here

1. **Set up your computer** (about 15 minutes): [START-HERE.md](START-HERE.md). It installs Python, Git and VS Code, and downloads the course.
2. **Open [Chapter 01](chapter-01-hello-python/README.md).**

That's it. Every chapter tells you exactly what to type and exactly what you should see.

| Your computer | Setup video | Length |
|---|---|---|
| Mac | [How to Install Git, Python and Visual Studio Code on Mac](https://www.youtube.com/watch?v=8ZIiXg4XOY0) | about 16 min |
| Windows | [How to Install Git, Python and Visual Studio Code on Windows](https://www.youtube.com/watch?v=f091sbQSv7I) | about 28 min |

## Quick start (if you've done this before)

```bash
git clone https://github.com/Here2ServeU/python-for-ai-ml && cd python-for-ai-ml
python3 check.py 1                               # Chapters 01-07 need nothing else
python3 -m venv .venv && source .venv/bin/activate   # Windows: py -m venv .venv; .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python3 check.py all                             # 14 of 14 chapters passed.
python3 -m fraudkit ship                         # the finished system
```

Windows: use `py` wherever you see `python3`. If `Activate.ps1` is blocked, run
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once.

## When something goes wrong

| You see | Fix |
|---|---|
| `No such file or directory` / `can't open file` | You're in the wrong folder. `cd python-for-ai-ml` (`pwd` must end in `python-for-ai-ml`). |
| `python3: command not found` (Windows) | Use `py` instead of `python3`. |
| `ModuleNotFoundError: No module named 'pandas'` (or `fastapi`, `sklearn`…) | You're outside the box. Activate `.venv`, then `pip install -r requirements.txt` (Chapter 07). |
| `⏸ Chapter NN: checks skipped` | Same thing: that chapter needs the box. |
| `error: metrics.json not found` | Run Chapter 09 first: `python3 chapter-09-a-model-you-can-trust/stage-1-local/train.py`. |
| `error: ANTHROPIC_API_KEY is not set` | Use `--offline`, or set your key (Chapter 10). |
| `error: no model in artifacts/` | Train one: `python3 -m fraudkit train` (Chapter 13). |
| `address already in use` | A server is still running. `Ctrl + C` it, or add `--port 8001`. |
| Numbers differ slightly from the course | Reinstall inside the box: `pip install -r requirements.txt`. |
| `transactions.csv` got changed or deleted | Rebuild it exactly: `python3 data/make_data.py`. |
| Anything else | Read the **last line** of the error first (Chapter 01). Then search it, or post it exactly. |

## How to read this repo

```
python-for-ai-ml/
├── START-HERE.md             # set up your computer, once
├── COURSE_MAP.md             # the whole journey on one page
├── PROGRESS.md               # tick each chapter as it turns green
├── GLOSSARY.md               # every new word, in plain English
├── check.py                  # python3 check.py 3 · python3 check.py all
├── chapter-01-hello-python/  # ...through chapter-14-ship-the-system/
│   ├── README.md             # the lesson, step by step, with exercises and solutions
│   ├── Makefile              # make local · make check (optional shortcuts)
│   ├── stage-1-local/        # the scripts you run: small lessons + the chapter build
│   └── docs/build-along.md   # one-page sheet: steps, checkpoint, stuck cards, recall
├── fraudkit/                 # the finished system (Chapters 11-14): python3 -m fraudkit --help
├── data/
│   ├── transactions.csv      # 5,000 rows: txn_id, amount, merchant, hour, is_fraud
│   └── make_data.py          # rebuilds transactions.csv exactly (fixed seed)
├── tests/                    # Stage 2: one test file per chapter
├── docs/
│   ├── CHEATSHEET.md         # all the Python in this course, on one page
│   └── CHAPTER_TEMPLATE.md   # the layout every chapter follows
├── modules/                  # old paths from the videos; they run the chapter scripts
├── requirements.txt          # the recipe card: every tool + exact version
├── .env.example              # where your API key goes (never in code)
└── .github/workflows/ci.yml  # the robot that checks every chapter on Mac, Windows and Linux
```

## Get every course

This repo is one course in the **Transformed 2 Succeed (T2S)** membership.
Subscribe at **[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**
for all T2S courses, and new chapters and courses as they're released.

---

Created by Emmanuel Naweji · [Here2ServeU](https://github.com/Here2ServeU) · Transformed2Succeed (T2S)
