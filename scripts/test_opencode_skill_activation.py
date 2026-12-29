#!/usr/bin/env python3
"""No-inference OpenCode v2.6.7 native Skill registry/body-load check."""
from __future__ import annotations

import base64
import json
import os
import re
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

ROOT = Path(os.environ.get("GITHUB_WORKSPACE", Path(__file__).resolve().parents[1])).resolve()
SKILLS_DIR = ROOT / "skills"
BASE_URL = os.environ.get("OPENCODE_BASE_URL", "http://127.0.0.1:4096").rstrip("/")
USERNAME = os.environ.get("OPENCODE_SERVER_USERNAME", "opencode")
PASSWORD = os.environ.get("OPENCODE_SERVER_PASSWORD")
BUILTIN_IDS = {"opencode", "report", "browser"}


def request(url: str) -> tuple[int, bytes]:
    headers = {}
    if PASSWORD:
        token = base64.b64encode(f"{USERNAME}:{PASSWORD}".encode()).decode()
        headers["Authorization"] = f"Basic {token}"
    req = Request(url, headers=headers)
    try:
        with urlopen(req, timeout=20) as response:
            return response.status, response.read()
    except HTTPError as error:
        return error.code, error.read()


def source_body(path: Path) -> str:
    content = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\r?\n.*?\r?\n---(?:\r?\n)?", content, re.DOTALL)
    return (content[match.end():] if match else content).strip()


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    if not PASSWORD:
        fail("OPENCODE_SERVER_PASSWORD is required")
    files = sorted(SKILLS_DIR.glob("*/SKILL.md"))
    expected_ids = {path.parent.name for path in files}
    if len(files) != 50 or len(expected_ids) != 50:
        fail(f"expected exactly 50 unique repository Skills; found files={len(files)}, ids={len(expected_ids)}")

    query = urlencode({"location[directory]": str(ROOT)})
    listing = None
    discovered = []
    last_status = 0
    last_error = ""
    for _attempt in range(30):
        last_status, payload = request(f"{BASE_URL}/api/skill?{query}")
        if last_status == 200:
            try:
                listing = json.loads(payload)
                discovered = listing["data"]
                current_ids = {item.get("id") for item in discovered}
                if expected_ids.issubset(current_ids):
                    break
            except (ValueError, KeyError, TypeError) as error:
                last_error = str(error)
        else:
            last_error = payload[:500].decode(errors="replace")
        time.sleep(1)
    if listing is None:
        fail(f"GET /api/skill did not return valid JSON; HTTP {last_status}; {last_error}")
    discovered_ids = [item.get("id") for item in discovered]
    if len(discovered_ids) != len(set(discovered_ids)):
        fail("host returned duplicate Skill IDs")
    actual_ids = set(discovered_ids)
    missing = sorted(expected_ids - actual_ids)
    unexpected = sorted(actual_ids - expected_ids - BUILTIN_IDS)
    if missing or unexpected:
        config_status, config_payload = request(f"{BASE_URL}/api/config?{query}")
        try:
            config_entries = json.loads(config_payload) if config_status == 200 else config_payload[:500].decode(errors="replace")
        except ValueError:
            config_entries = config_payload[:500].decode(errors="replace")
        fail(f"discovery mismatch; actual={sorted(actual_ids)}; missing={missing}; unexpected={unexpected}; config_status={config_status}; config={config_entries}")

    by_id = {item["id"]: item for item in discovered}
    for path in files:
        skill_id = path.parent.name
        expected = source_body(path)
        listed_body = by_id[skill_id].get("content", "")
        if not isinstance(listed_body, str) or listed_body.strip() != expected:
            fail(f"/api/skill body mismatch for {skill_id}")

        file_url = (
            f"{BASE_URL}/api/experimental/skill/{quote(skill_id, safe='')}/file/SKILL.md?{query}"
        )
        file_status, body = request(file_url)
        if file_status != 200:
            fail(f"native file load for {skill_id} returned HTTP {file_status}")
        actual = body.decode("utf-8").strip()
        if actual != expected:
            fail(f"native SKILL.md body mismatch for {skill_id}")

    missing_status, _ = request(
        f"{BASE_URL}/api/experimental/skill/__telar_missing_skill__/file/SKILL.md?{query}"
    )
    if missing_status != 404:
        fail(f"missing Skill should return 404, got HTTP {missing_status}")

    print(f"PASS: discovered {len(expected_ids)} repository Skills with {len(BUILTIN_IDS)} allowed built-ins")
    print(f"PASS: exact model-facing body matched for all {len(expected_ids)} repository Skills")
    print("PASS: native experimental file endpoint returned 404 for an unknown Skill")
    print("LIMITATION: experimental file endpoint calls Skill.Service.read; it does not execute SkillTool permission checks or model selection.")
    print("LIMITATION: this proves native registry discovery/body loading for the pinned host only; it is not a stable API compatibility guarantee.")


if __name__ == "__main__":
    main()
