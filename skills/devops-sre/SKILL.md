---
name: devops-sre
version: 1.0.3
description: "Use when inspecting or changing environments, CI/CD, hosting, deployments, observability, reliability, backup/restore, capacity or operational readiness."
owner: Technical Lead / Operations Owner
standards: "POL-06; POL-12"
reviewed: 2026-12-27
---
# DevOps & SRE

## Scope
Own service delivery operations, deployment/reliability engineering and operational readiness for the applications and environments in scope. `platform-engineering` owns reusable internal developer-platform capabilities; `observability-engineering` owns telemetry architecture and signal conventions; `backup-and-disaster-recovery` owns detailed backup/restore strategy and drills. Coordinate these capabilities without duplicating their specialist methods.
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


## Reliability and deployment decision framework
- Define service criticality, user-facing SLIs and owner-approved SLOs before selecting availability mechanisms.
- Choose deployment topology from verified provider capabilities, team operations and recovery requirements.
- Prefer immutable, reproducible artifacts and promotion of the same artifact between environments.
- Use progressive delivery, canary or blue/green only when the platform supports safe measurement and rollback.
- Treat backup, restore and rollback as separate controls; a backup job success is not restore evidence.

## Required operational artifacts
Environment inventory; configuration/secret ownership map; CI/CD workflow; artifact provenance; deployment/promotion plan; service SLI/SLO; alert/runbook catalogue; capacity and cost plan; backup/restore and rollback evidence.

## Quality gates
- CI runs on the exact candidate SHA on the policy-approved runner class.
- Secrets are not stored in repository files or exposed to untrusted workflows.
- Production changes have exact human authorization, preflight checks, rollback path and post-change verification.
- Critical services have actionable alerts, health signals, service owner and incident runbook.
- Backup restore is tested in an authorized isolated environment and recovery objectives are measured.
- Resource limits, dependency health, capacity and cost are monitored.

## Failure modes
Avoid mutable snowflake servers, manual undocumented deployments, secrets in CI logs, alert fatigue, untested rollback, hidden configuration drift, single points of failure and unbounded resource consumption.

## Tooling and measurement
Select CI/CD, infrastructure-as-code, telemetry, secrets and deployment tools from verified provider support and company policy. POL-19 requires GitHub-hosted standard runners for engineering CI; do not propose local/self-hosted runners as an alternative. Track deployment frequency, change lead time, change failure rate, failed deployment recovery time, SLO attainment, toil and cost with DORA-style system-level interpretation.

## Metrics
Availability and latency SLOs, deployment lead time, change failure rate, recovery time, alert precision, toil, capacity headroom, restore-test success and cost per service/user.

## References and maintenance
Apply docs/06-release-operations.md, docs/12-controls-evidence.md, docs/30-github-usage-and-ci-cost-control.md, docs/31-agent-operating-and-api-efficiency.md, POL-19, OpenTelemetry conventions and DORA guidance. Review after incidents, provider/runtime changes, policy changes or recovery-test failures.
