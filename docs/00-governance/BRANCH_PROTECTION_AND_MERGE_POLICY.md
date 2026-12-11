# Branch Protection and Merge Policy

**Version:** 1.0.0  
**Status:** Proposed baseline — Issue #7 / PR #8  
**Last verified:** 2026-12-11

## 1. Verified platform constraint
The four project repositories are private and use GitHub Free under a personal GitHub account. Direct branch API reads on 2026-12-11 reported protected=false and protection.enabled=false for Otragh main/develop, Engineering System main, Sania Elevator main, and Hossein Mahdavi Services main.

The Rulesets interface explicitly reports that rulesets will not be enforced on these private repositories unless moved to a GitHub Team organization account. This policy does not assume a paid upgrade or a visibility change. All repositories remain private.

**Consequence:** PR, review, CI, and release procedures here are compensating process controls. They are not native GitHub branch protection and cannot technically prevent an owner/admin from pushing or merging directly.

Never describe a branch as protected, required-check gated, or merge-blocking unless a fresh settings/API check proves enforcement is active.

## 2. Branch model
- main: canonical stable/integration branch, subject to each project release policy.
- develop: integration branch only where explicitly maintained (currently Otragh).
- feature/<issue>-<short-name>: functionality.
- fix/<issue>-<short-name>: defect correction.
- docs/<issue-or-short-name>: documentation/policy.
- chore/<issue-or-short-name>: maintenance/tooling.
- test/<issue-or-short-name>: isolated tests.

Do not assume all projects share the same release topology. Otragh deployment branches must not be copied to other repositories without an approved decision.

## 3. Mandatory manual PR workflow
1. Open an Issue with problem, scope, non-goals, acceptance criteria, risk, and test plan.
2. Create a dedicated branch from the verified intended base.
3. Make one coherent change and update related documentation/registers.
4. Open a PR; do not merge automatically.
5. Review the complete diff, dependencies, migration impact, security/privacy impact, and PR dependency chain.
6. Verify applicable CI on the exact current PR head SHA.
7. Record independent human review and owner approval where required.
8. The repository owner explicitly decides whether and when to merge.
9. After merge, verify resulting canonical SHA and post-merge checks.
10. Follow the project-specific deployment approval and rollback procedure for releases.

A mergeable PR, successful CI, or automated-agent review is not permission to merge.

## 4. Direct push and force-push
Team members and agents must not push directly to canonical branches. Force-push and deletion of canonical or deployment branches are prohibited. These are team rules, not technically enforced restrictions under the current platform configuration. Any owner/admin direct push must be recorded as a governance exception and its downstream automation inspected.

## 5. CI policy
For every PR:
- Identify applicable workflows from actual repository configuration.
- Confirm execution on exact PR head.
- Investigate every failure; never bypass or weaken gates.
- If no workflow exists, state that automated coverage is absent and require a manual review record.
- Distinguish documentation validation from application, integration, security, accessibility, browser, migration, and deployment validation.

A check is not GitHub-required unless settings prove it is configured as a required status check.

## 6. Merge and release authorization
The assistant/agent may prepare scoped branches, commits, tests, documentation, and PRs within the owner's standing instruction. It must not merge unless the owner explicitly authorizes that merge.

Merging source does not authorize deployment branch promotion, hosting/cPanel changes, production configuration, database migrations/data correction, payment/SMS activity, cron, DNS, secrets, or runtime changes. Production-impacting operations require separate explicit authorization and rollback evidence.

## 7. Revalidation
Recheck protection before enabling merge automation, before release readiness, after account/plan/ownership changes, and whenever a policy claims protection is active. Record date, repository, branch, evidence, and enforcement status.
