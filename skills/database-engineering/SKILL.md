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
