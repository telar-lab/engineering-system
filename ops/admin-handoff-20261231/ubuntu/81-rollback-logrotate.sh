#!/usr/bin/env bash
# Roll back /etc/logrotate.d/telar-infra to the pre-install backup (or remove it
# if there was no prior config). Does not remove the logrotate package.
# Run in a real Ubuntu Terminal with standard sudo:
#   sudo ./81-rollback-logrotate.sh [--backup DIR]
set -euo pipefail
umask 077

if [[ "${EUID:-$(id -u)}" -ne 0 ]]; then
  echo "ERROR: administrator authorization required. Run in a Terminal with: sudo $0" >&2
  exit 1
fi
if [[ ! -t 0 || ! -t 1 ]]; then echo "ERROR: interactive Terminal/TTY required." >&2; exit 1; fi

BACKUP_DIR=""
while [[ $# -gt 0 ]]; do
  case "$1" in
    --backup) [[ $# -ge 2 ]] || { echo "ERROR: --backup needs a path" >&2; exit 2; }; BACKUP_DIR="$2"; shift 2 ;;
    -h|--help) echo "Usage: sudo $0 [--backup /var/backups/telar/logrotate-<UTC>]"; exit 0 ;;
    *) echo "ERROR: unknown argument: $1" >&2; exit 2 ;;
  esac
done
if [[ -z "$BACKUP_DIR" ]]; then
  BACKUP_DIR="$(ls -dt /var/backups/telar/logrotate-* 2>/dev/null | head -n 1 || true)"
fi
[[ -n "$BACKUP_DIR" && -d "$BACKUP_DIR" ]] || { echo "ERROR: logrotate backup directory not found" >&2; exit 1; }

if [[ -f "$BACKUP_DIR/telar-infra.pre" ]]; then
  cp -p "$BACKUP_DIR/telar-infra.pre" /etc/logrotate.d/telar-infra
  chown root:root /etc/logrotate.d/telar-infra
  chmod 644 /etc/logrotate.d/telar-infra
  echo "Restored previous /etc/logrotate.d/telar-infra from $BACKUP_DIR/telar-infra.pre"
else
  rm -f /etc/logrotate.d/telar-infra
  echo "Removed /etc/logrotate.d/telar-infra (there was no prior config)."
fi
if command -v logrotate >/dev/null 2>&1 && [[ -f /etc/logrotate.d/telar-infra ]]; then
  logrotate -d /etc/logrotate.d/telar-infra >/dev/null 2>&1 || echo "WARN: logrotate -d reported errors on restored config" >&2
fi
