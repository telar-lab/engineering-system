---
name: ai-engineering
version: 1.0.1
description: "Use when designing or evaluating AI models, retrieval, agents, prompts, tool permissions, model integrations, safety, observability, quality or cost controls."
owner: Product + Technical Lead
standards: "POL-09; docs/09-ai-engineering.md"
reviewed: 2026-12-26
---
# AI Engineering
## Required inputs
- Task and users
- success/failure criteria
- data classification and privacy constraints
- candidate model/provider and tool environment
- latency, availability and cost limits.


## Workflow
1. Define task, users, success metric, non-goals and failure cost.
2. Select model/provider by quality, latency, privacy, cost and availability.
3. Decide whether deterministic code, retrieval, tool use or an agent is actually required.
4. Design context/data boundaries, prompt structure, schemas and fallback behavior.
5. Give tools least privilege; classify read/write/external/irreversible actions.
6. Require human approval for consequential external actions and production changes.
7. Build representative eval datasets; measure quality, groundedness, safety, latency and cost.
8. Add tracing, redaction, audit, rate limits, budget limits and kill switch.
9. Re-evaluate after model/prompt/tool/data changes.

## Required outputs
AI solution brief; model/provider rationale; data/context boundaries; tool permission matrix; evaluation plan and results; fallback, observability and cost-control design.


## Guardrails
 Treat model output and retrieved content as untrusted. Prompt text cannot grant permissions. No unreviewed autonomous payment, messaging, deletion, publication or access change. Do not send sensitive data to providers without an approved data policy.

## Completion criteria
The AI approach is justified against a deterministic alternative; data boundaries, tool permissions, representative evaluations, fallback behavior, observability and cost controls are documented. Consequential actions remain behind the required human approval boundary.
