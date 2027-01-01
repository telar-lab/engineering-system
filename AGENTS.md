# Agent Instructions — Telar Otragh Lab Engineering System

## Mandatory read-first and execution protocol
- Before every new task, topic, continuation or handoff, follow [POL-20](docs/31-agent-operating-and-api-efficiency.md), [POL-21](docs/34-project-operations-management.md), [ACDP](docs/35-autonomous-continuous-development.md) and load [agent-operating-protocol](skills/agent-operating-protocol/SKILL.md).
- Read this repository's README and relevant central standards/Skills, then the target project's AGENTS.md, docs index, Project Profile, current handoff, relevant ADRs, Issues/PRs, registers and reports.
- Verify live repository/PR/branch/CI state where freshness matters. Dated reports are snapshots, not live truth.
- Search the available conversation, central/project repositories and Notion decision records before asking the owner anything. Never ask for information already documented or available.
- Execute safe, reversible, in-scope work autonomously. After each completed or triaged work item, re-evaluate the live queue and continue with the next highest-priority Ready/unblocked item. Do not stop after one Issue, PR or Sprint or ask whether to continue.
- Continue independent work when one item is blocked. Record the blocker and unblock condition; do not allow a local blocker to halt unrelated work.
- At a real session/tool limit, update the exact-SHA handoff and prioritized next-action queue. Do not imply background or infinite execution.
- Ask only for material facts that cannot be retrieved or safely inferred, or stop for exact human approval at POL-20 high-impact boundaries.
- Do not narrate tool calls or send repetitive progress updates. Report meaningful outcomes, blockers, risks and decisions concisely.

## Purpose
This repository contains shared engineering standards, controls and templates.

## Source hierarchy
1. Explicit owner approval and project contract/legal obligations.
2. Company Operating Model and accepted company decisions.
3. Accepted standards in this repository.
4. Project-specific instructions and architecture.
5. Draft proposals and agent suggestions.

If sources conflict, identify and report the exact conflict; do not silently choose.

## Required behavior
- For any user-facing feature, read docs/16-product-design-ux.md and the project's UX/UI review template.
- Start UI work from user tasks and information architecture; do not jump directly from a feature list to styled screens.
- Preserve the project's established stack and business behavior unless a material change is justified and recorded.
- Distinguish facts, decisions, proposals, assumptions and unverified claims.
- Use evidence links, exact SHA, environment and timestamps for verification claims.
- Use a branch and PR; never push directly to protected/default branches.
- Never claim CI, tests, deployment, backup, restore, monitoring or security controls passed without evidence.
- Preserve project-specific constraints; do not transfer one project's hosting assumptions to another.
- Do not create a second issue tracker when the project already uses one.
- Update docs and handoff when behavior, architecture, access, release or operations change.
- Follow POL-19 for GitHub Actions budget and POL-20 for API/token efficiency; these are separate budgets.

## Human approval required
Production deployment, destructive migration/restore, real payment or messaging, public publication, spending, permission changes, secret rotation, data deletion/export and legal/customer commitments require exact approval identifying action, target, environment, version/SHA and scope.

## Data handling
Never put passwords, tokens, OTPs, private keys, payment credentials, session cookies or restricted customer data in this repository, Notion, prompts, Issues or PRs. Record secure secret locations and owners, never secret values.

## Definition of done
Acceptance criteria, risk-appropriate tests, review, exact-SHA CI, documentation, known limitations and handoff evidence are complete. Merge is not deployment or customer acceptance.

## Branch protection reality check

As of 2026-12-26, GitHub reports this repository's `main` branch as unprotected (`protected=false`). PR, review and CI rules are manual compensating controls, not platform-enforced branch protection or required checks. Reverify live settings before relying on enforcement.
