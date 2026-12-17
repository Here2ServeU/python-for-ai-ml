# Start here: set up your computer

**You need no programming background.** This page gets you from a normal computer to ready
for [Chapter 01](chapter-01-python-that-runs-anywhere). You do it once.

**Time:** about 10 minutes. **Cost:** nothing.

Go in order. After each step, compare your screen with **You should see**.

---

## 1. Install Python and Git

You need **Python 3.11+**, **Git** and a **terminal**.

| macOS · Terminal | Windows · PowerShell |
|---|---|
| `brew install python git` | `winget install Python.Python.3.12` |
| `brew install --cask visual-studio-code` | `winget install Git.Git` |
| `python3 --version && git --version` | `py --version; git --version` |

**You should see:** two version numbers. Mac `brew: command not found`? Install Homebrew first
from [brew.sh](https://brew.sh). Windows `py is not recognized`? Close and reopen PowerShell.

## 2. Get the course

```bash
git clone https://github.com/Here2ServeU/python-for-ai-ml && cd python-for-ai-ml
```

## 3. Box it, then rebuild it

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**Windows (PowerShell)**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**You should see:** your prompt now starts with `(.venv)`. That's how you know you're inside the box.

> **Windows tip:** if `Activate.ps1` is blocked, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`
> once, then try again. Use `py` wherever the slides say `python3`.

## 4. Check it works

```bash
python3 -m unittest discover -s tests       # Windows: py -m unittest discover -s tests
```

**You should see:** `OK` at the end.

## 5. Start Chapter 01

Open the [Chapter 01 lesson](chapter-01-python-that-runs-anywhere/README.md). It explains every
step you just did, then you build your first real script.

## If you get stuck

- `No module named ...` → you're outside the box. Activate `.venv` again.
- `No such file or directory` → wrong folder. `pwd` must end in `python-for-ai-ml`.
- Stuck inside a command? Press **Ctrl + C** to cancel, then type the line again.
