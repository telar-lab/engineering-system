#!/usr/bin/env bash
# Administrator-only cleanup for legacy host Actions runner units.
# Preflight verifies via GitHub that no legacy runner registration or non-completed
# job depends on these legacy runners before stopping anything. Preserves unit files
# and drop-ins under /var/backups/telar/legacy-units-<UTC>/ before masking.
# Run in a real Ubuntu Terminal with standard sudo:
#   sudo ./10-stop-disable-mask-legacy-runners.sh
set -euo pipefail
umask 077

if [[ "${EUID:-$(id -u)}" -ne 0 ]]; then
  echo "ERROR: administrator authorization required. Run in a Terminal with: sudo $0" >&2
  exit 1
fi
if [[ ! -t 0 || ! -t 1 ]]; then
  echo "ERROR: interactive Terminal/TTY required; do not run via pipe/noninteractive automation." >&2
  exit 1
fi
id -u ciadmin >/dev/null 2>&1 || { echo "ERROR: user ciadmin missing" >&2; exit 1; }
GH=/usr/bin/gh
[[ -x "$GH" ]] || { echo "ERROR: gh CLI missing at $GH; cannot verify no active legacy jobs" >&2; exit 1; }

UNITS=(
  actions.runner.telar-lab-otragh.telar-private-ci-otragh.service
  actions.runner.telar-lab-hossein-mahdavi-services.telar-private-ci-dama.service
)
REPOS=(otragh hossein-mahdavi-services)
LEGACY_RUNNER_NAMES=(telar-private-ci-otragh telar-private-ci-dama)

gh_ci() {
  /usr/bin/sudo -H -u ciadmin "$GH" "$@"
}

verify_no_legacy_jobs() {
  echo "== GitHub preflight: confirming no active legacy runner registration/jobs"
  if ! gh_ci auth status >/dev/null 2>&1; then
    echo "ERROR: gh authentication for ciadmin failed; refusing to stop any runner without verifying GitHub jobs." >&2
    exit 1
  fi
  local repo name found
  for repo in "${REPOS[@]}"; do
    local runners
    if ! runners="$(gh_ci api "repos/telar-lab/${repo}/actions/runners?per_page=100" --jq '.runners[] | [.name, .status, .busy] | @tsv' 2>&1)"; then
      echo "ERROR: cannot list runners for ${repo}: $runners" >&2
      exit 1
    fi
    while IFS= read -r name; do
      [[ -n "$name" ]] || continue
      for legacy in "${LEGACY_RUNNER_NAMES[@]}"; do
        if [[ "$name" == "$legacy" ]]; then
          echo "ERROR: legacy runner registration still exists in ${repo}: $name. Delete/disable it before stopping the host unit." >&2
          exit 1
        fi
      done
    done < <(printf '%s\n' "$runners" | awk -F'\t' '{print $1}')
    printf 'OK   %s runners checked; no legacy registration present\n' "$repo"
  done

  local repo run_id job_info
  for repo in "${REPOS[@]}"; do
    local runs
    if ! runs="$(gh_ci api "repos/telar-lab/${repo}/actions/runs?per_page=100" --jq '.workflow_runs[] | select(.status != "completed") | [.id, .status, .name] | @tsv' 2>&1)"; then
      echo "ERROR: cannot list active runs for ${repo}: $runs" >&2
      exit 1
    fi
    while IFS=$'\t' read -r run_id status run_name; do
      [[ -n "$run_id" ]] || continue
      if ! job_info="$(gh_ci api "repos/telar-lab/${repo}/actions/runs/${run_id}/jobs?per_page=100" --jq '.jobs[] | select(.status != "completed") | [(.runner_name // ""), ((.labels // []) | join(",")), .status, .name] | join("|")' 2>&1)"; then
        echo "ERROR: cannot inspect jobs for ${repo} run ${run_id}: $job_info" >&2
        exit 1
      fi
      while IFS='|' read -r rname labels jstatus jname; do
        [[ -n "$rname$labels$jstatus$jname" ]] || continue
        local legacy
        for legacy in "${LEGACY_RUNNER_NAMES[@]}"; do
          if [[ "$rname" == "$legacy" || ",${labels}," == *",${legacy},"* ]]; then
            echo "ERROR: active job depends on legacy runner ${legacy}: repo=${repo} run=${run_id} job=${jname} status=${jstatus}" >&2
            exit 1
          fi
        done
        if [[ ",${labels}," == *",linux-ci,"* || ",${labels}," == *",telar-private-ci,"* ]]; then
          echo "ERROR: active/queued job uses legacy linux-ci/private labels: repo=${repo} run=${run_id} job=${jname} labels=${labels} status=${jstatus}" >&2
          exit 1
        fi
        if [[ ",${labels}," == *",self-hosted,"* ]]; then
          echo "ERROR: active/queued self-hosted job could depend on legacy runner: repo=${repo} run=${run_id} job=${jname} labels=${labels} status=${jstatus}" >&2
          exit 1
        fi
      done < <(printf '%s\n' "$job_info")
    done < <(printf '%s\n' "$runs")
    printf 'OK   %s active/queued runs checked; no legacy-runner-dependent job found\n' "$repo"
  done
}

