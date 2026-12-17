# The Course Map: the assembly line

Everything in this course is one small program with three stations. One dataset goes in;
a summary anyone can read comes out. Each chapter adds **one station**. Every station has three names:

- the **picture** (what it is like on the line),
- the **plain words** (what it does), and
- the **real term** (what engineers call it, so you can search for it and say it in interviews).

```text
  data/transactions.csv  (5,000 card payments, messy on purpose)
          │
   ┌──────▼───────────┐     ┌──────────────────┐     ┌──────────────────┐
   │ 01 Data in       │ ──▶ │ 02 Prediction out│ ──▶ │ 03 Summary back  │
   │ summary.json     │     │ metrics.json     │     │ summary.md       │
   └──────────────────┘     └──────────────────┘     └──────────────────┘
     Box it. Pin it.          Don't trust the          Check the meter.
     Rebuild it.              Desert Forecaster.
```

| Ch | Picture | Plain words | Real term | Your proof |
|:-:|---|---|---|---|
| 01 | The box | A project anyone can rebuild, and a first look at the data | Virtual environment (`venv`), pinned `requirements.txt`, CSV, JSON | `summary.json`: 5,000 rows, 83 missing, 2.74% fraud |
| 02 | The honest scoreboard | Teach the computer to spot fraud, then test it fairly | pandas, train/test split, `fit` / `predict`, accuracy vs F1 | `metrics.json`: F1 beats the do-nothing model |
| 03 | The meter | Ask an AI to explain the results, and write down what it cost | LLM API, keys in environment variables, input/output tokens, cost | `summary.md` with tokens and cost |

## Where this course leads

- **Linux for AI/ML Systems** is the house these programs run in.
- **Zero to AI/ML Systems Engineering** turns the same fraud check into a whole platform, and adds
  Stages 3 and 4: ship to a real cloud, then harden it.
