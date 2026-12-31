#!/bin/bash
# Restore a verified backup into an independent test bundle and boot it headless
# on an alternate localhost port (default 2223). Never touches the canonical VM.
# Run in a real Terminal with standard sudo:
#   sudo /path/to/50-restore-test.sh --backup <backup-dir> --mode canonical|drill
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
# shellcheck source=common.sh
source "$SCRIPT_DIR/common.sh"
require_root_tty
require_assets
init_log "restore-test"

BACKUP_DIR=""
MODE=""
TEST_PORT="2223"
while [[ $# -gt 0 ]]; do
  case "$1" in
    --backup) [[ $# -ge 2 ]] || die "--backup needs a path"; BACKUP_DIR="$2"; shift 2 ;;
    --mode) [[ $# -ge 2 ]] || die "--mode needs canonical or drill"; MODE="$2"; shift 2 ;;
    --port) [[ $# -ge 2 ]] || die "--port needs a value"; TEST_PORT="$2"; shift 2 ;;
    -h|--help) echo "Usage: sudo $0 --backup <backup-dir> --mode canonical|drill [--port 2223]"; exit 0 ;;
    *) die "Unknown argument: $1" ;;
  esac
done
[[ -n "$BACKUP_DIR" && -d "$BACKUP_DIR" ]] || die "Backup dir missing: $BACKUP_DIR"
[[ "$MODE" == "canonical" || "$MODE" == "drill" ]] || die "--mode must be canonical or drill"
[[ "$TEST_PORT" =~ ^[0-9]+$ ]] || die "Invalid port: $TEST_PORT"
[[ -f "$BACKUP_DIR/VERIFY_PASSED" ]] || die "Backup lacks VERIFY_PASSED; run 40-verify-backup.sh first."
META="$BACKUP_DIR/meta/backup.env"
[[ -f "$META" ]] || die "Missing backup metadata: $META"
BUNDLE="$(meta_get "$META" BACKUP_BUNDLE)"
META_MODE="$(meta_get "$META" MODE)"
[[ "$META_MODE" == "$MODE" ]] || die "Backup mode is '$META_MODE' but --mode is '$MODE'."
[[ -d "$BUNDLE" ]] || die "Backup bundle missing: $BUNDLE"
if [[ "$MODE" == "canonical" ]]; then
  require_utm_not_running
  assert_bundle_stopped "$CANON_BUNDLE" "$CANON_DISK"
fi
[[ -f "$KNOWN_HOSTS" ]] || die "Pinned known_hosts missing: $KNOWN_HOSTS"
EXPECTED_FP="$(pinned_fingerprint)"
[[ -n "$EXPECTED_FP" ]] || die "Cannot determine pinned host key fingerprint."

if /usr/bin/nc -z -w 2 127.0.0.1 "$TEST_PORT" >/dev/null 2>&1; then
  die "Test port 127.0.0.1:$TEST_PORT is already in use; pass a free --port."
fi

STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
TEST_BUNDLE="$BACKUP_PARENT/restore-test-${STAMP}-${MODE}.utm"
TEST_STATE="$AGENT/admin-handoff-state/restore-test-${STAMP}"
TEST_LOG="$AGENT/logs/restore-test-${STAMP}"
[[ -e "$TEST_BUNDLE" ]] && die "Test bundle already exists: $TEST_BUNDLE"
mkdir -p "$AGENT/admin-handoff-state" "$AGENT/logs"
chown quy:staff "$AGENT/admin-handoff-state" "$AGENT/logs" 2>/dev/null || true
install -d -o quy -g staff -m 700 "$TEST_STATE"
install -d -o quy -g staff -m 700 "$TEST_LOG"

avail_kib="$(/bin/df -Pk "$BACKUP_PARENT" | /usr/bin/awk 'NR==2 {print $4}')"
src_kib="$(/usr/bin/du -sk "$BUNDLE" | /usr/bin/awk '{print $1}')"
need_kib=$((src_kib + 2 * 1024 * 1024))
[[ "$avail_kib" -ge "$need_kib" ]] || die "Insufficient free space for restore test: available ${avail_kib} KiB, need ${need_kib} KiB."

log "Copying backup bundle to independent test bundle: $TEST_BUNDLE"
if ! /usr/bin/ditto "$BUNDLE" "$TEST_BUNDLE"; then
  die "Failed to copy backup bundle to test bundle: $TEST_BUNDLE"
fi
chown -R quy:staff "$TEST_BUNDLE"
TEST_DISK="$TEST_BUNDLE/Data/$DISK_NAME"
[[ -f "$TEST_DISK" ]] || die "Test bundle disk missing after copy: $TEST_DISK"

WRAPPER_PID=""
INNER_PID=""
TEST_SCAN=""
TEST_KEYLINE=""
PID_FILE="$TEST_STATE/headless-vm.pid"
read_inner_pid() {
  if [[ -z "$INNER_PID" && -f "$PID_FILE" ]]; then
    local candidate
    candidate="$(cat "$PID_FILE" 2>/dev/null || true)"
    if [[ "$candidate" =~ ^[0-9]+$ ]]; then
      INNER_PID="$candidate"
    fi
  fi
}
stop_test_vm() {
  read_inner_pid
  local targets=()
  if [[ -n "$INNER_PID" ]]; then
    targets+=("$INNER_PID")
  fi
  # Fallback for early-failure paths where the wrapper PID file was not yet
  # written: match only this run's unique state directory on the command line,
  # so the sudo parent and python wrapper are both stopped.
  if [[ -n "$TEST_STATE" ]]; then
    local p
    while IFS= read -r p; do
      [[ "$p" =~ ^[0-9]+$ ]] || continue
      [[ "$p" == "$$" ]] && continue
      local seen=0 t
      for t in ${targets[@]+"${targets[@]}"}; do
        [[ "$t" == "$p" ]] && { seen=1; break; }
      done
      if [[ "$seen" -eq 0 ]]; then targets+=("$p"); fi
    done < <(/usr/bin/pgrep -f -- "--state-dir ${TEST_STATE}( |$)" 2>/dev/null || true)
  fi
  if [[ "${#targets[@]}" -gt 0 ]]; then
    local target
    for target in "${targets[@]}"; do
      if kill -0 "$target" 2>/dev/null; then
        log "stopping restore test wrapper pid=$target (sudo parent=${WRAPPER_PID:-none})"
        kill -TERM "$target" 2>/dev/null || true
      fi
    done
    local i
    for i in $(seq 1 150); do
      local alive=0 t
      for t in "${targets[@]}"; do
        if kill -0 "$t" 2>/dev/null; then alive=1; break; fi
      done
      if [[ "$alive" -eq 0 ]]; then break; fi
      sleep 1
    done
    for target in "${targets[@]}"; do
      if kill -0 "$target" 2>/dev/null; then
        log "test wrapper still alive; sending KILL to test wrapper pid=$target"
        kill -KILL "$target" 2>/dev/null || true
      fi
    done
  fi
  if [[ -n "$WRAPPER_PID" ]]; then
    local j
    for j in $(seq 1 15); do
      kill -0 "$WRAPPER_PID" 2>/dev/null || break
      sleep 1
    done
    if kill -0 "$WRAPPER_PID" 2>/dev/null; then
      kill -TERM "$WRAPPER_PID" 2>/dev/null || true
    fi
    wait "$WRAPPER_PID" 2>/dev/null || true
    WRAPPER_PID=""
  fi
}
cleanup() {
  local rc=$?
  stop_test_vm
  rm -f "$TEST_SCAN" "$TEST_KEYLINE" 2>/dev/null || true
  return "$rc"
}
trap cleanup EXIT
TEST_SCAN="$(mktemp "${TMPDIR:-/tmp}/telar-sshscan.XXXXXX")"
TEST_KEYLINE="$(mktemp "${TMPDIR:-/tmp}/telar-sshkey.XXXXXX")"

log "Starting headless restore test on 127.0.0.1:$TEST_PORT (no UTM GUI; separate state/log dirs)"
/usr/bin/sudo -H -u quy /usr/bin/python3 "$ASSETS_DIR/run-headless-vm.py" \
  --bundle "$TEST_BUNDLE" \
  --disk "$TEST_DISK" \
  --hostfwd "tcp:127.0.0.1:${TEST_PORT}-:22" \
  --state-dir "$TEST_STATE" \
  --log-dir "$TEST_LOG" \
  --name "TelarRestoreTest" \
  --uuid "$(uuidgen 2>/dev/null || echo "$CANON_UUID")" \
  --mac "$CANON_MAC" > "$TEST_LOG/wrapper.out" 2>&1 &
WRAPPER_PID=$!

ready=0
deadline=$(( $(date +%s) + 420 ))
while [[ $(date +%s) -lt $deadline ]]; do
  if ! kill -0 "$WRAPPER_PID" 2>/dev/null; then
    log "Wrapper exited early; log follows:"
    tail -n 40 "$TEST_LOG/wrapper.out" 2>/dev/null || true
    die "Restore test VM exited before SSH became reachable."
  fi
  read_inner_pid
  if /usr/bin/ssh-keyscan -T 3 -p "$TEST_PORT" 127.0.0.1 > "$TEST_SCAN" 2>/dev/null && /usr/bin/grep -q ' ssh-ed25519 ' "$TEST_SCAN"; then
    ready=1
    break
  fi
  sleep 2
done
[[ "$ready" -eq 1 ]] || die "Timed out waiting for restored VM ed25519 SSH host key on 127.0.0.1:$TEST_PORT."
/usr/bin/grep -m1 ' ssh-ed25519 ' "$TEST_SCAN" > "$TEST_KEYLINE"
ACTUAL_FP="$(/usr/bin/ssh-keygen -lf "$TEST_KEYLINE" | /usr/bin/awk '{print $2}')"
[[ -n "$ACTUAL_FP" ]] || die "Could not parse restored VM host key fingerprint."
log "Restored VM SSH host key fingerprint: $ACTUAL_FP"
log "Pinned canonical host key fingerprint: $EXPECTED_FP"

if [[ "$MODE" == "canonical" && "$ACTUAL_FP" != "$EXPECTED_FP" ]]; then
  die "Restored canonical VM host key fingerprint does not match pinned known_hosts."
fi

log "Stopping restore test VM gracefully"
stop_test_vm
if [[ -n "$(disk_user_pids "$TEST_DISK" || true)" ]] || /usr/sbin/lsof -t -- "$TEST_DISK" >/dev/null 2>&1; then
  die "Test disk still open after graceful stop; inspect logs: $TEST_LOG"
fi

if [[ "$MODE" == "canonical" ]]; then
  {
    printf 'RESTORE_TEST_PASSED_UTC=%s\n' "$STAMP"
    printf 'BACKUP_DIR=%s\n' "$BACKUP_DIR"
    printf 'TEST_BUNDLE=%s\n' "$TEST_BUNDLE"
    printf 'TEST_LOG=%s\n' "$TEST_LOG"
    printf 'HOST_KEY_FINGERPRINT=%s\n' "$ACTUAL_FP"
  } > "$BACKUP_DIR/RESTORE_TEST_PASSED"
  chmod 600 "$BACKUP_DIR/RESTORE_TEST_PASSED"
  chown root:wheel "$BACKUP_DIR/RESTORE_TEST_PASSED"
  log "Canonical restore test PASSED: $BACKUP_DIR/RESTORE_TEST_PASSED"
else
  {
    printf 'DRILL_PASSED_UTC=%s\n' "$STAMP"
    printf 'BACKUP_DIR=%s\n' "$BACKUP_DIR"
    printf 'TEST_BUNDLE=%s\n' "$TEST_BUNDLE"
    printf 'TEST_LOG=%s\n' "$TEST_LOG"
    printf 'HOST_KEY_FINGERPRINT=%s\n' "$ACTUAL_FP"
  } > "$BACKUP_DIR/DRILL_PASSED"
  chmod 600 "$BACKUP_DIR/DRILL_PASSED"
  chown root:wheel "$BACKUP_DIR/DRILL_PASSED"
  cp "$BACKUP_DIR/DRILL_PASSED" "$DRILL_MARKER"
  chmod 600 "$DRILL_MARKER"
  chown root:wheel "$DRILL_MARKER"
  log "Method drill restore test PASSED: $DRILL_MARKER"
fi
log "Test bundle kept for evidence (not deleted): $TEST_BUNDLE"
