# Dual Workstation Baseline Audit — 2026-12-23

**Prepared:** 2026-12-23 (MSI local time, UTC+03:30)
**Snapshot window:** 12:42–13:02 local; runner/PR snapshot 12:53, OpenCode listener check 13:02
**Method:** read-only GitHub API (`gh`), local `git` state, MSI WSL2 read-only checks, local HTTP probe of the existing OpenCode loopback listener. No Mac access, no reboot, no Docker cleanup, no credential/secret read, no production/staging action, no merge/approval/close.
**Authority:** Owner's 2026-12-23 Dual Workstation Engineering Standard mission directive; official names **Telar Otragh Lab** and **Otragh**.

This is a dated evidence snapshot, not a live dashboard. Refresh GitHub/runners before making decisions.

## 1. Repository and PR state

| Repository | Default branch SHA (snapshot) | Open PRs relevant to this mission | Notes |
| --- | --- | --- | --- |
| `telar-lab/engineering-system` | `main` = `67de0bb7092fce824727f2dee9162d0d59aedb22` | #44 `ci/docs-quality-self-hosted-2026-12-21` @ `263de2620cdad16b6428b677a9ea6d9f11d61419` (CLEAN, Validate documentation SUCCESS); #43 Draft @ `a1b679a42c0861e03d65ddf7fe96a216eb8e645c` (naming standardized/pushed); #42 Draft DIRTY; #41 UNSTABLE; #40/#39/#34/#25 UNSTABLE | New mission branch `feat/dual-workstation-engineering-standard-2026-12-23` created off `origin/main` at `67de0bb7`; PR #43 left untouched except naming push. PR #44 proposes self-hosted docs routing; this mission branch also applies equivalent docs routing and adds the standard acceptance workflow; reconciliation is an owner decision. |
| `telar-lab/otragh` | `develop` = `32b75892b03302dca680eb81665aaecdd812bc77`; `main` = `f5dc318fea84b5a448dd99b1025d8f078aa25cff` | #296 @ `0e886ebd79b701f490778e65710e2b188bc93f57` CLEAN (MSI runner smoke); #294 @ `1c0f96bd9ec3ad419210dbbd1ca887acf3093d35` CLEAN (auth_socket progress); #293 @ `23783a0bc05f8db99ca79558dd3d85c3b5fce5a6` UNSTABLE (trusted-ref workflow boundaries); #290 Draft @ `3da85846c6d5c4875d4d3948aaa12d83636d6d13` UNSTABLE (private-runner native MySQL, gated by Issue #286); #288/#287/#283 Draft UNSTABLE | Issue #286 OPEN (28 comments; UTM/QEMU clocksource instability and runner idle behavior); Issue #295 OPEN (4 comments; Composer advisories exposed by MSI CI; patched lockfile artifact SHA-256 `81cc58e2613fd93fa4e0806feef8ca05c90fd503528beda6ab229aa7005802ae`, run `51021473944` SUCCESS, lockfile not committed, no PR). Local tree remains on `develop` at `d8dc3ac7` (not modified in this mission). |
| `telar-lab/hossein-mahdavi-services` (Dama) | `main` = `6e49e40ab1dfbee821df5b9577b42cce0fabeca3` | #61 @ `4d2edbd5fe4f8b33be56bf5d8f00aee87e7f949f` UNSTABLE (`Documentation integrity` SUCCESS, Vercel Preview Comments SUCCESS); #45 Draft DIRTY @ `863a42e79ab88b879759bb9e8ba09314cf3de989` (web/browser workflows still hosted); #62 new naming PR @ `a099574121821f699e5215d589f51648964b2dbd` | Naming PR #62 created off `origin/main`; Documentation integrity FAILURE and Vercel FAILURE at 09:24 UTC are hosted/external check failures, not code validation; local WSL validator passed 4 tests + docs validation on exact commit. |
| `telar-lab/sania-elevator-platform` | `main` = `6c6c5dee6c613baf473d503ff156b07abca48ab5` | #6 @ `d4dada282cb55c2c16377ce3c9ce077282a3ab42` CLEAN (self-hosted runner smoke); #5 @ `ee65037913e91a2884bfbce81f146d67e0337b70` CLEAN | No code/workflow changes made in this mission. |

## 2. Runner snapshot (12:53:15 local)

