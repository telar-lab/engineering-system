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


def duplicate_level_two_headings(body: str) -> list[str]:
    """Return normalized duplicate H2 headings, preserving one report per duplicate."""
    headings = re.findall(r"^##\s+(.+?)\s*#*\s*$", body, re.MULTILINE)
    normalized = [re.sub(r"\s+", " ", heading.strip()).casefold() for heading in headings]
    return sorted({heading for heading in normalized if normalized.count(heading) > 1})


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

        metadata_keys = re.findall(r"^([A-Za-z0-9_-]+):", frontmatter, re.MULTILINE)
        duplicate_metadata_keys = sorted({key for key in metadata_keys if metadata_keys.count(key) > 1})
        for key in duplicate_metadata_keys:
            fail(path, f"duplicate YAML frontmatter key: {key}")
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

        for heading in duplicate_level_two_headings(body):
            fail(path, f"duplicate level-two section heading: {heading}")
        if not re.search(r"^##\s+(Required inputs|Inputs|Entry conditions)\b", body, re.MULTILINE):
            fail(path, "required inputs or entry conditions are missing")
        if not re.search(r"^##\s+(Workflow|Required sequence|Orientation and source-of-truth sequence)\b", body, re.MULTILINE):
            fail(path, "clearly labelled workflow or sequence section is missing")
        if not re.search(r"^##\s+.*Guardrails\b", body, re.MULTILINE | re.IGNORECASE):
            fail(path, "clearly labelled guardrails section is missing")
        if len(re.findall(r"^\s*\d+\.\s+\S", body, re.MULTILINE)) < 3:
            fail(path, "workflow must contain at least three actionable numbered steps")
        if not re.search(r"guardrails?", body, re.IGNORECASE):
            fail(path, "explicit guardrails section/content is missing")
        if not re.search(r"(required outputs|completion criteria|definition of .*completion|acceptance|\*\*outputs\*\*)", body, re.IGNORECASE):
            fail(path, "outputs or completion/acceptance criteria are missing")

        # Expert-depth contract: structural presence is still not specialist approval,
        # but every Skill must expose the core operational decision and evidence layers.
        depth_checks = (
            ("decision framework/method", r"^## .*?(framework|method|strategy|protocol|governance|decision|design|architecture|control|lifecycle|pipeline|evidence|analysis|diagnosis|quality|risk|retrieval|comparison|research|verification)", re.IGNORECASE | re.MULTILINE),
            ("quality gates", r"^## .*?(quality gates|stage gates|quality model)", re.IGNORECASE | re.MULTILINE),
            ("failure modes", r"^## .*?failure modes", re.IGNORECASE | re.MULTILINE),
            ("tooling guidance", r"^## .*?(tooling|tools|api, token and resource discipline)", re.IGNORECASE | re.MULTILINE),
            ("metrics", r"^## .*?(metrics|tooling and metrics)", re.IGNORECASE | re.MULTILINE),
            ("references and maintenance", r"^## .*?references", re.IGNORECASE | re.MULTILINE),
        )
        for label, pattern, flags in depth_checks:
            if not re.search(pattern, body, flags):
                fail(path, f"expert-depth section is missing: {label}")

        for target in LINK_RE.findall(body):
            target = target.strip().split("#", 1)[0]
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                fail(path, f"broken local Markdown link: {target}")

    if len(files) != len(seen_names):
        fail(SKILLS_DIR, "one or more Skill files have invalid or duplicate names")

    # Keep the canonical catalogue, architecture, routing and test matrix in sync.
    expected_names = set(seen_names)
    governance_path = ROOT / "docs/17-skills-governance.md"
    index_path = SKILLS_DIR / "README.md"
    architecture_path = ROOT / "docs/32-company-skills-architecture.md"
    routing_path = ROOT / "docs/33-skills-lifecycle-and-routing.md"
    validation_path = ROOT / "docs/29-skills-validation-and-distribution.md"

    def read_catalogue_doc(path: Path) -> str:
        if not path.is_file():
            fail(path, "required company Skills catalogue document is missing")
            return ""
        return path.read_text(encoding="utf-8")

    governance = read_catalogue_doc(governance_path)
    index = read_catalogue_doc(index_path)
    architecture = read_catalogue_doc(architecture_path)
    routing = read_catalogue_doc(routing_path)
    validation = read_catalogue_doc(validation_path)

    governance_links = []
    for part in governance.split("../skills/")[1:]:
        target = part.split(")", 1)[0].split("|", 1)[0].strip()
        if target.endswith("/SKILL.md"):
            governance_links.append(target.split("/", 1)[0])
    index_links = [
        part.split("/SKILL.md)", 1)[0]
        for part in index.split("](")[1:]
        if "/SKILL.md)" in part and "/" not in part.split("/SKILL.md)", 1)[0]
    ]
    matrix_section = validation.split("## 3. Catalogue behavioral test matrix", 1)
    matrix_body = matrix_section[1].split("## 4.", 1)[0] if len(matrix_section) == 2 else ""
    matrix_names = []
    for line in matrix_body.splitlines():
        if not line.startswith("|"):
            continue
        cells = line.strip().strip("|").split("|")
        if len(cells) != 4:
            fail(validation_path, f"behavioral test matrix row must have four columns: {line[:120]}")
            continue
        candidate = cells[0].strip()
        if candidate and candidate != "Skill" and candidate.strip("-"):
            matrix_names.append(candidate)

    for label, path, linked_names in (
        ("Governance", governance_path, governance_links),
        ("catalogue index", index_path, index_links),
        ("behavioral test matrix", validation_path, matrix_names),
    ):
        linked_set = set(linked_names)
        for missing in sorted(expected_names - linked_set):
            fail(path, f"Skill is missing from {label}: {missing}")
        for stale in sorted(linked_set - expected_names):
            fail(path, f"stale Skill reference in {label}: {stale}")
        if len(linked_names) != len(linked_set):
            fail(path, f"duplicate Skill references in {label}")

    for name in sorted(expected_names):
        if name not in architecture:
            fail(architecture_path, f"Skill is missing from company architecture: {name}")
        if name not in routing:
            fail(routing_path, f"Skill is missing from lifecycle routing: {name}")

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
