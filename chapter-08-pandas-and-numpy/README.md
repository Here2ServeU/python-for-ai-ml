# Chapter 08 · pandas and NumPy

**Part 2 · Real data** · Chapter 8 of 14 · about 55 minutes · Runs free on your laptop · Needs your `.venv` box from Chapter 07

> Every data scientist's first hour on a new dataset looks the same. Today you learn that hour.

**Today's phrase:** *Look before you learn.*
**Big idea:** pandas does table work in one line; NumPy does math on whole columns at once. Explore the data before you train anything.

## The two stages of this chapter

| Stage | Question | Command | Cost |
|---|---|---|---|
| **1. Do the lab** | Does pandas agree with Chapter 07, and what patterns does it find? | `python3 chapter-08-pandas-and-numpy/stage-1-local/explore_data.py` | Free |
| **2. Check it** | Do my answers match? | `python3 check.py 8` | Free |

Inside your box first: `source .venv/bin/activate` (Windows: `.venv\Scripts\Activate.ps1`). Look for `(.venv)`.

---

## Start here: a story

In Chapter 07 you wrote about 40 lines of plain Python to count rows, blanks and fraud.
A data scientist does the same in four lines, then spends the rest of the hour asking better
questions: *Are fraud payments bigger? Do they happen at night?*

**"If pandas is so much shorter, why did we write it by hand first?"**

Because now you know what those four lines are doing. When pandas gives a strange answer
(and one day it will), you'll know how to check it.

## What you'll be able to do after this chapter

- Explain why NumPy arrays are fast, and do math on a whole column at once
- Load a CSV into a pandas DataFrame and look at it (`shape`, `head`, `dtypes`)
- Filter, count missing values, group and clean, in one line each
- Explore a dataset for patterns a model could learn
- Cross-check two methods: if they disagree, one has a bug

---

## New words

| Word | Meaning | Everyday comparison |
|---|---|---|
| **NumPy** | A package for fast math on whole lists of numbers. | A calculator that does a whole column at once. |
| **Array** | NumPy's list: every item the same type, built for speed. | A row of identical boxes. |
| **Vectorized** | Math on a whole array without writing a loop. | Stamping every envelope at once. |
| **pandas** | A package for tables, built on NumPy. | Excel, controlled by code. |
| **DataFrame** | A pandas table: rows and named columns. | A spreadsheet. |
| **Series** | One column of a DataFrame. | One spreadsheet column. |
| **EDA** | Exploratory Data Analysis: looking for patterns before modelling. | Reading the map before the trip. |

## Sections at a glance

