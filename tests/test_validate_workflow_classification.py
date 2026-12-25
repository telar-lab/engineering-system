from __future__ import annotations

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPTS = REPO / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))
import validate_workflow_classification as vwc  # noqa: E402

FIXTURE = REPO / "fixtures/workflows/classification-2026-12-25.json"


def load():
    return json.loads(FIXTURE.read_text(encoding="utf-8"))


class WorkflowClassificationTests(unittest.TestCase):
    def test_checked_in_classification_is_valid_and_covers_default_branches(self):
        summary = vwc.validate(load())
        self.assertTrue(summary["ok"])
        self.assertEqual(summary["default_branch_workflows_covered"], 9)
        self.assertEqual(
            summary["repositories"],
            [
                "telar-lab/engineering-system",
                "telar-lab/hossein-mahdavi-services",
                "telar-lab/otragh",
                "telar-lab/sania-elevator-platform",
            ],
        )

    def test_cli_passes(self):
        proc = subprocess.run(
            [
                sys.executable,
                str(SCRIPTS / "validate_workflow_classification.py"),
                "--classification",
                str(FIXTURE),
                "--json",
            ],
            text=True,
            capture_output=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertTrue(json.loads(proc.stdout)["ok"])

    def test_missing_default_branch_classification_fails(self):
        data = load()
        data["workflows"] = [
            entry
            for entry in data["workflows"]
            if not (
                entry["repository"] == "telar-lab/otragh"
                and entry["ref"] == "develop"
                and entry["workflow_file"] == "backend-quality.yml"
            )
        ]
        with self.assertRaisesRegex(vwc.ClassificationError, "not classified"):
            vwc.validate(data)

    def test_release_workflow_must_require_owner_approval(self):
        data = load()
        entry = next(
            e for e in data["workflows"] if "Staging/Release/Production" in e["categories"]
        )
        entry["owner_approval_required"] = False
        with self.assertRaisesRegex(vwc.ClassificationError, "owner_approval_required"):
            vwc.validate(data)

    def test_self_hosted_route_rejects_hosted_label(self):
        data = load()
        entry = next(
            e
            for e in data["workflows"]
            if e["routing_status"] == "Self-hosted capability labels"
        )
        entry["runs_on"] = ["self-hosted", "ubuntu-latest"]
        with self.assertRaisesRegex(vwc.ClassificationError, "hosted"):
            vwc.validate(data)

    def test_unknown_category_is_rejected(self):
        data = load()
        data["workflows"][0]["categories"] = ["Unknown Category"]
        with self.assertRaises(vwc.ClassificationError):
            vwc.validate(data)

    def test_duplicate_entry_is_rejected(self):
        data = load()
        data["workflows"].append(copy.deepcopy(data["workflows"][0]))
        with self.assertRaisesRegex(vwc.ClassificationError, "duplicate"):
            vwc.validate(data)

    def test_cli_failure_exit_code(self):
        data = load()
        data["workflows"][0]["categories"] = []
        with tempfile.TemporaryDirectory(prefix="classification-") as tmp:
            path = Path(tmp) / "bad.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            proc = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS / "validate_workflow_classification.py"),
                    "--classification",
                    str(path),
                ],
                text=True,
                capture_output=True,
            )
        self.assertEqual(proc.returncode, 1)
        self.assertIn("FAILED", proc.stderr)


if __name__ == "__main__":
    unittest.main()
