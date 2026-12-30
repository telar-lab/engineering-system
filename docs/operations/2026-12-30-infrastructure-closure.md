# Infrastructure Closure Audit — 2026-12-30 (13:30–14:20 UTC)

This addendum records the 2026-12-30 infrastructure-closure audit. It preserves earlier reports as history and updates live state, completed cleanup, and exact blockers. No merge, release, deployment, Production action, database/payment/SMS change, auto-login change, FileVault change, canonical VM disk write, or administrator-only installation was performed.

Related evidence: [2026-12-26 dual-workstation hardening report](2026-12-26-dual-workstation-hardening-and-runner-readiness.md) and [late evidence addendum](2026-12-26-late-evidence-addendum.md).

## 1. Status snapshot

| Area | Status | Evidence / blocker |
|---|---|---|
| P0 runner legacy labels (`linux-ci`, `msi`) | **COMPLETE** | Removed from all four MSI/WSL role runners via GitHub API on 2026-12-30 13:34–13:35 UTC; all eight dedicated runners remain offline, `busy=false`, no jobs. |
| P0 default-branch hosted-only policy | **BLOCKED (PARTIAL)** | engineering-system `main`, Otragh `main`, and Sania `main` are GitHub-hosted only. Hossein `main` still has `.github/workflows/docs-quality.yml` on `[self-hosted, linux-ci, hossein-mahdavi-services]`. Draft PR #71 is the single hosted-fix candidate, exact-head CI green, unmerged pending owner approval and Vercel Production-target decision. |
| P0 stale self-hosted workflow registrations | **PARTIAL / mitigated** | Disabled six risky non-default workflow registrations via GitHub API; branches/PR history preserved. Hossein open PRs #58/#64/#43 still carry old self-hosted workflow snapshots; they cannot match any dedicated runner because generic labels were removed and runners are offline. |
| P1 System LaunchDaemons + no-login startup | **BLOCKED** | Four LaunchDaemons staged only in `/Users/quy/telar-mac-agent/headless-launchdaemons/`; no `/Library/LaunchDaemons/com.telar.*` exists. Requires administrator authorization, production tunnel key, maintenance window. Current owners are user LaunchAgents (MCP PID 484, tunnel PID 485, UTM PID 579). |
| P1 production tunnel key / System Keychain | **BLOCKED** | `/Users/quy/telar-mac-agent/keys` absent; System keychain item `com.telar.headless-tunnel` absent. No production key created. |
| P1 canonical quiescent clone/cutover | **BLOCKED** | Canonical UTM bundle untouched and running under UTM/QEMUHelper/QEMULauncher; quiescent production clone and cutover require approved maintenance window and privilege. Previous test residue remains 16 GiB + 6 GiB and was not deleted without approval. |
| P1 two physical no-login cold boots | **NOT TESTED** | Cannot be executed from agent session; requires physical/console maintenance action after approved cutover. |
| P1 tunnel failover / network recovery | **NOT TESTED** | No destructive tunnel or network disconnect tests performed; current tunnel healthy (`127.0.0.1:18766` HTTP 200, MCP initialize OK). |
| P1 iPhone Wi-Fi and Cellular OpenCode | **NOT TESTED** | No physical iPhone/device access in agent environment. |
| P2 legacy Ubuntu runner units | **BLOCKED** | `sudo -n` requires interactive authentication. Otragh legacy unit `enabled` + `active/activating` with `NRestarts=161`; Hossein legacy unit `enabled` + `inactive`. Their GitHub registrations are already deleted, so no GitHub jobs can be received. |
| P2 historical workflow/PR cleanup | **PARTIAL** | Six active non-default risky workflows disabled; no branch or PR history deleted. No active jobs or runners were disturbed. |
| P2 MSI live verification | **BLOCKED** | No MSI/WSL2 host access, SSH config, Tailscale, or Windows session available from this host. Preparation and read-only diagnostic script remain under `/home/ciadmin/runner-standard/msi-wsl/`; live Startup, Task Scheduler, WSL2/systemd, rootless Docker, cold boot and recovery remain **UNVERIFIED**. |
| P2 Ubuntu log rotation/retention/timer | **COMPLETE (user-level) / system package BLOCKED** | `logrotate` package is not installed and `/etc` install needs root. Dedicated policy, staged system config/installer, and active user timer `telar-log-rotate.timer` were created and tested. |
| P2 Ubuntu monitoring/alerts | **COMPLETE (monitor update) / residual alert reviewed** | Health monitor now checks MCP `initialize`, single service chain, crash-loop count, disk pressure, dedicated-runner listeners, and separate informational legacy-runner state; alert file and transitions are active. |
| P3 PR #52 documentation | **UPDATED, OPEN, UNMERGED** | This document and event/register entries added; exact-head CI is reported on the pull request. |
| P3 Notion | **BLOCKED** | No Notion integration/MCP tool is available; ready content is in this document and the prior Notion-ready update. |

