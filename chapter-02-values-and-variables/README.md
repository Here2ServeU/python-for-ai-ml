# Chapter 02 · Values and Variables

**Part 1 · Python from zero** · Chapter 2 of 14 · about 50 minutes · Runs free on your laptop · Nothing to install but Python

> All data, from a spreadsheet to a chatbot's reply, is made of a few kinds of values.

**Today's phrase:** *Name it. Type it. Convert it.*
**Big idea:** every value has a type, and the type decides what you can do with it.

## The two stages of this chapter

| Stage | Question | Command | Cost |
|---|---|---|---|
| **1. Do the lab** | Can I describe one real payment in code? | `python3 chapter-02-values-and-variables/stage-1-local/transaction_card.py` | Free |
| **2. Check it** | Do my answers match? | `python3 check.py 2` | Free |

Run everything from the repo root (`python-for-ai-ml`). Windows: `py` instead of `python3`.

---

## Start here: a story

A data file arrives with the amount `"415.22"`. An engineer adds a 2% fee:
`"415.22" * 1.02`. Python stops with an error.

**"It's a number! Why can't Python do math on it?"**

Because it **isn't** a number. It's text that *looks* like a number. Every data file you'll
ever load gives you text. Today you learn to see the difference, and convert it.

## What you'll be able to do after this chapter

- Store values in variables with good names
- Tell apart the five basic types: `int`, `float`, `str`, `bool`, `None`
- Convert text into numbers (the first step of every data pipeline)
- Build neat output with f-strings

---

## New words

| Word | Meaning | Everyday comparison |
|---|---|---|
| **Value** | One piece of data: `415.22`, `"fuel"`, `True`. | One item. |
| **Variable** | A name that points to a value. | A labelled box. |
| **Assign** | Put a value in a variable with `=`. | Putting an item in the box. |
| **Type** | What kind of value it is: number, text, yes/no. | Whether the item is food or a tool. |
| **Convert** | Turn a value into another type: text `"9"` → number `9`. | Translating. |
| **f-string** | Text with values slotted in: `f"amount: {amount}"`. | A form letter with blanks filled in. |

## Sections at a glance

