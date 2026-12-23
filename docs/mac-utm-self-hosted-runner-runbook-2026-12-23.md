# Mac / UTM self-hosted runner runbook — 2026-12-23

Status: **documentation-only (NOT executed on Mac).** This runbook is written for the owner or an operator physically at the Mac. In this mission the Mac was not connected to, no command was run on it, nothing was installed on it and no Mac configuration was read or changed. Every step below is a procedure to be performed later by an authorized person, with evidence recorded after each step. It does not claim that any Mac/UTM item is already working.

Related records:

- [MSI WSL2 CI runner operations runbook](msi-wsl-ci-runner-operations-2026-12-21.md)
- [Final infrastructure acceptance report](TELAR-INFRASTRUCTURE-FINAL-ACCEPTANCE-REPORT-2026-12-21.md)
- `docs/operations/SELF_HOSTED_CI_RUNNER_FA.md` — company-wide self-hosted runner policy (maintained separately)
- [GitHub usage and CI cost control](30-github-usage-and-ci-cost-control.md)

## 1. Purpose, scope and boundaries

Goal: bring the Mac into service as the second private Linux CI host under UTM, so that the Mac and MSI can stand in for each other using common runner labels and queue jobs when both devices are off. This is failover/parity for private, trusted repositories only. It is not a cloud CI design and it does not authorize a hosted runner.

Non-negotiable controls:

- All CI execution stays on company hardware: MSI WSL2 and Mac UTM. No GitHub-hosted runners, no cloud build agents, no paid compute, no new paid service or subscription. UTM must be used in its free tier; do not buy UTM Pro or any add-on for this purpose.
- Never push directly to a default/protected branch. Runner installation, labels and workflow routing changes go through a branch and PR with owner review. Do not merge, approve or close PRs as an agent.
- Repository-scoped runners only: one runner registration per repository, never an organization-level runner. Use only trusted private-repository code. No public fork, unreviewed external PR, deployment, release, Production promotion, migration, secret-bearing ad-hoc job or customer-data export on this runner without a separate exact owner approval.
- Never copy a runner's `.credentials`, `.credentials_rsaparams`, `.runner` or `_work` directory from the MSI backup to the Mac. Two machines must never share one runner identity; copy only non-secret documentation and scripts. A fresh registration token from GitHub is required for each repository runner on the Mac.
- Never commit, paste in chat/Issues/PRs or store in this repository: runner tokens, passwords, private keys, pairing links, QR codes, tunnel URLs/routes, `.credentials` contents or shell histories containing secrets.
- Do not include MSI-specific labels (`msi`, `telar-msi`) on Mac runners. Do not include Mac-only labels (`mac`, `mac-utm`) in workflows that are supposed to fail over. Device-specific pins are allowed only for jobs that deliberately stay on one device.
- Do not change or interrupt the existing Mac runner `telar-private-ci-otragh` (repository `telar-lab/otragh`) until its current state, labels, service manager and registration are inspected by the owner/operator and evidence is recorded. It was last observed offline with labels `self-hosted`, `Linux`, `X64`, `otragh`.
- No reboot/logoff of the Mac, no deletion of VMs/snapshots, no firewall/security downgrade and no account/credential change is authorized by this document. Those need explicit owner approval at the time they are performed.

## 2. Target architecture and label contract

| Layer | Target |
| --- | --- |
| Hypervisor | UTM (free) on macOS with one persistent Ubuntu VM for CI |
| Guest OS | Ubuntu 26.04 LTS or the closest LTS the owner approves; record exact release and kernel |
| Guest user | Dedicated non-admin-from-Windows Linux account `telar-runner` for listeners |
| Runner scope | One repository-scoped runner per repository, for example `telar-mac-otragh`, `telar-mac-engineering-system`, `telar-mac-hossein-mahdavi-services`, `telar-mac-sania-elevator-platform` |
| Common labels | `self-hosted`, `linux-ci`, `<repository-name>` |
| Optional device label | `mac` (informational; never required by shared workflows) |
| Existing MSI labels | Keep `self-hosted`, `linux-ci`, `<repository-name>`; MSI additionally keeps `Linux`, `X64`, `msi`, and Otragh keeps `telar-msi` for jobs still pinned to MSI |
| Shared workflow routing | `runs-on: [self-hosted, linux-ci, <repository-name>]` — no `msi`, no `mac`, no `X64` in the shared route |
| Queue behavior | If both devices are off or runners are offline, GitHub Actions leaves the job queued; it must not fall back to a hosted runner |

