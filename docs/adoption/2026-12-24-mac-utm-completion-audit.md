# Mac / UTM completion audit — 2026-12-24

**Status:** IN PROGRESS. **CI classification:** Runner Online / Docker Execution Parity Not Yet Validated.
**Purpose:** close the Mac/UTM development and private-CI work with evidence, without blocking project delivery.
**Authority boundary:** no merge, release, deploy, Production/Staging mutation, VM shutdown/reboot, credential change, runner re-registration, firewall change, Rootful Docker permission change, AppArmor change, Docker prune, volume/image deletion or backup deletion is performed by this audit.

## 1. Audit method and evidence boundary

This audit reads the current GitHub repository state, pull requests, issues, workflow definitions, and the existing Notion Runbook. It does not infer a live Mac/Ubuntu state from historical logs. The connected GitHub/Notion interfaces available for this audit do not provide an interactive shell on the physical Mac or its UTM guest; therefore host-local systemctl, launchctl, current process environment, current runner inventory, phone reachability, and reboot observations must remain NOT VERIFIED until captured on the actual hosts. No shell result is fabricated.

## 2. Verified evidence retained

### 2.1 Rootless Docker Actions smoke

- GitHub Actions run: [#51594451736](https://github.com/telar-lab/otragh/actions/runs/51594451736)
- Exact SHA: 1b4d6f71ec926df5314e4db6ba3f96c1dc70245b
- Job: 159467547613; runner ID 21; runner telar-private-ci-otragh; host telar-private-ci.
- Run conclusion: SUCCESS; job started 2026-12-24 13:26:15 UTC and completed 13:29:04 UTC.
- Every job step succeeded: setup, checkout, identity/Rootless endpoint check, MySQL lifecycle/SQL/TCP smoke, cleanup, post-checkout, completion.
- Job labels: self-hosted, Linux, X64, otragh.
- The job verified XDG_RUNTIME_DIR=/run/user/1001 and DOCKER_HOST=unix:///run/user/1001/docker.sock; user github-runner; no Docker-group membership or sudo; Rootless Docker; Compose 2.40.3; ephemeral MySQL 8.4.13; SQL and loopback TCP; tmpfs datadir; no persistent mounts; cleanup.
- This is a valid, narrow, real GitHub Actions pass. It is not full Otragh Quality parity, reboot persistence, parallel-job isolation, Playwright parity, or release readiness.

### 2.2 Recorded host/VM evidence (2026-12-24; historical snapshot, not live re-check)

- MacBookPro11,2, Intel x86_64, macOS Big Sur 11.7.11, 16 GB RAM; UTM 4.7.5.
- Canonical UTM VM UUID 6C3BA266-006F-4B42-83DC-1971C73E2E60; Ubuntu 26.04.1 LTS, kernel 7.0.0-48-generic.
- QEMU live args at that capture included -machine q35,hpet=on,vmport=off,i8042=off, -cpu Haswell, 8 vCPU, 4096 MiB and HVF.
- Guest boot used HPET reference calibration; TSC detected at 2194.986 MHz; tsc-early selected; no Marking TSC unstable event in the captured boot log.
- Sustained post-HPET clock stability and fresh post-job idle Listener baseline remain open in Otragh Issue #286.
- Recorded Rootless daemon endpoint: unix:///run/user/1001/docker.sock; data root /home/github-runner/.local/share/docker; Docker Engine 29.1.3; Compose 2.40.3.
- Rootful /var/run/docker.sock denial for github-runner is intentional. Do not add Docker-group membership or sudo.

## 3. Current Otragh workflow compatibility audit (main branch snapshot)

Workflow files inspected:

- .github/workflows/backend-quality.yml
- .github/workflows/backend-cpanel.yml
- .github/workflows/frontend-cpanel.yml
- .github/workflows/promote-production.yml
- .github/workflows/self-hosted-runner-smoke.yml
- .github/workflows/staging-admin-auth-smoke.yml
- .github/workflows/staging-live-origin-admin-auth-e2e.yml

### 3.1 Quality workflow

The current backend-quality.yml uses ubuntu-latest, PHP 8.4 with mbstring, pdo_mysql, pdo_sqlite, bcmath, intl, gd, zip, Composer v2, Node 22, npm cache, composer install, npm ci, frontend type-check/build, frontend deployment simulation, backend quality script and high-severity npm audit.

The inspected ops/ci/test-backend-quality.sh additionally runs OpenAPI contract checks; verifies staging workflow guards and deployment ordering; Pint; PHPStan (512 MiB configured); environment validation; SQLite fresh/rollback/re-migrate using a temporary file; Composer audit; PHPUnit excluding the mysql group; and release-package/cache/QR asset smoke checks. It creates temporary local files and cleans them with traps.

Important distinction: this current script's migration test is SQLite and PHPUnit explicitly excludes the mysql group. It does not, by itself, validate the separate MySQL/InnoDB gates. The proposed native-MySQL trusted workflow in PR #290 is still Draft and prohibited from execution while Issue #286 remains open; it also has the documented runner-account credential visibility limitation tracked by Issue #292.

**Mac compatibility:** NOT VERIFIED. Rootless Docker smoke alone does not establish PHP extensions, Composer dependency/audit results, Node/npm lockfile install, Vite build, Pint/PHPStan, Laravel tests, MySQL/InnoDB gates, or parallel-job safety on this Mac VM. Do not route this workflow to Mac.

### 3.2 Release, staging and production workflows

- backend-cpanel.yml: dispatch-only, Develop ref guard, contents write, builds PHP/Node, runs backend gates, packages release and publishes deploy/staging. This is a release/publish path; do not run on the Mac pilot.
- frontend-cpanel.yml: push to main or manual dispatch, contents write, packages and publishes deploy/frontend. This is a publish path; do not route or execute on the Mac pilot.
- promote-production.yml: manual production promotion with contents write. Never run as part of this pilot.
- staging-admin-auth-smoke.yml: real Staging endpoint and credentials from repository secrets; do not run on the Mac pilot.
- staging-live-origin-admin-auth-e2e.yml: validates scripts on pushes/PRs, but its manual live-origin job accesses Staging and secrets; keep that job out of the Mac pilot.
- self-hosted-runner-smoke.yml: branch/manual smoke on labels self-hosted,Linux,X64,otragh; it checks runner identity/host basics, not full Docker or project parity.

These workflow definitions currently contain GitHub-hosted ubuntu-latest routes. This is inconsistent with the company's no-hosted-compute target when those workflows execute. Routing changes must be made only in reviewed PRs and only to a runner proven capable; never add a hosted fallback to clear a queue.

## 4. Related PR / Issue state observed

- Otragh Issue #286 remains OPEN. It records the successful narrow Rootless smoke and HPET calibration but still requires sustained post-HPET observation and a fresh post-job idle Listener baseline. The issue's pilot restrictions remain in force.
- Otragh PR #298 is OPEN / Draft. On 2026-12-24, inspection found its workflow diff had accidentally removed the MSI-only label and shared concurrency group despite the PR description claiming MSI-only routing. Runs #51596755507 and #51596872329 were consequently assigned/queued with generic labels; #51596755507 was executing on Mac runner ID 21. Corrective commits 81f8542d161d474a19654b9e1f5298cef00c889c and 5405f3f33301de3a50fc2cea078c2271668f087e restored `telar-msi` and shared `otragh-msi-runner` concurrency in both Quality and Staging packaging. New head SHA: 5405f3f33301de3a50fc2cea078c2271668f087e. Run #51603745031 exists but has no visible job/runner assignment yet; no exact-head PASS is claimed. Stale runs #51596755507 (in progress on Mac) and #51596872329 (queued) require manual cancellation. Do not merge.
- Otragh PR #290 is OPEN / Draft. Do not merge or execute while Issue #286 remains open. Issue #292's auth_socket/credential hardening remains a prerequisite.
- Engineering System PR #45 is OPEN and proposed, head SHA 303a982e71730b31b1f3d144496292a5e7c1ea51. Exact-head Documentation Quality run 51595286150 and Dual Workstation Acceptance run 51595286161 were QUEUED at audit time. Do not report them passed.
- Engineering System PR #44 is OPEN, non-draft, head SHA 263de2620cdad16b6428b677a9ea6d9f11d61419; it overlaps PR #45 on .github/workflows/docs-quality.yml. Reconcile the duplicate routing change before any merge.
- PR #45's DWS / POL-20 material remains proposed; it is not effective policy until owner approval is recorded in the Policy Register. Do not infer approval from this audit or from PR status.

## 5. Remaining acceptance work — ordered, non-duplicative

### A. Host-local current-state capture (read-only)

1. On Mac: verify the four LaunchAgents (com.telar.utm-autostart, com.telar.mac-agent-mcp, com.telar.mac-agent-tunnel, com.telar.log-maintenance), their last exit codes/restart counts, logs, process uniqueness and backoff.
2. On Mac: verify canonical UTM VM path/UUID and current running state; confirm no experimental clone autostarts; inspect sleep/power policy. Keep Mac on AC due recorded battery condition.
3. On Ubuntu: inspect the exact Runner systemd unit and drop-in; confirm DOCKER_HOST and XDG_RUNTIME_DIR are set for the service and visible to the Runner process; inspect the Rootless user service/socket and github-runner user manager/linger. Do not print full process environments or secrets.
4. Capture current GitHub Runner online/busy/labels from the repository Actions runner inventory. A prior successful job is not proof of present online status.
5. Collect the existing 60-minute clocksource monitor's final result if it has completed; do not start a duplicate monitor or rerun prior failed tests without diagnosing their cause.

### B. Controlled restart / reboot acceptance

1. First prove no active Runner job and preserve logs/evidence.
2. Restart only the Rootless Docker user service and Runner service in a controlled order, then verify socket readiness, process environment, Runner reconnection and one disposable container lifecycle.
3. A full Ubuntu reboot and Mac restart require a planned maintenance window and owner approval because they interrupt availability. After approval, verify UTM autostart, Ubuntu boot, Rootless Docker, Runner, OpenCode, tunnel and phone path in order.
4. No automatic reboot, VM shutdown, logoff or restart is authorized by this document.

### C. Generic container lifecycle Actions smoke

The existing MySQL job already proves a real container lifecycle with cleanup; do not rerun it merely to repeat evidence. Add a separate minimal non-secret smoke only if the existing workflow is not sufficient for the required generic create/run/inspect/cleanup acceptance, and only after reviewing the workflow diff and runner state. The job must have contents:read, trusted branch only, no secrets, bounded timeout, unique container name, trap/if:always cleanup and explicit assertion that the container is absent afterward.

### D. Project workflow parity

Keep full Otragh Quality on its already verified route (MSI) until the exact PR #298 SHA check passes and the routing PR is reviewed. Mac-specific parity can be assessed later through a separately scoped trusted test workflow with disposable data and no secrets. It must cover the actual PHP/Composer/Node/npm/test/build capabilities and, separately, MySQL/InnoDB and browser gates only when authorized and safely isolated. Never use SQLite to replace a required MySQL gate or skip tests.

### E. Phone-to-project end-to-end acceptance

The OpenCode Server, Mac MCP reverse tunnel and iPhone/OpenTunnel are separate paths. Validate each separately:
- OpenCode readiness via a genuine API/readiness endpoint, not an HTML fallback.
- MCP handshake and tool invocation through the reverse tunnel.
- iPhone network reachability on Wi-Fi and cellular, authentication and actual connection.
- Open a real repository, read status, create a disposable branch or use a safe existing worktree, make a harmless test edit, run a permitted check, inspect Git diff, then revert only that test edit.
- Repeat after the approved Mac restart. Do not reset pairing, QR, credentials or tunnel endpoints without evidence and approval.

## 6. Completion definition

Mac infrastructure is complete only when all of the following are evidenced: automatic login-session startup; canonical VM starts; Ubuntu services recover after boot; Runner is online and receives a trusted job; Rootless Docker service and Runner process environment are correct; generic container lifecycle and project-specific parity are proven; OpenCode and MCP recover; iPhone network/auth/connection are proven; full end-to-end development succeeds after Mac restart; Runbook and Issues reflect exact timestamps, SHAs, run/job IDs and conclusions.

Until then the official classification remains:

**Runner Online / Docker Execution Parity Not Yet Validated**

This label is intentionally conservative even though the narrow MySQL smoke passed. It distinguishes one verified test from complete post-restart and project-workflow parity.

## 7. Safety invariants

- Never grant github-runner membership in the Rootful docker group or sudo.
- Do not change Rootful Docker, host MySQL, AppArmor globally, firewall, runner registration/labels or secrets.
- Do not execute PR #290, staging/production workflows, credential-bearing jobs or untrusted PR code on the Mac pilot.
- Do not merge PR #44/#45/#46/#298/#290 as part of this audit.
- Do not claim a queued check is a pass, a service-active snapshot is a reboot test, or MCP connectivity is proof of phone connectivity.
- Keep project development running on currently verified infrastructure; this pilot must not block unrelated work.


## 8. 2026-12-24 live diagnostic — runner routing regression found and corrected

### Host snapshot (read-only)
- Mac host: macOS 11.7.11; uptime 2h23m at 17:50 +0330; host load averages 11.02 / 7.87 / 5.72 during a full Quality job.
- Canonical UTM bundle existed and its UUID matched `6C3BA266-006F-4B42-83DC-1971C73E2E60`; persisted `hpet=on`; live QEMU process used Q35/HPET, Haswell, 8 vCPU, 4096 MiB, HVF.
- UTM autostart, MCP and tunnel LaunchAgents were present. MCP Node listener PID 463 was listening on 127.0.0.1:18765. SSH reverse-tunnel PID 1190 was running and Ubuntu had a listener on 127.0.0.1:18766. Tunnel LaunchAgent's historical last exit code was 255 despite a currently running process/listener; inspect logs only if the tunnel becomes unavailable.
- Ubuntu runner service was active, running, NRestarts=0; Runner.Listener PID 1506. OpenCode user service active and listening on 127.0.0.1:49374.
- The diagnostic's `sudo -n -u github-runner` checks could not authenticate, and socket stat returned permission denied from the SSH account. These are inspection-account limitations, not evidence that Rootless Docker is broken. The earlier real Actions Rootless smoke #51594451736 remains the valid proof.
- Short samples in the existing monitor showed `tsc-early`; they do not complete the required sustained post-HPET observation or post-job idle baseline.

### Critical workflow routing regression
- Exact PR head `7ef11c80074bda61a21282359a358295630c2647` had `runs-on: [self-hosted, Linux, X64, otragh]` in `.github/workflows/backend-quality.yml`, not `telar-msi`. It also removed the shared MSI concurrency group.
- Run #51596755507 was assigned to runner ID 21 / Mac UTM and executed the full Quality job. At the observed snapshot, MySQL startup, PHP/Composer setup, frontend dependency install, frontend lint and unit tests had passed; production frontend build was in progress; backend quality and three MySQL/InnoDB gates were pending.
- Run #51596872329 for the then-current head was queued with the same generic labels.
- This violated Issue #286's pilot boundary. The PR body was not accurate evidence of the workflow YAML.
- Corrective commits on PR #298:
  - `81f8542d161d474a19654b9e1f5298cef00c889c`: restore MSI-only Quality runner label and shared concurrency group.
  - `5405f3f33301de3a50fc2cea078c2271668f087e`: restore MSI-only Staging packaging runner label and same concurrency group.
- New PR head is `5405f3f33301de3a50fc2cea078c2271668f087e`; run #51603745031 is pending without a visible job assignment. No validation pass is claimed.
- Owner subsequently confirmed cancellation. GitHub now reports #51596872329 as `cancelled`; #51596755507 is no longer active and ended `failure`. The corrected-head push run #51603745031 is `pending` with no jobs/runner assignment visible yet. No active Quality job is currently assigned to the Mac pilot. An older Composer security-remediation run #51546509483 remains queued but explicitly requires `telar-msi`, so it is not eligible for the Mac runner. No host service was restarted and no sudo/docker-group access was granted.

### Immediate owner action
Cancel runs #51596755507 and #51596872329 from Otragh → Actions → each run → Cancel workflow. No other Mac/Ubuntu change is requested. Keep the Mac powered and the VM online; do not restart either host until active jobs are gone and an approved maintenance window exists.


## 9. 2026-12-24 — Owner confirmed stale run cancellation

After owner confirmation, Actions API showed:
- #51596872329: completed / cancelled.
- #51596755507: completed / failure (no longer active; the failure is recorded as an outcome of the unsafe old run, not as a validation result for the corrected head).
- Corrected PR head #5405f3f33301de3a50fc2cea078c2271668f087e: push run #51603745031 remains pending, with zero jobs exposed by the Jobs API at inspection time; combined commit status has no reported statuses. No exact-head PASS is claimed.
- Older Composer security remediation run #51546509483 remains queued with explicit `telar-msi` labels and therefore cannot be assigned to the Mac pilot.

No Quality job was active on Mac at this follow-up snapshot. The Mac/UTM pilot is available but remains restricted to approved smoke/evidence work. The next missing evidence is a clean post-job idle Runner/clocksource baseline and inspection of the existing monitor's actual completion state; do not start a duplicate monitor until its process/logs have been inspected.


## 10. Clocksource observation and post-job snapshot — 2026-12-24

Read-only inspection of the existing append-only `monitor.log` found 85 timestamped samples from 13:15:22Z through 14:40:34Z (85.2 minutes). Every inspected sample reported `tsc-early`; the warning scan found no matches for TSC instability or clocksource-switch warnings.

- Sample intervals ranged from 60s to 84s; exactly one interval (between samples 63 and 64) was 84s. This is a sampling gap, not evidence of clocksource failure.
- Assessment: **PARTIAL PASS — 85.2-minute sustained observation, one 84-second sampling gap, no instability warning found in the inspected log.** Do not describe it as a strict uninterrupted 60-second cadence test or long-term stability guarantee.
- `initial.log` reports 13:17:21Z and `final.log` reports completion at 14:17:51Z, while append-only `monitor.log` contains samples beyond that point. Because initial/final files are overwritten on later invocations, they do not prove one canonical run boundary for all 85 samples.

The supplied process check at 14:40:34Z found no Runner.Worker, npm, or tsc process; the only matching lines were the diagnostic SSH/Python command itself. This is a candidate post-job idle process snapshot, but not a complete idle Listener baseline because Runner.Listener state, systemd NRestarts, load, clocksource and GitHub online/idle inventory were not all captured simultaneously.

A separate GitHub Actions log review of the two earlier full-quality attempts showed 397 PHPUnit tests passed (2,392 assertions), and MySQL 8.4.13/InnoDB started successfully; both attempts then failed at backend release package smoke because `rsync` was not installed. These were runs under the earlier generic-label routing regression, not validation of corrected PR #298 head and not an approved Mac Quality PASS.

Current evidence classification:
- Clocksource sustained observation: PARTIAL PASS.
- Post-job process quiescence: PARTIAL PASS.
- Complete idle Listener baseline: NOT VERIFIED.
- Full Otragh Quality / Mac parity: NOT VERIFIED.
- No host configuration, Docker permissions, Runner registration, secrets, firewall, VM, reboot, merge, staging or production state was changed.

Next: capture one read-only, simultaneous idle baseline after confirming no queued/running job is assigned to the Mac runner.
