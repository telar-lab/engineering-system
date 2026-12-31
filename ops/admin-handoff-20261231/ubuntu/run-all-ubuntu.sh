#!/usr/bin/env bash
# Standalone interactive root orchestrator for the Ubuntu Administrator package.
# Run in a real Ubuntu Terminal with standard sudo:
#   sudo ./run-all-ubuntu.sh [--pubkey /path/to/tunnel_ed25519.pub] [--skip-key]
# Stops at the first failing step. No secrets are accepted as arguments or printed.
set -euo pipefail
umask 077

if [[ "${EUID:-$(id -u)}" -ne 0 ]]; then
  echo "ERROR: administrator authorization required. Run in a Terminal with: sudo $0" >&2
  exit 1
fi
if [[ ! -t 0 || ! -t 1 ]]; then
  echo "ERROR: interactive Terminal/TTY required; do not run via pipe or noninteractive automation." >&2
  exit 1
fi
DIR="$(cd "$(dirname "$0")" && pwd)"
PUBKEY=""
SKIP_KEY=0
while [[ $# -gt 0 ]]; do
  case "$1" in
    --pubkey) [[ $# -ge 2 ]] || { echo "ERROR: --pubkey needs a file path" >&2; exit 2; }; PUBKEY="$2"; shift 2 ;;
    --skip-key) SKIP_KEY=1; shift ;;
    -h|--help) echo "Usage: sudo $0 [--pubkey /path/to/tunnel_ed25519.pub] [--skip-key]"; exit 0 ;;
    *) echo "ERROR: unknown argument: $1" >&2; exit 2 ;;
  esac
done
if [[ "$SKIP_KEY" -eq 0 && -z "$PUBKEY" ]]; then
  echo "ERROR: provide --pubkey <file> (public key from Mac 10-create-tunnel-key.sh) or --skip-key." >&2
  exit 2
fi
if [[ -n "$PUBKEY" && ! -f "$PUBKEY" ]]; then echo "ERROR: public key file not found: $PUBKEY" >&2; exit 1; fi

echo "== Ubuntu preflight (run as ciadmin, read-only)"
/usr/bin/sudo -H -u ciadmin /bin/bash "$DIR/00-preflight.sh"

echo "== Step 10: stop/disable/mask legacy runners (fail-closed GitHub job preflight)"
/bin/bash "$DIR/10-stop-disable-mask-legacy-runners.sh"

echo "== Step 11: archive legacy runner state root-only"
/bin/bash "$DIR/11-archive-legacy-runner-state.sh"

echo "== Step 20: install system logrotate policy"
/bin/bash "$DIR/20-install-logrotate.sh"

if [[ "$SKIP_KEY" -eq 0 ]]; then
  echo "== Step 30: install restricted tunnel authorized_keys line"
  /bin/bash "$DIR/30-install-restricted-tunnel-key.sh" "$PUBKEY"
else
  echo "== Step 30 skipped (--skip-key)"
fi

echo "== Step 90: postcheck"
/bin/bash "$DIR/90-postcheck.sh"

echo "UBUNTU ADMINISTRATOR PACKAGE COMPLETED. Rollback: 80-rollback-legacy-runners.sh / 81-rollback-logrotate.sh"
