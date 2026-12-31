#!/bin/bash
# Create the dedicated passphrase-protected tunnel key and add its passphrase to
# the System Keychain. Run in a real Terminal with standard sudo:
#   sudo /path/to/10-create-tunnel-key.sh
# The passphrase is entered only at interactive TTY prompts. It is never passed
# as an argument, environment variable, file, log line, or command output.
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
# shellcheck source=common.sh
source "$SCRIPT_DIR/common.sh"
require_root_tty
require_assets
init_log "create-tunnel-key"

log "Session user: ${SUDO_USER:-unset}; target key owner: quy"
mkdir -p "$(dirname "$KEY")"
chown quy:staff "$(dirname "$KEY")"
chmod 700 "$(dirname "$KEY")"

if [[ -e "$KEY" ]]; then
  log "Tunnel key already exists; refusing to overwrite: $KEY"
  if /usr/bin/ssh-keygen -y -P "" -f "$KEY" >/dev/null 2>&1; then
    die "Existing tunnel key has an empty passphrase. Move it aside manually and rerun this script."
  fi
  log "Existing tunnel key is passphrase-protected (empty passphrase rejected)."
else
  log "Creating new ed25519 key as quy. Enter a non-empty passphrase at the ssh-keygen prompt."
  if ! /usr/bin/sudo -H -u quy /usr/bin/ssh-keygen -t ed25519 -a 64 -f "$KEY" -C "telar-headless-tunnel"; then
    rm -f "$KEY" "$KEY_PUB"
    die "ssh-keygen did not complete; removed incomplete key files created by this run."
  fi
  if /usr/bin/ssh-keygen -y -P "" -f "$KEY" >/dev/null 2>&1; then
    rm -f "$KEY" "$KEY_PUB"
    die "The new key has an empty passphrase; refusing it and removing the just-created key files. Rerun with a non-empty passphrase."
  fi
  log "Created passphrase-protected key: $KEY"
fi

chown quy:staff "$KEY" "$KEY_PUB"
chmod 600 "$KEY"
chmod 644 "$KEY_PUB"

if /usr/bin/security find-generic-password -a "$KEYCHAIN_ACCOUNT" -s "$KEYCHAIN_SERVICE" /Library/Keychains/System.keychain >/dev/null 2>&1; then
  log "System Keychain item already exists: $KEYCHAIN_SERVICE"
  log "Not overwriting it. If it does not match the key passphrase, remove it manually and rerun this script."
else
  # macOS security(1) only supports prompt-only -w (no password in argv) against
  # the caller's default keychain. Temporarily point root's default keychain at
  # System.keychain, prompt for the passphrase, then restore the previous default.
  ORIG_DEFAULT="$(/usr/bin/security default-keychain 2>/dev/null | /usr/bin/tr -d ' "' || true)"
  restore_default() {
    if [[ -n "${ORIG_DEFAULT:-}" && "$ORIG_DEFAULT" != "/Library/Keychains/System.keychain" ]]; then
      /usr/bin/security default-keychain -d user -s "$ORIG_DEFAULT" >/dev/null 2>&1 || true
    fi
  }
  trap restore_default EXIT
  if [[ "$ORIG_DEFAULT" != "/Library/Keychains/System.keychain" ]]; then
    log "Temporarily setting root default keychain to System.keychain (will restore: ${ORIG_DEFAULT:-unset})"
    /usr/bin/security default-keychain -d user -s /Library/Keychains/System.keychain >/dev/null
  fi
  NOW_DEFAULT="$(/usr/bin/security default-keychain 2>/dev/null | /usr/bin/tr -d ' "' || true)"
  if [[ "$NOW_DEFAULT" != "/Library/Keychains/System.keychain" ]]; then
    die "Could not set System.keychain as default keychain (current: ${NOW_DEFAULT:-unknown}); refusing to prompt into an unknown keychain."
  fi
  log "Adding System Keychain item $KEYCHAIN_SERVICE. Enter the SAME tunnel key passphrase at the security prompt."
  /usr/bin/security add-generic-password \
    -a "$KEYCHAIN_ACCOUNT" \
    -s "$KEYCHAIN_SERVICE" \
    -l "Telar headless tunnel key passphrase" \
    -T /usr/bin/security \
    -w
  restore_default
  trap - EXIT
  if ! /usr/bin/security find-generic-password -a "$KEYCHAIN_ACCOUNT" -s "$KEYCHAIN_SERVICE" /Library/Keychains/System.keychain >/dev/null 2>&1; then
    die "System Keychain item was not created or is not readable."
  fi
  log "System Keychain item created (metadata verified; secret not printed)."
fi

log "Public key to install on Ubuntu: $KEY_PUB"
fp="$(/usr/bin/ssh-keygen -lf "$KEY_PUB" | /usr/bin/awk '{print $2}')"
log "Public key fingerprint: $fp"
log "Next: on Ubuntu run 30-install-restricted-tunnel-key.sh with this public key."
