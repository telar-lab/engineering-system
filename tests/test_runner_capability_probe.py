from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPTS = REPO / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))
import runner_capability_probe as probe  # noqa: E402


class RunnerCapabilityProbeTests(unittest.TestCase):
    def test_tail_collapses_whitespace_and_bounds_output(self):
        self.assertEqual(probe.tail("a\n b\tc"), "a b c")
        self.assertEqual(len(probe.tail("x" * 100, limit=10)), 10)

    def test_probe_tool_reports_missing_without_raising(self):
        result = probe.probe_tool(
            "definitely-not-a-tool",
            ["definitely-not-a-tool-xyz", "--version"],
            r"(\d+\.\d+\.\d+)",
            {"PATH": os.environ.get("PATH", "")},
        )
        self.assertFalse(result["available"])
        self.assertEqual(result["status"], "missing")
        self.assertIsNone(result["version"])

    def test_probe_tool_reads_real_version(self):
        result = probe.probe_tool(
            "python3",
            [sys.executable, "--version"],
            r"Python (\d+\.\d+\.\d+)",
            dict(os.environ),
        )
        self.assertTrue(result["available"])
        self.assertEqual(result["status"], "usable")
        self.assertRegex(result["version"] or "", r"^\d+\.\d+\.\d+")

    def test_collect_probe_is_read_only_and_never_prints_environment(self):
        env = dict(os.environ)
        sentinel = "sentinel-value-must-not-appear-123"
        env["TELAR_PROBE_DOCKER_TIMEOUT"] = "2"
        env["RUNNER_NAME"] = "probe-test-runner"
        env["GITHUB_REPOSITORY"] = "telar-lab/example"
        env["TELAR_TEST_FAKE_SECRET"] = sentinel
        payload = probe.collect_probe(env=env, cwd=Path.cwd())
        self.assertEqual(payload["schema_version"], probe.SCHEMA_VERSION)
        self.assertEqual(payload["probe_mode"], "read-only")
        self.assertFalse(payload["safety"]["installs_or_modifies"])
        self.assertFalse(payload["safety"]["reads_secrets"])
        self.assertFalse(payload["safety"]["starts_or_stops_containers"])
        self.assertEqual(payload["identity"]["runner_name"], "probe-test-runner")
        self.assertEqual(payload["identity"]["github"]["repository"], "telar-lab/example")
        self.assertIn("tools", payload)
        for name in ("git", "python3", "node", "npm", "php", "composer", "docker", "flock"):
            self.assertIn(name, payload["tools"])
            self.assertIn("status", payload["tools"][name])
        self.assertIn("docker", payload)
        self.assertIn("mysql_native", payload)
        self.assertIn("playwright", payload)
        self.assertIn("node_arithmetic", payload["functional"])
        self.assertIn("php", payload["functional"])
        dumped = json.dumps(payload)
        self.assertNotIn(sentinel, dumped)
        self.assertNotIn("TELAR_TEST_FAKE_SECRET", dumped)

    def test_cli_writes_json_output(self):
        with tempfile.TemporaryDirectory(prefix="probe-cli-") as tmp:
            output = Path(tmp) / "probe.json"
            env = dict(os.environ)
            env["RUNNER_NAME"] = "probe-cli-runner"
            env["TELAR_PROBE_DOCKER_TIMEOUT"] = "2"
            proc = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS / "runner_capability_probe.py"),
                    "--output",
                    str(output),
                ],
                text=True,
                capture_output=True,
                env=env,
                timeout=120,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertTrue(output.exists())
            payload = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(payload["identity"]["runner_name"], "probe-cli-runner")
            self.assertFalse(payload["safety"]["installs_or_modifies"])


if __name__ == "__main__":
    unittest.main()