## 2. P0 — runner labels, default branches, and Hossein PR #71

### 2.1 Runner label cleanup and offline state (13:34–13:35 UTC)

GitHub API DELETE operations returned HTTP 200 for each legacy generic label removal:

- Hossein `msi-wsl-hossein-mahdavi-services` (ID 21): removed `linux-ci` and `msi`.
- Engineering System `msi-wsl-engineering-system` (ID 21): removed `linux-ci` and `msi`.
- Otragh `msi-wsl-otragh` (ID 22): removed `linux-ci` and `msi`.
- Sania `msi-wsl-sania-elevator-platform` (ID 2): removed `linux-ci` and `msi`.

Post-cleanup labels (all `status=offline`, `busy=false`):

| Repository | MSI runner labels | Mac runner labels |
|---|---|---|
| engineering-system | `self-hosted,Linux,X64,engineering-system,telar-msi` | `self-hosted,Linux,X64,engineering-system,telar-mac` |
| otragh | `self-hosted,Linux,X64,otragh,telar-msi` | `self-hosted,Linux,X64,otragh,telar-mac` |
| hossein-mahdavi-services | `self-hosted,Linux,X64,hossein-mahdavi-services,telar-msi` | `self-hosted,Linux,X64,hossein-mahdavi-services,telar-mac` |
| sania-elevator-platform | `self-hosted,Linux,X64,sania-elevator-platform,telar-msi` | `self-hosted,Linux,X64,sania-elevator-platform,telar-mac` |

Runner host state on Ubuntu: zero managed `Runner.Listener` processes under `/home/ciadmin/actions-runners`; dedicated user units remain disabled/inactive.

### 2.2 Default-branch workflow policy (rechecked 13:41 UTC)

- `engineering-system` `main`: `docs-quality.yml` → `ubuntu-latest` (hosted).
- `otragh` `main`: 7 workflow files → `ubuntu-latest`/`ubuntu-24.04` (hosted).
- `sania-elevator-platform` `main`: `docs-quality.yml` → `ubuntu-24.04` (hosted).
- `hossein-mahdavi-services` `main`: `docs-quality.yml` → `[self-hosted, linux-ci, hossein-mahdavi-services]` — **still violating** hosted-only policy. Because `linux-ci` was removed from all runners, a new main-branch run will queue and cannot execute on a private runner.

### 2.3 Hossein PR #71 exact state and Vercel Production-target analysis

- Head `dcdc077bebd6b7d99b6e5f1ae491d0ada39d41a9`, base `main` `a03d92bcb0641ef04a9918cb415603df199d483a`; Draft/open, `mergeable=MERGEABLE`, `mergeStateStatus=UNSTABLE`, no review/approval.
- Exact-head CI: `Documentation integrity` **SUCCESS** (run `51792474745`, job `160116838413`, 2026-12-25).
- Vercel check on PR head: **failure** — `Deployment rate limited — retry in 24 hours` (`api-deployments-free-per-day`, free plan limit). It does not indicate application test failure.
- Production-target effect: GitHub commit statuses on Hossein `main` (`a03d92bc...`) show Vercel Production deployment activity (`Vercel is deploying your app` followed by `Deployment has failed`, referring to `dpl_GS5X7H3jAUSEMJqSJYDDiknURnzw`). The connected Vercel project `hossein-mahdavi-services` tracks `main` as Production branch; PR #71 only changes CI/docs/tests, but merging it pushes to `main` and can trigger a Production-target Vercel deployment. No Vercel setting, domain, environment, or deployment was changed.
- Disposition: PR #71 remains Draft/unmerged; no duplicate CI PR was opened. A 2026-12-30 audit comment was added to PR #71 recording label cleanup and the Production-target side effect. A separate owner-approved deployment-isolation change is required if zero Production-trigger behavior is mandatory.

