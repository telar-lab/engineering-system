# Dual Workstation Engineering Standard

**Standard ID:** DWS-001
**Version:** 1.0.0 (draft for owner review)
**Prepared:** 2026-12-23
**Status:** Implemented on a branch for review; Policy Register activation PROPOSED — owner approval required
**Owner:** Mohammad Goli Talari — Company Engineering System Owner
**Applies to:** All Telar Otragh Lab projects and repositories, including current and future projects
**Implementation branch baseline:** `main` at `67de0bb7092fce824727f2dee9162d0d59aedb22`

> This standard is a working control proposal implemented under the owner's 2026-12-23 mission directive. It does not rewrite accepted policy by itself; until owner approval is recorded in the [Policy Register](15-policy-register.md), existing approved controls continue to apply. Nothing in this standard authorizes Production/Staging changes, deployment, spending, credential changes, merges or destructive actions.

## 1. Purpose

Operate MSI (Windows 10 + WSL2 Ubuntu) and Mac (Apple hardware with UTM Ubuntu) as one coherent Telar Otragh Lab engineering system:

- one shared toolchain baseline;
- one capability-based self-hosted CI contract;
- one atomic Task Lease coordination protocol;
- one portable handoff and project onboarding model;
- one reproducible acceptance and evidence framework.

Mac is documentation-only in this mission. No Mac connection, installation, command execution or configuration change was performed.

## 2. Official names and immutable identifiers

- Company name: **Telar Otragh Lab** — always, including company metadata, reports, profiles and active documents.
- Product name: **Otragh** — always for the product.
- Repository identifiers and URLs (for example `telar-lab/otragh`) are technical identifiers and must not be renamed.
- Git history must not be rewritten to hide old spelling. Active files, metadata, docs and reports are corrected semantically.
- No secret, token, password, OTP, private key, pairing link, QR code, tunnel address or customer data may be committed to any repository, issue, PR or prompt.

## 3. Workstation roles and boundaries

| Host | Current verified role | Limits and open items |
| --- | --- | --- |
| MSI `DESKTOP-GNMT8VB` — Windows 10 + WSL2 Ubuntu 26.04.1 LTS | Primary verified self-hosted CI host; four repository-scoped runners were online/idle at the 2026-12-23 snapshot (engineering-system, otragh, hossein-mahdavi-services, sania-elevator-platform) | 6 vCPU, ~3878 MB RAM, mechanical HDD; one heavy job at a time; Docker daemon access denied for `ciadmin`; no native MySQL; no Playwright browsers |
| Mac — Apple hardware + UTM | Intended second private Linux CI host for failover/parity; **NOT VERIFIED** | Not accessed in this mission; hardware, CPU/AVX, RAM, storage, UTM stability, boot behavior and runner state are unverified; existing `telar-private-ci-otragh` was offline; Issue #286 host-side UTM reliability open |

Non-negotiable compute boundary:

- All engineering compute (CI jobs, builds, tests, code generation, agent execution for company work) stays on MSI or Mac under company control.
- No GitHub-hosted runners, cloud build agents, paid runners, paid services or automatic cloud fallback.
- When no eligible self-hosted runner is online, GitHub Actions jobs wait in the queue. Adding a hosted fallback to avoid a queue is forbidden.
- New tunnels, inbound ports, firewall exposure, credential changes, pairing/QR resets and Mac actions are outside this standard and require separate exact owner approval.

## 4. Capability-based self-hosted CI

Shared workflow routing contract:

```yaml
runs-on: [self-hosted, linux-ci, <repository-name>]
```

- `self-hosted`, `linux-ci` and the repository name are required shared capability labels.
- Hosted labels (`ubuntu-*`, `windows-*`, `macos-*`) are forbidden.
- Device labels such as `msi`, `telar-msi`, `mac`, `mac-utm` are informational on runners only and forbidden in shared `runs-on` lists.
- Runs-on labels are capability selectors; architecture-specific jobs (`X64`, `arm64`), heavy Docker/MySQL jobs, browser jobs and secret-bearing jobs need verified capability and explicit manifests.
- Jobs must set `timeout-minutes`, minimal `permissions`, narrow triggers and `concurrency`. Actions are pinned to full commit SHAs.
- Repository-scoped runner registration only; never an organization runner; never copy `.credentials`, `.credentials_rsaparams` or runner config between hosts.
- Only trusted private-repository code runs on these runners. Secret-bearing, release and deployment jobs are restricted to trusted refs and never run from `pull_request`.
- Reusable templates: `templates/workflows/`.

