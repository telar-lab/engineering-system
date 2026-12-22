---
name: cost-and-resource-optimization
description: "Use when measuring or reducing infrastructure, cloud, model, API, CI, storage, vendor or engineering resource costs without degrading required quality."
version: 1.0.0
owner: Technical Lead / Business Operations
reviewed: 2026-12-19
standards: "POL-19; POL-20; POL-06; POL-09"
---
# Cost & Resource Optimization

## Required inputs
Cost objective and budget owner; provider billing/usage evidence; workload and quality baseline; contract/retention constraints; authorized scope.

## Workflow
1. Identify the cost decision and distinguish fixed, variable, usage-based and hidden operational costs.
2. Retrieve the smallest authoritative usage/billing evidence for the relevant period; record currency, unit, time window and source.
3. Attribute costs to project, environment, workload, provider and business outcome where possible.
4. Include API calls, retries, polling, CI minutes, runners, model tokens, storage, bandwidth, seats and human maintenance effort.
5. Establish quality, latency, reliability and security guardrails before optimization.
6. Prioritize waste by verified cost, frequency, risk and reversibility; avoid optimizing immaterial estimates.
7. Test bounded changes such as caching, batching, retention, scheduling, model routing or resource sizing.
8. Compare before/after cost and quality on equivalent workloads; document trade-offs and rebound risks.
9. Define budget alerts, quota thresholds, owners and review cadence.

## Required outputs
Cost baseline and attribution; waste register; prioritized optimization plan; before/after evidence; budget/alert recommendations.

## Guardrails
Never invent prices, quotas or savings; use current provider evidence. Do not disable security, backups, observability or required tests to reduce cost. No paid commitment, plan change, resource deletion or billing/access change without exact approval.

## Completion criteria
Optimization is supported by comparable evidence, preserves required quality and controls, and has a named budget owner and monitoring plan.
