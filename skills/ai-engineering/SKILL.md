---
name: ai-engineering
version: 1.0.4
description: "Use when designing or integrating AI-enabled product capabilities with existing models/providers, retrieval, agents, prompts, tool permissions, safety, quality or cost controls."
owner: Product + Technical Lead
standards: "POL-09; docs/09-ai-engineering.md"
reviewed: 2026-12-27
---
# AI Engineering

## Scope
Own AI product architecture and integration using existing model/provider capabilities, including prompt/context design, retrieval/agent selection, tool boundaries and product safety. Custom training/fine-tuning, feature pipelines and model-serving lifecycle belong to `ml-engineering-and-mlops`; specialized retrieval architecture belongs to `rag-and-knowledge-systems`; formal task-level regression evaluation belongs to `ai-evaluation-and-observability`.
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


## AI product decision framework
- Start with a defined user task and failure cost; compare deterministic code, search, workflow automation and third-party APIs before building an agent or training a model.
- Select model/provider using task quality, latency, context limits, data handling, availability, portability, rate limits and total cost.
- Define where AI may suggest, draft, decide or act; high-impact decisions require explicit human oversight.
- Specify fallback, abstention, uncertainty and degraded-mode behavior before launch.

## Required artifacts
AI system card; task taxonomy; data and tool-flow map; model/provider decision record; prompt/schema version; evaluation dataset/rubric; safety and fallback design; cost/latency budget; operational owner.

## Quality gates
Every production AI feature has representative task-level evaluations, prompt/model version traceability, privacy and retention review, injection/untrusted-input defenses, least-privilege tool access, bounded retries/timeouts/cost and a tested fallback. Do not rely on generic benchmark scores as proof of product fitness.

## Failure modes
Watch for hallucination, prompt injection, retrieval leakage, unsafe tool invocation, model drift, context overflow, overconfident answers, hidden provider retention, nondeterministic regressions and runaway retry/token cost.

## Metrics
Task success, factuality/groundedness, refusal correctness, tool-call precision, escalation rate, latency percentiles, cost per successful task, safety incident rate and human correction rate.

## References and maintenance
Apply docs/09-ai-engineering.md, NIST AI RMF 1.0, NIST AI 600-1, ISO/IEC 42001 and the standards register. As of 2026-12-27, NIST SI RMF 2.0 is an initial public draft (released 2026-12-09; comments due 2027-02-08), not a final replacement; track it separately. Re-evaluate after model, prompt, tool, data or risk changes.

## Tooling and verification
Select model SDKs, prompt/version registries, eval harnesses, tracing and guardrail tools using current provider contracts, data residency, latency, portability and cost. Pin model/API versions where available and verify provider retention and logging settings before sending data.


For LLM/generative-AI threat enumeration, also consult the current OWASP GenAI LLM Top 10 2026 release (https://github.com/GenAI-Security-Project/GenAI-LLM-Top10). Treat it as awareness guidance and translate applicable risks into product-specific controls and tests; it is not a certification.
