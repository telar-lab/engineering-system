# MSI WSL2 self-hosted CI runner operations runbook — 2026-12-21

Status: **active, verified on the MSI workstation** (last verified 2026-12-22). This runbook is the operating reference for the four repository-scoped GitHub Actions runners that share one WSL2 Ubuntu host on the MSI workstation. It records architecture, labels, services, isolation, resources, Scheduled Tasks, verification, troubleshooting and recovery. It contains no tokens, passwords, pairing links or tunnel credentials.

Related records:

- `docs/workstation-readiness-and-private-ci-2026-12-19.md` — dated checkpoint/addenda history.
- `docs/30-github-usage-and-ci-cost-control.md` — GHU-05/09/11 runner cost and routing policy.
- `docs/operations/SELF_HOSTED_CI_RUNNER_FA.md` — company-wide self-hosted runner policy (maintained separately).
- `telar-lab/engineering-system` PR #43 — MSI readiness delivery.
- `telar-lab/otragh` Issue #295 — MySQL acceptance tracker.
- `telar-lab/otragh` Issue #286 — Mac/UTM handoff.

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

## 6. OpenCode mobile access

- OpenCode `2.6.6` runs as a loopback service: `opencode-cli.exe serve --service` on `127.0.0.1:28894`. Do not start a second server or kill the service while a session is active.
- Remote access uses OpenTunnel. The public host has the form `https://<route>.<second-label>.opentunnel.xyz`; both labels are required. The second label is shown only by the pairing command output. Treat the full URL, route, password and pairing link as secrets — never commit them, paste them in issues/PRs/docs or store them in this repository.
- Access checks performed 2026-12-21: tunnel root returns HTTP 200 (login page), `/api/session` returns HTTP 401 without authentication, and the one-time pairing link returns JSON 200 and expires after 5 minutes.
- Pairing: run `C:\Users\Ideal\Desktop\OpenCode-Mobile-Pair.cmd` on the MSI (it calls `opencode-cli.exe pair --remote`), then scan the QR or open the link on the phone within 5 minutes.
- The owner confirmed on 2026-12-22 that mobile pairing and the authenticated mobile session work. During the second audit no new pairing link/QR was generated and the active session was not disturbed.
- OpenCode S4U cold-boot autostart is still **not proven** (see §11): the running listener was started from interactive session 1, so do not equate the working mobile service with a proven Scheduled Task startup.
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
