from __future__ import annotations

import copy
import json
import subprocess
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPTS = REPO / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))
import evaluate_runner_capabilities as erc  # noqa: E402


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


class RunnerCapabilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inventory = load(REPO / "fixtures/runners/inventory-2026-12-23.json")
        cls.engineering = load(
            REPO / "project-onboarding/current-projects/engineering-system/capability-manifest.json"
        )
        cls.otragh = load(
            REPO / "project-onboarding/current-projects/otragh/capability-manifest.json"
        )
        cls.dama = load(
            REPO / "project-onboarding/current-projects/dama/capability-manifest.json"
        )
        cls.sania = load(
            REPO / "project-onboarding/current-projects/sania/capability-manifest.json"
        )

    def test_current_project_manifests_route_on_verified_msi_capabilities(self):
        engineering = erc.evaluate(self.engineering, self.inventory)
        self.assertTrue(engineering["ok"], engineering)
        self.assertEqual(
            engineering["jobs"][0]["eligible_runners"], ["msi-wsl-engineering-system"]
        )

        sania = erc.evaluate(self.sania, self.inventory)
        self.assertTrue(sania["ok"], sania)
        self.assertEqual(
            sania["jobs"][0]["eligible_runners"], ["msi-wsl-sania-elevator-platform"]
        )

    def test_unverified_heavy_capabilities_are_reported_as_gaps(self):
        otragh = erc.evaluate(self.otragh, self.inventory)
        self.assertFalse(otragh["ok"])
        jobs = {item["name"]: item for item in otragh["jobs"]}
        self.assertEqual(jobs["frontend-quality"]["eligible_runners"], ["msi-wsl-otragh"])
        self.assertEqual(jobs["backend-quality"]["eligible_count"], 0)

        dama = erc.evaluate(self.dama, self.inventory)
        self.assertFalse(dama["ok"])
        dama_jobs = {item["name"]: item for item in dama["jobs"]}
        self.assertEqual(
            dama_jobs["docs-quality"]["eligible_runners"],
            ["msi-wsl-hossein-mahdavi-services"],
        )
        self.assertEqual(dama_jobs["browser-quality"]["eligible_count"], 0)
        self.assertEqual(dama_jobs["backend-quality"]["eligible_count"], 0)

    def test_shared_labels_allow_failover_between_msi_and_simulated_mac(self):
        inventory = copy.deepcopy(self.inventory)
        inventory["runners"].append(
            {
                "name": "simulated-mac-engineering-system",
                "id": 999,
                "status": "online",
                "busy": False,
                "repositories": ["telar-lab/engineering-system"],
                "labels": ["self-hosted", "linux-ci", "engineering-system", "mac"],
                "capabilities": ["linux", "git", "python3", "jq", "curl"],
                "resources": {"cpu": 4, "memory_mb": 8192, "storage_gb": 100},
            }
        )
        result = erc.evaluate(self.engineering, inventory)
        self.assertTrue(result["ok"])
        self.assertEqual(
            result["jobs"][0]["eligible_runners"],
            ["msi-wsl-engineering-system", "simulated-mac-engineering-system"],
        )

    def test_offline_mac_runner_is_not_eligible(self):
        inventory = copy.deepcopy(self.inventory)
        inventory["runners"].append(
            {
                "name": "offline-mac-engineering-system",
                "id": 998,
                "status": "offline",
                "busy": False,
                "repositories": ["telar-lab/engineering-system"],
                "labels": ["self-hosted", "linux-ci", "engineering-system", "mac"],
                "capabilities": ["linux", "git", "python3", "jq", "curl"],
                "resources": {"cpu": 4, "memory_mb": 8192, "storage_gb": 100},
            }
        )
        result = erc.evaluate(self.engineering, inventory)
        self.assertEqual(
            result["jobs"][0]["eligible_runners"], ["msi-wsl-engineering-system"]
        )

    def test_forbidden_labels_and_secret_boundaries_are_rejected(self):
        hosted = copy.deepcopy(self.engineering)
        hosted["jobs"][0]["runs_on_labels"] = ["ubuntu-latest"]
        with self.assertRaises(erc.ValidationError):
            erc.validate_manifest(hosted)

        device = copy.deepcopy(self.engineering)
        device["jobs"][0]["runs_on_labels"] = [
            "self-hosted",
            "linux-ci",
            "engineering-system",
            "msi",
        ]
        with self.assertRaises(erc.ValidationError):
            erc.validate_manifest(device)

        secret = copy.deepcopy(self.engineering)
        secret["jobs"][0]["secrets"] = ["TOKEN"]
        with self.assertRaises(erc.ValidationError):
            erc.validate_manifest(secret)

        secret["jobs"][0]["trusted_ref_only"] = True
        with self.assertRaises(erc.ValidationError):
            erc.validate_manifest(secret)
        secret["jobs"][0]["pull_request_enabled"] = False
        erc.validate_manifest(secret)

    def test_cli_returns_nonzero_when_no_runner_satisfies_a_job(self):
        proc = subprocess.run(
            [
                sys.executable,
                str(SCRIPTS / "evaluate_runner_capabilities.py"),
                "--manifest",
                str(REPO / "project-onboarding/current-projects/otragh/capability-manifest.json"),
                "--runners",
                str(REPO / "fixtures/runners/inventory-2026-12-23.json"),
            ],
            text=True,
            capture_output=True,
        )
        self.assertEqual(proc.returncode, 1, proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertFalse(payload["ok"])


if __name__ == "__main__":
    unittest.main()
