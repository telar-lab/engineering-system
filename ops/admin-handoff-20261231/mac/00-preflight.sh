#!/bin/bash
# Read-only Mac preflight. No root needed; safe to run as quy (Terminal or MCP).
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
# shellcheck source=common.sh
source "$SCRIPT_DIR/common.sh"
require_assets

FAIL=0
ok()   { printf 'OK   %s\n' "$*"; }
bad()  { printf 'FAIL %s\n' "$*" >&2; FAIL=1; }
warn() { printf 'WARN %s\n' "$*"; }

log "Mac preflight started as $(id -un) uid=$(id -u)"
[[ "$(uname -s)" == "Darwin" ]] && ok "macOS host" || bad "not macOS"
id -u quy >/dev/null 2>&1 && ok "user quy exists" || bad "user quy missing"

for p in "$UTM_APP" "$UTM_CTL" "$QEMU_DYLIB" "$LAUNCHER" "$AGENT/server.js" /usr/local/bin/node /usr/bin/python3 /usr/bin/security /usr/bin/ssh-keygen /usr/bin/ditto /usr/bin/shasum /usr/bin/ssh-keyscan /usr/bin/nc /usr/bin/plutil /usr/sbin/lsof; do
  [[ -e "$p" ]] && ok "dependency present: $p" || bad "missing dependency: $p"
done
if /usr/bin/codesign --verify --strict "$LAUNCHER" >/dev/null 2>&1; then
  ok "qemu-headless-launcher code signature valid"
else
  bad "qemu-headless-launcher code signature invalid"
fi

for p in "$CANON_BUNDLE" "$CANON_DISK" "$KNOWN_HOSTS"; do
  [[ -e "$p" ]] && ok "canonical path present: $p" || bad "missing canonical path: $p"
done
[[ -d "$BACKUP_PARENT" ]] && ok "backup parent present: $BACKUP_PARENT" || bad "backup parent missing: $BACKUP_PARENT"

for plist in "$ASSETS_DIR"/*.plist; do
  if /usr/bin/plutil -lint "$plist" >/dev/null 2>&1; then ok "plist lint: $(basename "$plist")"; else bad "invalid plist: $plist"; fi
done
for script in "$SCRIPT_DIR"/*.sh "$ASSETS_DIR"/*.sh "$ASSETS_DIR/rotate-logs.sh"; do
  [[ -f "$script" ]] || continue
  if /bin/bash -n "$script"; then ok "shell syntax: $(basename "$script")"; else bad "shell syntax error: $script"; fi
done
if /usr/bin/python3 -c 'import ast,sys; ast.parse(open(sys.argv[1], encoding="utf-8").read(), filename=sys.argv[1])' "$ASSETS_DIR/run-headless-vm.py"; then
  ok "python syntax: run-headless-vm.py"
else
  bad "python syntax error: run-headless-vm.py"
fi

if [[ -s "$KNOWN_HOSTS" ]] && /usr/bin/ssh-keygen -lf "$KNOWN_HOSTS" >/dev/null 2>&1; then
  fp="$(pinned_fingerprint)"
  if [[ "$fp" == "SHA256:1+X3dDkP4pouJSp7vCGGAfkRKZGuf208c4gFIdGn9oE" ]]; then
    ok "pinned host key fingerprint matches expected Ubuntu ED25519 key ($fp)"
  else
    bad "pinned host key fingerprint unexpected: $fp"
  fi
else
  bad "pinned known_hosts missing/unparseable: $KNOWN_HOSTS"
fi

if [[ -f "$KEY" ]]; then
  u="$(/usr/bin/stat -f '%Su' "$KEY" 2>/dev/null || true)"
  m="$(/usr/bin/stat -f '%Lp' "$KEY" 2>/dev/null || true)"
  [[ "$u" == "quy" && "$m" == "600" ]] && ok "tunnel key owner/mode quy:600" || bad "tunnel key owner/mode is $u:$m (expected quy:600)"
  if /usr/bin/ssh-keygen -y -P "" -f "$KEY" >/dev/null 2>&1; then
    bad "tunnel key has empty passphrase"
  else
    ok "tunnel key has non-empty passphrase"
  fi
  if /usr/bin/ssh-keygen -lf "$KEY_PUB" >/dev/null 2>&1; then ok "tunnel public key present"; else bad "tunnel public key missing/invalid"; fi
else
  warn "tunnel key not created yet: $KEY (run 10-create-tunnel-key.sh with sudo)"
fi

if /usr/bin/security find-generic-password -a "$KEYCHAIN_ACCOUNT" -s "$KEYCHAIN_SERVICE" /Library/Keychains/System.keychain >/dev/null 2>&1; then
  ok "System Keychain item exists: $KEYCHAIN_SERVICE"
else
  warn "System Keychain item missing: $KEYCHAIN_SERVICE (run 10-create-tunnel-key.sh with sudo)"
fi

if [[ -d "$CANON_BUNDLE" ]]; then
  avail_kib="$(/bin/df -Pk "$BACKUP_PARENT" | /usr/bin/awk 'NR==2 {print $4}')"
  src_kib="$(/usr/bin/du -sk "$CANON_BUNDLE" | /usr/bin/awk '{print $1}')"
  need_kib=$((src_kib * 2 + 5 * 1024 * 1024))
  if [[ "${avail_kib:-0}" -ge "$need_kib" ]]; then
    ok "free space ${avail_kib} KiB covers canonical backup + restore test copy + 5 GiB margin (need ${need_kib} KiB)"
  else
    warn "free space ${avail_kib} KiB is below ${need_kib} KiB needed for canonical backup + restore test + 5 GiB margin"
  fi
fi

if [[ -x "$UTM_CTL" ]]; then
  st="$("$UTM_CTL" status "$CANON_UUID" 2>&1 || true)"
  printf 'INFO canonical utmctl status: %s\n' "$st"
fi
if /usr/bin/pgrep -f '^/Applications/UTM\.app/Contents/MacOS/UTM( |$)' >/dev/null 2>&1; then
  warn "UTM.app currently running (expected before Stage B; stop script will shut VM down)"
else
  ok "UTM.app not running"
fi
if [[ -x "$UTM_CTL" ]] && "$UTM_CTL" help clone >/dev/null 2>&1; then ok "utmctl available"; else warn "utmctl not executable or help failed"; fi
if [[ -d "$DRILL_MARKER" ]]; then bad "unexpected directory at drill marker path: $DRILL_MARKER"; fi
if [[ -f "$DRILL_MARKER" ]]; then ok "method drill marker exists: $DRILL_MARKER"; else warn "method drill not yet completed; 20-stop-canonical-vm.sh will refuse until it is"; fi

if [[ "$FAIL" -ne 0 ]]; then
  log "Mac preflight FAILED"
  exit 1
fi
log "Mac preflight PASSED (warnings do not block preflight but must be resolved before the relevant step)"
