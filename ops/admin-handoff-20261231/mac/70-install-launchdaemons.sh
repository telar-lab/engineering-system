#!/bin/bash
# Install the no-login system LaunchDaemon architecture after backup + restore proof.
# Run in a real Terminal with standard sudo:
#   sudo /path/to/70-install-launchdaemons.sh
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
# shellcheck source=common.sh
source "$SCRIPT_DIR/common.sh"
require_root_tty
require_assets
init_log "install-launchdaemons"

# --- Preflight: all gates before any mutation ---
if [[ -d "$CANON_BUNDLE" ]]; then :; else die "Canonical bundle missing: $CANON_BUNDLE"; fi
require_utm_not_running
assert_bundle_stopped "$CANON_BUNDLE" "$CANON_DISK"

BACKUP_DIR="$(latest_proven_canonical_backup || true)"
[[ -n "$BACKUP_DIR" && -d "$BACKUP_DIR" ]] || die "No canonical backup directory with BACKUP_VERIFIED + VERIFY_PASSED + RESTORE_TEST_PASSED found; run backup/verify/restore-test first."
for marker in BACKUP_VERIFIED VERIFY_PASSED RESTORE_TEST_PASSED; do
  [[ -f "$BACKUP_DIR/$marker" ]] || die "Required proof marker missing: $BACKUP_DIR/$marker"
done
META="$BACKUP_DIR/meta/backup.env"
[[ -f "$META" ]] || die "Missing backup metadata: $META"
[[ "$(meta_get "$META" SOURCE_BUNDLE)" == "$CANON_BUNDLE" ]] || die "Latest backup was not made from the canonical bundle."
EXPECTED_DISK_SHA="$(meta_get "$META" SOURCE_DISK_SHA256)"
[[ -n "$EXPECTED_DISK_SHA" ]] || die "Missing recorded disk hash in backup metadata."
log "Verifying current stopped canonical disk matches verified backup hash (this may take a few minutes)"
ACTUAL_DISK_SHA="$(/usr/bin/shasum -a 256 "$CANON_DISK" | /usr/bin/awk '{print $1}')"
[[ "$ACTUAL_DISK_SHA" == "$EXPECTED_DISK_SHA" ]] || die "Canonical disk changed since verified backup. Redo stop/backup/verify/restore-test, and keep the VM stopped until cutover."

for p in "$KEY" "$KEY_PUB" "$KNOWN_HOSTS" "$LAUNCHER" "$AGENT/server.js" /usr/local/bin/node "$QEMU_DYLIB"; do
  [[ -e "$p" ]] || die "Missing required path: $p"
done
[[ "$(/usr/bin/stat -f '%Su' "$KEY")" == "quy" ]] || die "Tunnel key must be owned by quy: $KEY"
[[ "$(/usr/bin/stat -f '%Lp' "$KEY")" == "600" ]] || die "Tunnel key mode must be 600: $KEY"
if /usr/bin/ssh-keygen -y -P "" -f "$KEY" >/dev/null 2>&1; then die "Tunnel key has empty passphrase: $KEY"; fi
if ! /usr/bin/ssh-keygen -lf "$KEY" >/dev/null 2>&1; then die "Cannot parse tunnel key: $KEY"; fi
if ! /usr/bin/security find-generic-password -a "$KEYCHAIN_ACCOUNT" -s "$KEYCHAIN_SERVICE" /Library/Keychains/System.keychain >/dev/null 2>&1; then
  die "System Keychain item missing: $KEYCHAIN_SERVICE"
