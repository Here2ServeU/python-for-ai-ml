"""Old path from the videos. This script moved to chapter-02-a-model-you-can-trust/stage-1-local/train.py.

Both commands work the same (run them from the repo root):
    python3 modules/module-2/scripts/train.py
    python3 chapter-02-a-model-you-can-trust/stage-1-local/train.py
"""
import runpy
import sys
from pathlib import Path

target = Path(__file__).resolve().parents[3] / "chapter-02-a-model-you-can-trust" / "stage-1-local" / "train.py"
sys.argv[0] = str(target)
runpy.run_path(str(target), run_name="__main__")
