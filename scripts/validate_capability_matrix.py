#!/usr/bin/env python3
"""Validate the Telar Otragh Lab runner capability matrix.

The matrix is a dated, evidence-backed record of what each authorized
workstation/runner can do. This validator is intentionally strict and
standard-library-only:

- every cell uses the exact status vocabulary
  ``Verified / Partial / Missing / Blocked / Not Tested / Not Applicable``;
- ``Verified`` and ``Partial`` cells must cite non-empty evidence and a result;
- ``Partial`` cells must state what remains;
- non-verified cells must state a reason;
- every capability is recorded for every workstation;
- every project job declared in the referenced capability manifest is recorded
  for every workstation, and project/job identifiers match the manifest.

It does not contact GitHub, contact a runner or treat a matrix entry as proof
by itself. It checks that the evidence record is complete and structurally
honest. Passing validation means "complete and well-formed", not "all
capabilities verified".
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

STATUSES = [
    "Verified",
    "Partial",
    "Missing",
    "Blocked",
    "Not Tested",
    "Not Applicable",
]
STATUS_SET = set(STATUSES)
PASSING_STATUSES = {"Verified", "Partial"}
NON_VERIFIED_STATUSES = {"Missing", "Blocked", "Not Tested", "Not Applicable"}
ALLOWED_CATEGORIES = {
    "source",
    "toolchain",
    "dependency",
    "lint_static",
    "unit_tests",
    "build",
    "database_integration",
    "e2e_browser",
    "security_audit",
    "release",
    "runner_platform",
    "coordination",
}
ISO_UTC_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")


class MatrixError(Exception):
    pass


def load_json(path: Path, label: str):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        raise MatrixError(f"cannot read {label} {path}: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise MatrixError(f"invalid JSON in {label} {path}: {exc}") from exc


def nonempty_string(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


def string_list(value) -> bool:
    return isinstance(value, list) and all(nonempty_string(item) for item in value)


def validate_status_cell(cell: dict, context: str) -> None:
    if not isinstance(cell, dict):
        raise MatrixError(f"{context}: must be an object")
    status = cell.get("status")
    if status not in STATUS_SET:
        raise MatrixError(
            f"{context}: status {status!r} is not one of {STATUSES}"
        )
    evidence = cell.get("evidence", [])
    if not string_list(evidence):
        raise MatrixError(f"{context}: evidence must be a list of non-empty strings")
    commands = cell.get("commands", [])
    if not string_list(commands):
        raise MatrixError(f"{context}: commands must be a list of non-empty strings")
    versions = cell.get("versions", [])
    if not string_list(versions):
        raise MatrixError(f"{context}: versions must be a list of non-empty strings")
    if "result" in cell and not isinstance(cell["result"], str):
        raise MatrixError(f"{context}: result must be a string")
    if status in PASSING_STATUSES:
        if not evidence:
            raise MatrixError(f"{context}: status {status} requires non-empty evidence")
        if not nonempty_string(cell.get("result")):
            raise MatrixError(f"{context}: status {status} requires a non-empty result")
    if status == "Partial":
        remaining = cell.get("remaining")
        if not (nonempty_string(remaining) or (string_list(remaining) and remaining)):
            raise MatrixError(f"{context}: status Partial requires non-empty remaining")
    if status in NON_VERIFIED_STATUSES and not nonempty_string(cell.get("reason")):
        raise MatrixError(f"{context}: status {status} requires a non-empty reason")


def validate_capability_matrix(matrix: dict, root: Path) -> dict:
    if not isinstance(matrix, dict):
        raise MatrixError("matrix must be a JSON object")
    if matrix.get("schema_version") != 1:
        raise MatrixError("schema_version must be 1")
    for field in ("matrix_id", "standard", "generated_at_utc", "snapshot_inventory"):
        if not nonempty_string(matrix.get(field)):
            raise MatrixError(f"missing required field: {field}")
    if not ISO_UTC_RE.fullmatch(matrix["generated_at_utc"]):
        raise MatrixError("generated_at_utc must be YYYY-MM-DDTHH:MM:SSZ")
    if matrix.get("statuses") != STATUSES:
        raise MatrixError(f"statuses must be exactly {STATUSES}")
    inventory_path = root / matrix["snapshot_inventory"]
    if not inventory_path.is_file():
        raise MatrixError(f"snapshot_inventory not found: {matrix['snapshot_inventory']}")

    workstations = matrix.get("workstations")
    if not isinstance(workstations, list) or len(workstations) < 1:
        raise MatrixError("workstations must be a non-empty list")
    workstation_ids = []
    for station in workstations:
        if not isinstance(station, dict):
            raise MatrixError("each workstation must be an object")
        for field in ("id", "name", "host", "verification"):
            if not nonempty_string(station.get(field)):
                raise MatrixError(f"workstation missing required field: {field}")
        if station["id"] in workstation_ids:
            raise MatrixError(f"duplicate workstation id: {station['id']}")
        workstation_ids.append(station["id"])
    workstation_set = set(workstation_ids)

    catalog = matrix.get("catalog")
    if not string_list(catalog) or not catalog:
        raise MatrixError("catalog must be a non-empty list of capability ids")
    if len(set(catalog)) != len(catalog):
        raise MatrixError("catalog ids must be unique")
    catalog_set = set(catalog)

    capabilities = matrix.get("capabilities")
    if not isinstance(capabilities, list) or not capabilities:
        raise MatrixError("capabilities must be a non-empty list")
    seen_caps = set()
    capability_counts = {status: 0 for status in STATUSES}
    for capability in capabilities:
        if not isinstance(capability, dict):
            raise MatrixError("each capability must be an object")
        cap_id = capability.get("id")
        if not nonempty_string(cap_id):
            raise MatrixError("capability id is required")
        if cap_id in seen_caps:
            raise MatrixError(f"duplicate capability id: {cap_id}")
        seen_caps.add(cap_id)
        if capability.get("category") not in ALLOWED_CATEGORIES:
            raise MatrixError(
                f"capability {cap_id}: category must be one of {sorted(ALLOWED_CATEGORIES)}"
            )
        for field in ("name", "description"):
            if not nonempty_string(capability.get(field)):
                raise MatrixError(f"capability {cap_id}: missing {field}")
        hosts = capability.get("hosts")
        if not isinstance(hosts, dict):
            raise MatrixError(f"capability {cap_id}: hosts must be an object")
        if set(hosts) != workstation_set:
            raise MatrixError(
                f"capability {cap_id}: hosts {sorted(hosts)} must match workstations {sorted(workstation_set)}"
            )
        for host_id in workstation_ids:
            cell = hosts[host_id]
            validate_status_cell(cell, f"capability {cap_id} on {host_id}")
            capability_counts[cell["status"]] += 1
    if seen_caps != catalog_set:
        raise MatrixError(
            "capabilities must exactly match catalog; "
            f"missing={sorted(catalog_set - seen_caps)} extra={sorted(seen_caps - catalog_set)}"
        )

    projects = matrix.get("projects")
    if not isinstance(projects, list) or not projects:
        raise MatrixError("projects must be a non-empty list")
    seen_projects = set()
    for project in projects:
        if not isinstance(project, dict):
            raise MatrixError("each project must be an object")
        project_id = project.get("project_id")
        repository = project.get("repository")
        manifest_rel = project.get("manifest")
        if not nonempty_string(project_id) or not nonempty_string(repository):
            raise MatrixError("project requires project_id and repository")
        if project_id in seen_projects:
            raise MatrixError(f"duplicate project_id: {project_id}")
        seen_projects.add(project_id)
        if not nonempty_string(manifest_rel):
            raise MatrixError(f"project {project_id}: manifest path is required")
        manifest = load_json(root / manifest_rel, "capability manifest")
        if manifest.get("project_id") != project_id:
            raise MatrixError(
                f"project {project_id}: manifest project_id is {manifest.get('project_id')!r}"
            )
        if manifest.get("repository") != repository:
            raise MatrixError(
                f"project {project_id}: manifest repository is {manifest.get('repository')!r}"
            )
        manifest_jobs = [job.get("name") for job in manifest.get("jobs", [])]
        hosts = project.get("hosts")
        if not isinstance(hosts, dict):
            raise MatrixError(f"project {project_id}: hosts must be an object")
        if set(hosts) != workstation_set:
            raise MatrixError(
                f"project {project_id}: hosts {sorted(hosts)} must match workstations {sorted(workstation_set)}"
            )
        for host_id in workstation_ids:
            cell = hosts[host_id]
            context = f"project {project_id} on {host_id}"
            validate_status_cell(cell, context)
            if not isinstance(cell.get("runner"), str):
                raise MatrixError(f"{context}: runner must be a string (may be empty)")
            jobs = cell.get("jobs")
            if not isinstance(jobs, dict) or not jobs:
                raise MatrixError(f"{context}: jobs must be a non-empty object")
            if set(jobs) != set(manifest_jobs):
                raise MatrixError(
                    f"{context}: jobs {sorted(jobs)} must match manifest jobs {sorted(manifest_jobs)}"
                )
            for job_name in manifest_jobs:
                validate_status_cell(jobs[job_name], f"{context} job {job_name}")

    summary = matrix.get("summary")
    if not isinstance(summary, dict) or summary.get("capabilities") != capability_counts:
        raise MatrixError(
            "summary.capabilities must equal computed capability counts "
            f"{capability_counts}"
        )

    return {
        "ok": True,
        "matrix_id": matrix["matrix_id"],
        "workstations": workstation_ids,
        "capabilities": len(capabilities),
        "projects": len(projects),
        "capability_counts": capability_counts,
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--matrix", required=True, type=Path)
    parser.add_argument(
        "--root",
        type=Path,
        default=None,
        help="Repository root for manifest/inventory paths (default: repo containing this script)",
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON summary")
    args = parser.parse_args(argv)
    root = args.root or Path(__file__).resolve().parents[1]
    try:
        matrix = load_json(args.matrix, "matrix")
        summary = validate_capability_matrix(matrix, root)
    except MatrixError as exc:
        if args.json:
            print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False))
        else:
            print(f"Capability matrix validation FAILED: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    else:
        counts = ", ".join(
            f"{status}={summary['capability_counts'][status]}" for status in STATUSES
        )
        print(
            "Capability matrix validation PASSED: "
            f"{summary['matrix_id']} | workstations={len(summary['workstations'])} | "
            f"capabilities={summary['capabilities']} ({counts}) | projects={summary['projects']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
