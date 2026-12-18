# Chapter 07 · Files, Errors and the Box

**Part 2 · Real data** · Chapter 7 of 14 · about 60 minutes · Runs free on your laptop · Called **Module 1** in the videos and slides

> Most Python failures are not code bugs. They are setup problems.

**Today's phrase:** *Box it. Pin it. Rebuild it.*
**Big idea:** make it run anywhere; then make it right.

📊 Slides: Google Drive › *Module 01 - Python That Runs Anywhere* (`PyAIML_Module_1_Student.pptx`)

## The two stages of this chapter

| Stage | Question | Command | Cost | Shortcut (Mac, Linux, WSL) |
|---|---|---|---|---|
| **1. Do the lab** | Does my script read all 5,000 rows and save `summary.json`? | `python3 chapter-07-files-errors-and-the-box/stage-1-local/inspect_data.py` | Free | `make local` |
| **2. Check it** | Does every number match what the slides promise? | `python3 check.py 7` | Free | `make check` |

Run every command from the **repo root** (the `python-for-ai-ml` folder). Windows: `py` instead of `python3`.
**`make` is the shortcut, not the lesson:** type the commands by hand first.

> **Watching the videos?** They show `python3 modules/module-1/scripts/inspect_data.py`. That still works:
> it runs this chapter's `stage-1-local/inspect_data.py`. Same data, same numbers.

---

## Start here: a story

Friday, 5 p.m.: the notebook runs. Monday, 9 a.m.: `ModuleNotFoundError`.

**"Nobody touched the code. So what broke?"**

By the end of this chapter you'll know the answer, and you'll never lose a Monday morning to it again.

## Where you are

In Part 1 you learned the core of Python with 10 payments typed by hand. Now it's time for the
**real file**: all 5,000 payments in `data/transactions.csv`. Real files bring three new problems,
and this chapter solves each one:

| Problem | Today's answer |
|---|---|
| Your code needs to read a file, which might be missing or messy | `csv`, `with open`, `try` / `except` |
| From Chapter 08 on, you need **packages** other people wrote (pandas, scikit-learn) | `pip`, inside a **virtual environment** |
| Your project must run the same on every computer, next year too | a pinned `requirements.txt` |

## The big idea, in one line: make it run anywhere; then make it right

| | Idea | In plain words |
|---|---|---|
| 01 | **One box per project** | A private folder of tools for each project, plus a written list of them. No more "it works on my machine". |
| 02 | **Files are messy** | Blank cells, numbers stored as text, missing files. Expect them. |
| 03 | **Fail loudly** | When something is wrong, stop and say so in one plain sentence. |

## Today's phrase: Box it. Pin it. Rebuild it.

Think of a **recipe card**. A dish tastes the same in any kitchen only if the recipe lists exact amounts.
Your project's box (`.venv`) is a clean kitchen; `requirements.txt` is the recipe card.

---

## New words

| Word | Meaning | Everyday comparison |
|---|---|---|
| **CSV file** | A spreadsheet saved as plain text: one row per line, commas between columns. | A table written on paper. |
| **Package** | Free code someone else wrote that you install. | An app, but for Python. |
| **pip** | The tool that installs packages. | Python's app store. |
| **Virtual environment (venv)** | A private box of packages for one project, in a `.venv` folder. | A lunchbox, not a shared fridge. |
| **requirements.txt** | The list of every package and its exact version. | The recipe card. |
| **Exception** | Python's word for an error that happens while running. You can catch it. | A smoke alarm. |
| **Command-line option** | Extra settings you type after a script's name: `--input data/x.csv`. | Telling the waiter "no onions". |

---

## Sections at a glance

