# Changelog

## 2026-12-17 · Rewritten for complete beginners: 14 chapters, zero to AI/ML systems

The course now starts from "what is a program?" and ends with a tested, served, monitored AI system.

- **New Part 1 · Python from zero (Chapters 01-06):** print and errors, values and types,
  decisions, lists and loops, dicts and JSON, functions and tests. Plain Python only, nothing to
  install. Every example uses the first 10 rows of the real dataset, so the fraud story starts on day one.
- **Part 2 · Real data:** the old Module 1 is now **Chapter 07** (Files, Errors and the Box),
  plus a new **Chapter 08** (pandas and NumPy).
- **Part 3 · Machine learning:** the old Modules 2 and 3 are now **Chapters 09 and 10**. Chapter 09
  adds `rules_vs_model.py`: your Chapter 06 rules vs the model, with a confusion matrix.
- **New Part 4 · AI/ML systems engineering (Chapters 11-14)** and the `fraudkit/` package:
  modules, classes, dataclasses and type hints; unit tests, logging and settings; a saved model
  with a model card and a FastAPI service; a quality gate, smoke test and drift check
  (`python3 -m fraudkit ship`).
- **New `check.py`:** `python3 check.py 3` checks one chapter in plain English; `python3 check.py all` checks them all.
  Tests are now one file per chapter in `tests/`. Chapters that need the box skip with a clear message until it's built.
- New: `docs/CHEATSHEET.md`, an A-Z `GLOSSARY.md`, a 14-chapter `PROGRESS.md` and `COURSE_MAP.md`,
  exercises **with solutions** in every chapter, and `.gitattributes` so the dataset is identical on every computer.
- `requirements.txt` adds `joblib`, `fastapi`, `uvicorn` and `httpx` (Chapters 13-14).
- CI now also proves Chapters 01-07 work with **nothing** installed but Python.
- **Nothing to relearn from the videos:** the Module 1-3 scripts, data and numbers are unchanged,
  and `python3 modules/module-N/scripts/<script>.py` still works.

Already cloned the course? Run `git pull` in your `python-for-ai-ml` folder.

## 2026-12-17 · Current model

- Chapter 03's `explain.py` and README now use `claude-sonnet-4-6`. The old default,
  `claude-sonnet-4-5`, has been retired, so real (non-`--offline`) calls with it fail.
  Prices are unchanged ($3 in / $15 out per million tokens), so every number in the course still holds.

Already cloned the course? Run `git pull` in your `python-for-ai-ml` folder.

## 2026-12-17 · Course structure

The course now uses the same layout as the T2S signature tracks
(*Zero to AI/ML Systems Engineering* and *ARK Agent Platform*).

- `modules/module-N/` became `chapter-0N-<name>/`, each with `README.md`, `Makefile`,
  `stage-1-local/` (the script) and `docs/build-along.md`.
- New at the top: `START-HERE.md`, `COURSE_MAP.md`, `PROGRESS.md`, `GLOSSARY.md`,
  `docs/CHAPTER_TEMPLATE.md` and a `Makefile` (`make box`, `make run`, `make check`).
- `tests/test_course.py` now points at the chapter scripts. Each chapter's `make check`
  runs its own tests; CI still runs them all on Mac, Linux and Windows.
- **Nothing to relearn:** the scripts, data and numbers are unchanged. The old
  `python3 modules/module-N/scripts/<script>.py` commands shown in the videos still work;
  they run the chapter's script.

Already cloned the course? Run `git pull` in your `python-for-ai-ml` folder.
