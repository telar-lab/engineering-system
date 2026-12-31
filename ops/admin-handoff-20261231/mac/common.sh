#!/bin/bash
# Shared constants and guarded helpers for Telar Mac administrator scripts.
# These scripts are intended to be run from a real Terminal, normally with:
#   sudo /path/to/script.sh ...
# Secret passphrases are never accepted in arguments, environment variables, or logs.
set -euo pipefail
umask 077

COMMON_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ASSETS_DIR="$COMMON_DIR/assets"
AGENT="/Users/quy/telar-mac-agent"
STABLE_HEADLESS="$AGENT/headless-launchdaemons"
KEY="$AGENT/keys/tunnel_ed25519"
KEY_PUB="$KEY.pub"
KNOWN_HOSTS="$AGENT/headless-known_hosts"
WRAPPER="$AGENT/run-headless-vm.py"
ROTATE="$AGENT/rotate-logs.sh"
LAUNCHER="$AGENT/tools/qemu-headless-launcher"
UTM_APP="/Applications/UTM.app"
UTM_CTL="$UTM_APP/Contents/MacOS/utmctl"
QEMU_DYLIB="$UTM_APP/Contents/Frameworks/qemu-x86_64-softmmu.framework/Versions/A/qemu-x86_64-softmmu"
BACKUP_PARENT="/Users/quy/opencode-backups/mac-2026-12-26"
ADMIN_LOG_DIR="$BACKUP_PARENT/admin-logs"
CANON_BUNDLE="/Users/quy/Library/Containers/com.utmapp.UTM/Data/Documents/telar-private-ci-backup-2026-12-20.utm"
CANON_UUID="6C3BA266-006F-4B42-83DC-1971C73E2E60"
CANON_MAC="FA:7E:15:72:45:93"
DISK_NAME="910302A1-5156-4009-8F3A-A4E8F5FE8038.qcow2"
CANON_DISK="$CANON_BUNDLE/Data/$DISK_NAME"
SYSTEM_LABELS="com.telar.headless-vm com.telar.mac-agent-mcp com.telar.mac-agent-tunnel com.telar.log-maintenance"
USER_AGENTS="com.telar.mac-agent-mcp com.telar.mac-agent-tunnel com.telar.utm-autostart com.telar.log-maintenance"
KEYCHAIN_SERVICE="com.telar.headless-tunnel"
KEYCHAIN_ACCOUNT="quy"
DRILL_MARKER="$BACKUP_PARENT/METHOD_DRILL_PASSED"
LOG_FILE=""

log() {
  local line
  line="[$(date -u +%Y-%m-%dT%H:%M:%SZ)] $*"
  printf '%s\n' "$line"
  if [[ -n "$LOG_FILE" ]]; then
    printf '%s\n' "$line" >> "$LOG_FILE" 2>/dev/null || true
  fi
}

die() {
  printf 'ERROR: %s\n' "$*" >&2
  exit 1
}

init_log() {
  local name="$1"
  mkdir -p "$ADMIN_LOG_DIR"
  chmod 700 "$ADMIN_LOG_DIR"
  chown root:wheel "$ADMIN_LOG_DIR" 2>/dev/null || true
  LOG_FILE="$ADMIN_LOG_DIR/${name}-$(date -u +%Y%m%dT%H%M%SZ).log"
  : > "$LOG_FILE"
  chmod 600 "$LOG_FILE"
  chown root:wheel "$LOG_FILE" 2>/dev/null || true
}

require_tty() {
  if [[ ! -t 0 || ! -t 1 ]]; then
    die "This script must be run in a real interactive Terminal/TTY (not via MCP, stdin pipe, or background job)."
  fi
}

require_root_tty() {
  require_tty
  if [[ "${EUID:-$(id -u)}" -ne 0 ]]; then
    die "Administrator authorization required. Re-run in Terminal with: sudo $0 ..."
  fi
  if [[ -z "${SUDO_USER:-}" ]]; then
    log "WARN: SUDO_USER is unset; run through standard sudo from an administrator account."
  fi
  id -u quy >/dev/null 2>&1 || die "Required macOS user 'quy' does not exist."
}

