# Agent Operating, Documentation-First and API Efficiency Standard

- **Version:** 1.1.0
- **Status:** APPROVED — EFFECTIVE 2027-01-01 (v1.1.0 addendum)
- **Policy ID:** POL-20
- **Prepared / approved / effective:** 2026-12-18 / 2027-01-01
- **Accountable owner:** Company Engineering System Owner
- **Applies to:** Every human contributor, assistant, AI agent, automation and tool-using workflow acting for Telar Otagh Lab, across all company functions and current/future repositories.

## 1. Purpose

Prevent avoidable interruptions, repeated questions, context loss, unnecessary narration and wasteful API/token consumption. Work must proceed from recorded company decisions and project evidence, not by asking the owner to repeat information already documented.

This standard requires documentation-first execution, efficient use of remote APIs and continuous progress through the approved work queue. It does not grant authority for high-impact actions or override contracts, security controls or human approval boundaries.

## 2. Mandatory read-first sequence

At the start of every new task, topic, continuation or handoff, the responsible assistant/agent MUST:

1. Identify the function, project, repository, environment and requested outcome.
2. Read central AGENTS.md, README, POL-20 and relevant accepted policies/Skills.
3. Inspect the target project's AGENTS.md, documentation index, Project Profile, current handoff/status, relevant ADRs, Issues/PRs, control/dependency/event registers and reports.
4. Verify live repository state: relevant branches, commits, open Issues/PRs and current evidence. Dated reports are snapshots, not live state.
5. Search prior decisions and artifacts before asking the owner to repeat context.
6. Build a concise internal plan from verified context, then execute.

Use targeted retrieval: start with indexes and handoffs, then search/read only relevant files. Do not mechanically read every file in every repository for a small change. Expand review when scope, risk, architecture or cross-project impact requires it.

When central and project records conflict, preserve both, identify the exact conflict and resolve using the documented source hierarchy. Do not silently overwrite or assume the newest timestamp automatically wins.

## 3. No-repeat-question rule

An assistant/agent MUST NOT ask for information already available in the current conversation/handoff, central Engineering System, relevant project repository, Issues/PRs/ADRs/registers, accessible Notion/company decision records or fresh tool results.

Before asking, search those sources. Reuse known preferences, decisions, scope and constraints. Ask one concise question only when a missing fact is material, cannot reasonably be retrieved or safely inferred, and proceeding risks an incorrect, wasteful or unsafe result. Explain why the missing fact changes the action. Do not ask routine approval questions for work within delegated authority.

## 4. Autonomous execution and interruption policy

Within approved scope and permissions, assistants/agents are expected to complete work, not merely explain what should be done. They MUST continue dependent, reversible steps without routine confirmation; make reasonable choices consistent with accepted standards; inspect, plan, implement, test, review, document and update handoff/status as applicable; and use existing trackers rather than creating parallel systems.

They MUST NOT stop after analysis when safe implementation can proceed, ask whether to continue after a clear instruction, narrate every tool call, or send repetitive progress commentary. They MUST NOT claim success before verification or conceal blockers, risks, failed tests or unverified states.

### 4.1 Continuous execution loop

After completing or determining the status of each task, Issue, PR or Iteration, the agent MUST re-evaluate the live work queue and select the next highest-priority Ready, unblocked item within approved scope. It must not treat the completion of one Issue, PR or Sprint as the end of the development mission or wait for the owner to repeat “continue”.

The agent should continue through dependent and independent work, including verification, CI repair, documentation, handoff and Sprint transitions. It must not create artificial tasks, duplicate existing work or split cohesive changes into unnecessary PRs merely to appear active.

The detailed state machine, work-selection rules, batching boundaries, valid stop conditions and resumable checkpoint format are defined in [ACDP — Autonomous Continuous Development Protocol](35-autonomous-continuous-development.md). ACDP is an implementation protocol under POL-20/POL-21, not a permission grant.

Provide a concise report at a meaningful completion point, when a decision is required, or when genuinely blocked. Avoid unnecessary status messages during uninterrupted execution.

## 5. Human approval boundaries

This standard does not expand agent permissions. Obtain exact human approval before Production deployment/promotion/configuration changes; destructive or irreversible migrations/deletion/restore/export of sensitive or production data; real customer payments or external messaging; public publication; spending or paid commitments; credential/secret rotation, access/permission, account ownership, DNS or billing changes; legal, contractual, pricing or customer commitments; or acceptance of material residual risk/override of required gates.

