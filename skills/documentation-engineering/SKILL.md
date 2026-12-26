---
name: documentation-engineering
version: 1.0.1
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
