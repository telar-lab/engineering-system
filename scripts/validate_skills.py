#!/usr/bin/env python3
"""Dependency-free structural validation for the central company Skills catalogue.

This checks repository structure and metadata, not host activation or behavioral quality.
Run from the repository root: python3 scripts/validate_skills.py
"""
from __future__ import annotations

import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
SEMVER = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
errors: list[str] = []


def fail(path: Path, message: str) -> None:
    errors.append(f"{path.relative_to(ROOT)}: {message}")


def metadata_value(frontmatter: str, key: str) -> str | None:
    match = re.search(rf"^{re.escape(key)}:\s*(.*?)\s*$", frontmatter, re.MULTILINE)
    if not match:
        return None
    value = match.group(1).strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        value = value[1:-1]
    return value


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print("ERROR: skills/ directory is missing")
        return 1

    files = sorted(SKILLS_DIR.glob("*/SKILL.md"))
    if not files:
        print("ERROR: no skills/*/SKILL.md files found")
        return 1

    seen_names: dict[str, Path] = {}
    for path in files:
        content = path.read_text(encoding="utf-8")
        if not content.startswith("---\n"):
            fail(path, "missing YAML frontmatter opening delimiter")
            continue
        parts = content.split("---", 2)
        if len(parts) < 3 or parts[0].strip():
            fail(path, "malformed YAML frontmatter delimiters")
            continue
        frontmatter, body = parts[1], parts[2]
        name = metadata_value(frontmatter, "name")
        description = metadata_value(frontmatter, "description")
        version = metadata_value(frontmatter, "version")
        owner = metadata_value(frontmatter, "owner")
        reviewed = metadata_value(frontmatter, "reviewed")

        if not name:
            fail(path, "required metadata 'name' is missing")
        elif name != path.parent.name:
            fail(path, f"name '{name}' does not match directory '{path.parent.name}'")
        if name:
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
                fail(path, f"Skill name '{name}' must use lowercase kebab-case")
            if name in seen_names:
                fail(path, f"duplicate Skill name also used by {seen_names[name].relative_to(ROOT)}")
            seen_names[name] = path

        if not description or len(description) < 35:
            fail(path, "description must be non-empty and trigger-oriented (at least 35 characters)")
        if not version or not SEMVER.fullmatch(version):
            fail(path, "version must use SemVer")
        if not owner:
            fail(path, "accountable owner role is missing")
        if not metadata_value(frontmatter, "standards"):
            fail(path, "relevant company standards/policies metadata is missing")
        if not reviewed:
            fail(path, "reviewed date is missing")
        else:
            try:
                date.fromisoformat(reviewed)
            except ValueError:
                fail(path, f"reviewed date '{reviewed}' must be YYYY-MM-DD")

        if not re.search(r"^#\s+.+", body, re.MULTILINE):
            fail(path, "main heading is missing")
        if not re.search(r"^##\s+(Required inputs|Inputs|Entry conditions)\b", body, re.MULTILINE):
            fail(path, "required inputs or entry conditions are missing")
        if len(re.findall(r"^\s*\d+\.\s+\S", body, re.MULTILINE)) < 3:
            fail(path, "workflow must contain at least three actionable numbered steps")
        if not re.search(r"guardrails?", body, re.IGNORECASE):
            fail(path, "explicit guardrails section/content is missing")
        if not re.search(r"(required outputs|completion criteria|definition of .*completion|acceptance|\*\*outputs\*\*)", body, re.IGNORECASE):
            fail(path, "outputs or completion/acceptance criteria are missing")

        for target in LINK_RE.findall(body):
            target = target.strip().split("#", 1)[0]
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                fail(path, f"broken local Markdown link: {target}")

    if len(files) != len(seen_names):
        fail(SKILLS_DIR, "one or more Skill files have invalid or duplicate names")

    print(f"Skills discovered: {len(files)}")
    print(f"Unique Skill names: {len(seen_names)}")
    print(f"Structural errors: {len(errors)}")
    for item in errors:
        print(f"ERROR: {item}")
    if errors:
        print("RESULT: FAIL")
        return 1
    print("RESULT: PASS (structural checks only; behavioral activation is not covered)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
