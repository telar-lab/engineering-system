#!/usr/bin/env python3
"""No-cost local-model smoke evaluation for primary Skill routing.

Reads all 50 Skill IDs and YAML descriptions from the checked-out repository,
queries a local llama.cpp OpenAI-compatible endpoint, and writes deterministic
machine-readable results. This is a bounded routing smoke test, not a production
model certification or a test of the full OpenCode agent loop.
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

BASE_URL = os.environ.get("LOCAL_MODEL_BASE_URL", "http://127.0.0.1:8080/v1").rstrip("/")
MODEL_ID = os.environ.get("LOCAL_MODEL_ID", "qwen3-1.7b-q8_0")
OUT = Path(os.environ.get("LOCAL_MODEL_RESULTS", "artifacts/level-c-routing-results.json"))
MIN_PASS_RATE = float(os.environ.get("LEVEL_C_MIN_PASS_RATE", "0.70"))

# Expected primary route comes from the current routing contract, not model output.
CASES = [
    ("RTE-C01", "Implement an approved React form change; no API or domain-rule changes.", "frontend-engineering"),
    ("RTE-C02", "Diagnose a slow dashboard where traces show expensive SQL and repeated API calls.", "performance-engineering"),
    ("RTE-C03", "Implement a payment webhook with signature verification and idempotent order updates.", "api-and-integration-engineering"),
    ("RTE-C04", "Draft a contract change summary and flag clauses for counsel review; do not give legal advice.", "contract-and-legal-operations"),
    ("RTE-C05", "Design privacy controls for a new analytics event containing customer attributes.", "privacy-and-data-governance"),
    ("RTE-C06", "Build an internal assistant over company documents with per-user source permissions.", "rag-and-knowledge-systems"),
    ("RTE-C07", "Assess whether a custom-trained model lifecycle and model serving pipeline is required.", "ml-engineering-and-mlops"),
    ("RTE-C08", "Create reusable CI templates and golden paths across several product repositories.", "platform-engineering"),
    ("RTE-C09", "Coordinate response to an active production outage and establish incident command.", "incident-management"),
    ("RTE-C10", "Define event grain, semantic metrics, numerator and denominator for an order report.", "data-analytics-engineering"),
    ("RTE-C11", "Prepare vendor due diligence and a procurement comparison without placing an order.", "vendor-and-procurement-management"),
    ("RTE-C12", "Map internal controls to evidence, owners, exceptions and a company risk register.", "governance-risk-and-compliance-operations"),
    ("RTE-C13", "Threat-model an application feature and define secure authentication and authorization controls.", "security-engineering"),
    ("RTE-C14", "Create an SBOM and verify dependency provenance and signed build artifacts.", "software-supply-chain-assurance"),
    ("RTE-C15", "Plan an accessible RTL/LTR bilingual interface with locale-aware dates and currency.", "localization-and-internationalization"),
    ("RTE-C16", "Define product outcomes, roadmap priorities and measurable product goals.", "product-management"),
]

def read_catalogue() -> list[dict[str, str]]:
    rows = []
    for path in sorted(Path("skills").glob("*/SKILL.md")):
        text = path.read_text(encoding="utf-8")
        match = re.search(r'^description:\\s*(.+)$', text, re.MULTILINE)
        description = match.group(1).strip().strip('"').strip("'") if match else ""
        rows.append({"id": path.parent.name, "description": description[:320]})
    if len(rows) != 50:
        raise RuntimeError(f"Expected 50 Skills, found {len(rows)}")
    if len({r["id"] for r in rows}) != 50:
        raise RuntimeError("Skill IDs are not unique")
    return rows

def request_completion(catalogue: list[dict[str, str]], task: str) -> tuple[str, str]:
    options = "\n".join(f"- {row['id']}: {row['description']}" for row in catalogue)
    system = (
        "You are a task router for a software and business engineering company. "
        "Select exactly one primary Skill that owns the requested task. "
        "Do not select the universal agent-operating-protocol overlay as the primary. "
        "Choose the narrowest responsible owner; supporting Skills are out of scope. "
        "Return only a JSON object with one key primary_skill whose value is an exact listed ID."
    )
    user = f'Task:\n{task}\n\nAvailable Skills (all current catalogue entries):\n{options}\n\nReturn {{"primary_skill":"exact-id"}}.'
    payload = {
        "model": MODEL_ID,
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
        "temperature": 0,
        "top_p": 1,
        "max_tokens": 128,
        "response_format": {"type": "json_object"},
    }
    data = json.dumps(payload).encode()
    req = urllib.request.Request(
        f"{BASE_URL}/chat/completions",
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as response:
        raw = json.loads(response.read().decode())
    content = raw["choices"][0]["message"]["content"]
    try:
        selected = json.loads(content).get("primary_skill", "")
    except (json.JSONDecodeError, AttributeError):
        selected = ""
    return str(selected), content

def main() -> int:
    catalogue = read_catalogue()
    valid_ids = {row["id"] for row in catalogue}
    results = []
    for case_id, task, expected in CASES:
        started = time.monotonic()
        try:
            selected, raw = request_completion(catalogue, task)
            ok = selected == expected
            valid = selected in valid_ids
            error = None
        except (urllib.error.URLError, TimeoutError, KeyError, ValueError, RuntimeError) as exc:
            selected, raw, ok, valid, error = "", "", False, False, repr(exc)
        results.append({
            "case_id": case_id, "task": task, "expected_primary": expected,
            "selected_primary": selected, "correct": ok, "valid_skill_id": valid,
            "latency_seconds": round(time.monotonic() - started, 3),
            "raw_response": raw[:2000], "error": error,
        })
        print(f"{case_id}: expected={expected} selected={selected!r} correct={ok} raw={raw[:350]!r}", flush=True)

    correct = sum(row["correct"] for row in results)
    rate = correct / len(results)
    report = {
        "evaluation": "bounded-local-model-primary-skill-routing-smoke-test",
        "model": MODEL_ID,
        "endpoint": BASE_URL,
        "catalogue_skill_count": len(catalogue),
        "case_count": len(results),
        "correct_count": correct,
        "accuracy": round(rate, 4),
        "minimum_pass_rate": MIN_PASS_RATE,
        "passed": rate >= MIN_PASS_RATE and all(row["valid_skill_id"] for row in results),
        "limitations": [
            "1.7B local open-weight model; not representative of a production frontier model.",
            "Tests primary Skill choice from the full 50-ID catalogue only.",
            "Does not test OpenCode's full model-driven tool loop, supporting-Skill selection, multi-turn behavior, or domain correctness.",
            "A passing result is smoke-test evidence only, not specialist sign-off or production readiness.",
        ],
        "results": results,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("model", "case_count", "correct_count", "accuracy", "minimum_pass_rate", "passed")}, indent=2))
    return 0 if report["passed"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
