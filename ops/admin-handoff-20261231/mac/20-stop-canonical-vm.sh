#!/bin/bash
# Safely stop the canonical UTM VM and quit UTM, after stopping any active QEMU/UTM
# access to the canonical disk. Requires the method-drill marker before running.
# Run in a real Terminal with standard sudo:
#   sudo /path/to/20-stop-canonical-vm.sh
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
# shellcheck source=common.sh
source "$SCRIPT_DIR/common.sh"
require_root_tty
require_assets
init_log "stop-canonical-vm"

[[ -f "$DRILL_MARKER" ]] || die "Backup/restore method drill has not passed. Run a stopped-bundle drill with 30-backup-vm.sh and 50-restore-test.sh first; marker missing: $DRILL_MARKER"
drill_backup="$(meta_get "$DRILL_MARKER" BACKUP_DIR)"
[[ -n "$drill_backup" && -f "$drill_backup/DRILL_PASSED" ]] || die "Drill marker is invalid or referenced backup lacks DRILL_PASSED: ${drill_backup:-unset}"
[[ -d "$CANON_BUNDLE" ]] || die "Canonical bundle missing: $CANON_BUNDLE"
[[ -f "$CANON_DISK" ]] || die "Canonical disk missing: $CANON_DISK"

if ! /usr/bin/pgrep -f '^/Applications/UTM\.app/Contents/MacOS/UTM( |$)' >/dev/null 2>&1 && [[ -z "$(disk_user_pids "$CANON_DISK" || true)" ]] && ! /usr/sbin/lsof -t -- "$CANON_DISK" >/dev/null 2>&1; then
  log "Canonical VM/disk is already not running and UTM is not running."
  sync
  exit 0
fi

if [[ -n "$(disk_user_pids "$CANON_DISK" || true)" ]] || /usr/sbin/lsof -t -- "$CANON_DISK" >/dev/null 2>&1; then
  log "Requesting graceful guest powerdown via utmctl stop --request $CANON_UUID"
  "$UTM_CTL" stop --request "$CANON_UUID" || die "utmctl stop --request failed; inspect UTM/VM state manually and do not force-copy the disk."
  deadline=$(( $(date +%s) + 180 ))
  while [[ $(date +%s) -lt $deadline ]]; do
    if [[ -z "$(disk_user_pids "$CANON_DISK" || true)" ]] && ! /usr/sbin/lsof -t -- "$CANON_DISK" >/dev/null 2>&1; then
      break
    fi
    sleep 2
  done
  if [[ -n "$(disk_user_pids "$CANON_DISK" || true)" ]] || /usr/sbin/lsof -t -- "$CANON_DISK" >/dev/null 2>&1; then
    die "Canonical disk is still open/in use after 180s. Do not copy it; inspect UTM and retry."
  fi
  log "Guest disk released after powerdown request."
fi

if /usr/bin/pgrep -f '^/Applications/UTM\.app/Contents/MacOS/UTM( |$)' >/dev/null 2>&1; then
  log "Quitting UTM.app gracefully as quy"
  /usr/bin/sudo -H -u quy /usr/bin/osascript -e 'tell application "UTM" to quit' >/dev/null 2>&1 || true
  deadline=$(( $(date +%s) + 15 ))
  while [[ $(date +%s) -lt $deadline ]] && /usr/bin/pgrep -f '^/Applications/UTM\.app/Contents/MacOS/UTM( |$)' >/dev/null 2>&1; do
    sleep 1
  done
fi
if /usr/bin/pgrep -f '^/Applications/UTM\.app/Contents/MacOS/UTM( |$)' >/dev/null 2>&1; then
  log "UTM.app still present; sending TERM to UTM.app"
  /usr/bin/pkill -TERM -f '^/Applications/UTM\.app/Contents/MacOS/UTM( |$)' || true
  deadline=$(( $(date +%s) + 15 ))
  while [[ $(date +%s) -lt $deadline ]] && /usr/bin/pgrep -f '^/Applications/UTM\.app/Contents/MacOS/UTM( |$)' >/dev/null 2>&1; do
    sleep 1
  done
fi
if /usr/bin/pgrep -f '^/Applications/UTM\.app/Contents/MacOS/UTM( |$)' >/dev/null 2>&1; then
  die "UTM.app did not exit; refusing to proceed to backup."
fi
if [[ -n "$(disk_user_pids "$CANON_DISK" || true)" ]] || /usr/sbin/lsof -t -- "$CANON_DISK" >/dev/null 2>&1; then
  die "Canonical disk still in use after stopping UTM; refusing to proceed."
fi
sync
log "Canonical VM stopped; UTM not running; canonical disk not open. Backup step may now run."
