from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPTS = REPO / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

try:
    import resource_lock as rl  # noqa: E402
except ImportError:  # pragma: no cover - Windows lacks fcntl
    rl = None


@unittest.skipIf(rl is None, "Resource Lock requires POSIX fcntl.flock")
class ResourceLockTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="resource-lock-")
        self.state = Path(self.tmp.name) / "state"

    def tearDown(self):
        self.tmp.cleanup()

    def cli(self, *args, timeout=30):
        return subprocess.run(
            [sys.executable, str(SCRIPTS / "resource_lock.py"), *args],
            text=True,
            capture_output=True,
            timeout=timeout,
        )

    def wait_for_file(self, path: Path, limit=10.0):
        deadline = time.monotonic() + limit
        while time.monotonic() < deadline:
            if path.exists():
                return True
            time.sleep(0.05)
        return False

    def test_lock_name_validation(self):
        rl.validate_lock_name("mysql-heavy")
        rl.validate_lock_name("a1")
        for bad in ("", "a", "UPPER", "../escape", "bad name", "x/y"):
            with self.assertRaises(ValueError, msg=bad):
                rl.validate_lock_name(bad)

    def test_run_sets_env_propagates_exit_code_and_releases(self):
        script = (
            "import json, os, sys; "
            "print(json.dumps({'lock': os.environ.get('TELAR_RESOURCE_LOCK'), "
            "'held': os.environ.get('TELAR_RESOURCE_LOCK_HELD')})); "
            "sys.exit(int(os.environ.get('EXPECT_EXIT', '0')))"
        )
        env = dict(os.environ)
        env["EXPECT_EXIT"] = "7"
        proc = subprocess.run(
            [
                sys.executable,
                str(SCRIPTS / "resource_lock.py"),
                "run",
                "--lock",
                "demo-lock",
                "--state-dir",
                str(self.state),
                "--timeout",
                "1",
                "--",
                sys.executable,
                "-c",
                script,
            ],
            text=True,
            capture_output=True,
            env=env,
            timeout=30,
        )
        self.assertEqual(proc.returncode, 7, proc.stderr)
        line = json.loads(proc.stdout.strip().splitlines()[-1])
        self.assertEqual(line, {"lock": "demo-lock", "held": "1"})

        metadata = json.loads(
            (self.state / "demo-lock.lock").read_text(encoding="utf-8")
        )
        self.assertEqual(metadata["lock"], "demo-lock")
        self.assertEqual(metadata["status"], "released")
        self.assertIn("pid", metadata)
        self.assertIn("hostname", metadata)
        self.assertIn("acquired_at_utc", metadata)
        self.assertIn("released_at_utc", metadata)

        status = self.cli("status", "--lock", "demo-lock", "--state-dir", str(self.state))
        self.assertEqual(status.returncode, 0, status.stderr)
        payload = json.loads(status.stdout)
        self.assertTrue(payload["present"])
        self.assertFalse(payload["locked"])

    def test_second_holder_times_out_with_75_while_first_runs(self):
        marker = Path(self.tmp.name) / "child-started"
        child_script = (
            "import pathlib, time; "
            f"pathlib.Path({str(marker)!r}).write_text('started', encoding='utf-8'); "
            "time.sleep(2.5)"
        )
        holder = subprocess.Popen(
            [
                sys.executable,
                str(SCRIPTS / "resource_lock.py"),
                "run",
                "--lock",
                "heavy-mysql",
                "--state-dir",
                str(self.state),
                "--timeout",
                "1",
                "--",
                sys.executable,
                "-c",
                child_script,
            ],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        self.assertTrue(self.wait_for_file(marker), "holder did not start child")

        contender = self.cli(
            "run",
            "--lock",
            "heavy-mysql",
            "--state-dir",
            str(self.state),
            "--timeout",
            "0.4",
            "--",
            sys.executable,
            "-c",
            "print('should-not-run')",
        )
        self.assertEqual(contender.returncode, rl.TIMEOUT_EXIT_CODE)
        self.assertIn("timed out", contender.stderr)
        self.assertNotIn("should-not-run", contender.stdout)

        status = self.cli("status", "--lock", "heavy-mysql", "--state-dir", str(self.state))
        payload = json.loads(status.stdout)
        self.assertTrue(payload["locked"])
        self.assertEqual(payload["metadata"]["status"], "active")
        self.assertEqual(payload["metadata"]["lock"], "heavy-mysql")

        holder.communicate(timeout=15)
        self.assertEqual(holder.returncode, 0)

        after = self.cli(
            "run",
            "--lock",
            "heavy-mysql",
            "--state-dir",
            str(self.state),
            "--timeout",
            "1",
            "--",
            sys.executable,
            "-c",
            "print('acquired-after-release')",
        )
        self.assertEqual(after.returncode, 0, after.stderr)
        self.assertIn("acquired-after-release", after.stdout)

    def test_kernel_releases_lock_when_holder_is_killed(self):
        marker = Path(self.tmp.name) / "crash-child-started"
        child_script = (
            "import pathlib, time; "
            f"pathlib.Path({str(marker)!r}).write_text('started', encoding='utf-8'); "
            "time.sleep(30)"
        )
        holder = subprocess.Popen(
            [
                sys.executable,
                str(SCRIPTS / "resource_lock.py"),
                "run",
                "--lock",
                "crash-lock",
                "--state-dir",
                str(self.state),
                "--timeout",
                "1",
                "--",
                sys.executable,
                "-c",
                child_script,
            ],
            text=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
        try:
            self.assertTrue(self.wait_for_file(marker), "holder did not start child")
            status = self.cli("status", "--lock", "crash-lock", "--state-dir", str(self.state))
            self.assertTrue(json.loads(status.stdout)["locked"])
        finally:
            # Kill the whole session so the sleeper does not keep running.
            import signal

            os.killpg(holder.pid, signal.SIGKILL)
            holder.wait(timeout=10)

        deadline = time.monotonic() + 5
        released = False
        while time.monotonic() < deadline:
            status = self.cli("status", "--lock", "crash-lock", "--state-dir", str(self.state))
            if not json.loads(status.stdout)["locked"]:
                released = True
                break
            time.sleep(0.1)
        self.assertTrue(released, "lock remained held after holder was killed")

        after = self.cli(
            "run",
            "--lock",
            "crash-lock",
            "--state-dir",
            str(self.state),
            "--timeout",
            "1",
            "--",
            sys.executable,
            "-c",
            "print('acquired-after-crash')",
        )
        self.assertEqual(after.returncode, 0, after.stderr)
        self.assertIn("acquired-after-crash", after.stdout)

    def test_metadata_does_not_store_command_arguments(self):
        sentinel = "argument-sentinel-must-not-be-written"
        proc = self.cli(
            "run",
            "--lock",
            "privacy-lock",
            "--state-dir",
            str(self.state),
            "--timeout",
            "1",
            "--",
            sys.executable,
            "-c",
            "print('ok')",
            sentinel,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        raw = (self.state / "privacy-lock.lock").read_text(encoding="utf-8")
        self.assertNotIn(sentinel, raw)
        metadata = json.loads(raw)
        self.assertEqual(
            set(metadata),
            {
                "lock",
                "status",
                "pid",
                "hostname",
                "user",
                "acquired_at_utc",
                "released_at_utc",
            },
        )

    def test_invalid_lock_name_and_missing_command_exit_2(self):
        bad = self.cli(
            "run", "--lock", "../bad", "--state-dir", str(self.state), "--", "true"
        )
        self.assertEqual(bad.returncode, 2)
        missing = self.cli(
            "run", "--lock", "ok-lock", "--state-dir", str(self.state), "--timeout", "1"
        )
        self.assertEqual(missing.returncode, 2)

    def test_command_not_found_exits_127(self):
        proc = self.cli(
            "run",
            "--lock",
            "missing-cmd",
            "--state-dir",
            str(self.state),
            "--timeout",
            "1",
            "--",
            "definitely-not-a-command-xyz",
        )
        self.assertEqual(proc.returncode, 127)
        self.assertIn("command not found", proc.stderr)

    def test_status_lists_locks_and_rejects_bad_single_name(self):
        ok = self.cli(
            "run",
            "--lock",
            "list-lock",
            "--state-dir",
            str(self.state),
            "--timeout",
            "1",
            "--",
            sys.executable,
            "-c",
            "pass",
        )
        self.assertEqual(ok.returncode, 0, ok.stderr)
        listing = self.cli("status", "--state-dir", str(self.state))
        payload = json.loads(listing.stdout)
        self.assertEqual(payload["count"], 1)
        self.assertEqual(payload["locks"][0]["lock"], "list-lock")
        bad = self.cli("status", "--lock", "BAD NAME", "--state-dir", str(self.state))
        self.assertNotEqual(bad.returncode, 0)


if __name__ == "__main__":
    unittest.main()
