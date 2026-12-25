#!/usr/bin/env python3
"""Read-only runner-identity capability probe for MSI and Mac CI runners.

Run this script *inside* a self-hosted GitHub Actions job so the observations
belong to the actual runner service account, not to an interactive login user.
The probe only runs read-only queries.  It never installs, upgrades, removes,
starts, stops, pulls or prunes anything, and it never reads or prints secrets.
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import re
import shutil
import socket
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

try:  # POSIX-only modules; kept optional so the pure helpers are testable anywhere.
    import grp
    import pwd
except ImportError:  # pragma: no cover - Windows import safety
    grp = None
    pwd = None

SCHEMA_VERSION = 1
DEFAULT_TIMEOUT_SECONDS = 20
DOCKER_INFO_TIMEOUT_SECONDS = 10
OUTPUT_TAIL_CHARS = 320

TOOL_SPECS = (
    ("git", ["git", "--version"], r"(\d+\.\d+\.\d+)"),
    ("gh", ["gh", "--version"], r"gh version (\d+\.\d+\.\d+)"),
    ("python3", ["python3", "--version"], r"Python (\d+\.\d+\.\d+)"),
    ("node", ["node", "--version"], r"v?(\d+\.\d+\.\d+)"),
    ("npm", ["npm", "--version"], r"(\d+\.\d+\.\d+)"),
    ("php", ["php", "--version"], r"PHP (\d+\.\d+\.\d+)"),
    ("composer", ["composer", "--version"], r"Composer version (\d+\.\d+\.\d+)"),
    ("docker", ["docker", "--version"], r"Docker version (\d+\.\d+\.\d+)"),
    ("docker_compose", ["docker", "compose", "version"], r"v?(\d+\.\d+\.\d+)"),
    ("jq", ["jq", "--version"], r"jq-(\d+\.\d+\.\d+)"),
    ("curl", ["curl", "--version"], r"curl (\d+\.\d+\.\d+)"),
    ("flock", ["flock", "--version"], r"(\d+\.\d+\.\d+)"),
    ("mysql", ["mysql", "--version"], r"Ver (\d+\.\d+\.\d+)"),
    ("mysqld", ["mysqld", "--version"], r"Ver (\d+\.\d+\.\d+)"),
)

REQUIRED_PHP_EXTENSIONS = (
    "bcmath",
    "gd",
    "intl",
    "mbstring",
    "pdo_mysql",
    "pdo_sqlite",
    "zip",
)

BROWSER_COMMANDS = (
    "chromium",
    "chromium-browser",
    "google-chrome",
    "google-chrome-stable",
    "firefox",
    "webkit2png",
)


def tail(text: str, limit: int = OUTPUT_TAIL_CHARS) -> str:
    collapsed = " ".join((text or "").split())
    return collapsed[-limit:]


def now_utc() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def run_command(command: list[str], env: dict[str, str], cwd: Path | None = None, timeout: int = DEFAULT_TIMEOUT_SECONDS):
    """Execute one read-only command with a bounded timeout and no shell."""
    try:
        return subprocess.run(
            command,
            env=env,
            cwd=str(cwd) if cwd else None,
            text=True,
            capture_output=True,
            timeout=timeout,
            check=False,
        )
    except FileNotFoundError as exc:
        return subprocess.CompletedProcess(command, 127, "", str(exc))
    except (OSError, subprocess.TimeoutExpired) as exc:
        return subprocess.CompletedProcess(command, 124, "", str(exc))


def probe_tool(name: str, command: list[str], version_regex: str | None, env: dict[str, str]) -> dict:
    executable = shutil.which(command[0], path=env.get("PATH"))
    result = {
        "name": name,
        "command": command,
        "available": executable is not None,
        "version": None,
        "status": "missing",
        "detail": f"executable not found on PATH: {command[0]}",
    }
    if executable is None:
        return result
    proc = run_command(command, env)
    combined = f"{proc.stdout}\n{proc.stderr}".strip()
    if proc.returncode != 0:
        result["status"] = "error"
        result["detail"] = f"exit {proc.returncode}: {tail(combined) or 'no output'}"
        return result
    result["available"] = True
    if version_regex:
        match = re.search(version_regex, combined)
        if match:
            result["version"] = match.group(1)
    result["version"] = result["version"] or (combined.splitlines()[0][:160] if combined else None)
    result["status"] = "usable"
    result["detail"] = "version query succeeded"
    return result


def read_meminfo() -> dict:
    info: dict[str, int] = {}
    try:
        for line in Path("/proc/meminfo").read_text(encoding="utf-8").splitlines():
            parts = line.split()
            if len(parts) >= 2 and parts[0].endswith(":"):
                try:
                    info[parts[0][:-1]] = int(parts[1])
                except ValueError:
                    continue
    except OSError:
        return {}
    return info


def collect_system(cwd: Path) -> dict:
    meminfo = read_meminfo()
    total_kb = meminfo.get("MemTotal", 0)
    available_kb = meminfo.get("MemAvailable", 0)
    try:
        disk = shutil.disk_usage(cwd)
        disk_data = {
            "path": str(cwd),
            "total_gb": round(disk.total / (1024 ** 3), 1),
            "available_gb": round(disk.free / (1024 ** 3), 1),
        }
    except OSError as exc:
        disk_data = {"path": str(cwd), "error": str(exc)}
    uname = os.uname() if hasattr(os, "uname") else None
    kernel = platform.release()
    os_release: dict[str, str] = {}
    try:
        os_release = dict(platform.freedesktop_os_release())
    except (OSError, AttributeError):
        pass
    return {
        "os": platform.system(),
        "os_release": os_release.get("PRETTY_NAME") or os_release.get("NAME") or platform.platform(),
        "os_release_id": os_release.get("ID"),
        "os_release_version": os_release.get("VERSION_ID"),
        "kernel": kernel,
        "is_wsl": "microsoft" in kernel.lower() or "wsl" in kernel.lower(),
        "arch": platform.machine(),
        "uname": " ".join(uname) if uname else None,
        "cpu_count": os.cpu_count(),
        "memory_total_mb": round(total_kb / 1024) if total_kb else None,
        "memory_available_mb": round(available_kb / 1024) if available_kb else None,
        "disk": disk_data,
    }


def collect_identity(env: dict[str, str], cwd: Path) -> dict:
    uid = os.getuid() if hasattr(os, "getuid") else None
    gid = os.getgid() if hasattr(os, "getgid") else None
    user = None
    home = None
    if uid is not None and pwd is not None:
        try:
            entry = pwd.getpwuid(uid)
            user = entry.pw_name
            home = entry.pw_dir
        except KeyError:
            pass
    group_names: list[str] = []
    if gid is not None and grp is not None:
        try:
            group_names.append(grp.getgrgid(gid).gr_name)
        except KeyError:
            pass
    if hasattr(os, "getgroups") and grp is not None:
        for extra_gid in os.getgroups():
            try:
                name = grp.getgrgid(extra_gid).gr_name
            except KeyError:
                continue
            if name not in group_names:
                group_names.append(name)
    return {
        "runner_name": env.get("RUNNER_NAME") or "local",
        "runner_os": env.get("RUNNER_OS"),
        "runner_arch": env.get("RUNNER_ARCH"),
        "hostname": socket.gethostname(),
        "user": user or env.get("USER"),
        "uid": uid,
        "gid": gid,
        "groups": group_names,
        "home": home or env.get("HOME"),
        "workspace": str(cwd),
        "runner_temp": env.get("RUNNER_TEMP"),
        "runner_tool_cache": env.get("RUNNER_TOOL_CACHE"),
        "github": {
            "repository": env.get("GITHUB_REPOSITORY"),
            "workflow": env.get("GITHUB_WORKFLOW"),
            "run_id": env.get("GITHUB_RUN_ID"),
            "run_attempt": env.get("GITHUB_RUN_ATTEMPT"),
            "sha": env.get("GITHUB_SHA"),
            "ref": env.get("GITHUB_REF"),
            "event_name": env.get("GITHUB_EVENT_NAME"),
        },
    }


def collect_php(env: dict[str, str]) -> dict:
    php = shutil.which("php", path=env.get("PATH"))
    if php is None:
        return {
            "available": False,
            "extensions": [],
            "required_extensions": list(REQUIRED_PHP_EXTENSIONS),
            "missing_required_extensions": list(REQUIRED_PHP_EXTENSIONS),
            "functional_arithmetic": False,
            "detail": "php executable not found on PATH",
        }
    modules = run_command(["php", "-m"], env)
    extensions: list[str] = []
    if modules.returncode == 0:
        for line in modules.stdout.splitlines():
            line = line.strip()
            if line and not line.startswith("[") and " " not in line:
                extensions.append(line.lower())
    extensions = sorted(set(extensions))
    missing = sorted(set(REQUIRED_PHP_EXTENSIONS) - set(extensions))
    functional = run_command(["php", "-r", "echo 2 + 2;"], env)
    return {
        "available": True,
        "extensions": extensions,
        "required_extensions": list(REQUIRED_PHP_EXTENSIONS),
        "missing_required_extensions": missing,
        "functional_arithmetic": functional.returncode == 0 and functional.stdout.strip() == "4",
        "detail": "php -m and arithmetic check completed" if modules.returncode == 0 else f"php -m exit {modules.returncode}",
    }


def docker_info_timeout(env: dict[str, str]) -> int:
    raw = env.get("TELAR_PROBE_DOCKER_TIMEOUT", "")
    if raw.isdigit():
        return max(1, min(60, int(raw)))
    return DOCKER_INFO_TIMEOUT_SECONDS


def _docker_info(env: dict[str, str], timeout: int | None = None) -> tuple[bool, str | None, str]:
    if timeout is None:
        timeout = docker_info_timeout(env)
    info = run_command(["docker", "info", "--format", "{{.ServerVersion}}"], env, timeout=timeout)
    combined = f"{info.stdout}\n{info.stderr}".strip()
    if info.returncode == 0 and info.stdout.strip():
        return True, info.stdout.strip().splitlines()[-1][:120], "read-only docker info succeeded"
    return False, None, f"exit {info.returncode}: {tail(combined) or 'no output'}"


def collect_docker(env: dict[str, str], identity: dict) -> dict:
    """Read-only Docker daemon check for rootful and rootless endpoints."""
    socket_path = Path("/var/run/docker.sock")
    cli = shutil.which("docker", path=env.get("PATH"))
    docker_group_member = "docker" in identity.get("groups", [])
    uid = identity.get("uid")
    rootless_socket = Path(f"/run/user/{uid}/docker.sock") if uid is not None else None
    result = {
        "cli_available": cli is not None,
        "socket_present": socket_path.exists(),
        "socket_read_write_access": os.access(socket_path, os.R_OK | os.W_OK) if socket_path.exists() else False,
        "user_in_docker_group": docker_group_member,
        "rootless_socket_path": str(rootless_socket) if rootless_socket else None,
        "rootless_socket_present": bool(rootless_socket and rootless_socket.is_socket()),
        "rootless_socket_read_write_access": bool(
            rootless_socket and rootless_socket.exists() and os.access(rootless_socket, os.R_OK | os.W_OK)
        ),
        "configured_docker_host": env.get("DOCKER_HOST") or None,
        "daemon_accessible": False,
        "docker_mode": None,
        "docker_endpoint": None,
        "server_version": None,
        "detail": "docker CLI not found on PATH",
    }
    if cli is None:
        return result
    accessible, version, detail = _docker_info(env)
    if accessible:
        result.update(
            {
                "daemon_accessible": True,
                "server_version": version,
                "docker_mode": "rootless" if env.get("DOCKER_HOST") and "rootless" in env.get("DOCKER_HOST", "") else "configured",
                "docker_endpoint": env.get("DOCKER_HOST") or "default",
                "detail": detail,
            }
        )
        return result
    if rootless_socket and rootless_socket.exists() and os.access(rootless_socket, os.R_OK | os.W_OK):
        rootless_env = dict(env)
        rootless_env["DOCKER_HOST"] = f"unix://{rootless_socket}"
        accessible, version, detail = _docker_info(rootless_env)
        if accessible:
            result.update(
                {
                    "daemon_accessible": True,
                    "server_version": version,
                    "docker_mode": "rootless",
                    "docker_endpoint": f"unix://{rootless_socket}",
                    "detail": detail,
                }
            )
            return result
    result.update(
        {
            "docker_mode": "none",
            "docker_endpoint": result["configured_docker_host"] or "default",
            "detail": detail,
        }
    )
    return result


def collect_mysql_native(env: dict[str, str]) -> dict:
    mysql = shutil.which("mysql", path=env.get("PATH"))
    mysqld = shutil.which("mysqld", path=env.get("PATH"))
    socket_path = Path("/var/run/mysqld/mysqld.sock")
    return {
        "mysql_binary": mysql,
        "mysqld_binary": mysqld,
        "socket_present": socket_path.exists(),
        "native_service_verified": False,
        "detail": "binaries inspected only; native service was not started or changed",
    }


def collect_playwright(env: dict[str, str], identity: dict) -> dict:
    home = identity.get("home") or env.get("HOME") or ""
    configured = env.get("PLAYWRIGHT_BROWSERS_PATH")
    cache_path = Path(configured).expanduser() if configured else Path(home) / ".cache" / "ms-playwright"
    entries: list[str] = []
    if cache_path.is_dir():
        try:
            entries = sorted(child.name for child in cache_path.iterdir())
        except OSError:
            entries = []
    browsers = {
        name: shutil.which(name, path=env.get("PATH")) for name in BROWSER_COMMANDS
    }
    browsers = {name: path for name, path in browsers.items() if path}
    return {
        "cache_path": str(cache_path),
        "cache_exists": cache_path.is_dir(),
        "cache_entries": entries[:80],
        "cache_parent_writable": os.access(cache_path.parent, os.W_OK) if cache_path.parent.exists() else False,
        "browser_commands": browsers,
        "functional_browser_verified": False,
        "detail": "filesystem inspection only; no browser launch performed by the read-only probe",
    }


def collect_probe(env: dict[str, str] | None = None, cwd: Path | None = None) -> dict:
    env = dict(os.environ if env is None else env)
    cwd = Path.cwd() if cwd is None else Path(cwd)
    identity = collect_identity(env, cwd)
    tools = {
        name: probe_tool(name, command, regex, env)
        for name, command, regex in TOOL_SPECS
    }
    node_check = run_command(["node", "-e", "process.stdout.write(String(2 + 2));"], env)
    php_check = collect_php(env)
    docker = collect_docker(env, identity)
    return {
        "schema_version": SCHEMA_VERSION,
        "generated_at_utc": now_utc(),
        "probe_mode": "read-only",
        "safety": {
            "installs_or_modifies": False,
            "reads_secrets": False,
            "starts_or_stops_containers": False,
            "notes": "Safe to run from pull_request jobs; no credentials or environment dump is recorded.",
        },
        "identity": identity,
        "system": collect_system(cwd),
        "tools": tools,
        "functional": {
            "python": sys.version.split()[0],
            "node_arithmetic": node_check.returncode == 0 and node_check.stdout.strip() == "4",
            "php": php_check,
        },
        "docker": docker,
        "mysql_native": collect_mysql_native(env),
        "playwright": collect_playwright(env, identity),
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write JSON result to this path")
    parser.add_argument("--pretty", action="store_true", help="Pretty-print JSON")
    args = parser.parse_args(argv)
    payload = collect_probe()
    text = json.dumps(payload, ensure_ascii=False, indent=2 if args.pretty else None)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
