# Infrastructure Closure Audit — 2026-12-30 (13:30–15:10 UTC)

This addendum records the 2026-12-30 infrastructure-closure audit. It preserves earlier reports as history and updates live state, completed cleanup, and exact blockers. Section 8 appends the 14:35–15:10 UTC supplemental closure evidence. No merge, release, deployment, Production action, database/payment/SMS change, auto-login change, FileVault change, canonical VM disk write, or administrator-only installation was performed.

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

## 8. Supplemental closure (14:35–15:10 UTC)

### 8.1 Hossein `main` hosted-only fix and Vercel Production boundary

- Independent hosted-only fix: Draft PR #101, branch `ci/68-main-docs-quality-hosted`, head `ecd043e5ba9ae3b1fd380703760e866164f025b1`, based on `main` `a03d92bcb0641ef04a9918cb415603df199d483a`. Only `.github/workflows/docs-quality.yml` changed: `runs-on` is now `ubuntu-24.04` with a project-policy comment. No workflow change was made on `main`; no merge occurred.
- Exact-head hosted CI: run `52772145586` (Documentation quality) / job `163339386499` **SUCCESS** on hosted runner `GitHub Actions 1000005583`, runner group `GitHub Actions`, labels `ubuntu-24.04`; started `2026-12-30T14:39:55Z`, completed `2026-12-30T14:40:01Z`. Four Python docs tests and `scripts/validate_docs.py` passed. No dedicated runner was used.
- PR state at 15:06 UTC: `OPEN`, Draft, `MERGEABLE`/`CLEAN`, unmerged. Comment `2026-12-30T14:50:22Z` (`https://github.com/telar-lab/hossein-mahdavi-services/pull/101#issuecomment-8224647397`) records the exact-head CI and Vercel boundary. PR #71 remains separate, untouched, Draft/open at `dcdc077bebd6b7d99b6e5f1ae491d0ada39d41a9`, `MERGEABLE`/`UNSTABLE` with Documentation integrity SUCCESS and Vercel FAILURE (deployment rate limit). PRs #58, #64, #43 remain open/untouched; Issue #68 remains OPEN.
- Vercel finding: GitHub repository hooks API returns `[]` and the repository has no `vercel.json`/deployment config, but external Vercel Git integration remains active: `main` `a03d92...` still has Vercel statuses `pending` then `failure`; PR #71 has a Vercel Preview check; `main` is unprotected (branch protection API 404). PR #101 had only the `Documentation integrity` check at 15:06 UTC (no Vercel check observed yet). Merging either hosted fix into `main` can trigger a Vercel Production-target deployment. No Vercel project/Production branch setting was changed. Guaranteed Production prevention is impossible through CI-only changes while `main` auto-deploys; both PRs stay Draft/unmerged pending owner approval or Vercel Production isolation. After a future merge, the first `main` run would queue until the hosted workflow is present because `linux-ci` is removed and all dedicated runners remain offline.

### 8.2 Otragh latent-workflow mitigation and post-mitigation reconciliation

- At 14:42 UTC the broad `otragh` label was removed via GitHub API from the two repo-scoped Otragh registrations (HTTP 200; reversible): runner ID 22 `msi-wsl-otragh` now `[self-hosted,Linux,X64,telar-msi]`; runner ID 23 `telar-mac-otragh` now `[self-hosted,Linux,X64,telar-mac]`. Repository scope and runner names preserve Otragh identity, and management/role labels `self-hosted,Linux,X64,telar-msi|telar-mac` are preserved. The other six dedicated runners retain their repo identity labels: engineering-system, hossein-mahdavi-services, and sania-elevator-platform runners each carry `[self-hosted,Linux,X64,<repo>,telar-msi|telar-mac]`.
- All eight dedicated runners were `offline`, `busy=false` at 15:07 UTC; no active or queued workflow runs/jobs existed in any of the four repositories at 15:07 UTC; no `Runner.Listener` process existed on Ubuntu. The four Otragh risky workflows remain `disabled_manually`: `462082006` `backend-quality-msi-validation.yml`, `462172618` `composer-security-remediation.yml`, `467221244` `private-runner-e2e-smoke.yml`, `466882650` `rootless-docker-pilot-smoke.yml`; engineering-system `465216818` `dual-workstation-standard.yml` and Sania `462333954` `runner-smoke.yml` also remain `disabled_manually`.
- Fresh 14:51 UTC reconciliation over all previous refs (engineering-system 58, Otragh 468, Hossein 141, Sania 16) parsed workflow YAML `runs-on` values against live runner label sets. Literal self-hosted sets remain present in historical refs (engineering-system 16 jobs; Otragh 33 `[self-hosted,Linux,X64,otragh]` + 15 `...otragh,telar-msi` + 2 `...otragh,linux-ci`; Hossein 13 `...linux-ci,hossein-mahdavi-services` + 4 expression-based refs; Sania 2 `...linux-ci,sania-elevator-platform`), but **matching jobs against current runner labels = 0 in every repository**. Evidence: `/home/ciadmin/.local/state/telar-infra/2026-12-30/reconcile-runs-on-postlabel.md`; pre-mitigation output remains at `reconcile-runs-on.md`. No branches, PR refs, or PR history were deleted, and no other identity labels were removed. Reverting the Otragh `otragh` label would restore historical matches, so it is an owner decision only after historical snapshots are retired.

### 8.3 Ubuntu administrator cleanup and logrotate packages

- Live Ubuntu state at 15:06 UTC: `actions.runner.telar-lab-otragh.telar-private-ci-otragh.service` is `enabled`, `activating`, `MainPID=0`, `Result=success`, `NRestarts=428` (restart loop continues via root drop-in `Restart=always`/`RestartSec=10` after deleted registration); `actions.runner.telar-lab-hossein-mahdavi-services.telar-private-ci-dama.service` is `enabled`, `inactive`, `MainPID=0`, `Result=success`, `NRestarts=0`. Both run as `github-runner`. No legacy `Runner.Listener` or `runsvc.sh` process was observed. `sudo -n true` returns `interactive authentication is required` (rc 1); `logrotate` binary is absent. User timers `telar-log-rotate.timer` and `telar-health.timer` are active.
- Staged administrator package `/home/ciadmin/runner-standard/ubuntu-legacy-runner-cleanup/` (scripts mode 755, `bash -n` passed, not executed):
  - `stop-disable-mask-legacy-runners.sh`: requires root; stops and disables both units, preserves original unit files and drop-ins under root-only `/var/backups/telar/legacy-units-<UTC>/etc/systemd/system/`, reloads systemd, masks both unit names, verifies inactive/masked state, and fails if any legacy runner process remains.
  - `archive-legacy-runner-state.sh`: requires root; writes a root-only mode-600 compressed tar under `/var/backups/telar/archives/` including `/opt/actions-runner/otragh` (~1.2 GiB), `/opt/actions-runner/dama` (~1.1 GiB), `/home/github-runner` (root-owned), and unit backups; prints only archive path, size, member count, and SHA-256. It never prints or copies secret contents and does not delete originals. Stale credentials/working trees stay in the root-only archive; removal is a separate owner decision after archive verification.
  - `README.md`: exact stop/disable/mask, archive evaluation, verification, and reversible rollback commands. No credentials were changed or exposed.
- Staged system logrotate package `/home/ciadmin/runner-standard/ubuntu-logrotate/README.md` (config `telar-infra.logrotate`, root installer `install-ubuntu-logrotate.sh`, `bash -n` passed): exact `sudo apt-get update && sudo apt-get install -y logrotate`, installer validation with `logrotate -d`, and verify commands. The active user-level rotation timer remains preserved until the administrator confirms system rotation works.

### 8.4 Mac Stage A review and pre-install fixes (no Stage B)

