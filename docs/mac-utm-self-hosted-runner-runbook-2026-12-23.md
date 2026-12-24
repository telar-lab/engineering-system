# Mac / UTM self-hosted runner runbook — 2026-12-23

**Status:** **PARTIALLY EXECUTED — CANONICAL MAC/UTM EVIDENCE ADDED 2026-12-24; FULL PARITY NOT APPROVED.** The 2026-12-23 mission was documentation-only. On 2026-12-24, the existing Intel Mac/UTM host and canonical Ubuntu VM were inspected, HPET was enabled on that VM, and a narrow non-secret Rootless Docker/MySQL GitHub Actions smoke passed. See §23. This does not establish full project CI parity, failover, release suitability, or long-term TSC reliability.

**Companion records:**

- [Dual Workstation Engineering Standard](31-dual-workstation-engineering-standard.md)
- [Task Lease Standard](32-task-lease-standard.md)
- [Shared Toolchain and Bootstrap](33-shared-toolchain-and-bootstrap.md)
- [Capability-based Self-hosted CI](34-capability-self-hosted-ci.md)
- [Project Handoff and Onboarding](35-project-handoff-and-onboarding.md)
- [Acceptance Test Plan](36-dual-workstation-acceptance-test-plan.md)
- [Final Report 2026-12-23](38-dual-workstation-final-report-2026-12-23.md)
- [GitHub usage and CI cost control](30-github-usage-and-ci-cost-control.md)

## 1. Purpose, scope and documentation-only disclaimer

The goal is to bring the Mac into service as the second private Linux CI host under UTM (free tier), so MSI and Mac can stand in for each other through common capability labels and queued jobs when the other host is offline. This is failover/parity for trusted private repositories only; it is not a cloud CI design and does not authorize a hosted runner.

The 2026-12-23 mission was documentation-only. On 2026-12-24, owner/operator evidence was collected from the existing Intel Mac/UTM canonical VM; see §23. Current VM settings, guest clocksource calibration, runner connectivity, and one narrow Rootless Docker/MySQL Actions job are verified. Remaining setup and broader parity claims are still **NOT VERIFIED**.

## 2. Non-negotiable security and authority controls

- All CI execution stays on company hardware: MSI WSL2 and Mac UTM. No GitHub-hosted runners, cloud build agents, paid runners, paid services or automatic cloud fallback. Do not buy UTM Pro or any add-on.
- UTM must be the free tier from the official source. Do not purchase, enable paid cloud tunnels or add third-party remote-access services without separate exact owner approval.
- Never push directly to a default/protected branch. Runner registration, labels, workflow routing and standard changes go through a branch and PR with owner review. The agent does not merge, approve or close PRs.
- Repository-scoped runners only: one runner registration per repository per host, never organization-level. Do not copy `.credentials`, `.credentials_rsaparams`, `.runner`, `_work` or any runner directory from MSI or another Mac/VM.
- Never commit, paste in chat/Issues/PRs, put in shell startup files or store in this repository: runner tokens, registration tokens, passwords, private keys, pairing links, QR codes, tunnel URLs/routes, `gh` tokens or customer data.
- No reboot/logoff, deletion of VMs/snapshots, firewall/security downgrade, credential rotation/deletion, Docker prune/volume/image deletion, backup deletion or account change is authorized by this runbook. Each needs explicit exact owner approval at execution time.
- No new inbound ports, port forwarding, firewall exposure or tunnels are required or authorized. The runner initiates outbound HTTPS to GitHub.

## 3. Target architecture and roles

| Layer | Target |
| --- | --- |
| Host | Mac (model, CPU architecture, RAM, storage, macOS version: record from owner-local inspection) |
| Hypervisor | UTM (free) |
| Guest | Ubuntu 26.04 LTS or owner-approved LTS Linux VM, persistent, single-purpose CI VM |
| Guest architecture | Matches the Mac virtualization architecture: Apple Silicon virtualizes arm64; Intel virtualizes x64. Never assume; verify `uname -m`. |
| Runner account | Dedicated non-root guest account; no personal login, no sudo, and no Rootful `docker`-group membership. Docker-backed jobs must use the approved Rootless Docker endpoint and least-privilege service environment. |
| Runner scope | One repository-scoped runner per repository, e.g. `telar-mac-<repository>` |
| Shared route | `runs-on: [self-hosted, linux-ci, <repository-name>]` |
| Queue behavior | Jobs wait when no eligible runner is online; no hosted fallback |

