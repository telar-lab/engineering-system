#!/usr/bin/env bash
# Administrator-only system logrotate install/configuration for Telar infrastructure.
# Run in a real Ubuntu Terminal with standard sudo:
#   sudo ./20-install-logrotate.sh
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
SRC_DIR="$(cd "$(dirname "$0")" && pwd)"
CONFIG_SRC="$SRC_DIR/telar-infra.logrotate"
[[ -f "$CONFIG_SRC" ]] || { echo "ERROR: missing $CONFIG_SRC" >&2; exit 1; }
id -u ciadmin >/dev/null 2>&1 || { echo "ERROR: user ciadmin missing" >&2; exit 1; }
STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
BACKUP="/var/backups/telar/logrotate-${STAMP}"
install -d -m 0700 /var/backups/telar "$BACKUP"

if ! command -v logrotate >/dev/null 2>&1; then
  echo "== logrotate missing; checking apt package candidate"
  candidate="$(apt-cache policy logrotate 2>/dev/null | awk '/Candidate:/ {print $2}')"
  if [[ -z "$candidate" || "$candidate" == "(none)" ]]; then
    echo "ERROR: no apt candidate for logrotate; package lists missing. Run: sudo apt-get update" >&2
    exit 1
  fi
  echo "== installing logrotate package ($candidate) noninteractively"
  DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends logrotate || {
    echo "ERROR: apt-get install logrotate failed; no system config was changed." >&2
    exit 1
  }
fi
command -v logrotate >/dev/null 2>&1 || { echo "ERROR: logrotate still missing after install attempt" >&2; exit 1; }

if [[ -f /etc/logrotate.d/telar-infra ]]; then
  cp -p /etc/logrotate.d/telar-infra "$BACKUP/telar-infra.pre"
fi
CANDIDATE="/etc/logrotate.d/.telar-infra.candidate.$$"
cleanup_candidate() { rm -f "$CANDIDATE" 2>/dev/null || true; }
trap cleanup_candidate EXIT
install -o root -g root -m 0644 "$CONFIG_SRC" "$CANDIDATE"
if ! logrotate -d "$CANDIDATE" > "$BACKUP/logrotate-debug.log" 2>&1; then
  echo "ERROR: logrotate -d validation failed; prior config left untouched; debug saved at $BACKUP/logrotate-debug.log" >&2
  tail -n 30 "$BACKUP/logrotate-debug.log" >&2 || true
  exit 1
fi
if grep -qiE '^error:' "$BACKUP/logrotate-debug.log"; then
  echo "ERROR: logrotate debug contains errors; prior config left untouched; see $BACKUP/logrotate-debug.log" >&2
  grep -iE '^error:' "$BACKUP/logrotate-debug.log" >&2 || true
  exit 1
fi
mv "$CANDIDATE" /etc/logrotate.d/telar-infra
trap - EXIT

if systemctl list-unit-files logrotate.timer >/dev/null 2>&1 && systemctl list-unit-files logrotate.timer | grep -q '^logrotate\.timer'; then
  systemctl enable --now logrotate.timer
  systemctl is-active logrotate.timer >/dev/null || { echo "ERROR: logrotate.timer not active" >&2; exit 1; }
  echo "OK   logrotate.timer enabled/active"
elif [[ -x /etc/cron.daily/logrotate ]]; then
  echo "OK   logrotate cron.daily present (no logrotate.timer unit)"
else
  echo "ERROR: no logrotate.timer and no /etc/cron.daily/logrotate; scheduled rotation not configured" >&2
  exit 1
fi

echo "Installed /etc/logrotate.d/telar-infra (root:root 0644); debug log: $BACKUP/logrotate-debug.log"
echo "Backup of prior config (if any): $BACKUP"
