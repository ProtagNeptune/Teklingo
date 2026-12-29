#!/usr/bin/env python3
"""Keep the original command and imports working from the repository."""

from pathlib import Path
from runpy import run_path

_script = Path(__file__).resolve().parents[1] / "skills/teknika/resources/tools/teklingo_lint.py"
if __name__ == "__main__":
    run_path(str(_script), run_name="__main__")
else:
    globals().update({k: v for k, v in run_path(str(_script)).items() if not k.startswith("__")})
