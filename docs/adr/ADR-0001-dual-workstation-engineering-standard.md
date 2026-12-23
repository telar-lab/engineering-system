# ADR-0001 — Dual Workstation Engineering Standard

- **ID:** ADR-0001 (Engineering System)
- **Title:** Dual Workstation Engineering Standard for MSI WSL2 and Mac UTM
- **Date:** 2026-12-23
- **Status:** Proposed — implemented on a branch for owner review; Policy Register activation pending owner approval
- **Decision owner:** Mohammad Goli Talari — Company Engineering System Owner
- **Related work:** Engineering System issue/PR for the 2026-12-23 Dual Workstation Engineering Standard mission; Otragh Issue #286; Otragh Issue #295; Dama PR #61/#62; Sania PR #6

## Context and problem

Telar Otragh Lab engineering work currently runs on one verified private host: MSI with WSL2 Ubuntu and four repository-scoped self-hosted GitHub Actions runners. A second host (Mac with UTM) exists as an intended private Linux CI host, but Mac state, hardware capacity, UTM reliability and runner parity are unverified; the existing Otragh Mac runner `telar-private-ci-otragh` is offline and Issue #286 remains open for host-side UTM reliability.

At the same time:

- most project workflows still target GitHub-hosted runners that are billing-blocked on this account;
- there is no shared capability routing contract, toolchain baseline, project onboarding bundle, or multi-device coordination protocol;
- concurrent agents on two devices could otherwise race on the same task or overwrite each other's release/heartbeat state;
- documentation contains legacy company/product spellings in a few repositories;
- handoff continuity depends on ad-hoc notes rather than a portable, evidence-based structure.

GitHub-hosted compute, cloud agents, paid runners and automatic cloud fallback are prohibited for this company. Work must run only on company-owned hardware, and when no self-hosted runner is online work must remain queued.

## Decision

Adopt the **Dual Workstation Engineering Standard** as the shared operating model for MSI (primary verified WSL2 host) and Mac (UTM host, documentation-only until an owner-present operator executes the runbook and records evidence):

1. **Shared standard and ownership.** Central `telar-lab/engineering-system` owns the policy, Task Lease protocol, capability routing contract, toolchain manifest, onboarding bundle, reusable workflow templates and acceptance plan. Each project repository remains authoritative for its implementation, project-specific requirements and evidence.
2. **Official naming.** Company name is always **Telar Otragh Lab**; product name is always **Otragh**. Legacy active-document spellings are corrected semantically without changing repository identifiers such as `telar-lab/otragh` or Git history.
3. **Self-hosted capability routing.** Every shared workflow uses the capability labels `self-hosted`, `linux-ci` and `<repository-name>`. Hosted runner labels and device-specific labels (`msi`, `mac`, etc.) in shared `runs-on` lists are forbidden. Device labels remain informational on runners only. Jobs queue when no eligible self-hosted runner is online; no hosted fallback is permitted.
4. **Trusted-ref boundaries.** Runners are repository-scoped; credentials are never copied between hosts or stored in Git. Secret-bearing, release and deployment jobs run only on trusted refs and never from `pull_request`. Private repositories only; untrusted fork code never runs on these runners.
5. **Atomic Task Lease.** Shared task coordination uses `scripts/task_lease.py` with leases stored as append-only commits on `refs/heads/task-leases/<task-key>`. Claims are compare-and-swap pushes (`--force-with-lease`) that are atomic at the Git server: exactly one claimant wins. A SHA-256 digest of a per-claim fencing token is stored; the token itself is shown once and kept outside Git. Heartbeats extend TTL; expired or released leases can be taken over with a new token and incremented lease generation; heartbeat/release with a wrong or stale token is rejected; every accepted transition is auditable in Git history. No external lease service, cloud compute or REST polling loop is used.
6. **Shared toolchain with honest gaps.** `toolchain/manifest.json` is the versioned baseline and `scripts/toolchain_check.py` is a read-only check (no installs). MSI observed values are recorded with explicit gaps (Docker socket denied for `ciadmin`, no native MySQL, no Playwright cache, no `pip3`). Mac toolchain state is NOT VERIFIED.
7. **Project onboarding and compatibility.** New projects use the onboarding bundle and capability manifest under `project-onboarding/`, validated by `scripts/validate_project_onboarding.py`; a future-project fixture plus automated tests prove structural compatibility without pretending a real deployment or runner exists.
8. **Handoff continuity.** Each project keeps a portable handoff with exact SHA, branch, PR/Issue state, evidence, blockers, risks, next safe action and check timestamp. Otragh handoff is recorded for this pass.
9. **Acceptance honesty.** Acceptance is split into modes A–D and every unresolved Mac, reboot, owner-approval, billing or physical-device item remains `PARTIAL` or `NOT VERIFIED`, never `PASS`.