Architecture note: do not assume the Mac CPU architecture. On Apple Silicon the runner binary and VM are `arm64`; on Intel they are `x64`. Use `uname -m` to choose the runner package and never label an arm64 guest `X64`. Common workflows that use only `self-hosted`, `linux-ci` and the repository name can be picked up by either architecture, but any job whose dependency binary is architecture-specific (native npm modules, browser binaries, database images, toolchain archives) must be verified on that architecture before it is advertised as failover-capable. If architecture parity cannot be verified, keep that job pinned to the verified device instead of pretending it can fail over.

## 3. Prerequisites on the Mac (owner performs locally)

1. Confirm the Mac model, macOS version, CPU architecture, RAM, free disk, power/thermals and whether a UTM Ubuntu VM and/or an existing runner already exists. Record the output without secrets:

   ```bash
   sw_vers
   uname -m
   sysctl -n hw.memsize
   df -h /
   system_profiler SPHardwareDataType | sed -n '1,20p'
   ```

2. Confirm UTM is installed from the official source and at a version written into the evidence record. Do not buy Pro. If a CI VM already exists, inspect it and record its name, state, snapshots and disk use before creating anything; do not overwrite or clone over it.
3. Reserve capacity: at least 4 vCPU and 8 GB RAM for the VM if the Mac has enough RAM (on a 16 GB Mac, do not give the VM more than about half the physical RAM), and at least 80 GB free disk for the VM plus Ubuntu, Docker images and Node/PHP caches. Keep at least 20 percent free space on the host. If the Mac has 8 GB RAM, run CI only when no heavy local work is active and expect one heavy job at a time.
4. On the Mac, prevent sleep while the VM should serve CI (for example Energy settings or a documented `caffeinate` policy) and keep the Mac on mains power. Decide explicitly with the owner whether macOS auto-login is acceptable for UTM launch at boot; never enable auto-login or weaken FileVault merely to make CI start. If the Mac is asleep or logged out and the VM is off, jobs must queue — that is expected behavior, not a reason to add a hosted fallback.

## 4. Create the Ubuntu VM in UTM (GUI)

1. In UTM choose **Create a New Virtual Machine** → **Virtualize** (not Emulate; Apple Silicon must virtualize arm64 Linux; Intel virtualizes x64).
2. Select **Linux**, then choose the official Ubuntu 26.04 LTS Server ISO (or the owner-approved LTS). Record the ISO filename, source and SHA-256. Do not use a pre-built unknown image.
3. Set memory and CPU per §3. Set the disk to a fixed-size or growing virtual disk of at least 80 GB, stored in the UTM VM bundle. Leave shared directories disabled and do not mount the macOS home directory into the guest.
4. Network: use UTM's default shared/NAT network so the guest has outbound HTTPS to GitHub. Do not add port forwarding, bridged inbound exposure, SSH-from-Internet or any tunnel for the runner. The runner initiates outbound connections; it needs no inbound service.
5. Disable clipboard sharing and directory sharing unless the owner explicitly requires it; these are unnecessary for CI and widen exposure.
6. Install Ubuntu Server with a dedicated account (for example `ciadmin`) using a strong unique password/SSH key held only by the owner, and install OpenSSH only for private local administration if needed. Do not expose SSH to the public network. Apply the latest security updates inside the guest and record the exact versions.

## 5. Guest baseline