| # | Section | Time |
|---|---|---|
| 01 | [Variables: labelled boxes](#01--variables-labelled-boxes) | ~10 min |
| 02 | [The five types all data is made of](#02--the-five-types-all-data-is-made-of) | ~12 min |
| 03 | [Converting text into numbers](#03--converting-text-into-numbers) | ~8 min |
| 04 | [f-strings: neat output](#04--f-strings-neat-output) | ~8 min |
| 05 | [Build it: one payment, described in code](#05--build-it-one-payment-described-in-code) | ~12 min |

---

## 01 · Variables: labelled boxes

```bash
python3 chapter-02-values-and-variables/stage-1-local/01_variables.py
```

```python
amount = 415.22             # put 415.22 in a box labelled "amount"
merchant = "electronics"
hour = 9

hour = 10                   # change what's in the box: the newest value wins
fee = amount * 0.02         # use boxes to fill other boxes
print(fee)
```

**You should see** five lines ending in `8.304400000000001`. (That odd ending is explained in Section 02.)

| Rule for names | Good | Bad |
|---|---|---|
| Lowercase words joined by `_` (called **snake_case**) | `fraud_rate` | `FraudRate`, `fraud rate` |
| Say what it holds | `amount_in_cents` | `x`, `thing2` |
| Can't start with a number | `hour_24` | `24_hour` |
| Capitals matter | `amount` and `Amount` are two different boxes | |

> **`=` is not "equals" in maths.** It means "put the right side into the box on the left".
> `count = count + 1` is perfectly sensible: "take what's in count, add 1, put it back".

## 02 · The five types all data is made of

```bash
python3 chapter-02-values-and-variables/stage-1-local/02_types.py
```

| Type | Name | Examples | Used for |
|---|---|---|---|
| `int` | integer (whole number) | `5000`, `9`, `-3` | counts, hours, IDs |
| `float` | decimal number | `415.22`, `0.5` | money, scores, probabilities |
| `str` | string (text) | `"online"`, `"T00004"`, `""` | names, categories, anything from a file |
| `bool` | boolean (yes/no) | `True`, `False` | "is it fraud?", "is it night?" |
| `None` | nothing | `None` | a **blank** value: missing data |

`type(value)` tells you the type. Try it in the Python shell: `type(415.22)`.

**Same look, different type, different result:**

```python
print(2 + 3)       # 5     numbers add
print("2" + "3")   # 23    text sticks together
```

**Why does `415.22 * 0.02` give `8.304400000000001`?** Computers store decimals in binary
(1s and 0s), and most decimals can't be stored perfectly, just like 1/3 can't be written
perfectly as `0.333…`. The error is tiny. The fix is to **round when you show it**:
`round(fee, 2)` → `8.3`. Money systems often store whole **cents** (`int`) to avoid it entirely.

**`None` is how Python says "blank".** Real data has blanks: our dataset has 83 payments with no
amount. `None` is **not** zero. An unknown amount is not a $0 purchase. Mixing them up is one of
the most common bugs in AI data.

## 03 · Converting text into numbers

Data files (CSV files, web forms, API replies) give you **text**. Convert before you do math:

| Code | Gives | Type |
|---|---|---|
| `float("415.22")` | `415.22` | `float` |
| `int("9")` | `9` | `int` |
| `str(5000)` | `"5000"` | `str` |
| `"1" == "1"` | `True` | `bool` |
| `float("")` | **ValueError**: an empty cell can't become a number | |
| `int("9.5")` | **ValueError**: `int()` only takes whole-number text | |

The last two are errors on purpose: Python refuses to guess. You'll handle blanks properly in
Chapter 03 (decisions) and Chapter 07 (real files).

## 04 · f-strings: neat output

```bash
python3 chapter-02-values-and-variables/stage-1-local/03_fstrings.py
```

Put `f` before the quotes, then any variable or calculation inside `{ }`:

```python
print(f"{txn_id} spent ${amount} at {merchant}")     # T00004 spent $415.22 at electronics
print(f"Rounded: ${amount * 1.1:.2f}")               # :.2f  -> exactly 2 decimal places
print(f"Fraud rate: {137 / 5000:.2%}")               # :.2%  -> as a percentage: 2.74%
```

| After the `:` | Means | `{415.2:...}` gives |
|---|---|---|
| `.2f` | 2 decimal places | `415.20` |
| `.0f` | no decimals | `415` |
| `.1%` | percentage, 1 decimal | `41520.0%` |
| `>10` | right-align in 10 spaces | `     415.2` |
| `<10` | left-align in 10 spaces | `415.2     ` |

You'll use f-strings in every chapter from here on.

---

## 05 · Build it: one payment, described in code

[`stage-1-local/transaction_card.py`](stage-1-local/transaction_card.py) takes row `T00004` from
the real dataset, **exactly as a file gives it to you (all text)**, converts it, works things
out, and prints a card. Read it, then run it:

```bash
python3 chapter-02-values-and-variables/stage-1-local/transaction_card.py
```

**You should see:**

```
Transaction T00004
  amount        $415.22  (float)
  merchant      electronics  (str)
  hour          9  (int)
  is fraud?     False  (bool)
  in cents      41522
  2% fee        $8.30
  big amount?   True
  late night?   False
```

Look at these two lines in the file:

```python
is_big = amount > 300                    # a question whose answer (True/False) goes in a box
is_night = hour >= 21 or hour < 3        # True between 9 p.m. and 3 a.m.
```

A comparison like `amount > 300` **produces a bool**. You can store it like any other value.
In Chapter 03 you'll use these yes/no answers to make decisions. Those decisions become a
fraud detector.

**The 4 steps in this file are the 4 steps of every data pipeline**, from this tiny script to
the biggest AI systems: **1. get raw values · 2. convert types · 3. compute · 4. output.**

### Check it (Stage 2)

```bash
python3 check.py 2
```

---

## Break it on purpose

In `transaction_card.py`, change `amount = float(amount_text)` to `amount = amount_text`. Run it.

<details><summary>What happens, and why</summary>

`TypeError: can't multiply sequence by non-int of type 'float'`. You tried to do math on text.
This exact error happens in real projects when someone forgets to convert a column. Put the
`float(...)` back.
</details>

## Your turn (5 minutes)

Change the five raw values at the top of `transaction_card.py` to describe row **T00098**:
amount `"909.98"`, merchant `"electronics"`, hour `"1"`, is_fraud `"1"`. Run it. Which warning signs are `True` now?

## Self-check, from memory

**"What are the five basic types, and which one means 'blank'?"**

<details><summary>Check yourself</summary>

`int` (whole numbers), `float` (decimals), `str` (text), `bool` (`True`/`False`), and `None`, which means blank or missing. A blank is not zero.
</details>

## Recap · your win

- ✅ **Variables** are labelled boxes; `=` puts a value in.
- ✅ **Five types:** `int`, `float`, `str`, `bool`, `None`. Check with `type()`.
- ✅ **Files give text.** Convert with `float()` / `int()` before doing math.
- ✅ **f-strings** make neat output: `f"{amount:.2f}"`.

## Where this shows up in real AI systems

Every AI pipeline starts with **type conversion**. When a model gives silly answers, a common
cause is a number column that was secretly text, or blanks quietly turned into zeros. Senior
engineers check types first. Now you do too.

**Next · [Chapter 03: Making Decisions](../chapter-03-making-decisions/README.md).**
Use `if` to build your first fraud detector: a rule-based one.

---

## Appendix A · Exercises

**01 · Convert and add.** `a = "68.97"` and `b = "227.64"`. Print their real sum, rounded to 2 places.

<details><summary>Solution</summary>

```python
a = "68.97"
b = "227.64"
print(round(float(a) + float(b), 2))     # 296.61
```
</details>

**02 · Hours to a time.** With `hour = 21`, print `9 p.m.` using math (hint: `hour - 12`).

<details><summary>Solution</summary>

```python
hour = 21
print(f"{hour - 12} p.m.")
```
</details>

**03 · Spot the types.** Without running it, predict `type()` of each: `5000`, `"5000"`, `5000.0`, `5000 > 1`, `None`. Then check in the Python shell.

<details><summary>Solution</summary>

`int`, `str`, `float`, `bool`, `NoneType`.
</details>

**04 · A fee table.** For `amount = 415.22`, print the fee at 1%, 2% and 3%, each with exactly 2 decimal places, using f-strings.

<details><summary>Solution</summary>

```python
amount = 415.22
print(f"1%: ${amount * 0.01:.2f}")
print(f"2%: ${amount * 0.02:.2f}")
print(f"3%: ${amount * 0.03:.2f}")
```
</details>

**05 · Blank is not zero.** Set `amount_text = ""`. Write one line that makes `amount` equal to `None` if the text is empty, otherwise `float(amount_text)`. (Hint: Python lets you write `x if question else y`.)

<details><summary>Solution</summary>

```python
amount_text = ""
amount = float(amount_text) if amount_text != "" else None
print(amount)     # None
```
You'll see this exact pattern again in Chapter 11's `fraudkit/schema.py`.
</details>

## Appendix B · Glossary: every term from Chapter 02

| Term | Meaning |
|---|---|
| **Variable** | A name that points to a value. |
| **Assignment (`=`)** | Put a value into a variable. |
| **snake_case** | Naming style: lowercase words joined by `_`. |
| **int / float** | Whole number / decimal number. |
| **str (string)** | Text, in quotes. |
| **bool (boolean)** | `True` or `False`. |
| **None** | Python's "nothing here": a blank value. |
| **type()** | A function that tells you a value's type. |
| **Type conversion** | Changing a value's type: `float("4.5")`. |
| **f-string** | `f"..."` text with `{values}` slotted in. |
| **Floating-point error** | The tiny inaccuracy in computer decimals (`8.304400000000001`). Round when you display. |
