#!/bin/bash
# Verify the installed headless LaunchDaemon architecture (not a cold-boot proof).
# Run in a real Terminal with standard sudo:
#   sudo /path/to/80-postinstall-verify.sh
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
# shellcheck source=common.sh
source "$SCRIPT_DIR/common.sh"
require_root_tty
require_assets
init_log "postinstall-verify"

FAIL=0
ok() { log "OK   $*"; }
bad() { log "FAIL $*"; FAIL=1; }

for label in $SYSTEM_LABELS; do
  if /bin/launchctl print "system/$label" >/dev/null 2>&1; then ok "system/$label loaded"; else bad "system/$label not loaded"; fi
done
UID_Q="$(/usr/bin/id -u quy)"
for label in $USER_AGENTS; do
  if /bin/launchctl print "gui/$UID_Q/$label" >/dev/null 2>&1; then bad "user agent still loaded in GUI session: $label"; else ok "user agent not loaded: $label"; fi
  if [[ -f "/Users/quy/Library/LaunchAgents/$label.plist" ]]; then bad "user agent plist still present: $label"; else ok "user agent plist absent from LaunchAgents: $label"; fi
done

if /usr/bin/pgrep -f '^/Applications/UTM\.app/Contents/MacOS/UTM( |$)' >/dev/null 2>&1; then bad "UTM.app process is running (GUI)"; else ok "UTM.app not running"; fi
if /usr/bin/pgrep -f '^/Applications/UTM\.app/Contents/XPCServices/QEMUHelper\.xpc/Contents/MacOS/QEMULauncher' >/dev/null 2>&1; then bad "UTM QEMULauncher process is running (not headless)"; else ok "UTM QEMULauncher not running"; fi

KEYSCAN="$(mktemp "${TMPDIR:-/tmp}/telar-postinstall-keyscan.XXXXXX")"
KEYLINE="$(mktemp "${TMPDIR:-/tmp}/telar-postinstall-key.XXXXXX")"
trap 'rm -f "$KEYSCAN" "$KEYLINE" 2>/dev/null || true' EXIT
ssh_ready=0
deadline=$(( $(date +%s) + 300 ))
while [[ $(date +%s) -lt $deadline ]]; do
  if /usr/bin/nc -z -w 2 127.0.0.1 2222 >/dev/null 2>&1 && \
     /usr/bin/nc -z -w 2 127.0.0.1 18765 >/dev/null 2>&1 && \
     /usr/bin/ssh-keyscan -T 3 -p 2222 127.0.0.1 > "$KEYSCAN" 2>/dev/null && \
     /usr/bin/grep -q ' ssh-ed25519 ' "$KEYSCAN"; then
    ssh_ready=1
    break
  fi
  sleep 2
done

tunnel_ready=0
tunnel_deadline=$(( $(date +%s) + 90 ))
while [[ $(date +%s) -lt $tunnel_deadline ]]; do
  if /usr/bin/pgrep -f "/usr/bin/ssh -N -T.*-p 2222" >/dev/null 2>&1; then
    tunnel_ready=1
    break
  fi
  sleep 2
done
if /usr/bin/pgrep -f "$AGENT/tools/qemu-headless-launcher" >/dev/null 2>&1; then ok "headless QEMU launcher process present"; else bad "headless QEMU launcher process absent"; fi
if /usr/bin/pgrep -f "$WRAPPER" >/dev/null 2>&1; then ok "headless VM wrapper present"; else bad "headless VM wrapper absent"; fi
if /usr/bin/pgrep -f "/usr/local/bin/node server.js" >/dev/null 2>&1; then ok "MCP node server present"; else bad "MCP node server absent"; fi
if [[ "$tunnel_ready" -eq 1 ]]; then ok "reverse tunnel SSH process present"; else bad "reverse tunnel SSH process absent after wait"; fi

if /usr/bin/nc -z -w 2 127.0.0.1 2222 >/dev/null 2>&1; then ok "headless guest SSH reachable on 127.0.0.1:2222"; else bad "127.0.0.1:2222 not reachable after wait"; fi
if /usr/bin/nc -z -w 2 127.0.0.1 18765 >/dev/null 2>&1; then ok "Mac MCP reachable on 127.0.0.1:18765"; else bad "127.0.0.1:18765 not reachable after wait"; fi
if [[ "$ssh_ready" -eq 1 ]]; then
  /usr/bin/grep -m1 ' ssh-ed25519 ' "$KEYSCAN" > "$KEYLINE"
  fp="$(/usr/bin/ssh-keygen -lf "$KEYLINE" | /usr/bin/awk '{print $2}')"
  expected="$(pinned_fingerprint)"
  if [[ "$fp" == "$expected" ]]; then ok "headless guest host key matches pinned fingerprint $fp"; else bad "headless guest host key mismatch: got $fp expected $expected"; fi
else
  bad "could not obtain ed25519 host key from 127.0.0.1:2222 within wait"
fi

log "Tunnel log tail:"
tail -n 12 "$AGENT/logs/tunnel-headless.log" 2>/dev/null | while IFS= read -r line; do log "  $line"; done
if [[ "$FAIL" -ne 0 ]]; then
  log "POSTINSTALL VERIFY FAILED"
  exit 1
fi
log "POSTINSTALL VERIFY PASSED (user-level/headless process check; cold boot and iPhone still require separate evidence)"
