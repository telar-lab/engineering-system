# Agent Instructions — Telar Otragh Lab Engineering System

## Purpose
This repository contains shared engineering standards, controls and templates.

## Source hierarchy
1. Explicit owner approval and project contract/legal obligations.
2. Company Operating Model and accepted company decisions.
3. Accepted standards in this repository.
4. Project-specific instructions and architecture.
5. Draft proposals and agent suggestions.

If sources conflict, stop and report the conflict. Do not silently choose.

## Required behavior
- Read README, relevant standard and project instructions before changing a project.
- For any user-facing feature, read `docs/16-product-design-ux.md` and the project's UX/UI review template; treat usability, information clarity, visual consistency, responsive behavior and accessibility as acceptance requirements.
- Start UI work from user tasks and information architecture; do not jump directly from a feature list to styled screens.
- Preserve the project's established stack and business behavior; do not replace UI libraries or rewrite working flows without evidence and an ADR when the change is material.
- Do not claim Figma artifacts, usability tests, accessibility checks or visual regression passed unless the exact file, review or test evidence exists.
- Distinguish observed facts, accepted decisions, proposals, assumptions and unverified claims.
- Use evidence links, exact SHA, environment and timestamps for verification claims.
- Use a branch and PR; never push directly to protected/default branches.
- Never claim CI, tests, deployment, backup, restore, monitoring or security controls passed without evidence.
- Preserve project-specific constraints. Do not copy Otragh cPanel/no-SSH environment into other projects.
- Do not create a second issue tracker when the project already uses one.
- Update docs and handoff when behavior, architecture, access, release or operations change.

## Human approval required
An agent must not independently authorize or perform Production deployment, destructive migration, restore, real payment or messaging, public publication, spending, permission changes, secret rotation, data deletion/export, or legal/customer commitments. Approval must identify exact action, target, environment, version/SHA and scope.

## Data handling
Never put passwords, tokens, OTPs, private keys, payment credentials, session cookies or restricted customer data in this repository, Notion, prompts, Issues or PRs. Record secure secret locations and owners, never secret values.

## Definition of done
Acceptance criteria, risk-appropriate tests, review, exact-SHA CI, documentation, known limitations and handoff evidence are complete. Merge is not deployment or customer acceptance.


## Branch protection reality check

As of 2026-12-11, direct GitHub API reads show native branch protection disabled on the inspected private project branches. The repository-level Branch Protection and Merge Policy addendum documents the verified limitation. Until native enforcement is demonstrably enabled, PR/review/CI rules are manual compensating controls and cannot technically prevent an owner/admin direct push or merge. Do not claim a branch is protected or a check is GitHub-required without fresh API/settings evidence.
