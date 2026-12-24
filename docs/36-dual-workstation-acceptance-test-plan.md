# Dual Workstation Acceptance Test Plan

**Standard ID:** DWS-006
**Version:** 1.1.0 (amended 2026-12-24 for Active-Active hosts; draft for owner review)
**Prepared:** 2026-12-23; amended 2026-12-24
**Related:** [Dual Workstation Standard](31-dual-workstation-engineering-standard.md) · [Final Report](38-dual-workstation-final-report-2026-12-23.md) · [ADR-0001](adr/ADR-0001-dual-workstation-engineering-standard.md)

## 1. Status vocabulary

- **PASS** — executed with recorded command/run, exact SHA or environment snapshot, and observed result.
- **PARTIAL** — some required evidence exists, but a stated subset is missing.
- **NOT VERIFIED** — no sufficient evidence; never reported as PASS.
- **NOT RUN / BLOCKED** — intentionally not executed because of policy/authorization/no eligible runner.

## 2. Architecture under test

MSI and Mac/UTM are **equal Active-Active hosts**. Both must be able to run full quality, tests, build and release packaging jobs through shared capability labels. There is no Primary or Backup host and no job pin to a specific host. Independent jobs run in parallel; shared tasks are protected by a Task Lease (concurrency group) and fencing. Evidence must identify the real host: runner name, runner agent id, hostname, OS, kernel and machine fingerprint.

## 3. Acceptance modes

### Mode A — Local/static protocol acceptance (no external compute)

| ID | Test | Command | Expected evidence |
| --- | --- | --- | --- |
| A1 | Documentation links/whitespace | `python3 scripts/validate_docs.py` | All Markdown validated, exit 0 |
| A2 | Task Lease race/fencing/expiry/audit | `python3 -m unittest discover -s tests -p 'test_task_lease.py' -v` | Tests OK; one winner/one conflict; stale tokens rejected |
| A3 | Capability routing and forbidden labels | `python3 -m unittest discover -s tests -p 'test_evaluate_runner_capabilities.py' -v` | Tests OK; either host eligible through shared labels; hosted/device labels rejected |
| A4 | Toolchain checker behavior | `python3 -m unittest discover -s tests -p 'test_toolchain_check.py' -v` | Tests OK; missing/outdated fail; read-only |
| A5 | Future-project onboarding + compatibility | `python3 scripts/validate_project_onboarding.py --root project-onboarding/examples/future-project`; `python3 -m unittest discover -s tests -p 'test_project_onboarding.py' -v` | validator PASS; tests OK |
| A6 | Docs/lease toolchain | `python3 scripts/toolchain_check.py --check --profile docs` and `--profile lease` | PASS; gaps recorded separately |
| A7 | All profile gaps | `python3 scripts/toolchain_check.py --check --profile all --json` | Expected FAIL only for unverified capabilities; no false pass |
| A8 | Naming scan | `git grep -n -i -E '\\botagh\\b'` in active repos | No legacy standalone spelling in active files |

### Mode B — Self-hosted GitHub Actions acceptance (each host independently)

| ID | Test | Expected evidence |
| --- | --- | --- |
| B1 | Engineering-system docs workflow on trusted SHA | Run ID, job ID, exact SHA, conclusion SUCCESS, identity log matching the real host |
| B2 | Dual Workstation standard acceptance workflow on trusted SHA | Run ID, job ID, exact SHA, all steps SUCCESS |
| B3 | Workflow routing audit | `runs-on` uses shared labels only (`[self-hosted, linux-ci, engineering-system]` or `[self-hosted, Linux, X64, otragh]`); no hosted or device label; no global concurrency on independent quality jobs |
| B4 | Hosted billing status | Hosted-only checks remain FAILURE/BLOCKED due billing; not attributed to code |

### Mode C — Cross-project and dual-host Active-Active parity

| ID | Test | Status / expected evidence |
| --- | --- | --- |
| C1 | Engineering-system docs + acceptance on self-hosted host | PASS on MSI runner (Run #51299870860 / #51299871148, 2026-12-23); Mac execution of this repo not yet evidenced |
| C2 | Sania smoke on self-hosted runner | Previously verified on MSI; current status NOT REFRESHED |
| C3 | Otragh full quality on MSI | PASS: Run #51311649840 on `develop` SHA `fe92312a...`; Staging packaging Run #51312528550 SUCCESS |
| C4 | Otragh full quality on Mac/UTM | PARTIAL: Rootless Docker smoke Run #51594451736 SUCCESS; attempt 1 Run #51596691283 passed frontend and 397 backend tests, failed only on missing `rsync` (now installed: rsync 3.5.2, perl 5.40.1, shasum 6.04); attempt 2 Run #51596755507 on SHA `4e26c4fd...` in progress; PR #298 head Run #51608691859 queued |
| C5 | Otragh head parity through shared labels and identity step | NOT VERIFIED until current PR #298 head run is green and `Record runner identity` logs are matched to real host (runner name, agent id, hostname, machine fingerprint) |
| C6 | Failover (one host offline, other executes queued jobs) | PARTIAL: MSI was offline while Mac runner id 21 executed queued runs; full-gate pass on Mac still pending; protocol logic covered by A3 |
| C7 | Queue behavior when no eligible runner is online | NOT VERIFIED in this pass; policy forbids hosted fallback |
| C8 | Release task lease/fencing | Configured in Otragh `backend-cpanel.yml` (concurrency `backend-cpanel-release`, `cancel-in-progress: false`; fast-forward-only publish) and Task Lease unit tests pass locally; live concurrent release not exercised |

### Mode D — Owner/physical/approval gates

| ID | Item | Status |
| --- | --- | --- |
| D1 | Policy Register activation of POL-20/DWS standard | PROPOSED — owner approval required |
| D2 | Merge/approve standard PR and project PRs | OPEN — awaiting gates and owner decision |
| D3 | Mac/UTM hardware capacity and long-term host reliability | PARTIAL — host online with Rootless Docker, rsync 3.5.2 and 397 passing backend tests; long-term reliability observation continues in Issue #286 |
| D4 | OpenCode cold-boot S4U proof | NOT VERIFIED — requires owner-approved reboot |
| D5 | iPhone four states | Only Server Running recorded; other three NOT VERIFIED |
| D6 | Docker/MySQL/Playwright capability | PARTIAL — MSI Docker/MySQL used in Otragh Runs #51311649840/#51312528550; Mac Rootless Docker/MySQL used in Run #51596691283; Playwright browser capability NOT VERIFIED |
| D7 | Billing/hosted checks | OPEN — owner action |
| D8 | Staging/Production/release/payment/SMS/credentials/backup cleaning | NOT AUTHORIZED / NOT TOUCHED (Staging release only after gates and explicit dispatch) |

## 4. Evidence hygiene

- Record exact SHA, runner name and agent id, hostname, machine fingerprint, run/job ID and timestamp.
- Never include tokens, pairing links, QR codes, private keys, tunnel URLs or customer data.
- Do not convert an expected policy block into a pass by weakening tests or adding hosted runners.
- Re-run/refresh before final claims; dated snapshots are not live truth.
