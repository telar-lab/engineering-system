# Shared Toolchain and Bootstrap

**Standard ID:** DWS-003
**Version:** 1.0.0 (draft for owner review)
**Prepared:** 2026-12-23
**Manifest:** `toolchain/manifest.json`
**Checker:** `scripts/toolchain_check.py`
**Tests:** `tests/test_toolchain_check.py`

## 1. Purpose and boundaries

The shared toolchain gives MSI (WSL2) and Mac (UTM Ubuntu) one versioned baseline for the tools CI jobs actually need. It is **read-only**: checking a host never installs, upgrades, deletes or reconfigures anything. Installing or changing packages on MSI or Mac requires a separate, exact, reviewed action; on Mac it must be performed by the owner/operator physically present at the machine.

The manifest is a baseline and evidence record, not a stack mandate for every project. Stack-specific choices stay in each project's ADR and Project Profile.

## 2. Versioned profiles

Run the checker with one or more `--profile` flags (default `docs`; `all` checks every profile):

```bash
python3 scripts/toolchain_check.py --check --profile docs
python3 scripts/toolchain_check.py --check --profile lease --json
python3 scripts/toolchain_check.py --check --profile docs --profile lease
python3 scripts/toolchain_check.py --check --profile all
```

| Profile | Required tools | Purpose |
| --- | --- | --- |
| `docs` | git, python3, jq, curl | Markdown validation, JSON inspection, script checks |
| `lease` | git, python3 | Task Lease protocol |
| `github-ops` | git, gh | Read-only GitHub inventory and owner-approved API queries |
| `frontend` | git, node, npm | Frontend build/test gates (requires committed lockfile for deterministic install) |
| `backend` | git, php, composer, node, npm | Laravel/Node backend quality gates |
| `docker-cli` | git, docker, docker-compose | Docker CLI presence; not daemon access |
| `heavy-mysql` | git, flock, docker, docker-daemon | Docker-backed MySQL/backend heavy gates with advisory heavy lock |
| `heavy-mysql-native` | git, mysql | Native MySQL path only where installed and approved |
| `browser` | git, node, npm, playwright-browsers | Browser/accessibility/visual gates |

The checker returns exit `0` only when every tool in the selected profiles is present and meets the minimum version. It returns `1` when any required tool is missing, below minimum, or unavailable (for example Docker daemon permission denied), and `2` for invalid manifest/profile input.

## 3. MSI observed baseline — 2026-12-23

Read-only verification as `ciadmin` in WSL2:

| Fact | Value |
| --- | --- |
| Host | `DESKTOP-GNMT8VB` — Windows 10 Enterprise 22H2 build `19045.6456` |
| Distro / kernel / arch | Ubuntu 26.04.1 LTS / `6.18.58.1-microsoft-standard-WSL2` / `x86_64` |
| Resources | 6 vCPU, 3878 MB RAM (3123 MB available), 2048 MB swap, root disk 1007 GB total / 946 GB available |
| systemd / Docker unit | `running` / active; four runner units active/enabled; 0 failed units |
| Git / gh | 2.53.0 / 2.108.0 |
| Node / npm | 24.24.0 / 11.21.3 |
| PHP / Composer | 8.5.4 / 2.9.5 |
| Python | 3.14.4 (`pip3` absent) |
| Docker / Compose | 29.1.3 / 2.40.3 |
| jq / curl / flock | 1.8.1 / 8.18.0 / 2.41.3 |
| MySQL | `mysql`/`mysqld` absent; service inactive |
| Playwright browser cache | absent from `ciadmin` PATH (`~/.cache/ms-playwright` missing) |
| Docker socket for `ciadmin` | permission denied on `/var/run/docker.sock` |

Consequences:

- `docs`, `lease`, `github-ops`, `frontend`, and `backend` CLI checks pass on MSI.
- `docker-cli` CLI check passes, but `docker_daemon` / `heavy-mysql` fails for `ciadmin` until the owner approves and implements a secure runner-user/Docker access design. `docker info` output is not evidence of images, containers or volumes.
- `heavy-mysql-native` fails (no native MySQL); `browser` fails (no Playwright cache/browsers).
- No Docker cleanup, volume/image deletion, package install, MySQL install or permission change was performed in this pass.

## 4. Mac target baseline — NOT VERIFIED

No Mac connection, command execution, installation or configuration read/write occurred. The Mac runbook records what the owner/operator must verify and install locally:

- macOS version, model, `uname -m` (arm64 vs x64), CPU/AVX capability, RAM, free disk, power/thermal constraints;
- UTM version (free tier only; no Pro purchase) and existing VM state;
- Ubuntu guest release/kernel/arch, systemd, time sync and updates;
- exact tool versions matching the manifest and architecture-specific compatibility (Docker images, Node native modules, PHP extensions, Playwright browsers, MySQL containers);
- architecture label truthfulness: never label arm64 as `X64`; shared routing must not assume x64.

See the [Mac/UTM self-hosted runner runbook](mac-utm-self-hosted-runner-runbook-2026-12-23.md). Every Mac item remains `NOT VERIFIED` until owner-present execution produces evidence.

## 5. Bootstrap procedure for a host (no side effects)

1. Read the project profile and the manifest.
2. Run `python3 scripts/toolchain_check.py --check --profile <needed-profile> --json` and save output without secrets.
3. Compare the output with the manifest and record gaps. Do not install "helpful extras".
4. If a tool must be installed or upgraded, prepare a separate reviewed change naming exact package/version/source, host, owner approval, verification command and rollback; execute only with required authorization.
5. Re-run the check and attach exact output/version evidence to the PR or handoff.
6. Keep project lockfiles committed (`package-lock.json`, `composer.lock` where applicable) so deterministic install commands (`npm ci`, `composer install --no-interaction` respecting lock) use the validated toolchain.

## 6. Change control

- Manifest changes are PR changes; updating observed versions does not mean a host was upgraded.
- Checker changes require tests and must not turn missing capabilities into false passes or silently skip missing tools.
- Node/Python/PHP version minima must remain compatible with project lockfiles; when a project needs a different version, record it in the project profile and evaluate compatibility before changing the shared baseline.
- Never weaken a job's tool requirements to make CI pass on an unprovisioned host.
