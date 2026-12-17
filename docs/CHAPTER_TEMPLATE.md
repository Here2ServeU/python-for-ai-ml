# Chapter Template

Every chapter uses the same layout and the same stages, so you always know where you are
and what comes next. It matches the T2S signature tracks.

## Folder layout

```text
chapter-NN-name/
  README.md          The lesson: story, phrase, new words, sections, Build It step by step
                     with "You should see", self-check, recap, exercises, glossary.
  Makefile           make local · make check (Mac, Linux, WSL).
  stage-1-local/     The chapter's script. Runs free on your laptop.
  docs/
    build-along.md   One page: block added, you-do steps, checkpoint, stuck cards, recall question.
```

Shared by every chapter, at the repo root: `data/` (one dataset) and `tests/test_course.py`
(Stage 2). Run every command from the repo root, inside `.venv`.

## Commands

| Command | What it does | Cost |
|---|---|---|
| `make help` | Lists the commands | Free |
| `make tools` | Checks Python, the box and the pinned tools | Free |
| `make local` | Stage 1: runs this chapter's script | Free |
| `make check` | Stage 2: this chapter's tests, in a temporary folder | Free |

Windows PowerShell has no `make`. Every README shows the plain `py` command for each step.

## The rules every chapter follows

- **Show the real command first.** `make` repeats what the README taught; it never replaces it.
- **Everyone gets the same numbers.** One dataset, pinned versions, a fixed seed.
- **Break it on purpose.** Every chapter has a step that fails, and the error must be clear.
- **Secrets never in code.** Keys live in environment variables; `.env` is in `.gitignore`.
