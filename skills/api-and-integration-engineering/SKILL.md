---
name: api-and-integration-engineering
description: "Use when designing, implementing or reviewing APIs, webhooks, third-party integrations, payment/SMS/email gateways, identity federation or service contracts."
version: 1.0.0
owner: Backend / Integration Lead
reviewed: 2026-12-19
standards: "POL-03; POL-04; POL-07; POL-09"
---
# API & Integration Engineering

## Required inputs
System owners and authorization; API/provider documentation; schemas and versions; authentication model; data classification; rate/latency limits; failure semantics.

## Workflow
1. Verify provider identity, current official contract, account scope and permitted environment.
2. Define consumer/provider responsibilities, data minimization and trust boundaries.
3. Specify request/response schemas, versioning, errors, timeouts and compatibility.
4. Design authentication, secret storage, rotation ownership, least privilege and signature validation.
5. Make side effects idempotent; handle retries, deduplication, ordering and replay safely.
6. Validate webhook authenticity, timestamps, event IDs and out-of-order delivery.
7. Add bounded rate limiting, circuit breaking, queueing, observability and reconciliation.
8. Test contract, sandbox, malformed payload, provider outage and duplicate-event scenarios.
9. Document operational ownership, provider dependencies, incident contacts and fallback.

## Required outputs
Integration contract; data-flow/security notes; configuration inventory (no secret values); retry/idempotency policy; contract tests; runbook and provider limitations.

## Guardrails
Never assume a sandbox is production-equivalent. Never log tokens, payment data or personal payloads. No real payment, SMS/email, credential changes, paid provider activation or customer data export without exact approval.

## Completion criteria
The integration is contract-tested for success and failure paths, secrets are externalized, side effects are controlled and auditable, and provider limitations are documented.


## Contract and resilience design
- Prefer contract-first schemas with explicit compatibility and deprecation policy.
- Define authentication, authorization, scopes, secret ownership, signature verification and replay defense per provider.
- Specify timeout, retry, backoff, rate-limit, circuit-breaker and dead-letter behavior; retries must be idempotent.
- Define event identity, ordering, deduplication, reconciliation and recovery for asynchronous webhooks.
- Separate sandbox validation from production credentials and live side effects.

## Required artifacts
Provider capability/limit inventory; API contract and version; data-flow/security map; secret ownership; webhook state machine; idempotency/retry strategy; contract tests; reconciliation and provider-outage runbook.

## Quality gates
No integration is complete without verified current provider docs, least-privilege credentials, schema validation, signature checks where supported, duplicate/replay handling, timeout/error semantics, observability and sandbox tests. Real payment, SMS, email or account mutations require separate exact approval.

## Failure modes
Watch for webhook spoofing, replay, out-of-order events, duplicate charges/messages, hidden provider retries, API version drift, token leakage, rate-limit storms and unhandled provider outages.

## Metrics
Provider success/error rate, latency, retry and deduplication rate, webhook processing lag, reconciliation mismatch, quota consumption and incident frequency.

## References and maintenance
Use provider's current official API docs and changelog as the primary contract; apply docs/07-security-privacy.md, docs/05-quality.md and the standards register. Re-verify after provider version, authentication, pricing or webhook changes.

## Tooling and verification
Use official provider SDKs/specifications, OpenAPI/schema validation, webhook signature tooling, contract-test harnesses and sandbox simulators. Pin API versions and capture provider limits, sandbox gaps and rate-limit behavior in the integration record.