MSI remains the only verified host for the full Otragh Quality workflow. The Mac/UTM host has one successful narrow Rootless Docker/MySQL Actions smoke (see §23), but full workflow parity and failover remain **NOT VERIFIED**.

## 4. Label and capability contract

Runner labels must truthfully describe the host. Required shared labels on a Mac runner are:

- `self-hosted`
- `linux-ci`
- `<repository-name>` (exact repository name, for example `otragh`)

Optional informational label: `mac` (or `mac-utm`). It is **forbidden** in shared workflows' `runs-on` lists.

- Keep accurate architecture labels automatically reported by GitHub (`X64` on x64, `ARM64`/arm64 on Apple Silicon). Never manually label an arm64 guest `X64`.
- Do not add MSI device labels (`msi`, `telar-msi`) to a Mac runner.
- Do not use hosted labels (`ubuntu-*`, `windows-*`, `macos-*`) in any workflow.
- Device-specific pins are allowed only for jobs deliberately restricted to one verified device, with capability manifest and reviewed rationale.
- Apple Silicon architecture caveat: Docker images, Node native modules, PHP extensions, Playwright browsers and MySQL containers must be verified for arm64 (or explicitly approved x64 path) before claiming parity. If a job cannot be verified on that architecture, keep it pinned to MSI and record the limitation.

## 5. Capacity, architecture and parity planning

Before creating or changing a VM, record Mac facts locally without secrets:

```bash
sw_vers
uname -m
sysctl -n hw.memsize
sysctl -a 2>/dev/null | grep -E 'machdep.cpu|hw.ncpu|hw.optional.avx' | head -40
df -h /
system_profiler SPHardwareDataType | sed -n '1,25p'
```

- Reserve at least 4 vCPU and 8 GB RAM for the VM if the Mac has enough RAM (on a 16 GB Mac, do not give the VM more than about half the physical RAM). Record exact values; do not guess from marketing names.
- Keep at least 80 GB free for VM + Ubuntu + Docker images + caches, and keep at least 20% host free space.
- If the Mac has 8 GB RAM or less, expect only one light job at a time; do not advertise heavy MySQL/browser failover.
- AVX/CPU instruction compatibility cannot be assumed for x64 workloads or cross-architecture images; record actual CPU info and test the specific job before enabling.
- Mac must be on mains power; if the Mac sleeps, is logged out or the VM is paused, the runner goes offline and jobs queue — expected behavior, not a reason to add hosted fallback.

## 6. Prerequisites on the Mac (owner performs locally)

1. Confirm Mac model, macOS version, CPU architecture, RAM, free disk, power/thermal state and whether a UTM Ubuntu VM or existing runner already exists. Record outputs (no secrets) in the evidence template §21.
2. Confirm UTM is installed from the official source and record version. Use free tier. If a CI VM exists, inspect its name, state, snapshots and disk use before creating anything; do not overwrite or clone over it.
3. Decide sleep policy explicitly (Energy settings or documented `caffeinate` policy while CI should serve). Do not enable macOS auto-login or weaken FileVault merely to make CI start; the owner decides explicitly and records the decision.
4. Inspect the existing Otragh runner `telar-private-ci-otragh` state through GitHub API and Mac-local commands (owner only) before deciding reuse vs new runner. It was last observed offline (snapshot 2026-12-23); do not modify it blindly.
5. Read Otragh Issue #286 (host-side UTM reliability) and any project-specific open items before relying on Mac for failover.

## 7. Create the Ubuntu VM in UTM (GUI, owner)

