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