| # | Section | Time |
|---|---|---|
| 01 | [NumPy: math on a whole column](#01--numpy-math-on-a-whole-column) | ~10 min |
| 02 | [pandas: a spreadsheet in Python](#02--pandas-a-spreadsheet-in-python) | ~10 min |
| 03 | [Filter, count, group, clean](#03--filter-count-group-clean) | ~15 min |
| 04 | [Build it: profile the dataset](#04--build-it-profile-the-dataset) | ~15 min |

---

## Before you start: check your box

```bash
source .venv/bin/activate          # Windows: .venv\Scripts\Activate.ps1
python3 -c "import pandas, numpy; print(pandas.__version__, numpy.__version__)"
```

**You should see:** `3.0.5 2.3.5`. `No module named pandas`? You're outside the box, or haven't
installed yet: `pip install -r requirements.txt` (Chapter 07, step 3).

---

## 01 · NumPy: math on a whole column

```bash
python3 chapter-08-pandas-and-numpy/stage-1-local/01_numpy_arrays.py
```

```python
import numpy as np

amounts = np.array([68.97, 227.64, 52.12, 415.22, 129.45])
amounts * 100              # [ 6897. 22764.  5212. 41522. 12945.]   every item, no loop
amounts > 100              # [False  True False  True  True]         every item asked
amounts[amounts > 100]     # [227.64 415.22 129.45]                  keep only the Trues
amounts.mean()             # 178.68
```

| Plain Python (Chapter 04) | NumPy |
|---|---|
| `[a * 100 for a in amounts]` | `amounts * 100` |
| `[a for a in amounts if a > 100]` | `amounts[amounts > 100]` |
| `sum(amounts) / len(amounts)` | `amounts.mean()` |

**Why it matters for AI:** NumPy does the loop in fast compiled code, often 50-100× faster than
a Python loop. A model with millions of numbers is only possible because of this. pandas,
scikit-learn and PyTorch are all built on NumPy arrays.

`np.log1p(amounts)` squashes big numbers (a "log"). It stops one $8,000 purchase from
drowning out a thousand $50 ones. You'll see this trick in real feature engineering.

## 02 · pandas: a spreadsheet in Python

```bash
python3 chapter-08-pandas-and-numpy/stage-1-local/02_pandas_dataframe.py
```

```python
import pandas as pd

df = pd.read_csv("data/transactions.csv")   # one line replaces Chapter 07's loader
df.shape                  # (5000, 5): rows, columns
df.head(3)                # the first 3 rows
df.dtypes                 # each column's type
df["amount"]              # one column (a Series)
df.loc[0, "merchant"]     # one cell: row 0, column "merchant"
```

Look at `df.dtypes`: `amount` is `float64` and `hour` is `int64`. **pandas converted the text
for you**, and turned the blanks into `NaN` ("not a number"), pandas' version of `None`.
Chapter 02's type conversion, done automatically. (That's convenient, and also why you should
always check `dtypes`: pandas guesses, and guesses can be wrong.)

## 03 · Filter, count, group, clean

```bash
python3 chapter-08-pandas-and-numpy/stage-1-local/03_filter_group_clean.py
```

| Move | pandas | What you wrote by hand before |
|---|---|---|
| **Filter** | `df[df["is_fraud"] == 1]` | a comprehension with `if` (Ch 04) |
| **Filter on two things** | `df[(df["hour"] < 3) & (df["merchant"] == "electronics")]` | `and` (Ch 03) |
| **Count blanks** | `df.isna().sum()` | a counter loop (Ch 04) |
| **Group** | `df.groupby("merchant")["is_fraud"].mean()` | the grouping pattern (Ch 05) |
| **Clean** | `df.dropna(subset=["amount"])` | skipping `None` (Ch 04) |

> ⚠️ Inside pandas filters, use `&` for "and", `|` for "or", `~` for "not", and wrap each
> question in brackets. Plain `and` / `or` give a confusing `ValueError`.

---

## 04 · Build it: profile the dataset

[`stage-1-local/explore_data.py`](stage-1-local/explore_data.py) does two jobs:

1. **Cross-check:** compute Chapter 07's numbers again, with pandas. They **must** match.
2. **Explore:** compare fraud and honest payments to find patterns a model could learn.

```bash
python3 chapter-08-pandas-and-numpy/stage-1-local/explore_data.py
```

**You should see:**

```
rows                       5000
missing_amount             83
fraud_rows                 137
fraud_rate_pct             2.74
fraud_rate_by_merchant_pct {'electronics': 4.6, 'fuel': 2.1, 'grocery': 2.1, 'online': 3.2, 'travel': 1.7}
median_amount              {'fraud': 294.39, 'not_fraud': 85.55}
night_share_pct            {'fraud': 73.7, 'not_fraud': 6.1}
log_amount_range           [1.86, 8.36]
saved -> profile.json
```

**Read it like a detective:**

| Finding | What it means for a model |
|---|---|
| First 5 lines = Chapter 07 exactly | Two methods agree, so we trust both. |
| Fraud's middle amount is **$294**, honest is **$86** | Amount is a strong clue. |
| **74%** of fraud happens at night, vs **6%** of honest payments | Hour is a very strong clue. |
| Electronics has 2-3× the fraud rate of travel | Merchant is a useful clue. |

Your Chapter 03 rules guessed these three clues from common sense. The data **confirms** them.
In Chapter 09, a model will learn **how much** each clue matters, by itself.

> **Why the median, not the average?** A few huge purchases pull the average up. The median is
> the middle value, so one $8,000 TV can't distort it. Use the median for money.

### Check it (Stage 2)

```bash
python3 check.py 8
```

---

## Break it on purpose

In `03_filter_group_clean.py`, change `&` to `and` in the `night_electronics` line. Run it.

<details><summary>What you'll see</summary>

`ValueError: The truth value of a Series is ambiguous.` `and` asks one yes/no question about the
whole column, which makes no sense. `&` asks the question **row by row**. Change it back.
</details>

## Your turn (5 minutes)

Using pandas in the Python shell (type `python3`, then `import pandas as pd`, then load the file),
find the **riskiest hour**: `df.groupby("hour")["is_fraud"].mean().sort_values().tail(3)`.

## Self-check, from memory

**"Why must explore_data.py's first five numbers match Chapter 07's? And what are the three clues the data confirmed?"**

<details><summary>Check yourself</summary>

If two methods disagree, one has a bug; agreement builds trust. The clues: amount (fraud is bigger), hour (fraud is at night), merchant (electronics and online are riskier).
</details>

## Recap · your win

- ✅ **NumPy** does math on whole arrays: fast, no loops.
- ✅ **pandas** loads, filters, groups and cleans tables in one line each.
- ✅ **Check `dtypes` and `isna()`** on every new dataset.
- ✅ **Cross-check** new code against old answers.
- ✅ **EDA found the clues**: amount, hour, merchant.

## Where this shows up in real AI systems

Every ML project begins with this chapter: load, check types and blanks, cross-check counts,
compare the groups. Production systems run a "data profile" like `profile.json` on every new
batch of data, and alarm when the numbers move. That's **data validation**, and in Chapter 14
you'll build an alarm for it.

**Next · [Part 3 · Chapter 09: A Model You Can Trust](../chapter-09-a-model-you-can-trust/README.md).**
Teach the computer to spot fraud from these clues, and test it honestly.

---

## Appendix A · Exercises

**01 · Biggest five.** Show the 5 largest payments with `df.nlargest(5, "amount")`. How many are fraud?

<details><summary>Solution</summary>

```python
top = df.nlargest(5, "amount")
print(top)
print(top["is_fraud"].sum())
```
</details>

**02 · Fraud rate by hour.** Make a table of fraud rate per hour, rounded to 3 places.

<details><summary>Solution</summary>

```python
print(df.groupby("hour")["is_fraud"].mean().round(3))
```
</details>

**03 · New column.** Add `df["is_night"]` (True from 9 p.m. to 3 a.m.) using `|`, then group fraud rate by it.

<details><summary>Solution</summary>

```python
df["is_night"] = (df["hour"] >= 21) | (df["hour"] < 3)
print(df.groupby("is_night")["is_fraud"].mean())
```
</details>

**04 · Fill instead of drop.** Make a copy where blank amounts are filled with the median amount. How many blanks are left?

<details><summary>Solution</summary>

```python
filled = df.copy()
filled["amount"] = filled["amount"].fillna(filled["amount"].median())
print(filled["amount"].isna().sum())     # 0
```
Filling vs dropping is a real decision. You'll test its effect on a model in Chapter 09's exercises.
</details>

**05 · Speed test.** Time `sum(x * 2 for x in big_list)` against `(big_array * 2).sum()` for a million numbers, using `time.perf_counter()`.

<details><summary>Solution</summary>

```python
import time
import numpy as np
big_list = list(range(1_000_000))
big_array = np.arange(1_000_000)

t = time.perf_counter(); sum(x * 2 for x in big_list); print("python:", time.perf_counter() - t)
t = time.perf_counter(); (big_array * 2).sum();       print("numpy: ", time.perf_counter() - t)
```
</details>

## Appendix B · Glossary: every term from Chapter 08

| Term | Meaning |
|---|---|
| **NumPy / `np`** | The package for fast number arrays. |
| **Array** | A NumPy list of same-type values. |
| **Vectorized** | Math on a whole array at once, no Python loop. |
| **pandas / `pd`** | The package for tables. |
| **DataFrame / Series** | A table / one column of it. |
| **dtype** | A column's type (`float64`, `int64`, `str`). |
| **NaN** | "Not a Number": pandas' blank. |
| **Boolean mask** | A column of True/False used to filter rows. |
| **`&` / `\|` / `~`** | and / or / not, row by row, in pandas. |
| **groupby** | Split rows into groups, then compute per group. |
| **Median** | The middle value. Better than the average for money. |
| **EDA** | Exploratory data analysis: look for patterns before modelling. |
| **Data validation** | Checking new data looks like expected before using it. |