- Service ownership and startup order: four staged plists (`com.telar.headless-vm`, `com.telar.mac-agent-mcp`, `com.telar.mac-agent-tunnel`, `com.telar.log-maintenance`) are root-owned definitions (`root:wheel` 644 when installed) that run jobs as `UserName=quy` / `GroupName=staff`. No system Telar LaunchDaemon is installed (`/Library/LaunchDaemons/com.telar.*` absent). Existing user LaunchAgents remain active with baseline PIDs 484 (MCP), 485 (tunnel), 579 (UTM); nothing was stopped or restarted. launchd starts jobs as quy; VM wrapper uses flock/duplicate-process checks; MCP binds `127.0.0.1:18765`; tunnel supervisor waits for `127.0.0.1:2222` (QEMU user-mode hostfwd to guest 22) and `127.0.0.1:18765`, then opens reverse SSH with pinned host key; log maintenance runs `rotate-logs.sh` daily. No WindowServer/UTM GUI dependency is intended in the headless path.
- Verified dependencies: macOS 11.7.11 build `20G1443`; Python 3.8.9 `/usr/bin/python3`; Node v22.23.3 `/usr/local/bin/node`; OpenSSH 8.1p1; QEMU softmmu framework `qemu-x86_64-softmmu` present (50,311,648 bytes); launcher `/Users/quy/telar-mac-agent/tools/qemu-headless-launcher` ad-hoc signed x86_64 Mach-O, `codesign --verify --strict` valid, entitlements `com.apple.security.cs.allow-jit` + `com.apple.security.cs.hypervisor`; `server.js` and Node present; `utmctl` present.
- Stage A fixes applied in staging: pinned `[127.0.0.1]:2222` ed25519 host key in `/Users/quy/telar-mac-agent/headless-known_hosts` (fingerprint `SHA256:1+X3dDkP4pouJSp7vCGGAfkRKZGuf208c4gFIdGn9oE root@telar-private-ci`); tunnel now uses `StrictHostKeyChecking=yes`, `UserKnownHostsFile=/Users/quy/telar-mac-agent/headless-known_hosts`, `GlobalKnownHostsFile=/dev/null`; tunnel waits for MCP port 18765 before SSH. Installer preflight now validates required paths, plist lint, `bash -n`, Python syntax, known_hosts presence/parse, Node/server.js/QEMU/launcher presence, launcher codesign, backup parent, UTM/QEMU process and `lsof` canonical-disk open checks, >=20 GiB free, key parse/encrypted/empty-passphrase rejection, key owner/mode, scripts mode, and root-owned 700 backup/disabled directories with `umask 077`.
- Updated staged docs: `/Users/quy/telar-mac-agent/headless-launchdaemons/README.txt` (7,809 bytes) and new `/Users/quy/telar-mac-agent/headless-launchdaemons/STAGE-B-RUNBOOK.md` (16,768 bytes) covering key generation, hidden-passphrase System Keychain item (`security add-generic-password ... -T /usr/bin/security -w "$TUNNEL_PASS" /Library/Keychains/System.keychain`; isolated temp-keychain tests confirmed explicit keychain path cannot be combined with prompt-only final `-w` and were cleaned up), restricted `authorized_keys` (`restrict,port-forwarding,permitlisten="127.0.0.1:18766",command="/bin/false"`), stopped-VM APFS clone backup with checksums, installer/cutover validation, two physical no-login cold boot procedure, rollback, 90-day key rotation/revocation, and logrotate boundary. Pre-fix staging files were backed up to `/Users/quy/telar-mac-agent/backups/stage-a-20261230/`.
- Stage A validation: all four plists lint OK; `bash -n` passed for installer/tunnel/askpass; wrapper Python syntax OK; pinned known_hosts fingerprint parses; `ssh -G` accepted strict host-key options; launcher codesign strict verified. These are lint/static checks only and are **not** proof of no-login startup.
- Disk/backup and untouched state: canonical bundle ~15 GiB (qcow2 ~16 GiB), Data volume ~64 GiB free; existing `/Users/quy/opencode-backups/mac-2026-12-26` has no full VM copy; test copies `/Users/quy/telar-mac-agent/headless-test` (~16 GiB) and `headless-test2` (~6 GiB) remain untouched. Production key directory `/Users/quy/telar-mac-agent/keys` is absent; System Keychain item `com.telar.headless-tunnel` is absent; canonical VM was not modified. Stage B (key creation, System Keychain item, LaunchDaemon install, privilege changes, stopped-VM consistent clone, cutover, cold boots) remains **BLOCKED** on administrator authorization and a maintenance window.

### 8.5 Supplemental risk, rollback, and owner actions

- Mission status remains **PARTIAL**. It cannot become COMPLETE without two real physical no-login cold boots, real iPhone Wi-Fi/Cellular OpenCode tests, and the remaining MSI/Notion evidence.
- Open risks: Hossein `main` Production auto-deploy boundary; Otragh historical workflow snapshots would match if the `otragh` label were restored or a dedicated runner were accidentally activated (currently zero matches); Ubuntu legacy Otragh unit restart loop continues (`NRestarts=428`) until administrator action; Ubuntu system logrotate absent; Mac Stage B maintenance/cutover and no-login validation; MSI/WSL2 live verification UNVERIFIED; Notion BLOCKED (no connector).
- Rollback: Hossein PRs remain unmerged (no Production effect performed); Otragh label removal is API-reversible only by explicit owner decision (restoring it reopens latent matches); Ubuntu units are not changed until the administrator runs the staged scripts, and rollback uses the preserved unit backup directory; Mac rollback commands are in `STAGE-B-RUNBOOK.md` §7 and keep the canonical bundle/pre-change backups untouched.
- Required owner actions: (1) decide Hossein PR #101/#71 merge and Vercel Production isolation; (2) authorize Ubuntu legacy-unit cleanup/archive and `logrotate` package install; (3) authorize Mac Stage B maintenance window and two physical no-login cold boots; (4) provide authorized MSI host access/maintenance and a Notion connector; (5) perform physical iPhone Wi-Fi/Cellular and tunnel/network failover tests.

## 9. Supplemental closure (2026-12-30 15:10 to 2026-12-31 11:35 UTC)

### 9.1 Mac GUI launch audit, loginwindow behavior, staging hardening, and copy-level validation

- **Boot-time GUI source identified (read-only audit, 2026-12-30 16:22 UTC):** macOS loginwindow persistent-app restoration, not a Telar agent, launched the visible apps. `/Users/quy/Library/Preferences/ByHost/com.apple.loginwindow.4066184C-86D0-5498-ADDD-3CFCC631A844.plist` key `TALAppsToRelaunchAtLogin` listed Firefox, Finder, Terminal, and UTM (`Hide=1`); loginwindow logs showed `persistentAppPreLaunch` at the 19:35 local login, and user LaunchAgent `com.telar.utm-autostart` then started the canonical VM via UTM GUI/`utmctl`. Live processes observed: UTM PID 629, QEMUHelper 852, QEMULauncher 855, Node MCP 546 on `127.0.0.1:18765`, SSH tunnel 547. There were no Telar entries in `/Library/LaunchDaemons` or `/Library/LaunchAgents`, no crontab, and no UTM calls in shell startup files. Auto-login is not configured (`/etc/kcpassword` absent; `/Library/Preferences/com.apple.loginwindow autoLoginUser` absent); FileVault was Off. No auto-login/FileVault changes and no live app/VM stops were performed.
- **Preference handling is not durable while a GUI session is active:** at 16:40 UTC (local 20:10) loginwindow prefs were backed up as quy to `/Users/quy/telar-mac-agent/backups/stage-a-20261230-v3-pre/gui-restore/` and `TALAppsToRelaunchAtLogin` was deleted with `TALLogoutSavesState=0` written. Active loginwindow repopulated the key with 5 running apps by local 20:22:55 (UTC 16:52:55); snapshot saved as `loginwindow-repopulated-20261230-202255.plist`. At local 20:27:45 (UTC 16:57:45) the key was written as an explicit empty array and read back `TALAppsToRelaunchAtLogin=()` with `TALLogoutSavesState=0` (101-byte plist). On 2026-12-31 at 11:34 UTC (local 15:04:39) the active session had again repopulated the key with Firefox, Terminal, UTM (`Hide=1`), and Finder (448-byte plist); snapshot saved as `loginwindow-repopulated-20261231-150439.plist`. Clearing is therefore defense-in-depth for later logins and **not** durable while logged in; Stage B must clear it immediately before physical power-off (or from a no-GUI context), re-verify, and confirm it stays empty after the no-login cold boot. This preference is not by itself proof of no-login startup.
- **Staging hardened (not installed):** all four plists lint OK with `ExitTimeOut` values (`headless-vm` 150 s; mcp/tunnel/log-maintenance 30 s). Installer now backs up loginwindow prefs, writes `TALAppsToRelaunchAtLogin` as an empty array and `TALLogoutSavesState=false` as quy (with a printed caveat that active loginwindow can repopulate it), pre-creates/chowns launchd log files to `quy:staff`, verifies key encryption/owner/mode and pinned known_hosts, checks dependencies/codesign/UTM/lsof/disk free, and still requires root and passing preflight. `run-headless-vm.py` duplicate-lock refusal now exits 1. `rotate-logs.sh` trims `*.log`, `*.out`, `*.err` and `command-audit.jsonl` and supports `TELAR_LOG_DIR`; isolated rotation test in `/Users/quy/telar-mac-agent/headless-test/log-rotate-test-20261230` passed (files trimmed to 100 bytes at 1000 threshold, small.log unchanged, audit trimmed from 6000 to 5000 lines). `bash -n`, plist lint, and wrapper Python syntax passed. Pre-change backup: `/Users/quy/telar-mac-agent/backups/stage-a-20261230-v3-pre/`. Updated staging docs: `/Users/quy/telar-mac-agent/headless-launchdaemons/README.txt` (12,563 bytes) and `STAGE-B-RUNBOOK.md` (22,531 bytes).
- **Controlled headless copy test (test copy only, NOT acceptance):** 2026-12-30T16:41:44Z-16:49:07Z on `/Users/quy/telar-mac-agent/headless-test2` with alternate hostfwd `127.0.0.1:2225` and isolated state/log dirs. Artifact: `/Users/quy/telar-mac-agent/headless-test2/logs-20261230-controlled-164144Z/test-summary.txt`. Guest SSH host key arrived after 68 s; scanned ed25519 fingerprint and key blob matched pinned `headless-known_hosts` exactly (`SHA256:1+X3dDkP4pouJSp7vCGGAfkRKZGuf208c4gFIdGn9oE`); wrapper Python PID 2222 spawned direct child `qemu-headless-launcher` PID 2230 listening on `127.0.0.1:2225`; no UTM/QEMUHelper/QEMULauncher ancestry; live UTM PID 629 unchanged. `lsappinfo` app count stayed 9 with no qemu/headless entries and no window owned by qemu-headless-launcher; window-list diffs showed only unrelated loginwindow/Control Center/System Preferences windows in the active GUI session. SIGTERM sent QMP `system_powerdown`; headless QEMU stopped rc=0 in 39 s; port closed; no disk users; qmp.sock/pid removed. This validates process/network/stop behavior only, not no-login startup or GUI acceptance.
- **Lock/duplicate refusal and stop fallback (test copy only):** 2026-12-30T16:49:44Z-16:53:31Z. Artifact: `/Users/quy/telar-mac-agent/headless-test2/logs-20261230-lock-164944Z/lock-test-summary.txt`. Same state-dir second wrapper exited 1 with `another headless VM wrapper already holds .../headless-vm.lock; no start requested`; duplicate disk with different state-dir exited 1 with `ERROR disk appears in use by pids=[2432, 2439]; refusing duplicate start`; no listeners were created on attempted ports 2226/2227. SIGTERM while the guest was still booting caused QMP `system_powerdown`, 90 s wait, QMP quit fallback, wrapper exit 0 after 91 s, port closed and no disk users.
- **Still not executed (BLOCKED/NOT TESTED):** no production key, no System Keychain item `com.telar.headless-tunnel`, no Ubuntu `authorized_keys` change, no stopped-canonical-VM consistent clone/backup, no system LaunchDaemon install, no cutover, no physical no-login cold boot, no iPhone Wi-Fi/Cellular test. `/Users/quy/telar-mac-agent/keys` is still absent; `/Library/LaunchDaemons` has no Telar entries; canonical VM/backups were not modified; test copies `headless-test` and `headless-test2` remain and are not production backups.

