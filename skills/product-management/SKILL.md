---
name: product-management
version: 1.0.1
description: "Use for product discovery, customer/problem framing, requirements, prioritization, roadmap decisions, acceptance criteria, outcome metrics or scope control."
owner: Product / Business Lead
standards: "POL-02; POL-10"
reviewed: 2026-12-26
---
# Product Management
## Required inputs
- Business/product objective
- user and buyer evidence
- current product/market context
- known constraints and dependencies
- existing roadmap/backlog
- decision owner.


## Workflow
1. Identify user, buyer, context, pain and current workaround.
2. Separate evidence, assumptions, constraints and unknowns.
3. Define measurable outcome and baseline; avoid vanity metrics.
4. Map critical journeys, roles, edge cases and failure states.
5. Define scope, non-goals, dependencies, risks and rollout constraints.
6. Write requirements with observable acceptance criteria.
7. Prioritize by user value, risk, effort, reversibility and strategy.
8. Validate with representative users before major commitment.
9. Maintain decision log, roadmap and change rationale.
## Required outputs
 Problem brief, journey, prioritized backlog, acceptance criteria, decision log and success plan.
## Guardrails
 Never invent customer commitments, market evidence, legal compliance or metrics. Do not silently expand scope. Business approval does not replace technical/security approval.

## Completion criteria
The product decision is traceable to user evidence, scope and non-goals are explicit, requirements are testable, outcome metrics are measurable, and unresolved business/technical decisions have named owners.


## Decision framework
- Start with a customer/user problem and observable evidence; do not start from a requested feature or a competitor screenshot.
- Distinguish desirability, feasibility, viability, usability, accessibility, security and operational readiness.
- Prioritize by expected outcome, confidence, reach, strategic fit, risk, opportunity cost and reversibility; make assumptions visible.
- Prefer the smallest experiment or release slice that can disconfirm a material hypothesis.
- Separate product outcome metrics from delivery output metrics; never use story points or feature count as customer value.

## Required artifacts
Problem/opportunity brief; stakeholder and user map; evidence/assumption ledger; journey and workflow map; outcome tree; prioritized roadmap; product requirement and acceptance records; launch/learning plan.

## Quality gates
Every material initiative has a named user/problem, evidence level, measurable outcome and baseline or baseline plan, explicit non-goals, dependencies, risk classification, acceptance criteria and accountable decision owner. High-risk changes include security, privacy, accessibility, migration and operational review before commitment.

## Failure modes
Avoid solution-first roadmaps, proxy metrics, false precision in scoring, unvalidated personas, scope creep, feature factories, roadmap dates presented as commitments, and post-hoc metric selection.

## Tooling and measurement
Use product analytics, feedback repositories, research records and roadmaps only when their data quality and access are verified. Define metric formula, event source, denominator, cohort, time window, owner and known bias before using a KPI. Review outcomes after launch and record whether the hypothesis was supported, rejected or inconclusive.

## Metrics
Track activation/time-to-value, task success, retention, adoption, conversion, customer-reported outcomes, support burden and outcome per unit cost where applicable. Interpret by cohort and product context; do not optimize one metric at the expense of user trust or quality.

## References and maintenance
Apply docs/02-lifecycle.md, docs/10-project-client-delivery.md, docs/13-metrics.md, docs/35-company-skills-capability-and-depth-audit.md and the current project profile. Review when strategy, market evidence, customer segment or product outcome changes.
