---
name: software-architecture
version: 1.0.0
owner: Technical Lead
---
# Software Architecture
## Workflow
1. Inspect repo, runtime, constraints, requirements and existing architecture.
2. Define quality attributes and measurable constraints.
3. Identify domain boundaries, ownership, data flows and trust boundaries.
4. Compare simplest viable options; document trade-offs and reversibility.
5. Prefer modular monolith until scale/team/deployment evidence justifies distribution.
6. Define API contracts, failure modes, observability and migration strategy.
7. Record significant decisions as ADRs: context, options, decision, consequences, status.
8. Review against security, reliability, cost and operability.
## Outputs
Context/container diagrams where useful, domain boundaries, ADRs, interface contracts and risk register.
## Guardrails
No architecture by fashion. Do not assume hosting capabilities or introduce distributed systems without concrete need. Separate proposed decisions from verified implementation.