require_assets() {
  local missing=0
  local p
  for p in \
    "$ASSETS_DIR/run-headless-vm.py" \
    "$ASSETS_DIR/rotate-logs.sh" \
    "$ASSETS_DIR/start-reverse-tunnel-headless.sh" \
    "$ASSETS_DIR/headless-ssh-askpass.sh" \
    "$ASSETS_DIR/com.telar.headless-vm.plist" \
    "$ASSETS_DIR/com.telar.mac-agent-mcp.plist" \
    "$ASSETS_DIR/com.telar.mac-agent-tunnel.plist" \
    "$ASSETS_DIR/com.telar.log-maintenance.plist" \
    "$ASSETS_DIR/manifest.py"; do
    if [[ ! -e "$p" ]]; then
      printf 'MISSING asset: %s\n' "$p" >&2
      missing=1
    fi
  done
  [[ "$missing" -eq 0 ]] || die "Administrator handoff package is incomplete."
}

disk_user_pids() {
  local disk="$1"
  /usr/bin/python3 - "$disk" <<'PY'
import os, subprocess, sys
target = os.path.realpath(sys.argv[1])
out = subprocess.check_output(["/bin/ps", "-axo", "pid=,args="], text=True, errors="replace")
for line in out.splitlines():
    line = line.strip()
    if not line:
        continue
    pid_s, _, args = line.partition(" ")
    if not pid_s.isdigit():
        continue
    pid = int(pid_s)
    if pid == os.getpid():
        continue
    low = args.lower()
    if target in args and ("qemu" in low or "utm" in low):
        print(pid)
PY
}

assert_bundle_stopped() {
  local bundle="$1"
  local disk="$2"
  local pids
  [[ -d "$bundle" ]] || die "VM bundle missing: $bundle"
  [[ -f "$disk" ]] || die "VM disk missing: $disk"
  pids="$(disk_user_pids "$disk" || true)"
  if [[ -n "$pids" ]]; then
    die "VM disk is in use by QEMU/UTM pids: $pids. Stop the VM cleanly before continuing."
  fi
  if /usr/sbin/lsof -t -- "$disk" >/dev/null 2>&1; then
    die "VM disk is open by another process (lsof): $disk"
  fi
  if [[ "$bundle" == "$CANON_BUNDLE" ]]; then
    if /usr/bin/pgrep -f '^/Applications/UTM\.app/Contents/MacOS/UTM( |$)' >/dev/null 2>&1; then
      die "UTM.app is still running. Quit UTM before touching the canonical VM."
    fi
  fi
}

require_utm_not_running() {
  if /usr/bin/pgrep -f '^/Applications/UTM\.app/Contents/MacOS/UTM( |$)' >/dev/null 2>&1; then
    die "UTM.app is running. Quit UTM first; refusing to proceed."
  fi
}

meta_get() {
  local meta_file="$1" key="$2"
  /usr/bin/awk -F= -v k="$key" '$1==k { sub(/^[^=]*=/, ""); print; exit }' "$meta_file"
}

manifest_bundle() {
  local bundle="$1"
  /usr/bin/python3 "$ASSETS_DIR/manifest.py" "$bundle"
}

latest_canonical_backup() {
  local d
  d="$(ls -dt "$BACKUP_PARENT"/vm-independent-*-canonical 2>/dev/null | head -n 1 || true)"
  [[ -n "$d" ]] || return 1
  printf '%s\n' "$d"
}

latest_proven_canonical_backup() {
  local d
  while IFS= read -r d; do
    [[ -n "$d" && -d "$d" ]] || continue
    [[ -f "$d/BACKUP_VERIFIED" && -f "$d/VERIFY_PASSED" && -f "$d/RESTORE_TEST_PASSED" && -f "$d/meta/backup.env" ]] || continue
    [[ "$(meta_get "$d/meta/backup.env" SOURCE_BUNDLE)" == "$CANON_BUNDLE" ]] || continue
    [[ "$(meta_get "$d/meta/backup.env" MODE)" == "canonical" ]] || continue
    printf '%s\n' "$d"
    return 0
  done < <(ls -dt "$BACKUP_PARENT"/vm-independent-*-canonical 2>/dev/null || true)
  return 1
}

pinned_fingerprint() {
  /usr/bin/ssh-keygen -lf "$KNOWN_HOSTS" | /usr/bin/awk 'NR==1 {print $2}'
}
