# MSI WSL2 self-hosted CI runner operations runbook — 2026-12-21

Status: **active, verified on the MSI workstation** (last verified 2026-12-23). This runbook is the operating reference for the four repository-scoped GitHub Actions runners that share one WSL2 Ubuntu host on the MSI workstation. It records architecture, labels, services, isolation, resources, Scheduled Tasks, verification, troubleshooting and recovery. It contains no tokens, passwords, pairing links or tunnel credentials.

Related records:

- `docs/workstation-readiness-and-private-ci-2026-12-19.md` — dated checkpoint/addenda history.
- `docs/30-github-usage-and-ci-cost-control.md` — GHU-05/09/11 runner cost and routing policy.
- `docs/operations/SELF_HOSTED_CI_RUNNER_FA.md` — company-wide self-hosted runner policy (maintained separately).
- `telar-lab/engineering-system` PR #43 — MSI readiness delivery.
- `telar-lab/otragh` Issue #295 — MySQL acceptance tracker.
- `telar-lab/otragh` Issue #286 — Mac/UTM handoff.
- [Mac / UTM self-hosted runner runbook](mac-utm-self-hosted-runner-runbook-2026-12-23.md) — documentation-only Mac procedure; the Mac was not accessed or changed in this mission.

## 1. Host and runtime baseline

| Item | Verified value |
| --- | --- |
| Windows host | `DESKTOP-GNMT8VB` — Windows 10 Enterprise 22H2, build `19045.6456` |
| Hardware | MSI CX61 2PC, Intel Core i7-4710MQ (4C/8T), 7.92 GB RAM, rotational HDD (`ROTA=1`) |
| Power | High performance scheme; battery status 2 (0 % / no battery health) — the machine is mains-only |
| WSL distro | Ubuntu 26.04.1 LTS, kernel `6.18.58.1-microsoft-standard-WSL2` |
| WSL limits | `C:\Users\Ideal\.wslconfig`: `processors=6`, `swap=2GB`, `autoMemoryReclaim=gradual` |
| WSL visible RAM | 3.8 GiB total (~2.3–3.1 GiB free idle), 2.0 GiB swap |
| WSL root disk | `/dev/sdd` 1007 GB, ~11 GB used; `ext4.vhdx` on `C:` is 9.63 GB |
| Docker | Engine `29.1.3`, containerd, active + enabled; Compose `2.40.3` |
| Runner account | `telar-runner` (uid 1001), no sudo, member of `docker` group |
| Runner version | GitHub Actions runner `2.339.1` |

Capacity note: 6 vCPU, 3.8 GiB RAM and HDD-backed storage mean **at most one heavy job at a time is safe**; concurrent jobs across repositories must stay lightweight. Long-lived MySQL init on the HDD originally took ~4.4 min per cold start (see §7).

## 2. Runners, labels and routing

One repository-scoped runner per repository, all on the same WSL host, all executed from `/home/telar-runner/actions-runners/<repository>`.

| Repository | Runner name | Runner ID | Labels (as reported by GitHub) | Service unit |
| --- | --- | --- | --- | --- |
| `telar-lab/otragh` | `msi-wsl-otragh` | 22 | `self-hosted`, `Linux`, `X64`, `otragh`, `telar-msi`, `linux-ci`, `msi` | `actions.runner.telar-lab-otragh.msi-wsl-otragh.service` |
| `telar-lab/engineering-system` | `msi-wsl-engineering-system` | 21 | `self-hosted`, `Linux`, `X64`, `linux-ci`, `msi`, `engineering-system` | `actions.runner.telar-lab-engineering-system.msi-wsl-engineering-system.service` |
| `telar-lab/hossein-mahdavi-services` | `msi-wsl-hossein-mahdavi-services` | 21 | `self-hosted`, `Linux`, `X64`, `linux-ci`, `msi`, `hossein-mahdavi-services` | `actions.runner.telar-lab-hossein-mahdavi-services.msi-wsl-hossein-mahdavi-services.service` |
| `telar-lab/sania-elevator-platform` | `msi-wsl-sania-elevator-platform` | 2 | `self-hosted`, `Linux`, `X64`, `linux-ci`, `msi`, `sania-elevator-platform` | `actions.runner.telar-lab-sania-elevator-platform.msi-wsl-sania-elevator-platform.service` |

Runner IDs are per repository, so equal IDs on different repositories are expected and not a conflict. The Mac runner `telar-private-ci-otragh` (repo `otragh`, ID 21) is a separate machine and carries only `self-hosted`, `Linux`, `X64`, `otragh`; it is not part of the MSI host.

Standard workflow routing (GHU policy):

```yaml
runs-on: [self-hosted, linux-ci, <repository-name>]
```

- `linux-ci` is the shared selector that a Mac runner may also carry once verified.
- `msi` pins a workflow to this workstation only. Otragh workflows that still use `telar-msi` stay pinned until Mac parity is verified; do not remove the pin speculatively.
- A workflow that needs a Mac-capable runner must not include `msi`/`telar-msi`.

Security boundary: repository-scoped, trusted private-repository code only. No public fork or unreviewed external PR execution, no secrets in smoke jobs, no deployment/migration/Production promotion, no database exports. Docker-group membership is equivalent to root inside the VM; runner directories hold repository credentials in mode-600 files. Treat all four runners as a controlled pilot.

## 3. Runner services (systemd)

