# Portable Engineering Handoff — Otragh

## Identity
- Project ID / name: OTRAGH-CORE / Otragh
- Repository URL: https://github.com/telar-lab/otragh
- Default branch: `develop` (production release path frozen; `main` is separate)
- Current working branch: not modified in this mission (remote `develop` used as canonical snapshot)
- Exact HEAD SHA (snapshot 2026-12-23 12:53 local): `develop` = `32b75892b03302dca680eb81665aaecdd812bc77`; `main` = `f5dc318fea84b5a448dd99b1025d8f078aa25cff`
- Project Profile version: OTRAGH-CORE profile in central `docs/projects/otragh.md` refreshed 2026-12-23; project-local adoption/handoff update is separate PR work in Otragh
- Handoff timestamp / timezone: 2026-12-23 (MSI local, UTC+03:30)
- Prepared by: Dual Workstation Engineering Standard mission (agent), with GitHub read-only evidence

## Current state
- Lifecycle stage: active development authorized; Staging/Production frozen and not touched
- Approved scope: bounded product development under project rules; this mission only prepared standards, manifests and handoff; no product code changed
- Explicitly prohibited / unauthorized actions: merge, approve/close PRs, close issues, Staging/Production deployment or QC dispatch, DB/backup/restore changes, cPanel/Cron/env change, real payment/SMS, spending, access/permission change, credential rotation, reboot, Docker cleanup, New tunnels/ports/firewalls
- Current Issue(s): #286 OPEN — `ops: investigate UTM/QEMU clocksource instability and runner idle behavior` (28 comments); #295 OPEN — `security: remediate Composer dependency advisories exposed by MSI CI` (4 comments; patched lockfile artifact SHA-256 `81cc58e2613fd93fa4e0806feef8ca05c90fd503528beda6ab229aa7005802ae`; run `51021473944` SUCCESS; lockfile not committed; no PR)
- Current PR(s) and dependency order:
  - #296 `ci/runner-smoke-msi-2026-12-21` @ `0e886ebd79b701f490778e65710e2b188bc93f57` — CLEAN (MSI runner smoke)
  - #294 `docs/ci-auth-socket-progress-2026-12-20` @ `1c0f96bd9ec3ad419210dbbd1ca887acf3093d35` — CLEAN
  - #293 `chore/ci-trusted-workflow-boundaries` @ `23783a0bc05f8db99ca79558dd3d85c3b5fce5a6` — UNSTABLE (trusted-ref workflow boundaries)
  - #290 `ci/private-runner-native-mysql-quality` @ `3da85846c6d5c4875d4d3948aaa12d83636d6d13` — Draft/UNSTABLE; self-hosted native MySQL quality is gated by Issue #286 and security/runtime review
  - #288/#287/#283 Draft/UNSTABLE product fixes, not part of this mission
- Relevant ADR(s): Otragh ADR-0001 (modular monolith, Laravel/Next/MySQL); central [ADR-0001 Dual Workstation](../adr/ADR-0001-dual-workstation-engineering-standard.md)
- Latest relevant CI/check run(s), exact SHA and result: develop workflows remain on `ubuntu-latest` and hosted Actions are billing-blocked/failing on the account; PR #293 last checks FAILURE/UNSTABLE; Issue #295 run `51021473944` SUCCESS (historical artifact evidence, not a committed fix)
- Tests actually run in this mission: none in Otragh; only read-only GitHub/git inspection; no code change
- Release/deployment state: not inferred from merge; Production/Staging frozen; no deployment

## Changes since previous handoff
- Change: Central Dual Workstation standard and project manifest/handoff prepared; Otragh naming scan found no legacy active spelling; no Otragh repository file or workflow changed in this mission.
- Commit / PR: central Engineering System PR #45, branch `feat/dual-workstation-engineering-standard-2026-12-23`, implementation commit `816f095ad9ea0c9c56e7e752d5927cb8db6342bf` (evidence-report docs commit follows); local WSL 20 tests OK; MSI self-hosted runs `51299870860` and `51299871148` SUCCESS on `msi-wsl-engineering-system`
- Evidence: `project-onboarding/current-projects/otragh/capability-manifest.json`; [Final Report](../38-dual-workstation-final-report-2026-12-23.md); [Capability CI](../34-capability-self-hosted-ci.md)