## Alternatives considered

- **Stay with GitHub-hosted runners:** rejected. Hosted runners are prohibited by company policy and billing-blocked on this account. All compute must remain on MSI/Mac.
- **Single-device (MSI only) model:** rejected as a target architecture; it leaves no failover path and contradicts the two-host objective. MSI remains the only verified host today, so Mac work stays `NOT VERIFIED`.
- **External lease service / cloud lock database:** rejected. It introduces external compute, credentials and availability dependencies outside the two hosts and may incur cost.
- **GitHub Issues/PR comments as a lease lock:** rejected. Comment creation is not atomic compare-and-swap and can race; it also depends on REST rate limits and mutable comments.
- **Duplicate workflow snippets per project:** rejected. Shared templates and a manifest-driven validator keep routing consistent while preserving project ownership.
- **Blindly enabling all heavy jobs on Mac/MSI:** rejected. Docker/MySQL/Playwright capabilities are unverified and must not be claimed or activated without evidence.

## Consequences and trade-offs

- MSI remains a single point of failure until Mac parity is proven; jobs queue when MSI is offline, which is acceptable and preferable to hosted fallback.
- Task Lease operations require Git write access and credential helpers already used for pushing branches; lease state adds small refs under `task-leases/`. Rate-limit safety comes from using Git protocol operations rather than REST polling.
- The lease protocol does not itself execute jobs or fence external side effects; agents must claim before work and stop if they cannot heartbeat or verify ownership. Side-effect-producing systems still need their own idempotency/authorization controls.
- The standard is implemented on a branch and is **not effective policy** until owner review/approval and merge; existing approved controls remain in force meanwhile.
- Active workflows in Otragh, Dama and Sania remain partly hosted until each is migrated and verified per project; this ADR does not silently change them.
- Mac/UTM, Issue #286, Docker access, MySQL, Playwright, OpenCode cold boot and iPhone connectivity remain unverified and are recorded as blockers, not glossed over.

## Security, privacy, cost and operations

- No hosted runners, paid services, cloud agents or paid runners are introduced; self-hosted runners are repository-scoped on company hardware.
- No new tunnels, inbound ports, firewall exposure, credentials, credential rotation or pairing resets are introduced. Mac is not connected to in this mission.
- Lease tokens are high-entropy random values generated with `secrets.token_hex(32)`, stored only as SHA-256 digests in lease commits and optionally in a `0600` token file outside the repository; tokens are never committed or logged by the script.
- Runner credentials remain on their own host; cross-host credential copying is forbidden.
- Toolchain checks are read-only; no installation, Docker cleanup, backup deletion or reboot is performed.

## Evidence and links

- [Dual Workstation Engineering Standard](../31-dual-workstation-engineering-standard.md)
- [Task Lease Standard](../32-task-lease-standard.md)
- [Shared Toolchain and Bootstrap](../33-shared-toolchain-and-bootstrap.md)
- [Capability-based Self-hosted CI](../34-capability-self-hosted-ci.md)
- [Project Handoff and Onboarding](../35-project-handoff-and-onboarding.md)
- [Acceptance Test Plan](../36-dual-workstation-acceptance-test-plan.md)
- [Baseline Audit 2026-12-23](../adoption/2026-12-23-dual-workstation-baseline-audit.md)
- [Final Report 2026-12-23](../38-dual-workstation-final-report-2026-12-23.md)
- Implementation: `scripts/task_lease.py`, `tests/test_task_lease.py`, `scripts/evaluate_runner_capabilities.py`, `scripts/toolchain_check.py`, `scripts/validate_project_onboarding.py`, `toolchain/manifest.json`, `project-onboarding/`, `templates/workflows/`

## Review trigger

Owner review before Policy Register activation; immediate review if Mac access is obtained, Issue #286 changes state, runner labels change, a hosted workflow is re-enabled, a security incident occurs, or heavy/browser workload capacity is verified on either host.
