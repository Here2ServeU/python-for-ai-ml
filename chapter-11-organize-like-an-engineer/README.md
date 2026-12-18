# Chapter 11 · Organize Like an Engineer

**Part 4 · AI/ML systems engineering** · Chapter 11 of 14 · about 70 minutes · Runs free on your laptop · Needs your `.venv` box

> A script solves a problem once. A package solves it for a team, for years.

**Today's phrase:** *One job per file.*
**Big idea:** real systems are packages: folders of small modules, with classes for things that hold settings, and clear types and errors at every edge.

## The two stages of this chapter

| Stage | Question | Command | Cost |
|---|---|---|---|
| **1. Do the lab** | Can I run the fraudkit package and read how it's built? | `python3 -m fraudkit inspect` | Free |
| **2. Check it** | Do my answers match? | `python3 check.py 11` | Free |

---

## Start here: a story

A startup has three scripts that work. A new engineer joins and asks: *"Where's the code that
decides what 'night' means?"* The answer: in four places, slightly different in each.

**"How do big teams avoid this?"**

They organize code into a **package**: one folder, one module per job, one place for each
rule. This chapter opens the package you'll finish by Chapter 14: [`fraudkit/`](../fraudkit/),
the course's fraud-detection system.

## What you'll be able to do after this chapter

- Import from modules and packages, including your own
- Write classes (blueprints) and objects, with `__init__` and methods
- Use dataclasses for records that validate themselves
- Add type hints, and raise your own named errors
- Run a package with `python3 -m`, and read a real codebase

---

## New words

| Word | Meaning | Everyday comparison |
|---|---|---|
| **Module** | One `.py` file whose code other files can `import`. | One chapter of a manual. |
| **Package** | A folder of modules with an `__init__.py` file. | The whole manual. |
| **Class** | A blueprint: settings + actions bundled together. | A cookie cutter. |
| **Object (instance)** | One thing built from a class. | One cookie. |
| **Method** | A function that belongs to a class. | Something a cookie can do. |
| **Attribute** | A value that belongs to an object: `detector.threshold`. | A cookie's flavour. |
| **Dataclass** | A class that mostly holds data; Python writes the boring parts. | A pre-printed form. |
| **Type hint** | A note saying what type goes in and comes out: `def f(x: int) -> str`. | A label on a socket. |

## Sections at a glance