### 9.2 Read-only GitHub/Ubuntu recheck (2026-12-31 11:36-11:38 UTC)

- Evidence artifact: `/home/ciadmin/.local/state/telar-infra/2026-12-30/final-github-ubuntu-recheck-20261231.md`; Mac addendum: `/home/ciadmin/.local/state/telar-infra/2026-12-30/mac-gui-headless-copy-validation.md`.
- Ubuntu: `sudo -n true` rc=1 (`interactive authentication is required`); `logrotate` still absent; legacy Otragh unit `enabled`, `activating` auto-restart, `MainPID=0`, `NRestarts=10`; legacy Hossein unit `enabled`, `inactive`, `MainPID=0`, `NRestarts=0`; no legacy `Runner.Listener`/`runsvc.sh` process. User timers `telar-log-rotate.timer` and `telar-health.timer` both `active`. Staged cleanup/logrotate packages remain unexecuted.
- GitHub dedicated runners: all eight `offline`, `busy=false`, with repo identity labels intact. Otragh labels remain narrowed to `[self-hosted,Linux,X64,telar-msi]` and `[self-hosted,Linux,X64,telar-mac]` (no broad `otragh` label). Queued runs 0 in all four repositories. Engineering-system, Hossein, and Sania had 0 in-progress runs. Otragh initial in-progress count was 3; detailed query immediately afterward returned 2 active runs from a new `pull_request` branch `fix/workspace-draft-close-confirmation-2026-12-31` created `11:36:11Z`: runs `52957496634` (`Local Admin SPA Browser E2E`) and `52957496737` (`Backend quality gates`). Both jobs (`163961987473`, `163961995429`) ran on GitHub-hosted `ubuntu-24.04` runners in group `GitHub Actions` (runner names `GitHub Actions 1000006282` and `1000006283`); no dedicated Mac/MSI runner job was present. The runs were not triggered by this closure work.
- Six disabled workflow registrations remain `disabled_manually`: engineering-system `465216818`; Sania `462333954`; Otragh `462082006`, `462172618`, `467221244`, `466882650`. PR #101 remains Draft/open/`CLEAN` at `ecd043e5ba9ae3b1fd380703760e866164f025b1`; PR #71 remains Draft/open/`UNSTABLE` at `dcdc077bebd6b7d99b6e5f1ae491d0ada39d41a9`; PR #52 remains open/unmerged. No merge, workflow edit, runner change, Vercel/Production setting change, or repository history change occurred.

### 9.3 Closure status after supplemental work

- Mission remains **PARTIAL**. Stage A review, staging hardening, GUI root-cause identification, copy-level process/network/stop tests, read-only rechecks, and documentation are complete.
- Remaining blockers are unchanged: Mac Stage B administrator authorization/maintenance window (production restricted key, System Keychain item, Ubuntu `authorized_keys`, stopped-canonical-VM consistent backup/clone, LaunchDaemons install/cutover, rollback validation); two real physical cold boots with no macOS login and GUI/window/Dock acceptance; iPhone Wi-Fi/Cellular OpenCode tests; network disconnect/reconnect and tunnel/MCP recovery; Ubuntu interactive-admin stop/disable/mask plus system `logrotate` install; Hossein PR #101/#71 merge/Vercel Production isolation owner decision; MSI/WSL2 live verification (remains `UNVERIFIED`); Notion connector (remains `BLOCKED`).
- No claim is made that plist lint, code-sign verification, manual copy-level QEMU runs, clone tests, or simulated checks prove no-login startup or physical acceptance. The canonical VM and existing backups were not modified; test copies were not deleted.

## 10. Urgent mission Stage 1 diagnosis — 2026-12-31 11:53–12:01 UTC

**Status: PARTIAL.** Read-only diagnosis and staging/repo documentation only; no production fix was executable without administrator authorization and a maintenance window. Full local evidence: `/home/ciadmin/.local/state/telar-infra/2026-12-30/urgent-mac-diagnosis-20261231.md`; Ubuntu sample `/tmp/opencode/ubuntu-perf-baseline-20261231.txt`.

### 10.1 Baseline

- **Mac:** macOS 11.7.11 (20G1443), MacBookPro11,2, 8 logical CPUs / 4 physical cores, 16 GiB RAM, boot 11:22:23Z, console login `quy` 11:23:49Z (active GUI session). Load 2.73/2.79/3.72 at 11:53Z and 1.94/2.30/3.10 at 12:01Z. `memory_pressure` free 90%; swap 0.00M; Data volume 64 GiB free; `iostat` peak ~2.29 MB/s; `pmset -g therm` CPU_Speed_Limit 100, no thermal warning.
- **Processes:** QEMULauncher PID 894 consumed 68.8–213% host CPU in the 30 s sample (170–253% in the 11:53 initial snapshot), RSS ~4.5–5.0 GB for the 4096 MB guest; UTM PID 890 + QEMUHelper PID 891; Firefox PID 705 (started local 14:56:34/11:26:34Z) with helpers (~1.5 GB total RSS); Node MCP PID 481 on `127.0.0.1:18765`; SSH tunnel PID 482; no port 2222 listener; no headless wrapper; loginwindow PID 137, Dock PID 389, WindowServer PID 134.
- **Canonical VM:** `Telar-Private_CI` UUID `6C3BA266-006F-4B42-83DC-1971C73E2E60`, status `started`, bundle `.../telar-private-ci-backup-2026-12-20.utm`; QEMU `-smp cpus=8,sockets=1,cores=4,threads=2 -m 4096 -accel hvf -netdev vmnet-shared`; UTM Config.plist System CPUCount=0 (resolves to all 8 logical threads), MemorySize=4096, Hypervisor=1. Other three UTM VMs stopped.
- **Startup sources:** no System Events login items; no crontab; no shell startup autostart matches; no Telar entries in `/Library/LaunchDaemons` or `/Library/LaunchAgents`; user LaunchAgents are Google updater/keystone, Tunnelblick, V2RayU, `com.telar.log-maintenance`, `com.telar.mac-agent-mcp`, `com.telar.mac-agent-tunnel`, `com.telar.utm-autostart` (plus `.backup-*`). `TALAppsToRelaunchAtLogin` at 11:58Z held Firefox (Hide=0), Finder (Hide=0), UTM (Hide=1); `TALLogoutSavesState=0`.
- **Ubuntu guest (`telar-private-ci`):** 8 vCPU, 3392 MiB RAM, load 0.40/0.68/0.94 at 12:00:34Z, 0 swap used, root 47% used/18.4 GiB free, 5–10% user+sys CPU, health monitor `overall=UP` (OpenCode 401 healthy, tunnel 200, supervisor active, single service chain, MCP initialize OK, dedicated listeners 0). Legacy Otragh systemd unit NRestarts 10 (11:38Z) → 71 (11:56:07Z) → 75 (12:00:34Z) → 81 (12:01:00Z); Restart=always RestartSec=10; journal reports `Failed to create a session. The runner registration has been deleted from the server` after each ~18 s run (~7.9–14.2 s CPU per cycle, ~25–45% of one guest core continuously); OpenCode serve ~32% of a guest core / ~1 GB, mysqld ~7%, snapd ~1%. `sudo -n -l` rc=1 (`interactive authentication is required`); system logrotate absent.

