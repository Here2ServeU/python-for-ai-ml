# Chapter 03 · Making Decisions

**Part 1 · Python from zero** · Chapter 3 of 14 · about 50 minutes · Runs free on your laptop · Nothing to install but Python

> The first "AI" was a person writing rules. You're about to write yours.

**Today's phrase:** *Ask a question. Choose a path.*
**Big idea:** `if` lets a program decide. A stack of decisions is a rule-based model.

## The two stages of this chapter

| Stage | Question | Command | Cost |
|---|---|---|---|
| **1. Do the lab** | Does my rule checker flag the risky payment? | `python3 chapter-03-making-decisions/stage-1-local/rule_checker.py` | Free |
| **2. Check it** | Do my answers match? | `python3 check.py 3` | Free |

---

## Start here: a story

Before machine learning, banks caught fraud with **rules** that experienced investigators wrote:
*"Big purchase, at 2 a.m., at an electronics shop? Look twice."*

These rule systems (called **expert systems**) were the AI of the 1980s, and many are still
running today. They are made of exactly one idea: **if this, then that**. Today you build one.

## What you'll be able to do after this chapter

- Ask questions with comparisons (`>`, `==`, `!=`, `in`) and get `True`/`False`
- Make a program choose with `if`, `elif` and `else`
- Combine questions with `and`, `or`, `not`
- Build a points-based fraud rule checker

---

## New words

| Word | Meaning | Everyday comparison |
|---|---|---|
| **Condition** | A question whose answer is `True` or `False`. | "Is it raining?" |
| **Comparison** | Checking two values: bigger, smaller, equal. | Comparing prices. |
| **Branch** | One of the paths a program can take. | A fork in the road. |
| **Indentation** | Spaces at the start of a line. In Python they show which lines belong together. | Bullet points under a heading. |
| **Rule-based system** | A program whose decisions come from rules a person wrote. | A checklist. |

## Sections at a glance

