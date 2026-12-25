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
import validate_capability_matrix as vcm  # noqa: E402

MATRIX_PATH = REPO / "fixtures/capabilities/capability-matrix-2026-12-25.json"


def load_matrix():
    return json.loads(MATRIX_PATH.read_text(encoding="utf-8"))


class CapabilityMatrixValidationTests(unittest.TestCase):
    def test_checked_in_matrix_is_complete_and_valid(self):
        summary = vcm.validate_capability_matrix(load_matrix(), REPO)
        self.assertTrue(summary["ok"])
        self.assertEqual(summary["capabilities"], 17)
        self.assertEqual(summary["projects"], 4)
        self.assertEqual(summary["workstations"], ["msi", "mac"])
        self.assertEqual(sum(summary["capability_counts"].values()), 34)

    def test_cli_passes_on_checked_in_matrix(self):
        proc = subprocess.run(
            [
                sys.executable,
                str(SCRIPTS / "validate_capability_matrix.py"),
                "--matrix",
                str(MATRIX_PATH),
                "--json",
            ],
            text=True,
            capture_output=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertTrue(payload["ok"])

    def test_unknown_status_is_rejected(self):
        matrix = load_matrix()
        matrix["capabilities"][0]["hosts"]["msi"]["status"] = "PASS"
        with self.assertRaises(vcm.MatrixError):
            vcm.validate_capability_matrix(matrix, REPO)

    def test_verified_requires_evidence_and_result(self):
        matrix = load_matrix()
        cell = matrix["capabilities"][0]["hosts"]["msi"]
        cell["evidence"] = []
        with self.assertRaisesRegex(vcm.MatrixError, "requires non-empty evidence"):
            vcm.validate_capability_matrix(matrix, REPO)

        matrix = load_matrix()
        matrix["capabilities"][0]["hosts"]["msi"]["result"] = "  "
        with self.assertRaisesRegex(vcm.MatrixError, "requires a non-empty result"):
            vcm.validate_capability_matrix(matrix, REPO)

    def test_partial_requires_remaining(self):
        matrix = load_matrix()
        cell = matrix["capabilities"][1]["hosts"]["msi"]
        self.assertEqual(cell["status"], "Partial")
        del cell["remaining"]
        with self.assertRaisesRegex(vcm.MatrixError, "requires non-empty remaining"):
            vcm.validate_capability_matrix(matrix, REPO)

    def test_non_verified_requires_reason(self):
        matrix = load_matrix()
        cell = matrix["capabilities"][14]["hosts"]["msi"]
        self.assertEqual(cell["status"], "Blocked")
        cell["reason"] = ""
        with self.assertRaisesRegex(vcm.MatrixError, "requires a non-empty reason"):
            vcm.validate_capability_matrix(matrix, REPO)

    def test_missing_workstation_host_is_rejected(self):
        matrix = load_matrix()
        del matrix["capabilities"][0]["hosts"]["mac"]
        with self.assertRaisesRegex(vcm.MatrixError, "must match workstations"):
            vcm.validate_capability_matrix(matrix, REPO)

    def test_catalog_and_capabilities_must_match(self):
        matrix = load_matrix()
        matrix["catalog"].append("unlisted-capability")
        with self.assertRaisesRegex(vcm.MatrixError, "must exactly match catalog"):
            vcm.validate_capability_matrix(matrix, REPO)

    def test_project_jobs_must_match_manifest(self):
        matrix = load_matrix()
        project = next(p for p in matrix["projects"] if p["project_id"] == "OTRAGH-CORE")
        del project["hosts"]["msi"]["jobs"]["staging-release"]
        with self.assertRaisesRegex(vcm.MatrixError, "must match manifest jobs"):
            vcm.validate_capability_matrix(matrix, REPO)

    def test_project_identity_must_match_manifest(self):
        matrix = load_matrix()
        project = next(p for p in matrix["projects"] if p["project_id"] == "HM-SERVICE-001")
        project["repository"] = "telar-lab/wrong-repository"
        with self.assertRaisesRegex(vcm.MatrixError, "manifest repository"):
            vcm.validate_capability_matrix(matrix, REPO)

    def test_project_verified_requires_evidence(self):
        matrix = load_matrix()
        project = next(p for p in matrix["projects"] if p["project_id"] == "ENGINEERING-SYSTEM")
        project["hosts"]["msi"]["jobs"]["docs"]["evidence"] = []
        with self.assertRaisesRegex(vcm.MatrixError, "requires non-empty evidence"):
            vcm.validate_capability_matrix(matrix, REPO)

    def test_summary_must_match_computed_counts(self):
        matrix = load_matrix()
        matrix["summary"]["capabilities"]["Verified"] += 1
        with self.assertRaisesRegex(vcm.MatrixError, "summary.capabilities"):
            vcm.validate_capability_matrix(matrix, REPO)

    def test_cli_returns_nonzero_with_clear_error(self):
        matrix = load_matrix()
        matrix["capabilities"][0]["hosts"]["msi"]["status"] = "Done"
        with tempfile.TemporaryDirectory(prefix="matrix-test-") as tmp:
            path = Path(tmp) / "bad-matrix.json"
            path.write_text(json.dumps(matrix), encoding="utf-8")
            proc = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS / "validate_capability_matrix.py"),
                    "--matrix",
                    str(path),
                    "--root",
                    str(REPO),
                ],
                text=True,
                capture_output=True,
            )
        self.assertEqual(proc.returncode, 1)
        self.assertIn("FAILED", proc.stderr)
        self.assertIn("status", proc.stderr)


if __name__ == "__main__":
    unittest.main()
