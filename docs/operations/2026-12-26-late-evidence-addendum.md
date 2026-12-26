# Late Evidence Addendum — 2026-12-26 (14:20–15:05 UTC)

This addendum supplements [the 2026-12-26 dual-workstation report](2026-12-26-dual-workstation-hardening-and-runner-readiness.md) and the [dated addenda](2026-12-26-addenda/README.md). It preserves earlier text as history and records later corrections, tests and blockers. No merge, release, deployment, workflow edit or privileged Mac/Ubuntu operation was performed.

## 1. P0 — Legacy runner registrations deleted and state re-audited

- At approximately 14:20 UTC, the legacy GitHub self-hosted runner registrations were deleted through the GitHub API:
  - `DELETE repos/telar-lab/hossein-mahdavi-services/actions/runners/22` → HTTP 204; Hossein runner list then contained only `msi-wsl-hossein-mahdavi-services` (ID 21, offline) and `telar-mac-hossein-mahdavi-services` (ID 23, offline).
  - `DELETE repos/telar-lab/otragh/actions/runners/21` → HTTP 204; Otragh runner list then contained only `msi-wsl-otragh` (ID 22, offline) and `telar-mac-otragh` (ID 23, offline).
- Live GitHub API recheck at 14:57 UTC confirmed all remaining runners in all four repositories are offline and busy=false:
  - engineering-system: 21 `msi-wsl-engineering-system`, 22 `telar-mac-engineering-system`.
  - otragh: 22 `msi-wsl-otragh`, 23 `telar-mac-otragh`.
  - hossein-mahdavi-services: 21 `msi-wsl-hossein-mahdavi-services`, 23 `telar-mac-hossein-mahdavi-services`.
  - sania-elevator-platform: 2 `msi-wsl-sania-elevator-platform`, 22 `telar-mac-sania-elevator-platform`.
- Host-side legacy systemd units under `/opt/actions-runner` still exist because stopping/disabling them requires privilege: at 14:57 UTC `actions.runner.telar-lab-otragh.telar-private-ci-otragh.service` was `enabled` and `active`/restarting (NRestarts=105, listener process restarting against a deleted registration), while `actions.runner.telar-lab-hossein-mahdavi-services.telar-private-ci-dama.service` was `enabled` but `inactive`/`dead` (NRestarts=0). Because their registrations are deleted, they cannot receive GitHub jobs; host unit remediation remains **BLOCKED / NOT VERIFIED** pending privilege/approval.
- The managed Mac-role runner listener count under `/home/ciadmin/actions-runners` remains 0; units remain disabled/inactive with credentials mode 600 and directories mode 700.

## 2. Real MCP protocol health check and Ubuntu health-monitor update

- A real MCP streamable-HTTP `initialize` POST was sent through the production reverse tunnel to `http://127.0.0.1:18766/` at 14:57:25 UTC. Response: HTTP 200, `text/event-stream`, JSON-RPC id 101, `protocolVersion` `2025-06-18`, `serverInfo.name` `telar-mac-agent`, version `0.2.0`, `capabilities.tools.listChanged=true`. No authentication secret was printed.
- Ubuntu `/home/ciadmin/.local/bin/telar-health-monitor.sh` was updated (backup: `/home/ciadmin/.local/state/telar-infra/backups/telar-health-monitor.sh.before-20261226`) to:
  - send the MCP `initialize` POST rather than only checking HTTP `/health`;
  - count active managed dedicated-runner listeners and report `EXPECTED_DISABLED(listeners=0)` when none are active, or `policy_violation` if any appear;
  - keep legacy system-runner state informational only (`legacy_runner=active|activating|inactive`).
- A manual test run at 14:29:51 UTC logged `STATUS overall=UP opencode=UP(http=401) tunnel_mcp=UP(http=200) opencode_supervisor=UP(state=active) mcp_protocol=UP(initialize=ok) dedicated_runners=UP(EXPECTED_DISABLED(listeners=0)) legacy_runner=active ...`.
- At 14:57 UTC Ubuntu host state was: Ubuntu 26.04.1 LTS, kernel `7.0.0-48-generic`, uptime 1h53m; `opencode.service` active with supervisor PID 1624 and one OpenCode server PID 2275 on `127.0.0.1:49374` (HTTP 401 expected); `telar-health.timer` active; tunnel listener `127.0.0.1:18766`; `/health` HTTP 200; 19 GB free on `/`; one user supervisor/server chain and no duplicate managed services.

## 3. Tunnel key restriction validation and staged secure scheme

