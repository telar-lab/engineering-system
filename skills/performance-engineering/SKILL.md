---
name: performance-engineering
description: "Use when diagnosing or improving application performance, Core Web Vitals, API latency, database query cost, throughput, memory or load capacity."
version: 1.0.0
owner: Frontend / Backend / Platform Lead
reviewed: 2026-12-19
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