### 10.2 Root causes

- **GUI/startup apps:** loginwindow persistent-app restoration is the session GUI source and its `TALAppsToRelaunchAtLogin` list repopulated again by 11:58Z (Firefox/Finder/UTM); loginwindow logs show PersistentAppsSupport tracking/relaunching Firefox, Terminal, and UTM, and `TALAppsToRelaunchAtLogin` persisted. In addition, the user LaunchAgent `com.telar.utm-autostart` launched UTM 4.7.5 hidden via Launch Services at 11:24:06Z; registry initialized 11:24:13Z; UTM PID 560 crashed at 11:24:16Z with `EXC_CRASH (SIGABRT)`, `NSInternalInconsistencyException: Invalid parameter not satisfying: [self canBecomeMainWindow]` (crash report `UTM_2026-12-31-145431_qolzams-MacBook-Pro.crash`). The script's `utmctl start --hide` failed and logged `VM startup not confirmed within 180s; safe retry on next interval` at 11:28:20Z. The canonical VM started only after a separate Dock/AppleEvent activation at 11:29:27Z (QEMU start 11:29:34Z). Terminal launched 11:26:26Z and quit 11:29:21Z; Firefox launched 11:26:34Z. No Telar system daemon, crontab, or shell hook launches GUI apps. Hidden UTM GUI launch is therefore crash-prone as well as login-bound; the staged headless system LaunchDaemon path (no UTM.app/loginwindow/LS) is required, plus clearing loginwindow state immediately before the maintenance power cycle and verifying after no-login cold boot.
- **Performance:** dominant host CPU consumer is QEMULauncher (68–213%, earlier 170–253%) driven by guest demand: legacy Otragh unit crash-loop due to deleted runner registration (~25–45% of a guest core plus network/log churn), OpenCode agent server (~32% of a guest core, ~1 GB), periodic diagnostic bursts, mysqld (~7%), snapd, and health monitor; the 8-vCPU VM allocation has no host headroom on the 8-thread Mac (4 physical cores). Restored Firefox helpers and UTM GUI add load/memory but are not the dominant CPU source. No memory pressure (90% free), no swap, low disk I/O, and no thermal throttling — the bottleneck is CPU contention and restart-loop bursts, not RAM/swap/disk/thermal.
- **Services/headless:** MCP and tunnel remain user LaunchAgents requiring a logged-in GUI session; no root LaunchDaemon, tunnel key, System Keychain item, authorized_keys change, or port 2222 listener exists (Stage B staged only).

### 10.3 Actions and attempted fixes

- No production changes executed: no edits to scripts/LaunchAgents/VM bundle or config/backups/keys/Keychain/authorized_keys/systemd units/workflows/runners/branches/PR #101/#71; PR #52 remains open/unmerged. Blocked items: Mac Stage B needs administrator authorization/maintenance window (stopped-VM clone backup, four system LaunchDaemons, key/Keychain/authorized_keys, cutover, rollback/recovery/duplicate-refusal, two physical no-login cold boots); Ubuntu legacy Otragh stop/disable/mask and system logrotate need interactive administrator authentication; VM CPU tuning (8→4 logical recommended after clone backup, reversible) and GUI/loginwindow fix require the stopped-VM maintenance window; iPhone/network tests need physical device access.
- Staging docs updated with read-only addendum (backups `/Users/quy/telar-mac-agent/backups/stage-a-20261231-pre/`): `/Users/quy/telar-mac-agent/headless-launchdaemons/README.txt` (15,435 bytes) and `STAGE-B-RUNBOOK.md` (24,824 bytes); no plist/script/installer behavior changed.
- PR #52 docs updated on branch `docs/dual-workstation-hardening-2026-12-26`; prior commit `9d2417eba0083af4a5c0d13bae13b99c246dca7d` passed exact-head hosted Documentation Quality run `52961208998` / job `163974231639` SUCCESS (12:03:56–12:03:59 UTC, `ubuntu-latest`); PR remains open/non-Draft and unmerged.
- No after-fix performance state exists (fixes blocked); before baseline recorded above. Steady-state 30 s: QEMULauncher 68–162% (end 71.7%), host CPU 78–90% idle at samples, load ~2.0, `memory_pressure` 90% free, swap 0, low I/O; guest load 0.40, Otragh unit NRestarts 79→81.

### 10.4 Acceptance snapshot (real evidence only)

| Criterion | Status | Gap/evidence |
|---|---|---|
| Stage 1 baseline + startup/process/config audit | **PASS** | Read-only baseline and root causes recorded (this section; local evidence file). |
| GUI launch cause fixed (not Hide/Minimize) | **BLOCKED** | Root cause proven (loginwindow restore + UTM hidden-LS crash); Stage B headless LaunchDaemons need admin/maintenance window. |
| VM/services decoupled from GUI | **BLOCKED** | No system LaunchDaemons installed; current MCP/tunnel/VM autostart are user LaunchAgents. |
| Performance root cause fixed | **BLOCKED** | Causes identified; Otragh unit stop/disable needs admin; VM CPU tuning needs stopped-VM window; GUI restore needs Stage B. |
| Before/after performance comparison | **PARTIAL** | Before baseline captured; no after state because fixes not applied. |
| Two physical cold boots without login; no Dock/UTM/Terminal/Node/Exec window; background services active | **NOT TESTED** | Requires physical power cycle + Stage B install. |
| Real iPhone Wi-Fi OpenCode | **NOT TESTED** | Device/physical access unavailable. |
| Real iPhone Cellular OpenCode | **NOT TESTED** | Device/physical access unavailable. |
| Network disconnect/reconnect + tunnel/MCP recovery | **NOT TESTED** | Destructive/device test not run. |
| Stage B stopped-VM backup, keys/Keychain/authorized_keys, LaunchDaemon install, rollback/recovery/duplicate refusal | **BLOCKED** | Copy-level tests only; admin/maintenance window required. |
| Ubuntu administrator cleanup + logrotate | **BLOCKED** | `sudo -n` rc=1; legacy Otragh NRestarts 81; logrotate absent. |
| PR #52 docs/CI + governance preserved (8 dedicated runners offline, workflows disabled, PR #101/#71 unmerged) | **PASS (this change)** | Section 10/event log/register updated; exact-head hosted CI rerun; no GitHub/workflow/runner/merge changes. |

Mission status remains **PARTIAL**; no completion or physical acceptance is claimed. Owner/admin actions remain: (1) Ubuntu administrator stop/disable/mask legacy Otragh unit (registration deleted; verify no runner job first) and install/configure system logrotate via staged package; (2) Mac Stage B maintenance window per `STAGE-B-RUNBOOK.md`, clearing loginwindow immediately before the physical maintenance power cycle and testing two anonymous cold boots; (3) performance comparison after those fixes, including optional reversible VM CPU tuning to 4 logical cores after clone backup; (4) iPhone Wi-Fi/Cellular and network reconnect tests.

## 11. Mac performance recovery & headless cutover attempt — 2026-12-31 12:14–12:18 UTC

