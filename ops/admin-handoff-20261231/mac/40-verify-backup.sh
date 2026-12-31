#!/bin/bash
# Independent verification of a stopped-VM backup manifest.
# Run in a real Terminal with standard sudo:
#   sudo /path/to/40-verify-backup.sh --backup <backup-dir>
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
# shellcheck source=common.sh
source "$SCRIPT_DIR/common.sh"
require_root_tty
require_assets
init_log "verify-backup"

BACKUP_DIR=""
while [[ $# -gt 0 ]]; do
  case "$1" in
    --backup) [[ $# -ge 2 ]] || die "--backup needs a path"; BACKUP_DIR="$2"; shift 2 ;;
    -h|--help) echo "Usage: sudo $0 --backup <backup-dir>"; exit 0 ;;
    *) die "Unknown argument: $1" ;;
  esac
done
[[ -n "$BACKUP_DIR" ]] || BACKUP_DIR="$(latest_canonical_backup || true)"
[[ -n "$BACKUP_DIR" && -d "$BACKUP_DIR" ]] || die "Backup directory not found. Pass --backup <dir>."
[[ -f "$BACKUP_DIR/BACKUP_VERIFIED" ]] || die "Backup lacks BACKUP_VERIFIED marker: $BACKUP_DIR"
[[ -f "$BACKUP_DIR/meta/manifest-source.sha256" && -f "$BACKUP_DIR/meta/manifest-backup.sha256" && -f "$BACKUP_DIR/meta/backup.env" ]] || die "Backup metadata incomplete: $BACKUP_DIR"
BUNDLE="$(meta_get "$BACKUP_DIR/meta/backup.env" BACKUP_BUNDLE)"
[[ -d "$BUNDLE" ]] || die "Backup bundle path missing: $BUNDLE"
MODE="$(meta_get "$BACKUP_DIR/meta/backup.env" MODE)"
EXPECTED_DISK_SHA="$(meta_get "$BACKUP_DIR/meta/backup.env" SOURCE_DISK_SHA256)"
DISK_REL="Data/$DISK_NAME"

log "Verifying backup: $BACKUP_DIR (mode=${MODE:-unknown})"
rm -f "$BACKUP_DIR/VERIFY_PASSED"
if ! manifest_bundle "$BUNDLE" > "$BACKUP_DIR/meta/manifest-verify-now.sha256"; then
  die "Could not compute current backup manifest; refusing to mark verified."
fi
if ! /usr/bin/cmp -s "$BACKUP_DIR/meta/manifest-backup.sha256" "$BACKUP_DIR/meta/manifest-verify-now.sha256"; then
  die "Backup manifest mismatch: backup files do not match recorded manifest."
fi
if ! /usr/bin/cmp -s "$BACKUP_DIR/meta/manifest-source.sha256" "$BACKUP_DIR/meta/manifest-backup.sha256"; then
  die "Source vs backup manifest mismatch."
fi
ACTUAL_DISK_SHA="$(/usr/bin/awk -v f="$DISK_REL" '$2==f {print $1}' "$BACKUP_DIR/meta/manifest-verify-now.sha256")"
[[ -n "$ACTUAL_DISK_SHA" ]] || die "Disk hash not found in manifest."
[[ "$ACTUAL_DISK_SHA" == "$EXPECTED_DISK_SHA" ]] || die "Disk hash differs from recorded source disk hash."
printf '%s\n' "VERIFY_PASSED_UTC=$(date -u +%Y%m%dT%H%M%SZ)" "DISK_SHA256=$ACTUAL_DISK_SHA" > "$BACKUP_DIR/VERIFY_PASSED"
chmod 600 "$BACKUP_DIR/VERIFY_PASSED"
chown root:wheel "$BACKUP_DIR/VERIFY_PASSED"
log "Backup verification PASS: $BACKUP_DIR"
log "Disk SHA256: $ACTUAL_DISK_SHA"