1. UTM → **Create a New Virtual Machine** → **Virtualize** (not Emulate).
2. Select Linux and the official owner-approved Ubuntu LTS Server ISO (Ubuntu 26.04 LTS or approved LTS). Record ISO filename, source and SHA-256. Do not use pre-built unknown images.
3. Set memory/CPU/disk per §5; virtual disk at least 80 GB in the UTM VM bundle. Leave shared directories disabled; do not mount the macOS home directory.
4. Network: UTM default shared/NAT network so guest has outbound HTTPS to GitHub. No port forwarding, bridged inbound exposure, SSH from Internet or tunnels for the runner. The runner needs only outbound connectivity.
5. Disable clipboard sharing and directory sharing unless the owner explicitly requires it for a documented reason.
6. Install Ubuntu Server with a dedicated account (for example `ciadmin`) and a strong unique credential held by the owner. Do not expose SSH publicly; install OpenSSH only for private local administration if needed.
7. Apply security updates inside the guest and record exact versions.

## 8. Guest OS baseline, time sync and updates

Inside the Ubuntu VM (owner/operator):

```bash
lsb_release -a
uname -a
uname -m
timedatectl
free -h
df -h /
systemctl is-system-running
```

Record Ubuntu release, kernel, architecture, time sync state, systemd state, RAM/disk and update state. Do not copy MSI kernel/version claims into Mac evidence; each host is recorded separately.

## 9. Shared toolchain installation plan

Install only what reviewed workflows require, from official repositories, after recording exact package/version/source. Prepare a separate approved change for any install; this runbook does not authorize silent package changes.

- Base: `git`, `curl`, `ca-certificates`, `jq`, `make`, `gcc`, `openssl`, `python3` (and `python3-venv` only if needed), `util-linux` (`flock`).
- Docker Engine and Compose from Docker's official apt repository; verify `docker --version`, `docker compose version`, `systemctl is-active docker`, `systemctl is-enabled docker`.
- Match MSI manifest versions where required: Git, Python, Node.js 24.24.0 LTS/npm 11.21.3 (official archive with SHA-256 verification), PHP 8.5.x with required extensions and Composer 2.9.5 for Otragh backend gates, jq 1.8.x, curl 8.18.x.
- Do not install native MySQL Server unless the owner approves a specific reviewed need; Otragh MySQL gates use disposable containers where capability is verified.
- Playwright browsers are installed only for reviewed browser jobs; record cache path and version.
- Meta-check: `python3 scripts/toolchain_check.py --check --profile all --json` must be run after the repo is available in the guest; record gaps honestly.

## 10. Dedicated runner account and least privilege

Maintain the existing dedicated non-root account `github-runner` with no personal files, cloud sync, browser profile or customer data. The Mac/UTM pilot uses Rootless Docker. Do not add this account to the Rootful `docker` group and do not grant it sudo. The Rootless daemon must run under this dedicated identity, with its own user service/socket and an explicitly configured `DOCKER_HOST` / `XDG_RUNTIME_DIR` on the Runner service. Account creation, UID changes and runner identity replacement are out of scope for this existing VM and require a separately reviewed migration plan. Keep the VM single-purpose. Use a host firewall inside the guest only if it preserves outbound GitHub/Docker traffic and opens no inbound ports.

## 11. Repository-scoped runner registration (fresh tokens, Mac-independent)

Register each repository runner **directly from the Mac guest using a fresh short-lived registration token** obtained by the owner from GitHub repository **Settings → Actions → Runners → New self-hosted runner** (or an owner-approved `gh` command). The registration is Mac-independent: do not export/import MSI `.credentials`, `.runner`, `_work` or runner binaries/config from another host.

1. Download the runner package matching the guest architecture (`linux-arm64` or `linux-x64`) and pinned runner version (MSI verified `2.339.1`; use same version unless a reviewed reason requires an update). Verify published checksum/signature before extracting under `/home/telar-runner/actions-runners/<repository>`.
2. Configure as `telar-runner` with a distinct name and shared labels:

```bash
mkdir -p /home/telar-runner/actions-runners/otragh
# extract verified runner archive here as telar-runner
cd /home/telar-runner/actions-runners/otragh
./config.sh \
  --url https://github.com/telar-lab/otragh \
  --token "$RUNNER_TOKEN" \
  --name telar-mac-otragh \
  --work _work \
  --labels self-hosted,linux-ci,otragh,mac \
  --unattended
sudo ./svc.sh install telar-runner
sudo ./svc.sh start
```