**Status: BLOCKED / PARTIAL; verification-only.** This attempt followed the next execution order but found no noninteractive Administrator authorization/session, maintenance window, or physical console/device access. **No production change was executed** (no service stop/disable/mask, no logrotate install, no VM stop/config/backup, no keys/Keychain/authorized_keys, no LaunchDaemon/LaunchAgent/loginwindow change, no cold boot, no network/iPhone test). Evidence: `/home/ciadmin/.local/state/telar-infra/2026-12-30/phase-attempt-20261231-report.md`; Ubuntu read-only checks and Mac staging addenda.

### 11.1 Phase 1 — Ubuntu CPU recovery

- **Recheck PASS:** `actions.runner.telar-lab-otragh.telar-private-ci-otragh.service` remains `enabled`, active/activating auto-restart, `Restart=always`/`RestartSec=10`; NRestarts **127→131** (12:14:48–12:15:55Z) and **134→135** (12:16:57–12:17:19Z), MainPID cycling. Sampled processes: `/opt/actions-runner/otragh/runsvc.sh`, `./externals/node24/bin/node ./bin/RunnerService.js`, `/opt/actions-runner/otragh/bin/Runner.Listener run --startuptype service` (user github-runner); `Runner.Listener` consumed ~101–104% CPU during each ~18 s run, then exited and systemd restarted after 10 s. Journal reports `The runner registration has been deleted from the server`.
- **Active job/runner verification PASS:** all eight dedicated repo-scoped runners offline/busy=false; no queued runs in any of the four repos; the one Otragh in-progress run `52962798918` / job `163979533070` ("Backend quality gates", 12:15:16Z) ran on hosted `ubuntu-24.04` runner `GitHub Actions 1000006333`, group `GitHub Actions`, labels `ubuntu-24.04` — not on the legacy or dedicated runners. No legacy job can target the deleted registration.
- **Stop/disable/mask BLOCKED:** Ubuntu `sudo -n true` and `sudo -n -l` return rc=1 (`sudo: interactive authentication is required`); no Administrator credential/session available. Unit state unchanged; restart loop not stopped (NRestarts 135 at 12:17:19Z). Hossein legacy unit remained `inactive (dead)`, MainPID 0, NRestarts 0 (not activated; `UnitFileState=enabled` pre-existing).
- **System logrotate BLOCKED:** `logrotate` absent, `/etc/logrotate.d/telar-infra` not installed; staged installer requires root. Staged cleanup/logrotate scripts pass `bash -n` only; not executed. Active user timer `telar-log-rotate.timer` remains active.
- **Health re-test PASS:** OpenCode API `127.0.0.1:49374/api/info` HTTP 401 (healthy auth-required); tunnel `127.0.0.1:18766/health` HTTP 200; MCP `initialize` over tunnel returned serverInfo OK; `opencode.service`, `telar-health.timer`, `telar-log-rotate.timer` active; health log 12:15:26Z `overall=UP` (supervisor=1/server=1, crash_loop UP, dedicated listeners=0, disk 47% used/18.4 GiB free).

### 11.2 Phase 2 — Mac Stage B headless cutover

- **BLOCKED:** Mac noninteractive administrator check `sudo -n -l` returned exit 1, stderr `sudo: a password is required`; no interactive Administrator session/maintenance window/physical console available. Stage B was not started: canonical VM still `started`; no stopped-VM clone/backup; keys directory absent; no Telar system LaunchDaemons; user LaunchAgents unchanged; `TALAppsToRelaunchAtLogin` still Firefox/Finder/UTM (UTM Hide=1); Data volume 64 GiB free; no backup/canonical VM modification.
- **Self-host constraint recorded:** the Ubuntu host `telar-private-ci` is a QEMU guest (`systemd-detect-virt=qemu`; Hardware Vendor QEMU, Standard PC Q35; 8 vCPU / 4096 MB matching canonical UTM QEMU args) running inside the canonical UTM VM on the Mac. Stopping the canonical VM terminates this OpenCode agent session, so Stage B must be driven from an interactive Mac/out-of-VM Administrator session, not from inside the guest agent.
- Mac read-only state at 12:16Z: UTM PID 890, QEMUHelper 891, QEMULauncher 894 (ps 284.9%; top 166–232% CPU; RSS ~5.07 GB), Node MCP PID 481 on 127.0.0.1:18765, tunnel PID 482; load 2.59–2.70; memory_pressure free 90%; swap 0; CPU limit 100/no thermal warning.
- Staging docs addendum only (no plist/script/installer behavior changed), backups in `/Users/quy/telar-mac-agent/backups/stage-a-20261231-pre/`: `README.txt` 16,977 bytes, `STAGE-B-RUNBOOK.md` 26,466 bytes.

### 11.3 Phase 3 & 4 — performance tuning and real acceptance

- **Phase 3 BLOCKED:** no after-restart-loop CPU/RAM measurement (loop still active); no stopping of canonical VM, no valid stopped-VM backup, no VM CPU 8→4 config change, no tuning experiment/rollback measurement. Recheck before values only: Ubuntu 8 vCPU/3392 MiB, swap 0, ~88–99% idle in 30 s samples, memory ~1397 MB used/~1995 MB available; Mac load ~2.6, memory_pressure 90% free, swap 0, 64 GiB free, QEMULauncher 166–232% in 15 s samples.
- **Phase 4 NOT TESTED / BLOCKED:** no physical cold boot without login, no Dock/UTM/Terminal/Node/Exec window check, no iPhone Wi-Fi/Cellular OpenCode test, no network disconnect/reconnect or tunnel/MCP recovery test. No claims of physical acceptance.

### 11.4 Acceptance snapshot after attempt

| Criterion | Status | Evidence/gap |
|---|---|---|
| Phase 1 recheck Otragh unit/jobs + health | **PASS** | Unit restarts NRestarts 135; all active jobs hosted; OpenCode/tunnel/MCP health UP. |
| Phase 1 stop/disable/mask Otragh + stop loop | **BLOCKED** | Ubuntu `sudo -n` rc=1 (interactive auth required); loop active. |
| Phase 1 keep Hossein inactive | **PASS (preserved)** | Hossein unit inactive/dead, MainPID 0, NRestarts 0. |
| Phase 1 system logrotate installed/validated | **BLOCKED** | logrotate absent; root installer not executed. |
| Phase 2 Stage B clone backup/keys/LaunchDaemons/loginwindow/cutover/rollback | **BLOCKED** | Mac `sudo -n -l` requires password; guest self-host; no maintenance window/console. |
| Phase 3 after-fix CPU/RAM comparison and reversible VM CPU 8→4 tuning | **BLOCKED** | Prerequisite fixes/backup not possible; no config change. |
| Phase 4 two physical no-login cold boots + GUI/window absence + background services | **NOT TESTED** | No physical/maintenance access. |
| Phase 4 iPhone Wi-Fi/Cellular + network reconnect/tunnel-MCP recovery | **NOT TESTED** | No device/network maintenance access. |
| PR #52 docs + exact-head hosted CI + governance preserved | **PASS (this change)** | Section 11/event log/register updated; hosted CI rerun; no merge/workflow/runner/secret/Production change. |

**Acceptance-based progress for this attempt:** verification items PASS (Phase 1 health/recheck/job attribution, Hossein not activated, docs/CI); all effective remediation and physical acceptance gates remain **BLOCKED/NOT TESTED**. Mission remains **PARTIAL**.

## 12. Comprehensive mission audit and recovery tests — 2026-12-31 12:41–12:46 UTC

**Status: PARTIAL / BLOCKED; verification and two user-level recovery tests executed, no privileged or production change.** Evidence: `/home/ciadmin/.local/state/telar-infra/2026-12-30/comprehensive-mission-20261231.md`; Mac staging backups `/Users/quy/telar-mac-agent/backups/stage-a-20261231-pre/`.

### 12.1 Live state and permissions

- Mac `qolzams-MacBook-Pro.local`: macOS 11.7.11 build 20G1443, Darwin 20.6.0 x86_64, Intel Core i7-4770HQ, 8 logical / 4 physical CPUs, 16 GiB RAM; command identity `uid=502(quy)` in `staff`/`admin`. `sudo -n -l` and `sudo -n /usr/bin/id` rc=1, `sudo: a password is required`. Admin group membership is not root; no passwordless admin path exists.
- Ubuntu `telar-private-ci` (QEMU guest): Ubuntu 26.04.1 LTS, kernel 7.0.0-48-generic, 8 vCPU, 3392 MiB RAM, `ciadmin` uid 1000; `sudo -n /usr/bin/id` and `sudo -n systemctl` rc=1, `sudo: interactive authentication is required`.
- Mac canonical VM `6C3BA266-006F-4B42-83DC-1971C73E2E60` (`Telar-Private_CI`) = bundle `telar-private-ci-backup-2026-12-20.utm`, disk `910302A1-5156-4009-8F3A-A4E8F5FE8038.qcow2`, MAC `FA:7E:15:72:45:93`; started via UTM PID 890 / QEMUHelper 891 / QEMULauncher 894, args `-smp cpus=8,sockets=1,cores=4,threads=2 -m 4096 -netdev vmnet-shared`. Stopped bundles: `217E95E3...` (`Telar-Private_CI.utm`), `CEF40C8D...` (TSC-Test), `1D196E81...` (backup 2026-12-17). Data free 64 GiB; memory_pressure free 89%; swap 0; CPU limit 100/no thermal warning; QEMULauncher sampled ~201.9% CPU / RSS ~2,026,412 KB.
- Ubuntu guest: load ~0.83, vmstat 87–93% idle, memory used ~1392 MB / available ~1999 MB, swap 0, root 47% used / 19 GiB free; `Linger=yes`; `opencode.service` active/enabled NRestarts 0; health/log-rotate timers active; health log `overall=UP legacy_runner=active`; Otragh legacy unit still active/restarting `NRestarts=213` (`Restart=always`); Hossein inactive/dead NRestarts 0; system `logrotate` absent.

