#!/usr/bin/env python3
"""Host-local advisory Resource Lock for shared heavy CI resources.

Task Lease (``scripts/task_lease.py``) coordinates shared task state through
Git refs across workstations.  A Resource Lock complements it inside one host:
for example, two repositories must not use the same local database port or
browser profile at the same time.

Design:
- POSIX ``fcntl.flock`` lock per validated lock name under a state directory
  (default ``$TELAR_RESOURCE_LOCK_DIR`` or ``~/.local/state/telar-resource-locks``).
- The kernel releases the lock automatically if a process crashes.
- While held, the lock file contains non-secret metadata (holder pid, hostname,
  user, acquisition time).  Command arguments are never written because they
  may contain sensitive values.
- ``run`` wraps the real command, sets ``TELAR_RESOURCE_LOCK_HELD=1`` and
  ``TELAR_RESOURCE_LOCK=<name>`` for it, propagates its exit code, and returns
  exit 75 when the lock cannot be acquired before ``--timeout``.
- This is host-local coordination, not authorization or a substitute for Task
  Lease.
"""

from __future__ import annotations

import argparse
import fcntl
import json
import os
import re
import socket
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

LOCK_NAME_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{1,63}$")
DEFAULT_STATE_DIR = Path("~/.local/state/telar-resource-locks")
TIMEOUT_EXIT_CODE = 75


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def resolve_state_dir(value: str | None) -> Path:
    if value:
        return Path(value).expanduser()
    env_value = os.environ.get("TELAR_RESOURCE_LOCK_DIR")
    if env_value:
        return Path(env_value).expanduser()
    return DEFAULT_STATE_DIR.expanduser()


def validate_lock_name(name: str) -> None:
    if not LOCK_NAME_RE.fullmatch(name or ""):
        raise ValueError(
            "lock name must match ^[a-z0-9][a-z0-9._-]{1,63}$ (lowercase letters, digits, dot, underscore, hyphen)"
        )


def lock_path(state_dir: Path, name: str) -> Path:
    validate_lock_name(name)
    return state_dir / f"{name}.lock"


def public_metadata(metadata: dict) -> dict:
    allowed = {
        "lock",
        "status",
        "pid",
        "hostname",
        "user",
        "acquired_at_utc",
        "released_at_utc",
    }
    return {key: value for key, value in metadata.items() if key in allowed}


def read_metadata(handle) -> dict | None:
    handle.seek(0)
    raw = handle.read()
    if not raw.strip():
        return None
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return None
    return public_metadata(data) if isinstance(data, dict) else None


def write_metadata(handle, metadata: dict) -> None:
    handle.seek(0)
    handle.truncate()
    handle.write(json.dumps(public_metadata(metadata), ensure_ascii=False, sort_keys=True) + "\n")
    handle.flush()
    os.fsync(handle.fileno())


def acquire(handle, timeout: float) -> bool:
    deadline = time.monotonic() + max(0.0, timeout)
    while True:
        try:
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
            return True
        except BlockingIOError:
            if time.monotonic() >= deadline:
                return False
            time.sleep(0.1)


def run_command(name: str, state_dir: Path, timeout: float, command: list[str]) -> int:
    if not command:
        print("resource_lock: no command supplied after --", file=sys.stderr)
        return 2
    try:
        path = lock_path(state_dir, name)
    except ValueError as exc:
        print(f"resource_lock: {exc}", file=sys.stderr)
        return 2
    state_dir.mkdir(parents=True, exist_ok=True, mode=0o700)
    try:
        handle = open(path, "a+", encoding="utf-8")
        os.chmod(path, 0o600)
    except OSError as exc:
        print(f"resource_lock: cannot open lock file: {exc}", file=sys.stderr)
        return 2
    with handle:
        if not acquire(handle, timeout):
            print(
                f"resource_lock: timed out after {timeout:g}s waiting for lock '{name}'",
                file=sys.stderr,
            )
            return TIMEOUT_EXIT_CODE
        metadata = {
            "lock": name,
            "status": "active",
            "pid": os.getpid(),
            "hostname": socket.gethostname(),
            "user": os.environ.get("USER") or os.environ.get("LOGNAME") or str(os.getuid()),
            "acquired_at_utc": utc_now(),
        }
        try:
            write_metadata(handle, metadata)
        except OSError as exc:
            print(f"resource_lock: cannot write lock metadata: {exc}", file=sys.stderr)
            return 2
        child_env = dict(os.environ)
        child_env["TELAR_RESOURCE_LOCK"] = name
        child_env["TELAR_RESOURCE_LOCK_HELD"] = "1"
        child_env["TELAR_RESOURCE_LOCK_FILE"] = str(path)
        try:
            proc = subprocess.run(command, env=child_env, check=False)
            return proc.returncode
        except FileNotFoundError:
            print(f"resource_lock: command not found: {command[0]}", file=sys.stderr)
            return 127
        except OSError as exc:
            print(f"resource_lock: cannot execute command: {exc}", file=sys.stderr)
            return 126
        finally:
            released = {
                "lock": name,
                "status": "released",
                "pid": os.getpid(),
                "hostname": socket.gethostname(),
                "user": metadata["user"],
                "acquired_at_utc": metadata["acquired_at_utc"],
                "released_at_utc": utc_now(),
            }
            try:
                write_metadata(handle, released)
            except OSError:
                pass


def status(state_dir: Path, name: str | None) -> dict:
    if name:
        names = [name]
    else:
        names = sorted(
            path.stem
            for path in state_dir.glob("*.lock")
            if LOCK_NAME_RE.fullmatch(path.stem)
        ) if state_dir.is_dir() else []
    entries = []
    for item in names:
        try:
            path = lock_path(state_dir, item)
        except ValueError as exc:
            raise SystemExit(f"status: {exc}")
        entry = {"lock": item, "path": str(path), "present": path.exists(), "locked": False}
        if not path.exists():
            entries.append(entry)
            continue
        try:
            handle = open(path, "a+", encoding="utf-8")
        except OSError as exc:
            entry["locked"] = None
            entry["error"] = str(exc)
            entries.append(entry)
            continue
        with handle:
            entry["metadata"] = read_metadata(handle)
            try:
                fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                entry["locked"] = True
            else:
                entry["locked"] = False
                fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
        entries.append(entry)
    if name:
        main = entries[0]
        main["count"] = 1
        return main
    return {"state_dir": str(state_dir), "count": len(entries), "locks": entries}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="subcommand", required=True)

    run_parser = sub.add_parser("run", help="Acquire a lock and run a command while holding it")
    run_parser.add_argument("--lock", required=True)
    run_parser.add_argument("--state-dir")
    run_parser.add_argument("--timeout", type=float, default=0.0)
    run_parser.add_argument("command", nargs=argparse.REMAINDER)

    status_parser = sub.add_parser("status", help="Show lock state without stealing the lock")
    status_parser.add_argument("--lock")
    status_parser.add_argument("--state-dir")

    args = parser.parse_args(argv)
    if args.subcommand == "status":
        print(json.dumps(status(resolve_state_dir(args.state_dir), args.lock), ensure_ascii=False, indent=2))
        return 0
    command = list(args.command)
    if command and command[0] == "--":
        command = command[1:]
    return run_command(args.lock, resolve_state_dir(args.state_dir), args.timeout, command)


if __name__ == "__main__":
    raise SystemExit(main())
