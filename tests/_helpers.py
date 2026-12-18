"""Shared helpers for the chapter checks. Run checks with:  python3 check.py 3"""
import importlib.util
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "transactions.csv"


def chapter(n: int) -> Path:
    """The stage-1-local folder of chapter n."""
    return next(ROOT.glob(f"chapter-{n:02d}-*")) / "stage-1-local"


def run(*args, cwd=ROOT, env_extra=None, drop_env=()):
    """Run a Python file (or -m module) exactly like a learner would, and capture what it prints."""
    env = {k: v for k, v in os.environ.items() if k not in drop_env}
    env.update(env_extra or {})
    env["PYTHONIOENCODING"] = "utf-8"
    return subprocess.run([sys.executable, *map(str, args)], cwd=cwd, env=env,
                          capture_output=True, text=True, encoding="utf-8")


def has(*modules: str) -> bool:
    return all(importlib.util.find_spec(m) is not None for m in modules)


def needs(*modules: str):
    """Skip a test class with a helpful message if the box (.venv) isn't set up yet."""
    return unittest.skipUnless(
        has(*modules),
        f"needs {', '.join(modules)}: build your .venv box first (Chapter 07), "
        "then: pip install -r requirements.txt")


class ScriptTest(unittest.TestCase):
    def ok(self, result):
        """The script must finish without an error. Show its error if it didn't."""
        self.assertEqual(result.returncode, 0, f"\n--- the script failed ---\n{result.stderr}")
        return result.stdout
