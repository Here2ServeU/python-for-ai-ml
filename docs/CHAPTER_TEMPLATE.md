# Chapter Template

Every chapter uses the same layout and the same stages, so you always know where you are
and what comes next. It matches the T2S signature tracks.

## Folder layout

```text
chapter-NN-name/
  README.md          The lesson (see "Inside every README" below).
  Makefile           make local · make check (optional, Mac, Linux, WSL).
  stage-1-local/     The scripts: small numbered lessons (01_*.py, 02_*.py ...) plus the
                     chapter's build. All run free on your laptop.
  docs/
    build-along.md   One page: block added, you-do steps, checkpoint, stuck cards, recall question.
```

Shared by every chapter, at the repo root: `data/` (one dataset), `fraudkit/` (the package built
in Chapters 11-14), `tests/` (Stage 2, one file per chapter) and `check.py`.
Run every command from the repo root.

## Inside every README

1. **Header:** part, chapter number, time, cost, what it needs; today's phrase and big idea.
2. **The two stages:** the Stage 1 command and `python3 check.py N`.
3. **Start here: a story.** A real situation that makes the chapter's idea necessary.
4. **What you'll be able to do** after the chapter.
5. **New words**, with everyday comparisons.
6. **Sections:** each with code you run, **You should see**, and a plain-English table.
7. **Build it:** the chapter's piece of the fraud system, step by step.
8. **Break it on purpose:** a guided mistake, and what the error means.
9. **Your turn**, **Self-check from memory**, **Recap**.
10. **Where this shows up in real AI systems:** the systems-engineer lens.
11. **Appendix A · Exercises, with solutions** · **Appendix B · Glossary.**

## Commands

| Command | What it does | Cost |
|---|---|---|
| `python3 check.py N` | Stage 2: this chapter's checks, with a plain-English result | Free |
| `python3 check.py all` | Every chapter (what CI runs) | Free |
| `make help` | Lists the chapter's shortcuts | Free |
| `make local` | Stage 1: runs this chapter's build | Free |
| `make check` | Same as `python3 check.py N` | Free |

Windows PowerShell has no `make`. Every README shows the plain `python3` command; Windows uses `py`.

## The rules every chapter follows

- **Assume nothing.** Every new word is explained the first time it appears.
- **Show the real command first.** `make` repeats what the README taught; it never replaces it.
- **Everyone gets the same numbers.** One dataset, pinned versions, fixed seeds.
- **Break it on purpose.** Every chapter has a step that fails, and the error must be clear.
- **Every example is about the fraud system.** No toy examples that lead nowhere.
- **Secrets never in code.** Keys live in environment variables; `.env` is in `.gitignore`.
