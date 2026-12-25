#!/usr/bin/env python3
"""Validate a project capability manifest and evaluate eligible runners.

This is a routing simulation/validation tool for the Dual Workstation Engineering
Standard. It never contacts GitHub and never changes labels. It validates that
shared jobs use capability-based labels (no device names, no hosted labels), then
selects online repository-scoped runners whose labels, verified capabilities and
real capability evidence satisfy every job. If no eligible runner exists for a
job, the process exits 1.

Evidence rules (amended 2026-12-25):
- Hosted labels, pull_request_target and device labels (msi, telar-msi, mac,
  mac-utm, ...) are forbidden in shared ``runs_on_labels``.
- ``linux-ci`` plus ``self-hosted`` plus the repository name is the canonical
  shared route. A deliberate architecture route (``Linux`` + ``X64``/``ARM64``)
  is accepted only with non-empty ``architecture_evidence`` on the job and on
  the matching runner inventory entry.
- Expensive or security-sensitive capabilities must have a non-empty
  ``capability_evidence[token]`` entry on the runner. A token without evidence
  does not satisfy the job and is reported in ``evidence_gaps``.
- A job requiring generic ``docker`` may run on a runner that verified either
  rootful ``docker`` or ``docker-rootless``; both need their own evidence.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HOSTED_MARKERS = ("ubuntu-", "windows-", "macos-")
DEVICE_ONLY_LABELS = {
    "msi",
    "mac",
    "telar-msi",
    "tellar-msi",
    "mac-utm",
    "macos",
    "wsl",
    "wsl2",
}
ARCH_LABELS = {"x64", "arm64", "amd64", "aarch64"}
ARCH_ALIASES = {"x64", "amd64"}
# These capabilities are expensive or security-sensitive to claim. A runner
# inventory must point to an actual runner-identity test before the evaluator
# will trust the capability token for routing.
EVIDENCE_REQUIRED_CAPABILITIES = {
    "docker",
    "docker-rootful",
    "docker-rootless",
    "mysql",
    "playwright-browsers",
    "php",
    "composer",
    "node",
    "npm",
    "staging-release-authorized",
}
# Generic capability -> concrete runner capability alternatives. A requirement
# for "docker" is satisfied by a runner that verified rootful Docker ("docker")
# or rootless Docker ("docker-rootless"); evidence is checked for the concrete
# token that matched. Prefer explicit "docker-rootful" when a job truly needs
# rootful privileges (the evaluator does not perform that substitution).
CAPABILITY_ALTERNATIVES = {
    "docker": ("docker", "docker-rootful", "docker-rootless"),
}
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


def _nonempty_string(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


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
    if "self-hosted" not in lowered:
        raise ValidationError(f"job {job.get('name')}: runs_on_labels must include 'self-hosted'")
    if repository_label.lower() not in lowered:
        raise ValidationError(
            f"job {job.get('name')}: runs_on_labels must include '{repository_label.lower()}'"
        )
    arch_labels = sorted(set(lowered) & ARCH_LABELS)
    architecture_evidence = job.get("architecture_evidence")
    if arch_labels:
        if not _nonempty_string(architecture_evidence):
            raise ValidationError(
                f"job {job.get('name')}: architecture labels {arch_labels} require "
                "non-empty architecture_evidence from real host/runner verification"
            )
        if "linux" not in lowered:
            raise ValidationError(
                f"job {job.get('name')}: architecture labels require the 'linux' platform label"
            )
    if "linux-ci" not in lowered:
        # A verified Linux + architecture route is allowed only as an explicit,
        # evidence-backed exception to the canonical linux-ci capability label.
        if not (arch_labels and "linux" in lowered and _nonempty_string(architecture_evidence)):
            raise ValidationError(
                f"job {job.get('name')}: runs_on_labels must include 'linux-ci' "
                "(or verified Linux + architecture labels with architecture_evidence)"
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
    if not isinstance(requirements["docker"], bool):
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
        if not isinstance(job["capabilities"], list) or not all(
            isinstance(x, str) and x.strip() for x in job["capabilities"]
        ):
            raise ValidationError(f"job {name}: capabilities must be a non-empty string list")
        if not job["capabilities"]:
            raise ValidationError(f"job {name}: capabilities must not be empty")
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


def matched_capability(required: str, runner_caps: set[str]) -> str | None:
    """Return the concrete runner capability token satisfying ``required``."""
    alternatives = CAPABILITY_ALTERNATIVES.get(required, (required,))
    for candidate in alternatives:
        if candidate in runner_caps:
            return candidate
    return None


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
        needs_arch_evidence = bool(required_labels & ARCH_LABELS)
        eligible = []
        evidence_gaps = []
        blocking_gaps = []
        online_repo_runners = 0
        for runner in runners:
            runner_label = runner.get("name") or runner.get("id") or "unnamed"
            if runner.get("status") != "online":
                continue
            repositories = runner.get("repositories", [])
            if repository not in repositories:
                continue
            labels = {str(label).lower() for label in runner.get("labels", [])}
            if any("latest" in label or label.startswith(HOSTED_MARKERS) for label in labels):
                continue
            if not required_labels.issubset(labels):
                continue
            online_repo_runners += 1
            if needs_arch_evidence and not _nonempty_string(runner.get("architecture_evidence")):
                evidence_gaps.append(
                    {
                        "runner": runner_label,
                        "missing_architecture_evidence": True,
                    }
                )
                blocking_gaps.append(
                    {
                        "runner": runner_label,
                        "missing_architecture_evidence": True,
                    }
                )
                continue
            caps = {str(cap) for cap in runner.get("capabilities", [])}
            matched: dict[str, str] = {}
            unmatched = []
            for cap in sorted(required_caps):
                concrete = matched_capability(cap, caps)
                if concrete is None:
                    unmatched.append(cap)
                else:
                    matched[cap] = concrete
            if unmatched:
                blocking_gaps.append(
                    {"runner": runner_label, "missing_capabilities": unmatched}
                )
                continue
            evidence_map = runner.get("capability_evidence", {})
            if not isinstance(evidence_map, dict):
                evidence_map = {}
            missing_evidence = []
            for concrete in sorted(set(matched.values())):
                if concrete not in EVIDENCE_REQUIRED_CAPABILITIES:
                    continue
                value = evidence_map.get(concrete)
                if not _nonempty_string(value):
                    missing_evidence.append(concrete)
            if missing_evidence:
                evidence_gaps.append(
                    {
                        "runner": runner_label,
                        "missing_capability_evidence": missing_evidence,
                    }
                )
                blocking_gaps.append(
                    {
                        "runner": runner_label,
                        "missing_capability_evidence": missing_evidence,
                    }
                )
                continue
            # Enforce declared resource minimums from capability tokens when present.
            required_mem = int(requirements.get("memory_mb_min", 0))
            runner_resources = runner.get("resources", {})
            if not isinstance(runner_resources, dict):
                runner_resources = {}
            shortfalls = []
            if int(runner_resources.get("memory_mb", required_mem)) < required_mem:
                shortfalls.append("memory_mb")
            required_cpu = int(requirements.get("cpu_min", 0))
            if int(runner_resources.get("cpu", required_cpu)) < required_cpu:
                shortfalls.append("cpu")
            required_storage = int(requirements.get("storage_gb_min", 0))
            if int(runner_resources.get("storage_gb", required_storage)) < required_storage:
                shortfalls.append("storage_gb")
            if shortfalls:
                blocking_gaps.append(
                    {"runner": runner_label, "resource_shortfall": shortfalls}
                )
                continue
            eligible.append(runner_label)
        item = {
            "name": job["name"],
            "runs_on_labels": job["runs_on_labels"],
            "capabilities": job["capabilities"],
            "heavy": job["heavy"],
            "eligible_runners": sorted(eligible),
            "eligible_count": len(eligible),
            "online_label_matching_runners": online_repo_runners,
        }
        if evidence_gaps:
            item["evidence_gaps"] = evidence_gaps
        if blocking_gaps:
            item["blocking_gaps"] = blocking_gaps
        results.append(item)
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
