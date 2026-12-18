# The Course Map

One problem, all course long: **spot card fraud in 5,000 payments** (`data/transactions.csv`,
made up but messy on purpose). Every chapter adds one piece. Every piece has three names:

- the **picture** (what it is like),
- the **plain words** (what it does), and
- the **real term** (what engineers call it, so you can search for it and say it in interviews).

```text
 PART 1 · PYTHON FROM ZERO           PART 2 · REAL DATA          PART 3 · MACHINE LEARNING        PART 4 · AI/ML SYSTEMS
 (plain Python, nothing to install)  (build the box)

 01 print & errors                   07 files + the box ──────▶  09 a model you can trust ──────▶ 11 the package (fraudkit)
 02 values & types                      summary.json                metrics.json                  12 tests · logs · settings
 03 decisions → hand-written rules   08 pandas + NumPy           10 an AI explains it             13 saved model + web API
 04 lists & loops                       profile.json                summary.md                    14 gate · smoke · drift
 05 dicts & JSON                                                                                     ship_report.json
 06 functions & tests                                                                                shipped: true
```

| Ch | Picture | Plain words | Real term | Your proof |
|:-:|---|---|---|---|
| 01 | The recipe | A program is a list of steps, run top to bottom | Script, interpreter, traceback | `hello_ai.py`: 5000 · 137 · 2.74% |
| 02 | Labelled boxes | Name values; know what kind they are | Variables, types, type conversion | `transaction_card.py` |
| 03 | The checklist | Let the program choose; write fraud rules by hand | Conditionals, boolean logic, rule-based system | `rule_checker.py`: T00007 → FLAG |
| 04 | The conveyor belt | Do the same steps for every item | Lists, iteration, comprehensions | `scan_payments.py`: 1 of 1 caught, 1 false alarm |
| 05 | The form | Keep each record's details together; send them as text | Dicts, nested data, JSON serialization | `merchant_report.py` (JSON) |
| 06 | The recipe book | Reusable, tested pieces; the threshold trade-off | Functions, pure functions, assertions, thresholds | `fraud_rules.py` threshold table |
| 07 | The box | A project anyone can rebuild, reading the real file | `venv`, pinned `requirements.txt`, CSV, exceptions, argparse | `summary.json`: 5,000 rows, 83 missing, 2.74% fraud |
| 08 | The magnifying glass | Look for the clues before you train | NumPy arrays, pandas DataFrames, EDA | `profile.json`: fraud is bigger and at night |
| 09 | The honest scoreboard | Teach the computer; test it fairly; beat your rules | Train/test split, `fit`/`predict`, precision, recall, F1, confusion matrix | `metrics.json`: F1 0.381 beats rules (0.356) and do-nothing (0) |
| 10 | The meter | Ask an AI to explain; write down the cost | LLM API, environment variables, tokens, retries | `summary.md` with tokens and cost |
| 11 | The toolbox | One job per file, one place per rule | Packages, modules, classes, dataclasses, type hints | `python3 -m fraudkit inspect` |
| 12 | The safety net | Catch mistakes, record what happened, settings outside code | `unittest`, logging, configuration | 14 passing unit tests (and yours) |
| 13 | The order counter | Save the model; let any program ask it | Serialization, model card, HTTP API, FastAPI, validation | `POST /predict` → `flagged: true` |
| 14 | The inspector | Refuse to ship weak models; notice when the world changes | Pipeline, quality gate, smoke test, drift monitoring, p95 latency | `ship_report.json`: `shipped: true` |

## The videos and slides

The videos and slides call three of these lessons **Module 1, 2 and 3**:

| Video / slides | Chapter |
|---|---|
| Module 1 · Python That Runs Anywhere | [07 · Files, Errors and the Box](chapter-07-files-errors-and-the-box) |
| Module 2 · A Model You Can Trust | [09 · A Model You Can Trust](chapter-09-a-model-you-can-trust) |
| Module 3 · Make It Explain Itself | [10 · Make It Explain Itself](chapter-10-make-it-explain-itself) |

## Where this course leads

- **Linux for AI/ML Systems** is the house these programs run in.
- **Zero to AI/ML Systems Engineering** turns the same fraud system into a whole platform, and adds
  Stages 3 and 4: ship to a real cloud, then harden it.
