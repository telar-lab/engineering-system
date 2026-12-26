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


## Evaluation design
- Build a versioned task taxonomy and representative dataset from synthetic or approved examples; include normal, edge, adversarial, refusal and recovery cases.
- Define task-specific rubrics before model comparison. Separate deterministic assertions from human judgment.
- Pin model/provider, prompt, retrieval corpus, tool versions, temperature/decoding and evaluation code for reproducibility.
- Use blinded human review where practical; measure reviewer agreement and adjudicate ambiguous cases.
- Report sample size, uncertainty, confidence intervals where appropriate and known dataset bias.

## Required artifacts
Evaluation plan; dataset provenance; rubric; baseline results; regression report; trace schema; redaction policy; drift/alert thresholds; release comparison and rollback trigger.

## Quality gates
A model/prompt/tool change must not regress critical task success, safety, privacy or tool-boundary behavior beyond approved tolerances. Citation correctness, refusal behavior and permission boundaries are measured separately. Online signals are not treated as ground truth without validation.

## Failure modes
Avoid cherry-picked prompts, benchmark leakage, evaluator prompt bias, metric gaming, small-sample certainty, unredacted traces and treating user engagement as answer correctness.

## Metrics
Quality by task class, critical failure rate, evaluator agreement, regression rate, drift, refusal precision/recall, latency, retries and cost per successful task.

## References and maintenance
Apply docs/09-ai-engineering.md, NIST AI RMF/AI 600-1, ISO/IEC 42001 and docs/35. Rebuild datasets when product behavior, user tasks, risk or model capabilities materially change.

## Tooling and verification
Use a versioned evaluation harness, structured annotation workflow, trace store and dashboard with role-based access and redaction. Verify evaluator version, dataset checksum, model parameters and scoring implementation before comparing runs.


For LLM/generative-AI threat enumeration, also consult the current OWASP GenAI LLM Top 10 2026 release (https://github.com/GenAI-Security-Project/GenAI-LLM-Top10). Treat it as awareness guidance and translate applicable risks into product-specific controls and tests; it is not a certification.