| # | Section | Time |
|---|---|---|
| 01 | [Comparisons are questions](#01--comparisons-are-questions) | ~8 min |
| 02 | [if, elif, else](#02--if-elif-else) | ~12 min |
| 03 | [and, or, not, in](#03--and-or-not-in) | ~10 min |
| 04 | [Build it: a rule-based fraud checker](#04--build-it-a-rule-based-fraud-checker) | ~15 min |

---

## 01 · Comparisons are questions

```bash
python3 chapter-03-making-decisions/stage-1-local/01_comparisons.py
```

| Code | Asks | With `amount = 415.22` |
|---|---|---|
| `amount > 300` | bigger than? | `True` |
| `amount < 300` | smaller than? | `False` |
| `amount >= 415.22` | bigger than or equal? | `True` |
| `merchant == "electronics"` | equal? | `True` |
| `merchant != "grocery"` | not equal? | `True` |

> ⚠️ **The #1 beginner mix-up:** one `=` **puts a value in a box**. Two `==` **asks "are these
> the same?"**. `if amount = 300:` is an error; `if amount == 300:` is a question.

## 02 · if, elif, else

```bash
python3 chapter-03-making-decisions/stage-1-local/02_if_elif_else.py
```

```python
amount = 415.22

if amount > 1000:
    print("huge purchase")
elif amount > 300:                 # elif = "else, if"
    print("big purchase")
else:
    print("normal purchase")

print("done")
```

**You should see:** `big purchase` then `done`.

How Python reads it:

1. Ask the `if` question. `415.22 > 1000`? **No.** Skip its block.
2. Ask the `elif` question. `415.22 > 300`? **Yes.** Run its block. **Skip everything else** in this chain.
3. `print("done")` isn't indented, so it isn't part of the chain. It always runs.

**The two rules of blocks:**

| Rule | Example |
|---|---|
| A line that opens a block **ends with a colon** `:` | `if amount > 300:` |
| The lines inside are **indented 4 spaces** (VS Code does it when you press Tab) | `    print("big")` |

Indentation isn't decoration in Python: it **is** the structure. Wrong indentation = an
`IndentationError`, or worse, code that runs in the wrong place.

## 03 · and, or, not, in

```bash
python3 chapter-03-making-decisions/stage-1-local/03_and_or_not.py
```

| Code | True when… | Example |
|---|---|---|
| `a and b` | **both** are True | big amount **and** late at night |
| `a or b` | **at least one** is True | hour ≥ 21 **or** hour < 3 |
| `not a` | a is False | **not** a weekend |
| `x in (a, b)` | x matches one of them | merchant **in** ("electronics", "online") |

**Is it night?** Night runs from 9 p.m. to 3 a.m., which crosses midnight. So it's
`hour >= 21 or hour < 3`. (Try writing it with `and`, and check `hour = 2`: it fails. Crossing
midnight trips up professional engineers too.)

**Checking for blanks:** use `is None`, not `== None`: `if amount is None:`.

---

## 04 · Build it: a rule-based fraud checker

Three warning signs, each worth 1 point. **Two or more points → FLAG.**

| Warning sign | Rule |
|---|---|
| Big amount | more than $300 |
| Late night | 9 p.m. to 3 a.m. |
| Risky shop | electronics or online |

Open [`stage-1-local/rule_checker.py`](stage-1-local/rule_checker.py) and read it. Then run it:

```bash
python3 chapter-03-making-decisions/stage-1-local/rule_checker.py
```

**You should see:**

```
T00007: 2 point(s) -> FLAG
reasons: amount-unknown late-night risky-shop
```

This is row `T00007` from the real data, and it **is** a real fraud. Its amount is **blank**.
Look how the code handles that:

```python
if amount is None:
    reasons = reasons + " amount-unknown"     # can't check the size rule: note it and move on
elif amount > 300:
    points = points + 1
```

Without the `is None` check, `None > 300` crashes the program. Every real AI system needs a
plan for missing data. This is your first one.

**Now try others.** Change the four values at the top of the file and run again:

| txn_id | amount | merchant | hour | Points | Really fraud? |
|---|---|---|---|---|---|
| T00004 | 415.22 | electronics | 9 | ? | no |
| T00098 | 909.98 | electronics | 1 | ? | yes |
| T00003 | 52.12 | grocery | 10 | ? | no |

<details><summary>Answers</summary>

T00004: 2 points → FLAG (a **false alarm**: an honest customer gets their card blocked).
T00098: 3 points → FLAG (correct). T00003: 0 points → ok (correct).
</details>

Notice T00004: the rules flag an honest person. **Every detector makes two kinds of mistakes:**
missing fraud, and annoying honest people. Measuring both is the heart of Chapter 09.

### Check it (Stage 2)

```bash
python3 check.py 3
```

---

## Break it on purpose

1. In `02_if_elif_else.py`, remove the 4 spaces before `print("big purchase")`. Run it. Read the error.
2. In `rule_checker.py`, delete the whole `if amount is None:` branch (keep `elif amount > 300` but change `elif` to `if`). Run it with `amount = None`. Read the error.

<details><summary>What you'll see</summary>

1. `IndentationError: expected an indented block after 'elif' statement`.
2. `TypeError: '>' not supported between instances of 'NoneType' and 'int'`: Python can't compare "nothing" to 300. That's why we check for `None` first.
</details>

## Your turn (5 minutes)

Add a **fourth** warning sign: a payment at a `"travel"` merchant **over $1,000** gets +1 point.
Test it with amount `1500`, merchant `"travel"`, hour `14`.

## Self-check, from memory

**"What's the difference between `=` and `==`? And how does Python know which lines are inside an `if`?"**

<details><summary>Check yourself</summary>

`=` puts a value in a variable; `==` asks if two values are equal. The lines inside an `if` are the ones **indented** under it (after the line ending in `:`).
</details>

## Recap · your win

- ✅ **Comparisons** answer `True`/`False`.
- ✅ **if / elif / else** pick one path. Colon to open, 4 spaces inside.
- ✅ **and / or / not / in** combine questions.
- ✅ **You built a rule-based fraud detector**, and saw it make a false alarm.

## Where this shows up in real AI systems

Real AI systems are full of `if`s **around** the model: *if the input is missing, refuse; if the
model is unsure, send it to a human; if the amount is over $10,000, always review.* These are
called **guardrails**, and engineers write them exactly like you did today.

**Next · [Chapter 04: Lists and Loops](../chapter-04-lists-and-loops/README.md).**
One payment is nice. Ten thousand needs a loop.

---

## Appendix A · Exercises

**01 · Grade a score.** With `f1 = 0.381`, print `"excellent"` if ≥ 0.8, `"good"` if ≥ 0.5, `"a start"` if > 0, else `"useless"`.

<details><summary>Solution</summary>

```python
f1 = 0.381
if f1 >= 0.8:
    print("excellent")
elif f1 >= 0.5:
    print("good")
elif f1 > 0:
    print("a start")
else:
    print("useless")
```
</details>

**02 · Weekend check.** With `day = "sat"`, set `is_weekend` to `True` for `"sat"` or `"sun"` using `in`.

<details><summary>Solution</summary>

```python
day = "sat"
is_weekend = day in ("sat", "sun")
print(is_weekend)
```
</details>

**03 · Safe division.** Write code that prints `fraud / total` but prints `"no data"` instead of crashing when `total` is 0.

<details><summary>Solution</summary>

```python
fraud = 0
total = 0
if total == 0:
    print("no data")
else:
    print(fraud / total)
```
</details>

**04 · Stricter rules.** Change the checker so it needs **3** points to flag. Which of T00004, T00007 and T00098 are flagged now? What did you gain and lose?

<details><summary>Solution</summary>

Change `if points >= 2:` to `if points >= 3:`. Only T00098 is flagged. You lost the false alarm on T00004 (good), but you also **missed** T00007, a real fraud (bad). Chapter 06 measures this trade-off properly.
</details>

## Appendix B · Glossary: every term from Chapter 03

| Term | Meaning |
|---|---|
| **Condition** | A question that is `True` or `False`. |
| **Comparison operators** | `>`, `<`, `>=`, `<=`, `==` (equal), `!=` (not equal). |
| **if / elif / else** | Choose one path out of several. |
| **Block** | Lines indented under a line ending in `:`. They run together. |
| **Indentation** | The spaces that show which block a line belongs to (4 per level). |
| **and / or / not** | Combine or flip conditions. |
| **in** | Is this value one of these? |
| **`is None`** | The right way to check for a blank value. |
| **Rule-based system** | Decisions from hand-written rules. The oldest kind of AI. |
| **False alarm (false positive)** | Flagging something that was fine. |
| **Guardrail** | An `if` around an AI system that stops bad or risky cases. |