### 2.4 Historical workflow cleanup (13:45 UTC)

Six active non-default workflow registrations with self-hosted runner targeting or stale smoke scope were disabled via `PUT /actions/workflows/<id>/disable` (HTTP 204; branches and PR history preserved):

- engineering-system `465216818` `.github/workflows/dual-workstation-standard.yml` (closed PR refs #45/#46).
- sania-elevator-platform `462333954` `.github/workflows/runner-smoke.yml` (closed PR #6 branch).
- otragh `462082006` `backend-quality-msi-validation.yml`.
- otragh `462172618` `composer-security-remediation.yml`.
- otragh `467221244` `private-runner-e2e-smoke.yml`.
- otragh `466882650` `rootless-docker-pilot-smoke.yml`.

Hossein open PRs #58 (non-draft), #64 (draft), and #43 (draft) were not closed or edited; their old workflow snapshots cannot use any cleaned/offline runner. Other historical Otragh workflow registrations listed by the API were left untouched because they are outside the verified risky set or are active non-self-hosted cleanup workflows; no jobs were dispatched.

## 3. P1 — Mac headless/no-login and tunnel-key readiness (rechecked 13:43 UTC)

- Mac host: macOS 11.7.11 (`20G1443`), MacBookPro11,2, uptime 1h15m; FileVault already **Off** (not changed by this audit); `autoLoginUser` domain absent; no auto-login was enabled.
- Current owners remain user LaunchAgents: MCP `node server.js` PID 484 on `127.0.0.1:18765` (health HTTP 200), tunnel SSH PID 485 forwarding `127.0.0.1:18766`, UTM GUI PID 579 with QEMUHelper PID 780 / QEMULauncher PID 783. No port 2222 listener. No `/Library/LaunchDaemons/com.telar.*`.
- Canonical bundle remains under UTM control and was not opened by any headless QEMU process. No headless test process is running.
- Staged files under `/Users/quy/telar-mac-agent/headless-launchdaemons/` still pass `plutil -lint` for four plists, `bash -n` for scripts, and `py_compile` for `run-headless-vm.py`. A README filename typo was corrected to `install-headless-launchdaemons.sh`.
- `/Users/quy/telar-mac-agent/keys` and System keychain item `com.telar.headless-tunnel` do not exist. No production key or passphrase was created or printed.
- Headless test residue `/Users/quy/telar-mac-agent/headless-test` (16 GiB) and `headless-test2` (6 GiB) remains untouched; deletion requires explicit approval.
- **BLOCKED / NOT TESTED:** admin-authorized installation of four LaunchDaemons, real System LaunchDaemon-context validation, quiescent canonical clone/cutover, production key creation, two physical cold boots without login, tunnel destructive failover/recovery, iPhone Wi-Fi/Cellular checks. Rollback remains restore user LaunchAgents (backups under `/Users/quy/opencode-backups/mac-2026-12-26/`) and restart UTM; no production cutover has occurred.

## 4. P2 — Ubuntu cleanup, log rotation, monitoring, and MSI

### 4.1 Ubuntu runtime and legacy runner units (13:41–13:46 UTC)

- Ubuntu 26.04.1 LTS, kernel `7.0.0-48-generic`, host `telar-private-ci`. OpenCode supervisor service active with single chain: `opencode-supervisor.sh` PID 1596 and `/home/ciadmin/.opencode/bin/opencode serve --service` PID 2296 listening on `127.0.0.1:49374` (HTTP 401 expected). Health and log-rotate timers active. Tunnel listener `127.0.0.1:18766`; MCP initialize via tunnel succeeded.
- `sudo -n true` returns `sudo: interactive authentication is required` (rc 1). Legacy units cannot be stopped/disabled by this non-privileged session:
  - `actions.runner.telar-lab-otragh.telar-private-ci-otragh.service`: `enabled`, `active/activating`, `NRestarts=161`, restart loop continues because root unit override `Restart=always`; GitHub registration deleted so no jobs can be received. Evidence line in monitor: `legacy_runner=active`.
  - `actions.runner.telar-lab-hossein-mahdavi-services.telar-private-ci-dama.service`: `enabled`, `inactive/dead`, `NRestarts=0`; GitHub registration deleted.
- **BLOCKED** pending Ubuntu administrator privilege to `systemctl disable --now` both units; no credentials were changed or deleted.

### 4.2 Log rotation/retention/timer (implemented and tested)

`logrotate` is not installed on the Ubuntu host (`command not found`, no `/usr/sbin/logrotate`). Without root/apt, the following user-level policy and timer were created and activated:

- `/home/ciadmin/.config/telar/log-rotation.conf` — daily retention 14 days, max archive trigger 20 MiB.
- `/home/ciadmin/.local/bin/telar-log-rotate.sh` — copy-truncate rotation with gzip compression and archive retention pruning for `health.log`, `alerts.log`, `supervisor.log`, `opencode.log`.
- `/home/ciadmin/.config/systemd/user/telar-log-rotate.service` and `.timer`, enabled and active (`OnCalendar=daily`, `Persistent=true`, randomized delay).
- Test run 13:41 UTC exited 0 and rotated the current logs to `.20261230.gz` (health, supervisor, opencode); OpenCode remained healthy (HTTP 401) and continued writing 326 bytes after truncation.
- Administrator-ready system config and installer staged at `/home/ciadmin/runner-standard/ubuntu-logrotate/telar-infra.logrotate` and `install-ubuntu-logrotate.sh`; installation to `/etc/logrotate.d/telar-infra` and enabling `logrotate.timer` remain **BLOCKED** until `logrotate` is installed with privilege. Script syntax checks passed.
- Backups: `/home/ciadmin/.local/state/telar-infra/backups/telar-health-monitor.sh.before-20261230`.

### 4.3 Health monitoring and alerting (updated and tested)

`/home/ciadmin/.local/bin/telar-health-monitor.sh` now records:

- local OpenCode API HTTP health (200/401 healthy), tunnel/MCP reachability, real MCP `initialize`, supervisor service state, single process chain (`supervisors=1 servers=1`), crash-loop counter (`opencode_nrestarts<=5`), dedicated-runner policy (`listeners=0`), disk pressure (alert at >=85% used or <3 GiB available), and separate informational `legacy_runner` state.
- Alert transitions to `/home/ciadmin/.local/state/telar-infra/alerts.log` and nonzero exit on DOWN. Manual tests on 2026-12-30 returned rc 0 with `STATUS overall=UP ... dedicated_runners=UP(EXPECTED_DISABLED(listeners=0)) ... disk_pressure=UP(used=47% avail=18.5G) ... mcp_protocol=UP(initialize=ok)`.
- A transient `service_chain DOWN (supervisors=2 servers=1)` alert was recorded at 13:41:43 UTC during the audit window and recovered at 13:43:15 UTC with `supervisors=1 servers=1`; supervisor PID 1596 and server PID 2296 never restarted (`NRestarts=0`). The check was tightened to exact command-line matching and re-tested UP. No duplicate listener or service restart was observed.
- Controlled alert verification (13:48 UTC): with an isolated state directory and a deliberately unreachable tunnel URL, the monitor returned `rc=1`, logged `ALERT DOWN tunnel_mcp` and `ALERT DOWN mcp_protocol`, then on recovery returned `rc=0` and logged `RECOVERED` transitions after 2 seconds. A separate synthetic threshold test forced crash-loop and disk-pressure DOWN paths (`rc=1`); production thresholds remain 5 restarts, 85% used, and 3 GiB available.

### 4.4 MSI/WSL2 live verification

- **BLOCKED:** host `telar-private-ci` has no MSI SSH config, no `tailscale` CLI, and no Windows/WSL2 session; only Mac MCP is connected. No live Windows Startup, Task Scheduler, WSL2/systemd, rootless Docker, runner offline-state, cold boot, or recovery test was possible. Preparation under `/home/ciadmin/runner-standard/msi-wsl/` was refreshed to show current labels without legacy `linux-ci`/`msi`; labels were updated in the local runner-standard READMEs and GitHub registrations remain offline.
- Required MSI acceptance evidence remains **NOT TESTED / BLOCKED**: Windows-hosted/console access and a maintenance window for read-only `diagnose-msi.ps1` and recovery tests.

## 5. P3 — PR #52, Notion, and security boundaries

- PR #52 remains open/unmerged on branch `docs/dual-workstation-hardening-2026-12-26`. Earlier exact-head state was `ca82c83c27ebdb2c4ba232100add156c14f7404e` with green Documentation Quality run `51966447035`. This document is the 2026-12-30 update; exact-head CI for the new commit is checked on the PR.
- Notion: **BLOCKED** — no Notion MCP/integration tool exists in the environment; this document and prior Notion-ready content are the handoff text.
- No secrets, private keys, passphrases, tokens, or Keychain contents were printed or committed. No auto-login or FileVault state was changed. No database, payment, SMS, production, deployment, release, or merge action was performed. No canonical VM/backup deletion occurred.

## 6. Recovery and next approvals required

1. Owner approval to merge or revise Hossein PR #71 and decide Vercel Production-target isolation; until then keep Hossein dedicated runners offline and legacy labels removed.
2. Ubuntu administrator authorization to stop/disable both legacy runner units (registrations already deleted) and to install `logrotate`/`/etc/logrotate.d/telar-infra`; no need to delete credentials.
3. Mac administrator authorization + maintenance window for System LaunchDaemons, passphrase-protected restricted tunnel key and System keychain item, final canonical backup/clone, and no-login cutover.
4. Physical access/console for two cold boots without login, iPhone Wi-Fi/Cellular tests, and tunnel/network failover tests.
5. MSI host access and maintenance window for live verification; Notion integration if an authorized connector is provided.

## 7. 14:12–14:20 UTC final workflow/state audit

A second audit parsed workflow YAML `runs-on` values across all remote branches and pull-request heads for the four repositories (engineering-system 58 refs, Otragh 464, Hossein 140, Sania 16). The text-pattern false positive for Otragh `runner-policy.yml` was excluded because the workflow only rejects self-hosted runners and runs on `ubuntu-24.04`.

- **Default branches:** engineering-system, Otragh, and Sania default branches remain GitHub-hosted only. Hossein `main` remains the sole default-branch policy violation: `.github/workflows/docs-quality.yml` job `documentation` uses `[self-hosted, linux-ci, hossein-mahdavi-services]`.
- **Active/queued jobs:** GitHub API reported `queued=0` and `in_progress=0` for all four repositories at 14:19 UTC.
- **Open risky PRs/branches:** Hossein open PR #58 (non-draft), #64 (draft), and #43 (draft) still carry the old self-hosted `docs-quality.yml` snapshot; they cannot match a runner because `linux-ci` was removed and all dedicated runners are offline. Engineering-system historical branches/closed PRs #44/#45/#46/#50 carry `linux-ci` snapshots (also unmatchable). Sania historical branch/closed PR #6 carry `linux-ci` snapshots (also unmatchable).
- **Otragh latent label match:** several historical Otragh branches/closed PR refs carry workflows using `[self-hosted, Linux, X64, otragh]` or the same plus `telar-msi`. Those labels still exist on the offline Otragh runners, so the workflows would match if a dedicated runner were ever activated. Currently zero managed runner listeners exist and all eight dedicated runners are offline; do not activate them until historical workflow snapshots are retired or runner labels are narrowed.
- **Restrictions preserved:** no branch/PR history was deleted, no open collaborator PR was closed or rewritten, no Vercel/database/payment/SMS/production setting was changed, and no secret or key was printed or created.
