#!/usr/bin/env python3
"""Read-only static validator for the installable Agent Skill; standard library only.

Usage: python scripts/validate_skill.py .
This is packaging QA, NOT a runtime task solver, integration test, or product eval.
"""
from __future__ import annotations
import re
import sys
from pathlib import Path


def fail(message: str, errors: list[str]) -> None:
    errors.append(message)


def validate(root: Path) -> int:
    errors: list[str] = []
    root = root.resolve()
    skill = root / 'SKILL.md'
    if not skill.is_file():
        print('FAIL: SKILL.md missing'); return 1
    contents = skill.read_text(encoding='utf-8')
    front = re.match(r'\A---\n(.*?)\n---\n', contents, flags=re.S)
    if not front:
        fail('SKILL.md must have YAML frontmatter at the top',errors)
    else:
        meta = front.group(1)
        m = re.search(r'^name:\s*(\S+)\s*$', meta, flags=re.M)
        name = m.group(1) if m else None
        if not name or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name) or len(name)>64:
            fail('invalid name',errors)
        elif name != root.name:
            fail(f'frontmatter name {name!r} differs from directory {root.name!r}',errors)
        dm = re.search(r'^description:\s*(.*)', meta, flags=re.M)
        if not dm: fail('description missing',errors)
        else:
            descstart=dm.group(1).strip()
            if descstart in ('>','|-','|','>-'):
                lines = meta[dm.end():].splitlines()
                desc = ' '.join(line.strip() for line in lines if line.strip() and line[0].isspace())
            else: desc=descstart
            if not desc or len(desc)>1024: fail('description empty or exceeds 1024 chars',errors)
            if not any(t in desc.lower() for t in ('legacy', 'offline', 'manual')):
                fail('description must distinguish both evidence routes',errors)
    if len(contents.splitlines())>500:
        fail('SKILL.md exceeds 500 lines',errors)
    # Local Markdown links only; hyperlinks to external sources are intentionally not visited.
    missing = []
    for md in root.rglob('*.md'):
        text = md.read_text(encoding='utf-8')
        for match in re.finditer(r'(?<!!)\[[^\]]+\]\(([^\)]+)\)', text):
            href=match.group(1).strip().split('#',1)[0].split(' ',1)[0]
            if not href or href.startswith(('https:','http:','mailto:','data:')):
                continue
            dest = (md.parent / href).resolve()
            if not dest.is_relative_to(root) or not dest.exists():
                missing.append(f'{md.relative_to(root)} -> {href}')
    if missing:
        for line in missing:fail('broken relative link: '+line,errors)
    # Validate all explicitly referenced skill assets, including code-formatted templates.
    for md in (root/'references').glob('*.md'):
        for target in re.findall(r'`assets/templates/([A-Z0-9-]+\.md)`',md.read_text()):
            if not (root/'assets'/'templates'/target).exists():
                fail(f'{md.name} references missing template {target}',errors)
    expected = [
        'references/legacy-system.md', 'references/offline-business.md',
        'references/resume-handoff.md', 'references/reinvention.md',
        'references/goal-to-usable-product.md','references/autonomous-building.md',
        'references/agent-evals-and-experiments.md','references/real-user-outcome.md',
        'references/migration.md','references/operations-and-evolution.md',
        'references/specialist-engines.md','references/deep-behavior-investigation.md',
        'assets/templates/LEGACY-DOSSIER.md','assets/templates/OFFLINE-OPERATIONS-DOSSIER.md',
        'assets/templates/HANDOFF.md','README.md','evals/scenarios.md',
    ]
    for path in expected:
        if not (root/path).is_file():fail(f'missing first-class deliverable: {path}',errors)
    for path in root.rglob('*'):
        if path.is_symlink(): fail('symlink forbidden for portable release: '+str(path),errors)
        if '__pycache__' in path.parts or path.suffix=='.pyc': fail('generated Python bytecode in release',errors)
    if errors:
        print(f'FAIL ({len(errors)} issue(s)):')
        for e in errors:print(' -',e)
        return 1
    print(f'PASS: metadata, {len(list(root.rglob("*.md")))} Markdown files, local links, expected routes and assets')
    return 0

if __name__ == '__main__':
    p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
    sys.exit(validate(p))
