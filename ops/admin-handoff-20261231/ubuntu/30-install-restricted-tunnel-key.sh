#!/usr/bin/env bash
# Install a restricted SSH public key for the headless reverse tunnel.
# Accepts ssh-ed25519 public key from a file argument or interactive paste.
# The private key and passphrase never enter this script.
# Run in a real Ubuntu Terminal with standard sudo:
#   sudo ./30-install-restricted-tunnel-key.sh [PUBKEY_FILE]
set -euo pipefail
umask 077

if [[ "${EUID:-$(id -u)}" -ne 0 ]]; then
  echo "ERROR: administrator authorization required. Run in a Terminal with: sudo $0" >&2
  exit 1
fi
if [[ ! -t 0 || ! -t 1 ]]; then
  echo "ERROR: interactive Terminal/TTY required." >&2
  exit 1
fi
AUTH="/home/ciadmin/.ssh/authorized_keys"
SSH_DIR="/home/ciadmin/.ssh"
id -u ciadmin >/dev/null 2>&1 || { echo "ERROR: user ciadmin missing" >&2; exit 1; }
SSHD="$(command -v sshd || true)"
[[ -n "$SSHD" && -x "$SSHD" ]] || { echo "ERROR: sshd binary missing" >&2; exit 1; }

PUB_INPUT=""
if [[ $# -gt 0 ]]; then
  [[ -f "$1" ]] || { echo "ERROR: public key file not found: $1" >&2; exit 1; }
  PUB_INPUT="$(head -n 2 "$1")"
else
  printf 'Paste the public key (single line, ssh-ed25519 ...): '
  IFS= read -r PUB_INPUT
fi
[[ -n "$PUB_INPUT" ]] || { echo "ERROR: empty public key" >&2; exit 1; }
if [[ "$PUB_INPUT" == *$'\n'* ]]; then
  echo "ERROR: exactly one public key line is required." >&2
  exit 1
fi
read -r KT KB KC <<< "$PUB_INPUT" || true
if [[ "${KT:-}" != "ssh-ed25519" || -z "${KB:-}" ]]; then
  echo "ERROR: public key must start with 'ssh-ed25519 <base64>'" >&2
  exit 1
fi
if [[ ! "$KB" =~ ^[A-Za-z0-9+/=]+$ ]]; then
  echo "ERROR: malformed base64 key blob" >&2
  exit 1
fi
TMPKEY="$(mktemp /tmp/telar-pubkey.XXXXXX)"
trap 'rm -f "$TMPKEY" "${TMPNEW:-}" 2>/dev/null || true' EXIT
printf '%s %s telar-headless-tunnel\n' "$KT" "$KB" > "$TMPKEY"
chmod 600 "$TMPKEY"
FP="$(/usr/bin/ssh-keygen -lf "$TMPKEY" | awk '{print $2}')"
[[ -n "$FP" ]] || { echo "ERROR: ssh-keygen could not parse public key" >&2; exit 1; }

LINE='restrict,port-forwarding,permitlisten="127.0.0.1:18766" '"$KT $KB telar-headless-tunnel"
install -d -o ciadmin -g ciadmin -m 700 "$SSH_DIR"
[[ -f "$AUTH" ]] || : > "$AUTH"
chown ciadmin:ciadmin "$AUTH"
chmod 600 "$AUTH"

if grep -Fq "$LINE" "$AUTH"; then
  echo "OK   restricted key line already installed (fingerprint $FP)"
  exit 0
fi
if grep -Fq "$KB" "$AUTH"; then
  echo "ERROR: key blob already exists in $AUTH with different options; inspect/remove manually." >&2
  exit 1
fi

STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
BACKUP="/var/backups/telar/authorized-keys-${STAMP}"
install -d -m 0700 /var/backups/telar "$BACKUP"
cp -p "$AUTH" "$BACKUP/authorized_keys.pre"
rollback_auth() {
  cp -p "$BACKUP/authorized_keys.pre" "$AUTH"
  chown ciadmin:ciadmin "$AUTH"
  chmod 600 "$AUTH"
  echo "ERROR: $1; previous authorized_keys restored from $BACKUP/authorized_keys.pre" >&2
}
TMPNEW="$(mktemp "$SSH_DIR/.authorized_keys.XXXXXX")"
/usr/bin/python3 - "$AUTH" "$TMPNEW" "$LINE" <<'PY'
import sys
src, dst, line = sys.argv[1], sys.argv[2], sys.argv[3]
with open(src, "rb") as f:
    data = f.read()
if data and not data.endswith(b"\n"):
    data += b"\n"
data += (line + "\n").encode("utf-8")
with open(dst, "wb") as f:
    f.write(data)
PY
chown ciadmin:ciadmin "$TMPNEW"
chmod 600 "$TMPNEW"
mv "$TMPNEW" "$AUTH"
TMPNEW=""

if ! "$SSHD" -t; then
  rollback_auth "sshd configuration test failed after adding key"
  exit 1
fi
ALLOW="$("$SSHD" -T 2>/dev/null | awk '/^allowtcpforwarding / {print $2; exit}')"
if [[ "${ALLOW:-}" == "no" ]]; then
  rollback_auth "effective sshd AllowTcpForwarding is no; reverse tunnel would be refused"
  exit 1
fi
if [[ ! -s "$AUTH" ]] || ! grep -Fq "$LINE" "$AUTH"; then
  rollback_auth "restricted authorized_keys line verification failed"
  exit 1
fi
echo "OK   installed restricted tunnel key (fingerprint $FP)"
echo "Options: restrict,port-forwarding,permitlisten=\"127.0.0.1:18766\""
echo "Backup: $BACKUP/authorized_keys.pre"
