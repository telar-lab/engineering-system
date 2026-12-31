#!/bin/bash
# Restore the canonical VM bundle from a verified canonical backup.
# Requires no UTM/QEMU access to the canonical disk. Preserves the current bundle
# by renaming it to pre-restore-canonical-<stamp>.utm before replacement.
# Run in a real Terminal with standard sudo:
#   sudo /path/to/91-restore-canonical-vm.sh --backup <canonical-backup-dir>
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
# shellcheck source=common.sh
source "$SCRIPT_DIR/common.sh"
require_root_tty
require_assets
init_log "restore-canonical-vm"

BACKUP_DIR=""
while [[ $# -gt 0 ]]; do
  case "$1" in
    --backup) [[ $# -ge 2 ]] || die "--backup needs a path"; BACKUP_DIR="$2"; shift 2 ;;
    -h|--help) echo "Usage: sudo $0 --backup <canonical-backup-dir>"; exit 0 ;;
    *) die "Unknown argument: $1" ;;
  esac
done
if [[ -z "$BACKUP_DIR" ]]; then BACKUP_DIR="$(latest_canonical_backup || true)"; fi
[[ -n "$BACKUP_DIR" && -d "$BACKUP_DIR" ]] || die "Canonical backup directory not found. Pass --backup <dir>."
[[ -f "$BACKUP_DIR/BACKUP_VERIFIED" && -f "$BACKUP_DIR/VERIFY_PASSED" ]] || die "Backup lacks verification markers: $BACKUP_DIR"
META="$BACKUP_DIR/meta/backup.env"
[[ -f "$META" ]] || die "Missing backup metadata: $META"
[[ "$(meta_get "$META" SOURCE_BUNDLE)" == "$CANON_BUNDLE" ]] || die "Backup is not a canonical backup."
[[ "$(meta_get "$META" MODE)" == "canonical" ]] || die "Backup mode is not canonical."
BUNDLE="$(meta_get "$META" BACKUP_BUNDLE)"
[[ -d "$BUNDLE" ]] || die "Backup bundle missing: $BUNDLE"
require_utm_not_running
assert_bundle_stopped "$CANON_BUNDLE" "$CANON_DISK"

log "Re-verifying backup manifest before restore (no source modification)"
TMP_MAN="$(mktemp "${TMPDIR:-/tmp}/telar-restore-man.XXXXXX")"
trap 'rm -f "$TMP_MAN" 2>/dev/null || true' EXIT
manifest_bundle "$BUNDLE" > "$TMP_MAN"
if ! /usr/bin/cmp -s "$TMP_MAN" "$BACKUP_DIR/meta/manifest-backup.sha256" || ! /usr/bin/cmp -s "$BACKUP_DIR/meta/manifest-source.sha256" "$BACKUP_DIR/meta/manifest-backup.sha256"; then
  die "Backup verification failed during restore; refusing to overwrite canonical VM."
fi
avail_kib="$(/bin/df -Pk "$BACKUP_PARENT" | /usr/bin/awk 'NR==2 {print $4}')"
src_kib="$(/usr/bin/du -sk "$BUNDLE" | /usr/bin/awk '{print $1}')"
[[ "$avail_kib" -ge $((src_kib + 5 * 1024 * 1024)) ]] || die "Insufficient free space for restore copy."
STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
PRE_RESTORE="$BACKUP_PARENT/pre-restore-canonical-$STAMP.utm"
[[ -e "$PRE_RESTORE" ]] && die "Pre-restore safety path already exists: $PRE_RESTORE"
PARTIAL="$CANON_BUNDLE.partial.$$"
log "Preserving current canonical bundle by rename: $PRE_RESTORE"
mv "$CANON_BUNDLE" "$PRE_RESTORE"
if ! /usr/bin/ditto "$BUNDLE" "$PARTIAL"; then
  mv "$PRE_RESTORE" "$CANON_BUNDLE" 2>/dev/null || true
  die "Copy from backup failed; original canonical bundle restored by rename. Partial: $PARTIAL"
fi
chown -R quy:staff "$PARTIAL"
chmod -R u+rwX,go-rwx "$PARTIAL"
mv "$PARTIAL" "$CANON_BUNDLE"
manifest_bundle "$CANON_BUNDLE" > "$TMP_MAN"
if ! /usr/bin/cmp -s "$TMP_MAN" "$BACKUP_DIR/meta/manifest-backup.sha256"; then
  FAILED="$BACKUP_PARENT/failed-restore-canonical-$STAMP.utm"
  mv "$CANON_BUNDLE" "$FAILED" 2>/dev/null || true
  mv "$PRE_RESTORE" "$CANON_BUNDLE" 2>/dev/null || true
  die "Restored bundle manifest mismatch; restored previous bundle by rename. Failed copy: $FAILED"
fi
chown -R root:wheel "$BACKUP_DIR" 2>/dev/null || true
log "Canonical VM restored and manifest-verified: $CANON_BUNDLE"
log "Previous canonical bundle preserved at: $PRE_RESTORE"
log "Do not start UTM until you choose the next recovery/cutover step."
