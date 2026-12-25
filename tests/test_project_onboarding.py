from __future__ import annotations

import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


def make_executable(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")
    path.chmod(path.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


class ProjectOnboardingTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="onboarding-test-")
        self.root = Path(self.tmp.name) / "future-project"
        shutil.copytree(
            REPO / "project-onboarding/examples/future-project", self.root
        )

    def tearDown(self):
        self.tmp.cleanup()

    def run_validator(self, root: Path | None = None):
        return subprocess.run(
            [
                sys.executable,
                str(REPO / "scripts/validate_project_onboarding.py"),
                "--root",
                str(root or self.root),
            ],
            text=True,
            capture_output=True,
        )

    def test_future_project_fixture_passes_structural_compatibility(self):
        proc = self.run_validator()
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("PASSED", proc.stdout)

    def test_future_project_fixture_routes_when_mac_like_runner_is_online(self):
        manifest = json.loads(
            (self.root / "docs/engineering/capability-manifest.json").read_text(encoding="utf-8")
        )
        evidence = {
            "node": "Run 1 identity: node --version 24.x; Node job passed",
            "npm": "Run 1 identity: npm ci and test passed",
            "docker": "Run 1 identity: docker info succeeded; container lifecycle passed",
            "mysql": "Run 1 identity: MySQL container ready and integration gate passed",
        }
        inventory = {
            "runners": [
                {
                    "name": "msi-future-project",
                    "status": "online",
                    "repositories": ["telar-lab/future-project"],
                    "labels": ["self-hosted", "linux-ci", "future-project", "msi"],
                    "capabilities": ["linux", "git", "python3", "node", "npm", "docker", "mysql"],
                    "capability_evidence": dict(evidence),
                    "resources": {"cpu": 6, "memory_mb": 3878, "storage_gb": 946},
                },
                {
                    "name": "mac-future-project",
                    "status": "online",
                    "repositories": ["telar-lab/future-project"],
                    "labels": ["self-hosted", "linux-ci", "future-project", "mac"],
                    "capabilities": ["linux", "git", "python3", "node", "npm", "docker", "mysql"],
                    "capability_evidence": dict(evidence),
                    "resources": {"cpu": 4, "memory_mb": 8192, "storage_gb": 100},
                },
            ]
        }
        manifest_path = self.root / "manifest.json"
        inventory_path = self.root / "inventory.json"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        inventory_path.write_text(json.dumps(inventory), encoding="utf-8")
        proc = subprocess.run(
            [
                sys.executable,
                str(REPO / "scripts/evaluate_runner_capabilities.py"),
                "--manifest",
                str(manifest_path),
                "--runners",
                str(inventory_path),
            ],
            text=True,
            capture_output=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertTrue(payload["ok"])
        for job in payload["jobs"]:
            self.assertEqual(
                job["eligible_runners"],
                ["mac-future-project", "msi-future-project"],
                job,
            )

    def test_hosted_label_in_workflow_is_rejected(self):
        workflow = self.root / ".github/workflows/docs-quality.yml"
        workflow.write_text(
            workflow.read_text(encoding="utf-8").replace(
                "runs-on: [self-hosted, linux-ci, future-project]", "runs-on: ubuntu-latest"
            ),
            encoding="utf-8",
        )
        proc = self.run_validator()
        self.assertEqual(proc.returncode, 1)
        self.assertIn("hosted label", proc.stdout)

    def test_device_label_in_workflow_is_rejected(self):
        workflow = self.root / ".github/workflows/docs-quality.yml"
        workflow.write_text(
            workflow.read_text(encoding="utf-8").replace(
                "runs-on: [self-hosted, linux-ci, future-project]",
                "runs-on: [self-hosted, linux-ci, future-project, msi]",
            ),
            encoding="utf-8",
        )
        proc = self.run_validator()
        self.assertEqual(proc.returncode, 1)
        self.assertIn("device label", proc.stdout)

    def test_legacy_name_in_active_text_is_rejected(self):
        target = self.root / "README.md"
        target.write_text(target.read_text(encoding="utf-8") + "\nLegacy Telar " + "Ot" + "agh Lab\n", encoding="utf-8")
        proc = self.run_validator()
        self.assertEqual(proc.returncode, 1)
        self.assertIn("legacy company/product spelling", proc.stdout)

    def test_missing_handoff_is_rejected(self):
        (self.root / "docs/handoff/current.md").unlink()
        proc = self.run_validator()
        self.assertEqual(proc.returncode, 1)
        self.assertIn("missing required onboarding file", proc.stdout)


if __name__ == "__main__":
    unittest.main()