fi
if ! /usr/bin/ssh-keygen -lf "$KNOWN_HOSTS" >/dev/null 2>&1 || [[ ! -s "$KNOWN_HOSTS" ]]; then die "Pinned known_hosts invalid: $KNOWN_HOSTS"; fi
EXPECTED_FP="SHA256:1+X3dDkP4pouJSp7vCGGAfkRKZGuf208c4gFIdGn9oE"
ACTUAL_PINNED_FP="$(pinned_fingerprint)"
[[ "$ACTUAL_PINNED_FP" == "$EXPECTED_FP" ]] || die "Pinned known_hosts fingerprint mismatch: got ${ACTUAL_PINNED_FP:-none}, expected $EXPECTED_FP"
if ! /usr/bin/codesign --verify --strict "$LAUNCHER" >/dev/null 2>&1; then die "Launcher code signature invalid: $LAUNCHER"; fi
for plist in "$ASSETS_DIR"/*.plist; do /usr/bin/plutil -lint "$plist" >/dev/null || die "Invalid plist: $plist"; done
for script in "$ASSETS_DIR"/*.sh "$ASSETS_DIR/rotate-logs.sh"; do [[ -f "$script" ]] && { /bin/bash -n "$script" || die "Shell syntax error: $script"; }; done
/usr/bin/python3 -c 'import ast,sys; ast.parse(open(sys.argv[1], encoding="utf-8").read(), filename=sys.argv[1])' "$ASSETS_DIR/run-headless-vm.py" || die "Python syntax error in run-headless-vm.py"
if /usr/bin/pgrep -f "$WRAPPER" >/dev/null 2>&1; then die "Headless wrapper already running; refusing duplicate install/start."; fi
avail_kib="$(/bin/df -Pk "$BACKUP_PARENT" | /usr/bin/awk 'NR==2 {print $4}')"
[[ "$avail_kib" -ge $((5 * 1024 * 1024)) ]] || die "Less than 5 GiB free on backup volume (${avail_kib} KiB); free space before cutover."
[[ -d "$BACKUP_PARENT" ]] || die "Backup parent missing: $BACKUP_PARENT"

# --- Backup existing installation before mutation ---
STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
INSTALL_BACKUP="$BACKUP_PARENT/headless-install-$STAMP"
mkdir -p "$INSTALL_BACKUP"/{staged-plists,system-plists,user-agents,gui-restore/ByHost,agent-files/headless-launchdaemons}
chown -R root:wheel "$INSTALL_BACKUP"
chmod -R go-rwx "$INSTALL_BACKUP"
cp -p "$ASSETS_DIR"/*.plist "$INSTALL_BACKUP/staged-plists/"
for label in $SYSTEM_LABELS; do
  if [[ -f "/Library/LaunchDaemons/$label.plist" ]]; then
    cp -p "/Library/LaunchDaemons/$label.plist" "$INSTALL_BACKUP/system-plists/"
    printf '%s\n' "$label" >> "$INSTALL_BACKUP/system-labels-present.txt"
  fi
done
for label in $USER_AGENTS; do
  if [[ -f "/Users/quy/Library/LaunchAgents/$label.plist" ]]; then
    cp -p "/Users/quy/Library/LaunchAgents/$label.plist" "$INSTALL_BACKUP/user-agents/"
    printf '%s\n' "$label" >> "$INSTALL_BACKUP/user-agents-present.txt"
  fi
done
for f in /Users/quy/Library/Preferences/ByHost/com.apple.loginwindow.*.plist; do
  [[ -f "$f" ]] && cp -p "$f" "$INSTALL_BACKUP/gui-restore/ByHost/"
done
[[ -f /Users/quy/Library/Preferences/com.apple.loginwindow.plist ]] && cp -p /Users/quy/Library/Preferences/com.apple.loginwindow.plist "$INSTALL_BACKUP/gui-restore/"
for rel in run-headless-vm.py rotate-logs.sh headless-launchdaemons/start-reverse-tunnel-headless.sh headless-launchdaemons/headless-ssh-askpass.sh headless-launchdaemons/com.telar.headless-vm.plist headless-launchdaemons/com.telar.mac-agent-mcp.plist headless-launchdaemons/com.telar.mac-agent-tunnel.plist headless-launchdaemons/com.telar.log-maintenance.plist; do
  [[ -f "$AGENT/$rel" ]] && { mkdir -p "$INSTALL_BACKUP/agent-files/$(dirname "$rel")"; cp -p "$AGENT/$rel" "$INSTALL_BACKUP/agent-files/$rel"; }
done
printf 'STAMP=%s\nBACKUP_DIR=%s\nCANONICAL_BACKUP=%s\n' "$STAMP" "$INSTALL_BACKUP" "$BACKUP_DIR" > "$INSTALL_BACKUP/install.env"
chmod 600 "$INSTALL_BACKUP/install.env"
chown -R root:wheel "$INSTALL_BACKUP"
log "Pre-install backup created: $INSTALL_BACKUP"

INSTALL_COMPLETE=0
on_exit() {
  local rc=$?
  if [[ "$rc" -ne 0 && "$INSTALL_COMPLETE" -eq 0 ]]; then
    log "ERROR: install failed (rc=$rc); attempting automatic rollback from $INSTALL_BACKUP"
    /bin/bash "$SCRIPT_DIR/90-rollback-launchdaemons.sh" --backup "$INSTALL_BACKUP" || log "WARN: automatic rollback also failed; run: sudo $SCRIPT_DIR/90-rollback-launchdaemons.sh --backup $INSTALL_BACKUP"
  fi
}
trap on_exit EXIT

# --- Sync updated agent assets (owner quy) ---
install -d -o quy -g staff -m 755 "$STABLE_HEADLESS"
install -o quy -g staff -m 755 "$ASSETS_DIR/run-headless-vm.py" "$WRAPPER"
install -o quy -g staff -m 755 "$ASSETS_DIR/rotate-logs.sh" "$ROTATE"
install -o quy -g staff -m 700 "$ASSETS_DIR/start-reverse-tunnel-headless.sh" "$STABLE_HEADLESS/start-reverse-tunnel-headless.sh"
install -o quy -g staff -m 700 "$ASSETS_DIR/headless-ssh-askpass.sh" "$STABLE_HEADLESS/headless-ssh-askpass.sh"
for label in $SYSTEM_LABELS; do
  install -o quy -g staff -m 644 "$ASSETS_DIR/$label.plist" "$STABLE_HEADLESS/$label.plist"
done

# --- Stop conflicting user agents and remove old system daemons ---
for label in $SYSTEM_LABELS; do
  /bin/launchctl bootout "system/$label" >/dev/null 2>&1 || true
done
UID_Q="$(/usr/bin/id -u quy)"
for label in $USER_AGENTS; do
  /bin/launchctl bootout "gui/$UID_Q/$label" >/dev/null 2>&1 || true
done
install -d -o root -g wheel -m 700 "/Users/quy/Library/LaunchAgents-disabled"
for label in $USER_AGENTS; do
  if [[ -f "/Users/quy/Library/LaunchAgents/$label.plist" ]]; then
    mv "/Users/quy/Library/LaunchAgents/$label.plist" "/Users/quy/Library/LaunchAgents-disabled/$label.plist.disabled-headless-$STAMP"
  fi
done
/usr/bin/sudo -H -u quy /usr/bin/defaults -currentHost write com.apple.loginwindow TALAppsToRelaunchAtLogin -array >/dev/null 2>&1 || log "WARN: could not update currentHost loginwindow preferences; run 60-clear-loginwindow.sh as quy."
/usr/bin/sudo -H -u quy /usr/bin/defaults write com.apple.loginwindow TALAppsToRelaunchAtLogin -array >/dev/null 2>&1 || log "WARN: could not update loginwindow preferences; run 60-clear-loginwindow.sh as quy."
/usr/bin/sudo -H -u quy /usr/bin/defaults write com.apple.loginwindow TALLogoutSavesState -bool false >/dev/null 2>&1 || true
log "NOTE: active loginwindow can repopulate TALAppsToRelaunchAtLogin; clear again immediately before physical power-off and verify after no-login cold boot."

# --- Prepare logs and install system plists ---
install -d -o quy -g staff -m 755 "$AGENT/logs" "$AGENT/run"
for logf in launchd-headless-vm.out launchd-headless-vm.err headless-vm.log headless-vm-qemu.log headless-vm-qemu-debug.log headless-vm-serial.log launchd-mcp.log launchd-mcp-error.log launchd-tunnel.log launchd-tunnel-error.log tunnel-headless.log log-maintenance.out log-maintenance.err; do
  if [[ ! -e "$AGENT/logs/$logf" ]]; then touch "$AGENT/logs/$logf"; fi
  chown quy:staff "$AGENT/logs/$logf"
  chmod 640 "$AGENT/logs/$logf"
done
for label in $SYSTEM_LABELS; do
  install -o root -g wheel -m 644 "$ASSETS_DIR/$label.plist" "/Library/LaunchDaemons/$label.plist"
  /bin/launchctl bootstrap system "/Library/LaunchDaemons/$label.plist" || die "launchctl bootstrap failed for $label. Roll back with: sudo $SCRIPT_DIR/90-rollback-launchdaemons.sh --backup $INSTALL_BACKUP"
done
sleep 3
for label in $SYSTEM_LABELS; do
  /bin/launchctl print "system/$label" >/dev/null || die "launchd label not loaded after install: $label. Roll back with: sudo $SCRIPT_DIR/90-rollback-launchdaemons.sh --backup $INSTALL_BACKUP"
done
chown -R root:wheel "$INSTALL_BACKUP"
log "Installed system LaunchDaemons; running post-install end-to-end verification before declaring cutover complete."
if ! /bin/bash "$SCRIPT_DIR/80-postinstall-verify.sh"; then
  die "Post-install verification failed; automatic rollback to $INSTALL_BACKUP will now run."
fi
INSTALL_COMPLETE=1
log "Cutover installed and post-install verification PASSED; run 60-clear-loginwindow.sh immediately before the physical no-login cold-boot tests."
log "Rollback backup: $INSTALL_BACKUP"
