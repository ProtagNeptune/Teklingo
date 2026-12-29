#!/usr/bin/env python3
"""Keep the original command and imports working from the repository."""

import re
import sys
from pathlib import Path
from runpy import run_path

_root = Path(__file__).resolve().parents[1]
_script = _root / "skills/teknika/resources/tools/teklingo_lint.py"
if __name__ == "__main__":
    if Path.cwd() == _root:
        # Without symlink support, Git writes the link targets as text in rules/.
        sys.argv[1:] = [re.sub(r"^(?:\.[/\\])?rules[/\\]", "skills/teknika/resources/rules/", a) for a in sys.argv[1:]]
    run_path(str(_script), run_name="__main__")
else:
    globals().update({k: v for k, v in run_path(str(_script)).items() if not k.startswith("__")})
