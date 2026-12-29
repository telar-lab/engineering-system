---
name: observability-engineering
description: "Use when the primary task is to create or improve operational visibility through logs, metrics, traces, profiling, SLO signals, dashboards, alerts or diagnostic coverage. Choose this for instrumentation and detection; optimizing a measured latency or throughput bottleneck belongs to performance-engineering."
version: 1.0.1
owner: SRE / Observability Lead
reviewed: 2026-12-26
standards: "POL-06; POL-08; POL-12; OpenTelemetry Semantic Conventions"
---
# Observability Engineering

## Scope
Design telemetry that lets operators understand system behavior and investigate unknown failures. Service ownership and incident command remain with SRE and incident management.

## Required inputs
- Service map, critical user journeys and dependency graph.
- Reliability objectives, risk class and operational ownership.
- Data sensitivity, retention, access and telemetry budget.
- Runtime/framework/provider capabilities and existing instrumentation.
- Incident history and known diagnostic gaps.

## Decision framework
Start from user-visible outcomes and failure hypotheses. Choose logs, metrics, traces and profiles according to the question each signal answers. Instrumentation must be proportionate, privacy-safe and useful for action.

## Workflow
1. Map critical journeys, service boundaries, dependencies and failure domains.
2. Define SLIs and candidate SLOs with owners, windows, exclusions and error-budget policy; obtain owner approval for targets.
3. Define telemetry naming, resource identity, correlation IDs and semantic conventions.
4. Instrument traces across service and asynchronous boundaries, preserving trace context.
5. Define metrics for traffic, errors, latency, saturation and business-critical outcomes.
6. Produce structured logs with severity, event identity and correlation; redact secrets and sensitive payloads.
7. Add profiling or continuous diagnostics only where they answer a demonstrated performance question.
8. Design dashboards around operational questions and service ownership, not vanity charts.
9. Create actionable alerts with thresholds, runbooks, deduplication, routing and noise controls.
10. Validate telemetry under success, failure, timeout, retry, overload and partial-outage scenarios.
11. Review telemetry cost, cardinality, sampling, retention and access continuously.

## Required outputs
Service/telemetry map; SLI/SLO definitions; instrumentation conventions; dashboard and alert catalogue; runbook links; privacy/retention decisions; coverage and cost report.

## Quality gates
Every critical service has owner, health signals, dependency visibility, actionable alerts and diagnostic runbooks. Alerts must map to a user or service impact and have a responder. Telemetry must not expose secrets or unnecessary personal data.

## Tooling and automation
Prefer vendor-neutral OpenTelemetry instrumentation where feasible. Verify semantic-convention stability and exporter support before pinning versions. Tool selection must account for retention, queryability, access control, cost and portability.

## Metrics
Critical journey telemetry coverage, alert precision, mean time to detect, diagnostic time, SLO burn, telemetry ingestion cost and high-cardinality series count.

## Failure modes
Avoid uncorrelated logs, missing async context, unbounded labels, alert storms, dashboards without owners, misleading averages and telemetry that records sensitive request bodies.

## Guardrails
Do not change production sampling, retention, alert routing or paid telemetry plans without required approval. Preserve incident evidence and apply privacy-by-design.

## Completion criteria
Critical journeys and dependencies are observable; signals are validated; alerts are actionable; dashboards/runbooks have owners; telemetry cost and data handling are understood.

## References and maintenance
Apply docs/06-release-operations.md, docs/08-incident-vulnerability.md, docs/12-controls-evidence.md, OpenTelemetry Semantic Conventions and the standards register. Re-review after runtime, telemetry schema, privacy, retention or SLO changes.
