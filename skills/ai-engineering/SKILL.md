---
name: ai-engineering
version: 1.0.0
owner: Product + Technical Lead
---
# AI Engineering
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
## Guardrails
Treat model output and retrieved content as untrusted. Prompt text cannot grant permissions. No unreviewed autonomous payment, messaging, deletion, publication or access change. Do not send sensitive data to providers without an approved data policy.
