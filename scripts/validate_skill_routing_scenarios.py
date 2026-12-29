#!/usr/bin/env python3
"""Validate the declarative cross-Skill routing scenario matrix.

This checks catalogue references and matrix consistency only. It does not
perform natural-language routing, host activation, permission checks or inference.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
MATRIX = ROOT / "docs/39-cross-skill-routing-scenario-matrix.md"
REQUIRED_CLASSES = {"single-domain", "multi-domain", "ambiguous", "boundary", "dependency"}
EMPTY = {"", "—", "-", "none", "n/a"}


def parse_skill_list(value: str) -> list[str]:
    value = value.strip()
    if value.casefold() in EMPTY:
        return []
    return [item.strip().strip("`") for item in value.split(",") if item.strip()]


def load_scenarios() -> tuple[list[dict[str, object]], list[str]]:
    errors: list[str] = []
    if not MATRIX.is_file():
        return [], [f"missing matrix: {MATRIX.relative_to(ROOT)}"]
    text = MATRIX.read_text(encoding="utf-8")
    section = text.split("## 3. Scenario matrix", 1)
    if len(section) != 2:
        return [], ["missing '## 3. Scenario matrix' section"]
    body = section[1].split("## 4.", 1)[0]
    rows: list[dict[str, object]] = []
    for line_no, line in enumerate(body.splitlines(), start=1):
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 7 or cells[0] == "ID" or all(set(c) <= {"-", ":"} for c in cells):
            continue
        if len(cells) != 7:
            errors.append(f"matrix line {line_no}: expected 7 columns, got {len(cells)}")
            continue
        scenario_id, kind, prompt, primary, supporting, excluded, guardrail = cells
        if not re.fullmatch(r"RTE-\d{3}", scenario_id):
            errors.append(f"matrix line {line_no}: invalid scenario ID {scenario_id!r}")
            continue
        rows.append({
            "id": scenario_id,
            "kind": kind,
            "prompt": prompt,
            "primary": parse_skill_list(primary),
            "supporting": parse_skill_list(supporting),
            "excluded": parse_skill_list(excluded),
            "guardrail": guardrail,
        })
    return rows, errors


def validate_scenarios() -> tuple[list[str], int, int]:
    errors: list[str] = []
    rows, parse_errors = load_scenarios()
    errors.extend(parse_errors)
    catalogue = {path.parent.name for path in SKILLS_DIR.glob("*/SKILL.md")}
    if "agent-operating-protocol" not in catalogue:
        errors.append("required global overlay Skill is missing: agent-operating-protocol")
    seen_ids: set[str] = set()
    seen_skills: set[str] = set()
    seen_classes: set[str] = set()

    for row in rows:
        scenario_id = str(row["id"])
        if scenario_id in seen_ids:
            errors.append(f"{scenario_id}: duplicate scenario ID")
        seen_ids.add(scenario_id)
        kind = str(row["kind"])
        seen_classes.add(kind)
        if not str(row["prompt"]).strip():
            errors.append(f"{scenario_id}: representative task is empty")
        primary = list(row["primary"])
        supporting = list(row["supporting"])
        excluded = list(row["excluded"])
        if len(primary) != 1:
            errors.append(f"{scenario_id}: exactly one primary Skill is required")
        if not str(row["guardrail"]).strip() or str(row["guardrail"]) in EMPTY:
            errors.append(f"{scenario_id}: authority/boundary assertion is required")
        if len(set(primary)) != len(primary):
            errors.append(f"{scenario_id}: duplicate primary Skill")
        if len(set(supporting)) != len(supporting):
            errors.append(f"{scenario_id}: duplicate supporting Skill")
        if len(set(excluded)) != len(excluded):
            errors.append(f"{scenario_id}: duplicate excluded Skill")
        if set(primary) & set(supporting):
            errors.append(f"{scenario_id}: primary and supporting routes overlap")
        if (set(primary) | set(supporting)) & set(excluded):
            errors.append(f"{scenario_id}: selected and excluded routes overlap")
        for skill in primary + supporting + excluded:
            seen_skills.add(skill)
            if skill not in catalogue:
                errors.append(f"{scenario_id}: unknown Skill ID {skill!r}")

    if "agent-operating-protocol" not in MATRIX.read_text(encoding="utf-8"):
        errors.append("matrix must document the global agent-operating-protocol overlay")
    elif "agent-operating-protocol" in catalogue:
        seen_skills.add("agent-operating-protocol")
    if len(rows) < 20:
        errors.append(f"scenario coverage too small: {len(rows)} (minimum 20)")
    missing_classes = REQUIRED_CLASSES - seen_classes
    if missing_classes:
        errors.append("missing scenario classes: " + ", ".join(sorted(missing_classes)))
    return errors, len(rows), len(seen_skills)


def main() -> int:
    errors, scenario_count, skill_count = validate_scenarios()
    if errors:
        print("Cross-Skill routing scenario validation: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print(
        "Cross-Skill routing scenario validation: PASS "
        f"({scenario_count} scenarios; {skill_count} unique Skills referenced; "
        "5 scenario classes)."
    )
    print("Scope: deterministic matrix consistency only; no routing inference or host behavior tested.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
