# ADR-0001 — Dual Workstation Engineering Standard

- **ID:** ADR-0001 (Engineering System)
- **Title:** Dual Workstation Engineering Standard for MSI WSL2 and Mac UTM
- **Date:** 2026-12-23 (amended 2026-12-24 for Active-Active)
- **Status:** Proposed — implemented on a branch for owner review; Policy Register activation pending owner approval
- **Decision owner:** Mohammad Goli Talari — Company Engineering System Owner
- **Related work:** Engineering System PR #45; Otragh Issue #286; Otragh Issue #295; Otragh PR #298; Dama PR #61/#62; Sania PR #6

## Context and problem

Telar Otragh Lab engineering work runs on two company-owned hosts: MSI (WSL2 Ubuntu) and Mac (UTM Linux VM). Each host has repository-scoped self-hosted GitHub Actions runners. On 2026-12-24 the Mac runner `telar-private-ci-otragh` (runner id 21) was online and its rootless Docker path was verified by a real job; MSI runner `msi-wsl-otragh` (runner id 22) was offline in the latest snapshot and its earlier full quality run succeeded.

At the same time:

- most project workflows still target GitHub-hosted runners that are billing-blocked on this account;
- there is no shared capability routing contract, toolchain baseline, project onboarding bundle, or multi-device coordination protocol;
- concurrent agents on two devices could otherwise race on the same task or overwrite each other's release/heartbeat state;
- documentation contains legacy company/product spellings in a few repositories;
- handoff continuity depends on ad-hoc notes rather than a portable, evidence-based structure.

GitHub-hosted compute, cloud agents, paid runners and automatic cloud fallback are prohibited for this company. Work must run only on company-owned hardware, and when no self-hosted runner is online work must remain queued.

## Decision

Adopt the **Dual Workstation Engineering Standard** as the shared operating model for MSI and Mac as **equal Active-Active hosts**:

1. **Shared standard and ownership.** Central `telar-lab/engineering-system` owns the policy, Task Lease protocol, capability routing contract, toolchain manifest, onboarding bundle, reusable workflow templates and acceptance plan. Each project repository remains authoritative for its implementation, project-specific requirements and evidence.
2. **Official naming.** Company name is always **Telar Otragh Lab**; product name is always **Otragh**. Legacy active-document spellings are corrected semantically without changing repository identifiers such as `telar-lab/otragh` or Git history.
3. **Self-hosted capability routing.** Every shared workflow uses shared capability labels (`self-hosted`, `linux-ci`, `<repository-name>`). Hosted runner labels and device-specific labels (`msi`, `mac`, `telar-msi`, etc.) in shared `runs-on` lists are forbidden. Jobs are never pinned to MSI or Mac. Both hosts run full quality, tests, build and release packaging jobs; when one host is offline the other executes queued jobs. Jobs queue only when no eligible self-hosted runner is online; no hosted fallback is permitted.
4. **Trusted-ref boundaries.** Runners are repository-scoped; credentials are never copied between hosts or stored in Git. Secret-bearing, release and deployment jobs run only on trusted refs and never from `pull_request`. Private repositories only; untrusted fork code never runs on these runners.
5. **Atomic Task Lease and fencing.** Independent jobs run in parallel across hosts with no global lock. Shared tasks use `scripts/task_lease.py` with leases stored as append-only commits on `refs/heads/task-leases/<task-key>`; claims are compare-and-swap pushes (`--force-with-lease`), so exactly one claimant wins. A SHA-256 digest of a per-claim fencing token is stored; heartbeats extend TTL; expired or released leases can be taken over with a new token and higher lease generation; wrong or stale tokens are rejected; every accepted transition is auditable in Git history. Workflows also use task-scoped concurrency groups (no global concurrency) and fast-forward-only publish as a Git-level fence.
6. **Shared toolchain with honest gaps.** `toolchain/manifest.json` is the versioned baseline and `scripts/toolchain_check.py` is a read-only check (no installs). Observed gaps are recorded per host. Mac toolchain and full CI parity are recorded only with real run evidence.
7. **Host identity evidence.** Each workflow records runner name, runner agent id, hostname, OS, kernel and a short machine fingerprint so evidence ties to the real host, not only to a runner label.
8. **Project onboarding and compatibility.** New projects use the onboarding bundle and capability manifest under `project-onboarding/`, validated by `scripts/validate_project_onboarding.py`.
9. **Handoff continuity.** Each project keeps a portable handoff with exact SHA, branch, PR/Issue state, evidence, blockers, risks, next safe action and check timestamp.
10. **Acceptance honesty.** Acceptance is split into modes A–D and every unresolved item remains `PARTIAL` or `NOT VERIFIED`, never `PASS`.

## Alternatives considered

- **Stay with GitHub-hosted runners:** rejected. Hosted runners are prohibited by company policy and billing-blocked on this account. All compute must remain on MSI/Mac.
- **Single-device (MSI only) model:** rejected. It leaves no failover path and contradicts the two-host objective.
- **Primary/Backup host roles:** rejected. Roles create a restricted host and static pinning; both hosts are Active-Active and interchangeable through shared capability labels.
- **External lease service / cloud lock database:** rejected. It introduces external compute, credentials and availability dependencies outside the two hosts and may incur cost.
- **GitHub Issues/PR comments as a lease lock:** rejected. Comment creation is not atomic compare-and-swap and can race.
- **Duplicate workflow snippets per project:** rejected. Shared templates and a manifest-driven validator keep routing consistent while preserving project ownership.
- **Blindly enabling all heavy jobs on a host:** rejected. Capabilities must be verified with evidence before a host is claimed ready for heavy jobs.

## Consequences and trade-offs

- MSI and Mac are equal Active-Active hosts: when one host is offline the other continues queued work. Jobs queue only when neither eligible host is online, which is acceptable and preferable to hosted fallback.
- Task Lease operations require Git write access; lease state adds small refs under `task-leases/`. Rate-limit safety comes from Git protocol operations rather than REST polling.
- The lease protocol fences the shared-task claim; side-effect-producing systems still need their own idempotency and authorization controls. Git fast-forward-only push provides the final publish fence.
- The standard is implemented on a branch and is **not effective policy** until owner review/approval and merge; existing approved controls remain in force meanwhile.
- Active workflows in projects remain partly hosted until each is migrated and verified per project; this ADR does not silently change them.
- Host reliability items (Issue #286) and any unverified capability remain recorded as open risks, not assumed passes.

## Security, privacy, cost and operations

- No hosted runners, paid services, cloud agents or paid runners are introduced; self-hosted runners are repository-scoped on company hardware.
- No new tunnels, inbound ports, firewall exposure, credentials, credential rotation or pairing resets are introduced.
- No sudo, Docker-group membership or rootful Docker permission is granted to runner users. Mac rootless Docker runs with the runner user's own socket.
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
- Otragh Active-Active CI PR: https://github.com/telar-lab/otragh/pull/298
- Rootless Docker smoke on Mac: https://github.com/telar-lab/otragh/actions/runs/51594451736
- Implementation: `scripts/task_lease.py`, `tests/test_task_lease.py`, `scripts/evaluate_runner_capabilities.py`, `scripts/toolchain_check.py`, `scripts/validate_project_onboarding.py`, `toolchain/manifest.json`, `project-onboarding/`, `templates/workflows/`

## Review trigger

Owner review before Policy Register activation; immediate review if host state changes, Issue #286 changes state, runner labels change, a hosted workflow is re-enabled, a security incident occurs, or heavy/browser workload capacity is verified on either host.
