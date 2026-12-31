#!/usr/bin/env bash
# Read-only Ubuntu preflight. Run as ciadmin in a real Terminal (no sudo needed).
set -euo pipefail
FAIL=0
ok() { printf 'OK   %s\n' "$*"; }
bad() { printf 'FAIL %s\n' "$*" >&2; FAIL=1; }
warn() { printf 'WARN %s\n' "$*"; }

echo "Ubuntu preflight as $(id -un) uid=$(id -u)"
if [[ "$(id -u)" -eq 1000 && "$(id -un)" == "ciadmin" ]]; then ok "running as ciadmin"; else warn "expected ciadmin uid 1000"; fi
. /etc/os-release 2>/dev/null || true
printf 'INFO OS: %s %s\n' "${NAME:-unknown}" "${VERSION_ID:-unknown}"
command -v systemctl >/dev/null && ok "systemd present" || bad "systemd missing"
if command -v sudo >/dev/null; then
  if sudo -n -v >/dev/null 2>&1; then
    ok "noninteractive cached sudo currently valid (interactive script still must be run in Terminal)"
  else
    warn "sudo requires interactive authentication in a real Terminal (expected); this preflight does not request it"
  fi
else
  bad "sudo command missing"
fi
if command -v gh >/dev/null; then
  if gh auth status >/dev/null 2>&1; then ok "gh CLI authenticated for $(id -un)"; else bad "gh CLI not authenticated; 10-stop script will fail closed until fixed"; fi
else
  bad "gh CLI missing; 10-stop script requires it for job verification"
fi
df -Pk / | awk 'NR==2 {printf "INFO root disk used=%s avail=%s\n", $3, $4}'

for u in actions.runner.telar-lab-otragh.telar-private-ci-otragh.service actions.runner.telar-lab-hossein-mahdavi-services.telar-private-ci-dama.service; do
  if systemctl show "$u" -p LoadState,ActiveState,SubState,UnitFileState,MainPID,NRestarts >/tmp/telar-unit-state.$$ 2>/dev/null; then
    printf 'INFO %s: ' "$u"; tr '\n' ' ' < /tmp/telar-unit-state.$$; echo
  else
    warn "cannot query $u"
  fi
done
rm -f /tmp/telar-unit-state.$$

if command -v logrotate >/dev/null; then ok "logrotate installed: $(logrotate --version 2>/dev/null | head -n1)"; else
  cand="$(apt-cache policy logrotate 2>/dev/null | awk '/Candidate:/ {print $2}')"
  if [[ -n "$cand" && "$cand" != "(none)" ]]; then ok "logrotate absent; apt candidate available: $cand"; else bad "logrotate absent and no apt candidate (run sudo apt-get update)"; fi
fi
if [[ -f /etc/logrotate.d/telar-infra ]]; then ok "existing /etc/logrotate.d/telar-infra present (will be backed up/replaced)"; else warn "system logrotate policy not installed yet"; fi
for f in /home/ciadmin/.local/state/telar-infra/health.log /home/ciadmin/.local/state/telar-infra/alerts.log /home/ciadmin/.local/state/opencode/supervisor.log /home/ciadmin/.local/share/opencode/log/opencode.log; do
  if [[ -e "$f" ]]; then ok "log path exists: $f"; else warn "log path missing (missingok in config): $f"; fi
done

if command -v gh >/dev/null && gh auth status >/dev/null 2>&1; then
  for repo in otragh hossein-mahdavi-services; do
    active="$(gh api "repos/telar-lab/${repo}/actions/runs?per_page=100" --jq '[.workflow_runs[] | select(.status != "completed")] | length' 2>/dev/null || echo "ERR")"
    if [[ "$active" == "0" ]]; then ok "no active/queued runs in $repo"; elif [[ "$active" == "ERR" ]]; then bad "cannot query runs for $repo"; else warn "$repo has $active non-completed run(s); 10-stop will inspect jobs and fail closed if any depend on legacy runners"; fi
  done
fi

if sshd_out="$(/usr/sbin/sshd -t 2>&1)"; then
  ok "sshd config test passes"
elif printf '%s' "$sshd_out" | grep -qi 'Permission denied'; then
  warn "sshd -t requires root (root-only config include); privileged steps re-check"
else
  bad "sshd -t failed: $sshd_out"
fi
if [[ -f /home/ciadmin/.ssh/authorized_keys ]]; then
  lines="$(wc -l < /home/ciadmin/.ssh/authorized_keys | tr -d ' ')"
  if grep -q 'restrict,port-forwarding,permitlisten="127.0.0.1:18766"' /home/ciadmin/.ssh/authorized_keys; then ok "restricted headless tunnel key already present"; else warn "restricted headless tunnel key not installed yet (current authorized_keys lines=$lines)"; fi
else
  warn "authorized_keys missing"
fi
if [[ -f /home/ciadmin/.local/state/telar-infra/health.log ]]; then
  printf 'INFO health tail: '; tail -n 1 /home/ciadmin/.local/state/telar-infra/health.log || true
fi
if [[ "$FAIL" -ne 0 ]]; then echo "UBUNTU PREFLIGHT FAILED"; exit 1; fi
echo "UBUNTU PREFLIGHT PASSED (warnings must be addressed before the relevant privileged step)"
