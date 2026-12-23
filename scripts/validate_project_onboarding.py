#!/usr/bin/env python3
"""Validate a project onboarding bundle for the Dual Workstation standard.

This is a structural compatibility validator. It does not prove that a runner
exists, that a workflow ran, or that a project is compliant. It checks that the
onboarding files exist, the capability manifest is valid, workflows use only
shared capability labels, and no legacy spelling or obvious secret is present.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import evaluate_runner_capabilities as erc  # noqa: E402

REQUIRED_FILES = (
    "README.md",
    "AGENTS.md",
    "docs/project-profile.md",
    "docs/engineering/capability-manifest.json",
    "docs/engineering/github-usage.md",
    "docs/handoff/current.md",
    ".github/pull_request_template.md",
)
WORKFLOW_DIR = ".github/workflows"
HOSTED_LABEL_RE = re.compile(r"\b(ubuntu-[\w.]+|windows-[\w.]+|macos-[\w.]+)\b", re.I)
LEGACY_NAME_RE = re.compile(r"\b[oO][tT][aA][gG][hH]\b")
SECRET_PATTERNS = (
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
)
RUNS_ON_RE = re.compile(r"^(\s*)runs-on:\s*(.*)$")
USES_RE = re.compile(r"^\s*uses:\s*(\S+)")


def parse_runs_on_blocks(text: str) -> list[tuple[int, list[str]]]:
    lines = text.splitlines()
    found: list[tuple[int, list[str]]] = []
    index = 0
    while index < len(lines):
        match = RUNS_ON_RE.match(lines[index])
        if not match:
            index += 1
            continue
        line_number = index + 1
        indent = len(match.group(1))
        raw = match.group(2).strip()
        labels: list[str] = []
        if raw:
            if raw.startswith("[") and raw.endswith("]"):
                labels = [item.strip().strip("'\"") for item in raw[1:-1].split(",")]
            else:
                labels = [raw.strip("'\"")]
        else:
            cursor = index + 1
            while cursor < len(lines):
                candidate = lines[cursor]
                if not candidate.strip():
                    cursor += 1
                    continue
                item = re.match(r"^(\s*)-\s+(\S+)\s*$", candidate)
                if not item or len(item.group(1)) <= indent:
                    break
                labels.append(item.group(2).strip("'\""))
                cursor += 1
            index = cursor - 1
        found.append((line_number, labels))
        index += 1
    return found


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    for relative in REQUIRED_FILES:
        if not (root / relative).is_file():
            errors.append(f"missing required onboarding file: {relative}")

    manifest_path = root / "docs/engineering/capability-manifest.json"
    manifest = None
    if manifest_path.is_file():
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"capability manifest is not valid JSON: {exc}")
    if manifest is not None:
        try:
            erc.validate_manifest(manifest)
        except erc.ValidationError as exc:
            errors.append(f"capability manifest invalid: {exc}")

    workflow_dir = root / WORKFLOW_DIR
    workflows = []
    if workflow_dir.is_dir():
        workflows = sorted(
            list(workflow_dir.glob("*.yml")) + list(workflow_dir.glob("*.yaml"))
        )
    if not workflows:
        errors.append(f"no workflow files found under {WORKFLOW_DIR}")

    repository_label = ""
    if manifest and isinstance(manifest.get("repository"), str) and "/" in manifest["repository"]:
        repository_label = manifest["repository"].split("/", 1)[1]

    for workflow in workflows:
        text = workflow.read_text(encoding="utf-8")
        rel = workflow.relative_to(root).as_posix()
        if "pull_request_target" in text:
            errors.append(f"{rel}: pull_request_target is forbidden for shared self-hosted workflows")
        blocks = parse_runs_on_blocks(text)
        if not blocks:
            errors.append(f"{rel}: no runs-on labels found")
        for line_number, labels in blocks:
            if not labels:
                errors.append(f"{rel}:{line_number}: empty runs-on")
                continue
            try:
                erc.validate_labels(
                    {"name": f"{rel}:{line_number}", "runs_on_labels": labels},
                    repository_label or "repository-name",
                )
            except erc.ValidationError as exc:
                errors.append(f"{rel}:{line_number}: {exc}")
        if HOSTED_LABEL_RE.search(text):
            # Any hosted marker anywhere is suspicious in a self-hosted standard template.
            errors.append(f"{rel}: hosted runner label text found; use self-hosted capability labels")
        for number, line in enumerate(text.splitlines(), start=1):
            uses = USES_RE.match(line)
            if not uses:
                continue
            reference = uses.group(1).strip("'\"")
            if reference.startswith("./") or reference.startswith("docker://"):
                continue
            if not re.search(r"@[0-9a-f]{40}$", reference):
                errors.append(f"{rel}:{number}: action is not pinned to a full commit SHA: {reference}")

    # Scan text files for legacy spelling and obvious credential material.
    allowed_suffixes = {".md", ".yml", ".yaml", ".json", ".txt"}
    for path in sorted(root.rglob("*")):
        if ".git" in path.parts or not path.is_file() or path.suffix.lower() not in allowed_suffixes:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        rel = path.relative_to(root).as_posix()
        for number, line in enumerate(text.splitlines(), start=1):
            if LEGACY_NAME_RE.search(line):
                errors.append(f"{rel}:{number}: legacy company/product spelling found")
            for pattern in SECRET_PATTERNS:
                if pattern.search(line):
                    errors.append(f"{rel}:{number}: credential-shaped material found")
    return errors


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    if not root.is_dir():
        payload = {"ok": False, "error": f"not a directory: {root}"}
        print(json.dumps(payload, ensure_ascii=False))
        return 2
    errors = validate(root)
    payload = {"ok": not errors, "root": str(root), "errors": errors}
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        if errors:
            print("Project onboarding validation FAILED:")
            for error in errors:
                print(f"- {error}")
        else:
            print("Project onboarding validation PASSED (structural compatibility only).")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
