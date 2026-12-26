---
name: cost-and-resource-optimization
description: "Use when measuring or reducing infrastructure, cloud, model, API, CI, storage, vendor or engineering resource costs without degrading required quality."
version: 1.0.1
owner: Technical Lead / Business Operations
reviewed: 2026-12-26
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


## FinOps and optimization method
- Establish the cost decision, accountable budget owner, period, currency and authoritative billing/usage sources.
- Attribute spend by project, environment, service, provider, workload and outcome; distinguish committed, actual, forecast and avoidable cost.
- Include engineering labor, support burden, licenses, CI, compute, storage, bandwidth, API, model tokens, observability and migration/exit cost.
- Set quality guardrails before optimization: reliability, security, latency, accessibility, backup and support must not be silently degraded.
- Prioritize verified waste by annualized value, risk, reversibility and implementation cost; measure before/after.

## Required artifacts
Cost baseline; unit-cost model; allocation/tagging policy; budget and forecast; optimization backlog; savings evidence; quality guardrail report; vendor/renewal exposure.

## Quality gates
Every savings claim has source, period, currency, baseline and comparable workload. No paid plan, vendor, account or infrastructure change without approval. Cost reductions cannot remove mandatory controls or transfer hidden toil to users/operators.

## Failure modes
Avoid comparing different workload periods, treating forecast as actual, ignoring egress/support/exit costs, optimizing only cloud bill, degrading reliability and removing backups/security to save money.

## Metrics
Cost per active customer/transaction/build/AI task, budget variance, idle-resource spend, utilization, cost-to-serve, unit margin and savings realized vs forecast.

## References and maintenance
Apply POL-19, POL-20, docs/30-github-usage-and-ci-cost-control.md, docs/31-agent-operating-and-api-efficiency.md and docs/35. Revisit on provider pricing, workload, traffic, model or business-model changes.

## Tooling and verification
Use authoritative billing exports, usage APIs, tagging/allocation reports and reproducible cost models. Normalize currency, period and workload before comparisons; reconcile dashboards against invoices and identify missing allocation before publishing savings.
