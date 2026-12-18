# Chapter 05 · Dictionaries and JSON

**Part 1 · Python from zero** · Chapter 5 of 14 · about 55 minutes · Runs free on your laptop · Nothing to install but Python

> Every AI service on the internet talks in one shape: labels and values.

**Today's phrase:** *Label it. Group it. Send it.*
**Big idea:** a dictionary stores values by label. A list of dictionaries is a table. JSON is how programs send them.

## The two stages of this chapter

| Stage | Question | Command | Cost |
|---|---|---|---|
| **1. Do the lab** | Can I group payments by merchant and print JSON? | `python3 chapter-05-dictionaries-and-json/stage-1-local/merchant_report.py` | Free |
| **2. Check it** | Do my answers match? | `python3 check.py 5` | Free |

---

## Start here: a story

In Chapter 04, row 7 was spread across five lists: `txn_ids[6]`, `amounts[6]`, `merchants[6]`…
Delete one item from one list by mistake, and every row after it is silently wrong.

**"Isn't there a way to keep each payment's details together?"**

Yes: a **dictionary**. One payment, all its details, each with a label. It's also exactly how
Claude, ChatGPT, every web API and your fraud service in Chapter 13 send data back and forth.

## What you'll be able to do after this chapter

- Create, read, change and loop over dictionaries
- Store a table as a list of dictionaries
- Count and total **by group** (the most useful pattern in data work)
- Turn Python data into JSON text and back

---

## New words

| Word | Meaning | Everyday comparison |
|---|---|---|
| **Dictionary (dict)** | Values stored under labels: `{"amount": 415.22}`. | A form with labelled boxes. |
| **Key** | The label. | The box's label: "Amount". |
| **Value** | What's stored under the key. | What's written in the box. |
| **Record** | All the details of one thing (one payment). | One filled-in form. |
| **JSON** | A text format for sending dicts and lists between programs. | A letter everyone can read. |
| **Nested** | Data inside data: a dict whose values are dicts. | Folders inside folders. |

## Sections at a glance

