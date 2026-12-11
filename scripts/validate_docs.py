#!/usr/bin/env python3
"""Validate required governance documents and local Markdown links."""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "README.md",
    "AGENTS.md",
    "docs/00-governance/BRANCH_PROTECTION_AND_MERGE_POLICY.md",
    "docs/00-governance/CHANGE_AND_EVIDENCE_POLICY.md",
    "docs/00-governance/REPOSITORY_REGISTER.md",
    "docs/00-governance/EVENT_LOG.md",
    ".github/PULL_REQUEST_TEMPLATE.md",
)
LINK_RE = re.compile(r"!??\[[^\]]*\]\((?:<([^>]+)>|([^\s)]+))(?:\s+[^)]*)?\)")
errors: list[str] = []

for relative in REQUIRED:
    path = ROOT / relative
    if not path.is_file():
        errors.append(f"Required document missing: {relative}")
    elif not path.read_text(encoding="utf-8").strip():
        errors.append(f"Required document is empty: {relative}")

for markdown in ROOT.rglob("*.md"):
    if any(part in {".git", ".venv", "node_modules"} for part in markdown.parts):
        continue
    text = markdown.read_text(encoding="utf-8")
    for match in LINK_RE.finditer(text):
        target = unquote(match.group(1) or match.group(2) or "").strip()
        if not target or target.startswith(("#", "http://", "https://", "mailto:", "tel:")):
            continue
        target = target.split("#", 1)[0].split("?", 1)[0]
        if not target:
            continue
        resolved = (markdown.parent / target).resolve()
        try:
            resolved.relative_to(ROOT)
        except ValueError:
            errors.append(f"{markdown.relative_to(ROOT)}: link escapes repository: {target}")
            continue
        if not resolved.exists():
            errors.append(f"{markdown.relative_to(ROOT)}: broken local link: {target}")

if errors:
    print("Documentation validation failed:")
    for error in errors:
        print(f" - {error}")
    sys.exit(1)

print(f"Documentation validation passed: {len(REQUIRED)} required files; local Markdown links resolved.")
