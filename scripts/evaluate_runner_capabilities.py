#!/usr/bin/env python3
"""Validate a project capability manifest and evaluate eligible runners.

This is a routing simulation/validation tool for the Dual Workstation Engineering
Standard. It never contacts GitHub and never changes labels. It validates that
shared jobs use capability-based labels (no device names, no hosted labels), then
selects online repository-scoped runners whose labels and declared capabilities
satisfy every job. If no eligible runner exists for a job, the process exits 1.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HOSTED_MARKERS = ("ubuntu-", "windows-", "macos-")
DEVICE_ONLY_LABELS = {"msi", "mac", "tellar-msi", "telar-msi", "mac-utm", "macos"}
ARCH_LABELS = {"x64", "arm64", "amd64", "aarch64"}
REQUIRED_JOB_FIELDS = {
    "name",
    "quality_gate",
    "runs_on_labels",
    "capabilities",
    "heavy",
    "secrets",
}


class ValidationError(Exception):
    pass


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValidationError(f"cannot read JSON {path}: {exc}") from exc


def validate_labels(job: dict, repository_label: str) -> None:
    labels = job.get("runs_on_labels")
    if not isinstance(labels, list) or not labels or not all(isinstance(x, str) for x in labels):
        raise ValidationError(f"job {job.get('name')}: runs_on_labels must be a non-empty string list")
    lowered = [label.lower() for label in labels]
    if len(set(lowered)) != len(lowered):
        raise ValidationError(f"job {job.get('name')}: duplicate labels in runs_on_labels")
    for label in lowered:
        if label in DEVICE_ONLY_LABELS:
            raise ValidationError(
                f"job {job.get('name')}: device label '{label}' is forbidden for shared jobs"
            )
        if label.endswith("-latest") or any(label.startswith(marker) for marker in HOSTED_MARKERS):
            raise ValidationError(
                f"job {job.get('name')}: hosted label '{label}' is forbidden; CI must be self-hosted"
            )
    for required in ("self-hosted", "linux-ci", repository_label.lower()):
        if required not in lowered:
            raise ValidationError(
                f"job {job.get('name')}: runs_on_labels must include '{required}'"
            )


def validate_manifest(manifest: dict) -> None:
    if manifest.get("schema_version") != 1:
        raise ValidationError("capability manifest schema_version must be 1")
    for field in ("project_id", "repository", "default_branch", "requirements", "jobs"):
        if field not in manifest or manifest[field] in (None, "", []):
            raise ValidationError(f"capability manifest missing required field: {field}")
    repository = manifest["repository"]
    if not isinstance(repository, str) or "/" not in repository:
        raise ValidationError("repository must be owner/name")
    repository_label = repository.split("/", 1)[1]
    requirements = manifest["requirements"]
    if not isinstance(requirements, dict):
        raise ValidationError("requirements must be an object")
    for field in ("os", "cpu_min", "memory_mb_min", "storage_gb_min", "docker", "network"):
        if field not in requirements:
            raise ValidationError(f"requirements missing required field: {field}")
    if "linux" not in [str(x).lower() for x in requirements.get("os", [])]:
        raise ValidationError("requirements.os must include linux for private Linux runners")
    if "docker" in requirements and not isinstance(requirements["docker"], bool):
        raise ValidationError("requirements.docker must be boolean")
    jobs = manifest["jobs"]
    if not isinstance(jobs, list) or not jobs:
        raise ValidationError("jobs must be a non-empty list")
    if requirements.get("docker") and not any(
        isinstance(job, dict) and "docker" in job.get("capabilities", []) for job in jobs
    ):
        raise ValidationError(
            "requirements.docker is true but no job declares the 'docker' capability"
        )
    names = set()
    for job in jobs:
        if not isinstance(job, dict):
            raise ValidationError("each job must be an object")
        missing = REQUIRED_JOB_FIELDS - set(job)
        if missing:
            raise ValidationError(f"job missing fields: {sorted(missing)}")
        name = job["name"]
        if not isinstance(name, str) or not name or name in names:
            raise ValidationError(f"job name invalid or duplicated: {name}")
        names.add(name)
        validate_labels(job, repository_label)
        if not isinstance(job["capabilities"], list):
            raise ValidationError(f"job {name}: capabilities must be a list")
        if not isinstance(job["heavy"], bool):
            raise ValidationError(f"job {name}: heavy must be boolean")
        secrets_list = job["secrets"]
        if not isinstance(secrets_list, list) or not all(isinstance(x, str) for x in secrets_list):
            raise ValidationError(f"job {name}: secrets must be a string list")
        if secrets_list:
            if job.get("trusted_ref_only") is not True:
                raise ValidationError(
                    f"job {name}: secret-bearing jobs must declare trusted_ref_only: true"
                )
            if job.get("pull_request_enabled") is not False:
                raise ValidationError(
                    f"job {name}: secret-bearing jobs must set pull_request_enabled: false"
                )


def evaluate(manifest: dict, inventory: dict) -> dict:
    validate_manifest(manifest)
    repository = manifest["repository"]
    requirements = manifest["requirements"]
    runners = inventory.get("runners")
    if not isinstance(runners, list):
        raise ValidationError("runner inventory must contain a runners list")

    results = []
    for job in manifest["jobs"]:
        required_labels = {label.lower() for label in job["runs_on_labels"]}
        required_caps = set(job["capabilities"])
        eligible = []
        for runner in runners:
            if runner.get("status") != "online":
                continue
            repositories = runner.get("repositories", [])
            if repository not in repositories:
                continue
            labels = {str(label).lower() for label in runner.get("labels", [])}
            if not required_labels.issubset(labels):
                continue
            if any("latest" in label or label.startswith(HOSTED_MARKERS) for label in labels):
                continue
            caps = {str(cap) for cap in runner.get("capabilities", [])}
            if not required_caps.issubset(caps):
                continue
            # Enforce declared resource minimums from capability tokens when present.
            required_mem = int(requirements.get("memory_mb_min", 0))
            runner_caps = runner.get("resources", {})
            if int(runner_caps.get("memory_mb", required_mem)) < required_mem:
                continue
            required_cpu = int(requirements.get("cpu_min", 0))
            if int(runner_caps.get("cpu", required_cpu)) < required_cpu:
                continue
            required_storage = int(requirements.get("storage_gb_min", 0))
            if int(runner_caps.get("storage_gb", required_storage)) < required_storage:
                continue
            eligible.append(runner.get("name") or runner.get("id") or "unnamed")
        results.append(
            {
                "name": job["name"],
                "runs_on_labels": job["runs_on_labels"],
                "capabilities": job["capabilities"],
                "heavy": job["heavy"],
                "eligible_runners": sorted(eligible),
                "eligible_count": len(eligible),
            }
        )
    ok = all(item["eligible_count"] > 0 for item in results)
    return {
        "ok": ok,
        "project_id": manifest["project_id"],
        "repository": repository,
        "jobs": results,
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--runners", required=True, type=Path)
    parser.add_argument("--json", action="store_true", help="Compatibility flag; output is JSON")
    args = parser.parse_args(argv)
    try:
        manifest = load_json(args.manifest)
        inventory = load_json(args.runners)
        result = evaluate(manifest, inventory)
    except ValidationError as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False))
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
