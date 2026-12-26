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