- A temporary, test-only ed25519 key was generated under a 0700 directory and used with a temporary `authorized_keys` entry restricted by `restrict,port-forwarding,permitlisten="127.0.0.1:18767",command="/bin/false"`. The temporary entry and key files were deleted after validation; `/home/ciadmin/.ssh/authorized_keys` was restored to its single original line (mode 600, `ciadmin:ciadmin`). No private key or passphrase was printed or committed.
- Validation results (14:42–14:43 UTC):
  - Shell command attempt with only that test key returned permission denied with no remote output (forced `/bin/false`).
  - Allowed reverse tunnel on remote `127.0.0.1:18767` established; MCP `initialize` through it returned HTTP 200 with matching JSON-RPC id.
  - Disallowed remote forward on port 18768 failed with `remote port forwarding failed for listen port 18768` (exit 255).
- The temporary test key had no passphrase and is not approved for production; it no longer exists. The production scheme is documented in `/Users/quy/telar-mac-agent/headless-launchdaemons/README.txt`: an owner/admin-approved passphrase-protected key stored under `/Users/quy/telar-mac-agent/keys/tunnel_ed25519` (mode 600), passphrase held in the System keychain item `com.telar.headless-tunnel` accessible only via `/usr/bin/security` ACL, the same restricted `authorized_keys` options on Ubuntu (permitlisten only `127.0.0.1:18766`), and 90-day rotation/revocation. This production credential has **NOT** been created; approval is required first.

## 4. Headless no-login QEMU architecture (Path A variant) — validated on copies only

- A headless direct launcher was built at `/Users/quy/telar-mac-agent/tools/qemu-headless-launcher` (C source `qemu-headless-launcher.c`, ad-hoc signed with `com.apple.security.cs.allow-jit` and `com.apple.security.hypervisor`) that `dlopen`s UTM's bundled `qemu-x86_64-softmmu.framework` and invokes `qemu_init`, `qemu_main_loop`, `qemu_cleanup`. `--version` reports QEMU emulator version 10.0.2.
- `/Users/quy/telar-mac-agent/run-headless-vm.py` runs canonical or specified disks with `-display none`, no UTM app/QEMULauncher/WindowServer, user-mode networking with loopback forwarding, wrapper `flock`, QMP socket, canonical-UTM conflict refusal and QMP `system_powerdown` graceful stop; `py_compile` succeeds.
- Clone test evidence:
  - First test clone (APFS copy of canonical disk) booted headless on loopback 2223; SSH login succeeded at 14:28:01 UTC (`up 1 min`), and the guest showed `opencode.service` enabled/active, supervisor/server processes, and OpenCode API HTTP 401 expected at 14:30:41 UTC. That clone was copied from a running VM and later boots did not expose SSH; it was test-only and was not the production bundle.
  - Second test used a quiescent copy of `Telar-Private-CI-TSC-Test.utm` under `headless-test2`; it booted to the Ubuntu 26.04.1 tty1 login prompt (screendump reviewed 14:53 UTC) and sshd became reachable through user-mode hostfwd with public-key authentication denied only because that older snapshot lacks the current SSH key. A copy with a changed MAC did not configure networking; using canonical MAC `FA:7E:15:72:45:93` brought networking up, confirming MAC-sensitive netplan behavior.
  - Graceful wrapper stop took 14–20 seconds across runs; no headless test process remained at 14:57 UTC. The canonical bundle and disk were untouched: UTM 4.7.5 PID 569, QEMUHelper PID 663 and QEMULauncher/QEMU PID 665 continued running the canonical VM.
- Staged no-login files (all lint/syntax checked, **not installed**; no admin privilege):
  - `/Users/quy/telar-mac-agent/headless-launchdaemons/com.telar.headless-vm.plist`
  - `/Users/quy/telar-mac-agent/headless-launchdaemons/com.telar.mac-agent-mcp.plist`
  - `/Users/quy/telar-mac-agent/headless-launchdaemons/com.telar.mac-agent-tunnel.plist`
  - `/Users/quy/telar-mac-agent/headless-launchdaemons/com.telar.log-maintenance.plist`
  - `start-reverse-tunnel-headless.sh` (waits for `127.0.0.1:2222`, uses dedicated key/askpass, reverse-forwards `127.0.0.1:18766` to Mac MCP `127.0.0.1:18765`), `headless-ssh-askpass.sh`, `install-headless-launchdaemons.sh`, `README.txt`.
- Current user LaunchAgents remain the active owners; no system LaunchDaemon exists. FileVault status and no-auto-login were not changed. Installation, production cutover and cold-boot-without-login remain **BLOCKED / NOT TESTED** pending administrator authorization, production key approval and maintenance window.

## 5. Four-repository workflow audit refresh (14:57–15:10 UTC)