Inside the Ubuntu VM, verify time sync and install only the tools required by the workflows being migrated:

```bash
lsb_release -a
uname -a
uname -m
timedatectl
free -h
df -h /
```

Install base packages from the distribution's official repositories: `git`, `curl`, `ca-certificates`, `jq`, `make`, `gcc`, `openssl`, `python3` (and `python3-venv` only if needed). Pin Docker Engine and Compose from Docker's official apt repository, and verify:

```bash
docker --version
docker compose version
systemctl is-active docker
systemctl is-enabled docker
```

Match the MSI CI toolchain only where the workflow gates need it: PHP 8.5 with the required extensions and Composer for Otragh backend gates; Node.js 24.24.0 LTS and npm 11.21.3 from the official archive with SHA-256 verification for frontend gates; Python 3.14 if the docs validators require it. Record exact versions. Do not install MySQL Server natively; Otragh MySQL gates use disposable containers. On a low-RAM Mac VM, adapt MySQL container memory/tmpfs limits carefully and measure before enabling heavy gates; do not delete or skip any test.

Create the runner service account without sudo and add it to the `docker` group only if container jobs will run on the Mac:

```bash
sudo useradd --create-home --shell /bin/bash telar-runner
sudo passwd -l telar-runner
sudo usermod -aG docker telar-runner
id telar-runner
```

Docker-group membership is privileged inside the VM (equivalent to root there). Because of that, only trusted private-repository code may run on this runner, and the VM must contain no personal accounts, no synced folders, no cloud credentials, no browser profiles and no customer data. Keep the VM single-purpose.

Enable a host firewall inside the guest only if it does not block outbound GitHub/Docker traffic (for example `ufw default deny incoming`, `ufw default allow outgoing`, `ufw enable`). Do not open inbound ports.

## 6. Register repository-scoped runners (owner, with fresh tokens)

For each repository to be served, obtain a fresh runner registration token from GitHub repository **Settings → Actions → Runners → New self-hosted runner** using the owner's account or an approved `gh` command. Never put the token in this repository, a shell startup file, a screenshot or chat. Download the runner package matching the guest architecture (`linux-arm64` or `linux-x64`) and the pinned GitHub Actions runner version (`2.339.1` was verified on MSI and the existing Mac runner; use the same version unless a reviewed reason requires an update). Verify the published checksum/signature before extracting it under `/home/telar-runner/actions-runners/<repository>` and run the configuration as `telar-runner`, for example:

```bash
mkdir -p /home/telar-runner/actions-runners/otragh
# extract the verified runner archive here as telar-runner
cd /home/telar-runner/actions-runners/otragh
./config.sh \
  --url https://github.com/telar-lab/otragh \
  --token "$RUNNER_TOKEN" \
  --name telar-mac-otragh \
  --work _work \
  --labels self-hosted,linux-ci,otragh,mac \
  --unattended \
  --replace
sudo ./svc.sh install telar-runner
sudo ./svc.sh start
```

Notes:

- `RUNNER_TOKEN` is a short-lived, single-use registration token; unset it after configuration and do not store it in history. The long-lived runner credentials created under the runner directory must stay mode `600`, owned by `telar-runner`, and never leave the Mac.
- Do not pass `X64` or `Linux` manually if the runner automatically adds them and they would misrepresent an arm64 host. Keep automatic labels that are true for the host; the common workflow route uses only `self-hosted`, `linux-ci` and the repository name.
- `--replace` replaces an existing runner with the same name; do not use it on the existing `telar-private-ci-otragh` unless the owner explicitly decides to replace that registration. Prefer a distinct new runner name first, verify it, then decide the old runner's fate separately.
- Repeat for each repository, but only for repositories whose workflows have been reviewed for Mac execution. Installing a runner is authorization for no job by itself; the workflow route and labels must also match.
- If the pre-existing `telar-private-ci-otragh` already works and is to be reused for Otragh, inspect its labels in GitHub and add `linux-ci` (and optionally `mac`) through GitHub runner settings or a reviewed reconfiguration. Adding `linux-ci` changes which jobs GitHub may send to it immediately; confirm the owner wants that BEFORE adding the label. Keep `telar-msi` off it.

