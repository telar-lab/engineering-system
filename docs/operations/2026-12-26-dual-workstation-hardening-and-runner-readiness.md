# Dual-Workstation Hardening and Disabled Runner Readiness — 2026-12-26

**Status:** Partially complete; live MSI verification blocked, privileged Mac/Ubuntu changes pending owner approval, project workflows remain on GitHub-hosted Actions.
**Prepared:** 2026-12-26 (UTC evidence window 13:20–13:50 UTC, plus Mac local time UTC+03:30).
**Policy baseline:** [GitHub Usage and CI Budget Control Standard v1.1.0](../30-github-usage-and-ci-cost-control.md) (GHU-11, effective 2026-12-25): all company project CI runs on GitHub-hosted standard runners. Dedicated Mac/MSI runners are prepared and kept disabled; no project workflow is routed to them in this mission.
**Bootstrap standard:** [New Repository Bootstrap Standard](../40-new-repository-bootstrap-standard.md).

## 1. Executive summary

- Mac live state was audited read-only, then user-level remediation was applied safely: `start-main-vm.py` now catches UTM already running, avoids repeated `open` activation, backs up UTM saved application state before launching, ignores restored state, and hides the UTM window through a compiled helper. Backups are under `/Users/quy/opencode-backups/mac-2026-12-26/`.
- UTM/VM status: canonical VM `6C3BA266-006F-4B42-83DC-1971C73E2E60` is running (`UTM` PID 569, `QEMUHelper` PID 663, `QEMULauncher`/QEMU PID 665). UTM is hidden after remediation. No experimental VM was started. Canonical VM bundles/disks were not modified.
- No-login launchd capability was prepared but not installed: `~/telar-mac-agent/launchdaemons/` contains validated system LaunchDaemon plists and `install-launchdaemons.sh`. Installation needs administrator authorization; dedicated headless SSH key or unlocked keychain is also required for pre-login tunnel readiness. macOS auto-login was not enabled and FileVault remains Off.
- Ubuntu VM health is up: Supervisor PID 1624 is executing the corrected disk script (`fd/255` same inode 572039; SHA-256 `fc54f285...`), one managed OpenCode server PID 2275 on `127.0.0.1:49374` (`/api/info` -> HTTP 401 unauthorized, expected), tunnel listener `127.0.0.1:18766` (Mac-side reverse SSH PID 465), health timer active. Recovery was observed at boot: failed health checks at 13:05:47 UTC, server launched 13:06:09, healthy 13:06:34, recovered 13:07:06.
- Four Mac-role repository-scoped Linux x64 runners were registered on the Ubuntu VM hosted on the Mac: `telar-mac-engineering-system` (ID 22), `telar-mac-otragh` (ID 23), `telar-mac-hossein-mahdavi-services` (ID 23), `telar-mac-sania-elevator-platform` (ID 22). All are offline; user systemd units are `disabled`/`inactive`; credential files are mode 600 inside mode 700 directories.
- Four MSI-role registrations exist on GitHub but are offline; `telar-msi` label was added to each registration via API on 2026-12-26. Live MSI host access was unavailable: Windows Task Scheduler/WSL2/systemd/Docker checks are **BLOCKED / NOT VERIFIED** and unapplied templates are stored on Ubuntu under `/home/ciadmin/runner-standard/msi-wsl/`.
- Workflow audit across all four repositories shows default branches hosted-only except `hossein-mahdavi-services` `main` `docs-quality.yml`, which still targets `self-hosted,linux-ci,hossein-mahdavi-services`. Its hosted-only fix is open Draft PR #71 and not merged. The legacy online runner `telar-private-ci-dama` (ID 22) matches those labels, so the violation is live until remediation/merge. No merge, deployment or release was performed.
- Cross-repository documentation addenda are recorded under [2026-12-26 addenda](2026-12-26-addenda/README.md). Notion was not written because no Notion integration is available; ready content is in [Notion-ready update](2026-12-26-notion-ready-update.md).

