#!/bin/bash
# Roll back the system LaunchDaemon install to the pre-install backup.
# Run in a real Terminal with standard sudo:
#   sudo /path/to/90-rollback-launchdaemons.sh --backup <headless-install-dir>
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
# shellcheck source=common.sh
source "$SCRIPT_DIR/common.sh"
require_root_tty
require_assets
init_log "rollback-launchdaemons"

BACKUP_DIR=""
while [[ $# -gt 0 ]]; do
  case "$1" in
    --backup) [[ $# -ge 2 ]] || die "--backup needs a path"; BACKUP_DIR="$2"; shift 2 ;;
    -h|--help) echo "Usage: sudo $0 --backup <headless-install-dir>"; exit 0 ;;
    *) die "Unknown argument: $1" ;;
  esac
done
if [[ -z "$BACKUP_DIR" ]]; then
  BACKUP_DIR="$(ls -dt "$BACKUP_PARENT"/headless-install-* 2>/dev/null | head -n 1 || true)"
fi
[[ -n "$BACKUP_DIR" && -d "$BACKUP_DIR" ]] || die "Install backup directory not found. Pass --backup <dir>."
[[ -f "$BACKUP_DIR/install.env" ]] || die "Missing install.env in backup: $BACKUP_DIR"
STAMP="$(meta_get "$BACKUP_DIR/install.env" STAMP)"
[[ -n "$STAMP" ]] || die "Cannot read backup stamp."
UID_Q="$(/usr/bin/id -u quy)"
log "Rolling back system LaunchDaemons using backup: $BACKUP_DIR"

# Stop all new system/user jobs first, then restore files BEFORE bootstrapping
# anything so restored daemons cannot start with the newly installed files.
for label in $SYSTEM_LABELS; do
  /bin/launchctl bootout "system/$label" >/dev/null 2>&1 || true
done
for label in $USER_AGENTS; do
  /bin/launchctl bootout "gui/$UID_Q/$label" >/dev/null 2>&1 || true
done
deadline=$(( $(date +%s) + 30 ))
while /usr/bin/pgrep -f "$WRAPPER" >/dev/null 2>&1 && [[ $(date +%s) -lt $deadline ]]; do
  sleep 1
done
if /usr/bin/pgrep -f "$WRAPPER" >/dev/null 2>&1; then
  log "WARN: headless wrapper still present after bootout; inspect before restarting old agents"
fi

for rel in run-headless-vm.py rotate-logs.sh headless-launchdaemons/start-reverse-tunnel-headless.sh headless-launchdaemons/headless-ssh-askpass.sh headless-launchdaemons/com.telar.headless-vm.plist headless-launchdaemons/com.telar.mac-agent-mcp.plist headless-launchdaemons/com.telar.mac-agent-tunnel.plist headless-launchdaemons/com.telar.log-maintenance.plist; do
  if [[ -f "$BACKUP_DIR/agent-files/$rel" ]]; then
    dest="$AGENT/$rel"
    if [[ "$rel" == headless-launchdaemons/com.telar.*.plist ]]; then
      install -o quy -g staff -m 644 "$BACKUP_DIR/agent-files/$rel" "$dest"
    elif [[ "$rel" == headless-launchdaemons/*.sh ]]; then
      install -o quy -g staff -m 700 "$BACKUP_DIR/agent-files/$rel" "$dest"
    else
      install -o quy -g staff -m 755 "$BACKUP_DIR/agent-files/$rel" "$dest"
    fi
  fi
done

for label in $SYSTEM_LABELS; do
  if [[ -f "$BACKUP_DIR/system-plists/$label.plist" ]]; then
    install -o root -g wheel -m 644 "$BACKUP_DIR/system-plists/$label.plist" "/Library/LaunchDaemons/$label.plist"
    /bin/launchctl bootstrap system "/Library/LaunchDaemons/$label.plist" >/dev/null 2>&1 || log "WARN: could not bootstrap restored system/$label"
    log "Restored original system plist: $label"
  else
    rm -f "/Library/LaunchDaemons/$label.plist"
    log "Removed newly installed system plist (none existed before): $label"
  fi
done

for label in $USER_AGENTS; do
  if [[ -f "$BACKUP_DIR/user-agents/$label.plist" ]]; then
    install -o quy -g staff -m 644 "$BACKUP_DIR/user-agents/$label.plist" "/Users/quy/Library/LaunchAgents/$label.plist"
    rm -f "/Users/quy/Library/LaunchAgents-disabled/$label.plist.disabled-headless-$STAMP"
    if [[ "$label" == "com.telar.mac-agent-mcp" || "$label" == "com.telar.mac-agent-tunnel" || "$label" == "com.telar.log-maintenance" ]]; then
      /bin/launchctl bootstrap "gui/$UID_Q" "/Users/quy/Library/LaunchAgents/$label.plist" >/dev/null 2>&1 || log "WARN: could not bootstrap restored user agent $label"
    fi
    log "Restored user LaunchAgent: $label"
  fi
done

if [[ -d "$BACKUP_DIR/gui-restore/ByHost" ]]; then
  for f in "$BACKUP_DIR/gui-restore/ByHost"/*.plist; do
    [[ -f "$f" ]] || continue
    cp -p "$f" "/Users/quy/Library/Preferences/ByHost/$(basename "$f")"
    chown quy:staff "/Users/quy/Library/Preferences/ByHost/$(basename "$f")"
  done
fi
if [[ -f "$BACKUP_DIR/gui-restore/com.apple.loginwindow.plist" ]]; then
  cp -p "$BACKUP_DIR/gui-restore/com.apple.loginwindow.plist" "/Users/quy/Library/Preferences/com.apple.loginwindow.plist"
  chown quy:staff "/Users/quy/Library/Preferences/com.apple.loginwindow.plist"
fi

log "Rollback complete. UTM autostart agent was restored but not bootstrapped; start/stop VMs manually as needed."
log "Verify old user agents and listeners; MCP/tunnel restoration may require the logged-in session."
