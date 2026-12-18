# Chapter 14 · Ship the System

**Part 4 · AI/ML systems engineering** · Chapter 14 of 14 · about 80 minutes + capstone · Runs free on your laptop · Needs your `.venv` box

> Anyone can train a model. Engineers decide when it's safe to ship, and notice when it stops being safe.

**Today's phrase:** *Gate it. Smoke it. Watch it.*
**Big idea:** one command runs the whole system, and it **refuses to ship** a model that isn't good enough, can't serve, or was trained on a world that no longer exists.

## The two stages of this chapter

| Stage | Question | Command | Cost |
|---|---|---|---|
| **1. Do the lab** | Does the whole system train, gate, serve, check for drift and report, in one command? | `python3 -m fraudkit ship` | Free |
| **2. Check it** | Do my answers match? | `python3 check.py 14` | Free |

---

## Start here: a story

A team retrains their fraud model every Monday. One Monday, the data export is half empty.
The new model is terrible, but training "succeeded", no error, so it's shipped. For a week,
almost no fraud is caught.

**"What would have stopped it?"**

A **quality gate**: an automatic check that the new model beats the old baselines, or it isn't
shipped. Then a **smoke test**: send the service a few real requests before customers do. Then
**monitoring**: notice when live data stops looking like training data. Today you build all three.

## What you'll be able to do after this chapter

- Explain and build a quality gate, a smoke test and a drift check
- Retry flaky calls with exponential backoff, and know when **not** to retry
- Measure latency like an engineer (p50 and p95)
- Run, read and extend a complete AI/ML system end to end
- Plan your capstone: your own data, your own system

---

## New words

| Word | Meaning | Everyday comparison |
|---|---|---|
| **Pipeline** | The steps from raw data to a served model, run in order. | A factory line. |
| **Quality gate** | An automatic "pass or stop" check before shipping. | The inspector at the end of the line. |
| **Smoke test** | A quick check that a new service basically works. | Switching a new oven on before the dinner rush. |
| **Drift** | New data that no longer looks like the training data. | The map is out of date. |
| **Monitoring** | Watching a live system's numbers over time. | A car's dashboard. |
| **Backoff** | Waiting longer between each retry. | Knocking, then waiting longer before knocking again. |
| **p50 / p95** | The time half / 95% of requests finish within. | "Most deliveries arrive in 20 minutes; nearly all in 35." |
| **Artifact** | A file a pipeline produces: a model, a card, a report. | The finished product in the box. |

## Sections at a glance

