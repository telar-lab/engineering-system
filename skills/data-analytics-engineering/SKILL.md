---
name: data-analytics-engineering
description: "Use when designing analytics events, semantic metric models, reporting datasets, operational dashboards, KPI definitions or experimentation measurement on governed data pipelines."
version: 1.0.2
owner: Data / Product Analytics Lead
reviewed: 2026-12-27
standards: "POL-02; POL-04; POL-07; POL-12"
---
# Data & Analytics Engineering

## Scope
Own analytics instrumentation, semantic/metric models, decision-oriented reporting and measurement quality. `data-engineering` owns platform ingestion, orchestration, raw/curated data movement, data contracts and pipeline reliability; `database-engineering` owns transactional schema/integrity; business/product owners approve metric meaning. Analytics datasets are not the official financial ledger.

## Required inputs
Business questions; metric owners; data sources and permissions; event/domain model; privacy classification; reporting consumers and freshness needs.

## Workflow
1. Translate decisions into explicit questions and metrics before building dashboards.
2. Define canonical metric names, formulas, grain, denominator, exclusions, time zone and owner.
3. Map source events and entities; establish event naming, schema versioning and identity boundaries.
4. Minimize personal data; define consent, retention, access and aggregation thresholds.
5. Build analytics-specific transformations and semantic models on top of governed data pipelines; coordinate ingestion, orchestration and replay ownership with data-engineering.
6. Add validation for completeness, uniqueness, referential integrity, ranges and late/duplicate events.
7. Reconcile key metrics against source-of-truth operational records.
8. Design dashboards around decisions, not vanity metrics; disclose missingness and confidence.
9. Version schemas and annotate metric changes to prevent silent historical breaks.

## Required outputs
Metric dictionary; event/schema catalogue; analytics semantic models; source-to-metric lineage; data-quality checks; dashboard specification; access/privacy rules.

## Guardrails
Never fabricate or silently redefine KPIs. Do not expose personal/customer-level data unnecessarily. Correlation is not causation; experiments require a valid design. No unauthorized export or use of sensitive data.

## Completion criteria
Metrics are reproducible and owned; lineage and data quality are visible; dashboards disclose freshness and limitations; privacy/access boundaries are enforced.


## Analytics and metric governance
- Begin with the business decision and define the metric before selecting a chart or dashboard.
- Specify metric owner, formula, numerator/denominator, grain, cohort, time window, timezone, exclusions and freshness.
- Distinguish event time from processing time; define identity resolution and anonymous-to-known transitions carefully.
- Separate operational reporting, product analytics and financial/accounting records; never treat analytics as the official ledger.

## Required artifacts
Event taxonomy; metric dictionary; tracking plan; source-to-metric lineage; dashboard specification; data-quality checks; experiment measurement plan; privacy/retention assessment.

## Quality gates
Every decision-critical metric has a definition, owner, source lineage, denominator, freshness and quality checks. Dashboards disclose stale or incomplete data. Event schemas are versioned and backward-compatible. Personal data is minimized and access-controlled.

## Failure modes
Avoid double-counting, inconsistent definitions, survivorship bias, attribution errors, timezone mismatches, missing events, denominator drift and dashboards that silently mix test and production data.

## Metrics
Event completeness, schema validity, metric freshness, reconciliation variance, dashboard adoption and decision latency.

## References and maintenance
Apply docs/13-metrics.md, docs/07-security-privacy.md, docs/12-controls-evidence.md, data-engineering and the standards register. Review when source systems, event schemas, business definitions or privacy requirements change.

## Tooling and verification
Use versioned event schemas, analytics SDKs, warehouse queries, metric catalogues and dashboard-as-code where supported. Validate events in staging and reconcile critical metrics to authoritative source records before operational or financial decisions.