### 12.2 SSH, tunnel and MCP health

- Current Mac key `/Users/quy/.ssh/telar_opencode.pub` fingerprint `SHA256:ZoNoixsBUdhbiwPbmRZcw4rp1BvrDdOp4OaU1JP+CZI` matches the single Ubuntu `authorized_keys` entry (`mac-to-telar-opencode`).
- Ubuntu host ED25519 fingerprint `SHA256:1+X3dDkP4pouJSp7vCGGAfkRKZGuf208c4gFIdGn9oE` matches both Mac `~/.ssh/known_hosts` and pinned `/Users/quy/telar-mac-agent/headless-known_hosts` (`[127.0.0.1]:2222`).
- Read-only Mac SSH batch test to `telar-private-ci` with `StrictHostKeyChecking=yes` and known_hosts succeeded (`SSH_OK host=telar-private-ci user=ciadmin`, rc=0).
- Production restricted key `keys/tunnel_ed25519`, System Keychain item, and restricted `authorized_keys` line remain absent. Current MCP/tunnel are user LaunchAgents (`RunAtLoad`, `KeepAlive=1`), not pre-login system LaunchDaemons.
- **Tunnel recovery test PASS (user level):** before 12:44:39Z tunnel SSH PID 482 and MCP Node PID 481; `kill -TERM 482` at 12:44:41Z -> LaunchAgent restarted script, new SSH PID 1976, exactly one reverse-tunnel process; Ubuntu `127.0.0.1:18766` listener, `/health` HTTP 200, MCP `initialize` returned `serverInfo` OK.
- **MCP recovery test PASS (user level):** `kill -TERM 481` at 12:45:05Z -> LaunchAgent restarted Node PID 2000, single server; Mac listener `127.0.0.1:18765`; MCP `initialize` through Ubuntu tunnel returned OK; launchd MCP log shows stop and restart. These tests do not prove pre-login/cold-boot behavior, OpenCode restart, or network outage recovery.

### 12.3 Network difference for future cutover

- Current UTM uses `vmnet-shared`: Mac `bridge100=192.168.64.1/24`, guest `enp0s1=192.168.64.2/24`, default `192.168.64.1`; Mac SSH config targets host `192.168.64.2` port 22 with `StrictHostKeyChecking ask`.
- Staged headless wrapper uses QEMU user networking `-netdev user,id=net0,hostfwd=tcp:127.0.0.1:2222-:22`; after cutover the guest interface address will change and tunnel/SSH must target `127.0.0.1:2222` with the already-pinned `[127.0.0.1]:2222` host key. Do not assume `192.168.64.2` after cutover.
- Staging wrapper/installer/runbook previously copy-tested; no Stage B execution. Installer requires root and existing encrypted key/System Keychain item.

### 12.4 GitHub / CI / PR audit

- All eight dedicated runners across engineering-system, otragh, hossein-mahdavi-services, sania-elevator-platform are `offline` / `busy=false`. No queued or in-progress runs in the four repos at audit time.
- Manually disabled workflows: engineering-system 1; otragh 4; sania-elevator-platform 1; hossein-mahdavi-services 0 (workflow state there remains owner/product decision).
- PR #52 engineering-system: OPEN, non-Draft, CLEAN, MERGEABLE, head `31df544b4ca38cfb22385f83c8127307392e8fbe`, docs/infra staging only, unmerged.
- PR #101 hossein-mahdavi-services: Draft OPEN, CLEAN, hosted `docs-quality.yml` only, unmerged pending owner/Vercel Production boundary.
- PR #71 hossein-mahdavi-services: Draft OPEN, `UNSTABLE` (Vercel Deployment rate limited), unmerged and untouched.
- No workflow, runner, PR merge, deployment, Production/Vercel, or billing change was made.

### 12.5 Acceptance snapshot after comprehensive audit

| Criterion | Status | Evidence/gap |
|---|---|---|
| Read-only state audit, health and SSH identity verification | **PASS** | Mac/Ubuntu state, fingerprints, health UP, runners offline, PR state re-verified. |
| User-level tunnel and MCP auto-restart recovery | **PASS (user session)** | Live TERM tests; single processes restored; MCP initialize through tunnel OK. |
| No-login system LaunchDaemons / pre-login MCP/tunnel/VM | **BLOCKED / NOT TESTED** | No admin session; staging only; physical cold boot untested. |
| Ubuntu stop/disable/mask legacy Otragh + system logrotate | **BLOCKED** | `sudo -n` rc=1 interactive auth required; NRestarts 213; logrotate absent. |
| Mac Stage B stopped-VM backup, keys/Keychain/authorized_keys, LaunchDaemons, loginwindow cutover/rollback | **BLOCKED** | `sudo -n` password required; canonical VM hosts current agent session; no maintenance window/out-of-VM console. |
| CPU/RAM tuning with measured before/after | **BLOCKED** | No valid stopped-VM backup/tuning; Otragh loop remains; no config change. |
| Two physical no-login cold boots + no GUI/Dock/UTM/Terminal/Node windows | **NOT TESTED / BLOCKED** | No physical console/maintenance access; loginwindow pref not durable proof. |
| Real iPhone Wi-Fi/Cellular OpenCode + network reconnect recovery | **NOT TESTED / BLOCKED** | No physical iPhone/network access; HTTP/tunnel health is not device proof. |
| MSI/WSL2 live verification and Notion update | **BLOCKED** | No MSI host access / Notion connector. |
| Docs/CI preserved, PR #52 unmerged, no unrelated changes | **PASS (this change)** | Section 12/event log/register updated; hosted CI rerun; PR unmerged. |

**Remaining human/admin actions:** (1) Ubuntu interactive administrator: stop/disable/mask legacy Otragh unit and install/configure system logrotate; (2) Mac interactive Administrator + maintenance window from Mac/out-of-VM console: create restricted encrypted tunnel key + System Keychain item + Ubuntu restricted `authorized_keys`, cleanly stop canonical VM, verify stopped-VM clone backup, install four system LaunchDaemons, remove/disable conflicting user LaunchAgents, clear loginwindow persistence immediately before physical power-off, validate rollback and duplicate refusal, then two physical no-login cold boots; (3) benchmark/tune vCPU 8→4 on a validated clone and record before/after; (4) physical iPhone Wi-Fi/Cellular and network reconnect tests; (5) MSI/WSL2 live verification and Notion update. Mission remains **PARTIAL**.

## 13. Administrator handoff package and staging script fixes — 2026-12-31 13:30–13:42 UTC

**Status: package ready and validated read-only; privileged execution remains BLOCKED/NOT TESTED. No production, service, VM, key, LaunchDaemon, workflow, runner, or merge change.**

### 13.1 Package contents and delivery

- Package directory: `ops/admin-handoff-20261231/` in this repository; delivered copies on Mac `/Users/quy/telar-mac-agent/admin-handoff-20261231/` and Ubuntu `/home/ciadmin/admin-handoff-20261231/`.
- `README.fa.md` (Persian runbook), `RISKS.fa.md` (risks/limitations/unproven items), `MANIFEST.sha256` (33 entries; current manifest SHA-256 `f5b40ed0e3511d6744054bb81544bf5f4e4775f2e00113257909b7e24c1b4c63`).
- Mac modular steps: `00-preflight.sh`, `10-create-tunnel-key.sh`, `20-stop-canonical-vm.sh`, `30-backup-vm.sh`, `40-verify-backup.sh`, `50-restore-test.sh`, `60-clear-loginwindow.sh`, `70-install-launchdaemons.sh`, `80-postinstall-verify.sh`, `90-rollback-launchdaemons.sh`, `91-restore-canonical-vm.sh`, plus `common.sh` and `assets/` (updated `run-headless-vm.py`, tunnel/askpass/log scripts, four plists, manifest helper).
- Ubuntu scripts: `00-preflight.sh`, `10-stop-disable-mask-legacy-runners.sh`, `11-archive-legacy-runner-state.sh`, `20-install-logrotate.sh`, `30-install-restricted-tunnel-key.sh`, `80-rollback-legacy-runners.sh`, `81-rollback-logrotate.sh`, `90-postcheck.sh`, standalone `run-all-ubuntu.sh`, `telar-infra.logrotate`.

