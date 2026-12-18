# Chapter 01 · Hello, Python

**Part 1 · Python from zero** · Chapter 1 of 14 · about 45 minutes · Runs free on your laptop · Nothing to install but Python

> Every AI system in the world started as a person typing one line and pressing Enter.

**Today's phrase:** *Type it. Run it. Read it.*
**Big idea:** a program is a list of instructions the computer follows, top to bottom.

## The two stages of this chapter

| Stage | Question | Command | Cost |
|---|---|---|---|
| **1. Do the lab** | Does my first program run? | `python3 chapter-01-hello-python/stage-1-local/hello_ai.py` | Free |
| **2. Check it** | Did I get the same answers as everyone else? | `python3 check.py 1` | Free |

**Windows:** type `py` wherever this course says `python3`. Everything else is the same.
Have you set up your computer? If not, do [START-HERE.md](../START-HERE.md) first (about 15 minutes).

---

## Start here: a story

A bank sees 10,000 card payments every minute. A few are stolen cards. No human can look at
them all. So the bank writes a **program**: a list of instructions that looks at every payment,
in a millisecond, and says "this one looks suspicious".

That program is an **AI/ML system**. By Chapter 14 you will have built one, from scratch, in
Python: it learns from 5,000 real-looking payments, scores new ones over the internet, explains
itself in plain English, and refuses to ship if it isn't good enough.

Today you write line one.

## What you'll be able to do after this chapter

- Explain what a program, Python and the terminal are, in your own words
- Run a Python file and read what it prints
- Use Python as a calculator
- Write comments, and read an error message without panicking

---

## New words

| Word | Meaning | Everyday comparison |
|---|---|---|
| **Program** | A list of instructions for a computer. | A recipe. |
| **Python** | A programming language: a way to write instructions that looks almost like English. | The language the recipe is written in. |
| **Code** | The instructions themselves, as text. | The words of the recipe. |
| **Script** | A file of Python code. Its name ends in `.py`. | One recipe card. |
| **Run** | Tell the computer to follow the instructions in a script. | Actually cooking the recipe. |
| **Terminal** | A window where you type commands instead of clicking. | Texting your computer. |
| **Output** | What a program shows you when it runs. | The finished dish. |

## Sections at a glance

