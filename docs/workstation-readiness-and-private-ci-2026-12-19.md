# Workstation Readiness and Private CI Checkpoint — 2026-12-19

> **Live update — 2026-12-21:** The 2026-12-19 sections below are preserved as the historical baseline. The verified MSI multi-repository runner state, autostart, isolation and remaining Mac/mobile items are recorded in the **2026-12-21 live verification** section at the end of this document. Statements below such as "No MSI runner has been installed or registered" are superseded by that dated update.

## Purpose

Record the verified state of the existing Mac-hosted private GitHub Actions runner and prepare the next work session to complete the MSI Windows/WSL development workstation. Product implementation should continue in each project's dedicated conversation; this document is an infrastructure handoff, not a product-development gate.

## Mac private runner — verified

| Control | Observed state |
| --- | --- |
| Runner | `telar-private-ci-otragh` |
| Repository scope | `telar-lab/otragh` only |
| Runner ID | `21` |
| Version | `2.339.1` |
| Platform | Linux x64 |
| Labels | `self-hosted`, `Linux`, `X64`, `otragh` |
| GitHub state | `online`, `busy=false` |
| systemd | Enabled; service active/running |
| Listener | Connected to GitHub; `Listening for Jobs` |
| Prior smoke tests | Two `Verify private runner` jobs succeeded |

The existing runner is operational. Do not reinstall, re-register, or broaden its repository scope as part of routine setup.

### Runner security boundary

- Keep this runner repository-scoped to Otragh until a separate security review approves any change.
- Use only for trusted, controlled validation jobs.
- Never route fork/untrusted PR code, secrets-bearing jobs, deployments, migrations, or Production operations to it.
- Keep deployment and Production workflows on their separately controlled execution path.
- A short successful smoke test proves connectivity and basic job execution, not long-term host stability. Continue monitoring the previously observed host/runtime anomaly separately.

## GitHub Actions — open diagnostic

Two recent `Frontend CI and cPanel release` runs on Otragh `main` were reported as failed on 2026-12-18. The failed-step logs have not yet been retrieved in this checkpoint, so root cause is unknown.

Next:
1. Retrieve the latest failed run's failed-step logs.
2. Determine whether failure happened before job steps (runner allocation/startup) or inside a workflow step.
3. Make only a scoped correction supported by evidence.
4. Re-run a validation-only workflow and record exact run ID, head SHA, jobs, steps, and conclusion.

Do not run cPanel publish/deploy, Production promotion, destructive migrations, or production mutations while diagnosing CI. The private runner smoke test is verified; the complete Otragh workflow matrix and other repositories are not yet certified complete.

## MSI Windows / WSL — current evidence

Previously observed:
- Windows 10 Enterprise 22H2; WSL2 installed.
- WSL package upgraded to 3.0.5.
- Ubuntu is installed as the default WSL2 distribution; its `ext4.vhdx` exists.
- Ubuntu provisioning reached the prompt to create a default Unix user. Intended username: `ciadmin`.
- Provisioning completion and the resulting Linux identity have not yet been confirmed with `whoami` and `id`.
- Windows-side Git, Node.js/npm, and GitHub CLI are installed.
- Windows GitHub CLI had an authenticated `telar-lab` HTTPS session. WSL authentication is independent and must be checked separately.
- MSI hardware has 8 GB RAM; avoid installing heavy services such as Docker/MySQL without a demonstrated project requirement.

No password, token, private key, credential file, or secret value belongs in this report.

## Next-session execution checklist — MSI

### 1. Confirm WSL provisioning

Run inside Ubuntu:

```bash
whoami
id
uname -a
cat /etc/os-release
df -h /
free -h
nproc
```

Expected username: `ciadmin`. If provisioning is still incomplete, finish the existing Ubuntu setup; do not reinstall or unregister the distribution.

### 2. Establish Linux-side Git and GitHub access

- Inspect `git --version`, `git config --show-origin --list` (redact any credential-bearing values before sharing output).
- Set the correct Git author identity if missing.
- Verify GitHub CLI exists in WSL and authenticate independently.
- Verify GitHub access from WSL using the chosen SSH or HTTPS method.
- Never paste tokens, passwords, private keys, or credential contents into chat.

### 3. Establish a safe Linux workspace

- Use `~/workspace` for active repositories.
- Keep active Git worktrees on the Linux filesystem rather than Windows-mounted `/mnt/c` or `/mnt/d`.
- Do not let Windows and WSL mutate the same checkout simultaneously.
- Before any fetch/pull/checkout/merge, inspect current branch, remotes, dirty state, and ahead/behind status. Preserve existing work.

### 4. Install project-specific toolchains from evidence

Inventory repository manifests and lockfiles first. Then install only the required tools and compatible versions, for example Node.js, PHP/Composer, Python, and database clients as the manifests demand. Do not install MySQL Server, Docker, or unrelated global tooling speculatively.

### 5. Verify development capability