## 7. Verification after registration (record evidence, no secrets)

On the Mac guest:

```bash
id telar-runner
sudo systemctl status "actions.runner.telar-lab-otragh.telar-mac-otragh.service" --no-pager
sudo journalctl -u "actions.runner.telar-lab-otragh.telar-mac-otragh.service" -n 50 --no-pager
ls -l /home/telar-runner/actions-runners/otragh/.credentials
```

On either machine with an approved `gh` login, query the repository runner list and record exact name, labels, status, busy and ID:

```bash
gh api repos/telar-lab/otragh/actions/runners \
  --jq '.runners[] | {id,name,status,busy,labels:[.labels[].name]}'
```

Evidence required before any failover claim:

1. Runner appears `online`, `busy=false`, with the expected labels.
2. A smoke workflow with `runs-on: [self-hosted, linux-ci, otragh]` is dispatched (or pushed on a trusted feature branch) and completes **SUCCESS** on the Mac runner. Record workflow run ID, job ID, exact head SHA, runner name, start/end UTC and every step conclusion.
3. A job that is conditionally routed shows the intended runner; verify a queued job when the Mac VM is powered off remains queued and does not run on hosted infrastructure.
4. Repeat at least one docs/validator job on `engineering-system`, `hossein-mahdavi-services` and `sania-elevator-platform` only after those repository runners exist and their workflows are reviewed. Do not claim all-repository Mac readiness from one smoke test.

## 8. Failover: switching workflows to common labels

Today MSI runners carry the shared labels, but most workflows outside the smoke/docs migrations still use hosted `ubuntu-latest`/`ubuntu-24.04` or MSI-pinned labels. Hosted runners are blocked for this account by GitHub billing/spending-limit and are not an acceptable destination under company policy. The safe sequence is:

