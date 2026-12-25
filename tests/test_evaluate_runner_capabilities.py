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
import evaluate_runner_capabilities as erc  # noqa: E402


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def runner_by_name(inventory: dict, name: str) -> dict:
    for runner in inventory["runners"]:
        if runner["name"] == name:
            return runner
    raise KeyError(name)


class RunnerCapabilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inventory = load(REPO / "fixtures/runners/inventory-2026-12-25.json")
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

    def test_engineering_system_routes_to_online_msi_runner(self):
        result = erc.evaluate(self.engineering, self.inventory)
        self.assertTrue(result["ok"], result)
        self.assertEqual(
            result["jobs"][0]["eligible_runners"], ["msi-wsl-engineering-system"]
        )
        self.assertEqual(result["jobs"][0]["online_label_matching_runners"], 1)

    def test_sania_runner_offline_at_snapshot_is_not_eligible(self):
        result = erc.evaluate(self.sania, self.inventory)
        self.assertFalse(result["ok"])
        self.assertEqual(result["jobs"][0]["eligible_runners"], [])
        self.assertEqual(result["jobs"][0]["online_label_matching_runners"], 0)

    def test_sania_simulated_online_routes_on_shared_labels(self):
        inventory = copy.deepcopy(self.inventory)
        runner_by_name(inventory, "msi-wsl-sania-elevator-platform")["status"] = "online"
        result = erc.evaluate(self.sania, inventory)
        self.assertTrue(result["ok"], result)
        self.assertEqual(
            result["jobs"][0]["eligible_runners"],
            ["msi-wsl-sania-elevator-platform"],
        )

    def test_otragh_full_quality_routes_to_msi_and_blocks_staging_release(self):
        result = erc.evaluate(self.otragh, self.inventory)
        self.assertFalse(result["ok"])
        jobs = {item["name"]: item for item in result["jobs"]}
        self.assertEqual(jobs["backend-quality"]["eligible_runners"], ["msi-wsl-otragh"])
        self.assertEqual(jobs["staging-release"]["eligible_count"], 0)
        self.assertIn("missing_capabilities", jobs["staging-release"]["blocking_gaps"][0])
        self.assertIn(
            "staging-release-authorized",
            jobs["staging-release"]["blocking_gaps"][0]["missing_capabilities"],
        )

    def test_otragh_mac_failover_requires_online_status_and_evidence(self):
        inventory = copy.deepcopy(self.inventory)
        mac = runner_by_name(inventory, "telar-private-ci-otragh")
        self.assertEqual(mac["status"], "offline")
        # Offline Mac is not eligible even though it has capability evidence.
        offline = erc.evaluate(self.otragh, inventory)
        self.assertEqual(
            {j["name"]: j for j in offline["jobs"]}["backend-quality"]["eligible_runners"],
            ["msi-wsl-otragh"],
        )

        mac["status"] = "online"
        online = erc.evaluate(self.otragh, inventory)
        backend = {j["name"]: j for j in online["jobs"]}["backend-quality"]
        self.assertEqual(
            backend["eligible_runners"], ["msi-wsl-otragh", "telar-private-ci-otragh"]
        )

        # Removing real capability evidence makes the Mac runner ineligible.
        mac["capability_evidence"]["docker-rootless"] = ""
        gapped = erc.evaluate(self.otragh, inventory)
        backend = {j["name"]: j for j in gapped["jobs"]}["backend-quality"]
        self.assertEqual(backend["eligible_runners"], ["msi-wsl-otragh"])
        self.assertTrue(
            any(
                gap.get("missing_capability_evidence") == ["docker-rootless"]
                for gap in backend["evidence_gaps"]
            ),
            backend,
        )

        # Removing architecture evidence also blocks architecture-labeled routing.
        mac["capability_evidence"]["docker-rootless"] = "Run 51594451736 SUCCESS"
        mac["architecture_evidence"] = ""
        arch_gapped = erc.evaluate(self.otragh, inventory)
        backend = {j["name"]: j for j in arch_gapped["jobs"]}["backend-quality"]
        self.assertEqual(backend["eligible_runners"], ["msi-wsl-otragh"])
        self.assertTrue(
            any(gap.get("missing_architecture_evidence") for gap in backend["evidence_gaps"])
        )

    def test_generic_docker_requirement_accepts_rootless_with_evidence(self):
        runner = runner_by_name(copy.deepcopy(self.inventory), "telar-private-ci-otragh")
        self.assertNotIn("docker", runner["capabilities"])
        self.assertIn("docker-rootless", runner["capabilities"])
        self.assertIsNotNone(erc.matched_capability("docker", set(runner["capabilities"])))
        self.assertIsNone(erc.matched_capability("docker-rootful", set(runner["capabilities"])))
        self.assertEqual(
            erc.EVIDENCE_REQUIRED_CAPABILITIES & {"docker", "docker-rootless", "mysql"},
            {"docker", "docker-rootless", "mysql"},
        )

    def test_dama_gaps_are_reported_for_unproven_capabilities(self):
        result = erc.evaluate(self.dama, self.inventory)
        self.assertFalse(result["ok"])
        jobs = {item["name"]: item for item in result["jobs"]}
        self.assertEqual(
            jobs["docs-quality"]["eligible_runners"],
            ["msi-wsl-hossein-mahdavi-services"],
        )
        self.assertEqual(jobs["web-quality"]["eligible_count"], 0)
        web_gap = jobs["web-quality"]["blocking_gaps"][0]
        self.assertEqual(web_gap["missing_capability_evidence"], ["node", "npm"])
        self.assertEqual(jobs["browser-quality"]["eligible_count"], 0)
        self.assertEqual(jobs["backend-quality"]["eligible_count"], 0)
        self.assertIn(
            "php", jobs["backend-quality"]["blocking_gaps"][0]["missing_capabilities"]
        )
        self.assertEqual(jobs["production-release"]["eligible_count"], 0)

    def test_dama_mac_runner_has_no_capability_evidence(self):
        inventory = copy.deepcopy(self.inventory)
        mac = runner_by_name(inventory, "telar-private-ci-dama")
        mac["status"] = "online"
        result = erc.evaluate(self.dama, inventory)
        jobs = {item["name"]: item for item in result["jobs"]}
        self.assertEqual(
            jobs["docs-quality"]["eligible_runners"],
            ["msi-wsl-hossein-mahdavi-services"],
        )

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

    def test_required_resources_are_enforced(self):
        inventory = copy.deepcopy(self.inventory)
        runner_by_name(inventory, "msi-wsl-engineering-system")["resources"]["memory_mb"] = 1024
        result = erc.evaluate(self.engineering, inventory)
        self.assertFalse(result["ok"])
        self.assertEqual(
            result["jobs"][0]["blocking_gaps"],
            [{"runner": "msi-wsl-engineering-system", "resource_shortfall": ["memory_mb"]}],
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

    def test_architecture_labels_require_evidence_and_linux_platform(self):
        arch = copy.deepcopy(self.engineering)
        arch["jobs"][0]["runs_on_labels"] = [
            "self-hosted",
            "Linux",
            "X64",
            "engineering-system",
        ]
        with self.assertRaises(erc.ValidationError):
            erc.validate_manifest(arch)
        arch["jobs"][0]["architecture_evidence"] = "Run 1 identity: x86_64 kernel 6.x"
        erc.validate_manifest(arch)

        arch_with_missing_linux = copy.deepcopy(arch)
        arch_with_missing_linux["jobs"][0]["runs_on_labels"] = [
            "self-hosted",
            "X64",
            "engineering-system",
        ]
        with self.assertRaises(erc.ValidationError):
            erc.validate_manifest(arch_with_missing_linux)

        arch_with_linux_ci = copy.deepcopy(arch)
        arch_with_linux_ci["jobs"][0]["runs_on_labels"] = [
            "self-hosted",
            "linux-ci",
            "Linux",
            "X64",
            "engineering-system",
        ]
        erc.validate_manifest(arch_with_linux_ci)

    def test_cli_returns_expected_exit_codes(self):
        proc = subprocess.run(
            [
                sys.executable,
                str(SCRIPTS / "evaluate_runner_capabilities.py"),
                "--manifest",
                str(REPO / "project-onboarding/current-projects/otragh/capability-manifest.json"),
                "--runners",
                str(REPO / "fixtures/runners/inventory-2026-12-25.json"),
            ],
            text=True,
            capture_output=True,
        )
        self.assertEqual(proc.returncode, 1, proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertFalse(payload["ok"])

        bad = copy.deepcopy(self.engineering)
        bad["jobs"][0]["runs_on_labels"] = ["self-hosted", "Linux", "X64", "engineering-system"]
        with tempfile.TemporaryDirectory(prefix="eval-cli-") as tmp:
            path = Path(tmp) / "bad.json"
            path.write_text(json.dumps(bad), encoding="utf-8")
            proc = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS / "evaluate_runner_capabilities.py"),
                    "--manifest",
                    str(path),
                    "--runners",
                    str(REPO / "fixtures/runners/inventory-2026-12-25.json"),
                ],
                text=True,
                capture_output=True,
            )
        self.assertEqual(proc.returncode, 2, proc.stderr)
        self.assertFalse(json.loads(proc.stdout)["ok"])


if __name__ == "__main__":
    unittest.main()
