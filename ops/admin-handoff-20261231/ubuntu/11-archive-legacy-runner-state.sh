#!/usr/bin/env bash
# Administrator-only root-only archive of legacy host runner state.
# Runs after 10-stop-disable-mask-legacy-runners.sh. Does not print secrets and does not remove originals.
# Run in a real Ubuntu Terminal with standard sudo:
#   sudo ./11-archive-legacy-runner-state.sh
set -euo pipefail
if [[ "${EUID:-$(id -u)}" -ne 0 ]]; then
  echo "ERROR: administrator authorization required. Run in a Terminal with sudo." >&2
  exit 1
fi
if [[ ! -t 0 || ! -t 1 ]]; then
  echo "ERROR: interactive Terminal/TTY required." >&2
  exit 1
fi
OUT_DIR="/var/backups/telar/archives"
STAMP="$(/bin/date -u +%Y%m%dT%H%M%SZ)"
OUT="${OUT_DIR}/legacy-actions-runners-${STAMP}.tar.gz"
umask 077
/usr/bin/install -d -m 0700 /var/backups/telar "$OUT_DIR"
paths=()
shopt -s nullglob
for candidate in \
  /opt/actions-runner/otragh \
  /opt/actions-runner/dama \
  /home/github-runner \
  /var/backups/telar/legacy-units-* \
  /etc/systemd/system/actions.runner.telar-lab-otragh.telar-private-ci-otragh.service \
  /etc/systemd/system/actions.runner.telar-lab-otragh.telar-private-ci-otragh.service.d \
  /etc/systemd/system/actions.runner.telar-lab-hossein-mahdavi-services.telar-private-ci-dama.service \
  /etc/systemd/system/multi-user.target.wants/actions.runner.telar-lab-otragh.telar-private-ci-otragh.service \
  /etc/systemd/system/multi-user.target.wants/actions.runner.telar-lab-hossein-mahdavi-services.telar-private-ci-dama.service
do
  if [[ -e "$candidate" || -L "$candidate" ]]; then paths+=("$candidate"); fi
done
shopt -u nullglob
if (( ${#paths[@]} == 0 )); then echo "ERROR: no legacy runner paths found to archive." >&2; exit 1; fi
/bin/tar --sparse -cpzf "$OUT" "${paths[@]}"
/bin/chmod 600 "$OUT"
/bin/chown root:root "$OUT"
/bin/tar -tzf "$OUT" >/dev/null
members="$("/bin/tar" -tzf "$OUT" | /usr/bin/wc -l)"
/usr/bin/sha256sum "$OUT"
/usr/bin/stat -c '%A %U:%G %s bytes %n' "$OUT"
echo "Archive verified ($members members). Original paths were NOT removed."
echo "Archive contains stale runner credentials/config and working trees: keep root-only and do not print or copy it."
