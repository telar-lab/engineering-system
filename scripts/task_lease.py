#!/usr/bin/env python3
"""Atomic, auditable task leases stored as Git refs.

Design
------
Each task lease lives on its own branch under ``refs/heads/task-leases/<key>``.
Every state (claim, heartbeat, release) is an append-only commit containing
``lease.json``.  A claim creates the ref only if it does not exist; updates use
``git push --force-with-lease=<ref>:<expected-sha>`` (compare-and-swap).  When
two processes race, exactly one push updates the ref and every other process
gets a non-fast-forward/stale-info rejection from the Git server.

The lease token is a fencing token.  Only its SHA-256 digest is stored in the
lease commit; the token itself is shown once at claim time and must be kept
outside the repository (for example in an environment variable or a 0600 file).

No third-party Python packages are required.  Authentication is delegated to
the local Git/gh credential helper; no credential is read, logged or stored by
this script.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import secrets
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

REF_PREFIX = "refs/heads/task-leases/"
STATE_FILE = "lease.json"
TASK_KEY_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{1,100}$")
MAX_TTL_SECONDS = 86400


class LeaseError(Exception):
    exit_code = 2


class LeaseInputError(LeaseError):
    exit_code = 2


class LeaseConflict(LeaseError):
    exit_code = 10


class LeaseTransportError(LeaseError):
    exit_code = 3


def utc_now() -> datetime:
    return datetime.now(timezone.utc).replace(microsecond=0)


def iso(value: datetime) -> str:
    return value.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_iso(value: str) -> datetime:
    return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


def token_digest(token: str) -> str:
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def validate_task_key(task_key: str) -> str:
    if not TASK_KEY_RE.fullmatch(task_key):
        raise LeaseInputError(
            "task-key must match ^[a-z0-9][a-z0-9._-]{1,100}$ "
            "(for example otragh--issue-295)"
        )
    return task_key


def lease_ref(task_key: str) -> str:
    return f"{REF_PREFIX}{validate_task_key(task_key)}"


def git_env() -> dict:
    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"
    return env


def run_git(args, cwd, *, input_text=None, check=True):
    proc = subprocess.run(
        ["git", *args],
        cwd=cwd,
        input=input_text,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        env=git_env(),
    )
    if check and proc.returncode != 0:
        detail = (proc.stderr or proc.stdout or "").strip()
        raise LeaseTransportError(f"git {' '.join(args[:3])} failed: {detail[-800:]}")
    return proc


def admin_identity(cwd: str) -> None:
    run_git(["config", "user.name", "Task Lease"], cwd)
    run_git(["config", "user.email", "task-lease@telar-lab.local"], cwd)


def remote_head(remote: str, ref: str, cwd: str) -> str | None:
    proc = run_git(["ls-remote", "--heads", remote, ref], cwd)
    line = next((row for row in proc.stdout.splitlines() if row.strip()), "")
    if not line:
        return None
    sha, found_ref = line.split("\t", 1)
    if found_ref.strip() != ref:
        return None
    return sha.strip()


def fetch_ref_state(remote: str, ref: str, expected_sha: str, cwd: str) -> dict:
    local_ref = "refs/lease/current"
    run_git(
        ["fetch", "--quiet", "--no-tags", remote, f"+{ref}:{local_ref}"],
        cwd,
    )
    actual = run_git(["rev-parse", local_ref], cwd).stdout.strip()
    if actual != expected_sha:
        raise LeaseConflict(
            f"lease ref moved while reading (expected {expected_sha[:12]}, got {actual[:12]}); retry"
        )
    raw = run_git(["show", f"{expected_sha}:{STATE_FILE}"], cwd).stdout
    try:
        state = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise LeaseTransportError(f"invalid lease state on {ref}: {exc}") from exc
    if state.get("schema_version") != 1:
        raise LeaseTransportError(f"unsupported lease schema: {state.get('schema_version')}")
    return state


def read_current(remote: str, ref: str, cwd: str):
    sha = remote_head(remote, ref, cwd)
    if sha is None:
        return None, None
    state = fetch_ref_state(remote, ref, sha, cwd)
    return sha, state


def build_commit(cwd: str, state: dict, parent: str | None, message: str) -> str:
    body = json.dumps(state, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    blob = run_git(["hash-object", "-w", "--stdin"], cwd, input_text=body).stdout.strip()
    tree_input = f"100644 blob {blob}\t{STATE_FILE}\n"
    tree = run_git(["mktree"], cwd, input_text=tree_input).stdout.strip()
    args = ["commit-tree", tree]
    if parent:
        args.extend(["-p", parent])
    args.extend(["-m", message])
    return run_git(args, cwd).stdout.strip()


def push_with_lease(cwd: str, remote: str, ref: str, commit: str, expected_parent: str | None) -> None:
    # An empty expected value requires that the ref does not exist.
    lease = f"--force-with-lease={ref}:{expected_parent or ''}"
    proc = run_git(
        ["push", "--porcelain", lease, remote, f"{commit}:{ref}"],
        cwd,
        check=False,
    )
    if proc.returncode == 0:
        return
    output = f"{proc.stdout}\n{proc.stderr}".lower()
    conflict_markers = (
        "stale info",
        "non-fast-forward",
        "fetch first",
        "already exists",
        "failed to push some refs",
        "[rejected]",
    )
    if any(marker in output for marker in conflict_markers):
        raise LeaseConflict(
            "atomic lease update rejected: another process changed the lease or claimed it first"
        )
    raise LeaseTransportError(f"git push failed: {(proc.stderr or proc.stdout).strip()[-800:]}")


def public_state(state: dict) -> dict:
    result = {key: value for key, value in state.items() if key != "token_hash"}
    if state.get("status") == "active":
        result["expired"] = parse_iso(state["expires_at"]) <= utc_now()
    else:
        result["expired"] = False
    return result


def convenient_files(cwd: str) -> None:
    # No files are created in the working repository; temp dirs are cleaned by caller.
    _ = cwd


def resolve_token(token_file: str | None) -> str:
    if token_file:
        try:
            token = Path(token_file).read_text(encoding="utf-8").strip()
        except OSError as exc:
            raise LeaseInputError(f"cannot read token file: {exc}") from exc
    else:
        token = os.environ.get("TASK_LEASE_TOKEN", "").strip()
    if not token:
        raise LeaseInputError(
            "lease token required: set TASK_LEASE_TOKEN or pass --token-file"
        )
    return token


def previous_holder(state: dict) -> dict:
    keys = (
        "owner_device",
        "agent_id",
        "session_id",
        "status",
        "started_at",
        "expires_at",
        "released_at",
        "release_reason",
        "revision",
        "lease_generation",
    )
    return {key: state.get(key) for key in keys}


def write_token(path: str, token: str) -> None:
    target = Path(path)
    target.write_text(token + "\n", encoding="utf-8")
    try:
        os.chmod(target, 0o600)
    except OSError:
        pass


def validate_ttl(ttl_seconds: int) -> int:
    if not 1 <= ttl_seconds <= MAX_TTL_SECONDS:
        raise LeaseInputError(f"ttl-seconds must be between 1 and {MAX_TTL_SECONDS}")
    return ttl_seconds


def command_claim(args) -> dict:
    ref = lease_ref(args.task_key)
    ttl = validate_ttl(args.ttl_seconds)
    for required in ("repository", "task_id", "branch", "owner_device", "agent_id", "session_id"):
        if not getattr(args, required).strip():
            raise LeaseInputError(f"--{required.replace('_', '-')} is required")
    token = secrets.token_hex(32)
    now = utc_now()
    expires = now + timedelta(seconds=ttl)
    with tempfile.TemporaryDirectory(prefix="task-lease-") as tmp:
        run_git(["init", "--bare", "--quiet"], tmp)
        admin_identity(tmp)
        parent, current = read_current(args.remote, ref, tmp)
        if current is not None:
            current_expired = (
                current.get("status") == "active"
                and parse_iso(current["expires_at"]) <= now
            )
            if current.get("status") == "active" and not current_expired:
                raise LeaseConflict(
                    "task is already leased by "
                    f"{current.get('owner_device')}/{current.get('agent_id')} "
                    f"until {current.get('expires_at')}"
                )
            action_reason = "takeover-expired-lease" if current_expired else "reacquire-released-lease"
        else:
            action_reason = "new-claim"
        state = {
            "schema_version": 1,
            "task_key": args.task_key,
            "repository": args.repository.strip(),
            "task_id": args.task_id.strip(),
            "branch": args.branch.strip(),
            "owner_device": args.owner_device.strip(),
            "agent_id": args.agent_id.strip(),
            "session_id": args.session_id.strip(),
            "status": "active",
            "started_at": iso(now),
            "last_heartbeat_at": iso(now),
            "expires_at": iso(expires),
            "ttl_seconds": ttl,
            "released_at": None,
            "release_reason": None,
            "revision": int(current.get("revision", 0)) + 1 if current else 1,
            "lease_generation": int(current.get("lease_generation", 0)) + 1 if current else 1,
            "claim_reason": args.reason or action_reason,
            "previous_holder": previous_holder(current) if current else None,
            "token_hash": token_digest(token),
        }
        commit = build_commit(
            tmp,
            state,
            parent,
            f"lease: claim {args.task_key} by {state['owner_device']}/{state['agent_id']}",
        )
        push_with_lease(tmp, args.remote, ref, commit, parent)
        if args.token_out:
            write_token(args.token_out, token)
        return {
            "ok": True,
            "action": action_reason,
            "ref": ref,
            "commit": commit,
            "fencing_token": token,
            "token_hash": state["token_hash"],
            "state": public_state(state),
        }


def load_for_update(args, ref: str, tmp: str):
    parent, state = read_current(args.remote, ref, tmp)
    if state is None:
        raise LeaseConflict(f"lease does not exist: {ref}")
    token = resolve_token(args.token_file)
    if state.get("status") != "active":
        raise LeaseConflict(f"lease is not active (status={state.get('status')})")
    if token_digest(token) != state.get("token_hash"):
        raise LeaseConflict("fencing token does not match the current lease holder")
    if parse_iso(state["expires_at"]) <= utc_now():
        raise LeaseConflict(
            f"lease expired at {state['expires_at']}; a new claim is required before work continues"
        )
    return parent, state


def command_heartbeat(args) -> dict:
    ref = lease_ref(args.task_key)
    ttl = validate_ttl(args.ttl_seconds if args.ttl_seconds else 0) if args.ttl_seconds else None
    with tempfile.TemporaryDirectory(prefix="task-lease-") as tmp:
        run_git(["init", "--bare", "--quiet"], tmp)
        admin_identity(tmp)
        parent, state = load_for_update(args, ref, tmp)
        now = utc_now()
        new_ttl = ttl or int(state["ttl_seconds"])
        new_state = dict(state)
        new_state["last_heartbeat_at"] = iso(now)
        new_state["expires_at"] = iso(now + timedelta(seconds=new_ttl))
        new_state["ttl_seconds"] = new_ttl
        new_state["revision"] = int(state.get("revision", 0)) + 1
        commit = build_commit(
            tmp,
            new_state,
            parent,
            f"lease: heartbeat {args.task_key} {new_state['owner_device']}/{new_state['agent_id']}",
        )
        push_with_lease(tmp, args.remote, ref, commit, parent)
        return {
            "ok": True,
            "action": "heartbeat",
            "ref": ref,
            "commit": commit,
            "state": public_state(new_state),
        }


def command_release(args) -> dict:
    ref = lease_ref(args.task_key)
    with tempfile.TemporaryDirectory(prefix="task-lease-") as tmp:
        run_git(["init", "--bare", "--quiet"], tmp)
        admin_identity(tmp)
        parent, state = load_for_update(args, ref, tmp)
        now = utc_now()
        new_state = dict(state)
        new_state["status"] = "released"
        new_state["released_at"] = iso(now)
        new_state["release_reason"] = args.reason.strip() or "completed"
        new_state["revision"] = int(state.get("revision", 0)) + 1
        commit = build_commit(
            tmp,
            new_state,
            parent,
            f"lease: release {args.task_key} by {state['owner_device']}/{state['agent_id']} ({new_state['release_reason']})",
        )
        push_with_lease(tmp, args.remote, ref, commit, parent)
        return {
            "ok": True,
            "action": "release",
            "ref": ref,
            "commit": commit,
            "state": public_state(new_state),
        }


def command_status(args) -> dict:
    ref = lease_ref(args.task_key)
    with tempfile.TemporaryDirectory(prefix="task-lease-") as tmp:
        run_git(["init", "--bare", "--quiet"], tmp)
        admin_identity(tmp)
        sha, state = read_current(args.remote, ref, tmp)
        if state is None:
            return {"ok": True, "present": False, "ref": ref}
        return {
            "ok": True,
            "present": True,
            "ref": ref,
            "commit": sha,
            "state": public_state(state),
        }


def command_list(args) -> dict:
    ref_pattern = f"{REF_PREFIX}*"
    with tempfile.TemporaryDirectory(prefix="task-lease-") as tmp:
        run_git(["init", "--bare", "--quiet"], tmp)
        proc = run_git(["ls-remote", "--heads", args.remote, ref_pattern], tmp)
    leases = []
    for line in proc.stdout.splitlines():
        if not line.strip():
            continue
        sha, ref = line.split("\t", 1)
        leases.append(
            {
                "task_key": ref.strip()[len(REF_PREFIX):],
                "ref": ref.strip(),
                "commit": sha.strip(),
            }
        )
    leases.sort(key=lambda item: item["task_key"])
    return {"ok": True, "count": len(leases), "leases": leases}


def add_common(parser):
    parser.add_argument("--remote", required=True, help="Git remote URL or local bare repository path")
    parser.add_argument("--task-key", required=True, help="Stable repository-scoped task key")


def build_parser():
    parser = argparse.ArgumentParser(
        description="Atomic Git-ref task lease: claim, heartbeat, release, status, list"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    claim = sub.add_parser("claim", help="Create or take over an expired/released lease")
    add_common(claim)
    claim.add_argument("--repository", required=True)
    claim.add_argument("--task-id", required=True)
    claim.add_argument("--branch", required=True)
    claim.add_argument("--owner-device", required=True)
    claim.add_argument("--agent-id", required=True)
    claim.add_argument("--session-id", required=True)
    claim.add_argument("--ttl-seconds", type=int, default=1800)
    claim.add_argument("--reason")
    claim.add_argument("--token-out", help="Write the fencing token to a 0600 file")
    claim.set_defaults(func=command_claim)

    heartbeat = sub.add_parser("heartbeat", help="Extend a lease owned by this token")
    add_common(heartbeat)
    heartbeat.add_argument("--token-file")
    heartbeat.add_argument("--ttl-seconds", type=int)
    heartbeat.set_defaults(func=command_heartbeat)

    release = sub.add_parser("release", help="Release a lease owned by this token")
    add_common(release)
    release.add_argument("--token-file")
    release.add_argument("--reason")
    release.set_defaults(func=command_release)

    status = sub.add_parser("status", help="Show current lease state")
    add_common(status)
    status.set_defaults(func=command_status)

    list_cmd = sub.add_parser("list", help="List lease refs")
    list_cmd.add_argument("--remote", required=True)
    list_cmd.set_defaults(func=command_list)
    return parser


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        result = args.func(args)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except LeaseError as exc:
        print(
            json.dumps(
                {"ok": False, "error": str(exc), "exit_code": exc.exit_code},
                ensure_ascii=False,
            ),
            file=sys.stderr,
        )
        return exc.exit_code


if __name__ == "__main__":
    raise SystemExit(main())
