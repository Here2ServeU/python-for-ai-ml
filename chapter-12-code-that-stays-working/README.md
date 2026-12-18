# Chapter 12 · Code That Stays Working

**Part 4 · AI/ML systems engineering** · Chapter 12 of 14 · about 70 minutes · Runs free on your laptop · Needs your `.venv` box

> Code that works today is easy. Code that still works after ten people changed it is engineering.

**Today's phrase:** *Test it. Log it. Configure it.*
**Big idea:** tests catch mistakes before users do; logs tell you what happened; settings live outside the code.

## The two stages of this chapter

| Stage | Question | Command | Cost |
|---|---|---|---|
| **1. Do the lab** | Do fraudkit's unit tests pass, and can I read its logs? | `python3 -m unittest discover -s tests -p "test_ch12*.py" -v` | Free |
| **2. Check it** | Do my answers match? | `python3 check.py 12` | Free |

---

## Start here: a story

A teammate "tidies up" the night-time rule, changing `hour < 3` to `hour <= 3`. It looks harmless.
Three weeks later, fraud losses are up, and nobody knows why: there were no errors, nothing
crashed, and nobody wrote anything down.

**"How would a professional team have caught that?"**

Three habits. A **test** would have failed the moment `hour <= 3` was typed. A **log** would
have shown flag counts changing. And the rule's settings would live in **one** documented place.
Today you learn all three.

## What you'll be able to do after this chapter

- Write and run `unittest` tests, including the unhappy paths
- Use `logging` instead of `print` for system messages, with levels
- Read settings from environment variables, with safe defaults
- Read and extend a real test suite

---

## New words

| Word | Meaning | Everyday comparison |
|---|---|---|
| **Unit test** | A small, fast check of one piece of code. | Testing one brick. |
| **Test suite** | All the tests together. | The building inspection. |
| **Assertion** | The claim a test checks: "this should equal that". | A checklist item. |
| **Regression** | Something that used to work, broken by a change. | A fixed leak that leaks again. |
| **Log** | A timestamped record of what a program did. | A ship's logbook. |
| **Log level** | How serious a log line is: DEBUG, INFO, WARNING, ERROR. | Whisper, talk, shout, siren. |
| **Environment variable** | A setting given to a program from outside it. | A dial on the machine, not inside it. |
| **Configuration** | All the settings a program reads at start. | The machine's settings panel. |

## Sections at a glance

