# Changelog

## 2026-12-18 · Three chapters only

- Removed the `modules/` folder. The course is now just the three chapters; run each
  script from its chapter folder, for example
  `python3 chapter-01-python-that-runs-anywhere/stage-1-local/inspect_data.py`.
- The READMEs now say "Chapter" everywhere (the videos and slides still say "Module 1, 2, 3").
- CI runs only the chapter scripts.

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
