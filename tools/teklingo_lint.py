#!/usr/bin/env python3
"""Keep the original command and imports working from the repository."""

import sys
from glob import glob
from pathlib import Path
from runpy import run_path

_script = Path(__file__).resolve().parents[1] / "skills/teknika/resources/tools/teklingo_lint.py"


def _follow_links(arg):
    """Without symlink support, Git writes the link target as text. Follow it."""
    for name in sorted(glob(arg)) or [arg]:
        try:
            text = Path(name).read_text(encoding="utf-8")
        except (OSError, ValueError):  # an option, a folder or a file for the linter to report
            text = ""
        if text.startswith("../") and "\n" not in text and (Path(name).parent / text).is_file():
            name = str(Path(name).parent / text)
        yield name


if __name__ == "__main__":
    sys.argv[1:] = [name for arg in sys.argv[1:] for name in _follow_links(arg)]
    run_path(str(_script), run_name="__main__")
else:
    globals().update({k: v for k, v in run_path(str(_script)).items() if not k.startswith("__")})