For each intended repository:
- Confirm dependency installation is consistent with its lockfile.
- Run safe version checks, lint/typecheck, unit tests, and build commands where supported.
- Record actual pass/fail/not-run results and exact versions.
- Do not run deployment, publishing, Production promotion, destructive migrations, or real database mutations.

### 6. Preserve parity between devices

MacBook and MSI must both remain full development workstations. Do not reserve an exclusive class of development work for either device. The Mac VM runner is an execution resource for controlled CI, not a replacement for local development on either machine.

## Definition of done

- [ ] Existing Ubuntu WSL provisioning confirmed; expected `ciadmin` user verified.
- [ ] Git and GitHub CLI verified independently inside WSL.
- [ ] GitHub authentication/access verified without exposing credentials.
- [ ] SSH or HTTPS Git transport tested from WSL.
- [ ] Linux-native workspace established.
- [ ] Repository manifests/lockfiles inventoried before toolchain installation.
- [ ] Required runtimes/toolchains installed with versions recorded.
- [ ] Safe local quality commands executed and evidence recorded per repository.
- [ ] No credential leakage, repository data loss, or unintended deployment/Production action.
- [ ] Final MSI setup and troubleshooting notes synchronized to Notion and the relevant repository documentation.

## Closeout decision

The existing Mac private Otragh runner is online and does not require reinstallation. The remaining work is to diagnose the failed Frontend workflow from its logs and complete the MSI WSL workstation checklist. Product development can proceed now in the dedicated project chats; this infrastructure work should not block it.

## 2026-12-21 live verification — MSI multi-repository runners, autostart and isolation

All times in this section are local MSI time (UTC+03:30) unless marked UTC. This section supersedes the 2026-12-19 MSI statements above. No credential, token, private key or secret value is included in this record.

### Owner direction recorded

In the 2026-12-21 conversation the Company Owner approved the proposed next steps and instructed the agent to complete initial setup so that MSI and Mac can run development and CI work for all current and future repositories, start their runner/development services without manual Windows/macOS login, and support assistant/agent continuity from mobile. This is an instruction record in the task conversation, not a cryptographic signature. It does not authorize Production deployment, promotion, publication, spending, or merging policy changes without the separate approvals required by the accepted Engineering System policies.

### MSI runner inventory — verified online at 13:28 and again at 13:32 local

| Repository (runner scope only) | Runner ID | Runner name | GitHub state | Labels |
| --- | ---: | --- | --- | --- |
| `telar-lab/otragh` | 22 | `msi-wsl-otragh` | online, busy=false | `self-hosted`, `Linux`, `X64`, `otragh`, `telar-msi`, `linux-ci`, `msi` |
| `telar-lab/engineering-system` | 21 | `msi-wsl-engineering-system` | online, busy=false | `self-hosted`, `Linux`, `X64`, `linux-ci`, `msi`, `engineering-system` |
| `telar-lab/hossein-mahdavi-services` | 21 | `msi-wsl-hossein-mahdavi-services` | online, busy=false | `self-hosted`, `Linux`, `X64`, `linux-ci`, `msi`, `hossein-mahdavi-services` |
| `telar-lab/sania-elevator-platform` | 2 | `msi-wsl-sania-elevator-platform` | online, busy=false | `self-hosted`, `Linux`, `X64`, `linux-ci`, `msi`, `sania-elevator-platform` |

Each MSI runner is repository-scoped to the single repository shown; no organization-level or cross-repository registration was performed. The existing Mac UTM runner `telar-private-ci-otragh` (ID 21) remained repository-scoped to `telar-lab/otragh` with labels `self-hosted`, `Linux`, `X64`, `otragh` and was offline at the time of these checks. Because the Mac runner has `otragh` but not `telar-msi` or `linux-ci`, current `otragh` workflows that require `telar-msi` can run only on MSI until labels/workflows are aligned through reviewed PRs.

### Service and account controls

- Each MSI runner runs as the dedicated Linux account `telar-runner` (uid 1001); `sudo` is not permitted for this account.
- `telar-runner` is a member of the `docker` group because approved workflows use MySQL 8.4 service containers. Docker-group access is privileged inside the WSL VM; therefore only trusted private-repository code may run on these runners.
- All four systemd units are `active` and `enabled`, with drop-in `Restart=always` and `RestartUSec=10s`:
  - `actions.runner.telar-lab-otragh.msi-wsl-otragh.service`
  - `actions.runner.telar-lab-engineering-system.msi-wsl-engineering-system.service`
  - `actions.runner.telar-lab-hossein-mahdavi-services.msi-wsl-hossein-mahdavi-services.service`
  - `actions.runner.telar-lab-sania-elevator-platform.msi-wsl-sania-elevator-platform.service`
- Runner credential files (`.credentials`, `.credentials_rsaparams`, `.runner`) were tightened to mode `600`; `.credentials` was previously mode `644`, protected only by the parent directory. No credential contents were printed or copied into this repository.

### Boot-time autostart without a Windows password

A hidden Windows Scheduled Task was registered and verified:

