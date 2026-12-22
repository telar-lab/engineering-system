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

## 2026-12-21 13:50 local addendum — workflow routing proven on MSI, new security finding fixed, mobile pairing enabled

This addendum supersedes item 4 (mobile access) and updates item 2 (workflow routing) of the preceding section. No new policy approval is implied beyond the owner direction already recorded above. All times are local MSI time (UTC+03:30) unless marked UTC.

### Actual self-hosted job execution on MSI — first verified runs

| Repository | PR / branch | Exact head SHA | Workflow run (UTC) | Runner shown by GitHub | Outcome |
| --- | --- | --- | --- | --- | --- |
| `telar-lab/engineering-system` | PR #44 `ci/docs-quality-self-hosted-2026-12-21` | `263de2620cdad16b6428b677a9ea6d9f11d61419` | 50778109653, 10:14:38–10:15:01 | `msi-wsl-engineering-system` (ID 21) | **SUCCESS**; job `Validate documentation`, labels `self-hosted,linux-ci,engineering-system`; Checkout and `Validate Markdown links and formatting` passed |
| `telar-lab/hossein-mahdavi-services` | PR #61 `ci/docs-quality-self-hosted-2026-12-21` | `e35d75537f75abfa764683a1ab0f494f874befab` (workflow), `4d2edbd5fe4f8b33be56bf5d8f00aee87e7f949f` (final head with registers) | 50778117306, 10:14:39–10:16:41; 50778828916, 10:18:43–10:19:03 | `msi-wsl-hossein-mahdavi-services` (ID 21) | **SUCCESS** on both heads; `Set up Python`, `Test documentation validator`, `Validate repository documentation` and all steps passed |
| `telar-lab/sania-elevator-platform` | PR #6 `ci/self-hosted-runner-smoke-2026-12-21` (new `runner-smoke.yml`) | `967e4f5d73127395b472be057933afe3c6617ed8` (workflow), `d4dada282cb55c2c16377ce3c9ce077282a3ab42` (final head with registers) | 50778375169, 10:16:24–10:16:47; 50778930361, 10:19:18–10:19:35; manual dispatch 50778930801 completed 10:19:54 | `msi-wsl-sania-elevator-platform` (ID 2) | **SUCCESS** on all runs; exact checkout SHA, runner identity/capacity and toolchain checks passed |
| `telar-lab/otragh` | PR #296 `ci/runner-smoke-msi-2026-12-21` (`self-hosted-runner-smoke.yml` update) | `0e886ebd79b701f490778e65710e2b188bc93f57` | 50779829521 (manual dispatch on branch), 10:24:38–10:25:17 | `msi-wsl-otragh` (ID 22) | **SUCCESS**; labels `self-hosted,Linux,X64,otragh,linux-ci`; smoke now accepts both `telar-runner` and `github-runner` accounts while retaining host/checkout checks |

Notes on these changes:
- Engineering System PR #44 changes only `runs-on` in `docs-quality.yml` from `ubuntu-latest` to `[self-hosted, linux-ci, engineering-system]`; permissions, triggers, concurrency, timeout and validation commands are unchanged. Hossein PR #61 does the same for `ubuntu-24.04` -> `[self-hosted, linux-ci, hossein-mahdavi-services]`. PR #44 and PR #61 also update the Hossein `docs/engineering/event-log.md` and `control-register.md` registers on the PR branch.
- Sania PR #6 adds a minimal `runner-smoke.yml` (`contents: read`, 5-minute timeout, no secrets, no application/deploy steps) and records SAN-EVT-023 in `docs/00-governance/event-log.md` and SAN-R-013 in `risk-register.md`.
- Otragh PR #296 updates only the smoke workflow to accept both runner accounts and add the shared `linux-ci` label; it leaves the active quality/remediation workflows on `telar-msi` for now. Its runner-record documentation update is deferred to avoid conflicting with open PR #294, which edits the same runner docs.
- All four PRs remain open/unmerged; `main` default branches were not modified. Merging them requires owner approval. The active `otragh` workflows that require the MSI-only `telar-msi` label were intentionally not changed; the Mac runner `telar-private-ci-otragh` (ID 21) was still offline with labels `self-hosted,Linux,X64,otragh` only. Every one of the four MSI repository runners has now executed at least one post-isolation job successfully.

### Security hardening finding and fix — stale Windows PATH in runner `.path` files