| Repository | Runner | ID | Status | Busy | Labels |
| --- | --- | --- | --- | --- | --- |
| engineering-system | msi-wsl-engineering-system | 21 | online | false | self-hosted, Linux, X64, linux-ci, msi, engineering-system |
| otragh | msi-wsl-otragh | 22 | online | false | self-hosted, Linux, X64, otragh, telar-msi, linux-ci, msi |
| otragh | telar-private-ci-otragh | 21 | offline | false | self-hosted, Linux, X64, otragh |
| hossein-mahdavi-services | msi-wsl-hossein-mahdavi-services | 21 | online | false | self-hosted, Linux, X64, linux-ci, msi, hossein-mahdavi-services |
| sania-elevator-platform | msi-wsl-sania-elevator-platform | 2 | online | false | self-hosted, Linux, X64, linux-ci, msi, sania-elevator-platform |

- MSI runners are repository-scoped and idle; Mac-associated Otragh runner `telar-private-ci-otragh` was offline.
- Machine-readable inventory fixture: `fixtures/runners/inventory-2026-12-23.json`.

## 3. Workflow audit

| Repository | Workflow reality (snapshot) | Gap / blocker |
| --- | --- | --- |
| engineering-system | `main` `docs-quality.yml` used `ubuntu-latest`; PR #44 changes to `[self-hosted, linux-ci, engineering-system]`; mission branch (PR #45) applies the same routing and adds `dual-workstation-standard.yml` on shared labels | Owner reconciliation of PR #44 vs PR #45; exact-SHA self-hosted runs on PR #45 succeeded (`51299870860`, `51299871148`) |
| otragh | `develop` workflows all `ubuntu-latest` (`backend-cpanel`, `backend-quality` MySQL 8.4 service, `frontend-cpanel`, `promote-production`, `staging-admin-auth-smoke`, `staging-admin-spa-auth-e2e`, `staging-live-origin-admin-auth-e2e`); PR #293 adds trusted-ref boundaries; PR #290 proposes self-hosted native MySQL/auth_socket + flock but Draft/gated | Not migrated; heavy/secret-bearing pseudo-parity unverified; Issue #286 open |
| hossein-mahdavi-services | `main` docs workflow `ubuntu-24.04`; PR #61 self-hosted docs; PR #45 adds hosted `web-quality`/`browser-quality` and docs `ubuntu-24.04` | Hosted workflows remain; browser/Playwright unavailable on MSI; Docker/MySQL unavailable on MSI for `ciadmin` |
| sania-elevator-platform | PR #6 self-hosted smoke `[self-hosted, linux-ci, sania-elevator-platform]`; PR #5 docs | Smoke was previously verified on the PR branch; no blind re-run; merge state not changed |

## 4. MSI WSL2 toolchain and environment (read-only)

- Host `DESKTOP-GNMT8VB`, Windows 10 Enterprise 22H2 build `19045.6456`; Ubuntu 26.04.1 LTS; kernel `6.18.58.1-microsoft-standard-WSL2`; `x86_64`; systemd running; Docker unit active; four runner units active/enabled; 0 failed units.
- 6 vCPU, 3878 MB RAM (3123 available), 2048 MB swap (0 used), root 1007 GB total / 946 GB available (2% used).
- Git 2.53.0, gh 2.108.0, Node 24.24.0, npm 11.21.3, PHP 8.5.4, Composer 2.9.5, Python 3.14.4 (`pip3` missing), Docker CLI 29.1.3, Compose 2.40.3, flock 2.41.3, curl 8.18.0, jq 1.8.1.
- Gaps: `mysql`/`mysqld` missing and service inactive; Playwright cache and Chromium/Firefox/Chrome missing from `ciadmin` PATH; `ciadmin` gets permission denied on `/var/run/docker.sock`. No installation, cleanup or permission change was attempted.
- Manifest/checker: `toolchain/manifest.json`, `scripts/toolchain_check.py`.

## 5. Mac/UTM state

- Mac was not connected to and no Mac command/installation/configuration was performed.
- Hardware, CPU/AVX, RAM, storage, macOS, UTM version, VM/Ubuntu state, toolchain, runner state, boot/headless behavior and architecture parity remain **NOT VERIFIED**.
- Existing `telar-private-ci-otragh` offline; Issue #286 host-side UTM reliability remains open.
- [Mac/UTM runbook](../mac-utm-self-hosted-runner-runbook-2026-12-23.md) updated to the 22-section documentation-only procedure; it is a plan, not evidence of execution.