| Property | Verified value |
| --- | --- |
| Task | `Telar-WSL-Ubuntu-Developer-Autostart` |
| Principal | `DESKTOP-GNMT8VB\Ideal`, `LogonType=S4U`, `RunLevel=Limited` |
| Password storage | None; S4U does not store the account password |
| Trigger | `MSFT_TaskBootTrigger` (at system startup) |
| Action | `C:\Windows\system32\wsl.exe -d Ubuntu --exec /bin/sleep infinity` |
| Settings | Hidden, execution time limit unlimited, restart count 999, restart interval 1 minute, ignores battery restrictions |
| Observed state | `Running`; `LastTaskResult=267009` (running); keepalive `wsl.exe` processes in Windows session 0 |

Validation performed without rebooting Windows: after `wsl --shutdown` at 13:30:46, the Scheduled Task was not running; starting the task at 13:31:01 brought the WSL VM and all runner units back, and all four GitHub runners were online again by 13:32. The previous interactive-logon task and temporary probe tasks were removed. A true cold Windows boot has not been claimed; that verification awaits the next owner-approved reboot.

### WSL isolation and toolchain

The WSL distro was deliberately isolated from Windows files and executables before the autostart validation:

- `/etc/wsl.conf`: `systemd=true`; default user `ciadmin`; `[automount] enabled=false`; `[interop] enabled=false`; `appendWindowsPath=false`. The prior file is preserved at `/home/ciadmin/wsl.conf.before-isolation-2026-12-21` inside WSL.
- Verified after the WSL restart: zero `/mnt/*` drive mounts; `telar-runner` cannot see `C:\Users\Ideal` and cannot invoke `cmd.exe` or `powershell.exe`; Linux `PATH` contains no Windows directories.
- This prevents the runner account from reading or writing Windows user files or the F:/G: media drives through `/mnt/c`, `/mnt/f` or `/mnt/g`, and removes Windows-interop command execution from Linux jobs. The trade-off is that `ciadmin` must use Linux files (`~/workspace`) for development; Windows files can still be moved through explicit owner-controlled mechanisms when needed.
- OS: Ubuntu 26.04.1 LTS, kernel `6.18.58.1-microsoft-standard-WSL2`, 8 vCPU, 3.8 GiB visible RAM with 1.0 GiB swap. Docker `29.1.3` is active and enabled, with cached MySQL 8.4 and podinfo images.
- Present tools: Git `2.53.0`, GitHub CLI `2.108.0` (authenticated in `ciadmin`'s WSL home), PHP `8.5.4`, Composer `2.9.5`, Python `3.14.4`, jq `1.8.1`, make `4.4.1`, gcc `15.2.0`. Linux Node.js is not installed system-wide; workflows that need Node use pinned setup-node actions and download a Linux runtime at job time.
- Host capacity observed at 13:32: WSL root filesystem 8.2 GB used of 1007 GB; Windows C: 27.6 GB free of 132 GB; Windows had about 0.76 GB free physical memory with `vmmem` around 2.2 GB and WSL reporting about 3.0 GiB available. Runner directories total roughly 2.1 GB across four repos because each repository runner currently carries its own runner distribution copy. Avoid unbounded concurrent heavy jobs and monitor host memory, swap and disk before expanding further.

### Remaining work and boundaries

1. **Formal runner security/capacity review and policy record:** Owner direction is recorded above and the operational controls are implemented, but the formal GHU-11/GHU-13 review paperwork (relating to PR #40 and Issue #38) has not been merged into `main`. Treat the MSI runners as a controlled private-repository pilot: trusted code only; no public-fork or unreviewed external PR execution; no secrets in smoke jobs; no deployment, migration, Production promotion or sensitive-data workflows without separate exact approval and review.
2. **Workflow routing is not yet migrated:** Most workflows in `engineering-system`, `hossein-mahdavi-services`, `sania-elevator-platform` and part of `otragh` still target GitHub-hosted `ubuntu-latest`/`ubuntu-24.04`. Routing them to the shared self-hosted labels requires repository PRs, YAML validation, exact-SHA test runs and checks that no gate is weakened. Two `otragh` workflows currently require the MSI-only `telar-msi` label; they need a reviewed label change only when Mac capability is verified.
3. **Mac workstation and UTM/VM issues:** The Mac runner is offline. Once the owner installs this assistant on the Mac and provides access, the next session must inventory macOS, UTM VMs (main vs test clone), Ubuntu resources and the existing runner; fix VM instability/clone conflicts; configure launchd autostart and power settings so services run before/without interactive login while on power; align labels; and record exact run evidence. Nothing on the Mac is claimed as completed here.
4. **Mobile agent continuity:** No mobile access path has been configured or exposed publicly. A secure remote access decision is still needed, for example a private mesh VPN/SSH path (such as Tailscale) to headless assistant/OpenCode sessions on MSI and Mac, or a supported remote UI. No public port, token sharing or account change should be made without the owner's explicit choice.
5. **Reboot-gated verification:** The true at-boot Task Scheduler trigger, pending Windows driver changes and any WSL configuration are verified only after an owner-approved Windows reboot. No reboot was performed in this work.
