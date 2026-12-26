---
name: devops-sre
version: 1.0.1
description: "Use when inspecting or changing environments, CI/CD, hosting, deployments, observability, reliability, backup/restore, capacity or operational readiness."
owner: Technical Lead / Operations Owner
standards: "POL-06; POL-12"
reviewed: 2026-12-26
---
# DevOps & SRE
## Required inputs
- Verified hosting/provider and environment inventory
- runtime and deployment path
- CI workflows
- access boundaries
- reliability, recovery and cost constraints.


## Workflow
1. Inventory environments, runtime, hosting limits, identities and deployment paths.
2. Keep configuration external; manage secrets through approved secret stores.
3. Build reproducible CI: lint, typecheck, tests, build, security and artifact provenance.
4. Define environment parity, approvals, promotion and rollback.
5. Instrument logs, metrics, traces, health checks and actionable alerts.
6. Define capacity, cost budgets, SLI/SLO, incident ownership and escalation.
7. Document backup scope, retention, encryption and restore procedure.
8. Run non-production recovery drills and record evidence.

## Required outputs
Verified environment inventory; CI/CD and promotion design; monitoring/alerting plan; backup/restore and rollback runbook; reliability/cost risks and evidence.


## Guardrails
 No production deployment, DNS/SSL/access mutation, spending or destructive infrastructure action without exact approval. Do not assume Vercel, Node process managers, SSH or cPanel capabilities; verify provider facts.

## Completion criteria
Environment and provider capabilities are verified; deployment, monitoring, backup/restore and rollback procedures are documented; operational checks and unresolved gaps are tied to the exact environment and version. No production action is implied.