## 6. Naming audit and corrections

- **engineering-system:** `main` had no legacy spelling. The prior readiness report/runbook on branch `docs/msi-workstation-readiness-2026-12-19` had legacy company spelling; commit `a1b679a42c0861e03d65ddf7fe96a216eb8e645c` standardized it to **Telar Otragh Lab** / **Otragh** and was pushed to that branch (PR #43).
- **Dama (`hossein-mahdavi-services`):** six active files had legacy company spelling on `main`; corrected semantically in branch `chore/official-company-name-2026-12-23`, commit `a099574121821f699e5215d589f51648964b2dbd`, PR #62:
  - `AGENTS.md`
  - `docs/00-project-overview/BASELINE-RECONCILIATION-REPORT.md`
  - `docs/00-project-overview/PROJECT-STATUS.md`
  - `docs/01-product/PROJECT-CHARTER.md`
  - `docs/03-design-system/DESIGN-SYSTEM-SPECIFICATION.md`
  - `docs/04-architecture/ENGINEERING-DELIVERY-BASELINE.md`
- **Otragh and Sania:** no legacy spelling found in active text files at audit. No history rewrite, repository rename or product identifier change was performed.
- Repository-wide re-scan executed after edits; results are recorded in the final report.

## 7. Task Lease state

- Implementation `scripts/task_lease.py` and tests `tests/test_task_lease.py` created in this mission branch.
- Local bare-remote two-process race test passed: 4 tests OK in MSI WSL; exactly one claimant wins, wrong/stale token rejected, expiry takeover and fencing verified, append-only audit history verified.
- **Live GitHub remote smoke test passed** (09:38 UTC): claim (`8a38a526...`, rev 1, active) → heartbeat (`59a782e1...`, rev 2) → release (`15e4dd8d...`, rev 3, released) for `task-key=engineering-system--mission-smoke-2026-12-23`; remote lease ref at `15e4dd8d...`; temporary token file deleted. Details in [Final Report](../38-dual-workstation-final-report-2026-12-23.md) §K and `docs/32-task-lease-standard.md` §6.

## 8. OpenCode and iPhone evidence

Read-only local probe at 13:02 local:

| Item | Evidence | Status |
| --- | --- | --- |
| OpenCode process | PID 9628 `opencode-cli`, start 2026-12-23 11:02:31 local; listener `127.0.0.1:28894` | Live process preserved; not restarted |
| Local HTTP `/` | HTTP 200, 15094 bytes | Server Running |
| Local HTTP `/api/session` | HTTP 401 (authentication required) | Expected unauthenticated response; does not prove iPhone auth |
| iPhone Server Running | Server local listener responds | **PASS** (server side only) |
| iPhone Network Reachable | Requires iPhone/network-side evidence; not tested this pass; no tunnel/firewall/pairing change | **NOT VERIFIED** |
| iPhone Authentication Successful | Requires physical iPhone evidence; not tested | **NOT VERIFIED** |
| iPhone Connection Verified | Requires physical iPhone end-to-end evidence; not tested | **NOT VERIFIED** |
| OpenCode S4U cold-boot proof | Requires owner-approved reboot + post-boot log inspection; no reboot performed | **NOT VERIFIED** |

No pairing link, QR, tunnel, portproxy, firewall or credential change was made. The existing OpenCode session/pairing was preserved.

## 9. Blockers and owner decisions

1. Owner review/approval of the Dual Workstation standard and Policy Register activation (POL-20 proposed).
2. Owner merge/reconciliation for engineering-system PR #44 vs mission branch workflow routing; GitHub hosted billing blocker for hosted checks.
3. Mac access by owner/operator physically present; Issue #286 reliability; Mac hardware/architecture/toolchain/parity evidence.
4. Docker daemon access for CI user, MySQL container/native capability, Playwright browser provisioning on approved hosts — requires owner-approved design; no cleanup/permission change authorized.
5. Otragh workflow migration and PR #290 activation only after security/trusted-ref review and issue resolution; Issue #295 lockfile/PR decision.
6. Dama PR #45 lockfile/browser/backend gaps and PR #61/#62 merge decisions.
7. OpenCode S4U cold-boot proof requires owner-approved reboot; iPhone network/auth/device evidence requires physical device testing without resetting pairing/QR/tunnels.
8. Prior backup/Docker/VHDX/Mesa cleanup decisions remain with owner; not re-executed or changed.
