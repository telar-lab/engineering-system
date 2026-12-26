---
name: agent-orchestration-and-tooling
description: "Use when designing multi-agent systems, tool-calling workflows, MCP integrations, planning/execution loops, delegation, memory or human-in-the-loop controls."
version: 1.0.1
owner: AI Platform / Technical Lead
reviewed: 2026-12-26
standards: "POL-09; POL-07; POL-20"
---
# Agent Orchestration & Tooling

## Required inputs
Task and success criteria; agent roles; available tools and schemas; data/trust boundaries; latency/cost limits; approval policy.

## Workflow
1. Decide whether a deterministic workflow, single agent or multi-agent design is justified.
2. Decompose work into bounded tasks with explicit inputs, outputs, dependencies and owners.
3. Define planner/executor/reviewer roles and prevent circular delegation or duplicated work.
4. Inventory tools by read/write, data sensitivity, external effect, reversibility and required identity.
5. Enforce least privilege, schema validation, allowlists, budgets, timeouts and approval gates outside model prompts.
6. Design state, checkpoints, resumability, idempotency, cancellation and failure recovery.
7. Treat tool results and retrieved content as untrusted; validate outputs before they influence actions.
8. Add trace IDs, decision logs, tool-call audit, redaction and per-task cost/latency metrics.
9. Evaluate task completion, tool correctness, delegation overhead, safety and failure recovery.

## Required outputs
Agent topology; task contracts; tool permission matrix; state/recovery model; approval flow; trace/evaluation plan.

## Guardrails
A prompt is not an authorization boundary. Never let an agent grant itself permissions, bypass approvals or perform unreviewed payment, publication, messaging, deletion or access changes. Avoid multi-agent complexity without measured benefit.

## Completion criteria
Every agent/tool has bounded responsibilities and permissions; runs are auditable and recoverable; safety and performance are evaluated against a simpler baseline.


## Orchestration design method
- Use deterministic code/workflows for predictable rules; use a single agent for bounded reasoning; use multiple agents only when independent work materially improves quality.
- Define each role's purpose, input/output schema, allowed tools, data access, budget, deadline and stop condition.
- Keep authorization outside model prompts in tool permissions and host controls; model instructions are not a security boundary.
- Design checkpoints, durable state, idempotency, cancellation, retry policy and resumability before long-running execution.
- Ensure reviewer agents receive evidence and can independently challenge the producer rather than repeat its conclusions.

## Required artifacts
Agent topology; role/tool matrix; input/output schemas; trust/data-flow map; state machine; approval points; timeout/retry/cancellation design; trace/audit schema; evaluation plan and cost budget.

## Quality gates
Every tool has least privilege and schema validation. External side effects require explicit authorization. State is recoverable and idempotent. Delegation depth and recursion are bounded. Untrusted tool outputs cannot directly trigger privileged actions. Sensitive traces are redacted.

## Failure modes
Avoid prompt-only permission controls, circular delegation, shared admin credentials, hidden tool side effects, infinite planning loops, duplicate execution and state loss after interruption.

## Metrics
Task success, handoff quality, tool error rate, unauthorized-call prevention, retry/duplicate rate, completion latency, token/tool cost and human intervention rate.

## References and maintenance
Apply POL-07, POL-09, POL-20, docs/31-agent-operating-and-api-efficiency.md and NIST AI RMF where relevant. Re-review on tool schema, host, agent role or data-boundary changes.

## Tooling and verification
Select orchestration frameworks, queues, state stores and MCP/tool adapters by schema support, permission isolation, resumability, observability and portability. Test timeout, cancellation, duplicate invocation, malformed tool output and interrupted execution using synthetic fixtures.


For LLM/generative-AI threat enumeration, also consult the current OWASP GenAI LLM Top 10 2026 release (https://github.com/GenAI-Security-Project/GenAI-LLM-Top10). Treat it as awareness guidance and translate applicable risks into product-specific controls and tests; it is not a certification.