During verification, `/proc/<pid>/environ` for the `Runner.Listener` processes still contained Windows directories (`/mnt/c/...`) in `PATH`, even though `/etc/wsl.conf` disabled automount/interop and no `/mnt/c` mounts existed. Cause: each runner directory contained a `.path` file generated during pre-isolation configuration, and `runsvc.sh` exports it (`.path` was 1322 bytes containing the old Windows PATH). With automount off the entries were inaccessible, but the stale configuration was removed as defense in depth:

- All four `/home/telar-runner/actions-runners/*/.path` files were rewritten to `/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/snap/bin`, owner `telar-runner:telar-runner`, mode `644`.
- Top-level runner configuration search for `/mnt/c` returned no remaining matches after the fix.
- All four runner units were restarted while idle; process environment verification showed all four `Runner.Listener` PIDs have the Linux-only PATH and no `/mnt/c` entries; all four MSI runners returned to `online` / `busy=false`.

### WSL resource tuning and Docker ordering

- `C:\Users\Ideal\.wslconfig` now sets `[wsl2] processors=6`, `swap=2GB` and `[experimental] autoMemoryReclaim=gradual` (supersedes the earlier 8 vCPU / 1.0 GiB swap observation). After `wsl --shutdown` and the hidden autostart task bringing WSL back at 13:40:10, verified inside WSL: `nproc=6`, visible RAM 3.8 GiB, swap 2.0 GiB, 6.18.58.1-microsoft-standard-WSL2, zero `/mnt/*` drive mounts, Docker `29.1.3` active/enabled with containerd active.
- Each runner systemd unit has an override adding `After=docker.service` and `Wants=docker.service` while retaining `Restart=always`, `RestartSec=10`; all four units active/enabled after restart.
- Disk/capacity after the first real runs (10:17 UTC): WSL root filesystem 8.5 GB used of 1007 GB; runner directories 422 MB (engineering-system), 750 MB (hossein-mahdavi-services, including Python toolcache from setup-python), 841 MB (otragh), 422 MB (sania-elevator-platform); Windows C: about 27.0 GB free; Windows had about 1.1 GB free physical RAM. Concurrent heavy jobs on MSI remain constrained by 6 vCPU, 3.8 GiB WSL RAM and HDD-backed storage; avoid unbounded parallelism.

### OpenCode mobile continuity on MSI — configured, not phone-tested

