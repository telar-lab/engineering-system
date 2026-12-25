# Branch Protection and Merge Policy Addendum

**Version:** 1.1.0  
**Status:** Approved manual compensating-control policy  
**Decision date:** 2026-12-12  
**Applies to:** All repositories owned by the `telar-lab` GitHub account, regardless of visibility or GitHub plan. Runner selection is governed by POL-19; only GitHub-hosted runners are permitted.

## 1. Verified platform capability and current decision

The central repository was observed as public on 2026-12-25. The owner has intentionally made company project repositories public during the current development period to use GitHub-hosted Actions. Repository visibility is an owner decision and must not be changed automatically by agents. Read actual rulesets/branch protection on each repository before claiming enforcement; visibility and plan capability alone do not prove a control is active.

GitHub's current plan documentation states:
- Protected branches are available on GitHub Free for public repositories; private repositories require a paid plan.
- Repository rulesets are available on GitHub Free for public repositories, and on Pro/Team/Enterprise for private repositories.
- Push rulesets for private/internal repositories require GitHub Team.

Branch protection and ruleset availability depend on current visibility and plan. Do not infer enforcement; verify live repository settings. Do not buy/upgrade a plan or change visibility merely to enable a feature without a separate business decision.

**Control status:** must be read per repository; current enforcement is NOT VERIFIED by this policy document.  
**Control status:** manual PR/CI/review procedure remains a governance control and does not prove platform enforcement.

Do not describe a branch as protected, a review as required by GitHub, or a check as GitHub-required unless a fresh platform read proves that enforcement is active.

## 2. Branch conventions

- `main`: canonical stable branch, subject to project-specific release policy.
- `develop`: integration branch only where the project explicitly maintains one.
- `feature/<issue>-<short-name>`: new functionality.
- `fix/<issue>-<short-name>`: defect correction.
- `docs/<issue-or-short-name>`: documentation/policy.
- `chore/<issue-or-short-name>`: maintenance/tooling.
- `test/<issue-or-short-name>`: isolated validation.

Project release topologies are not interchangeable. Otragh's deployment branches must not be copied to another project without a project-specific decision.

## 3. Mandatory manual PR control sequence

1. Open an Issue describing the problem, scope, exclusions, acceptance criteria, risk and validation.
2. Confirm repository, intended base branch and exact current SHA.
3. Create a dedicated working branch.
4. Implement one coherent change and update applicable project records.
5. Open a PR; identify the author and reviewer.
6. Review the full diff, dependencies, security/privacy impact, data/schema/migration impact, deployment impact and PR dependency graph.
7. Verify relevant CI against the exact current PR head SHA. A run on another SHA is stale.
8. Record review outcome and owner decision. For R2/R3, use a qualified reviewer who did not author the change; if unavailable, record the gap and do not proceed past the affected gate.
9. Merge only after the documented gate is satisfied and the action is within the owner's standing delegation or exact approval.
10. After merge, verify the resulting canonical SHA and post-merge checks.

A green CI run, mergeable status or Draft-to-ready transition is not itself review or approval.

## 4. Direct push, force-push and deletion

Team members and agents must not push directly to canonical branches as the normal workflow. Force-push and deletion of canonical or deployment branches are prohibited except for a documented recovery procedure with exact owner authorization. These are team rules; whether GitHub technically enforces them must be verified per repository. Any owner/admin direct push or bypass must be recorded as a governance exception and downstream automation inspected.

## 5. Compensating controls while native protection is unavailable

- Do not change repository visibility without explicit owner instruction. Current public visibility is intentional for GitHub-hosted CI during development.
- Use Issues, dedicated branches and PRs for all material changes.
- Require a written review checklist and exact-head CI evidence in every PR.
- Use the existing Documentation Quality workflow for Markdown validation; it is not a required GitHub check and does not validate application behavior.
- For application repositories, define stack-specific CI and tests only after inspecting the actual repository and runtime.
- Record the reviewer, outcome, SHA, checks, merge actor and resulting SHA in the PR and event log.
- Re-read canonical branch heads before and after merge.
- Keep backups/recovery procedures separate from source-control protection.
- Audit direct pushes and branch changes during periodic repository reviews.

The repository owner/admin retains technical bypass capability. This is a residual platform risk, explicitly accepted for the current cost-constrained operating model; revisit if the team, repository sensitivity or risk materially increases.

## 6. Merge authority

The owner has delegated routine internal engineering-system documentation review and merge preparation to the engineering reviewer. This standing delegation covers the six central documentation PRs in the approved dependency chain, provided exact-head documentation checks pass and no project code, secrets, access, billing, visibility or production settings are changed.

It does not grant blanket permission to merge product-code PRs, deploy, migrate data, change infrastructure, or perform external/financial actions. Those remain governed by the project scope and exact human approval boundaries.

## 7. Revalidation

Recheck platform capabilities and actual repository settings:
- before enabling merge automation;
- before declaring a control platform-enforced;
- after account, plan, repository ownership or visibility changes;
- at least quarterly for the central repository;
- whenever a policy claims protection is active.

Record date, repository, branch, plan/visibility evidence and actual enforcement state.