- Default-branch workflow files fetched and scanned:
  - engineering-system: default `main` has one workflow, `docs-quality.yml` → `ubuntu-latest`; no self-hosted/pull_request_target. API lists 2 active workflow registrations; the extra registration `Dual Workstation Standard Acceptance` (`.github/workflows/dual-workstation-standard.yml`) is absent from default `main` but exists on closed PR refs #45/#46 with `runs-on: [self-hosted, linux-ci, engineering-system]`. Its last recorded run was 2026-12-25 on `feat/runner-parity-capability-closure-2026-12-24`; it is a stale active self-hosted registration requiring cleanup.
  - otragh: default `main` has 7 workflow files (`backend-cpanel`, `backend-quality`, `frontend-cpanel`, `promote-production`, `runner-policy`, `staging-admin-auth-smoke`, `staging-live-origin-admin-auth-e2e`), all `ubuntu-latest` or `ubuntu-24.04`; none self-hosted/pull_request_target. API lists 27 active registrations; 20 paths are absent from default `main`. Four of those exist on non-default branches with self-hosted/custom labels: `backend-quality-msi-validation` and `composer-security-remediation` (`[self-hosted, Linux, X64, otragh, telar-msi]`), `private-runner-e2e-smoke` and `rootless-docker-pilot-smoke` (`[self-hosted, Linux, X64, otragh]`). Three hosted files exist only on non-default refs (`npm-audit-report`, `npm-security-preview`, `staging-admin-spa-auth-e2e`); 13 active paths were not found in fetched refs (historical temporary workflows). None were edited or dispatched.
  - hossein-mahdavi-services: default branch has one workflow, `docs-quality.yml`, still **VIOLATING GHU-11** with `runs-on: [self-hosted, linux-ci, hossein-mahdavi-services]`. API lists 3 active registrations; Browser Quality and Web Quality files are absent on `main` and exist on non-default/PR refs, with current open PR #79 branch `feature/79-original-blog-library` using `ubuntu-24.04`. A scan of 131 refs found 16 unique workflow blobs: no `pull_request_target` anywhere; self-hosted workflow blobs remain on current `main`, historical branch `fix/phase1-content-integrity-mobile-nav`, and open PR head branches #58 (non-draft), #64 (draft), #43 (draft). Open PRs #79, #78, #77, #72, #71, #63, #52, #50, #48, #45 use hosted `ubuntu-24.04`/`ubuntu-latest` workflows.
  - sania-elevator-platform: default `main` has one workflow, `docs-quality.yml` → `ubuntu-24.04`; no self-hosted/pull_request_target. API lists 2 active registrations; the extra `Private runner smoke` (`.github/workflows/runner-smoke.yml`) is absent from default `main` but exists on PR #6 / branch `ci/self-hosted-runner-smoke-2026-12-21` with `runs-on: self-hosted`; its last runs were 2026-12-21. This is a stale active self-hosted registration requiring cleanup.
- No workflow edits, merges, releases, deployments or runner job dispatches were performed. No fork PR was routed to private runners.
- Hossein PR #71 rechecked at 14:57 UTC: Draft/open, head `dcdc077bebd6b7d99b6e5f1ae491d0ada39d41a9`, base/main `a03d92bcb0641ef04a9918cb415603df199d483a`; `mergeable=MERGEABLE`, `mergeStateStatus=UNSTABLE` (Vercel deployment failure), `Documentation integrity` check SUCCESS, no reviews and no approval. Its patch changes `docs-quality.yml` to `ubuntu-24.04`, adds runner identity output and `tests/test_public_runner_policy.py`; it does not touch production code or workflows beyond that file. It remains unmerged and must not be merged without explicit owner approval, including acknowledgement of the recorded Vercel Production-target side effect. No independent workflow fix superseding it was created.
- Hossein feature/79 PR runs on 2026-12-26 ~10:41 UTC: Documentation integrity run 51936153069 (runner_name GitHub Actions, runner_id 1000003456, labels ubuntu-24.04), Web Quality run 51936153061 (runner_id 1000003457), Browser Quality run 51936153012 (runner_id 1000003455), all completed/success.

## 6. Remaining blocked or untested items

- **MSI/WSL2 live host:** BLOCKED / NOT VERIFIED (no MSI host access; no Windows/WSL2 systemd/Task Scheduler checks or cold boot performed).
- **Mac no-login cold boot:** NOT TESTED; system LaunchDaemons staged only; canonical still under UTM; admin approval needed.
- **Production tunnel destructive failover test:** NOT TESTED (needs approved safe window); non-destructive protocol and restricted-key alternate-port tests passed as above.
- **iPhone OpenCode Mobile Wi-Fi and Cellular:** NOT TESTED (no device access).
- **Notion:** BLOCKED (integration unavailable; ready content remains at [Notion-ready update](2026-12-26-notion-ready-update.md)).
- **Ubuntu legacy host systemd runner units:** BLOCKED pending privilege; GitHub registrations deleted so no jobs can be received.
- **Ubuntu log rotation:** Mac `rotate-logs.sh` is loaded as a user LaunchAgent (trims logs >5 MiB and audit >10 MiB); Ubuntu has no dedicated Telar logrotate configuration or active `logrotate.timer`, while current log sizes are small (health 50 KiB, supervisor 21 KiB, opencode 1.6 MiB) — **PARTIAL / configuration gap**.
- **Central docs PR #52:** open, not merged; no PR merged by this mission.