### 13.2 Defects fixed in staging/package scripts

- **`run-headless-vm.py`**: added validated `--cpus` (2/4/6/8) and `--memory-mb` (2048..8192 in 512 MiB steps) options for later tuning, umask/state permission tightening, realpath canonical-disk detection, duplicate-disk lock refusal, QMP graceful stop retained. Updated Mac staging copy at `/Users/quy/telar-mac-agent/run-headless-vm.py` (backup `/Users/quy/telar-mac-agent/backups/staging-fix-20261231/`).
- **Backup layout bug fixed before release**: backup bundle now resides at `<backup-dir>/bundle` while `meta/` markers/manifests live outside the bundle so manifest verification compares stable file sets; `30/40/50/91` updated consistently.
- **`70-install-launchdaemons.sh`**: now requires latest canonical backup with `BACKUP_VERIFIED` + `VERIFY_PASSED` + `RESTORE_TEST_PASSED`, re-hashes the stopped canonical disk against the backup hash, backs up existing config/agent/plists, has an automatic `90-rollback-launchdaemons.sh` trap on post-backup failure, and installs 4 system LaunchDaemons dropping to `quy`.
- **Tunnel key/Keychain**: `10-create-tunnel-key.sh` creates a passphrase-protected ed25519 key as `quy`, rejects empty passphrase, temporarily sets root default keychain to System and uses prompt-only `security add-generic-password -w` (no passphrase in argv/env/file/log), restores previous default keychain, verifies item metadata.
- **Mac staging delegation**: `/Users/quy/telar-mac-agent/headless-launchdaemons/install-headless-launchdaemons.sh` now delegates to package `70-install-launchdaemons.sh`; staging scripts/plists copied from package assets; README and STAGE-B-RUNBOOK addenda added. Original files backed up under `/Users/quy/telar-mac-agent/backups/staging-fix-20261231/`.
- **Ubuntu stop/disable/mask**: `10-stop-disable-mask-legacy-runners.sh` added fail-closed GitHub preflight before any unit stop (`gh` auth, runner registration, non-completed run/job labels/runner names; refuses on API/auth failure or any legacy-dependent job), retains unit/drop-in backup in `/var/backups/telar/legacy-units-<UTC>`, masks units, verifies no legacy process.
- **Ubuntu logrotate**: `20-install-logrotate.sh` now checks apt candidate and installs `logrotate` noninteractively if missing (refuses if no candidate), backs up prior config, installs `root:root 0644`, validates with `logrotate -d`, enables/verifies `logrotate.timer` or cron fallback; `81-rollback-logrotate.sh` restores prior config.
- **Ubuntu archive/rollback/postcheck**: root-only archive script, unit rollback without starting legacy runners, and `90-postcheck.sh` added; standalone interactive root `run-all-ubuntu.sh` runs preflight → 10 → 11 → 20 → optional 30 → 90 and stops on first error.
- Ubuntu staging copies updated in `/home/ciadmin/runner-standard/ubuntu-legacy-runner-cleanup/` and `/home/ciadmin/runner-standard/ubuntu-logrotate/`; originals backed up in `/home/ciadmin/runner-standard/backups-20261231-pre-fix/`.

### 13.3 Read-only validation and live checks

- Mac preflight `00-preflight.sh` as `quy` (13:37:39Z): **PASS**. Confirmed UTM/utmctl/QEMU framework/launcher/codesign/Node/server.js, canonical bundle+disk, pinned host key fingerprint `SHA256:1+X3dDkP4pouJSp7vCGGAfkRKZGuf208c4gFIdGn9oE`, all script/plist/Python syntax, free space 67,073,192 KiB vs need 36,267,696 KiB. Expected warnings: tunnel key and System Keychain item not yet created; `utmctl status` started; UTM running; method drill not yet completed. Package manifest verify on Mac: all 33 files OK.
- Ubuntu preflight `00-preflight.sh` as `ciadmin` (13:38Z): **PASS** after correcting `sshd -t` to warn when root-only config is unreadable by ciadmin (root scripts still enforce `sshd -t`). Confirmed Ubuntu 26.04, `gh` authenticated `telar-lab` (token expires ~19:36Z), root disk 47% used/18.4 GiB free, log paths present, logrotate absent with apt candidate `3.22.0-1build1`, no active runs in Hossein, one Otragh non-completed run `52973604035` (`Local Admin SPA Browser E2E`, push/develop) whose job runs on hosted `ubuntu-24.04` (not legacy), restricted tunnel key not installed, health `overall=UP`.
- Ubuntu staging scripts syntax-checked (`bash -n`); package copies on Mac/Ubuntu verified against `MANIFEST.sha256`; Mac Python `ast.parse` and `plutil -lint` passed; earlier Mac bash syntax checks passed for all package scripts.
- Live limit observation: Otragh legacy unit remains active/restarting (`NRestarts` 389→393 during 13:38–13:40Z). All eight dedicated runners remained `offline`/`busy=false`. No active jobs depend on legacy runners or `linux-ci`/`telar-private-ci` labels.

### 13.4 Acceptance snapshot after package handoff

| Criterion | Status | Evidence/gap |
|---|---|---|
| Administrator package with Persian README, scripts, preflight, backup/verify/restore-test, rollback, checks, manifest, risks | **PASS (delivered)** | `ops/admin-handoff-20261231/` + Mac/Ubuntu copies; manifest SHA-256 `f5b40ed0...`; all syntax/manifest/preflight checks PASS. |
| Staging script review/fixes (Mac + Ubuntu) | **PASS (staging only)** | Updated assets/staging files and backups; no system/service mutation. |
| Ubuntu stop/disable/mask + logrotate execution | **BLOCKED** | `sudo -n` interactive auth required; Otragh NRestarts 393; logrotate still absent. Scripts ready and gated. |
| Mac key/System Keychain/authorized_keys, stopped-VM backup/restore-test, LaunchDaemon cutover/rollback | **BLOCKED** | `sudo -n` password required / no TTY admin session; canonical VM still started; drill marker not yet created. Scripts ready. |
| CPU/RAM tuning with measured before/after; two physical no-login cold boots; iPhone Wi-Fi/Cellular + reconnect | **BLOCKED / NOT TESTED** | Requires maintenance window, validated backup/restore, physical console/device; no claim made. |
| MSI/WSL2 live verification and Notion update | **BLOCKED** | No MSI host access / Notion connector. |
| PR #52 docs/CI, PR #101/#71 unmerged, no unrelated workflow/runner/Production change | **PASS** | Package commit `8599edad39a94e49365cf61a5f2b04a6dc5eacd1` pushed to PR #52 branch; exact-head hosted Documentation Quality run `52974997720` (job `164015788038`-class hosted `ubuntu-latest`, 13:41:28–13:41:32Z) `success`; PR #52 OPEN/non-Draft/CLEAN/MERGEABLE/unmerged; PR #101 Draft OPEN CLEAN head `ecd043e...`, PR #71 Draft OPEN UNSTABLE head `dcdc077...`; all 8 dedicated runners offline/busy=false, no active runs at 13:43Z, workflow disabled states unchanged; no merge. |

**Next required action:** Administrator runs Ubuntu package via `sudo ./run-all-ubuntu.sh --pubkey <tunnel_ed25519.pub>` from a real Ubuntu Terminal, and runs Mac package `00` → drill (`30`+`40`+`50` on a stopped bundle) → `10` → Ubuntu `30` → `20-stop-canonical-vm.sh` → `30` canonical backup → `40` → `50` canonical restore test → `70-install-launchdaemons.sh` → `80-postinstall-verify.sh` → `60` → two physical no-login cold boots from a local Mac console/Terminal. Status remains **PARTIAL/BLOCKED**; no physical acceptance is claimed.


### 13.5 Post-handoff review fixes — 2026-12-31 13:46–14:10 UTC

A read-only review of the package found and fixed the following defects; no privileged step was executed and status remains **BLOCKED/NOT TESTED** for execution and physical acceptance.

