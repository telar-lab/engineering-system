# Agent Operating Rules — Telar Otragh Lab

**Status:** Proposed baseline; review through PR #8.

## Start of every session
1. Confirm repository, default branch, current branch, and exact HEAD SHA.
2. Read this file, README, project status, applicable governance documents, and repository-specific agent instructions.
3. Inspect working tree, open Issues/PRs, recent commits, PR base/head SHAs, dependencies, and exact-head CI.
4. Confirm scope, non-goals, approvals, and prohibited operations.
5. If evidence is unavailable, state that limitation; do not infer missing facts.

## Change discipline
- Work on a dedicated feature/, fix/, docs/, chore/, or test/ branch.
- Do not commit directly to canonical branches.
- Link every material PR to an Issue with observable acceptance criteria.
- Keep product implementation in its owning repository; shared policy belongs here.
- Do not broaden scope, overwrite other work, or rewrite historical event records.
- Read current file content and blob SHA before editing.
- Do not perform concurrent writes to the same path.

## Validation and evidence
- Run or inspect checks relevant to changed files and exact commit.
- Record exact commands, workflow run IDs, commit SHAs, results, and unavailable checks.
- Documentation CI is not evidence of application, database, security, browser, or deployment validation.
- Never delete, skip, weaken, or make tests optional to obtain a green result.
- CI from another SHA is stale.
- Never claim completion without verifiable evidence.

## Safety and authorization
- Branches, scoped commits, documentation, tests, and PRs may be prepared within the owner instruction.
- Do not merge, force-push canonical branches, delete branches, change repository visibility/ownership/plan/settings, or close PRs as a substitute for approval without explicit authorization.
- Do not deploy, run production migrations, alter live databases, secrets, runtime, hosting, DNS, cron, payments, or SMS without explicit authorization for that exact operation.
- Keep credentials, private keys, tokens, customer personal data, and production secrets out of Git and logs.
- Do not copy data between projects without explicit permission.

## Required handoff
Report repository/branch, starting and resulting SHAs, Issue/PR links and states, files changed, actual validation evidence, unresolved risks/dependencies, and prohibited operations not performed.

## Truthful status vocabulary
Proposed, Approved, In progress, Implemented, Validated, Reviewed, Merged, Released, Deployed, Production verified, Blocked, and Not verified are distinct states. Never use one as proof of another.
