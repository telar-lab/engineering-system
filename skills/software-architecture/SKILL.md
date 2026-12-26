---
name: software-architecture
version: 1.0.1
description: "Use when assessing or changing system structure, module boundaries, architecture decisions, API contracts, quality attributes, deployment topology or technical trade-offs."
owner: Technical Lead
standards: "POL-03"
reviewed: 2026-12-26
---
# Software Architecture
## Required inputs
- Repository/runtime and current architecture.
- Product/domain requirements and system constraints.
- Quality attributes and measurable targets.
- Verified deployment/environment facts.
- Security, cost, team and operational constraints.

## Workflow
1. Inspect repo, runtime, constraints, requirements and existing architecture.
2. Define quality attributes and measurable constraints.
3. Identify domain boundaries, ownership, data flows and trust boundaries.
4. Compare simplest viable options; document trade-offs and reversibility.
5. Prefer modular monolith until scale/team/deployment evidence justifies distribution.
6. Define API contracts, failure modes, observability and migration strategy.
7. Record significant decisions as ADRs: context, options, decision, consequences, status.
8. Review against security, reliability, cost and operability.
## Required outputs
 Context/container diagrams where useful, domain boundaries, ADRs, interface contracts and risk register.
## Guardrails
 No architecture by fashion. Do not assume hosting capabilities or introduce distributed systems without concrete need. Separate proposed decisions from verified implementation.

## Completion criteria
Architecture options and trade-offs are documented against verified constraints; material decisions have an ADR and explicit status; interfaces, data/trust boundaries, operational consequences and migration risks are recorded. Proposed architecture is never represented as implemented without repository evidence.
