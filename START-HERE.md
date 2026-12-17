# Start here: set up your computer

**You need no programming background.** This page gets you from a normal computer to ready
for [Chapter 01](chapter-01-python-that-runs-anywhere). You do it once.

**Time:** about 10 minutes. **Cost:** nothing.

Go in order. After each step, compare your screen with **You should see**.

---

## 0. Watch the setup video for your computer

Before anything else, watch the one for your computer. It shows every click, and it
installs everything this course needs: Git, Python and VS Code.

| Your computer | Video | Length |
|---|---|---|
| Mac | [How to Install Git, Python and Visual Studio Code on Mac](https://www.youtube.com/watch?v=8ZIiXg4XOY0) | about 16 min |
| Windows | [How to Install Git, Python and Visual Studio Code on Windows](https://www.youtube.com/watch?v=f091sbQSv7I) | about 28 min |

More setup videos: [youtube.com/@BuildWithEmmanuelN](https://www.youtube.com/@BuildWithEmmanuelN).

## Your first 10 minutes in a terminal

The **terminal** is a window where you type instructions instead of clicking. Each
instruction is called a **command**. You type it (or paste it), press **Enter**, and read
the answer.

- **Open it on a Mac:** press `Cmd + Space`, type `Terminal`, press **Enter**.
- **Open it on Windows:** click Start, type `PowerShell`, press **Enter**.
- **The grey boxes in this course are commands.** Copy one line, paste it, press **Enter**,
  read the answer, then do the next line.
- **When it asks for your password, nothing appears as you type.** That's normal. Type it
  and press **Enter**.
- **Text after a `#` is a note for you.** You don't need to type it.
- **It's finished when you can type again.** To stop a command that is still running, press
  `Ctrl + C`.

Try your first command. Type it and press **Enter**:

```bash
echo hello
```

**You should see** `hello`. You just talked to the computer.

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

> **About `make`:** each chapter also has `make` shortcuts (Mac, Linux, WSL). They're optional.
> Every page shows the plain `python3` / `py` command, and that's all you need.

## 5. Start Chapter 01

Open the [Chapter 01 lesson](chapter-01-python-that-runs-anywhere/README.md). It explains every
step you just did, then you build your first real script.

## If you get stuck

- `No module named ...` → you're outside the box. Activate `.venv` again.
- `No such file or directory` → wrong folder. `pwd` must end in `python-for-ai-ml`.
- Stuck inside a command? Press **Ctrl + C** to cancel, then type the line again.
