# GitHub Usage and CI Budget Control Standard

- **Version:** 1.1.0
- **Status:** APPROVED — EFFECTIVE 2026-12-16; GHU-13 addendum APPROVED — EFFECTIVE 2026-12-18
- **Policy ID:** POL-19
- **Prepared:** 2026-12-16
- **Approved:** 2026-12-16 (v1.0.0); 2026-12-18 (v1.1.0 / GHU-13)
- **Accountable owner:** Mohammad Goli Talari — Company Engineering System Owner
- **Approval record:** Owner delegated review and approval to the engineering reviewer in the 2026-12-16 conversation and confirmed that the reviewer's approval constitutes the owner's approval. GHU-13 v1.1.0 was separately approved for the scoped Otragh pilot on 2026-12-18; both decisions are recorded in [Policy Register](15-policy-register.md) version 1.5.0.
- **Applies to:** All repositories owned by the `telar-lab` GitHub account and any future company repository while it uses the GitHub Free plan.

## 1. Purpose

This standard limits unnecessary GitHub Actions usage so that repositories stay inside the free monthly allowance and required checks are not blocked by account limits. It narrows when workflows run. It does not remove or weaken any test, audit, security scan, quality gate or approval requirement.

## 2. Scope and non-goals

- In scope: workflow triggers, workflow count, scheduled runs, concurrency, time limits, runner choice, budget monitoring and project adoption records.
- Out of scope: changing application behavior, test content, branch protection (see [Branch Protection and Merge Policy](18-branch-protection-and-merge-policy.md)), approval boundaries (see [Change Control and Evidence Policy](19-change-and-evidence-policy.md)) and paid GitHub plans.
- No paid plan, paid runner, paid service or new foreign account is authorized by this standard.
- Project-specific constraints (for example cPanel, no SSH, frozen Production branches) remain project-specific and are not generalized to other repositories.

## 3. Verified basis (dated audit)

The audit on 2026-12-15 found:

- GitHub Actions runs failed before runner allocation: `runner_id` = 0, empty steps and no logs. These runs are not test results and provide no CI evidence.
- A large part of the runs came from broad triggers that started workflows for changes unrelated to the workflow. Run counts since 2026-12-07/10: `hossein-mahdavi-services` 1211, `engineering-system` 287, `otragh` 135.
- The account reached its GitHub usage limit. Read the current limit and reset date from GitHub Billing and plans; this document does not hard-code the amount.

This is dated evidence, not a live dashboard. Re-read GitHub state before making decisions.

## 4. Mandatory rules

**GHU-01 — Explicit, narrow triggers.** Every workflow in `.github/workflows/` MUST declare explicit `on:` events. `push` MUST limit `branches` and MUST include `paths` or `paths-ignore`. `pull_request` MUST include `paths` or `paths-ignore` unless it qualifies for GHU-02.

**GHU-02 — Required PR gate exception.** An unfiltered `pull_request` trigger is allowed only when the workflow file identifies itself as the required PR quality gate and records the approving role and decision. The exception and its reason MUST be listed in the repository usage record. All steps of that gate remain unchanged. (Current example: `otragh` `backend-quality.yml` on `develop`.)

**GHU-03 — No duplicate runs for one change.** The same change MUST NOT trigger two workflows that run the same validation. Do not keep a `push` trigger on working or documentation branches when a `pull_request` workflow already validates those changes. Remove branch patterns such as `docs/**` from `push` when pull requests cover them.

**GHU-04 — Isolate documentation changes.** Documentation-only changes (`**/*.md`, `docs/**`) MUST NOT start build, test, audit, browser, packaging, deploy or database workflows. Documentation validation workflows run only for documentation-relevant paths (`**/*.md`, their validator and the workflow file itself).

**GHU-05 — Manual control for expensive and environment workflows.** Deploy, publish, promotion, migration, staging smoke/E2E and heavy database integration workflows MUST use `workflow_dispatch` only, or run only on the target release branch with narrow path filters approved by the Technical Authority. They MUST NOT run on every push or every pull request without that approval.

**GHU-06 — Concurrency and cancellation.** Workflows triggered by pull requests or working branches MUST define `concurrency` using `group: ${{ github.workflow }}-${{ github.ref }}` and `cancel-in-progress: true`. A newer push to the same branch or pull request then cancels the stale run.

**GHU-07 — Time limits.** Every job MUST set `timeout-minutes`. Keep it short (default 15 minutes or less). A heavier job MUST state why the longer limit is required.

**GHU-08 — Least privilege and pinned actions.** Workflows MUST declare minimal `permissions` (normally `contents: read`). Third-party actions MUST be pinned to a full commit SHA, following the existing approved pattern.

**GHU-09 — No unapproved schedules or new workflows.** Do not add a `schedule:` trigger or a new workflow file without owner approval recorded in an Issue or PR. Do not keep temporary or experiment workflows on shared branches; delete the workflow and its branch after use.

**GHU-10 — Local checks first.** Before pushing, run the available local checks (formatting, lint, unit tests, documentation validator, build) when the environment supports it. Group related edits and push once per coherent change instead of pushing after each small edit to rerun CI. Use `workflow_dispatch` when a single manual verification run is needed.

**GHU-11 — Runner choice.** Do not add self-hosted or paid runners without owner approval and a security review. A self-hosted machine only needs to be on while jobs run, but queued jobs wait for it; do not install a runner on shared hosting such as cPanel.

**GHU-12 — Preserve every gate.** Usage reduction MUST NOT remove, skip or weaken tests, audits, scans, quality gates or required evidence. Trigger narrowing is the allowed change unless the owner separately approves a change to the gate itself.