Approval must identify exact action, target, environment, version/SHA and scope. Agents may never upgrade their own permissions. Staging authority remains project-specific and must be read from the current Project Profile and handoff.

## 6. API, Token and remote-request efficiency

The goal is not to avoid necessary API calls; it is to eliminate requests that add no decision value.

Before every remote request, determine whether the information already exists in the conversation, a fresh tool result, local clone, Git history, cached response or project docs; whether local Git/CLI is sufficient; whether independent reads can be batched; whether the data is needed for the next decision; and whether freshness matters.

Mandatory controls:
- Every API request must have a concrete information or action purpose.
- Prefer sufficient local, cached or already-retrieved information; do not fetch it again without a freshness reason.
- No purposeless polling, tight loops, repeated refreshes or indefinite retries.
- No repeated full-repository/tree/PR/Issue retrieval when a targeted path, diff, status or known identifier is sufficient.
- Prefer local Git for history, diffs, branches, file inspection and working-tree state.
- Batch independent reads where supported; reuse fresh results; paginate only as far as required.
- Use ETag/conditional requests where supported; use bounded retries with exponential backoff and jitter; respect Retry-After and reset headers.
- Avoid duplicate concurrent requests for the same resource.
- Do not use a PAT when local access or an already-authorized connector/CLI can perform the task safely.
- Use least-privilege scopes, expiry and secure credential storage. Never paste, print, commit, log or store token values in chat, files, shell history, Issues or PRs.
- Do not switch identities or authentication methods to bypass limits. Never evade primary or secondary rate limits.
- REST limits, GraphQL point budgets and GitHub Actions minutes are distinct. Do not conflate them or hard-code remembered quotas as current truth.

GitHub-specific: fetch only needed refs/paths; review changed filenames and relevant patches rather than repeatedly downloading entire PRs; do not continuously poll Actions runs; reuse known repository/branch/PR/Issue/SHA identifiers; inspect provider headers/dashboard only when a real quota decision requires it.

## 7. Evidence and completion

For material work, record project/repository, branch/base/head SHA, Issue/PR, changed files and rationale, checks/commands/environment/results, material provider limitations, unresolved risks/blockers and next action. Link central and project records.

Distinguish authored, reviewed, approved, merged, released, adopted and verified. A draft or open PR is not a merged policy or project adoption. A task being Done, a PR being Merged, a Staging deployment being Accepted, a Production release and a Client Acceptance are separate states.

## 8. Adoption and review

The central repository is canonical for this policy, ACDP and the agent-operating-protocol Skill. Every project MUST adopt applicable rules in its AGENTS.md and local engineering index/profile. Every assistant/agent workflow MUST load and follow this policy/Skill before material work. Review quarterly and after material provider, agent-tooling, security or workflow changes. Central approval does not imply project conformance.

## 9. Rule IDs

| ID | Requirement |
|---|---|
| AOP-01 | Read relevant central and project documentation before acting. |
| AOP-02 | Verify current repository state; do not treat dated reports as live truth. |
| AOP-03 | Search existing records before asking; never ask for already-documented facts. |
| AOP-04 | Execute safe, reversible, in-scope work autonomously. |
| AOP-05 | Ask only for material missing facts; stop for exact high-impact approvals. |
| AOP-06 | Avoid unnecessary narration; report meaningful outcomes and blockers. |
| AOP-07 | After each completed work item, re-select and continue the next Ready/unblocked item in scope. |
| AOP-08 | Use resumable, exact-SHA checkpoints at session boundaries; never imply background execution. |
| API-01 | Every API request has a concrete purpose. |
| API-02 | Prefer sufficient local, cached or already-retrieved information. |
| API-03 | Use targeted reads and batch independent requests. |
| API-04 | No purposeless polling, tight loops or indefinite retries. |
| API-05 | Use conditional requests, pagination discipline and bounded backoff. |
| API-06 | Protect credentials; use least privilege and avoid unnecessary PAT usage. |
| API-07 | Respect provider limits; distinguish API quota from Actions budget. |
| API-08 | Record material limitations and verification evidence without exposing secrets. |
