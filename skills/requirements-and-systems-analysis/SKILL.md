---
name: requirements-and-systems-analysis
description: "Use when turning ambiguous business needs into system requirements, domain models, use cases, acceptance criteria, process maps or traceable specifications."
version: 1.0.0
owner: Product / Systems Analyst
reviewed: 2026-12-19
standards: "POL-02; POL-03; POL-10; POL-12"
---
# Requirements & Systems Analysis

## Required inputs
Problem statement; stakeholder roles; current process/system; constraints; source evidence; decision and approval owners.

## Workflow
1. Establish problem, desired outcomes, stakeholders, scope, non-goals and decision rights.
2. Map current-state workflows, exceptions, actors, data and external dependencies.
3. Separate business rules, functional requirements, quality attributes, assumptions and unknowns.
4. Model use cases, states, events, entities and boundary conditions.
5. Define measurable acceptance criteria and trace each requirement to its source and owner.
6. Identify security, privacy, accessibility, operational, migration and compliance implications.
7. Resolve conflicts by recording options and decisions; do not silently choose business policy.
8. Prioritize by value, risk, dependency and reversibility; define release slices.
9. Maintain traceability from requirement to issue, design, implementation, test and release.

## Required outputs
System/problem brief; stakeholder map; process/use-case models; requirements catalogue; domain glossary; acceptance matrix; dependency and decision log.

## Guardrails
Do not invent stakeholder agreement, business rules or regulatory obligations. Keep proposed requirements distinct from approved scope. Ask only when an unresolved decision materially changes the solution.

## Completion criteria
Requirements are unambiguous enough to design and test, have named sources/owners, include negative and exception cases, and trace to acceptance evidence.


## Analysis and traceability method
- Discover actors, goals, current-state process, exceptions, constraints, data ownership and external dependencies.
- Model domain concepts, lifecycle states, transitions, events, invariants and permission boundaries.
- Separate functional requirements, quality attributes, business rules, interface contracts, migration needs and operational requirements.
- Use uniquely identified requirements with source, owner, priority, rationale, acceptance and verification method.
- Resolve ambiguity through explicit alternatives and owner decisions; preserve unknowns instead of silently choosing.

## Required artifacts
Context and process maps; stakeholder/use-case map; domain glossary; state diagrams; data dictionary; functional/NFR catalogue; traceability matrix; decision log; acceptance scenarios.

## Quality gates
Requirements are atomic, unambiguous, testable, traceable and implementation-neutral where possible. Edge cases, permissions, errors, retries, audit, retention, accessibility and performance are considered. Every unresolved business rule has an owner and due point.

## Failure modes
Avoid solution bias, conflicting terms, hidden assumptions, untestable adjectives, missing alternate flows, ambiguous status definitions and requirements that encode a UI rather than the underlying business capability.

## Metrics
Requirement volatility, clarification cycle time, escaped requirement defects, traceability coverage, acceptance rework and unresolved decision age.

## References and maintenance
Apply docs/02-lifecycle.md, docs/03-architecture.md, docs/05-quality.md, docs/10-project-client-delivery.md and docs/35. Revisit after stakeholder, scope, domain or regulatory changes.

## Tooling and verification
Use process modeling, domain diagrams, requirements repositories, schema tools and traceability matrices that preserve stable IDs and review history. Validate models with domain owners and derive test cases from acceptance scenarios rather than treating diagrams as approved truth.