| # | Section | Time |
|---|---|---|
| 01 | [What is a program? What is Python?](#01--what-is-a-program-what-is-python) | ~7 min |
| 02 | [Why Python for AI and machine learning](#02--why-python-for-ai-and-machine-learning) | ~5 min |
| 03 | [The terminal and the repo root](#03--the-terminal-and-the-repo-root) | ~8 min |
| 04 | [Your first program: print()](#04--your-first-program-print) | ~8 min |
| 05 | [Python is a calculator](#05--python-is-a-calculator) | ~5 min |
| 06 | [Errors are messages, not failures](#06--errors-are-messages-not-failures) | ~5 min |
| 07 | [Build it: hello_ai.py](#07--build-it-hello_aipy) | ~7 min |

---

## 01 · What is a program? What is Python?

A computer is very fast and very literal. It does **exactly** what it is told, in order, and
nothing else. A **program** is that list of orders.

Computers only truly understand 1s and 0s. Writing in 1s and 0s is miserable, so people
invented **programming languages**: ways to write instructions in something close to English,
which a translator turns into 1s and 0s for you.

**Python is one of those languages.** Here is a real Python program:

```python
amount = 415.22
if amount > 300:
    print("big purchase")
```

Read it out loud: *"amount is 415.22. If amount is more than 300, print 'big purchase'."*
You just read code. That is Python's superpower: it is easy to read.

The program called `python3` (or `py` on Windows) is the **translator**. You give it a `.py`
file; it reads the file **from the top line to the bottom line** and does each step.

## 02 · Why Python for AI and machine learning

| Reason | What it means for you |
|---|---|
| **Easy to read** | Beginners learn fast, and teams can read each other's work. |
| **Free tools for everything** | Thousands of free add-ons: `pandas` for tables, `scikit-learn` for models, `fastapi` for web services, `anthropic` to talk to Claude. You'll use all four. |
| **The language of AI** | Almost every AI course, research paper and code example is in Python. |
| **Runs anywhere** | The same code runs on Mac, Windows and Linux, and on giant cloud servers. |

**What's machine learning?** Instead of a person writing every rule ("if amount > 300…"), you
show the computer thousands of examples with the answers, and it **learns** its own rules.
You'll write rules by hand in Chapter 03, and watch a computer learn better ones in Chapter 09.

## 03 · The terminal and the repo root

The **terminal** is where you'll run everything.

- **Mac:** press `Cmd + Space`, type `Terminal`, press Enter.
- **Windows:** click Start, type `PowerShell`, press Enter.
- **VS Code:** menu **Terminal → New Terminal** (handy: your code and terminal in one window).

You downloaded the course into a folder called `python-for-ai-ml`. That folder is the
**repo root** ("repo" is short for *repository*: a project folder tracked by Git).
**Run every command in this course from the repo root.**

```bash
cd python-for-ai-ml       # cd = "change directory": walk into the folder
pwd                       # pwd = "print working directory": where am I?   (Windows: also pwd)
ls                        # list what's here                                 (Windows: dir)
```

**You should see:** `pwd` ends in `python-for-ai-ml`, and `ls` shows folders like
`chapter-01-hello-python` and `data`.

> **Lost?** Close the terminal, open a new one, and `cd` into `python-for-ai-ml` again. The
> most common beginner problem in all of programming is "I'm in the wrong folder".

## 04 · Your first program: print()

Open [`stage-1-local/01_hello.py`](stage-1-local/01_hello.py) in VS Code. It looks like this:

```python
# Lesson 1 · Your very first Python program.
# A line that starts with # is a COMMENT: a note for humans. Python skips it.

print("Hello, world!")
print("I am a Python program.")
print("I run from the top line to the bottom line, one line at a time.")
```

Now run it. Type this in the terminal and press Enter:

```bash
python3 chapter-01-hello-python/stage-1-local/01_hello.py
```

**You should see:**

```
Hello, world!
I am a Python program.
I run from the top line to the bottom line, one line at a time.
```

| Piece | What it means |
|---|---|
| `print(...)` | A **function**: a built-in tool that shows something on the screen. |
| `( )` | The brackets hold what you give the function. |
| `"Hello, world!"` | **Text** goes inside quotes. Python calls text a **string**. |
| `# ...` | A **comment**: a note for people. Python ignores everything after `#`. |

**Try it:** change `"Hello, world!"` to your name, save the file (`Ctrl + S`), and run it again.

### The Python shell: try one line at a time

Type `python3` alone (Windows: `py`) and press Enter. You'll see `>>>`. This is the **Python
shell** (also called the **REPL**): type one line, see the answer at once.

```text
>>> print("hi")
hi
>>> 2 + 2
4
>>> exit()
```

Type `exit()` to leave. Use the shell to experiment; use `.py` files for anything you want to keep.

## 05 · Python is a calculator

```bash
python3 chapter-01-hello-python/stage-1-local/02_python_as_a_calculator.py
```

| You write | Means | Answer |
|---|---|---|
| `2 + 3` | add | `5` |
| `10 - 4` | subtract | `6` |
| `6 * 7` | multiply (a star, not ×) | `42` |
| `9 / 2` | divide | `4.5` |
| `2 ** 10` | power: 2 × 2 × … ten times | `1024` |
| `round(2.7444, 2)` | round to 2 decimal places | `2.74` |

Notice the difference between `print("2 + 3")` and `print(2 + 3)`. With quotes, it's **text**:
Python prints it exactly. Without quotes, it's **math**: Python works it out first.

**AI connection:** a fraud rate is just division. 137 frauds out of 5,000 payments is
`137 / 5000 * 100` = 2.74%. Machine learning is, under the hood, a LOT of simple math done very fast.

## 06 · Errors are messages, not failures

Every programmer sees errors every day. An error is Python telling you, as clearly as it can,
what it didn't understand. Run this file, which has a mistake in it **on purpose**:

```bash
python3 chapter-01-hello-python/stage-1-local/03_break_it.py
```

**You should see:**

```
This line works.
This line works too.
Traceback (most recent call last):
  File ".../03_break_it.py", line 12, in <module>
    prnt("Did you fix me?")
    ^^^^
NameError: name 'prnt' is not defined. Did you mean: 'print'?
```

**How to read an error, in three steps:**

1. **Read the LAST line first.** `NameError: name 'prnt' is not defined` = *what* went wrong.
2. **Find the line number.** `line 12` = *where* it went wrong.
3. **Look for a hint.** `Did you mean: 'print'?` Python even suggests the fix.

Notice the first two lines **did** run. Python stops at the first line it can't understand.

**Fix it:** open the file, change `prnt` to `print`, save, run again. You just debugged your
first program. ("Debugging" = finding and fixing mistakes.)

---

## 07 · Build it: hello_ai.py

Your first program for an AI system: a short report about the dataset you'll use all course.
Open [`stage-1-local/hello_ai.py`](stage-1-local/hello_ai.py), read it top to bottom, then run it:

```bash
python3 chapter-01-hello-python/stage-1-local/hello_ai.py
```

**You should see exactly this** (everyone gets the same answers):

```
Hello, AI/ML world!
I am a Python program. I read from top to bottom.

Our dataset: card payments
Total payments: 5000
Fraud payments: 137
Honest payments: 4863
Fraud rate (%): 2.74

If a lazy program always says 'not fraud', how often is it right?
Its accuracy (%): 97.3
Remember that number. It looks great, and it is useless.
```

Two new tricks are in this file:

| Code | What it does |
|---|---|
| `print("Fraud payments:", 137)` | A comma prints several things on one line, with a space between. |
| `print()` | Nothing inside the brackets: prints an empty line, to space things out. |

**Remember 97.3%.** A program that never catches a single fraud is "right" 97.3% of the time,
because fraud is rare. That trap fools real companies. You'll beat it in Chapter 09.

### Check it (Stage 2)

```bash
python3 check.py 1
```

**You should see:** `✅ Chapter 01 passed.` Tick the box in [PROGRESS.md](../PROGRESS.md).

---

## Your turn (5 minutes)

1. Make `01_hello.py` print three lines about **you**: your name, your city, why you're learning AI.
2. Add a comment above each line explaining it.
3. Make a mistake on purpose (delete a closing `"`), run it, and read the error's last line out loud.

## Self-check, from memory

**"In what order does Python run the lines of a script? And which line of an error do you read first?"**

<details>
<summary>Check yourself</summary>

Top to bottom, one line at a time, stopping at the first error. Read the **last** line of the
error first: it says what went wrong. Then look for the line number: it says where.
</details>

## Recap · your win

- ✅ **A program is a recipe** the computer follows top to bottom.
- ✅ **You ran Python** from the repo root: `python3 path/to/file.py`.
- ✅ **print() shows things**, `#` writes notes, and Python is a calculator.
- ✅ **Errors are messages.** Last line = what, line number = where.

## Where this shows up in real AI systems

Production AI systems are made of the exact same pieces: files of instructions, run by Python,
from a known folder. When an AI service crashes at 3 a.m., an engineer reads the **last line of
the error** first. Same skill. You have it now.

**Next · [Chapter 02: Values and Variables](../chapter-02-values-and-variables/README.md).**
Give your numbers names, and learn the four kinds of values all data is made of.

---

## Appendix A · Exercises

**01 · Minutes in a week.** Use Python to work out how many minutes are in a week.

<details><summary>Solution</summary>

```python
print(7 * 24 * 60)     # 10080
```
</details>

**02 · Fraud per 1,000.** Our data has 137 frauds in 5,000 payments. How many frauds is that per 1,000 payments?

<details><summary>Solution</summary>

```python
print(round(137 / 5000 * 1000, 1))     # 27.4
```
Without `round`, you'll see `27.400000000000002`. Computers store decimals in a way that's
very slightly off; Chapter 02 explains why. `round()` tidies it.
</details>

**03 · Fix three bugs.** Each line has one mistake. Find it from the error message.

```python
print("hello)
Print("hello")
print("hello"
```

<details><summary>Solution</summary>

A missing closing quote (`SyntaxError: unterminated string literal`); a capital P (`NameError`:
Python cares about capitals); a missing closing bracket (`SyntaxError: '(' was never closed`).
</details>

**04 · A tiny receipt.** Write `receipt.py` that prints a shop name, three items with prices, and the total (worked out with `+`, not typed by hand).

<details><summary>Solution</summary>

```python
print("Corner Shop")
print("bread", 2.5)
print("milk", 1.2)
print("eggs", 3.1)
print("total", 2.5 + 1.2 + 3.1)
```
You may see `6.800000000000001`. That's normal for computers; Chapter 02 explains why and how to tidy it.
</details>

## Appendix B · Glossary: every term from Chapter 01

| Term | Meaning |
|---|---|
| **Program** | A list of instructions for a computer. |
| **Python** | A programming language that reads almost like English; the main language of AI. |
| **Script** | A `.py` file of Python code, run top to bottom. |
| **Terminal** | A window where you type commands. |
| **Command** | One instruction you type in the terminal and run with Enter. |
| **Repo root** | The top `python-for-ai-ml` folder. Run every command from here. |
| **`print()`** | A built-in function that shows a value on the screen. |
| **String** | Text, written inside quotes: `"hello"`. |
| **Comment** | A note for humans, after `#`. Python ignores it. |
| **REPL / Python shell** | Type `python3` alone: try one line at a time at the `>>>` prompt. |
| **Error / Traceback** | Python's message when it can't continue. Read the last line first. |
| **Debugging** | Finding and fixing mistakes in code. |
| **Machine learning** | The computer learns its own rules from examples, instead of a person writing them. |
