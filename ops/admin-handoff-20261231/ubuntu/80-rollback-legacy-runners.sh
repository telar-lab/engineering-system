#!/usr/bin/env bash
# Roll back the legacy-runner stop/disable/mask operation from its backup.
# Restores unit files/drop-ins, removes the mask, and re-enables units that were
# enabled before the change. Does NOT start the legacy runners.
# Run in a real Ubuntu Terminal with standard sudo:
#   sudo ./80-rollback-legacy-runners.sh [--unit-backup DIR]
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

BACKUP_DIR=""
while [[ $# -gt 0 ]]; do
  case "$1" in
    --unit-backup) [[ $# -ge 2 ]] || { echo "ERROR: --unit-backup needs a path" >&2; exit 2; }; BACKUP_DIR="$2"; shift 2 ;;
    -h|--help) echo "Usage: sudo $0 [--unit-backup /var/backups/telar/legacy-units-<UTC>]"; exit 0 ;;
    *) echo "ERROR: unknown argument: $1" >&2; exit 2 ;;
  esac
done
if [[ -z "$BACKUP_DIR" ]]; then
  BACKUP_DIR="$(ls -dt /var/backups/telar/legacy-units-* 2>/dev/null | head -n 1 || true)"
fi
[[ -n "$BACKUP_DIR" && -d "$BACKUP_DIR" ]] || { echo "ERROR: unit backup directory not found" >&2; exit 1; }

UNITS=(
  actions.runner.telar-lab-otragh.telar-private-ci-otragh.service
  actions.runner.telar-lab-hossein-mahdavi-services.telar-private-ci-dama.service
)

echo "Rolling back legacy runner units from: $BACKUP_DIR"
for u in "${UNITS[@]}"; do
  /bin/systemctl stop "$u" >/dev/null 2>&1 || true
  /bin/systemctl unmask "$u" >/dev/null 2>&1 || true
  for src in "$BACKUP_DIR/etc/systemd/system/$u" "$BACKUP_DIR/etc/systemd/system/$u.d"; do
    if [[ -e "$src" || -L "$src" ]]; then
      cp -a "$src" /etc/systemd/system/
      echo "Restored: $src"
    fi
  done
done
/bin/systemctl daemon-reload

for u in "${UNITS[@]}"; do
  if [[ -f "/etc/systemd/system/$u" ]]; then
    # Original unit files were enabled before the cleanup (see units-before.txt).
    /bin/systemctl enable "$u" >/dev/null 2>&1 || true
    echo "INFO $u state: $(/bin/systemctl show "$u" -p UnitFileState,ActiveState,SubState 2>/dev/null | tr '\n' ' ')"
  else
    echo "INFO no original unit file to restore for $u; left unmasked and disabled"
  fi
done

echo "Rollback complete. Legacy runners were NOT started. Start manually only if intended:"
for u in "${UNITS[@]}"; do echo "  sudo systemctl start $u"; done