| # | Section | Time |
|---|---|---|
| 01 | [The quality gate](#01--the-quality-gate) | ~10 min |
| 02 | [Drift: when the world changes](#02--drift-when-the-world-changes) | ~12 min |
| 03 | [Reliability: retries and latency](#03--reliability-retries-and-latency) | ~13 min |
| 04 | [Build it: ship the whole system](#04--build-it-ship-the-whole-system) | ~25 min |
| 05 | [The capstone: your own system](#05--the-capstone-your-own-system) | your project |

---

## 01 · The quality gate

Open [`fraudkit/pipeline.py`](../fraudkit/pipeline.py) and find `quality_gate`:

```python
def quality_gate(metrics: dict, min_f1: float) -> list[str]:
    """Return the list of reasons to REFUSE this model (empty list = ship it)."""
    f1 = metrics["random_forest"]["f1"]
    problems = []
    if f1 <= metrics["always_not_fraud"]["f1"]:
        problems.append(f"F1 {f1} does not beat the do-nothing model")
    if f1 <= metrics["hand_rules"]["f1"]:
        problems.append(f"F1 {f1} does not beat the hand-written rules ...")
    if f1 < min_f1:
        problems.append(f"F1 {f1} is below the minimum {min_f1}")
    return problems
```

Every lesson in the course, turned into a rule a machine enforces:

| Rule | Where you learned it |
|---|---|
| Beat the do-nothing model | Chapter 01's 97.3% trap, Chapter 09's Desert Forecaster |
| Beat your own hand-written rules | Chapter 06's rules, Chapter 09's rules vs model |
| Reach a minimum F1 (setting: `FRAUDKIT_MIN_F1`) | Chapter 12's settings |

If any rule fails, `train()` raises `QualityGateError` and **saves nothing**. The old model keeps
running. A pipeline that can say "no" is the difference between a demo and a system.

## 02 · Drift: when the world changes

```bash
python3 chapter-14-ship-the-system/stage-1-local/01_simulate_drift.py
```

A model only knows the world it was trained on. The script fakes **next month**: prices up 60%,
and 1 in 5 payments moved to 11 p.m. **You should see:**

```
same kind of data : false
next month        : true
  median_amount  ok=False  {'reference': 87.83, 'current': 138.26, 'change_pct': 57.4, 'ok': False}
  night_share    ok=False  {'reference': 0.079, 'current': 0.253, 'ok': False}
  merchant_mix   ok=True  {'largest_share_change': 0.011, 'ok': True}
```

The check in [`fraudkit/monitor.py`](../fraudkit/monitor.py) compares three simple numbers you
met in Chapter 08 (median amount, night share, merchant mix) between training data and new
data. **The model still answers when there's drift.** It just answers worse, silently. Only a
check like this notices. When drift is detected, teams investigate, then retrain on fresh data.

## 03 · Reliability: retries and latency

### Retry with backoff

```bash
python3 chapter-14-ship-the-system/stage-1-local/02_retry_with_backoff.py
```

```
attempt 1 failed (service busy); waiting 0.1s
attempt 2 failed (service busy); waiting 0.2s
scored!
```

Networks fail. The rule from Chapter 10, written as a reusable function:

| Do | Don't |
|---|---|
| Retry **temporary** problems (busy, timeout, dropped connection) | Retry permanent ones (bad password, bad input): they'll never work |
| Wait longer each time: 0.1s, 0.2s, 0.4s (**exponential backoff**) | Hammer a struggling server instantly |
| Stop after a few tries and fail loudly | Retry forever (Chapter 04's `while` loop with no exit) |

### Measure latency

```bash
python3 chapter-14-ship-the-system/stage-1-local/03_measure_latency.py      # needs: python3 -m fraudkit train (once)
```

**You should see** something like `p50: 10.2 ms   p95: 11.6 ms   slowest: 48.1 ms`. Your numbers
will differ: that's your computer's speed. **Why p95, not the average?** Users remember the slow
requests. If 1 in 20 is slow, the average hides it; p95 shows it. Real services promise a p95
(an **SLO**, service-level objective) and alarm when they miss it.

---

## 04 · Build it: ship the whole system

```bash
python3 -m fraudkit ship
```

That one command runs [`pipeline.ship()`](../fraudkit/pipeline.py):

```text
 data/transactions.csv
        │
  1 load + check   (data.py, schema.py)           Chapters 07, 11
  2 clean          (data.py)                      Chapter 08
  3 split          (model.py)                     Chapter 09
  4 train          (model.py)                     Chapter 09
  5 score vs baselines: do-nothing + your rules   Chapters 06, 09
  6 QUALITY GATE ── fail? stop, save nothing      Chapter 14
  7 save model + model card                       Chapter 13
  8 SMOKE TEST: start the API in memory,          Chapter 13
     send a risky, a calm and a bad payment
  9 DRIFT CHECK: training rows vs unseen rows     Chapter 14
 10 write artifacts/ship_report.json
```

**You should see** log lines for each step, then:

```json
{
  "model_version": "1.0.0+37312bb5",
  "smoke_test": {
    "health": "ok",
    "risky_payment_flagged": true,
    "calm_payment_flagged": false,
    "bad_input_rejected": true,
    "ok": true
  },
  "shipped": true
}
drift detected: False
full report -> artifacts/ship_report.json
```

Open `artifacts/ship_report.json`. One file answers every question a manager, an auditor or
an on-call engineer will ask: *which model, trained on what, how good, does it serve, is the
data still normal, did we ship it?*

### Watch the gate say no

```bash
FRAUDKIT_MIN_F1=0.9 FRAUDKIT_ARTIFACTS=artifacts_strict python3 -m fraudkit ship
```

(PowerShell: `$env:FRAUDKIT_MIN_F1="0.9"; $env:FRAUDKIT_ARTIFACTS="artifacts_strict"; py -m fraudkit ship`, then `Remove-Item Env:FRAUDKIT_MIN_F1, Env:FRAUDKIT_ARTIFACTS`.)

**You should see:** `error: model NOT saved: F1 0.381 is below the minimum 0.9`, and no
`artifacts_strict/model.joblib`. The gate did its job.

### Run every chapter, the way CI does

```bash
python3 check.py all
```

**You should see:** `14 of 14 chapters passed.` That's the same command the course's CI robot
runs on Mac, Windows and Linux, on two Python versions, every time the course changes. Your
whole journey, from `print("Hello, world!")` to a gated, served, monitored model, checked in one line.

### Check it (Stage 2)

```bash
python3 check.py 14
```

---

## 05 · The capstone: your own system

Pick any CSV with a yes/no column you care about: customer churn, loan approval, spam, a
machine failing. (Free public datasets: Kaggle, the UCI Machine Learning Repository.) Build it
the way you built fraudkit.

**Done means:**

| # | Requirement | Chapters |
|---|---|---|
| 1 | **Reproducible:** `.venv` + pinned `requirements.txt`; a stranger rebuilds it and gets your numbers | 07 |
| 2 | **Explored:** a profile with counts, blanks and the clues you found | 08 |
| 3 | **Honest:** a fair train/test split; precision, recall, F1; beats do-nothing **and** a simple hand rule | 06, 09 |
| 4 | **Organized:** a package with one job per module, a dataclass schema, named errors | 11 |
| 5 | **Tested:** at least 10 unit tests, including unhappy paths | 12 |
| 6 | **Served:** a FastAPI `/health` and `/predict` that refuse bad input | 13 |
| 7 | **Gated and watched:** a quality gate, a smoke test and a drift check | 14 |
| 8 | **Explained:** a plain-English summary from an AI, with its cost written down | 10 |

Easiest start: copy `fraudkit/` to `yourkit/`, then change `schema.py`, `features.py` and
`rules.py` for your data. Everything else mostly just works: that's the payoff of good structure.

---

## Your turn (10 minutes)

Add a **fourth** smoke test to `smoke_test()` in [`fraudkit/pipeline.py`](../fraudkit/pipeline.py):
`GET /health` must report the same `model_version` as the model card. Run `python3 -m fraudkit ship`.

## Self-check, from memory

**"Name the three checks `ship` runs before it says `shipped: true`, and what each protects against."**

<details><summary>Check yourself</summary>

The **quality gate** (a model that doesn't beat do-nothing, your rules, and the minimum F1 is never saved); the **smoke test** (a service that can't start, flag risky payments, pass calm ones or refuse bad input); the **drift check** (data that no longer looks like the training data).
</details>

## Recap · your win · the whole course

- ✅ **Part 1 · Python from zero:** values, decisions, lists, loops, dicts, functions, tests.
- ✅ **Part 2 · Real data:** files, errors, the box; pandas and NumPy.
- ✅ **Part 3 · Machine learning:** a model you can trust; an AI that explains it, with the cost written down.
- ✅ **Part 4 · Systems engineering:** packages, classes, tests, logs, settings, an API, a quality gate, drift monitoring.

You started with `print("Hello, world!")`. You finish with a system that learns, serves,
explains, tests itself and refuses to ship when it isn't good enough.

**"This is too hard" → "I built it."**

## Where this leads

| Next step | What it adds | Where |
|---|---|---|
| **Linux for AI/ML Systems** | The machines these programs run on: shells, processes, permissions, services | T2S membership |
| **Zero to AI/ML Systems Engineering** | This same fraud system as a full platform, plus Stage 3 (ship to a real cloud: Docker, CI/CD) and Stage 4 (harden it) | Starts at its Chapter 07 |
| **GPU Optimization, AI Agent Operations, Agent Cost Control** | Bigger models, agents, and the bill | T2S membership |

All in the T2S membership: [transformed2succeed.com/membership](https://www.transformed2succeed.com/membership).

---

## Appendix A · Exercises

**01 · Gate on recall.** A bank says: *"We must catch at least 80% of fraud."* Add a `min_recall` rule to `quality_gate` (and a setting `FRAUDKIT_MIN_RECALL`, default 0.8). Does today's model pass?

<details><summary>Solution</summary>

```python
if metrics["random_forest"]["recall"] < min_recall:
    problems.append(f"recall {metrics['random_forest']['recall']} is below {min_recall}")
```
Today's recall is 0.889, so it passes. Add the setting in `config.py` like Chapter 12's exercise 03, and pass it through `train()`.
</details>

**02 · Drift on a file.** Write a script (save it next to `01_simulate_drift.py`) that loads a new CSV and runs `drift_report(training_data, new_data)` on it. Test it with a copy of `transactions.csv` where you multiply every amount by 2 in pandas.

<details><summary>Solution</summary>

```python
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from fraudkit.data import clean, load_transactions
from fraudkit.monitor import drift_report

train = clean(load_transactions("data/transactions.csv"))
new = train.copy(); new["amount"] *= 2
print(drift_report(train, new)["drift_detected"])     # True
```
</details>

**03 · Retry only what's temporary.** In `02_retry_with_backoff.py`, add a `PermanentError` that is raised once; make sure `call_with_retry` does **not** retry it.

<details><summary>Solution</summary>

Don't catch it: only `except TemporaryError` retries. A `PermanentError` flies straight out on the first attempt, which is exactly what you want.
</details>

**04 · A slow request.** In `fraudkit/api.py`, log a `WARNING` when a request takes over 100 ms. Test it by adding `time.sleep(0.2)` temporarily.

<details><summary>Solution</summary>

```python
if latency_ms > 100:
    log.warning("slow request: %.1f ms", latency_ms)
```
</details>

## Appendix B · Glossary: every term from Chapter 14

| Term | Meaning |
|---|---|
| **Pipeline** | The ordered steps from raw data to a served model. |
| **Quality gate** | An automatic pass/stop check before shipping a model. |
| **Smoke test** | A few quick, real requests to check a service basically works. |
| **Drift** | Live data that no longer looks like training data. |
| **Monitoring** | Watching a system's numbers over time and alarming on changes. |
| **Exponential backoff** | Retrying with waits that double each time, up to a limit. |
| **Transient vs permanent error** | Might fix itself (retry) vs never will (fail at once). |
| **p50 / p95 latency** | The time 50% / 95% of requests finish within. |
| **SLO** | Service-level objective: a promised target, like "p95 under 100 ms". |
| **Artifact** | A file a pipeline produces: model, card, report. |
| **Ship report** | One JSON file recording what was trained, checked and shipped. |
| **CI** | Running every check automatically on every change. |
