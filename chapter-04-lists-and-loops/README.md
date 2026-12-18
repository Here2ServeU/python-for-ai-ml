# Chapter 04 · Lists and Loops

**Part 1 · Python from zero** · Chapter 4 of 14 · about 55 minutes · Runs free on your laptop · Nothing to install but Python

> Computers aren't smart. They're tireless. A loop is how you use that.

**Today's phrase:** *Write it once. Run it for every one.*
**Big idea:** a list holds many values; a loop does the same steps for each of them.

## The two stages of this chapter

| Stage | Question | Command | Cost |
|---|---|---|---|
| **1. Do the lab** | Can I check ten payments with one loop? | `python3 chapter-04-lists-and-loops/stage-1-local/scan_payments.py` | Free |
| **2. Check it** | Do my answers match? | `python3 check.py 4` | Free |

---

## Start here: a story

Your Chapter 03 checker works on **one** payment. To check another, you edit the file and run
it again. The bank has 10,000 a minute.

**"Do I copy the code 10,000 times?"**

No. You write it **once**, put the payments in a **list**, and tell Python: *do this for every
one*. That's a **loop**, and it's how every AI system processes data.

## What you'll be able to do after this chapter

- Make lists, read items by position, slice, add and measure them
- Loop with `for`, count with `range()`, walk two lists at once with `zip()`
- Build new lists in one line with a list comprehension
- Use `while` safely, with a way to stop

---

## New words

| Word | Meaning | Everyday comparison |
|---|---|---|
| **List** | Many values in order, in square brackets: `[1, 2, 3]`. | A shopping list. |
| **Item** | One value in a list. | One thing on the list. |
| **Index** | An item's position. **Counting starts at 0.** | A seat number. |
| **Loop** | Repeat steps for every item. | "For each guest, set a plate." |
| **Iterate** | To go through items one by one. | Walking down the list. |
| **Comprehension** | A one-line way to build a new list from an old one. | "Everything on the list that's under $5." |

## Sections at a glance