## 2. Mac startup, login-window and no-login analysis

Live evidence (2026-12-26):

- OS: macOS 11.7.11 (20G1443), Darwin 20.6.0 x86_64, `MacBookPro11,2`, 8 cores, 16 GiB. Boot around 12:46 UTC (16:16 local). Console user `quy` logged in at 16:32 local (13:02 UTC), so user LaunchAgents started ~16 minutes after boot.
- FileVault: `FileVault is Off`; no `autoLoginUser`; no `/etc/kcpassword`; `GuestEnabled=0`. Auto-login was not enabled and FileVault was not disabled.
- Existing user LaunchAgents: `com.telar.mac-agent-mcp`, `com.telar.mac-agent-tunnel`, `com.telar.utm-autostart`, `com.telar.log-maintenance`. User LaunchAgents cannot run before a GUI login session; current architecture therefore cannot satisfy true no-login background startup.
- Prepared system LaunchDaemons (`root:wheel`, `UserName=quy`) for MCP, tunnel and log maintenance are staged in `/Users/quy/telar-mac-agent/launchdaemons/` and pass `plutil -lint`. `install-launchdaemons.sh` backs up existing files, loads system daemons, verifies `launchctl print system/<label>`, and moves duplicate user LaunchAgents to `~/Library/LaunchAgents-disabled/`.
- Privilege boundary: account `quy` is not in a usable non-interactive sudo path (`/etc/sudoers.d` empty; `sudo -n true` requires administrator authorization). Installer must be run interactively by an administrator.
- SSH key `/Users/quy/.ssh/telar_opencode` is passphrase-protected and normally unlocked through the login keychain; even with a system LaunchDaemon, reverse tunnel startup before console login needs an approved restricted headless key or equivalent keychain-unlock design. MCP server has no environment-secret references in `server.js`, so staged system daemon environment is sufficient for MCP.
- Direct UTM/QEMU headless alternative: UTM's QEMU binary is a Mach-O framework dylib (`MH_DYLIB`) and cannot be executed standalone (`OSError(8, 'Exec format error')`); `QEMULauncher` runs inside UTM's sandbox/XPC helper with hypervisor/vm.networking entitlements and rejected direct probing. No standalone QEMU binary was found. True no-login VM startup is therefore not proven/feasible with current UTM packaging; it requires an approved compatibility design or a supported UTM/Apple Virtualization headless path.

## 3. UTM, Reopen and window remediation

Findings:

- UTM 4.7.5 build 118; canonical bundle `~/Library/Containers/com.utmapp.UTM/Data/Documents/telar-private-ci-backup-2026-12-20.utm`, UUID `6C3BA266-006F-4B42-83DC-1971C73E2E60`; qcow2 disk and `efi_vars.fd` were not modified.
- Saved application state existed under `.../Saved Application State/com.utmapp.UTM.savedState/` (windows.plist, data, window_1, window_2). It was backed up to `/Users/quy/opencode-backups/mac-2026-12-26/utm-savedState.bak/` (not deleted).
- Old `start-main-vm.py` logs showed repeated `open -j -a /Applications/UTM.app` calls every 180 seconds even while UTM was running, producing repeated activation generations. The new script checks `pgrep -x UTM` first; logs after 13:32 UTC show only `Canonical VM already running; no start or restart requested` with no repeated `open`.
- UTM crashed at 16:32:39 local with uncaught `NSInternalInconsistencyException: Invalid parameter not satisfying: [self canBecomeMainWindow]` immediately before the current UTM PID 569 started at 16:32:40. This is a residual first-launch/restore stability limitation of UTM 4.7.5 under macOS 11; it did not prevent VM recovery here but was not cold-boot retested.
- `open -j -g -a UTM` + hide helper (`~/telar-mac-agent/tools/hide_app`, compiled from `hide_app.m`) produced `Hidden=true` and removed UTM windows from screen. `start-main-vm.py` calls the helper after every status check.
- Direct probing of `QEMULauncher` for `-version`/`-netdev help` generated six `QEMULauncher` crash reports (`Process is not in an inherited sandbox`, SIGILL) at 16:59–17:01 local; these were side effects of the diagnostic probe, not production crashes. No new QEMU process remains from those probes.
- Terminal windows observed earlier (`quy — utmctl — 80×24`) came from manual `utmctl ; exit` in Terminal. The stale Terminal process 623 was closed when it had no children. Later at 17:07 local a new Terminal PID 1510 was launched from Dock with two utmctl windows (owner/manual session); it was left untouched to avoid disrupting user work. Launchd automation runs `utmctl` through subprocess without opening Terminal.
- UTM preference `NSQuitAlwaysKeepsWindows` and `com.apple.loginwindow` saved-state writes were not applied through `defaults write` because that command is classified sensitive and requires explicit approval. The script handles state backup and hidden launch without that preference change.
- Experimental VM `Telar-Private-CI-TSC-Test.utm` was never started. Other bundles `backup-2026-12-17` and `Telar-Private_CI.utm` were not started or changed.

