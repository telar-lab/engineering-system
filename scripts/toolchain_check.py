#!/usr/bin/env python3
"""Read-only shared toolchain check for MSI (WSL2) and Mac (UTM) CI hosts.

The script reads ``toolchain/manifest.json`` and checks tool availability and
minimum versions for the selected profile.  It NEVER installs, upgrades,
removes or configures anything.  It does not read or print credentials.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MANIFEST = ROOT / "toolchain" / "manifest.json"


def load_manifest(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read toolchain manifest {path}: {exc}") from exc
    if data.get("schema_version") != 1:
        raise ValueError("toolchain manifest schema_version must be 1")
    for key in ("profiles", "tools"):
        if key not in data:
            raise ValueError(f"toolchain manifest missing {key}")
    return data


def version_tuple(value: str) -> tuple[int, ...]:
    return tuple(int(part) for part in re.findall(r"\d+", value)[:3])


def normalize_version(value: str) -> str:
    parts = list(version_tuple(value))
    while len(parts) < 3:
        parts.append(0)
    return ".".join(str(part) for part in parts[:3])


def check_path_tool(tool: dict) -> dict:
    raw_path = tool.get("path", "")
    expanded = Path(os.path.expanduser(raw_path))
    available = expanded.exists()
    return {
        "name": tool["name"],
        "kind": "path",
        "available": available,
        "detected": str(expanded) if available else None,
        "required_min": None,
        "satisfied": available,
        "detail": "present" if available else f"missing path: {raw_path}",
    }


def check_command_tool(tool: dict) -> dict:
    command = tool.get("command") or []
    result = {
        "name": tool["name"],
        "kind": "command",
        "available": False,
        "detected": None,
        "required_min": tool.get("min_version"),
        "satisfied": False,
        "detail": "",
    }
    if not command:
        result["detail"] = "manifest command is empty"
        return result
    executable = shutil.which(command[0])
    if executable is None:
        result["detail"] = f"executable not found: {command[0]}"
        return result
    try:
        proc = subprocess.run(
            command,
            text=True,
            capture_output=True,
            timeout=15,
            env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        result["detail"] = f"command failed: {exc}"
        return result
    output = f"{proc.stdout}\n{proc.stderr}".strip()
    if proc.returncode != 0:
        tail = " ".join(output.split())[-240:]
        result["detail"] = f"exit {proc.returncode}: {tail or 'no output'}"
        return result
    result["available"] = True
    regex = tool.get("version_regex")
    if regex:
        match = re.search(regex, output)
        if not match:
            result["detail"] = f"could not parse version from: {output.splitlines()[0][:160]}"
            return result
        detected = normalize_version(match.group(1))
        result["detected"] = detected
    minimum = tool.get("min_version")
    if minimum:
        if version_tuple(result["detected"] or "0") < version_tuple(minimum):
            result["detail"] = f"detected {result['detected']} is below minimum {minimum}"
            return result
    result["satisfied"] = True
    result["detail"] = "ok"
    return result


def resolve_profiles(manifest: dict, requested: list[str]) -> tuple[list[str], list[str]]:
    profiles = manifest["profiles"]
    selected: list[str] = []
    errors: list[str] = []
    for name in requested:
        if name == "all":
            for profile_name in profiles:
                if profile_name not in selected:
                    selected.append(profile_name)
            continue
        if name not in profiles:
            errors.append(f"unknown profile: {name}")
            continue
        if name not in selected:
            selected.append(name)
    return selected, errors


def evaluate(manifest: dict, requested_profiles: list[str]) -> dict:
    selected_profiles, errors = resolve_profiles(manifest, requested_profiles)
    if errors:
        return {"ok": False, "errors": errors}
    tool_by_name = {tool["name"]: tool for tool in manifest["tools"]}
    required_tools: list[str] = []
    for profile in selected_profiles:
        for tool_name in manifest["profiles"][profile]:
            if tool_name not in tool_by_name:
                return {
                    "ok": False,
                    "errors": [f"profile {profile} references unknown tool {tool_name}"],
                }
            if tool_name not in required_tools:
                required_tools.append(tool_name)
    results = []
    for tool_name in required_tools:
        tool = tool_by_name[tool_name]
        if tool.get("kind") == "path":
            results.append(check_path_tool(tool))
        else:
            results.append(check_command_tool(tool))
    failed = [item["name"] for item in results if not item["satisfied"]]
    return {
        "ok": not failed,
        "standard": manifest.get("standard"),
        "profiles": selected_profiles,
        "checks": results,
        "failed": failed,
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument(
        "--profile",
        action="append",
        help="Profile to check; repeatable; use 'all' for every profile (default: docs)",
    )
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    parser.add_argument("--check", action="store_true", help="Compatibility flag; always read-only")
    args = parser.parse_args(argv)
    profiles = args.profile or ["docs"]
    try:
        manifest = load_manifest(args.manifest)
    except ValueError as exc:
        print(json.dumps({"ok": False, "error": str(exc)}), file=sys.stderr)
        return 2
    result = evaluate(manifest, profiles)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Toolchain standard: {result.get('standard')}")
        print(f"Profiles: {', '.join(result.get('profiles', []))}")
        if result.get("errors"):
            for error in result["errors"]:
                print(f"ERROR: {error}")
        for item in result.get("checks", []):
            marker = "PASS" if item["satisfied"] else "FAIL"
            print(f"[{marker}] {item['name']}: {item['detail']}")
        print("Result:", "PASS" if result["ok"] else "FAIL")
    if result.get("errors"):
        return 2
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
