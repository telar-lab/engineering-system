#!/bin/bash
# Consistent stopped-VM backup with manifest verification.
# Default source: canonical VM (requires canonical VM/UTM stopped).
# Drill example (canonical VM may keep running):
#   sudo ./30-backup-vm.sh --source-bundle /Users/quy/Library/Containers/com.utmapp.UTM/Data/Documents/telar-private-ci-backup-2026-12-17.utm --label drill
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
# shellcheck source=common.sh
source "$SCRIPT_DIR/common.sh"
require_root_tty
require_assets
init_log "backup-vm"

SOURCE_BUNDLE="$CANON_BUNDLE"
LABEL="canonical"
while [[ $# -gt 0 ]]; do
  case "$1" in
    --source-bundle) [[ $# -ge 2 ]] || die "--source-bundle needs a path"; SOURCE_BUNDLE="$2"; shift 2 ;;
    --label) [[ $# -ge 2 ]] || die "--label needs a value"; LABEL="$2"; shift 2 ;;
    -h|--help) echo "Usage: sudo $0 [--source-bundle PATH] [--label NAME]"; exit 0 ;;
    *) die "Unknown argument: $1" ;;
  esac
done
[[ "$LABEL" =~ ^[A-Za-z0-9._-]+$ ]] || die "Invalid label: $LABEL"
SOURCE_BUNDLE="$(cd "$SOURCE_BUNDLE" 2>/dev/null && pwd)" || die "Source bundle not found: $SOURCE_BUNDLE"
CANON_REAL="$(cd "$CANON_BUNDLE" 2>/dev/null && pwd -P || true)"
SOURCE_REAL="$(cd "$SOURCE_BUNDLE" 2>/dev/null && pwd -P || true)"
if [[ -n "$CANON_REAL" && "$SOURCE_REAL" == "$CANON_REAL" ]]; then
  MODE="canonical"
  SOURCE_BUNDLE="$CANON_BUNDLE"
else
  MODE="drill"
fi
DISK="$SOURCE_BUNDLE/Data/$DISK_NAME"
[[ -d "$SOURCE_BUNDLE" ]] || die "Source bundle not a directory: $SOURCE_BUNDLE"
[[ -f "$DISK" ]] || die "Source disk missing: $DISK"
[[ -f "$SOURCE_BUNDLE/Data/efi_vars.fd" ]] || die "Source efi_vars.fd missing"
[[ -f "$SOURCE_BUNDLE/config.plist" ]] || die "Source config.plist missing"
/usr/bin/plutil -lint "$SOURCE_BUNDLE/config.plist" >/dev/null || die "Source config.plist is not a valid plist"

if [[ "$MODE" == "canonical" ]]; then
  require_utm_not_running
fi
assert_bundle_stopped "$SOURCE_BUNDLE" "$DISK"

STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
DEST="$BACKUP_PARENT/vm-independent-${STAMP}-${MODE}"
[[ -e "$DEST" || -e "$DEST.partial.$$" ]] && die "Destination already exists: $DEST"
mkdir -p "$BACKUP_PARENT"
avail_kib="$(/bin/df -Pk "$BACKUP_PARENT" | /usr/bin/awk 'NR==2 {print $4}')"
src_kib="$(/usr/bin/du -sk "$SOURCE_BUNDLE" | /usr/bin/awk '{print $1}')"
need_kib=$((src_kib + 5 * 1024 * 1024))
[[ "$avail_kib" -ge "$need_kib" ]] || die "Insufficient free space: available ${avail_kib} KiB, need ${need_kib} KiB (source + 5 GiB margin)."

log "Backup mode=$MODE source=$SOURCE_BUNDLE destination=$DEST"
log "Free space before copy: ${avail_kib} KiB; source size: ${src_kib} KiB"

TMP_MANIFEST="$(mktemp "${TMPDIR:-/tmp}/telar-src-manifest.XXXXXX")"
cleanup() { rm -f "$TMP_MANIFEST" 2>/dev/null || true; }
trap cleanup EXIT

if ! manifest_bundle "$SOURCE_BUNDLE" > "$TMP_MANIFEST"; then
  die "Failed to build source manifest."
fi
SOURCE_DISK_SHA="$(/usr/bin/awk -v f="Data/$DISK_NAME" '$2==f {print $1}' "$TMP_MANIFEST")"
[[ -n "$SOURCE_DISK_SHA" ]] || die "Could not find source disk hash in manifest."

PARTIAL_ROOT="$DEST.partial.$$"
PARTIAL_BUNDLE="$PARTIAL_ROOT/bundle"
mkdir -p "$PARTIAL_ROOT"
chmod 700 "$PARTIAL_ROOT"
log "Copying stopped bundle with ditto to $PARTIAL_BUNDLE"
if ! /usr/bin/ditto "$SOURCE_BUNDLE" "$PARTIAL_BUNDLE"; then
  die "ditto copy failed; partial copy left for inspection at $PARTIAL_ROOT"
fi
chmod -R go-rwx "$PARTIAL_BUNDLE"
chown -R root:wheel "$PARTIAL_BUNDLE"

# Verify source did not become active during copy.
if [[ -n "$(disk_user_pids "$DISK" || true)" ]] || /usr/sbin/lsof -t -- "$DISK" >/dev/null 2>&1; then
  die "Source disk became active during copy; leaving partial copy at $PARTIAL_ROOT and refusing to verify it."
fi
mv "$PARTIAL_ROOT" "$DEST"
chown -R root:wheel "$DEST"
chmod 700 "$DEST"
mkdir -p "$DEST/meta"
chmod 700 "$DEST/meta"

cp "$TMP_MANIFEST" "$DEST/meta/manifest-source.sha256"
if ! manifest_bundle "$DEST/bundle" > "$DEST/meta/manifest-backup.sha256"; then
  printf 'FAILED: could not build backup manifest\n' > "$DEST/BACKUP_FAILED"
  exit 1
fi
if ! /usr/bin/cmp -s "$DEST/meta/manifest-source.sha256" "$DEST/meta/manifest-backup.sha256"; then
  printf 'FAILED: source and backup manifests differ\n' > "$DEST/BACKUP_FAILED"
  exit 1
fi

cat > "$DEST/meta/backup.env" <<EOF
MODE=$MODE
LABEL=$LABEL
CREATED_UTC=$STAMP
SOURCE_BUNDLE=$SOURCE_BUNDLE
DISK_NAME=$DISK_NAME
SOURCE_DISK_SHA256=$SOURCE_DISK_SHA
BACKUP_BUNDLE=$DEST/bundle
EOF
chmod 600 "$DEST/meta/backup.env"
printf '%s\n' "BACKUP_VERIFIED_UTC=$STAMP" "SOURCE_DISK_SHA256=$SOURCE_DISK_SHA" > "$DEST/BACKUP_VERIFIED"
chmod 600 "$DEST/BACKUP_VERIFIED"
chown -R root:wheel "$DEST"
log "Backup verified: $DEST (bundle at $DEST/bundle)"
log "Manifest file count: $(wc -l < "$DEST/meta/manifest-backup.sha256" | tr -d ' ')"
log "Disk SHA256: $SOURCE_DISK_SHA"
log "Next: run 40-verify-backup.sh --backup $DEST"
