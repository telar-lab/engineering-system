---
name: project-and-delivery-management
description: "Use when planning, coordinating or governing a client delivery or internal project: scope, milestones, work breakdown, dependencies, risks, capacity, status, change control and handoff."
version: 1.0.1
owner: Project / Delivery Lead
reviewed: 2026-12-26
standards: "POL-02; POL-10; POL-12; docs/02-lifecycle.md"
---
# Project & Delivery Management

## Required inputs
Approved objective and scope; stakeholders and decision owners; project profile; constraints and commitments; team capacity; dependencies; acceptance and handoff expectations.

## Workflow
1. Confirm project outcome, scope, non-goals, sponsor/client, delivery owner and decision rights.
2. Reconcile contract, proposal, roadmap and current repository state; flag contradictions before planning.
3. Decompose outcomes into deliverables, milestones, work packages and verifiable acceptance criteria.
4. Estimate effort and uncertainty transparently; distinguish forecast, target and contractual commitment.
5. Map dependencies, blockers, external decisions, resource constraints and critical path.
6. Maintain risk/assumption/issue/dependency registers with owners, impact, mitigation and due/review dates.
7. Set WIP limits, sequencing and review cadence appropriate to team capacity; avoid false precision.
8. Track progress from evidence (merged work, tests, approvals, releases), not activity or optimistic status labels.
9. Evaluate scope/change requests for value, cost, schedule, quality and contract impact; obtain required approval before commitments.
10. Coordinate stakeholder updates, decisions, escalation, acceptance, support transition and handoff.
11. Close with deliverable evidence, unresolved risks, operational ownership and lessons learned.

## Required outputs
Project brief and delivery plan; work breakdown/milestones; estimates with confidence; dependency/blocker and risk registers; decision/change log; evidence-based status; acceptance/handoff record.

## Guardrails
Do not invent commitments, estimates, progress, capacity or client approval. Do not silently change contractual scope, pricing, delivery dates or staffing. No spending or binding customer commitment without exact authorized approval. A status report is not proof of delivery.

## Completion criteria
Scope and acceptance are clear; deliverables and dependencies have owners; status is evidence-based; changes and approvals are traceable; handoff and residual risks are explicit.


## Delivery control framework
- Establish a baseline linking contract/proposal, scope, deliverables, milestones, acceptance, budget and capacity.
- Decompose deliverables into work packages with owner, dependencies, estimate range, acceptance evidence and risk.
- Maintain RAID (risks, assumptions, issues, dependencies) with trigger, impact, mitigation, owner and review date.
- Use change control for scope, schedule, price, acceptance or dependency changes; preserve original baseline and approved delta.
- Forecast using actual throughput, remaining work, uncertainty and blockers; distinguish forecast from contractual commitment.

## Required artifacts
Project charter/profile; WBS or outcome map; milestone plan; RACI/decision map; RAID register; change log; status report; acceptance/handover pack; retrospective.

## Quality gates
Every milestone has measurable acceptance and evidence. Critical dependencies have named owners. Client-facing dates/scope changes are approved by authorized humans. Delivery status reflects verified work, not task labels alone. Handover includes operational owner, support, known limitations and source links.

## Failure modes
Avoid optimistic estimates, hidden work-in-progress, unowned dependencies, status by percentage complete without evidence, silent scope expansion, late escalation and treating merged code as customer acceptance.

## Metrics
Milestone predictability, lead time, blocked time, scope volatility, rework, defect escape, gross margin variance, acceptance cycle time and handoff completeness.

## References and maintenance
Apply docs/02-lifecycle.md, docs/10-project-client-delivery.md, docs/12-controls-evidence.md, POL-10 and docs/35. Rebaseline only through documented change control.

## Tooling and verification
Use approved issue tracking, planning boards, risk registers and project financial records as evidence sources. Automate reminders and status aggregation only when source state is verified; never let a board percentage replace milestone acceptance evidence.
