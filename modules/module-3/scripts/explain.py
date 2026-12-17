"""Old path from the videos. This script moved to chapter-03-make-it-explain-itself/stage-1-local/explain.py.

Both commands work the same (run them from the repo root):
    python3 modules/module-3/scripts/explain.py
    python3 chapter-03-make-it-explain-itself/stage-1-local/explain.py
"""
import runpy
import sys
from pathlib import Path

target = Path(__file__).resolve().parents[3] / "chapter-03-make-it-explain-itself" / "stage-1-local" / "explain.py"
sys.argv[0] = str(target)
runpy.run_path(str(target), run_name="__main__")
