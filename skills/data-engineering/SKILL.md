---
name: data-engineering
description: "Use when building or operating production data ingestion, transformation, orchestration, warehouse/lakehouse pipelines, data contracts, lineage or data-platform reliability."
version: 1.0.0
owner: Data Engineering Lead
reviewed: 2026-12-26
standards: "POL-04; POL-07; POL-12; ISO/IEC 25010:2023"
---
# Data Engineering

## Scope
Own reliable movement, transformation, storage organization and lifecycle of data across systems. Business metric definitions belong to data analytics; transactional schema ownership belongs jointly with database engineering.

## Required inputs
- Business data use cases, source systems and data owners.
- Data classifications, jurisdictions, access permissions and retention rules.
- Volume, velocity, freshness, latency and availability expectations.
- Source contracts, schemas, identifiers and change-notification mechanisms.
- Target architecture, budget and recovery constraints.

## Decision framework
Choose batch, micro-batch or streaming from freshness and operational-cost requirements. Prefer the simplest architecture that meets verified workload needs. Select warehouse, lakehouse or operational stores based on query, governance and lifecycle requirements, not fashion.

## Workflow
1. Inventory sources, owners, permissions, formats, data contracts and criticality.
2. Define canonical entities, event time, processing time, identity, schema evolution and data ownership.
3. Design ingestion with checkpointing, idempotency, deduplication, replay and bounded retries.
4. Define transformation layers, business logic ownership, reproducibility and dependency graph.
5. Implement orchestration with scheduling, backfills, concurrency controls and failure isolation.
6. Add data contracts and automated checks for schema, completeness, uniqueness, validity, freshness and referential integrity.
7. Preserve lineage from source through transformations to downstream consumers and metrics.
8. Design partitioning, retention, deletion propagation, encryption and least-privilege access.
9. Test late, duplicated, malformed, missing, reordered and breaking-change data.
10. Operate with freshness, volume, failure, cost and recovery monitoring; document replay and restore procedures.

## Required outputs
- Source inventory and data-flow diagram.
- Data contracts, schema/version policy and lineage map.
- Pipeline architecture and orchestration/dependency specification.
- Data-quality rules, test evidence and failure/replay runbook.
- Access, retention, deletion and recovery plan.
- Cost/freshness/reliability baseline and ownership record.

## Quality gates
No pipeline is accepted without named source owners, permission checks, schema evolution policy, idempotent/replay-safe behavior, automated quality checks, lineage, failure alerting and documented recovery. Define project-specific freshness and availability targets before implementation.

## Tooling and automation
Evaluate connectors, schedulers, transformation frameworks, catalogues and observability tools against workload, security, portability, operational burden and cost. Pin versions and test provider-specific semantics.

## Metrics
Freshness SLI, successful pipeline rate, data-quality failure rate, late/duplicate event rate, recovery/replay duration, lineage coverage and cost per processed unit.

## Failure modes
Watch for silent schema drift, partial loads, non-idempotent retries, timezone errors, unbounded backfills, hidden PII propagation, orphaned datasets and metrics whose source lineage is unknown.

## Guardrails
Never bypass source permissions, privacy controls or retention requirements. Do not export production data into unapproved tools. Destructive replay, deletion or migration requires exact approval and a recovery plan.

## Completion criteria
The pipeline is reproducible, observable, permission-aware, quality-tested and recoverable; owners and operational targets are explicit; evidence is linked to the exact implementation SHA.

## References and maintenance
Apply docs/03-architecture.md, docs/04-development.md, docs/07-security-privacy.md, docs/12-controls-evidence.md, ISO/IEC 25010:2023 and the current source/platform documentation. Re-review on source schema, workload, retention, access or data-platform changes.
