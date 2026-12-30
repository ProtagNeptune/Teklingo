#!/usr/bin/env python3
"""Check the standalone skill and the links to it."""

import re
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/teknika"
RESOURCES = SKILL / "resources"


def check_links(path, boundary):
    """Local links in the skill must also work outside the repository."""
    for link in re.findall(r"\]\(([^ )#\n]+)", path.read_text(encoding="utf-8")):
        if ":" in link:
            continue
        base = ROOT if link.startswith("/") else path.parent
        target = (base / unquote(link).lstrip("/")).resolve()
        outside = boundary not in (target, *target.parents) or (link.startswith("/") and boundary != ROOT)
        if outside or not target.exists():
            yield f"{path.relative_to(ROOT)}: missing or external path {link}"


def check_skill():
    if list(SKILL.rglob("SKILL.md")) != [SKILL / "SKILL.md"]:
        yield "Expected a single entry point at skills/teknika/SKILL.md"
    for path in SKILL.rglob("*"):
        if path.is_symlink():
            yield f"Unexpected symlink in the skill: {path.relative_to(ROOT)}"
        elif path.suffix == ".md" and "third_party" not in path.relative_to(SKILL).parts:
            yield from check_links(path, SKILL)
    index = (ROOT / "README.md").read_text(encoding="utf-8")
    listed = set(re.findall(r"rules/[A-Z-]+\.md", index))
    bundled = {f"rules/{path.name}" for path in (RESOURCES / "rules").glob("*.md")}
    language_list = (RESOURCES / "languages.md").read_text(encoding="utf-8")
    if not listed == bundled == set(re.findall(r"rules/[A-Z-]+\.md", language_list)):
        yield "README.md, languages.md and the rules folder list different editions"
    for path in (*ROOT.glob("*.md"), *ROOT.glob("course/*/*.md")):
        yield from check_links(path, ROOT)


if __name__ == "__main__":
    errors = list(check_skill())
    for error in errors:
        print(error)
    print(f"{len(errors)} path error(s)")
    raise SystemExit(int(bool(errors)))
