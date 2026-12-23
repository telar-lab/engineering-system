---
name: dual-workstation-coordination
version: 1.0.0
owner: Engineering System Owner / Technical Authority
---
# Dual Workstation Coordination

Use this skill when working across MSI (WSL2) and Mac (UTM) or coordinating concurrent agents on shared tasks.

1. Read the [Dual Workstation Engineering Standard](../../docs/31-dual-workstation-engineering-standard.md) and the relevant project profile/handoff before acting.
2. Confirm the host and toolchain with `python3 scripts/toolchain_check.py --check --profile <profile>`; treat missing capability as a blocker, not a reason to use hosted runners or weaken gates.
3. For shared tasks, claim an atomic Task Lease with `scripts/task_lease.py`; never store the fencing token in Git, docs, prompts or logs. Heartbeat before TTL expiry and release with the same token.
4. Route only through capability labels `[self-hosted, linux-ci, <repository-name>]`; never add hosted labels or device labels to shared workflows.
5. For secret-bearing, release, deployment or heavy jobs, verify trusted-ref boundaries and host capability before activation; require explicit owner approval for external/consequential actions.
6. Update the project handoff with exact SHA, evidence, blockers, lease ref and next safe action.
7. Never connect to or change the Mac unless the owner/authorized operator is physically present and explicitly authorized; document-only runbook edits are allowed without Mac access.
8. Report Mac, reboot, billing, physical-device, Docker/MySQL/Playwright and approval items as PARTIAL/NOT VERIFIED unless exact evidence exists.

**Guardrails:** No hosted runners, cloud agents, paid services, auto-fallback, merges/approvals/closes, deployment, Production/Staging changes, credential changes, destructive Docker/backup actions, new tunnels/ports/firewalls, pairing/QR resets, Mac access without authority, or test/gate weakening from this skill.