- **`mac/30-backup-vm.sh`:** fixed wrong case `Config.plist` → actual bundle file `config.plist` (and added `plutil -lint` validation), preventing drill/canonical backup from aborting before copy. Canonical-vs-drill detection now compares physical paths (`pwd -P`) and records canonical path consistently. Backup destination suffix now uses detected `MODE` (`vm-independent-<UTC>-canonical|drill`) while retaining `LABEL` in `meta/backup.env`, so `latest_proven_canonical_backup` cannot miss a canonical backup due to custom label.
- **`mac/40-verify-backup.sh`:** now removes any stale `VERIFY_PASSED` before verification and aborts fail-closed if current manifest computation fails; only re-creates `VERIFY_PASSED` after backup manifest, source manifest, and recorded disk SHA-256 all match.
- **`mac/50-restore-test.sh`:** fixed readiness bug: QEMU user-net opens the hostfwd TCP port before guest `sshd` is ready, so waiting on `nc` alone then scanning immediately could fail on normal boot. Now polls `ssh-keyscan` until an actual `ssh-ed25519` host key is returned (420 s deadline), then validates fingerprint for canonical mode. Stop path now reads the real wrapper Python PID from `<state>/headless-vm.pid` and sends TERM there (and waits for the `sudo` parent), instead of assuming a signal to the `sudo` parent reaches the wrapper; confirms test disk is closed before writing `DRILL_PASSED`/`RESTORE_TEST_PASSED`.
- **`mac/80-postinstall-verify.sh`:** now waits (300 s deadline) for actual guest SSH host key plus MCP listener before process assertions, so headless boot time cannot cause false failures; retains host-key fingerprint comparison against pinned known_hosts.
- **`ubuntu/10-stop-disable-mask-legacy-runners.sh`:** fail-closed GitHub preflight now also blocks on any active/queued job with `self-hosted` label (could route to legacy runner) in addition to legacy runner names and `linux-ci`/`telar-private-ci` labels; job TSV parsing uses non-whitespace separator `|` so empty `runner_name` values for queued jobs cannot shift columns and hide labels.
- **`ubuntu/20-install-logrotate.sh`:** validates a root-owned candidate config with `logrotate -d` in `/etc/logrotate.d/.telar-infra.candidate.<pid>` before atomically moving it over `/etc/logrotate.d/telar-infra`; validation failure leaves prior config untouched.
- **Persian docs:** `RISKS.fa.md` updated with restore-test readiness/PID handling, fail-closed verify marker behavior, queued-job parsing/self-hosted guard, pre-replace logrotate validation, and the explicit network-mode caveat: wrapper uses QEMU user networking + hostfwd `127.0.0.1:2222`, whereas current UTM uses `vmnet-shared` (`192.168.64.2`); cutover changes guest address and any `192.168.64.2`/iPhone/LAN path requires migration/retest, and final vmnet-shared vs user-net decision remains NOT TESTED.

Validation after fixes: all 23 shell scripts pass `bash -n`; `run-headless-vm.py` and `manifest.py` pass Python `ast.parse`; all four plists pass Python `plistlib` parse (on Mac `plutil -lint` also OK); `manifest.py` smoke-tested on a synthetic bundle; `MANIFEST.sha256` has 33 entries and SHA-256 `f5b40ed0e3511d6744054bb81544bf5f4e4775f2e00113257909b7e24c1b4c63`; updated package synced to Mac and Ubuntu copies (both manifest-verified) and staging scripts refreshed. Mac preflight PASS at 14:13:48Z (free 67,067,644 KiB vs need 36,273,456 KiB; expected key/Keychain/drill warnings; canonical still started); Ubuntu preflight PASS at 14:10Z (gh auth OK, logrotate absent/candidate 3.22.0-1build1, health `overall=UP`, one active Otragh run then hosted-only jobs). Package commit `cfdc2007d003c80020e6379b168a747c6a924e0b` passed exact-head hosted Documentation Quality run `52979696636` (`success`, 14:14:24–14:14:30Z). No production/service/VM/key/runner/workflow/merge change.

### 13.6 Network architecture decision and second package review — 2026-12-31 16:35–16:50 UTC

**Status: package updated and synced; privileged execution and physical acceptance remain BLOCKED/NOT TESTED.**

**Network decision (documented, implementation unchanged):** For the headless architecture the package keeps **QEMU user networking** (`-netdev user,id=net0,hostfwd=tcp:127.0.0.1:2222-:22`) and explicitly rejects switching the headless wrapper to `vmnet-shared` for this cutover. Evidence: the custom `/Users/quy/telar-mac-agent/tools/qemu-headless-launcher` is signed with only `com.apple.security.hypervisor` and `com.apple.security.cs.allow-jit`, while UTM's own `QEMULauncher` carries `com.apple.vm.networking`; `vmnet-shared` therefore depends on UTM's entitled/privileged helper path, whereas user networking is self-contained, needs no root daemon/helper, exposes only guest SSH on `127.0.0.1:2222`, and matches the pinned `[127.0.0.1]:2222` host key and tunnel configuration. iPhone/LAN access does not depend on the guest IP: the Ubuntu OpenCode server runs remote/OpenTunnel (`/home/ciadmin/.config/opencode/service.json` has `remoteAccepted=true` and `remote.route=1f29d643bc82a668`; the OpenCode PID holds outbound HTTPS connections to Cloudflare endpoints; earlier `opencode pair --remote` was logged at 11:35:42Z), which user-net NAT preserves. The previous `vmnet-shared` mode also only exposed the guest on the Mac-internal bridge `192.168.64.0/24`, not the `10.193.20.0/24` LAN, so other LAN devices are unaffected; only Mac-to-guest SSH moves from `192.168.64.2` to `127.0.0.1:2222` with the same pinned host key. Known limitation: user networking has no direct LAN-to-guest port access; real iPhone Wi-Fi/Cellular acceptance after cold boot remains **NOT TESTED**. Updated `README.fa.md` (network decision + minimal-interaction ordered runbook + explicit answer that one short Mac admin session and one Ubuntu root session suffice) and `RISKS.fa.md`.

**Second review hardening (staging only, no execution):**
- **`mac/70-install-launchdaemons.sh`:** now validates the pinned `known_hosts` fingerprint equals `SHA256:1+X3dDkP4pouJSp7vCGGAfkRKZGuf208c4gFIdGn9oE` before any mutation, and runs `80-postinstall-verify.sh` itself before setting `INSTALL_COMPLETE=1`; any post-install verification failure triggers the existing automatic `90` rollback (invalid Ubuntu restricted key or failed tunnel means no false "installed" state).
- **`mac/90-rollback-launchdaemons.sh`:** now first boots out all new system/user jobs, waits up to 30 s for the headless wrapper to exit (warning if still present), restores backed-up agent files, and only then restores/bootstraps previous system/user plists, so restored agents cannot start with newly installed files and the old tunnel cannot overlap the stopping headless VM.
- **`mac/50-restore-test.sh`:** early-failure cleanup fallback now finds only processes whose command line contains this run's unique `--state-dir` (in addition to the real PID file), stopping both `sudo` parent and wrapper python so a restore-test VM cannot be left orphaned before the PID file is written.
- **`mac/80-postinstall-verify.sh`:** waits up to 90 s after guest SSH readiness for the restricted tunnel SSH process to appear (avoids a timing race where verify fails right as the VM comes up and triggers an unnecessary rollback); still fails if tunnel absent after wait.
- **`mac/assets/run-headless-vm.py`:** default vCPU lowered from 8 to 4 to match the Mac's 4 physical cores/8 threads (plist passes no `--cpus`, so default applies; still overridable via plist `--cpus`/`--memory-mb`, validated 2/4/6/8 and 2048..8192 in 512 MiB steps); actual performance/tuning benchmark remains for the maintenance window.
- **`ubuntu/30-install-restricted-tunnel-key.sh`:** on `sshd -t` failure, `AllowTcpForwarding=no`, or added-line verification failure, restores the previous `authorized_keys` from the root-only backup and reports the restore; no partial key change remains.
- **Validation:** all 23 package shell scripts `bash -n`; `run-headless-vm.py`/`manifest.py` Python `ast.parse`; four plists Python `plistlib` + Mac `plutil -lint`; `MANIFEST.sha256` 33 entries, SHA-256 `b76a52ea96633146e9ce583e7b55bd925358b97b30d4a90154e433f0a16556f3`; repo, Mac `/Users/quy/telar-mac-agent/admin-handoff-20261231/`, and Ubuntu `/home/ciadmin/admin-handoff-20261231/` copies all verify OK. Fix commit `8b3408d35e51c4c88f3baab4a4e34c8bca7c0b9f` passed exact-head hosted Documentation Quality run `53002599963` (job `164112270955`, `success`, 16:48:15–16:48:20Z). No privileged execution, key/Keychain/authorized_keys/cutover change, service/VM state change, merge, deployment, or secret output.