| # | Section | Time |
|---|---|---|
| 01 | [Works on My Machine](#01--works-on-my-machine) | ~7 min |
| 02 | [Virtual Environments](#02--virtual-environments) | ~9 min |
| 03 | [Reading a CSV file](#03--reading-a-csv-file) | ~10 min |
| 04 | [Files, Data and Errors](#04--files-data-and-errors) | ~8 min |
| 05 | [Build It: Inspect a Real Dataset](#05--build-it-inspect-a-real-dataset) | ~15 min |

---

## 01 · Works on My Machine

**It ran on Friday. It broke on Monday.**

| Fri 17:00 | `pip install` | Mon 09:00 | 3 hours |
|---|---|---|---|
| the code works | a teammate updates one tool everyone shares | same code, new laptop, new Python | lost before anyone finds the cause |

**The code was fine.** Nobody wrote down which tools it needed, so nobody could rebuild it.

### Don't blame the code

Python projects use **packages**: free add-on tools other people wrote. Put them all in one shared place, and every project shares, and breaks, the same pile. The project had no written record of what it needed.

The fix has three parts, and each one matches today's phrase:

| Fix | What it means | Phrase |
|---|---|---|
| **1. Separate** | Each project gets its own packages. One upgrade can't break another project. | **Box it** |
| **2. Written down** | Each tool and its exact version, listed in a file called `requirements.txt`. | **Pin it** |
| **3. Rebuildable** | Anyone rebuilds the same setup with one command. | **Rebuild it** |

---

## 02 · Virtual Environments

That's the official name for **the box**. Think separate lunchboxes, not one shared fridge everyone grabs from.

**One shared install changes every project at once.**

- ❌ **Shared (risky):** `pip install pandas` → every project changes. Breaks easily; hard to see.
- ✅ **One box per project (safe):** `project/` → `.venv/` → `requirements.txt`

| Step | Command | What it does |
|---|---|---|
| **Box it** | `python3 -m venv .venv` | A private copy of Python inside the project folder. |
| **Pin it** | `pip freeze` | Lists every tool and exact version, so you can save it. |
| **Rebuild it** | `pip install -r requirements.txt` | Recreates the exact same box on any machine. |

### The commands you'll type in every project

A **virtual environment** is a private box of Python packages that belongs to one project. Nothing you install there touches the rest of your computer, and you can delete it and rebuild it in seconds.

**macOS · Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pandas
pip freeze > requirements.txt
```

**Windows · PowerShell**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install pandas
pip freeze > requirements.txt
```

Your prompt now starts with **`(.venv)`**. That is how you know you are inside the box.

> **Why does `.venv` start with a dot?** A dot just hides the folder in normal file views. It's still there.
>
> **Stuck?** Windows *"running scripts is disabled"* → run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, answer `Y`, and activate again. Mac *"command not found: python3"* → Python isn't installed yet; go back to [START-HERE.md](../START-HERE.md).

---

## 03 · Reading a CSV file

Open `data/transactions.csv` in VS Code. It's just text:

```text
txn_id,amount,merchant,hour,is_fraud
T00001,68.97,online,12,0
T00002,227.64,electronics,17,0
...
T00007,,electronics,2,1
```

The first line is the **header** (the column names). Every other line is one row. See row
`T00007`? Two commas in a row: a **blank** amount. You met this payment in Chapter 03.

Python's built-in `csv` module turns the file into the shape you learned in Chapter 05,
**a list of dicts**, one per row:

```python
import csv

with open("data/transactions.csv", newline="") as f:     # open the file, and close it when done
    rows = list(csv.DictReader(f))                       # one dict per row; header = keys

print(len(rows))          # 5000
print(rows[0])            # {'txn_id': 'T00001', 'amount': '68.97', 'merchant': 'online', 'hour': '12', 'is_fraud': '0'}
```

Look closely at `rows[0]`: **every value is a string**, even `'68.97'` and `'0'`. Files give
you text (Chapter 02). And the blank amount in `T00007` arrives as `''`, an empty string.

From here, everything is Part 1: loop over `rows`, convert with `float()`, skip blanks, count
with the grouping pattern, and save with `json`. The build script does exactly that.

### Command-line options with argparse

The build script lets you choose its input and output files when you run it:

```bash
python3 chapter-07-files-errors-and-the-box/stage-1-local/inspect_data.py --input data/transactions.csv --out summary.json
```

That's Python's built-in `argparse` module:

```python
parser = argparse.ArgumentParser(description="Inspect the course dataset.")
parser.add_argument("--input", default="data/transactions.csv", help="CSV file to inspect")
parser.add_argument("--out", default="summary.json", help="where to save the summary")
args = parser.parse_args()          # args.input and args.out now hold the values
```

You get a free help page, too: add `--help` to the command and run it. Every serious tool you
build from here on takes options this way, so the same code can run on different data.

---

## 04 · Files, Data and Errors

### Real files are messy, every time

| Problem | What happens | How you check for it |
|---|---|---|
| ⚠️ **Blank cells** | An empty cell comes in as empty text (`""`), not as 0. | `r["amount"] == ""` |
| ⚠️ **Numbers stored as text** | CSV files give you text. Text `'42.5'` is not the number 42.5. | `float(r["amount"])` |
| ⚠️ **Missing files** | Wrong folder or wrong file name: the most common beginner error. | `FileNotFoundError` |

These happen all the time. Write code that checks for them.

### Fail loudly, in a sentence a human can act on

```python
def load_rows(path):
    try:
        with open(path, newline="") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        sys.exit(f"error: {path} not found."
                 " Are you in the repo root?")
```

| Piece | What it does |
|---|---|
| `with open(...)` | Opens the file and always closes it, even if something fails. |
| `try / except` | Try something. If a known error happens, handle it calmly. |
| `sys.exit("...")` | Stop with a message that says what to do next. |
| `Traceback (most recent…` | A wall of red error text scares people. One clear sentence helps. |

**Good errors save more time than clever code.**

---

## 05 · Build It: Inspect a Real Dataset

**Do it with plain Python, once.** No extra tools yet; pandas comes in Chapter 08. Plain Python can load, count and summarize a real dataset, using only what you learned in Part 1. Doing it by hand once makes the shortcuts make sense later.

- **5,000 card transactions:** `amount`, `merchant`, `hour`, `is_fraud` (1 = fraud, 0 = not)
- **Some of it is messy:** blank amounts, like real data
- The same dataset is used in every chapter from here to the end.

> The first three steps are today's phrase: **Box it. Pin it. Rebuild it.**

### Step 1 of 6 · Get the latest course files, and look around

```bash
cd python-for-ai-ml         # if you're not there already
git pull                    # download any updates to the course
ls                          # Windows: dir
```

Look before you run anything:

| You'll see | What it is |
|---|---|
| `data/` | `transactions.csv` + `make_data.py` |
| `chapter-01-…` to `chapter-14-…` | one folder per chapter: the lesson (`README.md`) and its scripts (`stage-1-local/`) |
| `requirements.txt` | the list of tools + versions |

> **Stuck?** `not a git repository` → you're in the wrong folder: `cd python-for-ai-ml`. Never cloned it? See [START-HERE.md](../START-HERE.md), step 2.

### Step 2 of 6 · Create the box, and step inside it

```bash
pwd                         # must end in python-for-ai-ml
```

| macOS · Linux | Windows · PowerShell |
|---|---|
| `python3 -m venv .venv` | `py -m venv .venv` |
| `source .venv/bin/activate` | `.venv\Scripts\Activate.ps1` |

Your prompt now starts with `(.venv)`. Every command from here runs inside it.

> **Stuck?** Wrong folder is the number one problem here: `cd python-for-ai-ml` and try again.

### Step 3 of 6 · Install the tools on the list

```bash
pip install -r requirements.txt
pip freeze | grep -i pandas       # Windows: pip freeze | findstr pandas
```

One command installs the exact tools and versions this course uses. That's why we write the list down.

**You should see:** some downloading, then `pandas==3.0.5`. Same version as everyone else.

> **Stuck?** If pip errors or installs to the wrong place, check for `(.venv)` at the start of the line. If it's missing, activate again.

### Step 4 of 6 · Run the inspector script

```bash
python3 chapter-07-files-errors-and-the-box/stage-1-local/inspect_data.py
```

**You should see exactly these numbers.** Everyone has the same data file, so everyone gets the same answers.

```
rows                       5000
missing_amount             83
fraud_rows                 137
fraud_rate_pct             2.74
fraud_rate_by_merchant_pct {'electronics': 4.6, 'fuel': 2.1, 'grocery': 2.1, 'online': 3.2, 'travel': 1.7}
saved -> summary.json
```

| Line | Meaning |
|---|---|
| `rows` | the file loaded: 5,000 records |
| `missing_amount` | 83 blanks we must deal with |
| `fraud_rate_pct` | only 2.74% are fraud. **Remember this number.** |

> **Stuck?** `No such file or directory` → wrong folder: `pwd`, then `cd python-for-ai-ml`. `No module named ...` → you're outside the box; activate again.

### Step 5 of 6 · Break it on purpose

```bash
python3 chapter-07-files-errors-and-the-box/stage-1-local/inspect_data.py --input data/missing.csv
```

That file doesn't exist, on purpose. Instead of a wall of red error text, you get one sentence that says what to check:

```
error: data/missing.csv not found. Are you in the repo root?
```

Open [`stage-1-local/inspect_data.py`](stage-1-local/inspect_data.py) and find the `try` / `except`. That's the pattern from Section 04, in real code.

Check it the official way too:

```bash
python3 check.py 7
```

**You should see:** `✅ Chapter 07 passed.`

### Step 6 of 6 · Read what the numbers are telling you

```bash
cat summary.json        # Windows: type summary.json
```

| 5,000 | 137 | 2.74% | 97.3% |
|---|---|---|---|
| transactions | are fraud | fraud rate | accuracy of a model that always says "not fraud" |

Same numbers as Chapter 01's `hello_ai.py`, but this time the computer counted them from the file itself. When something is rare, **"accuracy" can fool you:** a useless model scores 97%. Chapter 09 shows a better score.

### Commands explained: every command, piece by piece

```bash
python3 chapter-07-files-errors-and-the-box/stage-1-local/inspect_data.py --input data/transactions.csv --out summary.json
```

| Piece | Meaning |
|---|---|
| `$` / `>` | The prompt sign. `$` on Mac, `>` on Windows. Don't type it. |
| `# comment` | A note for you. The computer ignores everything after `#`. |
| `python3` / `py` | Start Python. Mac and Linux use `python3`; Windows uses `py`. |
| `chapter-01-…/stage-1-local/inspect_data.py` | The file to run, written as its folder address. |
| `--input data/transactions.csv` | Which file to inspect. This is the default, so it's optional. |
| `--out summary.json` | Where to save the summary. Also optional. |
| `A \| B` | Pipe: send what A prints into B. |
| `A && B` | Run B only if A succeeded. |

**Windows · PowerShell:** `py chapter-07-files-errors-and-the-box\stage-1-local\inspect_data.py --input data\transactions.csv`

**You should see:** the same six lines as step 4. The `--options` only change which files it uses.

---

## Your turn (3 minutes): delete your box, then rebuild it

1. **Delete it:** `deactivate`, then delete the `.venv` folder. It's safe: nothing in it is precious.
   Mac/Linux: `rm -rf .venv` · Windows: `Remove-Item -Recurse .venv`
2. **Rebuild it:** recreate `.venv`, activate it, then `pip install -r requirements.txt`.
3. **Prove it:** run `inspect_data.py` again. Same 5,000 rows and 2.74%? You rebuilt a project from its recipe.

## Self-check, from memory

Close your notes. Answer out loud:

**"What three steps let a stranger run your project?"**

<details>
<summary>Check yourself</summary>

- **Box it:** `python3 -m venv .venv`
- **Pin it:** `pip freeze > requirements.txt`
- **Rebuild it:** `pip install -r requirements.txt`

Two out of three is great for day one.
</details>

## Recap · your win: four new skills

- ✅ **Box it. Pin it. Rebuild it.** venv, freeze, install -r. A stranger can now rebuild and run your project.
- ✅ **Real files.** `csv.DictReader` gives a list of dicts; every value arrives as text.
- ✅ **Expect messy files.** Blanks, wrong types, missing files. Check for them before you trust anything.
- ✅ **Read the numbers.** Only 2.74% is fraud, so "accuracy" can fool you. Remember 97.3%.

## Where this shows up in real AI systems

"Box it, pin it, rebuild it" is how every production AI system is deployed. The box becomes a
**Docker container**, the recipe card becomes a lock file, and "rebuild it" happens on a
server automatically, hundreds of times a day. CI (the robot that checks this course on Mac,
Windows and Linux every time it changes) does exactly your three steps. Same idea, bigger kitchen.

## Before Chapter 08

Look at your `summary.json` and ask one question:

**"If only 2.7% is fraud, what does a useless model score?"**

The answer is 97.3%, and most people would trust it. Chapter 09 shows a score that can't be fooled.

**Next · [Chapter 08: pandas and NumPy](../chapter-08-pandas-and-numpy/README.md).**
Your box is ready, so install real data tools: the same 40 lines of counting, in 4 lines, and the first patterns a model could learn.

---

## Appendix A · Exercises (do these before Chapter 08)

Everyone: do at least **01** and **08**. The rest are bonus.

| # | Exercise | Task |
|---|---|---|
| 01 | **Rebuild your venv** | Delete `.venv`, recreate it, reinstall from `requirements.txt`. |
| 02 | **Spot the difference** | `pip freeze` before and after installing one package. Spot the change. |
| 03 | **Read the help** | Run `inspect_data.py --help`. Where does that text come from in the code? |
| 04 | **Count by hand** | Extend `inspect_data.py`: count rows per merchant (Chapter 05's grouping pattern). |
| 05 | **Count by hour** | Extend `inspect_data.py`: fraud rate for hours 0-4 vs the rest. |
| 06 | **Fix text numbers** | Compute the average amount. Handle the blank strings. |
| 07 | **Improve an error** | Make a CSV with a missing column and run the inspector on it. Read the message. Can you make it even clearer? |
| 08 | **Answer the question** | What accuracy does "always not fraud" get? Show your math. |

<details><summary>Hints for 05 and 06</summary>

05: `night = [r for r in rows if int(r["hour"]) <= 4]`, then reuse `fraud_rate(night)`.
06: `known = [float(r["amount"]) for r in rows if r["amount"] != ""]`, then `sum(known) / len(known)`.
</details>

Stuck on an exercise? Post the exact error message. Copying the error is a skill, too.

## Appendix B · Glossary: every term from Chapter 07

| Term | Meaning |
|---|---|
| **Python** | A programming language that reads almost like English; the main language of AI. |
| **Terminal** | A window where you type commands instead of clicking. |
| **Package** | Free code someone else wrote that you install. |
| **pip** | Python's app store for tools. Use it inside your venv. |
| **Script** | A `.py` text file of Python steps, run top to bottom. |
| **Virtual environment** | A private toolbox for one project, kept in a `.venv` folder. |
| **requirements.txt** | The recipe card: every tool and exact version a project needs. |
| **List** | Items in order, counted from 0: `[0.2, 0.9, 0.4]`. |
| **Dict** | Labels with values, like one row of a table: `{"amount": 42.5}`. |
| **Function** | A named step you can reuse: `def fraud_rate(rows): ...` |
| **Comprehension** | A loop written in one line, to pick or change items. |
| **Fraud rate** | Fraud rows ÷ all rows. Here 2.74%: a rare event. |