- `RUNNER_TOKEN` is short-lived/single-use; unset it after configuration and never store it in shell history, repository, screenshots or chat.
- Long-lived runner credentials created under the runner directory must stay mode `600`, owned by `telar-runner`, and never leave the Mac.
- Do not use `--replace` on the existing `telar-private-ci-otragh` without explicit owner inspection/approval. Prefer a distinct new runner name, verify it, then decide the old runner's fate separately.
- Repeat only for repositories whose workflows are reviewed for Mac execution. Installing a runner is not authorization to run untested projects.
- If the existing `telar-private-ci-otragh` is inspected and found working and the owner decides to reuse it, add `linux-ci` only after confirming which jobs would become eligible; keep `telar-msi` off it.

## 12. Existing runner `telar-private-ci-otragh` and Issue #286 status

- Snapshot 2026-12-23: runner `telar-private-ci-otragh` (repository `telar-lab/otragh`, ID 21) was **offline**, labels `self-hosted`, `Linux`, `X64`, `otragh`.
- Current evidence 2026-12-24: the same repository-scoped runner is online, connected to GitHub, and completed narrow Rootless Docker/MySQL Actions Run #51594451736 successfully. Its labels/registration were not changed.
- The canonical VM now has HPET enabled and boots with `tsc-early`; sustained post-HPET stability and a fresh post-job idle baseline remain open in Otragh Issue #286.
- Do not change its labels, replace it, delete it or copy its credentials as part of this runbook without an owner-reviewed action. Any such action requires exact approval.

## 13. Service management, boot behavior and sleep/power policy

After registration, inspect service state on the Mac guest:

```bash
sudo systemctl status "actions.runner.telar-lab-otragh.telar-mac-otragh.service" --no-pager
sudo journalctl -u "actions.runner.telar-lab-otragh.telar-mac-otragh.service" -n 50 --no-pager
ls -l /home/telar-runner/actions-runners/otragh/.credentials
```

Record service manager/state and whether it starts at boot without interactive login. **Mac boot/headless behavior is NOT VERIFIED**; the owner must explicitly approve any reboot and record post-boot evidence. If the Mac is asleep, logged out or the VM is off, runners go offline and jobs queue. That is expected; do not add hosted fallback. Verify macOS sleep prevention and UTM VM start policy separately; do not confuse "service active now" with "cold boot proven".

## 14. Queue-only behavior and no hosted fallback

- If no eligible self-hosted runner is online, jobs must wait in the GitHub Actions queue.
- Forbidden workarounds: changing `runs-on` to `ubuntu-latest`/`ubuntu-24.04`, adding a hosted fallback workflow, using cloud agents, starting paid runners, weakening checks or skipping tests to clear a queue.
- Evidence for queue behavior must come from a reviewed test that does not disrupt production CI; if not tested, report **NOT VERIFIED**.
- A queued job is not a failed test and not a pass; report status accurately.

## 15. Verification after registration

Record exact runner data from an approved `gh` read-only API call (no secrets):

```bash
gh api repos/telar-lab/otragh/actions/runners \
  --jq '.runners[] | {id,name,status,busy,labels:[.labels[].name]}'
```

Evidence required before any Mac failover/parity claim:

1. Runner appears `online`, `busy=false`, with expected labels including `self-hosted`, `linux-ci`, `<repository-name>` and truthful architecture labels.
2. A smoke/docs workflow using `runs-on: [self-hosted, linux-ci, <repository-name>]` completes **SUCCESS** on the Mac runner; record workflow run ID, job ID, exact head SHA, runner name, start/end UTC, every step conclusion.
3. Toolchain check output (`--profile docs`, applicable profiles) recorded with exact versions; gaps stay explicit.
4. If testing queue behavior, show the job waits while the runner is offline and does not run on hosted infrastructure — without leaving the runner unusable.
5. Repeat at least one docs/validator job per target repository only after each runner/workflow is reviewed. Do not claim all-repository Mac readiness from one smoke test.

## 16. Capability-based routing migration and failover sequence

