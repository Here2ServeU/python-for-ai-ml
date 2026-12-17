"""Old path from the videos. This script moved to chapter-01-python-that-runs-anywhere/stage-1-local/inspect_data.py.

Both commands work the same (run them from the repo root):
    python3 modules/module-1/scripts/inspect_data.py
    python3 chapter-01-python-that-runs-anywhere/stage-1-local/inspect_data.py
"""
import runpy
import sys
from pathlib import Path

target = Path(__file__).resolve().parents[3] / "chapter-01-python-that-runs-anywhere" / "stage-1-local" / "inspect_data.py"
sys.argv[0] = str(target)
runpy.run_path(str(target), run_name="__main__")
