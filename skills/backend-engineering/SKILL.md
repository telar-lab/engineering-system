---
name: backend-engineering
version: 1.0.1
description: "Use when implementing or reviewing server-side APIs, domain logic, authorization, validation, integrations, background jobs, reliability or backend tests."
owner: Backend Lead
standards: "POL-03; POL-04; POL-05; POL-07"
reviewed: 2026-12-26
---
# Backend Engineering
## Required inputs
- Repository/runtime and framework versions
- existing API/domain conventions
- authentication and authorization model
- data ownership
- external integration contracts
- acceptance criteria.


## Workflow
1. Inspect runtime, framework, routes, domain services, persistence and deployment.
2. Define stable API contracts, validation, error semantics and versioning.
3. Keep business rules in domain/application layers, not transport handlers.
4. Enforce authentication, authorization and tenant/data ownership server-side.
5. Make retries safe with idempotency where needed; transact invariants.
6. Bound input, output, execution time, concurrency and resource use.
7. Add structured logs, correlation IDs, metrics and actionable health checks.
8. Test success, validation, authorization, concurrency and failure paths.

## Required outputs
API/domain contract; validation and authorization design; implementation and migration notes; tests for success/denial/failure paths; operational evidence and known limitations.


## Guardrails
 Never trust client-supplied identity, price, role or tenant. Do not log secrets or sensitive payloads. External side effects require explicit policy, retries and audit. Document breaking API changes.

## Completion criteria
The API/domain change has a documented contract, server-side authorization and validation, bounded failure behavior, relevant tests for success and denial/error paths, and an exact-SHA record of checks and known limitations.


## Domain and API decision framework
- Keep transport, application orchestration, domain rules and infrastructure concerns separated according to actual complexity.
- Model invariants and state transitions explicitly; enforce them transactionally at the authoritative server boundary.
- Define API compatibility, idempotency, pagination, filtering, error semantics, rate limits and versioning before exposing a contract.
- Choose synchronous request/response, background jobs, queues or events according to latency, durability, ordering and recovery requirements.
- Prefer a modular monolith until independent scaling, team ownership or reliability evidence justifies distributed services.

## Required implementation artifacts
Domain model and state transitions; API contract; authorization matrix; input/output schema; migration and rollback plan; integration failure matrix; test evidence; operational dashboard/runbook references.

## Quality gates
- Authentication and authorization are server-side, deny by default and checked on every sensitive object/action.
- Tenant, ownership and role context come from trusted server-side identity, never client claims.
- Input is validated at boundaries; output is bounded and sensitive fields are minimized.
- Transactions preserve domain invariants; retries and background jobs are idempotent where required.
- Timeouts, concurrency, resource limits, rate limits and downstream failure behavior are explicit.
- Logs are structured and correlated but redact secrets and personal/sensitive payloads.
- Tests cover success, invalid input, unauthorized access, cross-tenant access, concurrency, retries, partial failure and recovery.

## Failure modes
Watch for broken object-level authorization, mass assignment, race conditions, lost updates, duplicate side effects, unsafe deserialization, SSRF, injection, N+1 queries, unbounded jobs, hidden coupling and API changes that break existing clients.

## Tooling and measurement
Use contract/schema validation, static analysis, dependency scanning, database query plans, integration tests and tracing. Track API latency percentiles, error rate, saturation, job age/failure, database contention and support-impacting defects.

## References and maintenance
Apply docs/03-architecture.md, docs/04-development.md, docs/05-quality.md, docs/07-security-privacy.md, OWASP ASVS 5.0.0 where applicable and the current provider/API documentation. Re-review when auth, tenancy, external integrations, data classification or public API contracts change.

## Metrics
Track API latency percentiles, error and timeout rate, authorization denials, database contention, queue age, job retry/dead-letter rate, resource saturation and defect escape. Tie metrics to critical user outcomes and service ownership.
