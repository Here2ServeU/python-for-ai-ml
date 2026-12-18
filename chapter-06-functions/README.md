# Chapter 06 · Functions

**Part 1 · Python from zero** · Chapter 6 of 14 · about 60 minutes · Runs free on your laptop · Nothing to install but Python

> Professionals don't write more code. They write small pieces they can trust, and reuse them.

**Today's phrase:** *Name it. Test it. Reuse it.*
**Big idea:** a function is a named, reusable recipe: inputs in, one answer out. Small functions can be tested.

## The two stages of this chapter

| Stage | Question | Command | Cost |
|---|---|---|---|
| **1. Do the lab** | Do my rule functions pass their tests and print the threshold table? | `python3 chapter-06-functions/stage-1-local/fraud_rules.py` | Free |
| **2. Check it** | Do my answers match? | `python3 check.py 6` | Free |

---

## Start here: a story

Your fraud rules now live in three files (Chapters 03, 04, 05), copied each time. Your manager
says: *"Change the big-amount limit from $300 to $500."*

**"Which copies do I change? What if I miss one?"**

That's how real systems end up giving different answers in different places. The fix: write
each rule **once**, as a **function**, give it a name, and test it.

## What you'll be able to do after this chapter

- Write functions with `def`, inputs (parameters) and an output (`return`)
- Use default values and named arguments
- Explain scope, and why "pure" functions are easy to trust
- Write tiny tests with `assert`
- Measure the threshold trade-off at the heart of every classifier

---

## New words

