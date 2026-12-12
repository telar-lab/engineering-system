# Branch Protection and Merge Policy Addendum

**Version:** 1.0.0  
**Status:** Proposed — owner review required  
**Prepared:** 2026-12-11  
**Applies to:** Private repositories owned by the `telar-lab` GitHub account.

## 1. Verified platform state

Direct GitHub branch API reads on 2026-12-11 returned `protected: false` and `protection.enabled: false` for:

| Repository | Branch | Protection |
|---|---|---|
| `otragh` | `main` | Off |
| `otragh` | `develop` | Off |
| `engineering-system` | `main` | Off |
| `sania-elevator-platform` | `main` | Off |
| `hossein-mahdavi-services` | `main` | Off |

The Rulesets UI for the private repositories states that rulesets will not be enforced unless the repository is moved to a GitHub Team organization account. This operating policy does not assume a paid plan change or a visibility change. Repositories remain private.

**Important:** PR/review/CI procedures below are manual compensating controls. They do not technically prevent an owner/admin from pushing directly, force-pushing, or merging.

Do not describe a branch as protected or a check as GitHub-required unless a fresh API/settings inspection proves enforcement.

## 2. Branch conventions

- `main`: canonical stable branch, subject to project-specific release policy.
- `develop`: integration branch only where the project explicitly maintains one (currently Otragh).
- `feature/<issue>-<short-name>`: new functionality.
- `fix/<issue>-<short-name>`: defect correction.
- `docs/<issue-or-short-name>`: documentation/policy.
- `chore/<issue-or-short-name>`: maintenance/tooling.
- `test/<issue-or-short-name>`: isolated validation.

Project release topologies are not interchangeable. Otragh's deployment branches must not be copied to another project without an approved decision.

## 3. Manual PR control sequence

1. Open an Issue describing problem, scope, exclusions, acceptance criteria, risk and validation.
2. Confirm repository, intended base branch and exact current SHA.
3. Create a dedicated working branch.
4. Implement one coherent change and update applicable project records.
5. Open a PR; never merge automatically.
6. Review the full diff, dependencies, security/privacy impact, data/schema/migration impact, deployment impact and PR dependency graph.
7. Verify relevant CI against the exact current PR head SHA.
8. Record independent human review and owner decision where applicable.
9. The owner explicitly decides whether and when to merge.
10. After merge, verify the resulting canonical SHA and post-merge checks.

A successful CI run, mergeable status, draft-to-ready transition, or automated agent review is not merge authorization.

## 4. Direct push, force-push and deletion

Team members and agents must not push directly to canonical branches. Force-push and deletion of canonical or deployment branches are prohibited. These are team rules, not technically enforced restrictions under the current private-repository plan. Any owner/admin direct push must be recorded as a governance exception and downstream automation inspected.

## 5. CI and review evidence

- Identify applicable workflows from the actual repository configuration.
- Require exact-head evidence by process; do not imply GitHub has enforced required checks.
- Investigate every failure; never remove, skip, weaken or make tests optional to obtain green CI.
- If no relevant workflow exists, explicitly state that automated coverage is absent and require a manual review record.
- Documentation validation is not application, integration, security, database, browser or deployment validation.
- CI on another SHA is stale.

## 6. Merge and release authorization

The assistant/agent may prepare scoped branches, commits, documentation, tests and PRs under the owner's standing instruction. It must not merge unless the owner explicitly authorizes that merge.

Merging source does not authorize deployment promotion, hosting/cPanel changes, production configuration, database migrations/data correction, payment/SMS activity, cron, DNS, secrets or runtime changes. Production-impacting operations require separate explicit authorization for the exact target and action, plus rollback evidence.

## 7. Revalidation

Recheck branch protection:
- before enabling merge automation;
- before declaring release readiness;
- after account, plan, repository ownership or visibility changes;
- whenever a policy claims protection is active.

Record date, repository, branch, API/settings evidence and actual enforcement state.
