---
name: documentation-engineering
version: 1.0.2
description: "Use when creating or updating project documentation, architecture records, operational runbooks, evidence links, decision logs, handoffs or source-of-truth navigation."
owner: Documentation Owner / Technical Lead
standards: "POL-11; POL-12"
reviewed: 2026-12-26
---
# Documentation Engineering
## Required inputs
- Intended audience and purpose
- authoritative source material
- accountable owner and approval state
- related issues/PRs/ADRs
- sensitivity and retention constraints.


## Workflow
1. Identify audience, purpose, source of truth and decision owner.
2. Separate verified facts, decisions, proposals, assumptions and unknowns.
3. Use consistent terminology, dates, version, status and ownership.
4. Link requirements, ADRs, issues, PRs, tests and releases.
5. Keep operational instructions executable with prerequisites, verification and recovery.
6. Avoid duplicating facts; link canonical sources.
7. Review links, examples, diagrams, freshness and sensitivity.
8. Update docs with the code/decision change, not as an afterthought.

## Required outputs
Audience and source-of-truth map; versioned document or runbook; linked decisions/issues/PRs/tests; validation evidence; updated handoff and unresolved questions.


## Guardrails
 Never fabricate approval, evidence, client agreement, runtime state or effective date. Do not put credentials, personal data or confidential customer content in public documentation.

## Completion criteria
The document identifies its audience, owner, status and canonical source; claims are traceable to evidence; relative links and instructions are checked; sensitive data is excluded; related handoffs and records are reconciled without creating duplicate sources of truth.


## Documentation architecture
- Identify audience, decision purpose, canonical source, owner, lifecycle and sensitivity before selecting a document type.
- Separate policy, standard, procedure, reference, architecture decision, runbook, project profile, handoff and evidence record.
- Link requirements and decisions to implementation, tests, release and operating evidence; avoid copying mutable facts into multiple sources.
- Mark documents as draft, approved, effective, historical, superseded or retired; include dates and exact versions.
- Design navigation and progressive disclosure so contributors can find the smallest authoritative section.

## Required artifacts
Information architecture; docs index; ADR/policy/standard/runbook templates; traceability links; version/change log; review owner and due date; handoff record.

## Quality gates
Claims are sourced and current. Status labels match governance evidence. Links resolve. Commands and configuration are tested or clearly marked unverified. Secrets and unnecessary personal data are excluded. Material decisions include rationale and consequences.

## Failure modes
Avoid stale status snapshots presented as live, duplicated sources of truth, undocumented assumptions, unsupported compliance claims, copy-pasted secrets and documentation updates that imply unperformed implementation.

## Metrics
Stale-doc rate, broken-link rate, handoff completeness, time to find canonical guidance, orphan decision count and documentation review freshness.

## References and maintenance
Apply POL-11, POL-12, docs/17, docs/21, docs/25, docs/35 and the source-of-truth hierarchy. Review after architecture, policy, workflow or ownership changes.

## Tooling and verification
Use docs-as-code, Markdown/link linters, schema validators, generated API docs and controlled knowledge repositories. Pin generators and validate links/build output; generated documentation must not replace human review of accuracy and authority.
