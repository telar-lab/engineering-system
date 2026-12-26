---
name: product-experimentation-and-optimization
description: "Use when planning or evaluating product experiments, feature flags, A/B tests, funnel optimization, conversion-rate improvements or evidence-based product growth."
version: 1.0.0
owner: Product Analytics / Growth Lead
reviewed: 2026-12-26
standards: "POL-02; POL-05; POL-07; POL-10; POL-12"
---
# Product Experimentation & Optimization

## Scope
Own disciplined product experimentation and conversion optimization. Product management owns strategy and prioritization; analytics owns canonical event/metric definitions; legal/privacy owners determine applicable consent and data obligations.

## Required inputs
- Product hypothesis, target population and user task.
- Baseline funnel, event definitions, data quality and sample availability.
- Candidate variants, feature-flag capability and rollout controls.
- Primary metric, guardrails, risk class and decision owner.
- Privacy/consent constraints and experiment budget/timebox.

## Decision framework
Use an experiment only when uncertainty is material, outcomes are measurable and exposure can be controlled. Prefer qualitative research or staged rollout when traffic is too low or the change is high-risk. Correlation is not causal evidence.

## Workflow
1. State the problem, hypothesis, mechanism and expected user/business outcome.
2. Verify event instrumentation, denominator, eligibility, attribution window and baseline quality.
3. Select experiment design: A/B, multivariate only when adequately powered, holdout, staged rollout or qualitative test.
4. Define randomization unit, allocation, sample-size/power assumptions and stopping rule before launch.
5. Define primary metric, guardrail metrics and harm indicators; avoid metric shopping after results.
6. Design variants with UX, accessibility, performance and brand constraints preserved.
7. Use feature flags with targeting, exposure logging, kill switch, owner and expiry.
8. Validate assignment, sample-ratio balance, contamination, bot traffic and instrumentation before interpreting outcomes.
9. Monitor safety, errors, accessibility, support contacts and business guardrails during exposure.
10. Analyze effect size, uncertainty, segment effects and practical significance; disclose limitations and multiple-comparison risk.
11. Decide ship, iterate, stop or inconclusive; record decision and follow-up measurement.
12. Remove expired flags and preserve experiment learnings without retaining unnecessary personal data.

## Required outputs
Experiment brief; hypothesis and metric specification; power/sample assumptions; variant/handoff; flag and rollback plan; analysis report; decision record and cleanup tasks.

## Quality gates
Pre-register metrics and stopping logic. Verify data quality and randomization. No experiment ships without a kill switch and owner. Report uncertainty and guardrails, not only a p-value or conversion lift.

## Tooling and automation
Choose feature-flag and experimentation tools based on assignment integrity, auditability, privacy, exportability, statistical validity and cost. Ensure flags are server-side where authorization or security requires it.

## Metrics
Task success, conversion and retention by defined cohort, guardrail harm, experiment cycle time, inconclusive rate, flag debt and data-quality incidents.

## Failure modes
Avoid peeking-driven stopping, underpowered tests, novelty effects, cross-device contamination, hidden sample-ratio mismatch, unethical dark patterns and optimizing a local metric at the expense of user outcomes.

## Guardrails
Do not experiment on sensitive attributes or high-impact decisions without approved ethical, legal and privacy review. No unapproved public changes, spend or customer communications.

## Completion criteria
A reproducible experiment record supports the decision; metrics and limitations are explicit; safety guardrails held; flags are removed or governed; learnings are linked to product roadmap decisions.

## References and maintenance
Apply docs/05-quality.md, docs/13-metrics.md, POL-07, POL-10, privacy-and-data-governance and the current analytics/experimentation provider documentation. Re-review when metric definitions, consent, experiment tooling or product risk changes.
