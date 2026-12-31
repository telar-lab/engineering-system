#!/usr/bin/env bash
# Read-only Ubuntu post-operation verification. Run with standard sudo in a real Terminal:
#   sudo ./90-postcheck.sh
set -euo pipefail
if [[ "${EUID:-$(id -u)}" -ne 0 ]]; then echo "ERROR: run with sudo in a real Terminal." >&2; exit 1; fi
if [[ ! -t 0 || ! -t 1 ]]; then echo "ERROR: interactive Terminal/TTY required." >&2; exit 1; fi
FAIL=0
ok() { printf 'OK   %s\n' "$*"; }
bad() { printf 'FAIL %s\n' "$*" >&2; FAIL=1; }

for u in actions.runner.telar-lab-otragh.telar-private-ci-otragh.service actions.runner.telar-lab-hossein-mahdavi-services.telar-private-ci-dama.service; do
  active="$(systemctl is-active "$u" 2>&1 || true)"
  enabled="$(systemctl is-enabled "$u" 2>&1 || true)"
  state="$(systemctl show "$u" -p UnitFileState,ActiveState,SubState,MainPID,NRestarts 2>/dev/null | tr '\n' ' ')"
  if [[ "$active" == "active" || "$active" == "activating" || "$active" == "reloading" ]]; then bad "$u still active: $active"; else ok "$u not active ($active)"; fi
  if [[ "$enabled" == enabled* ]]; then bad "$u still enabled: $enabled"; else ok "$u not enabled ($enabled)"; fi
  printf 'INFO %s %s\n' "$u" "$state"
done
if /bin/ps -eo pid,user,args | grep -E '/opt/actions-runner/(otragh|dama)/(bin/Runner\.Listener|runsvc\.sh)' | grep -v grep; then
  bad "legacy runner process still present"
else
  ok "no legacy runner process present"
fi
if command -v logrotate >/dev/null 2>&1; then ok "logrotate installed"; else bad "logrotate missing"; fi
if [[ -f /etc/logrotate.d/telar-infra ]]; then
  perm="$(stat -c '%U:%G %a' /etc/logrotate.d/telar-infra)"
  if [[ "$perm" == "root:root 644" ]]; then ok "logrotate config root:root 644"; else bad "logrotate config permissions: $perm"; fi
  if logrotate -d /etc/logrotate.d/telar-infra >/tmp/telar-logrotate-postcheck.$$ 2>&1; then ok "logrotate -d passes"; else bad "logrotate -d failed"; tail -n 30 /tmp/telar-logrotate-postcheck.$$ >&2 || true; fi
  rm -f /tmp/telar-logrotate-postcheck.$$
else
  bad "missing /etc/logrotate.d/telar-infra"
fi
if systemctl list-unit-files logrotate.timer 2>/dev/null | grep -q '^logrotate\.timer'; then
  if systemctl is-active --quiet logrotate.timer; then ok "logrotate.timer active"; else bad "logrotate.timer not active"; fi
else
  if [[ -x /etc/cron.daily/logrotate ]]; then ok "cron.daily logrotate present"; else bad "no logrotate timer/cron"; fi
fi
AUTH=/home/ciadmin/.ssh/authorized_keys
if [[ -f "$AUTH" ]] && grep -q 'restrict,port-forwarding,permitlisten="127.0.0.1:18766"' "$AUTH"; then
  count="$(grep -c 'restrict,port-forwarding,permitlisten="127.0.0.1:18766"' "$AUTH" || true)"
  if [[ "$count" == "1" ]]; then ok "restricted tunnel key line present once"; else bad "restricted tunnel key line count=$count"; fi
  perm="$(stat -c '%U:%G %a' "$AUTH")"
  if [[ "$perm" == "ciadmin:ciadmin 600" ]]; then ok "authorized_keys ciadmin:ciadmin 600"; else bad "authorized_keys permissions: $perm"; fi
else
  bad "restricted tunnel key line missing"
fi
/usr/sbin/sshd -t && ok "sshd -t passes" || bad "sshd -t failed"
allow="$(/usr/sbin/sshd -T 2>/dev/null | awk '/^allowtcpforwarding / {print $2; exit}')"
if [[ "${allow:-}" == "no" ]]; then bad "AllowTcpForwarding is no"; else ok "sshd AllowTcpForwarding=${allow:-default}"; fi
if [[ -f /home/ciadmin/.local/state/telar-infra/health.log ]]; then
  tail -n 1 /home/ciadmin/.local/state/telar-infra/health.log || true
fi
if [[ "$FAIL" -ne 0 ]]; then echo "UBUNTU POSTCHECK FAILED"; exit 1; fi
echo "UBUNTU POSTCHECK PASSED"