1. Finish Mac verification for a specific workflow (toolchain, architecture, secrets, runtime timeouts, tests). Keep the workflow on its current known-good route until evidence exists.
2. In a reviewed branch/PR, change only that workflow's `runs-on` to `[self-hosted, linux-ci, <repository-name>]` (or the YAML equivalent list). Do not add `msi` or `mac`; do not remove concurrency groups; do not weaken tests or gates.
3. Keep secret-bearing, deployment and release workflows restricted to trusted refs (trusted repository branches only) before routing them to any self-hosted machine. Never allow pull-request code from an untrusted source to execute on a runner that holds secrets or Docker privileges.
4. For MySQL/backend gates, adapt and test the tmpfs/health settings on the Mac VM (do not blindly reuse MSI's 1500 MB tmpfs if the Mac VM has less RAM); ensure the job still runs the same tests and finishes within timeout. If Mac capacity is inadequate, leave that heavy workflow pinned to MSI and document the limitation rather than weakening the gate.
5. After the PR is approved and the workflow runs on the Mac with captured evidence, the owner may remove `msi`/`telar-msi` pins from workflows that have proven parity. Never remove the pins first and hope the Mac works.
6. Rollback for a routing PR: revert the routing commit (or re-add the previous label pin) through a new PR; do not force-push shared branches.

Concurrency policy across the two hosts: one heavy job at a time on the MSI host remains mandatory (6 vCPU, 3.8 GiB RAM, HDD). On the Mac VM, start with the same one-heavy-job limit per host. The repositories do not share a GitHub concurrency queue, so before dispatching heavy jobs confirm both devices' runner states; on MSI the advisory `/home/telar-runner/ci-heavy.lock` mechanism exists but is not enabled in workflows. If both hosts are online, a common-label job may land on either idle runner; this is the intended failover behavior and must be tested, not assumed. If both devices are off, GitHub queues the job; do not add a hosted fallback.

## 9. Hardening and operational cautions

- Keep UTM and macOS updated by the owner. Use FileVault; do not store the runner account password in scripts. SSH keys, if used, are owner-held and never committed.
- Keep the VM free of iCloud Drive, Photos, Messages, personal Git credentials and synced Desktop/Documents. Do not mount the host home directory or enable guest clipboard sharing.
- Back up only non-secret VM configuration to approved restricted storage; a full VM backup contains runner credentials and must be treated as restricted local backup (like the MSI WSL archive). Do not upload backups.
- Snapshots are for controlled upgrades only and must not be treated as a way to clone a runner identity. Before cloning or restoring a VM, remove runner credentials and registrations per §10; otherwise duplicate runners can conflict.
- If the Mac is asleep, off, or the VM is paused, runners go offline and jobs queue. That is acceptable failover behavior; do not route CI to hosted runners to avoid a queue.
- On Apple Silicon, check Docker images (multi-arch or arm64), Node native modules, Playwright browsers and PHP extensions for architecture compatibility. If a job is x64-only, leave it pinned to MSI or provide an explicitly approved emulated/alternate path; do not silently mark it cross-architecture.
- Do not install UTM Pro, paid CI, cloud tunnels or third-party remote-access tools for this purpose without explicit owner approval. No inbound network exposure is required for GitHub Actions runners.

## 10. Decommission / rollback of a Mac runner

1. Drain first: confirm no active job is running on the runner (`busy=false` and no job log activity).
2. Stop and remove the service as the owner:

   ```bash
   cd /home/telar-runner/actions-runners/<repository>
   sudo ./svc.sh stop
   sudo ./svc.sh uninstall
   ```

3. Remove the runner registration in GitHub repository **Settings → Actions → Runners** (owner action; do not delete another operator's runner by mistake). Verify it disappears from the API listing.
4. Remove the runner directory containing `.credentials` and `/home/telar-runner/actions-runners/<repository>/_work` only after confirming no needed logs remain, or remove the whole UTM VM if the owner approves. This is destructive and requires explicit owner approval.
5. Remove labels from workflows/runners only through reviewed PRs; do not leave workflows routed to a deleted runner unless jobs are intentionally queued.

## 11. Open items and what is not verified

- **Mac was not accessed in this mission:** no SSH, no Screen Sharing, no terminal, no remote command, no install and no config change. This runbook is an executable plan, not evidence of completion.
- **Existing Mac runner:** the previously verified `telar-private-ci-otragh` (Otragh-scoped, runner ID 21, Linux x64, labels `self-hosted`, `Linux`, `X64`, `otragh`) was offline at the last MSI-side check. Its current status, UTM VM stability and whether it should be reused or replaced were not re-checked and remain owner work.
- **Common-label migration is incomplete:** engineering-system PR #44, Hossein docs PR #61 and Sania smoke PR #6 demonstrate self-hosted docs/smoke routing, but most Otragh and Dama workflows and other repositories still point at hosted runners that are currently billing-blocked. Each migration needs its own reviewed change and exact-SHA run before being called ready.
- **Cold boot/headless behavior on Mac** (UTM launch without interactive login, sleep prevention, launchd/UTM startup) must be configured and proven by the owner with recorded evidence; no Mac reboot or login test was performed here.
- **iPhone/OpenCode path is separate** from runner parity; see the final report for the four-state connectivity record.

## 12. Evidence record template (fill after execution, never include secrets)

| Field | Value to record |
| --- | --- |
| Date/time (local + UTC) | |
| Mac model, macOS, `uname -m` | |
| UTM version and VM name/UUID | |
| Ubuntu/kernel/arch | |
| Runner name / repository / runner ID | |
| Labels reported by GitHub | |
| Runner version and checksum verified | |
| Service manager and state | |
| Smoke run ID / job ID / head SHA | |
| Runner displayed in job log | |
| Step conclusions | |
| Screenshot/log locations (secret-free) | |
| Operator/owner approval reference | |