| # | Section | Time |
|---|---|---|
| 01 | [Dictionaries](#01--dictionaries) | ~12 min |
| 02 | [A list of dicts is a table](#02--a-list-of-dicts-is-a-table) | ~12 min |
| 03 | [JSON: how programs talk](#03--json-how-programs-talk) | ~10 min |
| 04 | [Build it: a merchant report](#04--build-it-a-merchant-report) | ~15 min |

---

## 01 · Dictionaries

```bash
python3 chapter-05-dictionaries-and-json/stage-1-local/01_dictionaries.py
```

```python
txn = {"txn_id": "T00004", "amount": 415.22, "merchant": "electronics", "hour": 9, "is_fraud": 0}
```

| Code | What it does |
|---|---|
| `txn["amount"]` | read by label → `415.22` |
| `txn["hour"] = 10` | change a value |
| `txn["checked"] = True` | add a new label |
| `"amount" in txn` | does this label exist? → `True` |
| `txn.get("country", "unknown")` | read **safely**: if the label is missing, use the fallback |
| `for key, value in txn.items():` | loop over every label and its value |

**List or dict?** A list answers *"what's in position 3?"* A dict answers *"what's the amount?"*
Use a dict when things have names.

> `txn["country"]` on a missing label is a `KeyError`. Use `.get()` when a label might not be there.

## 02 · A list of dicts is a table

```bash
python3 chapter-05-dictionaries-and-json/stage-1-local/02_list_of_dicts.py
```

```python
rows = [
    {"txn_id": "T00004", "amount": 415.22, "merchant": "electronics", "is_fraud": 0},
    {"txn_id": "T00007", "amount": None,   "merchant": "electronics", "is_fraud": 1},
    {"txn_id": "T00008", "amount": 62.79,  "merchant": "grocery",     "is_fraud": 0},
]
rows[1]["txn_id"]       # row 1, column "txn_id" -> "T00007"
```

**One dict per row. Each key is a column.** This is the shape of almost all data in AI, and
when you load a CSV file in Chapter 07, this is exactly what you'll get.

### The grouping pattern

```python
counts = {}
for r in rows:
    m = r["merchant"]
    counts[m] = counts.get(m, 0) + 1      # first time we see m: start from 0
print(counts)                             # {'electronics': 2, 'grocery': 1}
```

*"For each row, look at its merchant, and add 1 to that merchant's count."* Learn this pattern
by heart. "Fraud rate per merchant", "spend per customer", "errors per hour": it's always this.
(In Chapter 08, pandas does it in one line: `groupby`. You'll know what it's doing.)

## 03 · JSON: how programs talk

```bash
python3 chapter-05-dictionaries-and-json/stage-1-local/03_json.py
```

**JSON** (JavaScript Object Notation) is text that looks almost exactly like Python dicts and
lists. Any program in any language can read it, so it's how web services, AI APIs, and config
files share data.

```python
import json                        # import = bring in a tool that comes with Python

text = json.dumps(txn)             # Python dict -> JSON text   ("dump to string")
back = json.loads(text)            # JSON text -> Python dict   ("load from string")
print(json.dumps(txn, indent=2))   # pretty-printed, for humans
```

| Python | JSON |
|---|---|
| `{"a": 1}` dict | `{"a": 1}` object |
| `[1, 2]` list | `[1, 2]` array |
| `True` / `False` | `true` / `false` |
| `None` | `null` |
| `"text"` | `"text"` (always **double** quotes) |

When you call Claude in Chapter 10, your message is sent as JSON, and the reply comes back as
JSON. When your fraud API answers in Chapter 13, it answers in JSON. Same shape, everywhere.

---

## 04 · Build it: a merchant report

[`stage-1-local/merchant_report.py`](stage-1-local/merchant_report.py) holds the same 10 payments
as Chapter 04, now as a **list of dicts**. It groups them by merchant (a **dict of dicts**) and
prints the report as JSON.

```bash
python3 chapter-05-dictionaries-and-json/stage-1-local/merchant_report.py
```

**You should see** (the start of it):

```json
{
  "rows": 10,
  "fraud_rows": 1,
  "by_merchant": {
    "electronics": {
      "payments": 3,
      "fraud": 1,
      "total_amount": 642.86,
      "missing_amount": 1
    },
    "fuel": {
      "payments": 2,
      ...
```

Read the grouping loop slowly. It's the Section 02 pattern, with more totals:

```python
report = {}
for r in rows:
    m = r["merchant"]
    if m not in report:                          # first time: make an empty "folder"
        report[m] = {"payments": 0, "fraud": 0, "total_amount": 0.0, "missing_amount": 0}
    report[m]["payments"] += 1                   # += 1 means: add 1 to what's there
    ...
```

`report["electronics"]["payments"]` reads as *"in the electronics folder, the payments box"*.
That's **nested** data, and JSON handles it naturally.

### Check it (Stage 2)

```bash
python3 check.py 5
```

---

## Break it on purpose

1. In `01_dictionaries.py`, add `print(txn["country"])`. Run it.
2. In `merchant_report.py`, delete the line `if m not in report:` and the line under it. Run it.

<details><summary>What you'll see</summary>

1. `KeyError: 'country'`. Fix: `txn.get("country", "unknown")`.
2. `KeyError: 'online'`: you tried to add to a merchant's totals before creating its folder. That's why the `if m not in report` check comes first.
</details>

## Your turn (5 minutes)

Add a `"fraud_rate_pct"` to each merchant in the report: `fraud / payments * 100`, rounded to 1 place. Put it in the same loop that rounds `total_amount`.

## Self-check, from memory

**"How do you read a missing key safely? And what do Python's `True` and `None` become in JSON?"**

<details><summary>Check yourself</summary>

`.get("key", fallback)`. In JSON, `True` becomes `true` and `None` becomes `null`.
</details>

## Recap · your win

- ✅ **Dicts** store values by label; `.get()` reads safely.
- ✅ **A list of dicts is a table**: one dict per row.
- ✅ **The grouping pattern**: `counts[k] = counts.get(k, 0) + 1`.
- ✅ **JSON** sends dicts and lists between programs: `json.dumps` / `json.loads`.

## Where this shows up in real AI systems

Every request to an AI model is JSON in, JSON out. Model settings, experiment results and model
"cards" (Chapter 13) are JSON files. Logs from production systems are often one JSON dict per
line, so tools can group and count them. Exactly what you did today.

**Next · [Chapter 06: Functions](../chapter-06-functions/README.md).**
Package your rules into reusable, testable pieces, and measure the trade-off between catching fraud and annoying customers.

---

## Appendix A · Exercises

**01 · Build a record.** Make a dict for T00098 (amount 909.98, electronics, hour 1, fraud 1). Print its merchant and amount with an f-string.

<details><summary>Solution</summary>

```python
txn = {"txn_id": "T00098", "amount": 909.98, "merchant": "electronics", "hour": 1, "is_fraud": 1}
print(f"{txn['merchant']}: ${txn['amount']}")
```
Note the **single** quotes inside the f-string's double quotes.
</details>

**02 · Count by hour.** Using `rows` from `merchant_report.py`, count how many payments happen in each hour.

<details><summary>Solution</summary>

```python
by_hour = {}
for r in rows:
    by_hour[r["hour"]] = by_hour.get(r["hour"], 0) + 1
print(by_hour)
```
</details>

**03 · Pick the IDs.** With a comprehension, list the `txn_id` of every row whose amount is known and over 100.

<details><summary>Solution</summary>

```python
ids = [r["txn_id"] for r in rows if r["amount"] is not None and r["amount"] > 100]
print(ids)     # ['T00002', 'T00004', 'T00005']
```
</details>

**04 · JSON round trip.** Turn your T00098 dict into JSON text, then back into a dict. Is the result `==` the original?

<details><summary>Solution</summary>

```python
import json
same = json.loads(json.dumps(txn)) == txn
print(same)     # True
```
</details>

## Appendix B · Glossary: every term from Chapter 05

| Term | Meaning |
|---|---|
| **Dictionary (dict)** | Values stored under keys: `{"amount": 415.22}`. |
| **Key / value** | The label, and what's stored under it. |
| **`.get(key, fallback)`** | Read a key safely. |
| **`.items()`** | Loop over keys and values together. |
| **KeyError** | The error for reading a key that isn't there. |
| **Record** | One row's details, as a dict. |
| **List of dicts** | A table: one dict per row. |
| **Nested data** | Dicts or lists inside dicts or lists. |
| **Grouping pattern** | `d[k] = d.get(k, 0) + 1`: count or total by group. |
| **`+=`** | Add to what's already there: `x += 1`. |
| **import** | Bring in a tool: `import json`. |
| **JSON** | Text format for data between programs. `json.dumps` / `json.loads`. |