| # | Section | Time |
|---|---|---|
| 01 | [unittest: tests that run themselves](#01--unittest-tests-that-run-themselves) | ~15 min |
| 02 | [Test the unhappy path](#02--test-the-unhappy-path) | ~10 min |
| 03 | [logging: print for the system](#03--logging-print-for-the-system) | ~10 min |
| 04 | [Settings live outside the code](#04--settings-live-outside-the-code) | ~10 min |
| 05 | [Build it: fraudkit's test suite, logs and config](#05--build-it-fraudkits-test-suite-logs-and-config) | ~20 min |

---

## 01 · unittest: tests that run themselves

```bash
python3 chapter-12-code-that-stays-working/stage-1-local/03_unittest_basics.py
```

In Chapter 06 you wrote `assert is_night(2)`. `unittest` (built into Python) organizes many
tests, runs them all, and reports which failed and why:

```python
import unittest

class IsNightTest(unittest.TestCase):          # a group of tests (a class!)
    def test_late_evening_is_night(self):      # every test's name starts with test_
        self.assertTrue(is_night(23))

    def test_three_am_is_day(self):            # the edge, where bugs hide
        self.assertFalse(is_night(3))
```

**You should see:** three tests, each `... ok`, then `OK`.

| Check | Passes when |
|---|---|
| `self.assertEqual(a, b)` | `a == b` (and shows both if not) |
| `self.assertTrue(x)` / `assertFalse(x)` | `x` is True / False |
| `self.assertIsNone(x)` | `x is None` |
| `self.assertIn(a, b)` | `a` is in `b` |
| `with self.assertRaises(SomeError):` | the code inside raises that error |
| `with self.subTest(hour=h):` | (inside a loop) reports **which** item failed |

> You've been running a test suite since Chapter 01: `check.py` runs the files in [`tests/`](../tests/).
> Open [`tests/test_ch04.py`](../tests/test_ch04.py): it's plain `unittest`.

## 02 · Test the unhappy path

```bash
python3 chapter-12-code-that-stays-working/stage-1-local/04_test_the_unhappy_path.py
```

Beginners test that good input works. Engineers **also** test that bad input fails, **clearly**:

```python
def test_text_fails_clearly(self):
    with self.assertRaisesRegex(ValueError, "is not a number"):
        parse_amount("abc")

def test_blank_is_none_not_zero(self):
    self.assertIsNone(parse_amount(""))
```

**What to test, every time:** one normal case · the edges (0, 3 a.m., exactly $300) · blank
input · wrong type · something that must be refused. Most production incidents come from the
unhappy paths nobody tested.

## 03 · logging: print for the system

```bash
python3 chapter-12-code-that-stays-working/stage-1-local/01_logging.py
```

```python
import logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)-7s %(name)s: %(message)s")
log = logging.getLogger("payments")

log.info("loaded %d rows", 5000)
log.warning("%d rows have a blank amount", 83)
```

**You should see** three lines with a time, a level and a name. The `DEBUG` line is hidden.

| `print()` | `logging` |
|---|---|
| For the person running the command | For the people running the **system** |
| Always shows | Filter by level: show DEBUG when investigating, WARNING in production |
| No time, no source | Time, level and module on every line |
| Mixed into the program's output | Goes to a separate stream (stderr), so output stays clean |

| Level | Use for |
|---|---|
| `DEBUG` | Tiny details while you investigate |
| `INFO` | Normal events: "loaded 5000 rows", "model saved" |
| `WARNING` | Something odd, but we carried on: "83 blanks" |
| `ERROR` | Something failed |

## 04 · Settings live outside the code

```bash
python3 chapter-12-code-that-stays-working/stage-1-local/02_settings_from_env.py
FRAUD_THRESHOLD=0.8 python3 chapter-12-code-that-stays-working/stage-1-local/02_settings_from_env.py
```

(PowerShell: `$env:FRAUD_THRESHOLD="0.8"; py chapter-12-code-that-stays-working/stage-1-local/02_settings_from_env.py`)

**You should see** `threshold = 0.5`, then `threshold = 0.8`. **Same code, different setting.**

```python
threshold = float(os.environ.get("FRAUD_THRESHOLD", "0.5"))    # "0.5" = the safe default
```

Your laptop, the test suite and a production server need different settings (where the data is,
where models are saved, how chatty the logs are). Settings in **environment variables** mean the
same code runs everywhere. You did this for your API key in Chapter 10: secrets are just
settings you must never write down in code.

---

## 05 · Build it: fraudkit's test suite, logs and config

### Step 1 · Run fraudkit's unit tests

```bash
python3 -m unittest discover -s tests -p "test_ch12*.py" -v
```

**You should see** 14 tests, each `... ok`, ending in `OK`. Open
[`tests/test_ch12_fraudkit.py`](../tests/test_ch12_fraudkit.py) and read them as examples. Each
class tests one module:

| Test class | Protects against |
|---|---|
| `SchemaTest` | bad merchants, hours or amounts getting in; blanks becoming 0 |
| `FeaturesTest` | training/serving skew: one row must give every column |
| `RulesTest` | the Chapter 06 rules silently changing |
| `DataTest` | `clean()` changing its input; a missing file crashing badly |
| `ConfigTest` | a bad setting like `FRAUDKIT_THRESHOLD=high` slipping through |
| `QualityGateTest` | a weak model being shipped (Chapter 14) |

### Step 2 · Turn the logs up and down

```bash
python3 -m fraudkit inspect --log-level DEBUG
python3 -m fraudkit inspect --log-level WARNING
```

With `WARNING`, the `INFO` line disappears and only the summary is left. Open
[`fraudkit/log.py`](../fraudkit/log.py): one function sets up logging for the whole package, and
every module just does `log = logging.getLogger(__name__)`.

### Step 3 · Read the settings

Open [`fraudkit/config.py`](../fraudkit/config.py). One frozen dataclass, `Settings`, holds every
setting, with a default for each, read from environment variables:

| Variable | Default | What it controls |
|---|---|---|
| `FRAUDKIT_DATA` | `data/transactions.csv` | which CSV to train on |
| `FRAUDKIT_ARTIFACTS` | `artifacts` | where models are saved |
| `FRAUDKIT_THRESHOLD` | `0.5` | the probability that flags a payment |
| `FRAUDKIT_MIN_F1` | `0.30` | the quality bar to ship (Chapter 14) |
| `FRAUDKIT_LOG_LEVEL` | `INFO` | how much the logs say |

Notice `Settings.from_env(env=None)`: tests pass a plain dict instead of the real environment,
so they can try any setting without touching your computer. **Designing code so it's easy to
test is a skill**, and this is what it looks like.

### Step 4 · Catch a regression

Do the story from the top of this chapter. In [`fraudkit/rules.py`](../fraudkit/rules.py),
change `(df["hour"] < 3)` to `(df["hour"] <= 3)`. Run the tests:

```bash
python3 -m unittest discover -s tests -p "test_ch12*.py"
```

Did a test catch it? If not, **that's a missing test**. Add one to `RulesTest` that proves 3 a.m. is
not night (a payment at hour 3, merchant `online`, $50 should get 1 point, not 2). Run again:
now it fails. Undo the change: it passes. You just protected the system against that regression forever.

### Check it (Stage 2)

```bash
python3 check.py 12
```

---

## Break it on purpose

```bash
FRAUDKIT_THRESHOLD=high python3 -m fraudkit inspect      # PowerShell: $env:FRAUDKIT_THRESHOLD="high"; py -m fraudkit inspect
```

<details><summary>What you'll see</summary>

`error: bad setting in environment: could not convert string to float: 'high'`. The bad setting
is refused at start-up, in one clear line, before it can do damage. (PowerShell: clear it with `Remove-Item Env:FRAUDKIT_THRESHOLD`.)
</details>

## Your turn (10 minutes)

Write two new tests in `tests/test_ch12_fraudkit.py`:
1. `Transaction.from_dict` with `"hour": "nine"` raises `DataError`.
2. `summarize()` on the real data gives `fraud_rate_pct == 2.74`.

## Self-check, from memory

**"Name three things a unit test should check besides the normal case. And why do settings live outside the code?"**

<details><summary>Check yourself</summary>

Edges, blank input, wrong types, and input that must be refused. Settings live outside the code so the same code runs on a laptop, in tests and on a server, and so secrets never get written into files.
</details>

## Recap · your win

- ✅ **unittest**: classes of `test_` methods, `assertEqual`, `assertRaises`, `subTest`.
- ✅ **Test the unhappy path**: edges, blanks, bad input.
- ✅ **logging** with levels, not `print`, for system messages.
- ✅ **Settings from the environment**, with safe defaults, validated at start.
- ✅ **You caught a regression** with a test you wrote.

## Where this shows up in real AI systems

Every change to a production AI system runs the test suite automatically before it can be merged.
This course does that too: open [`.github/workflows/ci.yml`](../.github/workflows/ci.yml). It runs
`check.py all` on Mac, Windows and Linux every time anything changes. That's **CI** (continuous
integration). Logs from every request are collected so engineers can search them when something
goes wrong. And settings are injected by the platform, never baked into the code.

**Next · [Chapter 13: Serve the Model](../chapter-13-serve-the-model/README.md).**
Save a trained model, and put it behind a web API that any program can call.

---

## Appendix A · Exercises

**01 · Test is_big.** Write a `unittest` class for Chapter 06's `is_big` with tests for $300 (not big), $300.01 (big) and `None`.

<details><summary>Solution</summary>

```python
class IsBigTest(unittest.TestCase):
    def test_edge(self):
        self.assertFalse(is_big(300))
        self.assertTrue(is_big(300.01))

    def test_blank(self):
        self.assertFalse(is_big(None))
```
</details>

**02 · A warning.** In `fraudkit/data.py`'s `clean()`, add a `log.warning` when more than 5% of rows are dropped. Test it with `self.assertLogs("fraudkit.data", level="WARNING")`.

<details><summary>Solution</summary>

```python
dropped = len(df) - len(out)
if dropped > 0.05 * len(df):
    log.warning("dropped %d of %d rows (over 5%%)", dropped, len(df))
```
(`%%` prints a single `%` inside a log message.) For the test, build a small DataFrame where most amounts are blank.
</details>

**03 · A new setting.** Add `FRAUDKIT_SEED` to `Settings.from_env` (an `int`, default 42), and a test for it.

<details><summary>Solution</summary>

Add `seed=int(env.get("FRAUDKIT_SEED", cls.seed)),` inside `cls(...)`, then:
```python
def test_seed(self):
    self.assertEqual(Settings.from_env({"FRAUDKIT_SEED": "7"}).seed, 7)
```
</details>

**04 · Debug a log.** Run `python3 -m fraudkit train --log-level DEBUG`. Which modules log, and in what order? Draw the pipeline from the log alone.

<details><summary>Solution</summary>

`fraudkit.data` (loaded, cleaned) → `fraudkit.model` (trained) → `fraudkit.pipeline` (gate passed) → `fraudkit.model` (saved). A good log tells the story of a run without opening the code.
</details>

## Appendix B · Glossary: every term from Chapter 12

| Term | Meaning |
|---|---|
| **unittest** | Python's built-in testing framework. |
| **TestCase** | A class grouping related tests. |
| **Unit test / test suite** | One small check / all of them. |
| **Assertion methods** | `assertEqual`, `assertTrue`, `assertRaises`, `assertIn`… |
| **subTest** | Reports which item in a loop failed. |
| **Happy / unhappy path** | Normal input / bad or unusual input. |
| **Regression** | Something that worked, broken by a later change. |
| **logging / logger** | Python's system for timestamped, levelled messages. |
| **Log level** | DEBUG < INFO < WARNING < ERROR. |
| **stderr** | The output stream for logs and errors, separate from normal output. |
| **Environment variable** | A setting passed in from outside the program. |
| **Configuration** | All the settings a program reads at start. |
| **CI (continuous integration)** | Running the tests automatically on every change. |