## 4. Mac processes and Node/Exec surface

Final Mac process snapshot (2026-12-26 13:44 UTC):

| Process | PID | PPID | Start (local) | Notes |
|---|---|---|---|---|
| `/usr/local/bin/node server.js` | 464 | 1 | 16:32:09 | MCP server, LaunchAgent `com.telar.mac-agent-mcp` (entry 464, status 0) |
| `start-reverse-tunnel.sh` job / `ssh -N -T ... -R 18766:18765 telar-private-ci` | 465 | 1 | ~16:32 | LaunchAgent `com.telar.mac-agent-tunnel`; one SSH process only |
| `/Applications/UTM.app/Contents/MacOS/UTM` | 569 | 1 | 16:32:40 | Hidden after remediation; canonical VM host UI |
| `QEMUHelper` | 663 | 1 | 16:33:47 | UTM XPC helper |
| `QEMULauncher` / QEMU | 665 | 663 | 16:33:48 | Canonical VM `TelarPrivateCI`, QEMU process |
| `Terminal` (user-initiated) | 1510 | 1 (Dock) | 17:07:02 | Two utmctl terminal windows; parentASN Dock; left untouched |

No duplicate Node/MCP/OpenCode processes, no crash loop, no overlapping supervisor was found on the Mac. Mac has no actions-runner directories and no standalone OpenCode processes. Stage changes preserve one owner/startup path per service: until admin install, user LaunchAgents own MCP/tunnel/log maintenance; after installer, system LaunchDaemons own them and user LaunchAgents are moved aside.

## 5. Ubuntu services, Supervisor, Tunnel/MCP and iPhone connectivity

Live Ubuntu snapshot (2026-12-26 13:40–13:44 UTC; host `telar-private-ci`, Ubuntu 26.04.1 LTS, up since ~13:05 UTC):