verify_no_legacy_jobs

STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
UNIT_BACKUP="/var/backups/telar/legacy-units-${STAMP}"
install -d -m 0700 /var/backups/telar "$UNIT_BACKUP"
install -d -m 0700 "$UNIT_BACKUP/etc/systemd/system"
: > "$UNIT_BACKUP/units-before.txt"
chmod 600 "$UNIT_BACKUP/units-before.txt"

for u in "${UNITS[@]}"; do
  echo "== processing $u"
  /bin/systemctl show "$u" -p LoadState,ActiveState,SubState,UnitFileState,MainPID,NRestarts >> "$UNIT_BACKUP/units-before.txt" || true
  if /bin/systemctl cat "$u" >/dev/null 2>&1; then
    echo "-- stopping $u"
    /bin/systemctl stop "$u"
    if /bin/systemctl is-enabled --quiet "$u" 2>/dev/null; then
      /bin/systemctl disable "$u"
    fi
    source_unit="/etc/systemd/system/$u"
    source_dropin="/etc/systemd/system/$u.d"
    if [[ -e "$source_unit" || -L "$source_unit" ]]; then
      mv "$source_unit" "$UNIT_BACKUP/etc/systemd/system/"
    fi
    if [[ -e "$source_dropin" || -L "$source_dropin" ]]; then
      mv "$source_dropin" "$UNIT_BACKUP/etc/systemd/system/"
    fi
  else
    echo "   unit not loaded/found; will still ensure masked"
  fi
done

/bin/systemctl daemon-reload
for u in "${UNITS[@]}"; do
  /bin/systemctl mask "$u"
done
/bin/systemctl daemon-reload

echo "== verification"
for u in "${UNITS[@]}"; do
  active="$(/bin/systemctl is-active "$u" 2>&1 || true)"
  enabled="$(/bin/systemctl is-enabled "$u" 2>&1 || true)"
  state="$(/bin/systemctl show "$u" -p MainPID,NRestarts,Result,UnitFileState,ActiveState,SubState | tr '\n' ' ')"
  echo "$u active=${active} enabled=${enabled} ${state}"
  if [[ "$active" == "active" || "$active" == "activating" || "$active" == "reloading" ]]; then
    echo "ERROR: unit still active: $u" >&2
    exit 1
  fi
  if [[ "$enabled" == enabled* ]]; then
    echo "ERROR: unit still enabled: $u" >&2
    exit 1
  fi
done

if /bin/ps -eo pid,user,args | /usr/bin/grep -E '/opt/actions-runner/(otragh|dama)/(bin/Runner\.Listener|runsvc\.sh)' | /usr/bin/grep -v grep; then
  echo "ERROR: legacy runner processes are still present; inspect before continuing." >&2
  exit 1
fi

echo "Legacy units stopped, disabled, original unit files/drop-ins preserved under:"
echo "  $UNIT_BACKUP"
echo "Both units are masked and no legacy Runner.Listener/runsvc.sh process remains."
