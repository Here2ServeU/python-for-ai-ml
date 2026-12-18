"""Check your work, one chapter at a time. Run it from the repo root:

    python3 check.py            list the chapters
    python3 check.py 3          check Chapter 03
    python3 check.py all        check every chapter (the same thing CI runs)

(Windows: use  py check.py 3)
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TESTS = ROOT / "tests"
CHAPTERS = {int(p.name[8:10]): p.name for p in sorted(ROOT.glob("chapter-[0-9][0-9]-*"))}


def check(n: int) -> bool:
    name = CHAPTERS[n]
    files = sorted(TESTS.glob(f"test_ch{n:02d}*.py"))
    sys.path.insert(0, str(TESTS))
    suite = unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromName(f.stem) for f in files)
    print(f"\n=== Checking {name} ===", flush=True)
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    if result.failures or result.errors:
        print(f"❌ Chapter {n:02d}: not yet. Read the first error above, fix it, then run this again.")
        return False
    if result.skipped:
        print(f"⏸  Chapter {n:02d}: {len(result.skipped)} check(s) skipped. Reason: {result.skipped[0][1]}")
        return False
    print(f"✅ Chapter {n:02d} passed. Tick it off in PROGRESS.md!")
    return True


def main() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")     # so the ✅ shows up on every computer
        except (AttributeError, ValueError):
            pass
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg in ("", "-h", "--help"):
        print(__doc__)
        for n, name in CHAPTERS.items():
            print(f"  {n:>2}  {name}")
        return
    if arg == "all":
        results = [check(n) for n in CHAPTERS]
        print(f"\n{sum(results)} of {len(results)} chapters passed.")
        sys.exit(0 if all(results) else 1)
    try:
        n = int(arg)
        CHAPTERS[n]
    except (ValueError, KeyError):
        sys.exit(f"error: no chapter {arg!r}. Try a number from 1 to {max(CHAPTERS)}, or 'all'.")
    sys.exit(0 if check(n) else 1)


if __name__ == "__main__":
    main()