1. Finish Mac verification for a specific workflow (toolchain, architecture, secrets, timeout, test). Keep the workflow on its current verified route until evidence exists.
2. In a reviewed branch/PR, change only that workflow's `runs-on` to `[self-hosted, linux-ci, <repository-name>]`. Do not add `msi`/`mac`; do not remove concurrency/timeouts; do not weaken steps.
3. Secret-bearing, release, deployment, migration and staging smoke/E2E workflows must be restricted to trusted refs (`if`/triggers) before routing to self-hosted; never allow untrusted PR code on a runner with Docker privileges or secrets.
4. Update the project's capability manifest and run `scripts/evaluate_runner_capabilities.py` against a fresh inventory. Any job with zero eligible runners is a blocker.
5. After owner approval and exact-SHA Mac run success, the owner may decide whether to remove MSI device pins from proven-parity workflows. Never remove pins first and hope Mac works.
6. Rollback: revert the routing commit through a new PR or restore the previous label pin; never force-push shared branches.

## 17. Heavy jobs, MySQL containers and concurrency limits

- One heavy job at a time per host remains mandatory. MSI (6 vCPU, ~3.8 GiB RAM, HDD) already has an advisory `/home/telar-runner/ci-heavy.lock` mechanism; it is not enabled in workflows. Use equivalent documented lock/serialization on Mac before heavy jobs.
- Otragh MySQL gates require a real MySQL-compatible database; do not switch to SQLite or skip MySQL tests. If using disposable MySQL containers, verify Docker daemon access, tmpfs/memory limits, healthchecks, migration tests and timeouts on the Mac VM before enabling.
- On a low-RAM Mac VM, size MySQL/Node containers carefully and measure; if capacity is inadequate, keep heavy jobs pinned to MSI and document the limitation instead of weakening gates.
- Cross-repository runners do not share a GitHub concurrency queue; before dispatching heavy jobs confirm both hosts' runner state. Task Lease coordinates shared task edits, not CI job scheduling.
- If both hosts are offline, queue jobs; do not use hosted compute.

## 18. Architecture-specific jobs, browsers and Playwright

- Verify `uname -m` and runner architecture labels before any parity claim. Architecture-specific dependencies (native npm modules, PHP extensions, Docker images, browser binaries, database images) must be verified on that architecture.
- For browser/visual/accessibility gates, install Playwright browsers only through an approved reviewed step and verify `python3 scripts/toolchain_check.py --check --profile browser`; MSI currently has no Playwright cache for `ciadmin`, so browser gates are NOT VERIFIED on either host.
- If an x64-only job cannot run on arm64 Mac, keep it on MSI or document an approved path; never silently mark it cross-architecture capable.
- Record browser binary versions and cache paths in evidence; do not commit binary caches or personal browser profiles.

## 19. Hardening, data handling and backups

- Keep macOS, UTM and guest Ubuntu updated by the owner; use FileVault and strong unique credentials; never store the runner password in scripts.
- Keep VM free of iCloud Drive, Photos, Messages, personal Git credentials and synced Desktop/Documents; keep clipboard/directory sharing disabled.
- Back up only non-secret VM configuration to approved restricted storage. A full VM backup contains runner credentials and must be treated as restricted local backup like the MSI WSL archive; never upload backups or copy them into repositories.
- Snapshots are for controlled upgrades only, not a way to clone a runner identity. Before cloning/restoring a VM, remove runner credentials/registration per §20; duplicate runner identities cause conflicts.
- No Docker prune/volume/image deletion, backup deletion or credential rotation in this runbook.

## 20. Rollback and decommission of a Mac runner

1. Confirm no active job (`busy=false` and no runner log activity).
2. Stop/uninstall the service as owner:

   ```bash
   cd /home/telar-runner/actions-runners/<repository>
   sudo ./svc.sh stop
   sudo ./svc.sh uninstall
   ```

3. Remove the runner registration in GitHub repository **Settings → Actions → Runners** only as the owner; verify it disappears from the API listing. Never remove another operator's runner by mistake.
4. Remove runner directory/VM only with explicit owner approval because it is destructive and contains `.credentials`; never delete backups or shared data as part of decommission without separate approval.
5. Routing rollback/changes only through reviewed PRs; do not leave workflows routed to a deleted runner unless intentionally queued.

