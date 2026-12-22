---
name: agent-orchestration-and-tooling
description: "Use when designing multi-agent systems, tool-calling workflows, MCP integrations, planning/execution loops, delegation, memory or human-in-the-loop controls."
version: 1.0.0
owner: AI Platform / Technical Lead
reviewed: 2026-12-19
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
