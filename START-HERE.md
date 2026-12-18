# Start here: set up your computer

**You need no programming background.** This page gets you from a normal computer to ready
for [Chapter 01](chapter-01-hello-python/README.md). You do it once.

**Time:** about 15 minutes. **Cost:** nothing.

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

**What are these three things?**

| Tool | What it is | Everyday comparison |
|---|---|---|
| **Python** | The program that reads and runs Python code. | The cook who follows your recipe. |
| **Git** | A tool that downloads (and tracks changes to) code projects. | A delivery van, with a logbook. |
| **VS Code** | A free editor for writing code. | A notebook made for recipes. |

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

You need **Python 3.11 or newer**, **Git** and a **terminal**. (Skip this if the video already did it.)

| macOS · Terminal | Windows · PowerShell |
|---|---|
| `brew install python git` | `winget install Python.Python.3.12` |
| `brew install --cask visual-studio-code` | `winget install Git.Git` |
| | `winget install Microsoft.VisualStudioCode` |

Now check:

| macOS · Terminal | Windows · PowerShell |
|---|---|
| `python3 --version && git --version` | `py --version; git --version` |

**You should see:** two version numbers, like `Python 3.12.4` and `git version 2.45.0`.

> **Stuck?** Mac `brew: command not found`? Install Homebrew first from [brew.sh](https://brew.sh).
> Windows `py is not recognized`? Close and reopen PowerShell.

> **Windows users, one rule for the whole course:** type `py` wherever the course says `python3`.

## 2. Get the course

```bash
git clone https://github.com/Here2ServeU/python-for-ai-ml
cd python-for-ai-ml
```

**You should see:** some "Cloning…" lines. Then your terminal is **inside** the course folder,
the **repo root**. Run every command in this course from here.

```bash
pwd          # where am I? It must end in python-for-ai-ml
```

**Open it in VS Code:** *File → Open Folder…* → choose `python-for-ai-ml`. Then *Terminal → New
Terminal* gives you a terminal that's already in the right folder.

## 3. Check it works

```bash
python3 check.py 1         # Windows: py check.py 1
```

**You should see** a few dots, `OK`, and then:

```
✅ Chapter 01 passed. Tick it off in PROGRESS.md!
```

(It passes before you've done anything because the course ships with working code. Your job in
each chapter is to understand it, change it, break it, and fix it.)

## 4. Start Chapter 01

Open [Chapter 01 · Hello, Python](chapter-01-hello-python/README.md).

**You don't need to install anything else until Chapter 07.** Chapters 01-06 use plain Python.
In Chapter 07 you'll build your project's "box" (a virtual environment) and install the AI
tools into it, with every step explained.

---

## If you get stuck

| You see | Do this |
|---|---|
| `No such file or directory` / `can't open file` | Wrong folder: `cd python-for-ai-ml`, check with `pwd`. |
| `python3: command not found` on Windows | Use `py`. |
| `git: command not found` | Git isn't installed: step 1. |
| `destination path 'python-for-ai-ml' already exists` | You already downloaded it: just `cd python-for-ai-ml`. |
| Stuck inside a command | Press `Ctrl + C`, then type the line again. |

**Getting the latest version later:** inside `python-for-ai-ml`, run `git pull`.