## 21. Evidence record template (fill after execution, never include secrets)

| Field | Value to record |
| --- | --- |
| Date/time (local + UTC) | |
| Operator/owner identity and approval reference | |
| Mac model, macOS version, `uname -m`, CPU/AVX info | |
| RAM, free disk, power/thermal state | |
| UTM version, VM name/UUID, snapshots/state | |
| Ubuntu release/kernel/arch, systemd, time sync | |
| Runner name / repository / runner ID | |
| Labels reported by GitHub (full list) | |
| Runner version + checksum/signature verified | |
| Service manager and state; boot behavior tested? | |
| Toolchain check output summary (`--profile`) | |
| Smoke run ID / job ID / head SHA / runner shown in job log | |
| Step conclusions and queue observation | |
| Screenshot/log locations (secret-free) | |
| Issue #286 status and remaining blockers | |

## 22. Open items, owner actions and unverified claims

- **Historical note:** the 2026-12-23 mission did not access the Mac. On 2026-12-24, the existing Intel Mac/UTM host was inspected and the canonical VM's HPET setting was enabled; see §23.
- **Issue #286:** remains open for sustained post-HPET clocksource observation and a fresh post-job idle baseline. The runner is now online and its narrow Rootless Actions smoke passed.
- **Hardware/architecture:** this host is verified as Intel x86_64 MacBookPro11,2, macOS Big Sur 11.7.11, 16 GB RAM, UTM 4.7.5. This evidence does not imply Apple Silicon arm64 parity.
- **Toolchain and full quality/browser jobs:** Rootless Docker Engine 29.1.3, Compose 2.40.3, and the experimental MySQL 8.4.13 container path are verified only for the narrow smoke in §23. PHP extensions, Node/Composer parity, Playwright, full Laravel quality gates and parallel-job isolation remain unverified.
- **Cold boot and sleep behavior:** not tested; requires owner-approved reboot and post-boot evidence. OpenCode cold-boot proof is a separate unverified item in the final report.
- **Owner decisions:** approve/activate Dual Workstation policy in the Policy Register; resolve hosted billing/PR migration state; decide Mac/VMs/runner reuse; approve any credential/security/package actions.
- **iPhone/OpenCode path:** separate from runner parity; four-state record is in the final report (only Server Running recorded; Network Reachable, Authentication Successful and iPhone Connection Verified remain NOT VERIFIED).


## 23. Verified canonical Mac/UTM state and Rootless Actions smoke — 2026-12-24

This section supersedes earlier **NOT EXECUTED / NOT VERIFIED** statements only for the exact items listed below. The dual-workstation standard and this runbook remain proposed; this evidence does not approve full Mac failover or general workflow routing.

### Host and canonical VM

- Host: Intel MacBookPro11,2, x86_64, macOS Big Sur 11.7.11, 16 GB RAM.
- UTM: 4.7.5.
- Canonical VM: `Telar-Private_CI`, UUID `6C3BA266-006F-4B42-83DC-1971C73E2E60`, Ubuntu 26.04.1 LTS.
- UTM config persists `QEMU.MachinePropertyOverride=hpet=on`; live QEMU process confirms `-machine q35,hpet=on,vmport=off,i8042=off`, `-cpu Haswell`, 8 vCPU, 4096 MiB, and HVF acceleration.
- The canonical VM bundle path and UUID remained unchanged; the existing qcow2 disk was not replaced. The earlier isolated TSC clone was not substituted for the operational VM.

### Guest clocksource evidence

- Kernel: `7.0.0-48-generic`.
- Boot log: `tsc: using HPET reference calibration`; `tsc: Detected 2194.986 MHz processor`.
- HPET registered at `0xfed00000`, 64-bit 100 MHz counter, three comparators.
- `current_clocksource=tsc-early`; available: `tsc-early hpet acpi_pm`.
- The captured boot log contained no `Marking TSC unstable` event.
- This resolves the prior TSC frequency-calibration failure for the current boot. Sustained post-HPET stability and a fresh post-job idle Listener baseline remain open; do not describe long-term clock reliability as proven.