## Risks, blockers and dependencies
| ID | Description | Owner | Status | Impact | Unblock condition | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| OT-286 | UTM/QEMU clocksource instability and runner idle behavior; Mac-associated runner offline | Otragh/Technical owner + owner physically at Mac | OPEN | Blocks Mac/UTM reliability and Mac parity | Inspect/fix host-side UTM with owner-present evidence; no Mac access in this mission | Issue #286; runner snapshot `telar-private-ci-otragh` offline |
| OT-290 | Self-hosted native MySQL quality migration Draft; Docker daemon/MySQL capability unverified on MSI for CI user | Technical owner | BLOCKED / NOT VERIFIED | Heavy backend gate not runnable self-hosted yet | Security/trusted-ref review + verified MySQL/Docker capability on approved host; owner merge decision | PR #290; MSI toolchain evidence |
| OT-293 | Trusted workflow boundaries PR open/unstable | Technical owner | OPEN | Secret-bearing workflows still need trusted-ref controls | Reviewed fixes and owner decision | PR #293 |
| OT-295 | Composer advisories; patched artifact not committed as lockfile PR | Security/Technical owner | OPEN | Dependency supply-chain risk | Owner decision to open/approve remediation PR; never weaken audit gates | Issue #295; run `51021473944` |
| OT-CI | Develop workflows still `ubuntu-latest`; hosted billing blocked | Technical owner | PARTIAL | CI compute violates self-hosted target and hosted checks fail | Migrate per-workflow with capability manifest and exact-SHA MSI run; owner approval | `docs/34-capability-self-hosted-ci.md` |

## Decisions needed
| Decision | Decision owner | Options / recommendation | Deadline | Blocking? |
| --- | --- | --- | --- | --- |
| Approve/reject central Dual Workstation standard and POL-20 | Company Engineering System Owner | Review PR, approve Policy Register activation if acceptable | Before adoption | Yes for standard effectiveness |
| Resolve Issue #286 / Mac UTM reliability | Owner/Technical owner | Owner-present inspection and controlled fix on Mac | Before any Mac parity claim | Yes |
| Decide #290 / #293 / #296 and #295 remediation PR | Technical owner / Security owner | Review separately, keep Draft until checks/evidence complete | Per project release planning | Yes for CI/security closure |
| Provision Docker/MySQL capability or alternative approved host | Technical owner + Owner | Secure runner-user design with exact approval; no prune/delete | Before heavy self-hosted CI | Yes |

## Known limitations and unverified facts
- Otragh self-hosted CI parity is NOT VERIFIED; only runner smoke PR #296 and prior MSI MySQL evidence exist.
- Backend quality requiring MySQL/Docker has zero eligible runners in the current capability manifest evaluation against MSI snapshot.
- Mac/UTM state, hardware/architecture, and failover behavior are NOT VERIFIED; Issue #286 open.
- No Otragh product code, lockfile, workflow, environment or data was changed by this handoff.

## Next safe action
1. Owner reviews central standard and this handoff; no merge/deploy assumed.
2. For CI work: inspect PR #293/#290 with security review; do not enable secret-bearing or heavy self-hosted jobs until trusted-ref controls and Docker/MySQL capability are verified; keep Issue #286 open until evidence exists.
3. For Issue #295: decide on a focused branch/PR containing the lockfile remediation, preserving all tests/audits; do not commit credentials or bypass security gates.
4. Claim a Task Lease per [Task Lease Standard](../32-task-lease-standard.md) if two devices/agents may work the same Otragh task; keep token outside Git.
5. Update this handoff and project repository handoff with exact SHA/run evidence after each reviewed change.

## Evidence links
- Central standard: [Dual Workstation Engineering Standard](../31-dual-workstation-engineering-standard.md)
- Baseline audit: [2026-12-23 audit](../adoption/2026-12-23-dual-workstation-baseline-audit.md)
- Capability manifest fixture: `project-onboarding/current-projects/otragh/capability-manifest.json`
- Final report: [2026-12-23 final report](../38-dual-workstation-final-report-2026-12-23.md)
