#!/usr/bin/env python3
"""Refresh or verify the files shipped with the standalone Teknika skill."""

import argparse
import re
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "skills/teknika/resources"
ADDON = ROOT / "skills/teknika-addon/SKILL.md"


def resources():
    # Keep the layout used by lessons, language modules and third-party tools.
    for pattern in (
        "LICENSE", "README*.md", "SOURCES.md", "THIRD-PARTY.md",
        "course/*/*.md", "rules/*.md", "tools/facts.py", "tools/teklingo_lint.py",
        "tools/teklingo_langs/*.py", "third_party/*/LICENSE", "third_party/*/*.md",
        "third_party/*/references/*.md", "third_party/*/tools/*.py",
        "third_party/*/tools/*.tsv", "third_party/legal-sources/*.txt",
        "third_party/legal-sources/*.pdf",
    ):
        for path in sorted(ROOT.glob(pattern)):
            name = path.relative_to(ROOT)
            if path.suffix == ".pdf":
                yield name, path.read_bytes()
                continue
            text = path.read_text(encoding="utf-8")
            if name.parts[0] == "third_party":
                if path.suffix == ".md":
                    text = text.rstrip("\n") + "\n"
                if path.parent.name == "references":
                    text = text.replace("SKILL.md", "../guide.md")
                # Keep upstream documents out of agent skill discovery.
                if path.name == "SKILL.md":
                    name = name.with_name("guide.md")
            elif path.suffix == ".md":
                if name == Path("README.md"):
                    text = "## Languages" + text.split("## Languages", 1)[1]
                text = text.replace("](/README.", "](README.")
                text = text.replace("](skills/teknika-addon/SKILL.md", "](skills/legal.md")
                text = text.replace("[skills/teknika/SKILL.md]", "[SKILL.md]")
                text = text.replace("[skills/teknika/]", "[SKILL.md]")
                text = text.replace("](skills/teknika/SKILL.md", "](../SKILL.md")
                text = text.replace("](../../skills/teknika/SKILL.md", "](../../../SKILL.md")
                text = text.replace("](skills/teknika/)", "](../)")
                text = text.replace("](../../skills/teknika/)", "](../../../SKILL.md)")
                text = text.replace("[skills/](skills/)", "[teknika/](../)")
            yield name, text.encode()

    legal = ADDON.read_text(encoding="utf-8")
    legal = legal.split("\n---\n", 1)[1].lstrip()
    legal = legal.replace("../teknika/resources/", "../")
    legal = legal.replace("../teknika/SKILL.md", "../../SKILL.md")
    yield Path("skills/legal.md"), legal.encode()


def broken_links(files):
    """Check local Markdown paths, including the entry point, inside the skill."""
    for path in files:
        # The optional add-on can refer to its sibling. Teknika must work alone.
        skill = ROOT / "skills" if path == ADDON else BUNDLE.parent
        # Upstream guides also link to material outside their distributions.
        if path.suffix != ".md" or "third_party" in path.relative_to(skill).parts:
            continue
        if not path.is_file():
            yield f"Missing document: {path.relative_to(skill)}"
            continue
        for link in re.findall(r"\]\(([^ )#\n]+)", path.read_text(encoding="utf-8")):
            if ":" in link:
                continue
            target = (path.parent / unquote(link)).resolve()
            if not target.exists() or skill not in (target, *target.parents):
                yield f"{path.relative_to(skill)}: broken or external path {link}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report differences without writing")
    args = parser.parse_args()
    expected = set()
    errors = 0
    for name, data in resources():
        target = BUNDLE / name
        expected.add(target)
        if target.is_file() and target.read_bytes() == data:
            continue
        if args.check:
            print(f"Missing or outdated: {name}")
            errors += 1
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)

    for path in BUNDLE.rglob("*"):
        if path.is_file() and path not in expected and "__pycache__" not in path.parts:
            print(f"Unexpected file: {path.relative_to(BUNDLE)}")
            errors += 1
    if args.check:
        documents = [ADDON, BUNDLE.parent / "SKILL.md", *sorted(BUNDLE.rglob("*.md"))]
        for message in broken_links(documents):
            print(message)
            errors += 1
    print(f"{len(expected)} resources, {errors} differences")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