### Runner and Rootless Docker

- Runner: `telar-private-ci-otragh`, ID `21`, version `2.339.1`, repository-scoped to `telar-lab/otragh`; connected to GitHub and listening for jobs.
- Runner service: `actions.runner.telar-lab-otragh.telar-private-ci-otragh.service`.
- Dedicated account: `github-runner`, not a member of the `docker` group, no sudo.
- Rootless Docker Engine 29.1.3; Compose 2.40.3.
- Rootless socket: `unix:///run/user/1001/docker.sock`; Docker data root: `/home/github-runner/.local/share/docker`; security options include `name=rootless`.
- Rootful `/var/run/docker.sock` remains inaccessible to the runner by design. Do not grant group membership or alter the rootful daemon.

### Exact GitHub Actions evidence

- Otragh run [#51594451736](https://github.com/telar-lab/otragh/actions/runs/51594451736) — **SUCCESS**.
- Exact commit: `1b4d6f71ec926df5314e4db6ba3f96c1dc70245b`; branch `ops/rootless-docker-smoke-2026-12-24`.
- Job: `159467547613`; runner ID `21`; `telar-private-ci-otragh`; host `telar-private-ci`.
- The job confirmed `XDG_RUNTIME_DIR=/run/user/1001` and `DOCKER_HOST=unix:///run/user/1001/docker.sock`, inspected the exact preloaded image ID `sha256:4bb61ff7682c9b6a86010bc2a724ddf13ae50dfa8a3d9ae54c9fa71301bf336c`, and used no sudo or Docker-group membership.
- MySQL 8.4.13 became ready in approximately 80 seconds; SQL returned `8.4.13` and `2`; loopback TCP mapping was reachable; datadir used tmpfs `rw,size=1500m`; Docker reported `Mounts=[]`; cleanup passed.
- The job had `contents: read` permissions only and performed no migration, deployment, secret-bearing operation, staging or production action. The temporary test password was generated inside the job and not logged.

### Scope boundary and remaining gates

- **PASS:** one trusted GitHub Actions job using Rootless Docker and the experimental MySQL image on the exact Mac/UTM runner.
- **NOT VERIFIED:** full Otragh backend/frontend/Laravel quality workflow parity, parallel-job isolation, Playwright/browser jobs, release suitability, and long-term UTM/TSC stability.
- Keep Otragh Quality pinned to the verified MSI runner; PR #298 remains draft. Keep native-MySQL quality PR #290 inactive while Issue #286 is open.
- No workflow routing, runner labels, registration, production/staging, host MySQL, rootful Docker, AppArmor, firewall, or credential settings were changed.
- This remaining Mac pilot observation must not block unrelated development on verified runners.


## 24. Completion audit — 2026-12-24

The current cross-repository/workflow audit and ordered acceptance gates are recorded in [Mac / UTM completion audit — 2026-12-24](adoption/2026-12-24-mac-utm-completion-audit.md).

Current classification: **Runner Online / Docker Execution Parity Not Yet Validated**. The narrow Rootless Docker/MySQL Actions job #51594451736 is PASS, but this does not prove service persistence after restart/reboot, full Otragh Quality parity, OpenCode cold-start, or the iPhone end-to-end route.

The audit inspected all seven active Otragh workflow files on main and identified their current capability/security boundaries. In particular, PHP 8.4/Composer/Node 22/Laravel/PHPStan/Pint/npm build/audit and the separate MySQL/InnoDB and browser gates must not be conflated with the successful container smoke. Release/publish, Production promotion, Staging-secret and live-origin workflows remain excluded from the Mac pilot.

Host-local systemd/LaunchAgent state, current runner inventory, the completed 60-minute monitor result, controlled service restart, full reboot, and physical iPhone reachability remain NOT VERIFIED until fresh evidence is captured on the actual hosts. No reboot, runner permission change, Rootful Docker change, merge, release, deploy, Staging or Production action is authorized by this audit.


## 25. Live host snapshot and workflow-routing correction — 2026-12-24

A read-only host diagnostic confirmed the canonical UTM VM, HPET configuration, MCP listener, reverse SSH tunnel listener, active Ubuntu Runner service, and active OpenCode service. At the snapshot, the Runner was processing a full Otragh Quality job on Mac runner ID 21 due to a regression in PR #298: the workflow used generic labels `[self-hosted, Linux, X64, otragh]` rather than the approved MSI-only label. The PR's stated MSI-only policy did not match its YAML.

The routing regression was corrected on PR #298:
- Quality workflow: commit `81f8542d161d474a19654b9e1f5298cef00c889c`.
- Staging packaging workflow: commit `5405f3f33301de3a50fc2cea078c2271668f087e`.
- Both now require `telar-msi` and share `otragh-msi-runner` concurrency with `cancel-in-progress: false`.

**Owner action required:** cancel stale runs #51596755507 (active on Mac) and #51596872329 (queued) in GitHub Actions. Their jobs were created under the old generic-label YAML and are not retargeted by the corrective commits. Do not restart Mac, UTM, Ubuntu, Runner, Rootless Docker, or tunnel while those jobs are active.

The diagnostic's sudo/socket inspection attempts were not authorized by the SSH account; this does not overturn the earlier successful Rootless Actions smoke #51594451736. Do not grant sudo or Rootful Docker access to `github-runner`. MCP/tunnel processes and listeners were present; the tunnel LaunchAgent's last historical exit code 255 should be treated as a historical warning, not a current outage, while its SSH process and remote listener remain alive.

The short clocksource samples still showed `tsc-early`, but sustained post-HPET stability and a fresh post-job idle Listener baseline remain unverified. Full Otragh Quality parity on Mac is not approved.


## 26. Follow-up after owner cancelled stale runs — 2026-12-24

Owner confirmed the two stale runs were cancelled. GitHub now reports #51596872329 as `cancelled`; #51596755507 is no longer active and ended `failure`. The latter is not a validation result for the corrected workflow. Corrected-head push run #51603745031 remains `pending` with no job/runner assignment visible; no PASS is claimed. Older Composer security-remediation run #51546509483 remains queued but has explicit `telar-msi` labels and cannot run on the Mac pilot.

No Quality job was active on Mac at this follow-up snapshot. Keep the pilot available for the next approved evidence step; do not rerun full Quality or Staging packaging on Mac. Before starting any new clocksource monitor, inspect the existing monitor process, exact script, log timestamps, and final output to avoid duplicate monitoring.


## 27. Clocksource observation and post-job snapshot — 2026-12-24

The existing append-only `~/clocksource-monitor/monitor.log` was inspected without starting a duplicate monitor. It contains 85 timestamped samples from 13:15:22Z to 14:40:34Z (85.2 minutes). All inspected samples report `tsc-early`; the warning scan found no TSC instability or clocksource-switch warning.

The intervals range from 60s to 84s, with exactly one 84-second gap (between samples 63 and 64). Record this as **PARTIAL PASS: 85.2-minute sustained observation with one sampling gap and no warning found**, not as a strict uninterrupted cadence test or long-term guarantee. `initial.log` and `final.log` are overwritten by each monitor invocation while `monitor.log` is append-only; their timestamps (13:17:21Z and 14:17:51Z respectively) do not establish one canonical run boundary for all 85 samples.

At 14:40:34Z, the process check showed no Runner.Worker, npm or tsc process (only the diagnostic SSH/Python command matched). This is a candidate post-job idle process snapshot, not yet the complete idle Listener baseline: Runner.Listener, systemd NRestarts, load, clocksource and GitHub online/idle state were not captured together.

The earlier full-quality job logs show 397 PHPUnit tests passed (2,392 assertions) and MySQL 8.4.13/InnoDB started, but the job failed at backend release package smoke because `rsync` was missing. These attempts used the earlier generic-label routing regression and are not validation of corrected PR #298 head or an approved Mac Quality PASS.

No host configuration or permissions were changed. Do not install packages or alter Runner/Docker settings as part of this evidence capture. Next, obtain one read-only simultaneous idle baseline after confirming no queued/running job is assigned to the Mac runner.
