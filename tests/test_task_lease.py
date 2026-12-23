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
LEASE_SCRIPT = REPO / "scripts" / "task_lease.py"
WORKER_CODE = """
import os, subprocess, sys, time
ready, go = sys.argv[1], sys.argv[2]
script = sys.argv[3]
args = sys.argv[4:]
with open(ready, "w", encoding="utf-8") as handle:
    handle.write("ready")
deadline = time.time() + 15
while not os.path.exists(go):
    if time.time() > deadline:
        sys.exit(99)
    time.sleep(0.01)
result = subprocess.run([sys.executable, script, *args], text=True, capture_output=True)
sys.stdout.write(result.stdout)
sys.stderr.write(result.stderr)
sys.exit(result.returncode)
"""


class TaskLeaseTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="lease-test-")
        self.root = Path(self.tmp.name)
        self.remote_dir = self.root / "remote.git"
        subprocess.run(
            ["git", "init", "--bare", "--quiet", str(self.remote_dir)],
            check=True,
            capture_output=True,
            text=True,
        )
        self.remote = self.remote_dir.as_uri()
        self.key = "otragh--issue-295"

    def tearDown(self):
        self.tmp.cleanup()

    def claim_args(self, agent="agent-a", device="msi", ttl=60, key=None):
        return [
            "claim",
            "--remote",
            self.remote,
            "--task-key",
            key or self.key,
            "--repository",
            "telar-lab/otragh",
            "--task-id",
            "issue-295",
            "--branch",
            "security/remediate-composer-advisories",
            "--owner-device",
            device,
            "--agent-id",
            agent,
            "--session-id",
            f"session-{agent}",
            "--ttl-seconds",
            str(ttl),
        ]

    def run_cli(self, args, env=None):
        merged = os.environ.copy()
        merged.pop("TASK_LEASE_TOKEN", None)
        if env:
            merged.update(env)
        proc = subprocess.run(
            [sys.executable, str(LEASE_SCRIPT), *args],
            text=True,
            capture_output=True,
            encoding="utf-8",
            env=merged,
        )
        return proc

    def parse(self, proc):
        return json.loads(proc.stdout or proc.stderr)

    def spawn_simultaneous_claim(self, agent, ready, go, ttl=60):
        args = self.claim_args(agent=agent, ttl=ttl)
        cmd = [
            sys.executable,
            "-c",
            WORKER_CODE,
            str(ready),
            str(go),
            str(LEASE_SCRIPT),
            *args,
        ]
        env = os.environ.copy()
        env.pop("TASK_LEASE_TOKEN", None)
        return subprocess.Popen(
            cmd,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            encoding="utf-8",
            env=env,
        )

    def test_two_independent_processes_race_for_same_task(self):
        go = self.root / "go"
        ready_a = self.root / "ready-a"
        ready_b = self.root / "ready-b"
        proc_a = self.spawn_simultaneous_claim("agent-a", ready_a, go)
        proc_b = self.spawn_simultaneous_claim("agent-b", ready_b, go)

        deadline = time.time() + 10
        while not (ready_a.exists() and ready_b.exists()):
            if time.time() > deadline:
                self.fail("workers did not reach the start barrier")
            time.sleep(0.01)
        go.write_text("go", encoding="utf-8")

        out_a, err_a = proc_a.communicate(timeout=30)
        out_b, err_b = proc_b.communicate(timeout=30)
        outcomes = [
            (proc_a.returncode, out_a, err_a),
            (proc_b.returncode, out_b, err_b),
        ]
        return_codes = sorted(item[0] for item in outcomes)
        self.assertEqual(return_codes, [0, 10], outcomes)

        winner = next(item for item in outcomes if item[0] == 0)
        winner_payload = json.loads(winner[1])
        self.assertTrue(winner_payload["ok"])
        self.assertEqual(winner_payload["ref"], f"refs/heads/task-leases/{self.key}")
        token = winner_payload["fencing_token"]
        winner_agent = winner_payload["state"]["agent_id"]

        status = self.parse(self.run_cli(["status", "--remote", self.remote, "--task-key", self.key]))
        self.assertTrue(status["present"])
        self.assertEqual(status["state"]["agent_id"], winner_agent)
        self.assertEqual(status["state"]["status"], "active")
        self.assertEqual(status["state"]["lease_generation"], 1)
        self.assertNotIn("token_hash", status["state"])

        # A wrong token cannot heartbeat or release.
        wrong = self.run_cli(
            ["heartbeat", "--remote", self.remote, "--task-key", self.key],
            env={"TASK_LEASE_TOKEN": "wrong-token"},
        )
        self.assertEqual(wrong.returncode, 10, wrong.stderr)

        heartbeat = self.run_cli(
            ["heartbeat", "--remote", self.remote, "--task-key", self.key, "--ttl-seconds", "90"],
            env={"TASK_LEASE_TOKEN": token},
        )
        self.assertEqual(heartbeat.returncode, 0, heartbeat.stderr)
        hb_payload = json.loads(heartbeat.stdout)
        self.assertEqual(hb_payload["state"]["revision"], 2)
        self.assertEqual(hb_payload["state"]["ttl_seconds"], 90)

        wrong_release = self.run_cli(
            [
                "release",
                "--remote",
                self.remote,
                "--task-key",
                self.key,
                "--reason",
                "wrong holder",
            ],
            env={"TASK_LEASE_TOKEN": "wrong-token"},
        )
        self.assertEqual(wrong_release.returncode, 10, wrong_release.stderr)

        release = self.run_cli(
            [
                "release",
                "--remote",
                self.remote,
                "--task-key",
                self.key,
                "--reason",
                "handoff complete",
            ],
            env={"TASK_LEASE_TOKEN": token},
        )
        self.assertEqual(release.returncode, 0, release.stderr)
        released = json.loads(release.stdout)
        self.assertEqual(released["state"]["status"], "released")
        self.assertEqual(released["state"]["release_reason"], "handoff complete")

        # An old holder cannot act after release; a new holder can reacquire.
        stale = self.run_cli(
            ["heartbeat", "--remote", self.remote, "--task-key", self.key],
            env={"TASK_LEASE_TOKEN": token},
        )
        self.assertEqual(stale.returncode, 10, stale.stderr)

        reacquire = self.run_cli(self.claim_args(agent="agent-c", device="mac-vm"))
        self.assertEqual(reacquire.returncode, 0, reacquire.stderr)
        re_payload = json.loads(reacquire.stdout)
        self.assertEqual(re_payload["state"]["lease_generation"], 2)
        self.assertEqual(re_payload["state"]["previous_holder"]["agent_id"], winner_agent)
        self.assertEqual(re_payload["state"]["status"], "active")

        old_token = self.run_cli(
            [
                "release",
                "--remote",
                self.remote,
                "--task-key",
                self.key,
                "--reason",
                "stale release attempt",
            ],
            env={"TASK_LEASE_TOKEN": token},
        )
        self.assertEqual(old_token.returncode, 10, old_token.stderr)

        new_token = re_payload["fencing_token"]
        final_release = self.run_cli(
            ["release", "--remote", self.remote, "--task-key", self.key, "--reason", "done"],
            env={"TASK_LEASE_TOKEN": new_token},
        )
        self.assertEqual(final_release.returncode, 0, final_release.stderr)

        # The lease branch is an append-only audit log of every accepted transition.
        audit = self.root / "audit"
        subprocess.run(["git", "init", "--bare", "--quiet", str(audit)], check=True)
        ref = f"refs/heads/task-leases/{self.key}"
        subprocess.run(
            ["git", "fetch", "--quiet", self.remote, f"+{ref}:refs/heads/audit"],
            cwd=audit,
            check=True,
        )
        log = subprocess.run(
            ["git", "log", "--format=%s", "refs/heads/audit"],
            cwd=audit,
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip().splitlines()
        self.assertEqual(len(log), 5, log)
        self.assertTrue(any(line.startswith("lease: release") for line in log))

    def test_expired_lease_can_be_taken_over_and_old_holder_is_fenced(self):
        first = self.run_cli(self.claim_args(agent="agent-old", ttl=1))
        self.assertEqual(first.returncode, 0, first.stderr)
        first_payload = json.loads(first.stdout)
        old_token = first_payload["fencing_token"]
        time.sleep(1.3)

        second = self.run_cli(self.claim_args(agent="agent-new", device="mac-vm", ttl=30))
        self.assertEqual(second.returncode, 0, second.stderr)
        second_payload = json.loads(second.stdout)
        self.assertEqual(second_payload["action"], "takeover-expired-lease")
        self.assertEqual(second_payload["state"]["agent_id"], "agent-new")
        self.assertEqual(second_payload["state"]["previous_holder"]["agent_id"], "agent-old")

        old_heartbeat = self.run_cli(
            ["heartbeat", "--remote", self.remote, "--task-key", self.key],
            env={"TASK_LEASE_TOKEN": old_token},
        )
        self.assertEqual(old_heartbeat.returncode, 10, old_heartbeat.stderr)
        old_release = self.run_cli(
            ["release", "--remote", self.remote, "--task-key", self.key, "--reason", "stale"],
            env={"TASK_LEASE_TOKEN": old_token},
        )
        self.assertEqual(old_release.returncode, 10, old_release.stderr)

        new_release = self.run_cli(
            ["release", "--remote", self.remote, "--task-key", self.key, "--reason", "done"],
            env={"TASK_LEASE_TOKEN": second_payload["fencing_token"]},
        )
        self.assertEqual(new_release.returncode, 0, new_release.stderr)

    def test_active_lease_rejects_second_claim_and_invalid_keys(self):
        first = self.run_cli(self.claim_args())
        self.assertEqual(first.returncode, 0, first.stderr)
        second = self.run_cli(self.claim_args(agent="agent-b"))
        self.assertEqual(second.returncode, 10, second.stdout + second.stderr)
        bad_key = self.run_cli(self.claim_args(agent="agent-c", key="Bad Key/with spaces"))
        self.assertEqual(bad_key.returncode, 2, bad_key.stdout + bad_key.stderr)

    def test_list_reports_lease_refs(self):
        claim = self.run_cli(self.claim_args())
        self.assertEqual(claim.returncode, 0, claim.stderr)
        listed = self.run_cli(["list", "--remote", self.remote])
        self.assertEqual(listed.returncode, 0, listed.stderr)
        payload = json.loads(listed.stdout)
        self.assertEqual(payload["count"], 1)
        self.assertEqual(payload["leases"][0]["task_key"], self.key)


if __name__ == "__main__":
    unittest.main()