Each runner is installed as a systemd service by `svc.sh install telar-runner`. Each unit has a drop-in:

```ini
# /etc/systemd/system/actions.runner.telar-lab-<repo>.msi-wsl-<repo>.service.d/override.conf
[Unit]
After=docker.service
Wants=docker.service

[Service]
Restart=always
RestartSec=10
```

Operational checks:

```bash
systemctl list-units --type=service --all 'actions.runner.*'
systemctl is-active actions.runner.telar-lab-otragh.msi-wsl-otragh.service
systemctl status  actions.runner.telar-lab-otragh.msi-wsl-otragh.service
journalctl -u actions.runner.telar-lab-otragh.msi-wsl-otragh.service -n 100 --no-pager
ls -l /home/telar-runner/actions-runners/otragh/.path
tr '\0' '\n' < /proc/<Runner.Listener-PID>/environ | grep '^PATH='
```

Expected: all four units `active`/`enabled`, `Runner.Listener` running as `telar-runner`, and every listener `PATH` equal to the Linux-only value in §4.

Restart procedure (only when no job is active — check `docker ps` and the runner logs first):

```bash
sudo systemctl restart docker
sudo systemctl restart actions.runner.telar-lab-otragh.msi-wsl-otragh.service
```

## 4. WSL isolation

`/etc/wsl.conf` inside the distro:

```ini
[boot]
systemd=true

[user]
default=ciadmin

[automount]
enabled=false

[interop]
enabled=false
appendWindowsPath=false
```

Consequences and checks:

- No `/mnt/c` .. `/mnt/g` drive mounts. Note: empty leftover directories `/mnt/c`…`/mnt/g` may exist; `ls /mnt/c` succeeding is **not** evidence of a mount. Verify with `findmnt` or `mount` / `cat /proc/mounts`.
- Windows executables (`cmd.exe`, `powershell.exe`) are not callable from WSL (`interop_cmds_unavailable`), and Windows `PATH` entries are absent from login shells.
- Each runner has `.path` rewritten to `/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/snap/bin`, owner `telar-runner:telar-runner`, mode `644`. `runsvc.sh` exports this file into the listener environment, so it must stay sanitized if the runner is ever reconfigured.
- Because `/mnt/c` is unavailable, files are moved between Windows and WSL deliberately (for example base64 via `wsl.exe`). Do not re-enable automount for convenience.

Post-restart isolation verification:

```bash
cat /etc/wsl.conf
findmnt -t 9p,drvfs || echo "no windows mounts"
ls -ld /mnt/c 2>&1            # directory may exist; it must be empty and not a mount
grep -RIl '/mnt/c' /home/telar-runner/actions-runners/*/.path || echo "paths clean"
```

## 5. Autostart (Windows Scheduled Tasks)

Two hidden Scheduled Tasks, both running as `DESKTOP-GNMT8VB\Ideal` with `LogonType=S4U` (no stored password, no interactive logon required), `RunLevel=Limited`, `MultipleInstances=IgnoreNew`, boot trigger, restart on failure, hidden:

| Task | Action | Purpose |
| --- | --- | --- |
| `Telar-WSL-Ubuntu-Developer-Autostart` | `wsl.exe` keeps the Ubuntu distro running (`--exec /bin/sleep infinity` style keepalive) | WSL VM up → systemd → Docker → four runners |
| `Telar-OpenCode-Service-Autostart` | `C:\Users\Ideal\Documents\OpenCode-Backups\2026-12-21\start-opencode-service.ps1` | OpenCode background service on loopback (skips if port already listening) |

Legacy tasks `Telar-WSL-Ubuntu-Autostart` (AtLogOn, Interactive) and `Telar-S4U-Probe` were removed after the S4U architecture was verified; they no longer exist.

Verification:

```powershell
foreach ($tn in 'Telar-WSL-Ubuntu-Developer-Autostart','Telar-OpenCode-Service-Autostart') {
  $t = Get-ScheduledTask -TaskName $tn
  $i = Get-ScheduledTaskInfo -TaskName $tn
  "$tn state=$($t.State) lastRun=$($i.LastRunTime) result=$($i.LastTaskResult)"
}
```

`LastTaskResult=267009` (`0x41301`) means the task is still running — expected for a keepalive task. `267011` (`0x41303`) means it has not run yet; it changes to `0`/`267009` once the task starts.

