---
name: performance-engineering
description: "Primary owner for measuring, diagnosing and fixing a demonstrated runtime bottleneck: slow SQL, repeated API work, latency, throughput, Core Web Vitals, memory or load capacity. Traces and metrics are evidence inputs, not the task owner; choose observability-engineering only when the deliverable is telemetry, dashboards, SLOs or alerting rather than performance remediation."
version: 1.0.3
owner: Frontend / Backend / Platform Lead
reviewed: 2026-12-26
standards: "POL-03; POL-04; POL-05; POL-06"
---
# Performance Engineering

## Required inputs
User-visible performance goal; baseline and workload; exact environment/SHA; telemetry; resource and budget limits.

## Workflow
1. Define user-centric and system metrics: latency percentiles, throughput, error rate, Web Vitals, resource use and task completion.
2. Establish reproducible baseline, workload, environment, dataset and measurement window.
3. Trace the critical path across browser, network, application, database and external providers.
4. Identify bottlenecks using profiles, traces, query plans and resource metrics—not intuition alone.
5. Prioritize by user impact, frequency, cost and regression risk.
6. Optimize the narrowest proven bottleneck; avoid premature caching or architectural complexity.
7. Test realistic load, concurrency, cold/warm behavior and degradation boundaries.
8. Verify correctness, security, cache invalidation, tenant isolation and cost after optimization.
9. Record before/after evidence, variance, trade-offs and monitoring thresholds.

## Required outputs
Performance budget; baseline and workload; trace/profile evidence; prioritized findings; change and benchmark report; regression thresholds.

## Guardrails
Do not run load tests against third-party or production systems without authorization. Do not publish single-run results as universal guarantees. Caching must never leak private or tenant-scoped data.

## Completion criteria
A measurable bottleneck is improved against a reproducible baseline without correctness, security or reliability regression; limitations and ongoing monitoring are recorded.


## Performance budget and diagnosis
- Define user-centric budgets by route, device/network profile and critical interaction; include server/API/database and third-party dependency time.
- Establish reproducible baseline with exact SHA, environment, dataset, workload, cache state and measurement window.
- Profile before optimizing. Trace the critical path across browser, network, application, database and provider calls.
- Use representative load, stress, soak and spike tests in authorized non-production environments.

## Required artifacts
Performance requirements/budgets; baseline report; trace/profile evidence; workload model; bottleneck analysis; optimization change; before/after comparison; regression monitoring.

## Quality gates
Critical user journeys meet project-defined latency and responsiveness budgets under representative conditions. Improvements do not regress correctness, accessibility, security, privacy or reliability. Load tests have explicit scope, rate limits and authorization. Cache keys and tenant boundaries are reviewed.

## Failure modes
Avoid optimizing averages while tail latency degrades, synthetic benchmarks unlike real traffic, unbounded caching, caching private data globally, premature complexity and unapproved production load tests.

## Metrics
LCP/INP/CLS where applicable, API/database latency percentiles, throughput, error rate, saturation, memory/CPU, queue age, bundle size and cost per transaction.

## References and maintenance
Apply ISO/IEC 25010:2023, docs/05-quality.md, docs/06-release-operations.md, docs/13-metrics.md and the standards register. Re-test after runtime, dependency, data volume or infrastructure changes.

## Tooling and verification
Use browser profilers, distributed traces, load generators, database query plans and production-safe synthetic monitoring. Record workload, environment, warm/cold cache, dataset, concurrency and measurement method so before/after results are comparable.