- `opencode.service` active since 13:05:46 UTC; main PID 1624 (`bash /home/ciadmin/.local/bin/opencode-supervisor.sh`); script path `fd/255` points to same inode 572039; SHA-256 `fc54f285887a37500a4a6778ca3e6d2c86c65d8644e01c8f35da607820ed1dc6`, matching corrected disk version.
- One managed OpenCode process PID 2275 (`/home/ciadmin/.opencode/bin/opencode serve --service`) listening on `127.0.0.1:49374`; `/api/info` returns HTTP 401 `UnauthorizedError` (expected without auth token; no secret printed). One supervisor, one server, correct port.
- Tunnel on Ubuntu side: TCP listener `127.0.0.1:18766`; Mac-side single `ssh -N -T ... -R 127.0.0.1:18766:127.0.0.1:18765 telar-private-ci`. Health monitor reports `tunnel_mcp=UP(http=200)` every ~2 minutes (e.g. 13:36:37, 13:38:48, 13:39:57 UTC). A plain `GET /` from this audit returned 405, consistent with MCP streamable HTTP requiring POST; this is connectivity evidence, not an MCP protocol test.
- Startup/recovery evidence in `/home/ciadmin/.local/state/opencode/supervisor.log`: 13:05:47 health failed -> 13:06:09 launch -> 13:06:34 healthy -> 13:06:55 failed -> 13:07:04 recovered -> 13:07:06 healthy. No crash loop observed.
- `telar-health.timer` active; last runs 13:30:08 through 13:39:57 show `overall=UP opencode=UP(401) tunnel_mcp=UP(200) opencode_supervisor=UP runner=UP(active,listener=1)` (note: health monitor's runner check still reports the legacy system runner, not the disabled Mac-role runners).
- Duplicate prevention/backoff verified by config and live state: single supervisor process, single `opencode` listener, LaunchAgent KeepAlive + Throttle 30, tunnel script waits for SSH and uses `ExitOnForwardFailure=yes` + single connection attempt. Live destructive tunnel kill/restart failover was **NOT TESTED** (requires approval/safe window).
- iPhone OpenCode Mobile over Wi-Fi/Cellular: **NOT TESTED** — no physical iPhone connectivity was available to the agent. Current tunnel/MCP/OAuth origin configuration was not changed, so no claim of end-to-end mobile acceptance is made.

## 6. Mac-role disabled runners (four repositories)

Registered from the Ubuntu VM (actual Linux x64) with ephemeral registration tokens written only to mode-600 temporary files and deleted immediately; no tokens were logged or committed.

| Repository | Runner name | GitHub ID | Labels (API) | State |
|---|---|---|---|---|
| engineering-system | `telar-mac-engineering-system` | 22 | `self-hosted,Linux,X64,engineering-system,telar-mac` | offline; disabled/inactive |
| otragh | `telar-mac-otragh` | 23 | `self-hosted,Linux,X64,otragh,telar-mac` | offline; disabled/inactive |
| hossein-mahdavi-services | `telar-mac-hossein-mahdavi-services` | 23 | `self-hosted,Linux,X64,hossein-mahdavi-services,telar-mac` | offline; disabled/inactive |
| sania-elevator-platform | `telar-mac-sania-elevator-platform` | 22 | `self-hosted,Linux,X64,sania-elevator-platform,telar-mac` | offline; disabled/inactive |

- Install paths: `/home/ciadmin/actions-runners/telar-mac-<repo>` (runner v2.339.1, Node 24 runtime). Directories mode 700; `.runner`, `.credentials`, `.credentials_rsaparams` mode 600.
- User units: `~/.config/systemd/user/actions.runner.telar-lab-<repo>.telar-mac-<repo>.service`, `Restart=always`, `RestartSec=10`, `KillMode=process`, `Restart` recovery; user linger is enabled (`Linger=yes`).
- Health script `/home/ciadmin/runner-standard/check-runner.sh` reports for all four: `state=inactive enabled=disabled listeners=0 credentials_mode=600 dir_mode=700` and `HEALTH=EXPECTED_DISABLED_OR_DOWN`.
- Activation/deactivation scripts and runbook: `/home/ciadmin/runner-standard/README.md`, `activate-runner.sh`, `deactivate-runner.sh`, `templates/provision-runner.sh.example`. Activation is deliberately gated on a future versioned owner-approved policy change.
- Real GitHub Actions job execution on these runners was **NOT TESTED** and must not be tested under current GHU-11 hosted-only policy.

## 7. MSI/WSL2 status and four MSI-role registrations

- Live MSI access is **BLOCKED**: no MSI host MCP/SSH/session is available from this environment. Nothing was modified on Windows Task Scheduler, WSL2, systemd, Docker or runner services on the MSI.
- Existing GitHub registrations for the four repositories were confirmed offline; `telar-msi` label was added via API to each (all four now include `self-hosted,Linux,X64,telar-msi,<repo>` plus historical `linux-ci`/`msi` labels):

| Repository | Runner name | ID | Labels |
|---|---|---|---|
| engineering-system | `msi-wsl-engineering-system` | 21 | self-hosted,Linux,X64,linux-ci,msi,engineering-system,telar-msi |
| otragh | `msi-wsl-otragh` | 22 | self-hosted,Linux,X64,otragh,telar-msi,linux-ci,msi |
| hossein-mahdavi-services | `msi-wsl-hossein-mahdavi-services` | 21 | self-hosted,Linux,X64,linux-ci,msi,hossein-mahdavi-services,telar-msi |
| sania-elevator-platform | `msi-wsl-sania-elevator-platform` | 2 | self-hosted,Linux,X64,linux-ci,msi,sania-elevator-platform,telar-msi |

- Prepared, unexecuted MSI artifacts: `/home/ciadmin/runner-standard/msi-wsl/README.md`, `diagnose-msi.ps1`, `install-wsl-runner-unit.sh.example`. They document Host baseline (MSI CX61 2PC, i7-4710MQ, ~8 GB, Windows 10 Enterprise, WSL2 Ubuntu x64), Windows Startup/Task Scheduler plan, WSL2/systemd unit template, resource checks, health/recovery/rollback and activation gates.
- Live verification of Windows Startup/Task Scheduler/WSL2/systemd/Docker/registration/service/resource/recovery is **BLOCKED / NOT VERIFIED**.

## 8. Workflow audit across four repositories

Audit source: fresh mirror clones of all branches fetched 2026-12-26 ~13:35 UTC, plus live GitHub API (`gh`) and PR metadata. Stored local detail: `/home/ciadmin/.local/state/telar-infra/2026-12-26/workflow-audit.txt`.

### Default branches

| Repo | Default branch head | Workflows | Runner selection | Triggers / controls / gaps |
|---|---|---|---|---|
| engineering-system | `main` `c288b1c` | 1 (`docs-quality.yml`) | `ubuntu-latest` | PR + push main; permissions read; concurrency; timeout 5; docs link/whitespace validation only |
| otragh | `main` `90f26b65`; `develop` `3d9591e9` | main 7; develop 10 | All GitHub-hosted (`ubuntu-latest` / `ubuntu-24.04`) | runner-policy guard active; backend lint/test/MySQL/Composer/npm audit; frontend build/lint/audit; staging auth smoke/E2E with secrets restricted to trusted refs by merged PR #301; production/release workflows remain `workflow_dispatch` / branch-gated, not run in this mission |
| hossein-mahdavi-services | `main` `a03d92b` | 1 (`docs-quality.yml`) | **VIOLATION:** `[self-hosted, linux-ci, hossein-mahdavi-services]` | PR + push main; permissions read; concurrency; timeout 5; docs-only checks; no secrets; fix in open Draft PR #71 (`ubuntu-24.04`) |
| sania-elevator-platform | `main` `095e877` | 1 (`docs-quality.yml`) | `ubuntu-24.04` | PR + push main; permissions read; concurrency; timeout 5; docs-only checks |

### Branch-only/historical workflows and open PRs

- engineering-system: 3 workflow blobs mention self-hosted/custom labels only on historical/unmerged branches (`docs-quality.yml` on 4 branches, `dual-workstation-standard.yml` on 3, `runner-capability-probe.yml` on 1). Open PRs #42/#41/#25 carry no self-hosted runner change on main target; PR #42 head branch `docs-quality.yml` is `ubuntu-latest`.
- otragh: main/develop are hosted-only; historical feature branches retain 9 self-hosted/custom workflow blobs (e.g., `backend-cpanel.yml`, `backend-quality.yml`, `self-hosted-runner-smoke.yml`, temporary validation workflows). Open PR #325 (`docs/269-pos-instance-changelog`) touches only `docs/CHANGELOG.md` and its branch workflows are hosted-only. No self-hosted workflow is in default branches.
- hossein-mahdavi-services: open PR #79 (`feature/79-original-blog-library`), #71, #63 (`ci/63-application-quality-private-runner`) use `ubuntu-24.04`/`ubuntu-latest` workflows. PR #58 (`docs/adopt-pol-20-agent-protocol`, non-draft) does not change workflow file relative to its merge-base, but its branch snapshot still carries the same self-hosted `docs-quality.yml`; main remains the blocker. Other open Draft PRs #78/#77/#72/#67/#66/#64/#62/#60/#56/#54/#53/#52/#50/#49/#48/#45/#43/#41/#40/#38/#34/#32 target non-main/base branches or docs only; no workflow edit was made by this mission.
- sania-elevator-platform: main hosted-only; only historical ineligible branch `ci/self-hosted-runner-smoke-2026-12-21` carries `runner-smoke.yml`; open PR #5 is docs-only.
- No job on any dedicated Mac/MSI runner was dispatched or executed by this mission. Fork PR code must never run on private runners; under current policy Fork PRs also must not be routed to a hosted-runner alternative unless a separate owner-approved policy exists.

## 9. PR #69 / PR #301 and sensitive Otragh workflow review

- Otragh PR #69 (`fix(customer): default and backfill customer source`, head `feat/issue-31-customer-source-default`) is **CLOSED**, never merged, closed 2026-11-27T09:24:54Z, author `telar-lab`, base `develop`. Files are backend customer source changes/migration/tests/docs — no `.github/workflows` file. It is unrelated to runner routing; it did not trigger deployment/release. Reconciliation: remains closed; no action.
- Otragh PR #301 (`fix(ci): restrict secret-bearing workflows to trusted refs`, merged 2026-12-25T15:24:22Z as `5c844ca198f83b98c1f8bfd47b9df63799272d27`, base `develop`) modified five workflows (`frontend-cpanel.yml`, `promote-production.yml`, `staging-admin-auth-smoke.yml`, `staging-admin-spa-auth-e2e.yml`, `staging-live-origin-admin-auth-e2e.yml`) with trusted-ref conditions (`github.ref == 'refs/heads/develop'` / `main`) and PR-head checkout restrictions. Runs on that commit were GitHub-hosted only: runner-policy success (51806679445), staging-live-origin success (51806679426), backend-quality success (51806679410), staging-admin-spa failure (51806679417), staging-admin-auth-smoke failure (51806679478); no production promote/frontend release run was triggered. No deployment or release was performed by this mission.
- Hossein PR #69 (`security(ci): route public fork PRs away from self-hosted runners`) is **CLOSED**, never merged (closed 2026-12-25T01:46:39Z, head `security/68-public-fork-runner-routing`, base `main`), touching only `docs-quality.yml`. Under current policy, routing fork PRs to any hosted alternative is itself not approved unless a separate owner-approved policy exists; the correct current fix is GitHub-hosted-only + no private runner dependence (Draft PR #71), still pending merge. The live main workflow remains out of policy.

## 10. Deliverables and evidence locations

- Central docs (this branch): this report, [bootstrap standard](../40-new-repository-bootstrap-standard.md), [addenda index](2026-12-26-addenda/README.md), [Notion-ready update](2026-12-26-notion-ready-update.md), and append-only addenda appended to `docs/20`, `docs/21`, `docs/30`.
- Ubuntu artifacts: `/home/ciadmin/.local/state/telar-infra/2026-12-26/` (audit outputs), `/home/ciadmin/runner-standard/` (Mac runner scripts/runbook/MSI templates), `/home/ciadmin/actions-runners/` (disabled runners), `/home/ciadmin/.config/systemd/user/` (disabled units).
- Mac artifacts: `/Users/quy/telar-mac-agent/start-main-vm.py` (updated), `/Users/quy/telar-mac-agent/launchdaemons/` (prepared system daemons), `/Users/quy/telar-mac-agent/tools/hide_app.m`/`hide_app`, `/Users/quy/opencode-backups/mac-2026-12-26/` (backups).
- Pending owner approvals / safe window: Mac LaunchDaemon installation (administrator interactive), UTM cold-boot test without auto-login, tunnel kill/recovery test, Ubuntu legacy runner stop/disable (needs privilege; legacy online runners remain), Hossein PR #71 merge (or owner-approved fix), MSI live access verification, Notion integration.

**Mission status (initial 13:50 UTC snapshot):** PARTIAL — safe user-level Mac fixes and runner staging are complete; MSI/privileged/no-login/cold-boot/live failover and policy remediation remain blocked or not tested.

## Late update addendum — 14:20–15:05 UTC

This section records corrections and new evidence after the 13:50 UTC snapshot without altering the earlier text. Full details: [Late evidence addendum](2026-12-26-late-evidence-addendum.md).

- Legacy GitHub runner registrations were deleted at ~14:20 UTC (Hossein ID 22 and Otragh ID 21; HTTP 204 each). All remaining runners in all four repositories are offline and busy=false; legacy Ubuntu systemd units remain enabled/active-or-restarting on the host (privilege to stop/disable was unavailable), but their registrations no longer exist so they cannot receive jobs. Host unit cleanup remains **BLOCKED / NOT VERIFIED**.
- The Ubuntu health monitor now performs a real MCP `initialize` POST through the reverse tunnel (HTTP 200, `telar-mac-agent` serverInfo, protocol 2025-06-18) and reports `dedicated_runners=UP(EXPECTED_DISABLED(listeners=0))` plus informational `legacy_runner=...`. Live check at 14:57 UTC: OpenCode HTTP 401 expected, tunnel `/health` 200, MCP initialize 200, single supervisor/server chain.
- A temporary restricted-key test validated forced-command denial, permitted-only `permitlisten` port 18767 with successful MCP initialize, and denial of port 18768. The temporary key/authorized_keys entry were deleted. The production passphrase-protected key/System keychain scheme is staged and documented but **NOT created**; owner/admin approval is required.
- A Path A variant headless QEMU launcher (QEMU 10.0.2 loaded from UTM's bundled softmmu dylib via an ad-hoc signed launcher) and wrapper were validated on test disk copies: headless boot, SSH/service checks on one clone, boot to login prompt and sshd on a quiescent copy, and QMP graceful stop in 14–20 seconds. Canonical UTM VM remained untouched. Four system LaunchDaemons plus installer and secure key runbook are staged under `/Users/quy/telar-mac-agent/headless-launchdaemons/` but **not installed**; cold boot without login remains **NOT TESTED / BLOCKED** pending admin approval.
- Workflow audit refresh at 15:10 UTC: default branches for engineering-system, Otragh and Sania are hosted-only; Hossein `main` `docs-quality.yml` remains the sole default-branch GHU-11 violation. Active workflow registrations absent from default branches include historical self-hosted workflows: engineering-system `Dual Workstation Standard Acceptance` (closed PR refs #45/#46), Otragh four self-hosted/custom-label branch workflows, and Sania `Private runner smoke` (PR #6 smoke branch). Hossein PR #71 (Draft, head `dcdc077...`, Documentation integrity SUCCESS, `mergeStateStatus=UNSTABLE` due Vercel) is unmerged and awaits explicit owner approval including Production-target side-effect acknowledgement. Hossein 131 refs scanned: no `pull_request_target`; active Browser/Web Quality registrations use hosted non-default branch files; open non-draft PR #58 still carries the old self-hosted workflow snapshot. No workflow edits, merges, deployments or runner jobs were performed.
- Remaining statuses unchanged: MSI/WSL2 live host **BLOCKED / NOT VERIFIED**; iPhone Wi-Fi/Cellular **NOT TESTED**; destructive tunnel failover **NOT TESTED**; Notion **BLOCKED** (no integration).

**Late mission status (15:05 UTC):** PARTIAL — P0 registration cut-off, MCP protocol verification, headless clone validation and staged no-login architecture are complete; no-login install/cold-boot, privileged legacy-unit cleanup, Hossein main merge, MSI live checks, iPhone tests and Notion remain blocked or not tested.
