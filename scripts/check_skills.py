#!/usr/bin/env python3
"""Check every skill's SKILL.md frontmatter and the Claude Code marketplace file."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    if not match:
        raise ValueError("missing YAML frontmatter")
    data = yaml.safe_load(match.group(1))
    if not isinstance(data, dict):
        raise ValueError("frontmatter is not a mapping")
    return data


def main() -> int:
    errors: list[str] = []
    skills = sorted(p.parent for p in (ROOT / "skills").glob("*/SKILL.md"))
    for skill in skills:
        try:
            meta = frontmatter(skill / "SKILL.md")
        except (ValueError, yaml.YAMLError) as exc:
            errors.append(f"{skill.name}: {exc}")
            continue
        name, description = meta.get("name"), meta.get("description")
        if name != skill.name or not NAME_RE.fullmatch(str(name)) or len(str(name)) > 64:
            errors.append(f"{skill.name}: name {name!r} must match the directory and use lowercase-hyphen form")
        if not isinstance(description, str) or not description.strip() or len(description) > 1024:
            errors.append(f"{skill.name}: description must be 1-1024 characters")
        if len((skill / "SKILL.md").read_text(encoding="utf-8").splitlines()) > 500:
            errors.append(f"{skill.name}: SKILL.md exceeds 500 lines")
        for md in skill.rglob("*.md"):
            for href in re.findall(r"(?<!!)\[[^\]]+\]\(([^)\s]+)\)", md.read_text(encoding="utf-8")):
                if href.startswith(("http:", "https:", "mailto:", "#")):
                    continue
                if not (md.parent / href.split("#")[0]).exists():
                    errors.append(f"{md.relative_to(ROOT)}: broken link {href}")
    market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    listed = set()
    for plugin in market.get("plugins", []):
        for entry in plugin.get("skills", []):
            path = (ROOT / entry).resolve()
            listed.add(path)
            if not (path / "SKILL.md").is_file():
                errors.append(f"marketplace: {plugin.get('name')} lists missing skill {entry}")
    for skill in skills:
        if skill.resolve() not in listed:
            errors.append(f"marketplace: {skill.name} is not listed")
    if errors:
        print("FAIL")
        for error in errors:
            print(" -", error)
        return 1
    print(f"PASS: {len(skills)} skills, marketplace entries resolve")
    return 0


if __name__ == "__main__":
    sys.exit(main())
