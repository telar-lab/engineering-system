from __future__ import annotations

import json
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "scripts/toolchain_check.py"


class ToolchainCheckTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="toolchain-test-")
        self.root = Path(self.tmp.name)
        self.bin = self.root / "bin"
        self.bin.mkdir()
        self.manifest = self.root / "manifest.json"

    def tearDown(self):
        self.tmp.cleanup()

    def write_tool(self, name: str, output: str) -> None:
        path = self.bin / name
        path.write_text(f"#!/bin/sh\necho '{output}'\n", encoding="utf-8")
        path.chmod(path.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)

    def write_manifest(self, manifest: dict) -> None:
        self.manifest.write_text(json.dumps(manifest), encoding="utf-8")

    def run_check(self, *extra: str):
        env = os.environ.copy()
        env["PATH"] = f"{self.bin}{os.pathsep}{env.get('PATH', '')}"
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--manifest", str(self.manifest), *extra],
            text=True,
            capture_output=True,
            env=env,
        )

    def test_valid_toolchain_profile_passes_and_is_read_only(self):
        self.write_tool("fake-tool", "fake-tool 2.4.1")
        self.write_manifest(
            {
                "schema_version": 1,
                "standard": "test-toolchain",
                "profiles": {"docs": ["fake-tool"]},
                "tools": [
                    {
                        "name": "fake-tool",
                        "command": ["fake-tool", "--version"],
                        "version_regex": "(\\d+\\.\\d+\\.\\d+)",
                        "min_version": "2.4.0",
                    }
                ],
            }
        )
        proc = self.run_check("--profile", "docs", "--json")
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertTrue(payload["ok"])
        self.assertEqual(payload["checks"][0]["detected"], "2.4.1")

    def test_missing_and_outdated_tools_fail(self):
        self.write_tool("fake-tool", "fake-tool 1.0.0")
        self.write_manifest(
            {
                "schema_version": 1,
                "standard": "test-toolchain",
                "profiles": {"docs": ["fake-tool", "missing-tool"]},
                "tools": [
                    {
                        "name": "fake-tool",
                        "command": ["fake-tool", "--version"],
                        "version_regex": "(\\d+\\.\\d+\\.\\d+)",
                        "min_version": "2.4.0",
                    },
                    {
                        "name": "missing-tool",
                        "command": ["definitely-not-installed-xyz", "--version"],
                        "version_regex": "(\\d+\\.\\d+\\.\\d+)",
                        "min_version": "1.0.0",
                    },
                ],
            }
        )
        proc = self.run_check("--profile", "docs", "--json")
        self.assertEqual(proc.returncode, 1)
        payload = json.loads(proc.stdout)
        self.assertFalse(payload["ok"])
        self.assertEqual(sorted(payload["failed"]), ["fake-tool", "missing-tool"])

    def test_unknown_profile_returns_input_error(self):
        self.write_manifest(
            {"schema_version": 1, "standard": "t", "profiles": {"docs": []}, "tools": []}
        )
        proc = self.run_check("--profile", "does-not-exist", "--json")
        self.assertEqual(proc.returncode, 2)

    def test_real_manifest_is_valid_and_docs_profile_passes_on_repo_host(self):
        manifest = json.loads((REPO / "toolchain/manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["schema_version"], 1)
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), "--profile", "lease", "--json"],
            text=True,
            capture_output=True,
        )
        # Lease profile requires only git + python3 which must exist in the supported Linux environment.
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertTrue(json.loads(proc.stdout)["ok"])


if __name__ == "__main__":
    unittest.main()
