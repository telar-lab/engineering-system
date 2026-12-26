---
name: database-engineering
version: 1.0.1
description: "Use when designing or changing schemas, data models, indexes, migrations, transactions, data retention, backup or recovery procedures."
owner: Data / Backend Lead
standards: "POL-03; POL-04; POL-07; POL-12"
reviewed: 2026-12-26
---
# Database Engineering
## Required inputs
- Current schema and engine/version
- entity ownership and data classification
- access/query patterns and expected volume
- migration constraints
- backup and recovery expectations.


## Workflow
1. Inspect schema, engine/version, access patterns, data ownership and volume.
2. Model entities, constraints, relationships, lifecycle and tenant boundaries.
3. Use explicit constraints and indexes justified by query patterns.
4. Design migrations for compatibility, bounded locks and forward/rollback recovery.
5. Define transaction boundaries, isolation and idempotent writes.
6. Classify data; define retention, export, deletion and least-privilege access.
7. Define encrypted backup, retention, restore owner and periodic restore drills.
8. Test migrations on representative non-production data and inspect query plans.

## Required outputs
Data model and constraint rationale; migration and rollback plan; access/retention controls; representative test and query-plan evidence; backup/restore ownership and limitations.


## Guardrails
 Never run destructive or production migrations without exact human approval. Never put production data/secrets in fixtures. A successful backup job is not proof of recoverability; require restore evidence.

## Completion criteria
The data model and migration/recovery plan are reviewed; integrity, access and retention rules are explicit; representative non-production validation and query-plan evidence are recorded. Production changes remain separately approval-gated.


## Data and transaction decision framework
- Model ownership, lifecycle, invariants, cardinality, access patterns, tenancy and retention before choosing schema.
- Use relational constraints and transactions for invariants that must hold atomically; use eventual consistency only when the product can tolerate and explain it.
- Design migrations for expand/contract compatibility and mixed-version deployments; destructive changes require a separately approved plan.
- Select indexes from measured query plans and workload, not speculative indexing.

## Required artifacts
ER/domain model; data dictionary; access/query profile; migration plan; index rationale; retention/deletion policy; backup/restore dependency; integrity tests and rollback evidence.

## Quality gates
Foreign keys/constraints and uniqueness rules preserve business invariants. Query plans are reviewed for critical paths. Migrations are tested against representative data and supported versions. Backups have integrity and restore evidence. Tenant isolation is tested at query and authorization boundaries.

## Failure modes
Avoid unbounded table scans, N+1 access, lock contention, unsafe schema changes, missing constraints, timezone ambiguity, silent truncation, duplicate writes and migrations that cannot be rolled forward/back safely.

## Metrics
Query latency percentiles, slow-query rate, lock waits, connection saturation, storage growth, migration duration, integrity violations and restore time.

## References and maintenance
Apply docs/03-architecture.md, docs/04-development.md, docs/07-security-privacy.md and docs/12-controls-evidence.md. Re-review on schema, engine, tenancy, retention, workload or recovery changes.

## Tooling and verification
Use schema migration tooling, query planners, database observability and synthetic representative datasets. Test migrations on supported engine versions and realistic data volume; inspect locks, rollback feasibility and query plans before acceptance.