- OpenCode `2.6.6` background service is running on loopback `127.0.0.1:28894` and has `remote=true` with a password-protected OpenTunnel URL (route and password are stored in the user's OpenCode service configuration and are intentionally not reproduced here). An unauthenticated HTTPS request to the tunnel URL returned HTTP 200; no actual phone pairing or authenticated mobile session has been executed yet.
- Desktop helper `C:\Users\Ideal\Desktop\OpenCode-Mobile-Pair.cmd` runs `opencode-cli.exe pair --remote` to print a one-time pairing link/QR valid for 5 minutes for the OpenCode mobile app or mobile browser. Do not share that link publicly.
- A hidden Scheduled Task `Telar-OpenCode-Service-Autostart` was registered with the same `DESKTOP-GNMT8VB\Ideal` principal, `LogonType=S4U`, `RunLevel=Limited`, `AtStartup` trigger, restart count 999, 1-minute restart interval and unlimited execution time. Its wrapper `Documents\OpenCode-Backups\2026-12-21\start-opencode-service.ps1` sets profile paths, calls the installed OpenCode CLI `serve --service`, and exits without starting a duplicate if port 28894 is already listening.
- Probe of the wrapper under the S4U task returned `LastTaskResult=0`, and the actual task registered as `Ready`; it was not started because the interactive session's live service already owns port 28894. True boot-time behavior of this task (service up before interactive login, remote route reachable) awaits an owner-approved reboot. This supersedes item 4 of the previous section for MSI; Mac mobile pairing is not yet configured.

### Remaining work, constraints and Mac handoff

1. **Reboot-gated evidence:** A true cold Windows boot has not been performed. Pending owner approval, the next reboot must confirm: WSL autostart task triggers at boot and runs in session 0; all four runner units and Docker become active; isolation remains enforced; `Telar-OpenCode-Service-Autostart` starts the OpenCode background service without interactive login; pending Windows NVIDIA/Intel driver and power/lid state is verified. If the OpenCode S4U task fails or restarts unexpectedly, inspect its log at `C:\Users\Ideal\.local\state\opencode\autostart-service.log` and the scheduled task result.
2. **Runner security review paperwork:** Owner direction is recorded, but formal GHU-11/GHU-13 expansion review for MSI plus the three additional repos against PR #40 is still not merged to `main`. Keep the scope as trusted private-repository code only; no public forks/unreviewed external PRs, no Production deploy/secrets/database exports on these runners, and no unbounded heavy concurrency. Docker-group access inside WSL equals root in the VM, and the runner root filesystem still contains the runner's repository credentials in `600` files, so this remains a controlled pilot until reviewed.
3. **Otragh and Mac routing:** Mac runner `telar-private-ci-otragh` remains offline and lacks the `linux-ci` label. When access to the Mac is available: inventory macOS/UTM (`sw_vers`, `system_profiler SPHardwareDataType`, `utmctl list`), distinguish the main Ubuntu VM from the test clone, fix clone/resource conflicts, configure headless VM/runner auto-start without interactive login, add shared `linux-ci` plus repo-specific labels to the Mac runner(s), run exact-SHA smoke jobs on both machines, then propose a reviewed PR removing the `telar-msi`-only requirement from the two `otragh` workflows. Do not claim Mac runner parity or Otragh dual-machine execution until those runs exist.
4. **Mobile verification:** From a phone, open the OpenCode app and pair using the one-time QR/link from `OpenCode-Mobile-Pair.cmd`; verify the paired session survives mobile network changes and (after the approved reboot) works without interactive Windows login. On the Mac, install OpenCode/Claude or provide SSH/Tailscale access and pair the same phone only after reviewing the access method.
5. **Mac access needed by the next session:** either (a) this assistant installed and opened on the Mac with an active session/terminal, or (b) a secure remote shell (for example SSH over LAN or Tailscale — no router port forwarding). One-time admin authorization on the Mac will be needed for launchd autostart and `pmset`; credentials should be entered by the owner and never stored in the repository.

## 2026-12-22 addendum — cold boot verified, all three MySQL gates passed on MSI, corrections

This addendum supersedes the "Reboot-gated evidence" items in the 2026-12-21 sections above and closes the MySQL acceptance gap. All times are UTC unless marked local (UTC+03:30).

### Cold boot and autostart — verified on 2026-12-22

| Evidence | Observed value |
| --- | --- |
| Previous shutdown | Windows System event 1074 at 2026-12-21 15:38:14 local (full power-off after a restart at 15:28) |
| Host boot | `Win32_OperatingSystem.LastBootUpTime` = 2026-12-22 12:21:44 local |
| WSL VM start | `uptime -s` inside Ubuntu = 2026-12-22 12:27:16 local (no manual `wsl` start) |
| Scheduled Tasks | both fired at 2026-12-22 12:22:52 local: `Telar-WSL-Ubuntu-Developer-Autostart` = `Running` / `LastTaskResult=267009`; `Telar-OpenCode-Service-Autostart` = `Ready` / `LastTaskResult=0`; both `LogonType=S4U`, hidden |
| Docker / systemd | `docker.service` active + enabled, `containerd` active; all four `actions.runner.*` units `active` + `enabled` |
| Isolation after boot | `/etc/wsl.conf` unchanged (automount off, interop off, `appendWindowsPath=false`); only Windows mount visible is the read-only 9p `drivers` mount; `/mnt/c` exists but has 0 entries; all four `Runner.Listener` PIDs have `PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/snap/bin` |
| Resources after boot | `nproc=6`, 3.8 GiB RAM, 2.0 GiB swap, WSL root `/dev/sdd` 1007 GB |
| GitHub | all four MSI runners `online`; `msi-wsl-otragh` executed a real post-boot job successfully (run `51021473944`, job `157522296083`, started 09:23:56Z, `SUCCESS` 09:32:20Z — details below) |

No manual `wsl`, Docker, runner or task start was performed after this boot. This satisfies the "real restart → login → services come up automatically → runner online → real job after boot" acceptance item for the MSI CI stack.

OpenCode autostart at cold boot is **not** proven by this boot: the S4U task returned `LastTaskResult=0` at 12:22:52, but the listening `opencode-cli.exe serve --service` process (PID 5724, `127.0.0.1:28894`) was started at 12:32:55 in interactive session 1 from the desktop CLI install, and the wrapper log at 12:42:50 records `service already listening on 28894; exiting`. The guard works; whether the S4U task brings up the service before login remains to be verified.

### MySQL acceptance — all three gates passed on the MSI runner

- Workflow run: `telar-lab/otragh` [51021473944](https://github.com/telar-lab/otragh/actions/runs/51021473944) on branch `security/remediate-composer-advisories`, head `cf9f575646c58e37804aef85919e2ff812e142cd`, event `push`, runner `msi-wsl-otragh` on `DESKTOP-GNMT8VB`, conclusion **SUCCESS**, 09:23:51Z–09:32:20Z.
- Job: `Resolve patched Composer dependencies` (ID `157522296083`).

| Step | Time (UTC) | Result |
| --- | --- | --- |
| Initialize containers (MySQL `8.4.13` from `public.ecr.aws/docker/library/mysql:8.4` with tmpfs datadir) | 09:24:09–09:27:27 | SUCCESS, `mysql service is healthy.` |
| Resolve patched dependency graph (`composer update --with-all-dependencies`) | 09:27:39–09:30:09 | SUCCESS; `No security vulnerability advisories found.` |
| Validate lockfile and dependency security | 09:30:09–09:30:16 | SUCCESS |
| Non-MySQL PHPUnit suite (`--exclude-group=mysql`) | 09:30:25–09:30:56 | SUCCESS — 397 passed (2386 assertions), 31.43 s |
| Gate 1 — MySQL/InnoDB idempotency key storage and replay | 09:30:56–09:31:39 | **SUCCESS** — 4 passed (22 assertions), 42.43 s |
| Gate 2 — MySQL/InnoDB payment reservation concurrency | 09:31:39–09:31:55 | **SUCCESS** — 1 passed (9 assertions), 15.35 s |
| Gate 3 — MySQL-backed Admin session cookie persistence | 09:31:55–09:32:01 | **SUCCESS** — 2 passed (14 assertions), 4.92 s |
| Stop containers | 09:32:02–09:32:14 | SUCCESS |

Root cause of the earlier failure and the fix:

- Run `50761977645` (2026-12-21) was cancelled by the workflow's own `timeout-minutes: 45`, not by a WSL power-off (the earlier 08:54Z cancellation was the WSL power-off). The MySQL container was healthy and `composer update`/`composer audit` and the 397-test suite had passed; gate 1 produced no output from 11:19:27Z to 11:58:06Z and the job timed out with gates 2 and 3 skipped.
- Reproduced on 2026-12-22: the MSI WSL disk is rotational (`ROTA=1`). With the MySQL datadir on the HDD, one InnoDB `CREATE TABLE` took 2.65–3.46 s, individual migrations took 6–42 s and a single `php artisan migrate:fresh` exceeded 266 s. Because each MySQL gate test class uses `DatabaseMigrations` (a fresh migration per test), the gates could not finish within the timeout.
- With `--tmpfs /var/lib/mysql:rw,size=1500m` for the disposable test container: MySQL ready in 15 s (was 264 s), `CREATE TABLE` 87–92 ms, `migrate:fresh` 3 s. The workflow change in commit `cf9f575646c58e37804aef85919e2ff812e142cd` adds the tmpfs mount and raises `timeout-minutes` from 45 to 60. No test, group, filter or assertion was changed, and `composer.lock` was **not** committed.
- Issue `telar-lab/otragh#295` stays open: the remediation lockfile still needs to be reviewed and committed in a PR; this run only proves the audit is clean and the three MySQL gates pass at `cf9f575`.

### Corrections to earlier statements

- **Tunnel host format:** the OpenTunnel public host has two labels before `opentunnel.xyz` (`https://<route>.<second-label>.opentunnel.xyz/<one-time-path>`). An earlier checkpoint that tested a single-label host was based on the wrong hostname. Re-tested 2026-12-21: tunnel root returns HTTP 200 (login page), `/api/session` without authentication returns **401**, and the one-time pairing link returns JSON 200 and expires after 5 minutes. The route, password, link and QR are secrets and are not recorded here.
- **`/mnt/c` is not a mount:** empty leftover directories `/mnt/c`…`/mnt/g` exist inside WSL; `ls /mnt/c` succeeding is not evidence of a mount. Verify with `findmnt` / `/proc/mounts` (`drvfs`/`9p` entries); after isolation only the read-only WSL `drivers` 9p mount is present.

### Documentation added

- `docs/msi-wsl-ci-runner-operations-2026-12-21.md` — operating runbook for the four MSI WSL runners (architecture, labels, services, isolation, resources, Scheduled Tasks, MySQL service-container constraint, troubleshooting, recovery).
- `docs/TELAR-INFRASTRUCTURE-FINAL-ACCEPTANCE-REPORT-2026-12-21.md` — final Persian acceptance report for independent audit.