| Word | Meaning | Everyday comparison |
|---|---|---|
| **Function** | A named, reusable block of code. | A recipe with a name. |
| **Define (`def`)** | Write a function (it doesn't run yet). | Writing the recipe down. |
| **Call** | Run a function: `is_night(2)`. | Cooking the recipe. |
| **Parameter** | An input the function needs. | An ingredient. |
| **Return value** | The answer the function hands back. | The finished dish. |
| **Docstring** | A note at the top of a function saying what it does. | The recipe's description. |
| **Test** | Code that checks other code gives the right answer. | Tasting before serving. |
| **Threshold** | The cut-off where "no" becomes "yes". | The pass mark on an exam. |

## Sections at a glance

| # | Section | Time |
|---|---|---|
| 01 | [def and return](#01--def-and-return) | ~12 min |
| 02 | [Parameters, defaults and named arguments](#02--parameters-defaults-and-named-arguments) | ~10 min |
| 03 | [Scope, and pure functions](#03--scope-and-pure-functions) | ~8 min |
| 04 | [Tiny tests with assert](#04--tiny-tests-with-assert) | ~10 min |
| 05 | [Build it: tested rules and the threshold trade-off](#05--build-it-tested-rules-and-the-threshold-trade-off) | ~20 min |

---

## 01 · def and return

```bash
python3 chapter-06-functions/stage-1-local/01_def_and_return.py
```

```python
def is_night(hour):                   # def: define. hour: the input (parameter).
    """Return True if the hour is between 9 p.m. and 3 a.m."""
    return hour >= 21 or hour < 3     # return: hand back the answer

print(is_night(2))     # True    <- calling it
print(is_night(14))    # False
```

| Part | Meaning |
|---|---|
| `def is_night(hour):` | Make a function called `is_night` that takes one input. Colon, then indent. |
| `"""..."""` | The **docstring**: one line saying what it does. Write one for every function. |
| `return ...` | Stop here and hand this value back to whoever called it. |
| `is_night(2)` | **Call** it with `2`. Inside, `hour` is `2` this time. |

**print vs return.** `print` shows something to a **person**. `return` hands a value back to the
**code**, so it can be stored, compared or passed on. A function with no `return` gives back
`None` (the file shows this with `shout()`). Functions in real systems almost always `return`.

## 02 · Parameters, defaults and named arguments

```bash
python3 chapter-06-functions/stage-1-local/02_parameters_and_defaults.py
```

```python
def card_fee(amount, rate=0.02):         # rate has a DEFAULT
    return round(amount * rate, 2)

card_fee(415.22)                          # 8.3   (rate=0.02 used)
card_fee(415.22, 0.03)                    # 12.46 (your rate wins)
card_fee(amount=415.22, rate=0.01)        # named arguments: the clearest way
```

A function can also return **several values**: `return min(values), max(values)`, and you
unpack them with `low, high = min_and_max(...)`.

## 03 · Scope, and pure functions

```bash
python3 chapter-06-functions/stage-1-local/03_scope.py
```

Variables made **inside** a function exist only inside it (that's called **scope**). When the
function finishes, they're gone. That's a good thing: functions can't trip over each other.

**A pure function** gets everything it needs from its inputs and gives its answer by `return`.
Same inputs → same output, every time. Pure functions are:

- **easy to test** (just check the output),
- **easy to reuse** (they don't depend on anything hidden),
- **easy to trust**.

Machine learning code is full of them: `clean(data)`, `build_features(data)`, `score(answers, predictions)`.

## 04 · Tiny tests with assert

```bash
python3 chapter-06-functions/stage-1-local/04_tiny_tests.py
```

```python
assert is_night(2) is True
assert is_night(3) is False       # the EDGE: 3 a.m. is the first "day" hour
print("all tests passed")
```

`assert` means *"this must be true"*. If it is, nothing happens. If it isn't, the program stops
with an `AssertionError`. That's a **test**: code that checks code.

**Where bugs hide:** at the **edges**. Test `20`, `21`, `2`, `3`: the hours right next to the
boundary. Professional teams test every function, and in Chapter 12 you'll use Python's full
testing tool, `unittest`. Today's habit is the same habit.

---

## 05 · Build it: tested rules and the threshold trade-off

[`stage-1-local/fraud_rules.py`](stage-1-local/fraud_rules.py) rebuilds the fraud rules as five
small functions, each with one job, plus a `self_test()` that checks them all:

| Function | Job |
|---|---|
| `is_night(hour)` | True between 9 p.m. and 3 a.m. |
| `is_big(amount)` | True over $300 (a blank amount is never "big") |
| `risk_points(txn)` | Add up the warning signs on one payment (0-3) |
| `is_flagged(txn, threshold=2)` | Flag if points ≥ threshold |
| `score_rules(rows, threshold=2)` | Run on every row; count caught, missed and false alarms |

```bash
python3 chapter-06-functions/stage-1-local/fraud_rules.py
```

**You should see:**

```
self-test passed

threshold  flagged  caught  missed  false_alarms
        1        4       1       0             3
        2        2       1       0             1
        3        0       0       1             0

Lower threshold: catch more fraud, annoy more honest people.
Higher threshold: annoy fewer people, miss more fraud.
```

**This table is the most important idea in this chapter.** Because the rules are functions with
a `threshold` parameter, you can try three settings in one loop. And you see the trade-off
**every** detector faces, from these 5 lines to the biggest fraud models in the world:

| Threshold | Missed fraud | False alarms |
|---|---|---|
| Low (1) | none | many |
| High (3) | some | none |

There is no free lunch. Choosing the threshold is a **business decision**: what costs more, a
missed fraud or an angry customer? You'll set a threshold for a real model in Chapter 13.

### The last two lines

```python
if __name__ == "__main__":
    main()
```

This means: *run `main()` only when this file is run directly, not when another file imports it.*
It lets the same file be both a program **and** a box of reusable functions. The Chapter 06
check does exactly that: it imports `fraud_rules.py` and tests your functions one by one.

### Check it (Stage 2)

```bash
python3 check.py 6
```

---

## Break it on purpose

In `fraud_rules.py`, change `is_night` to `return hour >= 21 or hour < 4`. Run it.

<details><summary>What you'll see</summary>

`AssertionError` pointing at `assert is_night(2) and is_night(21) and not is_night(3)`. The test
caught the bug **before** it could mislabel a single customer. That's the whole point of tests.
Change it back.
</details>

## Your turn (10 minutes)

Write a function `fraud_rate(rows)` that returns the share of rows with `is_fraud == 1`. Add two
`assert` lines to `self_test()` for it (for `ROWS` the answer is `0.1`). Run the file.

## Self-check, from memory

**"What's the difference between print and return? And what does a threshold trade off?"**

<details><summary>Check yourself</summary>

`print` shows a value to a person; `return` hands it back to the code. A lower threshold catches more fraud but makes more false alarms; a higher one makes fewer false alarms but misses more fraud.
</details>

## Recap · your win · Part 1 complete 🎉

- ✅ **Functions**: `def`, parameters, `return`, docstrings, defaults.
- ✅ **Pure functions** are easy to test and trust.
- ✅ **assert** is a one-line test; bugs hide at the edges.
- ✅ **The threshold trade-off**: catch more, or annoy fewer.

**You now know the core of Python:** values, decisions, lists, loops, dicts and functions.
Every AI library you'll ever use is built from these six things.

## Where this shows up in real AI systems

A machine learning pipeline is a chain of functions: `load → clean → build_features → train →
score`. Each is tested on its own. When something breaks in production, small tested functions
tell you exactly **which** step broke. Chapter 11 turns these functions into a real package.

**Next · [Part 2 · Chapter 07: Files, Errors and the Box](../chapter-07-files-errors-and-the-box/README.md).**
Leave hand-typed rows behind: load all 5,000 payments from a real file, and set up your project like a professional.

---

## Appendix A · Exercises

**01 · Cents.** Write `to_cents(amount)` that returns `round(amount * 100)`, or `None` if amount is `None`. Test it with `assert`.

<details><summary>Solution</summary>

```python
def to_cents(amount):
    """415.22 -> 41522. A blank stays blank."""
    if amount is None:
        return None
    return round(amount * 100)

assert to_cents(415.22) == 41522
assert to_cents(None) is None
```
</details>

**02 · Reasons.** Write `reasons(txn)` that returns a **list** of warning-sign names, like `["late-night", "risky-shop"]`, reusing `is_night` and `is_big`.

<details><summary>Solution</summary>

```python
def reasons(txn):
    out = []
    if is_big(txn["amount"]):
        out.append("big-amount")
    if is_night(txn["hour"]):
        out.append("late-night")
    if txn["merchant"] in RISKY_MERCHANTS:
        out.append("risky-shop")
    return out

assert reasons(ROWS[6]) == ["late-night", "risky-shop"]
```
</details>

**03 · A new limit.** Change `BIG_AMOUNT` to 200 at the top of `fraud_rules.py`. Run it. What stops it? Fix that, run again: which number in the table changed?

<details><summary>Solution</summary>

The self-test stops it: `not is_big(300)` is no longer true, because that test was written for the old limit. Change it to `not is_big(200)`. Now T00002 ($227.64, electronics) has 2 points, so at threshold 2 it's flagged too: one more false alarm. You changed the rule in **one** place, and a test told you exactly what else depended on it.
</details>

**04 · Precision.** Add `"precision"` to `score_rules`: `fraud_caught / flagged` (or `0.0` if nothing was flagged). Print it in the table.

<details><summary>Solution</summary>

```python
"precision": round(caught / len(flagged), 2) if flagged else 0.0,
```
Threshold 1 → 0.25, threshold 2 → 0.5, threshold 3 → 0.0. You'll meet precision properly in Chapter 09.
</details>

## Appendix B · Glossary: every term from Chapter 06

| Term | Meaning |
|---|---|
| **Function** | A named, reusable block of code. |
| **def** | The keyword that defines a function. |
| **Parameter / argument** | The input name in the definition / the value you pass in. |
| **return** | Hand a value back to the caller. |
| **Default value** | A parameter value used when the caller doesn't give one. |
| **Named (keyword) argument** | `card_fee(rate=0.01)`: clear about what each value is. |
| **Docstring** | `"""..."""` under `def`: what the function does. |
| **Scope** | Where a variable exists. Inside a function = only inside it. |
| **Pure function** | Same inputs → same output, no hidden effects. |
| **assert** | Stop with an error if a claim is false. A one-line test. |
| **Edge case** | A value right at a boundary, where bugs hide. |
| **Threshold** | The cut-off that turns a score into yes/no. |
| **`if __name__ == "__main__":`** | Run this only when the file is run, not imported. |
