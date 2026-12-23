# Dual Workstation Acceptance Test Plan

**Standard ID:** DWS-006
**Version:** 1.0.0 (draft for owner review)
**Prepared:** 2026-12-23
**Related:** [Dual Workstation Standard](31-dual-workstation-engineering-standard.md) · [Final Report](38-dual-workstation-final-report-2026-12-23.md)

## 1. Status vocabulary

- **PASS** — executed with recorded command/run, exact SHA or environment snapshot, and observed result.
- **PARTIAL** — some required evidence exists, but a stated subset is missing.
- **NOT VERIFIED** — no sufficient evidence; never reported as PASS.
- **NOT RUN / BLOCKED** — intentionally not executed because of policy/authorization/no eligible runner.

Anything requiring Mac access, reboot, owner approval, physical iPhone, credentials or destructive/Production action remains **NOT VERIFIED** or **PARTIAL** until evidence exists.

## 2. Acceptance modes

### Mode A — Local/static protocol acceptance (MSI WSL2, no external compute)

Objective: prove the protocol, routing logic, toolchain check and onboarding compatibility are correct and deterministic.

| ID | Test | Command | Expected evidence |
| --- | --- | --- | --- |
| A1 | Documentation links/whitespace | `python3 scripts/validate_docs.py` | All Markdown validated, exit 0 |
| A2 | Task Lease race/fencing/expiry/audit | `python3 -m unittest discover -s tests -p 'test_task_lease.py' -v` | 4 tests OK; one winner/one conflict; stale tokens rejected |
| A3 | Capability routing and forbidden labels | `python3 -m unittest discover -s tests -p 'test_evaluate_runner_capabilities.py' -v` | 6 tests OK; simulated Mac failover works; hosted/device labels rejected |
| A4 | Toolchain checker behavior | `python3 -m unittest discover -s tests -p 'test_toolchain_check.py' -v` | 4 tests OK; missing/outdated fail; read-only |
| A5 | Future-project onboarding + compatibility | `python3 scripts/validate_project_onboarding.py --root project-onboarding/examples/future-project`; `python3 -m unittest discover -s tests -p 'test_project_onboarding.py' -v` | validator PASS; 6 tests OK |
| A6 | MSI docs/lease toolchain | `python3 scripts/toolchain_check.py --check --profile docs` and `--profile lease` | PASS; gaps for Docker/MySQL/Playwright recorded separately |
| A7 | All profile gaps on MSI | `python3 scripts/toolchain_check.py --check --profile all --json` | Expected FAIL only for unverified Docker daemon/native MySQL/Playwright; no false pass |
| A8 | Naming scan | `git grep -n -i -E '\botagh\b'` in active repos / WSL working trees | No legacy standalone spelling in active files (engineering-system, Otragh, Dama, Sania) |

### Mode B — MSI self-hosted GitHub Actions acceptance

Objective: prove capability-based routing executes on the verified MSI self-hosted runner on the exact PR SHA.

| ID | Test | Expected evidence |
| --- | --- | --- |
| B1 | `Validate documentation` workflow on PR head | Run ID, job ID, exact head SHA, runner `msi-wsl-engineering-system`, conclusion SUCCESS |
| B2 | `Dual Workstation standard acceptance` workflow on PR head | Run ID, job ID, exact head SHA, runner `msi-wsl-engineering-system`, all steps SUCCESS |
| B3 | Workflow routing audit | `runs-on` uses `[self-hosted, linux-ci, engineering-system]`; no hosted label in active engineering-system workflows |
| B4 | Hosted billing status | Remaining hosted-only checks/runs are recorded as FAILURE/BLOCKED due billing; not attributed to code |

### Mode C — Cross-project and dual-host parity (PARTIAL/NOT VERIFIED until evidence)

Objective: prove the same capability contract works across repositories and both hosts.

| ID | Test | Current status expectation |
| --- | --- | --- |
| C1 | Engineering-system MSI docs + acceptance | Mode B evidence |
| C2 | Sania smoke on MSI self-hosted runner | Previously verified on PR branch; live PR #6 state refreshed, not re-run blindly |
| C3 | Otragh backend/frontend self-hosted migration | NOT VERIFIED/BLOCKED: develop workflows still hosted; PR #290 gated by Issue #286; Docker/MySQL capability unverified on MSI |
| C4 | Dama docs/web/browser self-hosted migration | PARTIAL/BLOCKED: docs PR #61 pending; browser/backend capability missing on MSI; Dama naming PR #62 checks hosted-billing blocked |
| C5 | Mac UTM runner online + smoke SUCCESS on exact SHA | NOT VERIFIED: Mac not accessed; runbook only; Issue #286 open; existing runner offline |
| C6 | MSI→Mac failover using common labels | NOT VERIFIED on real hosts; protocol logic only simulated in A3 fixture |
| C7 | Queue behavior when no eligible runner online | NOT VERIFIED in this pass; policy forbids hosted fallback; direct offline-runner queue test not run |

### Mode D — Owner/physical/approval gates

Objective: ensure items requiring human/physical authority are not misreported as technical passes.

| ID | Item | Status |
| --- | --- | --- |
| D1 | Policy Register activation of POL-20/DWS standard | PROPOSED — owner approval required |
| D2 | Merge/approve standard PR and project PRs | NOT DONE — prohibited for agent |
| D3 | Mac hardware/AVX/RAM/storage + UTM/Issue #286 reliability | NOT VERIFIED — owner physically at Mac |
| D4 | OpenCode cold-boot S4U proof | NOT VERIFIED — requires owner-approved reboot and post-boot log inspection |
| D5 | iPhone four states: Server Running / Network Reachable / Authentication Successful / iPhone Connection Verified | Only Server Running recorded; other three NOT VERIFIED; no pairing/QR/tunnel reset |
| D6 | Docker daemon access for CI user, MySQL/Playwright capability on MSI or Mac | NOT VERIFIED — no permission/Docker/package changes authorized |
| D7 | GitHub billing/hosted check issue and owner decision on PR #44 vs this branch workflow change | OPEN — owner action |
| D8 | Staging/Production/release/payment/SMS/credentials/backup cleaning | NOT AUTHORIZED / NOT TOUCHED |

## 3. Test matrix and latest execution

The final execution results, exact commands, counts, run IDs, SHAs and UTC/local timestamps are recorded in the [Final Report — 2026-12-23](38-dual-workstation-final-report-2026-12-23.md). Mode A and Mode B are the acceptance basis for the standard's own branch; Modes C and D remain partial/unverified where stated.

## 4. Evidence hygiene

- Record exact SHA, runner name, run/job ID, environment and timestamp.
- Never include tokens, pairing links, QR codes, private keys, tunnel URLs or customer data.
- Do not convert an expected policy block into a pass by weakening tests or adding hosted runners.
- Re-run/refresh before final claims; dated snapshots are not live truth.
