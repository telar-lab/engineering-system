---
name: software-architecture
version: 1.0.3
description: "Use when making system-wide structural decisions: domain and module boundaries, architecture trade-offs, API contracts, quality attributes, deployment topology or migration strategy. Choose this for cross-cutting architecture decisions, not for a domain-specific implementation (such as RAG) or reusable developer-platform/CI golden paths."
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


## Architecture decision framework
- Start with business capabilities, domain boundaries, quality attributes and operating constraints; derive architecture from evidence.
- Define measurable scenarios for availability, latency, throughput, recoverability, security, privacy, maintainability, portability and cost.
- Compare at least two viable options for material decisions, including the simplest option and the cost of not changing.
- Prefer reversible decisions and modular boundaries. Separate logical architecture from deployment topology.
- Use ADRs for decisions with material future cost; record status as proposed, accepted, superseded or deprecated.

## Required artifacts
Context/container/component views as useful; domain/context map; data and trust-boundary map; interface/event contracts; quality-attribute scenarios; ADRs; migration/evolution plan; operational responsibility map.

## Quality gates
Every critical data flow has an owner and trust boundary. Every external dependency has failure semantics. Architecture decisions include security, privacy, reliability, accessibility, performance, cost and team-operability consequences. Migration plans preserve data and compatibility. No architecture claim is treated as implemented without code/configuration evidence.

## Failure modes
Avoid premature microservices, shared databases across independent domains without ownership, circular dependencies, distributed transactions by default, speculative abstraction, hidden vendor lock-in and architecture diagrams that do not match the repository.

## Tooling and fitness evaluation
Use diagrams-as-code, dependency maps, architecture tests, API/schema checks, threat models, load profiles and operational telemetry where appropriate. Revisit architecture when measured fitness functions regress or business constraints materially change.

## Metrics
Track dependency coupling, change lead time across boundaries, deploy independence, defect propagation, service SLOs, recovery time, architecture exceptions and cost of change. Avoid vanity counts such as number of services or patterns used.

## References and maintenance
Apply docs/03-architecture.md, docs/23-risk-classification-and-lifecycle-gates.md, docs/24-project-type-tailoring.md, ISO/IEC 25010:2023 and the standards register. Review after major domain, scale, team, data or hosting changes.
