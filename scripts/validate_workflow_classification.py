#!/usr/bin/env python3
"""Validate the dated workflow classification fixture.

Checks that every default-branch workflow of the four current repositories is
classified with at least one approved category, that routing metadata is
well-formed, that secret/release workflows always require human approval, and
that a self-hosted routing claim never contains a GitHub-hosted label.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REQUIRED_CATEGORIES = [
    "Documentation",
    "Frontend Quality",
    "Backend Quality",
    "Database/Integration",
    "E2E/Browser",
    "Security/Dependency Audit",
    "Build/Artifact",
    "Staging/Release/Production",
]
EXTRA_CATEGORIES = ["Runner Infrastructure"]
ALLOWED_CATEGORIES = set(REQUIRED_CATEGORIES + EXTRA_CATEGORIES)
ALLOWED_ROUTES = {
    "Both (shared labels)",
    "MSI",
    "Mac",
    "Special capability",
    "Human approval",
    "None",
}
ALLOWED_ROUTING_STATUS = {
    "Self-hosted capability labels",
    "Hosted (policy violation)",
    "Mixed",
    "No workflow",
}
HOSTED_PATTERN = re.compile(r"^(ubuntu-|windows-|macos-|.*-latest$)", re.IGNORECASE)
ISO_UTC_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")


class ClassificationError(Exception):
    pass


def nonempty(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


def validate(data: dict) -> dict:
    if not isinstance(data, dict):
        raise ClassificationError("classification fixture must be a JSON object")
    if data.get("schema_version") != 1:
        raise ClassificationError("schema_version must be 1")
    if not nonempty(data.get("generated_at_utc")) or not ISO_UTC_RE.fullmatch(
        data["generated_at_utc"]
    ):
        raise ClassificationError("generated_at_utc must be YYYY-MM-DDTHH:MM:SSZ")
    if data.get("required_categories") != REQUIRED_CATEGORIES:
        raise ClassificationError(
            f"required_categories must be exactly {REQUIRED_CATEGORIES}"
        )
    if sorted(data.get("allowed_categories", [])) != sorted(ALLOWED_CATEGORIES):
        raise ClassificationError(
            f"allowed_categories must be exactly {sorted(ALLOWED_CATEGORIES)}"
        )

    inventory = data.get("default_branch_inventory")
    if not isinstance(inventory, dict) or not inventory:
        raise ClassificationError("default_branch_inventory must be a non-empty object")
    workflows = data.get("workflows")
    if not isinstance(workflows, list) or not workflows:
        raise ClassificationError("workflows must be a non-empty list")

    indexed = {}
    for index, entry in enumerate(workflows):
        context = f"workflow entry #{index + 1}"
        if not isinstance(entry, dict):
            raise ClassificationError(f"{context}: must be an object")
        repository = entry.get("repository")
        if repository not in inventory:
            raise ClassificationError(
                f"{context}: repository {repository!r} not in default_branch_inventory"
            )
        for field in ("ref", "workflow_file", "remote_state", "notes"):
            if not nonempty(entry.get(field)):
                raise ClassificationError(f"{context}: non-empty {field} required")
        context = f"{repository} {entry['ref']} {entry['workflow_file']}"
        categories = entry.get("categories")
        if (
            not isinstance(categories, list)
            or not categories
            or not all(isinstance(c, str) and c in ALLOWED_CATEGORIES for c in categories)
        ):
            raise ClassificationError(
                f"{context}: categories must be a non-empty subset of {sorted(ALLOWED_CATEGORIES)}"
            )
        if len(set(categories)) != len(categories):
            raise ClassificationError(f"{context}: duplicate categories")
        if entry.get("execution_route") not in ALLOWED_ROUTES:
            raise ClassificationError(
                f"{context}: execution_route must be one of {sorted(ALLOWED_ROUTES)}"
            )
        if entry.get("routing_status") not in ALLOWED_ROUTING_STATUS:
            raise ClassificationError(
                f"{context}: routing_status must be one of {sorted(ALLOWED_ROUTING_STATUS)}"
            )
        runs_on = entry.get("runs_on")
        if not isinstance(runs_on, list) or not runs_on or not all(
            nonempty(label) for label in runs_on
        ):
            raise ClassificationError(f"{context}: runs_on must be a non-empty string list")
        for field in ("owner_approval_required", "sensitive"):
            if not isinstance(entry.get(field), bool):
                raise ClassificationError(f"{context}: {field} must be boolean")
        if "Staging/Release/Production" in categories and not entry["owner_approval_required"]:
            raise ClassificationError(
                f"{context}: release/production workflows must set owner_approval_required=true"
            )
        if entry["routing_status"] == "Self-hosted capability labels":
            lowered = [label.lower() for label in runs_on]
            if "self-hosted" not in lowered:
                raise ClassificationError(
                    f"{context}: self-hosted routing must include the self-hosted label"
                )
            if any(HOSTED_PATTERN.match(label) for label in runs_on):
                raise ClassificationError(
                    f"{context}: self-hosted routing must not include hosted labels"
                )
        key = (repository, entry["ref"], entry["workflow_file"])
        if key in indexed:
            raise ClassificationError(f"duplicate workflow classification: {key}")
        indexed[key] = entry

    covered = 0
    for repository, info in inventory.items():
        if not isinstance(info, dict) or not nonempty(info.get("ref")):
            raise ClassificationError(f"inventory {repository}: ref is required")
        files = info.get("workflow_files")
        if not isinstance(files, list) or not all(nonempty(item) for item in files):
            raise ClassificationError(
                f"inventory {repository}: workflow_files must be a string list"
            )
        for workflow_file in files:
            key = (repository, info["ref"], workflow_file)
            if key not in indexed:
                raise ClassificationError(
                    f"default-branch workflow not classified: {repository} {info['ref']} {workflow_file}"
                )
            covered += 1

    return {
        "ok": True,
        "workflows": len(workflows),
        "default_branch_workflows_covered": covered,
        "repositories": sorted(inventory),
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--classification", required=True, type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        data = json.loads(args.classification.read_text(encoding="utf-8"))
        summary = validate(data)
    except (OSError, json.JSONDecodeError, ClassificationError) as exc:
        if args.json:
            print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False))
        else:
            print(f"Workflow classification validation FAILED: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    else:
        print(
            "Workflow classification validation PASSED: "
            f"{summary['workflows']} entries | default-branch workflows covered="
            f"{summary['default_branch_workflows_covered']} | repositories={len(summary['repositories'])}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
