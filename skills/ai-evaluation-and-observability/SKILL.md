---
name: ai-evaluation-and-observability
description: "Use when benchmarking or monitoring LLM/agent quality, groundedness, tool use, safety, regressions, latency, reliability or model/prompt changes."
version: 1.0.0
owner: AI Quality / Technical Lead
reviewed: 2026-12-19
standards: "POL-09; POL-05; POL-12"
---
# AI Evaluation & Observability

## Required inputs
Task taxonomy; representative examples; risk classes; expected outcomes/rubrics; model/prompt/tool versions; privacy and budget limits.

## Workflow
1. Define failure taxonomy and measurable quality dimensions before selecting benchmarks.
2. Build representative, versioned datasets including edge cases, adversarial inputs and refusal cases.
3. Define deterministic checks and human rubrics; measure inter-reviewer consistency where applicable.
4. Evaluate groundedness, factuality, citation correctness, tool selection, schema validity, safety and task success.
5. Compare candidate changes against a pinned baseline with controlled model/provider settings.
6. Use statistical reporting and confidence intervals where sample size permits; disclose sample limits.
7. Instrument traces, prompts/version IDs, tool calls, latency, retries, tokens and cost with privacy-safe redaction.
8. Monitor production drift and failure patterns; establish alert thresholds and rollback triggers.
9. Re-run evaluations after model, prompt, retrieval, tool, policy or corpus changes.

## Required outputs
Evaluation plan/dataset; scoring rubric; baseline comparison; trace/monitoring schema; regression report; remediation/rollback thresholds.

## Guardrails
Do not treat model self-grading as independent ground truth. Never log secrets or unnecessary personal data. Do not claim benchmark superiority from incomparable datasets or settings.

## Completion criteria
A repeatable evaluation suite and operational telemetry detect material quality/safety regressions; versions, limitations and human review are documented.