Full contract and current migration state: [Capability-based Self-hosted CI](34-capability-self-hosted-ci.md).

## 5. Atomic Task Lease coordination

Before shared edits or work that another device/agent could race on:

1. Claim a lease for a repository-scoped task key.
2. Work only while holding a valid, non-expired lease token; heartbeat before TTL expiry.
3. Release with the same token when done or handing off.
4. If the lease expires, a new claimant may take over; the old holder is fenced out by token mismatch and incremented lease generation.

Lease state is stored as append-only commits on `refs/heads/task-leases/<task-key>` using Git compare-and-swap (`git push --force-with-lease`). Exactly one racing claimant wins because the Git server accepts only one ref update. No cloud lock service, external database or REST polling loop is used.

Full protocol, CLI usage and limits: [Task Lease Standard](32-task-lease-standard.md). Implementation: `scripts/task_lease.py`; tests: `tests/test_task_lease.py`.

## 6. Shared toolchain

- Versioned baseline: `toolchain/manifest.json`.
- Read-only check: `python3 scripts/toolchain_check.py --check --profile <profile> [--json]`.
- Profiles: `docs`, `lease`, `github-ops`, `frontend`, `backend`, `docker-cli`, `heavy-mysql`, `heavy-mysql-native`, `browser`.
- The check never installs, upgrades or modifies tools.
- MSI observed versions and explicit gaps are recorded in the manifest. Mac observations are `NOT VERIFIED`.
- A missing capability (Docker daemon access, MySQL, Playwright) is a blocker for that job class, never a reason to weaken tests or add hosted runners.

Details and bootstrap procedure: [Shared Toolchain and Bootstrap](33-shared-toolchain-and-bootstrap.md).

## 7. Project onboarding and handoff continuity

Every project (existing or future) records:

- a Project Engineering Profile;
- a capability manifest at `docs/engineering/capability-manifest.json`;
- self-hosted workflow(s) using capability labels;
- GitHub usage/CI record and control register;
- a current portable handoff at `docs/handoff/current.md`.

`scripts/validate_project_onboarding.py --root <project-root>` structurally validates required files, manifest validity, workflow capability labels, pinned actions, official naming and absence of credential-shaped material. Structural validation is not a compliance or runner-proof claim.

The future-project fixture under `project-onboarding/examples/future-project/` is executed by tests as a compatibility check. Details: [Project Handoff and Onboarding](35-project-handoff-and-onboarding.md).

## 8. Change control and non-negotiables

- All changes go through a branch and PR; never push directly to default branches.
- Do not merge, approve, close issues/PRs, deploy, alter Production/Staging, perform real payment/SMS, reboot/logoff, rotate/delete credentials, prune/delete Docker resources, delete backups, change Mac configuration, expose new tunnels/ports/firewalls, or reset pairing/QR without separate exact owner authorization.
- Do not weaken, delete, skip or bypass tests, audits, security gates or quality gates.
- Preserve existing OpenCode pairing/session and existing CI infrastructure; do not restart or reconfigure the live service for this standard.
- Unresolved items remain `PARTIAL` or `NOT VERIFIED`, never `PASS`.
- Evidence must state exact SHA, environment, timestamp and command/result; observations, decisions, proposals and unverified assumptions are distinguished.

## 9. Acceptance

Acceptance modes A–D, test matrix and evidence expectations are defined in [Acceptance Test Plan](36-dual-workstation-acceptance-test-plan.md). Results for this pass are recorded in the [Final Report](38-dual-workstation-final-report-2026-12-23.md).

## 10. Related records

- [ADR-0001 — Dual Workstation Engineering Standard](adr/ADR-0001-dual-workstation-engineering-standard.md)
- [Task Lease Standard](32-task-lease-standard.md)
- [Shared Toolchain and Bootstrap](33-shared-toolchain-and-bootstrap.md)
- [Capability-based Self-hosted CI](34-capability-self-hosted-ci.md)
- [Project Handoff and Onboarding](35-project-handoff-and-onboarding.md)
- [Acceptance Test Plan](36-dual-workstation-acceptance-test-plan.md)
- [Baseline Audit 2026-12-23](adoption/2026-12-23-dual-workstation-baseline-audit.md)
- [Mac/UTM runner runbook](mac-utm-self-hosted-runner-runbook-2026-12-23.md)
- [Final Report 2026-12-23](38-dual-workstation-final-report-2026-12-23.md)
- [Otragh Handoff 2026-12-23](handoffs/otragh-handoff-2026-12-23.md)
- [Policy Register](15-policy-register.md)