Cold-boot behavior (verified 2026-12-22): the host was fully shut down on 2026-12-21 15:38 local and powered on again on 2026-12-22 12:21 local. Both tasks started at 12:22:52 without manual help, WSL came up, Docker became active and all four runners were online. No manual `wsl` start, service start or task run was performed. Post-boot end-to-end evidence is available: Otragh run [51021473944](https://github.com/telar-lab/otragh/actions/runs/51021473944), job `157522296083`, on `msi-wsl-otragh`, completed SUCCESS at 2026-12-22 09:32:20Z and passed all three MySQL gates. This closes the CI/WSL/Docker/Runner cold-boot acceptance item. It does **not** prove that the OpenCode service was started by its S4U task: the listener was observed to start from an interactive session, so OpenCode S4U cold-boot behavior remains unverified.

Recovery: if a task is `Ready` after boot, start it manually (`Start-ScheduledTask`) and inspect `Get-ScheduledTaskInfo` plus `C:\Users\Ideal\.local\state\opencode\autostart-service.log`. If WSL is up but runners are down, see §3 and restart units in order `docker.service` → runner units.

2026-12-23 wrapper hardening: `start-opencode-service.ps1` was backed up as `start-opencode-service.ps1.bak-20261223` and updated in place (no task re-registration needed in this non-admin session). The task action already points to this script. The new wrapper resolves the Roaming CLI first (`...\rune-opencode.stable\cli\...\opencode-cli.exe`, matching the interactive service) and falls back to Local Programs, logs every startup/probe/already-listening decision, probes the port with .NET sockets, and keeps the task alive while `serve --service` runs with a 10 s retry loop. Verified 2026-12-23: PowerShell 5.1 AST parse = 0 errors; direct run at `11:59:46` logged `service already listening on 28894; exiting (user=DESKTOP-GNMT8VB\Ideal)`; `-ProbeOnly` at `11:59:48` logged `opencode v2.6.6` and the state/data/config paths; `Start-ScheduledTask` at `11:59:56` executed the scheduled action and logged the same listening line. This proves logging and task execution work, but **does not prove unattended OpenCode cold boot** — an owner-approved reboot without launching the desktop app is still required. The live listener PID `9628` (started `11:02:31` from the interactive session) and pairing were not touched.

## 6. OpenCode mobile access

- OpenCode `2.6.6` runs as a loopback service: `opencode-cli.exe serve --service` on `127.0.0.1:28894`. Do not start a second server or kill the service while a session is active.
- Remote access uses OpenTunnel. The public host has the form `https://<route>.<second-label>.opentunnel.xyz`; both labels are required. The second label is shown only by the pairing command output. Treat the full URL, route, password and pairing link as secrets — never commit them, paste them in issues/PRs/docs or store them in this repository.
- Access checks performed 2026-12-21: tunnel root returns HTTP 200 (login page), `/api/session` returns HTTP 401 without authentication, and the one-time pairing link returns JSON 200 and expires after 5 minutes.
- Pairing: run `C:\Users\Ideal\Desktop\OpenCode-Mobile-Pair.cmd` on the MSI (it calls `opencode-cli.exe pair --remote`), then scan the QR or open the link on the phone within 5 minutes.
- The owner confirmed on 2026-12-22 that mobile pairing and the authenticated mobile session work. During the second audit no new pairing link/QR was generated and the active session was not disturbed.
- OpenCode S4U cold-boot autostart is still **not proven** (see §11 and §12.9): the running listener was started from interactive session 1, so do not equate the working mobile service with a proven Scheduled Task startup.
- 2026-12-23 iPhone state (strictly separated; no new pairing/QR, no port or tunnel exposure): **Server Running = PASS** (loopback listener `127.0.0.1:28894`, local `GET /` = 200, unauthenticated `/api/session` = 401, `service status` reports `127.0.0.1:28894`); **Network Reachable = NOT VERIFIED** from an iPhone (no physical iPhone test; the service process has outbound TLS connections to Cloudflare and `service get remote` = true, but that does not prove reachability from the phone); **Authentication Successful = NOT VERIFIED** in this pass (existing session/pairing preserved; owner had previously confirmed mobile use on 2026-12-22); **iPhone Connection Verified = NOT VERIFIED** (no fresh device evidence). Do not report a single combined PASS.
- Certificate/route rotation is handled by OpenCode/OpenTunnel; if the tunnel fails, restart the OpenCode service task rather than editing local files.

## 7. MySQL service containers on the MSI runner

- Image: `public.ecr.aws/docker/library/mysql:8.4` (Docker Hub rate-limits/returns 403 on this network; ECR mirror works).
- Health check must allow for a slow cold start on the HDD: `--health-start-period=5m`, `--health-interval=10s`, `--health-timeout=5s`, `--health-retries=10`.
- **HDD DDL constraint (root cause of the 2026-12-21 timeout on run 50761977645):** with the datadir on the HDD, one `CREATE TABLE` took 2.6–3.5 s and a single `php artisan migrate:fresh` exceeded 266 s, so the `DatabaseMigrations` MySQL gates could not finish inside `timeout-minutes: 45`. Measured on 2026-12-22:

  | Configuration | MySQL ready after start | `CREATE TABLE` | `migrate:fresh` |
  | --- | --- | --- | --- |
  | HDD datadir | 264 s | 2.65–3.46 s | > 266 s |
  | `--tmpfs /var/lib/mysql:rw` | 15 s | 87–92 ms | 3 s |

  The fix is in `otragh` `.github/workflows/composer-security-remediation.yml` (commit `cf9f575`): the disposable test MySQL service mounts `/var/lib/mysql` on `tmpfs` and the job timeout is 60 minutes. No test, group, filter or assertion was changed.
- Do not keep disposable test containers running after a job; clean up with `docker rm -f <name>`. Leftover diagnostic containers from earlier investigations were removed or left stopped and must not hold port 3306.

## 8. Known failure modes and recovery

| Symptom | Likely cause | Checks / action |
| --- | --- | --- |
| Runner offline after boot | WSL not started, or Docker still starting | `Get-ScheduledTaskInfo`; `wsl -d Ubuntu -l -v`; inside WSL `systemctl is-active docker`; restart runner units after Docker |
| Runner offline but WSL up | Listener crashed / unit disabled | `systemctl status`, `journalctl -u <unit>`, then `systemctl restart <unit>` |
| Job stuck with no output on MySQL gates | HDD-bound DDL / missing tmpfs | Verify `migrate:fresh` time; ensure `--tmpfs /var/lib/mysql:rw` and timeout 60 min |
| MySQL container `unhealthy` / init slow | Cold init on HDD ~4.4 min | Keep `--health-start-period=5m`; do not shorten health settings |
| `403 Forbidden` pulling `mysql:8.4` | Docker Hub rate limit | Keep `public.ecr.aws/docker/library/mysql:8.4` |
| WSL unexpectedly down mid-job | Host shutdown/sleep, not the runner | Check Windows System log IDs 1074/41; distinguish from workflow timeout (see run 50761977645 = timeout, earlier 08:54Z cancellation = WSL poweroff) |
| OpenCode mobile unreachable | Tunnel down or stale link | Generate a fresh pairing link; verify `127.0.0.1:28894` listening; never reuse an expired link |
| Free RAM low on host | vmmem + Windows apps | Close unused Windows apps; WSL limits are 6 vCPU / 3.8 GiB / 2 GiB swap; avoid concurrent heavy jobs |

## 9. Change control

- Any change to runner labels, workflow routing, isolation, Scheduled Tasks or the MySQL service configuration requires: a branch/PR (never a direct push to a default branch), recorded evidence, and owner approval to merge.
- Never weaken, skip or delete tests to make a workflow green; distinguish infrastructure failures from test failures in every report.
- No secrets in repositories, docs, issues, PRs or chat.
- Cold boot/reboot tests are only claimed after the reboot actually happened and post-boot evidence was captured; reboots require explicit owner approval.

## 10. Verification command set (copy/paste inside WSL)

```bash
# services and runners
systemctl is-active docker
for u in $(systemctl list-units --type=service --all --no-legend 'actions.runner.*' | awk '{print $1}'); do
  echo "$u $(systemctl is-active "$u") $(systemctl is-enabled "$u")"
done
# isolation
cat /etc/wsl.conf
findmnt -t 9p,drvfs || echo "no windows mounts"
# containers and disk
docker ps -a --format '{{.Names}} | {{.Status}}'
docker images --format '{{.Repository}}:{{.Tag}} {{.ID}} {{.Size}}' | head
df -h /
free -h
nproc
# runner listener environment (Linux-only PATH expected)
for p in $(pgrep -f Runner.Listener); do echo "pid=$p"; tr '\0' '\n' < /proc/$p/environ | grep '^PATH='; done
```

GitHub-side check:

```powershell
gh api repos/telar-lab/otragh/actions/runners --jq '.runners[] | {name,status,busy,labels:[.labels[].name]}'
```

## 11. Second audit and hardening — 2026-12-22 (afternoon)

Scope: independent re-audit before final MSI acceptance. No workflow, test, code, container-prune, pairing or reboot action was performed; the only host configuration change was disabling an unused failing Ubuntu service.

### 11.1 systemd degraded state fixed

`systemctl is-system-running` returned `degraded` before the audit because `landscape-client.service` was failing: its `ExecCondition=/usr/bin/landscape-config --is-registered` timed out (~90 s) on the HDD. Landscape is not used on this CI host.

```bash
# applied 2026-12-22
systemctl disable --now landscape-client.service
systemctl reset-failed landscape-client.service
systemctl is-system-running        # -> running
# rollback if ever needed
systemctl enable --now landscape-client.service
```

### 11.2 Docker functional and recovery tests (all disposable names `msi-audit-20261222-*`)

| Test | Result |
| --- | --- |
| Pull from ECR mirror (`public.ecr.aws/docker/library/alpine:3.20`) | success, 21 s |
| Run with `--tmpfs /work:rw` and healthcheck | `running` / `healthy`; logs `booted`; tmpfs listed; stop exit 137; `rm` rc 0 |
| Network + DNS alias between two containers | alias resolved (`172.18.0.2`) and HTTP fetch succeeded |
| Named volume persistence | written in one container, read back in a second; volume removed rc 0 |
| Docker Compose | `config -q` rc 0; `up -d` healthy; logs `compose-ok`; `down` removed network; 0 audit containers left |
| Recovery | `systemctl restart docker` took 3 s; docker/containerd active; all four runner units still active; 4 listeners; post-restart container ran; no journal error entries |

### 11.3 Storage snapshot and safe cleanup policy

- Docker: images 3 (2.35 GB; 1.1 GB dangling old MySQL image `2eefa3710282`), containers 1 stopped (`msi-mysql-diagnostic`), volumes 14 (2.97 GB total, 2.75 GB reclaimable, 1 active), build cache 0.
- Logs/state: systemd journal 152.1 MB; runner `_diag` 0.38–4.2 MB each (~6.1 MB total); WSL root 11 GB / 1007 GB; `ext4.vhdx` 9.63 GB; Windows `C:` 23.4 GB free of 131.2 GB.
- **No prune/delete was run.** `docker system prune -a --volumes` remains prohibited without explicit owner approval. Safe cleanup sequence: inspect (`docker ps -a`, `docker image ls -f dangling=true`, `docker volume ls`, `docker system df`), then remove only named disposable artifacts; only the owner may approve volume deletion.
- Suggested thresholds on this host: Windows `C:` free < 15 GB = warning, < 8 GB = critical; WSL root > 90 % = warning; journal > 500 MB = `journalctl --vacuum-size=300M`; a runner `_diag` > 1 GB = inspect before cleanup.

### 11.4 Sanitized configuration backup

Created `C:\Users\Ideal\Backups\telar-msi-infra\2026-12-22\` containing only non-secret configuration:

- `wslconfig.txt` (copy of `C:\Users\Ideal\.wslconfig`);
- `wsl-configs.tar.gz` — `/etc/wsl.conf`, `/etc/fstab`, four runner unit files, four `override.conf` drop-ins, four runner `.path` files (tar listing verified);
- `Telar-WSL-Ubuntu-Developer-Autostart.xml`, `Telar-OpenCode-Service-Autostart.xml` (exported Scheduled Task XML);
- `start-opencode-service.ps1` (wrapper, no secrets);
- `README.txt` with scope/restore notes.

Excluded on purpose: runner `.credentials`, OpenCode `service.json`/pairing data, `gh` auth, browser data, tokens/passwords. This bundle does **not** restore runner registration, OpenCode authentication or the full WSL VHDX; a restore test was not run on the active host. A full VHDX copy/restore drill should be scheduled by the owner if desired.

### 11.5 PR #43 `Validate documentation` failure root cause

GitHub check-run annotations for runs `51025157359` and `51025256468` (both 2026-12-22) state: *"The job was not started because recent account payments have failed or your spending limit needs to be increased. Please check the 'Billing & plans' section in your settings."* The hosted `ubuntu-latest` jobs never started (0 steps, no runner assigned, 6–7 s) and job logs return 404 `BlobNotFound`. This is a GitHub-hosted-runner billing/spending-limit block, not a documentation failure and not a self-hosted runner issue. The PR #43 branch still carries the old `runs-on: ubuntu-latest` workflow; PR #44 changes it to `[self-hosted, linux-ci, engineering-system]`. Do not add empty commits to retrigger it and do not weaken the validator; resolve via owner billing action or by merging/rebase onto the self-hosted routing change.

### 11.6 OpenCode and mobile status

- Service `opencode v2.6.6`, PID `5724`, `serve --service`, listening only `127.0.0.1:28894`; `GET /` = 200, `GET /api/session` unauthenticated = 401. No new pairing/QR was created; owner confirmed mobile access works.
- S4U startup remains unproven: task `Telar-OpenCode-Service-Autostart` shows `LastRun=12:22:52`, result 0, but `autostart-service.log` has no `starting` entry from that run and later shows `service already listening on 28894; exiting` (12:42:50); the listener started 12:32:55 in interactive session 1 from the Roaming CLI path, while the wrapper prefers the Local Programs CLI path. Verify in an owner-approved reboot without launching the app interactively.

## 12. Final readiness hardening, backup/restore and concurrency — 2026-12-22

Scope: final low-risk hardening pass before MSI readiness acceptance. No workflow/test was weakened or skipped; no PR was merged, approved or closed; no reboot, secret rotation, new pairing/QR, Docker prune or volume deletion was performed. All command outputs below were filtered so secret values were not printed.

### 12.1 Credential hygiene and secret scan

- Exactly four lines containing `MYSQL_ROOT_PASSWORD=` (former lines 157, 220, 280 and 468, test-only disposable MySQL commands) were removed from `/home/ciadmin/.bash_history`; lines went from 556 to 552. File ownership/mode: `ciadmin:ciadmin`, `600`. Post-check: `grep -c 'MYSQL_ROOT_PASSWORD='` = 0; private-key and GitHub-token patterns = 0. Remaining keyword lines only reference shell variables (`REG_TOKEN`, `RUNNER_REG_TOKEN`), with no literal values. Root and `telar-runner` have no bash history files.
- PowerShell history: 745 lines, 0 matches for token/private-key/test-password patterns. Sanitized backup bundle: 6 files, 0 matches. Engineering System worktree: 0 token/private-key/real-route matches; `opentunnel.xyz` appears only as a sanitized placeholder in three docs.
- Residual finding (not modified): `/var/log/auth.log` lines 410, 420 and 422 from 2026-12-21 contain historical `sudo` command lines with test-only MySQL environment assignments (the same disposable test setup; no GitHub token or private key). Audit logs were not edited; recommend owner-approved log-rotation/retention cleanup or acceptance because the values were ephemeral test credentials with no production data. `auth.log` is readable by `adm` (includes `ciadmin`), not by `telar-runner`.
- Backup ACL: the pre-existing parent `D:\WSL-Backups` inherits `Everyone:(F)`. The new dated directory `D:\WSL-Backups\2026-12-22` was restricted to `Ideal`, `SYSTEM` and `Administrators` (`icacls /inheritance:r`). The old `D:\WSL-Backups\Ubuntu-ext4-backup.vhdx` (1,465,909,248 bytes, 2026-12-19 12:19) still inherits the old broad ACL and has not been verified as a restore point; owner should restrict/remove it or copy it to restricted storage.
- A full WSL backup necessarily contains runner `.credentials` and other host data. It is a restricted local backup only: never commit, upload, attach or share it.

### 12.2 Development toolchain

- Node.js `24.24.0` LTS / npm `11.21.3` was installed from the official `node-v24.24.0-linux-x64.tar.xz` archive after SHA-256 verification (`SHASUMS256.txt`: OK) into `/usr/local/lib/nodejs/node-v24.24.0-linux-x64`, with `/usr/local/bin/{node,npm,npx,corepack}` symlinks. Verified as both `root` and `telar-runner` (`node v24.24.0`, `npm 11.21.3`, `/usr/local/bin/node`). The temporary v24.7.0 install was removed. Windows Node `24.7.0` was not changed.
- Existing verified tools: PHP `8.5.4` with required extensions, Composer, Python `3.14.4`, git `2.53.0`, gh `2.108.0`, Docker `29.1.3`, Compose `2.40.3`, jq, make, gcc, openssl, curl. `pip3` and a native MySQL client remain uninstalled because current CI does not use Python packages and accesses MySQL through the disposable Docker container (`docker exec`/PHP PDO); no unnecessary package was added.
- Otragh frontend snapshot validation (branch `security/remediate-composer-advisories` at `cf9f575646c5`, copied to WSL; Node 24.24.0/npm 11.21.3):
  - `npm ci --no-audit --no-fund`: PASS, 29 s.
  - `npm run lint` (`tsc --noEmit`): PASS, 9 s (after including the complete `server/` source; the initial partial-copy lint failure was a copy omission, not a project failure).
  - `npm test`: PASS — 181 tests, 42 suites, 181 pass, 0 fail, 5.37 s.
  - `npm run build` (Vite 6.4.6): PASS, 13.35 s; `dist` 4,318,238 bytes; chunk-size warnings >500 kB only.
  - `npm audit`: 3 moderate, 0 high, 0 critical (project high-severity workflow gate would not fail on these; triage remains recommended).
- Dama Gostar PR #45 snapshot validation (`feat/44-phase1-application-foundation` at `863a42e79a`, Draft/DIRTY; Node 24.24.0/npm 11.21.3):
  - `npm ci --no-audit --no-fund`: PASS, 75 s; `npm audit`: 0 vulnerabilities.
  - `npm test`: PASS — 25 tests, 0 failed, 162 ms (`MODULE_TYPELESS_PACKAGE_JSON` warning).
  - `npm run lint` (ESLint): PASS, 5 s (deprecated ESLint 9.39.5 warning); `npm run typecheck`: PASS, 2 s.
  - `npm run build` (Next.js 16): PASS, 30 s; 11 routes generated.
- Test copies and caches under `/root` (including `/root/.npm`) were removed after validation to keep the host and backup small. This local evidence does not approve any branch merge or deployment.

### 12.3 Ubuntu package updates

- `apt-get update` followed by non-interactive `apt-get -y -o Dpkg::Options::="--force-confdef" -o Dpkg::Options::="--force-confold" upgrade` completed with `upgrade_rc=0`.
- Upgradable packages before: 79; after: 6. The 73 upgraded packages included the `resolute-security`/updates PHP 8.5 packages (`8.5.4-0ubuntu1.9`), `libgssapi-krb5-2` `1.22.1-2ubuntu4.4`, `systemd`/`libpam-systemd` `259.9-0ubuntu0.1`, `gnupg`, `netplan.io`, `ubuntu-wsl` and others. No kernel image, WSL package or Docker package was in the upgrade set. The 6 remaining upgrades are Mesa packages (`26.2.4-1ubuntu1~26.04.1`) held back/phased; they were not forced.
- Post-upgrade verification: `systemctl is-system-running` = `running`; failed units = 0; `docker` and `containerd` active; all four runner units active; PHP `8.5.4`, Node `v24.24.0`, npm `11.21.3`; GitHub API HTTP 200; WSL root `11G` used / `946G` avail; memory available ≈2.96 GB. No reboot was performed; pending systemd runtime activation will occur at the next owner-approved reboot.
- Rollback: package rollback is not needed for the healthy state; `/var/log/apt/history.log` records the transaction, and the full WSL backup below is the recovery point. Do not reboot solely to activate these updates without owner approval.

### 12.4 Docker storage and cleanup status

| Resource | Current status |
| --- | --- |
| Images | 4 total / 2.363 GB; 1.104 GB reclaimable (dangling old MySQL image `2eefa3710282`) |
| Containers | 1 stopped diagnostic container `msi-mysql-diagnostic` (`Exited (255)`, 24.58 kB) |
| Volumes | 14 total / 2.966 GB; 2.749 GB reclaimable; 1 active; named `otragh-mysql-ci-data-20261221` untouched |
| Build cache | 0 |

- Two anonymous volumes created on 2026-12-22 by the phase-2 audit tests were identified: `d4a54c100c9852e59acf56f9ede04e919b5d585720c8e619d266168c058fd239` (12:40:38) and `b1403789af1e858f4caa8739568c84bd8b5e1eeff61917d3d64c15999e790d79` (12:43:00). **No deletion was performed** because volume deletion requires explicit owner approval. Owner-approved cleanup would remove only named disposable artifacts (`docker rm msi-mysql-diagnostic`, dangling image `2eefa3710282`, explicitly confirmed unused anonymous test volumes); `docker system prune -a --volumes` remains prohibited.

### 12.5 Backup and non-destructive restore validation

- Repeatable script added: `scripts/backup-msi-wsl.ps1` (PowerShell 5.1 parser: 0 errors). It refuses to export while any `msi-wsl-*` runner reports busy (unless explicitly overridden), enforces a minimum free-space threshold, restricts the dated directory ACL, exports with `wsl.exe --export --format`, computes SHA-256, writes a `.sha256` file, and supports `-VerifyOnly`.
- Fresh full backup: `D:\WSL-Backups\2026-12-22\Ubuntu-2026-12-22.tar.gz`, `3,034,368,000` bytes, SHA-256 `dd14d8b6bc726d20e7dc2ff2bf2919313b32960526e7b7170c78822678b3b37c`. Started `15:21:10`, archive written `15:52:28`, finished `15:54:36` (export about 31.7 minutes / 1899.5 s). `README.txt` and `.sha256` were created; dated-directory ACL is restricted to `Ideal`/`SYSTEM`/`Administrators` with no `Everyone`. `tar.exe -tzf` listed `180,092` members with exit `0` in 98.7 s; required members including `.credentials` exist. This archive contains credentials and must stay on restricted local storage only. Earlier canceled partial archives (644,689,920 and 1,254,420,480 bytes) were removed.
- Checksum verification: `backup-msi-wsl.ps1 -Format tar.gz -VerifyOnly` returned `VERIFY OK` with exit `0`; size and SHA-256 matched the `.sha256` file exactly.
- Restore validation: non-destructive drill extracted eight config files to a restricted temp directory and compared SHA-256 with the live WSL; all matched: `/etc/wsl.conf`, `/etc/passwd`, `/etc/group`, Otragh runner service unit, its `override.conf`, Otragh `.runner`, `/home/ciadmin/.bash_history`, and symlink target `/usr/lib/os-release` (410 bytes, SHA-256 `cf72627ff81aef345d0a9f3807eb80f1035e0f80fe2932d12d94efc02fd68104`). `/etc/os-release` is a symlink and was verified via its target. `.credentials` existed in the archive but was intentionally not extracted or read. The temp directory was removed after checks.
- Full boot restore was intentionally NOT executed on this host: booting a restored copy starts duplicate systemd Docker and four runner services with the same runner names, risking registration conflict/eviction of the active runners. Safe owner-approved restore drill: restore/import on an isolated host or network, or disable/remove all runner services (or keep the restored distro offline) before its first boot, then verify `systemctl`, Docker, Node/PHP, MySQL tmpfs and only then re-register/start one runner. The previous `Ubuntu-ext4-backup.vhdx` is not a verified restore point.

### 12.6 Cross-repo concurrency

- Workflow audit: all 9 Otragh workflows (including `backend-quality.yml`, `frontend-cpanel.yml`, `composer-security-remediation.yml` and `backend-quality-msi-validation.yml`) define a `concurrency` group; Engineering System `docs-quality.yml`, Hossein `docs-quality.yml` (PR #61 branch) and Sania `runner-smoke.yml` (PR #6 branch) also define `concurrency`. One repository-scoped runner per repository serializes jobs within a repository; GitHub `concurrency` groups do not coordinate across different repositories.
- Operational policy: the MSI host has 6 vCPU, 3.8 GiB RAM and an HDD. Light documentation/validator jobs may overlap, but at most one heavy job (MySQL gates, build/install or full test suite) should run across all repositories at a time. Before dispatching a heavy job, verify all four `msi-wsl-*` runners are idle (`gh api repos/telar-lab/<repo>/actions/runners`).
- Future multi-repo heavy workflows: because all four runners execute as `telar-runner`, a host-level advisory lock is available at `/home/telar-runner/ci-heavy.lock`. Wrap a heavy step as `flock -w 7200 /home/telar-runner/ci-heavy.lock bash -lc '<heavy command>'`. Verified on 2026-12-22 as `telar-runner`: while a holder ran, a second non-blocking acquire exited `1`; a waiter with `-w 15` acquired after `5 s` (`rc=0`); lock file ownership/mode `telar-runner:telar-runner`, `644`. The lock is advisory only and is not enabled in any workflow yet.
- No workflow was changed in this pass. Any future conversion of a heavy workflow to self-hosted routing must add the lock wrapper in a reviewed/tested PR and keep all tests/gates intact.

### 12.7 S4U and OpenCode status (cold-boot verification, updated 2026-12-23)

- A temporary S4U probe task could not be registered from the non-admin session (`Access is denied`); no existing task, listener or pairing was touched. No new QR/pairing was created.
- On 2026-12-22, read-only inspection found `Telar-OpenCode-Service-Autostart` at `LastRun=2026-12-22 12:22:52`, `LastTaskResult=0`, and `Telar-WSL-Ubuntu-Developer-Autostart` at `LastRun=2026-12-22 12:22:52`, `LastTaskResult=1`, with no keepalive process. That observation did not prove unattended WSL startup and was recorded as a suspected failure at that time.
- **Fresh cold-boot verification on 2026-12-23:** Windows booted at `10:51:35`. The S4U boot-trigger task `Telar-WSL-Ubuntu-Developer-Autostart` (action `wsl.exe -d Ubuntu --exec /bin/sleep infinity`) started at `10:52:22`; `wsl.exe` PID `6564` was created at `10:52:38`, WSL `/sbin/init` started at `10:55:55`, keepalive `/bin/sleep infinity` PID `315` started at `10:56:11`, and all four runner listeners connected to GitHub at `10:56:49–10:56:53` with no manual keepalive or WSL start. While the keepalive runs, the task state is `Running` and `LastTaskResult=267009` (`0x41301` = task currently running), which is expected, not a failure. `systemctl is-system-running` = `running`, failed units = `0`, Docker/containerd and all four runner units active; all four `msi-wsl-*` runners were online/idle. Cold-boot WSL S4U startup is therefore **PASS**.
- **OpenCode remains NOT VERIFIED for S4U cold boot.** `Telar-OpenCode-Service-Autostart` is S4U/Limited/Hidden with a boot trigger and last ran `2026-12-23 10:52:22` with result `0`. However `C:\Users\Ideal\.local\state\opencode\autostart-service.log` has no `starting` entry from this boot; at `11:17:21` it only recorded `service already listening on 28894; exiting`. The actual listener `127.0.0.1:28894` is PID `9628`, started at `11:02:31` from the Roaming CLI path, after the desktop process appeared at `10:59:53`; API session without auth returns `401`. Re-test in an owner-approved reboot without launching the desktop app, or fix/re-register the task with logging; do not claim OpenCode cold-boot autostart is proven.

### 12.8 Documentation and Notion

- This pass refreshes `docs/projects/otragh.md`, `docs/projects/dama-gostar.md`, `docs/projects/sania-elevator.md`, `docs/projects/README.md`, this runbook and the final report addendum. Local markdown validation is recorded in the final report.
- Notion remains inaccessible in this session (no tool/token), so no Notion update was made and earlier claims about Notion pages cannot be independently verified. Ready-to-paste summary is included in the final report section I.

### 12.9 OpenCode wrapper hardening, iPhone four-state check, naming correction and Mac/UTM runbook (2026-12-23)

- **OpenCode S4U wrapper (`start-opencode-service.ps1`):** the file at `C:\Users\Ideal\Documents\OpenCode-Backups\2026-12-21\start-opencode-service.ps1` was backed up to `start-opencode-service.ps1.bak-20261223`, then hardened: Roaming CLI resolution first (fallback to Local Programs), best-effort logging of every startup decision/probe/already-listening line, .NET socket probe, and a keep-running retry loop around `serve --service` (including exit code 0). PowerShell 5.1 AST parse = 0 errors. Verification on 2026-12-23: direct wrapper run `11:59:46` logged `service already listening on 28894; exiting (user=DESKTOP-GNMT8VB\Ideal)`; `-ProbeOnly` at `11:59:48` logged `opencode v2.6.6` and the state/data/config paths; `Start-ScheduledTask` ran at `11:59:56` and logged the same listening line (task `State=Ready`, LastRun `11:59:29`, result `0` at check time). The live listener PID `9628`, started `11:02:31` from the interactive session, and the existing pairing were not touched.
- **Cold boot remains NOT VERIFIED for OpenCode:** the 2026-12-23 boot task ran at `10:52:22`, but there is no boot-time wrapper startup line and the listener came from the interactive desktop session. Next verification requires an owner-approved reboot with no manual/interactive OpenCode launch, then inspect `C:\Users\Ideal\.local\state\opencode\autostart-service.log` for the new `starting OpenCode background service` line and confirm the `opencode-cli.exe` PID/session/parent. The hardened wrapper is designed to leave that evidence; no reboot was performed in this pass.
- **iPhone state (separate states, no combined PASS):** Server Running = PASS (`127.0.0.1:28894` listening; local root HTTP 200; `/api/session` unauthenticated HTTP 401; `service status` = `http://127.0.0.1:28894`; `service get remote` = true). Network Reachable = NOT VERIFIED from the iPhone (no physical device test; service has outbound Cloudflare TLS connections and an existing remote route, but that is not end-to-end phone reachability). Authentication Successful = NOT VERIFIED in this pass (owner had confirmed mobile use on 2026-12-22; no new login/QR test). iPhone Connection Verified = NOT VERIFIED (no fresh device evidence). No pairing/QR, firewall, portproxy or tunnel change was made.
- **Naming correction:** product and company names in this runbook and the final report were standardized to the official **`Otragh`** and **`Telar Otragh Lab`** per the owner's 2026-12-23 Dual Workstation Engineering Standard directive. Repository identifiers and links (`telar-lab/otragh`) were not changed. The earlier company-name inconsistency is closed by this explicit owner directive; no old spelling remains in the active report or this runbook.
- **Mac/UTM:** documentation-only runbook created at [mac-utm-self-hosted-runner-runbook-2026-12-23.md](mac-utm-self-hosted-runner-runbook-2026-12-23.md). It covers UTM VM creation, guest hardening, labels (`self-hosted, linux-ci, <repo>`, no `msi`/`telar-msi`), architecture caveats, fresh registration (never copy `.credentials`), verification, failover, rollback and evidence template. The Mac was not accessed, installed on, rebooted or modified.
- **CI routing state:** engineering-system PR #44 (`ci/docs-quality-self-hosted-2026-12-21`, head `263de2620cdad16b6428b677a9ea6d9f11d61419`) runs `[self-hosted, linux-ci, engineering-system]` and its `Validate documentation` check is SUCCESS; Dama PR #61 (`4d2edbd5fe...`) runs docs on self-hosted and `Documentation integrity` = SUCCESS (Vercel checks external/unresolved); Sania PR #6 (`d4dada282c`) smoke = SUCCESS; Otragh PR #296 (`0e886ebd79`) smoke previously SUCCESS. No additional workflow was migrated in this pass: Otragh heavy/secret-bearing workflows and Dama feature workflows need their own reviewed PRs and exact-SHA runs. PR #43 remains docs-only; its hosted check stays billing-blocked until the owner approves/merges the self-hosted migration or fixes GitHub billing. No PR was merged, approved or closed.