| # | Section | Time |
|---|---|---|
| 01 | [Modules and packages](#01--modules-and-packages) | ~12 min |
| 02 | [Classes and objects](#02--classes-and-objects) | ~15 min |
| 03 | [Dataclasses: records that check themselves](#03--dataclasses-records-that-check-themselves) | ~10 min |
| 04 | [Type hints and your own errors](#04--type-hints-and-your-own-errors) | ~10 min |
| 05 | [Build it: tour and run fraudkit](#05--build-it-tour-and-run-fraudkit) | ~20 min |

---

## 01 · Modules and packages

```bash
python3 chapter-11-organize-like-an-engineer/stage-1-local/01_modules.py
```

There are three ways to `import`:

```python
import math                      # the whole module: use it as math.sqrt(16)
from statistics import median    # one name out of a module: use it as median(...)
import my_rules                  # YOUR module: the file my_rules.py next to this one
```

[`my_rules.py`](stage-1-local/my_rules.py) is just a file of functions. **Any `.py` file is a
module.** When you `import my_rules`, Python runs that file once and gives you its functions
and variables.

A **package** is a folder of modules, with an `__init__.py` file to mark it:

```text
fraudkit/
├── __init__.py      # marks the folder as a package; holds __version__
├── __main__.py      # what runs when you type: python3 -m fraudkit
├── errors.py        # one job each...
├── schema.py
├── data.py
├── features.py
├── rules.py
└── ...
```

**`python3 -m fraudkit`** means *"run the package called fraudkit"*. Python looks for a folder
called `fraudkit` **in your current folder**, which is one more reason to run everything from
the repo root.

## 02 · Classes and objects

```bash
python3 chapter-11-organize-like-an-engineer/stage-1-local/02_classes.py
```

In Chapter 06, every function needed the threshold passed in. A **class** lets settings and
actions travel together:

```python
class RuleChecker:
    def __init__(self, big_amount=300, threshold=2):   # runs when you build one
        self.big_amount = big_amount                    # self = "this particular object"
        self.threshold = threshold

    def is_flagged(self, amount, hour, merchant):       # a method
        return self.points(amount, hour, merchant) >= self.threshold

strict = RuleChecker(threshold=1)      # two objects from one blueprint,
relaxed = RuleChecker(threshold=3)     # each with its own settings
strict.is_flagged(68.97, 12, "online")     # True
relaxed.is_flagged(68.97, 12, "online")    # False
```

| Piece | Meaning |
|---|---|
| `class RuleChecker:` | Define the blueprint. Class names use **CapitalWords**. |
| `__init__` | The setup method. Runs once, when an object is made. |
| `self` | The object itself. `self.threshold` = *this* object's threshold. Every method's first parameter. |
| `RuleChecker(threshold=1)` | Build an object (call the class like a function). |
| `strict.is_flagged(...)` | Call a method on that object. You don't pass `self`; Python does. |

**You've used objects all along:** `amounts.append(...)`, `txn.get(...)`, `df.groupby(...)`,
`model.fit(...)`. A list, a dict, a DataFrame and a scikit-learn model are all objects with methods.

**When to use a class?** When some settings and the actions that use them belong together
(a detector and its limits, a model and its learned numbers). Otherwise, plain functions are fine.

## 03 · Dataclasses: records that check themselves

```bash
python3 chapter-11-organize-like-an-engineer/stage-1-local/03_dataclasses.py
```

```python
from dataclasses import dataclass

@dataclass(frozen=True)                 # frozen: can't be changed after it's made
class Payment:
    txn_id: str
    amount: float
    merchant: str
    hour: int

    def __post_init__(self):            # runs right after it's made: check it
        if not 0 <= self.hour <= 23:
            raise ValueError(f"hour must be 0-23, got {self.hour}")
```

The `@dataclass` line (a **decorator**) writes `__init__`, a readable print-out and `==` for
you. `__post_init__` is your checkpoint: **bad data is refused at the door**, before it reaches
a model. A dict would happily accept `hour = 30`.

## 04 · Type hints and your own errors

```bash
python3 chapter-11-organize-like-an-engineer/stage-1-local/04_type_hints.py
python3 chapter-11-organize-like-an-engineer/stage-1-local/05_your_own_errors.py
```

**Type hints** write down what goes in and comes out:

```python
def describe(amount: float | None, merchant: str = "unknown") -> str:
```

*"amount is a float or None; merchant is a string; it returns a string."* Python doesn't
enforce hints, but VS Code uses them to warn you, tools like `mypy` check them, and your
teammates read them. In a big codebase they're documentation that can't go out of date.

**Your own errors** give each problem a name:

```python
class DataError(Exception):
    """The data is missing or the wrong shape."""

raise DataError("missing column(s): hour, is_fraud")
```

Now code can catch **exactly** that problem with `except DataError:`, and nothing else.

---

## 05 · Build it: tour and run fraudkit

Open the [`fraudkit/`](../fraudkit/) folder in VS Code. Today you read five of its modules; the
rest come in Chapters 12-14.

| Module | Job | You learned it in |
|---|---|---|
| [`errors.py`](../fraudkit/errors.py) | `FraudkitError`, `DataError`, `QualityGateError` | Section 04 |
| [`schema.py`](../fraudkit/schema.py) | `Transaction`: a frozen dataclass that refuses bad merchants, hours and amounts | Section 03, Ch 02 |
| [`data.py`](../fraudkit/data.py) | `load_transactions`, `clean`, `summarize` | Ch 07-08 |
| [`features.py`](../fraudkit/features.py) | `build_features`: rows → numbers for a model | Ch 09 |
| [`rules.py`](../fraudkit/rules.py) | `RuleBasedDetector`: your Chapter 06 rules, as a class | Section 02, Ch 06 |

### Step 1 · Run the package

```bash
python3 -m fraudkit --help
python3 -m fraudkit inspect
```

**You should see** the commands listed, then a log line and the summary you know by heart:

```
12:00:00 INFO    fraudkit.data: loaded 5000 rows from data/transactions.csv
{
  "rows": 5000,
  "missing_amount": 83,
  "fraud_rows": 137,
  "fraud_rate_pct": 2.74,
  ...
```

### Step 2 · Run the rules as a class

```bash
python3 -m fraudkit rules
python3 -m fraudkit rules --threshold 1
```

**You should see** `RuleBasedDetector(big_amount=300, threshold=2)` and an F1 of `0.3` on all
4,917 clean rows. Try thresholds 1 and 3: the Chapter 06 trade-off, at full scale.

### Step 3 · Read one design decision: training/serving skew

Open [`features.py`](../fraudkit/features.py). It fixes a famous bug. `pd.get_dummies` on 5,000
rows makes one column per merchant. On **one** live payment, it makes **one** column. The model
then sees a different shape, and crashes, or quietly gives wrong answers. Fixing the merchant
list up front gives the **same columns every time**. That bug has a name, **training/serving
skew**, and it has burned real companies.

### Step 4 · Read one rule: where errors are caught

Inside `fraudkit`, modules **raise** errors (`raise DataError(...)`). Only
[`__main__.py`](../fraudkit/__main__.py), the command line, **catches** them and prints one clear
line. Try it:

```bash
FRAUDKIT_DATA=data/nope.csv python3 -m fraudkit inspect      # Windows: $env:FRAUDKIT_DATA="data/nope.csv"; py -m fraudkit inspect
```

**You should see:** `error: data/nope.csv not found. Are you in the repo root?`. One line, no
Traceback. (Windows: clear it afterwards with `Remove-Item Env:FRAUDKIT_DATA`.)

### Check it (Stage 2)

```bash
python3 check.py 11
```

---

## Break it on purpose

In the Python shell (from the repo root):

```python
from fraudkit.schema import Transaction
Transaction(amount=50.0, merchant="casino", hour=25)
```

<details><summary>What you'll see</summary>

`fraudkit.errors.DataError: unknown merchant 'casino'; expected one of electronics, fuel, grocery, online, travel`.
The dataclass refused it at the door. (It checks the merchant first, so you only hear about the first problem.)
</details>

## Your turn (10 minutes)

Add a method `explain(self, df)` to `RuleBasedDetector` in [`rules.py`](../fraudkit/rules.py) that
returns the points per row (hint: it's one line, calling `self.points`). Try it in the Python shell
on `clean(load_transactions("data/transactions.csv")).head()`.

## Self-check, from memory

**"What's the difference between a module and a package? And what is `self`?"**

<details><summary>Check yourself</summary>

A module is one `.py` file; a package is a folder of modules with an `__init__.py`. `self` is the object a method was called on, so `self.threshold` is that object's own setting.
</details>

## Recap · your win

- ✅ **Modules and packages**: one job per file, `import` to reuse, `python3 -m` to run.
- ✅ **Classes**: settings + actions together; `__init__`, `self`, methods.
- ✅ **Dataclasses** refuse bad records at the door.
- ✅ **Type hints and named errors** make code self-explaining.
- ✅ **You read a real codebase**, and found a famous bug it prevents.

## Where this shows up in real AI systems

Open any serious AI project (scikit-learn, FastAPI, the Anthropic SDK you used in Chapter 10)
and you'll see this exact shape: a package, small modules, classes with `fit`/`predict`-style
methods, dataclasses or schemas at the edges, type hints everywhere, and named errors.
You can now find your way around all of them.

**Next · [Chapter 12: Code That Stays Working](../chapter-12-code-that-stays-working/README.md).**
Tests, logging and settings: the three habits that keep a system working when you're not looking.

---

## Appendix A · Exercises

**01 · Your own module.** Make `my_money.py` in `stage-1-local/` with `to_cents(amount)`. Import it from a new file and use it.

<details><summary>Solution</summary>

```python
# my_money.py
def to_cents(amount):
    return None if amount is None else round(amount * 100)

# use_money.py (same folder)
from my_money import to_cents
print(to_cents(415.22))     # 41522
```
</details>

**02 · A counting class.** Write a class `FlagCounter` with a method `add(flagged: bool)` and attributes `seen` and `flagged`, plus a method `rate()`.

<details><summary>Solution</summary>

```python
class FlagCounter:
    def __init__(self):
        self.seen = 0
        self.flagged = 0

    def add(self, flagged: bool) -> None:
        self.seen += 1
        self.flagged += int(flagged)

    def rate(self) -> float:
        return self.flagged / self.seen if self.seen else 0.0
```
</details>

**03 · from_dict.** Use `Transaction.from_dict({"amount": "", "merchant": "fuel", "hour": "2"})`. What is its `amount`? Why?

<details><summary>Solution</summary>

`None`. `from_dict` treats blank text as a blank value, exactly like Chapter 02's exercise 05.
</details>

**04 · Type hints.** Add type hints to Chapter 06's `score_rules(rows, threshold=2)`.

<details><summary>Solution</summary>

```python
def score_rules(rows: list[dict], threshold: int = 2) -> dict[str, int]:
```
</details>

## Appendix B · Glossary: every term from Chapter 11

| Term | Meaning |
|---|---|
| **Module** | One `.py` file you can import. |
| **Package** | A folder of modules with `__init__.py`. |
| **`python3 -m name`** | Run a module or package by name. |
| **Class / object** | A blueprint / one thing built from it. |
| **`__init__`** | The setup method that runs when an object is made. |
| **self** | The object a method was called on. |
| **Method / attribute** | A function / a value that belongs to an object. |
| **Decorator** | A line starting with `@` that adds behaviour: `@dataclass`. |
| **Dataclass** | A class for records; Python writes `__init__`, printing and `==`. |
| **frozen** | A dataclass that can't be changed after it's made. |
| **`__post_init__`** | A dataclass hook that runs after creation: validate here. |
| **Type hint** | `x: int`, `-> str`: what goes in and comes out. |
| **Custom exception** | Your own error class, built from `Exception`. |
| **Training/serving skew** | When live data is shaped differently from training data. |
