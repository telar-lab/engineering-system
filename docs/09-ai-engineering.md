# AI Engineering & Agent Systems

**نسخه:** Draft v1.0 — Ready for Owner Review

## Use-case gate
مسئله و معیار موفقیت؛ گزینه ساده‌تر غیر-AI؛ Model/Provider؛ Data Policy؛ Tool permissions؛ failure modes؛ evaluation set؛ cost/latency budget؛ human approval؛ fallback/kill switch.

## Permission levels
- A0 Observe: read/analyze.
- A1 Draft: prepare output, no external action.
- A2 Reversible: execute only in sandbox or limited environment with audit.
- A3 High impact: real data, spending, external messaging, permissions or Production; requires explicit human approval for exact action/target/environment/version.

Agent cannot upgrade its own permissions or approve another agent.

## Runtime controls
Tool allowlist، least privilege، input/output validation، approval boundary، idempotency، rate limit، timeout/retry، audit log، redaction، fallback و disable switch.

## Evaluation
Versioned golden set، expected outcomes، pass/fail، hallucination/unsupported output، prompt injection، data leakage، tool misuse، RAG ACL/citation، latency/cost و regression. Thresholds are use-case specific.

## Provider and data
Before real data is sent to a provider, review retention, training use, region, subprocessors, access, terms, security and cost. Restricted data and secrets are prohibited in prompts.

## Production readiness
Evaluation PASS، Security/Privacy review، tool permission tests، cost budget، observability، fallback، owner، runbook و incident path. An agent being built does not prove reliability or autonomy.