**GHU-13 — Controlled self-hosted runner security baseline.** Self-hosted runners MUST satisfy the approval, repository isolation, trusted-code, dedicated OS identity, least-privilege, immutable Action pinning, resource, host-security, evidence, deployment-boundary, incident and expansion controls in [Controlled Self-hosted GitHub Actions Runner Security Baseline](31-self-hosted-runner-security-baseline.md). A successful smoke test does not prove sustained host stability or authorize production/secret-bearing jobs. The initial Otragh runner is a limited pilot only; its QEMU/clocksource reliability risk remains open.

## 5. Trigger patterns

The following patterns are examples. Apply the one that matches the workflow after inspecting the actual repository.

Documentation workflow (`pull_request` and `push` to `main` only):

```yaml
on:
  pull_request:
    paths:
      - "**/*.md"
      - "scripts/validate_docs.py"
      - ".github/workflows/docs-quality.yml"
  push:
    branches:
      - main
    paths:
      - "**/*.md"
      - "scripts/validate_docs.py"
      - ".github/workflows/docs-quality.yml"
```

Application workflow (skip documentation-only pushes):

```yaml
on:
  pull_request:
  push:
    branches:
      - develop
    paths-ignore:
      - "**/*.md"
      - "docs/**"
```

Manual workflow:

```yaml
on:
  workflow_dispatch:
```

Required PR gate with recorded exception (GHU-02):

```yaml
on:
  pull_request:
  push:
    branches:
      - develop
    paths-ignore:
      - "**/*.md"
      - "docs/**"
```

## 6. Budget guardrails and monitoring

- GitHub Free includes a shared monthly allowance for the whole account. Read current usage in GitHub: Settings → Billing and plans → Plans and usage → Actions. Do not rely on memory for amounts.
- Review usage monthly as part of the policy review rhythm (see [Policy Register](15-policy-register.md)).
- At 70% of the included Actions minutes, identify the top workflows and narrow triggers before more work is pushed.
- At 85%, freeze new workflow additions and run only necessary manual checks.
- At 100% (or when runs fail before allocation), stop creating runs, fix the trigger cause, and wait for reset or use an approved free method. Do not buy a plan or service to bypass the limit.
- Track at least: total minutes used, run count per workflow, documentation-only runs, cancelled runs, reruns, storage usage, and failed-before-start runs (`runner_id` = 0).
- Record the monthly result in the project usage record and, for cross-project findings, in the [Engineering Event Log](21-engineering-event-log.md).

## 7. Adoption and required structure

The central repository owns the standard. Each project repository applies it locally.

1. List every workflow and its triggers.
2. Classify each workflow: documentation, required PR gate, application quality, heavy integration, or manual/deploy.
3. Apply the rules in a dedicated branch and PR that changes triggers only, unless the owner approves more.
4. Fill the [GitHub Usage Review Checklist](../templates/github-usage-checklist.md) for the repository.
5. Keep a project-local usage record, for example `docs/engineering/github-usage.md`, based on [the bootstrap example](../project-bootstrap/docs/engineering/github-usage.md.example). Record the central standard version and immutable commit.
6. Record adoption or deviation in the project control register and project profile, following the [Standards Versioning and Adoption standard](25-standards-versioning-and-adoption.md).
7. Review the record at every workflow change and at least monthly for budget status.

Reviewers MUST check the checklist on every PR that adds or changes a workflow file. Project adoption and evidence remain separate from central policy approval.

## 8. Current implementation record (2026-12-16)

These changes narrow triggers only. They do not remove any step, test or audit. Their exact merged or open state must be read from GitHub before use. GitHub-hosted validation is not available while the account limit is active, so these changes are validated by YAML review only and are NOT CI-verified.

- `engineering-system`: PR #31 removes the duplicate `docs/**` push trigger from `docs-quality.yml`.
- `hossein-mahdavi-services`: PR #57 path-filters `docs-quality.yml` for `pull_request` and `push` to `main`.
- `otragh`: PR #280 adds documentation `paths-ignore` to the `push` trigger on `develop` in `backend-quality.yml` (the required unfiltered `pull_request` gate is kept under GHU-02) and to `frontend-cpanel.yml` on `main`; PR #281 adds the same filter to `frontend-cpanel.yml` on `main` from the `main` base.

- `otragh`: PR #284 merged with private self-hosted runner smoke workflow; run #50325234143 attempt 2 SUCCESS on the dedicated UTM/QEMU Ubuntu VM. The runner is repository-scoped and limited to trusted Otragh CI; sustained clock/kernel stability remains unverified. Otragh PR #285 records the operational runbook and pins `actions/checkout` to an immutable SHA.

This section is a dated snapshot. Update it only through a new reviewed change or record later results in the event log.

## 9. Exceptions, review and change control

- An exception requires approval from the Company Owner or an explicitly delegated owner, with control ID, reason, scope, risk, mitigation, approver and expiry. An exception never authorizes removing a required test or audit.
- Review this standard quarterly with the policy review, after any plan or quota change, and after any CI block caused by usage.
- Version changes follow the [Standards Versioning and Adoption standard](25-standards-versioning-and-adoption.md) and require a PR with impact analysis.
- This standard v1.0.0 was approved and effective from 2026-12-16. Version 1.1.0 adds GHU-13, approved and effective 2026-12-18 for the scoped Otragh pilot; the approval is recorded in the [Policy Register](15-policy-register.md) version 1.5.0. Future changes require a new versioned approval. A merge, CI pass or agent recommendation is not approval by itself.
