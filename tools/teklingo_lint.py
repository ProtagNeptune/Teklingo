#!/usr/bin/env python3
"""Keep the original command and imports working from the repository."""

import sys
from pathlib import Path
from runpy import run_path

_root = Path(__file__).resolve().parents[1]
_resources = _root / "skills/teknika/resources"
_script = _resources / "tools/teklingo_lint.py"


def _real_path(arg):
    """Without symlink support, Git writes the link target as text. Use the target."""
    path = Path(arg).parent.resolve() / Path(arg).name
    if not path.is_relative_to(_root):
        return arg
    path = path.relative_to(_root)
    if path.parts[:1] not in (("rules",), ("third_party",)) and path.parts[:2] != ("tools", "teklingo_langs"):
        return arg
    if path.name == "SKILL.md":
        path = path.with_name("guide.md")
    return str(_resources / path)


if __name__ == "__main__":
    sys.argv[1:] = map(_real_path, sys.argv[1:])
    run_path(str(_script), run_name="__main__")
else:
    globals().update({k: v for k, v in run_path(str(_script)).items() if not k.startswith("__")})