| # | Section | Time |
|---|---|---|
| 01 | [Lists](#01--lists) | ~10 min |
| 02 | [for loops and range()](#02--for-loops-and-range) | ~12 min |
| 03 | [zip() and list comprehensions](#03--zip-and-list-comprehensions) | ~10 min |
| 04 | [while loops (and retries)](#04--while-loops-and-retries) | ~8 min |
| 05 | [Build it: scan ten payments](#05--build-it-scan-ten-payments) | ~15 min |

---

## 01 · Lists

```bash
python3 chapter-04-lists-and-loops/stage-1-local/01_lists.py
```

```python
amounts = [68.97, 227.64, 52.12, 415.22]
```

| Code | Gives | Why |
|---|---|---|
| `len(amounts)` | `4` | how many items |
| `amounts[0]` | `68.97` | the **first** item: Python counts from **0** |
| `amounts[1]` | `227.64` | the second item |
| `amounts[-1]` | `415.22` | the **last** item |
| `amounts[0:2]` | `[68.97, 227.64]` | a **slice**: from 0 up to (but **not including**) 2 |
| `amounts.append(129.45)` | (adds to the end) | lists can grow |
| `sum(amounts)`, `min(...)`, `max(...)` | total, smallest, biggest | built-in helpers |

> **Why count from 0?** Think of the index as "how many steps from the start". The first item
> is 0 steps away. It feels odd for a week, then it's natural. `amounts[4]` on a 4-item list is
> an `IndexError: list index out of range`. You'll meet it.

## 02 · for loops and range()

```bash
python3 chapter-04-lists-and-loops/stage-1-local/02_for_loops.py
```

```python
for amount in amounts:            # "for each amount in the list..."
    print(f"checking ${amount}")  # ...do the indented lines
```

The variable `amount` holds a **different item each time round**: first `68.97`, then `227.64`, and so on.

**The counting pattern** (you'll use it constantly):

```python
big = 0                      # 1. start a counter at 0, BEFORE the loop
for amount in amounts:
    if amount > 300:
        big = big + 1        # 2. add to it INSIDE the loop
print(big)                   # 3. use it AFTER the loop
```

**range():** `range(3)` gives `0, 1, 2`. Use it to repeat something a set number of times:
`for i in range(3):`.

## 03 · zip() and list comprehensions

```bash
python3 chapter-04-lists-and-loops/stage-1-local/03_zip_and_comprehensions.py
```

**zip()** walks two (or more) lists **side by side**, like reading across a row of a table:

```python
for amount, merchant in zip(amounts, merchants):
    print(merchant, amount)
```

**A list comprehension** builds a new list in one line:

```python
big = [amount for amount in amounts if amount > 100]
#      ^ keep this  ^ for each one          ^ only if this is True
```

Read it as English: *"each amount, for each amount in amounts, if it's over 100"*. It does
exactly what this does:

```python
big = []
for amount in amounts:
    if amount > 100:
        big.append(amount)
```

Comprehensions are **everywhere** in AI code. Use them for simple picking and changing. If one
gets hard to read, write the normal loop instead: clear beats clever.

## 04 · while loops (and retries)

```bash
python3 chapter-04-lists-and-loops/stage-1-local/04_while_loops.py
```

A `for` loop runs once per item. A `while` loop runs **as long as a question stays True**:

```python
while attempt <= max_attempts and not success:
    ...
    attempt = attempt + 1
```

AI systems use exactly this to **retry** a failed call to an AI service a few times, then give
up (you'll do it for real in Chapters 10 and 14).

> ⚠️ **Always give a while loop a way to stop.** If the question never becomes False, it runs
> forever. Press `Ctrl + C` to stop a stuck program.

---

## 05 · Build it: scan ten payments

[`stage-1-local/scan_payments.py`](stage-1-local/scan_payments.py) holds the **first 10 rows of
the real dataset** as five lists (item 0 of each list is row 1). One loop runs the Chapter 03
rules on all of them, and counts what happened.

```bash
python3 chapter-04-lists-and-loops/stage-1-local/scan_payments.py
```

**You should see:**

```
T00001  online       1 point(s)  ok
T00002  electronics  1 point(s)  ok
T00003  grocery      0 point(s)  ok
T00004  electronics  2 point(s)  FLAG
T00005  fuel         0 point(s)  ok
T00006  fuel         0 point(s)  ok
T00007  electronics  2 point(s)  FLAG
T00008  grocery      0 point(s)  ok
T00009  grocery      0 point(s)  ok
T00010  grocery      0 point(s)  ok

payments checked : 10
flagged          : 2
real fraud caught: 1 of 1
false alarms     : 1
average amount   : $133.89  (from 9 known amounts)
biggest amount   : $415.22
```

Three things to notice in the code:

| Line | What it teaches |
|---|---|
| `for txn_id, amount, ... in zip(txn_ids, amounts, ...)` | zip walks 5 lists as if they were one table. |
| `known = [a for a in amounts if a is not None]` | A comprehension **removes the blank** before averaging. `sum()` can't add `None`. |
| `{merchant:<12}` | Left-align in 12 spaces, so the columns line up. |

**Your first evaluation.** "Caught 1 of 1, false alarms: 1" is how AI systems are judged:
not "is it smart?" but "what did it catch, and what did it get wrong?"

### Check it (Stage 2)

```bash
python3 check.py 4
```

---

## Break it on purpose

1. In `01_lists.py`, add `print(amounts[10])`. Run it.
2. In `scan_payments.py`, change `known = [a for a in amounts if a is not None]` to `known = amounts`. Run it.

<details><summary>What you'll see</summary>

1. `IndexError: list index out of range`: there's no item 10.
2. `TypeError: unsupported operand type(s) for +: 'float' and 'NoneType'`: `sum()` hit the blank. Missing data again: always deal with it before you calculate.
</details>

## Your turn (5 minutes)

Add a line at the end of `scan_payments.py` that prints the **IDs** of the flagged payments,
using a list comprehension with `zip(txn_ids, ...)`. (Hint: you need the points rule again, or
collect IDs in a list inside the loop with `.append()`.)

## Self-check, from memory

**"What is `amounts[0]`? And what are the three steps of the counting pattern?"**

<details><summary>Check yourself</summary>

The **first** item (Python counts from 0). Counting: start a counter at 0 before the loop, add to it inside the loop, use it after the loop.
</details>

## Recap · your win

- ✅ **Lists** hold many values in order, counted from 0.
- ✅ **for** does the same steps for every item; **range()** counts.
- ✅ **zip()** walks lists side by side; **comprehensions** build lists in one line.
- ✅ **while** repeats until a question is False. Always give it an exit.
- ✅ **You evaluated a detector**: flagged, caught, false alarms.

## Where this shows up in real AI systems

Training a model is a loop: show it the data, adjust, repeat, thousands of times. Serving a
model is a loop too: for every incoming request, score it. **Batch scoring** (score all of
yesterday's payments overnight) is your `scan_payments.py`, just bigger.

**Next · [Chapter 05: Dictionaries and JSON](../chapter-05-dictionaries-and-json/README.md).**
Five separate lists is fragile. Learn the shape real data uses: one record per row.

---

## Appendix A · Exercises

**01 · Total and average.** For `amounts = [68.97, 227.64, 52.12, 415.22]`, print the total and the average (rounded to 2 places).

<details><summary>Solution</summary>

```python
amounts = [68.97, 227.64, 52.12, 415.22]
print(round(sum(amounts), 2))
print(round(sum(amounts) / len(amounts), 2))     # 190.99
```
</details>

**02 · Night hours.** Use a comprehension to make a list of the night hours (21, 22, 23, 0, 1, 2) from `range(24)`.

<details><summary>Solution</summary>

```python
night = [h for h in range(24) if h >= 21 or h < 3]
print(night)     # [0, 1, 2, 21, 22, 23]
```
</details>

**03 · Count by hand.** Count how many items in `hours = [12, 17, 10, 9, 14, 10, 2, 14, 4, 19]` are before noon, with a `for` loop and a counter.

<details><summary>Solution</summary>

```python
hours = [12, 17, 10, 9, 14, 10, 2, 14, 4, 19]
before_noon = 0
for h in hours:
    if h < 12:
        before_noon += 1     # += 1 is short for: before_noon = before_noon + 1
print(before_noon)           # 5
```
</details>

**04 · Rewrite a loop.** Turn this into one comprehension: make a list of every amount converted to cents (`round(a * 100)`).

<details><summary>Solution</summary>

```python
cents = [round(a * 100) for a in amounts]
```
</details>

**05 · Retry with a limit.** Write a `while` loop that "tries" up to 5 times and stops early when `attempt == 2`. Print each attempt.

<details><summary>Solution</summary>

```python
attempt = 1
done = False
while attempt <= 5 and not done:
    print("attempt", attempt)
    done = attempt == 2
    attempt += 1
```
</details>

## Appendix B · Glossary: every term from Chapter 04

| Term | Meaning |
|---|---|
| **List** | Values in order: `[68.97, 227.64]`. |
| **Index** | Position in a list, starting at 0. `[-1]` is the last. |
| **Slice** | Part of a list: `amounts[0:2]` (stops before 2). |
| **append()** | Add an item to the end of a list. |
| **len() / sum() / min() / max()** | Count, total, smallest, biggest. |
| **for loop** | Run the same steps for every item. |
| **range(n)** | The numbers 0 to n-1. |
| **zip()** | Walk several lists side by side. |
| **List comprehension** | Build a list in one line: `[x for x in xs if ...]`. |
| **while loop** | Repeat while a condition is True. |
| **Counter pattern** | Start at 0, add inside the loop, use after. |
| **Batch scoring** | Running a model over a whole pile of data at once. |
