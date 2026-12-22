---
name: data-analytics-engineering
description: "Use when designing analytics events, reporting datasets, operational dashboards, KPI definitions, data pipelines, experimentation measurement or data quality controls."
version: 1.0.0
owner: Data / Product Analytics Lead
reviewed: 2026-12-19
standards: "POL-02; POL-04; POL-07; POL-12"
---
# Data & Analytics Engineering

## Required inputs
Business questions; metric owners; data sources and permissions; event/domain model; privacy classification; reporting consumers and freshness needs.

## Workflow
1. Translate decisions into explicit questions and metrics before building dashboards.
2. Define canonical metric names, formulas, grain, denominator, exclusions, time zone and owner.
3. Map source events and entities; establish event naming, schema versioning and identity boundaries.
4. Minimize personal data; define consent, retention, access and aggregation thresholds.
5. Build reliable ingestion/transformation with idempotency, lineage, freshness and failure alerts.
6. Add validation for completeness, uniqueness, referential integrity, ranges and late/duplicate events.
7. Reconcile key metrics against source-of-truth operational records.
8. Design dashboards around decisions, not vanity metrics; disclose missingness and confidence.
9. Version schemas and annotate metric changes to prevent silent historical breaks.

## Required outputs
Metric dictionary; event/schema catalogue; lineage map; data-quality checks; dashboard specification; access/privacy rules.

## Guardrails
Never fabricate or silently redefine KPIs. Do not expose personal/customer-level data unnecessarily. Correlation is not causation; experiments require a valid design. No unauthorized export or use of sensitive data.

## Completion criteria
Metrics are reproducible and owned; lineage and data quality are visible; dashboards disclose freshness and limitations; privacy/access boundaries are enforced.
