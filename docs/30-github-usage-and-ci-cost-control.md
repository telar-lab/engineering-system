# GitHub Usage and CI Budget Control Standard

- **Version:** 1.1.0
- **Status:** APPROVED — EFFECTIVE 2026-12-16
- **Policy ID:** POL-19
- **Prepared:** 2026-12-16
- **Approved:** 2026-12-25
- **Accountable owner:** Mohammad Goli Talari — Company Engineering System Owner
- **Approval record:** Owner delegated review and approval to the engineering reviewer in the 2026-12-16 conversation and confirmed that the reviewer's approval constitutes the owner's approval; recorded in [Policy Register](15-policy-register.md) version 1.4.0.
- **Applies to:** All repositories owned by the `telar-lab` GitHub account and any future company repository while it uses the GitHub Free plan.

## 1. Purpose

This standard governs GitHub Actions usage, runner selection and CI budget. It narrows unnecessary workflow runs without removing or weakening any test, audit, security scan, quality gate or approval requirement. Version 1.1.0 makes GitHub Actions on GitHub-hosted standard runners the exclusive execution platform for all company engineering work.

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

**GHU-10 — GitHub Actions is the source of execution evidence.** Every required validation must be reproducible and executed in GitHub Actions on the exact candidate SHA. Optional developer-local checks may be used as convenience only; they are never a prerequisite, substitute for CI, or a remaining handoff task. Group related edits and push once per coherent change. Use `workflow_dispatch` for a single manual verification run when appropriate.

**GHU-11 — GitHub-hosted runners only.** Every job MUST use a standard GitHub-hosted runner (for example `ubuntu-24.04`, `windows-latest` or `macos-latest` only when the target platform genuinely requires it). `self-hosted` labels, custom runner labels, workstation runners, shared-hosting runners and external CI execution dependencies are prohibited across all company repositories. No exception path exists under this policy. The company owner may revise this rule only through a new versioned policy decision; repository visibility changes do not authorize a runner-type change.

**GHU-12 — Preserve every gate.** Usage reduction MUST NOT remove, skip or weaken tests, audits, scans, quality gates or required evidence. Trigger narrowing is the allowed change unless the owner separately approves a change to the gate itself.

**GHU-13 — No workstation or non-GitHub execution dependency.** Every engineering task previously assigned to Mac, MSI, UTM, WSL, a local database, a local runner, or another CI provider MUST be migrated to GitHub Actions/GitHub-native automation or explicitly retired as unnecessary. No project may retain a pending task that expects a workstation to finish CI, tests, builds, audits, packaging or release preparation. Use GitHub Actions service containers for disposable databases and services where supported; provision isolated per-run test state and never depend on a workstation service. External staging checks may be manual `workflow_dispatch` jobs with explicit target/ref and least-privilege secrets; production actions remain subject to separate approval.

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

## 8. Current implementation record (2026-12-25)

This section is a dated adoption snapshot. Every project must inventory all active workflows, branches, scripts and operational docs; move every former workstation/third-party CI task to GitHub-hosted Actions or retire it; and verify exact-head CI. A workflow absent from `main` but present on an active branch is still in scope. Never infer PASS from a different SHA.

- `engineering-system`: PR #49 merged as `c20af789a1795f641b84688797b72dac6921828d`; POL-19 v1.1.0 is effective. Exact Docs Quality run #51781040117 passed.
- `hossein-mahdavi-services`: PR #71 routes main Documentation Quality to GitHub-hosted `ubuntu-24.04`; exact run #51704599574 passed, but PR remains Draft/unmerged pending independent review and deployment-impact assessment. PR #63 Docs/Web/Browser workflows passed on hosted runners at its recorded exact head and remains stacked on PR #48. Issue #68 has no Mac/MSI workstream.
- `otragh`: PR #304 merged to main as `23722db6ae45f720868208d4a2b5fca3f537f1e8`; self-hosted smoke workflow and GitLab Pages CI definition were retired, historical local runner/MySQL runbooks were marked RETIRED, and runner-policy guard is active (run #51782495052 passed). PR #303 exact head `97d26675ce026f0ec12a8f12a7c22d34cb2903ef` passed Backend Quality #51782468144 and runner-policy #51782468152 on GitHub-hosted Ubuntu; PR remains open for independent review. Composer audit reported zero advisories; 3 moderate npm advisories are tracked in Issue #305.
- `sania-elevator-platform`: PR #7 merged as `2fcfd47930459643f8fd0635ca49464d70dd03f0`; Docs Quality PR run #51782280885 and post-merge run #51783084366 passed. Repository remains Private due client-confidential discovery content; application CI awaits approved stack/MVP.

This section is a dated snapshot. Update it only through a new reviewed change or record later results in the event log.

## 9. Exceptions, review and change control

- An exception requires approval from the Company Owner or an explicitly delegated owner, with control ID, reason, scope, risk, mitigation, approver and expiry. An exception never authorizes removing a required test or audit.
- Review this standard quarterly with the policy review, after any plan or quota change, and after any CI block caused by usage.
- Version changes follow the [Standards Versioning and Adoption standard](25-standards-versioning-and-adoption.md) and require a PR with impact analysis.
- Version 1.1.0 is approved and effective from 2026-12-25 by the Company Owner's explicit instruction in this conversation; record the approval in the [Policy Register](15-policy-register.md). A merge or CI pass does not itself constitute approval.

## 10. Dated implementation snapshot — 2026-12-26

Policy v1.1.0 / GHU-11 is unchanged: project CI remains GitHub-hosted-only. This section records later verified facts without rewriting section 8.

- Dedicated runners were prepared but kept disabled/offline: four Mac-role runners `telar-mac-<repo>` for engineering-system (ID 22), otragh (ID 23), hossein-mahdavi-services (ID 23), sania-elevator-platform (ID 22) with labels `self-hosted,Linux,X64,telar-mac,<repo>`, unit files `disabled`/`inactive`, credentials protected; four MSI-role `msi-wsl-<repo>` registrations stayed offline and received the `telar-msi` label via API. No workflow was changed to use them and no job ran on them.
- Live workflow audit on 2026-12-26: engineering-system `main`, Otragh `main`/`develop`, and Sania `main` use GitHub-hosted runners. **Outstanding violation:** hossein-mahdavi-services `main` `docs-quality.yml` still targets `self-hosted,linux-ci,hossein-mahdavi-services`; open Draft PR #71 is the hosted fix and remains unmerged. The legacy online runner `telar-private-ci-dama` matches those labels; stopping it requires privileged approval and was not done. Merge of PR #71 or other privileged remediation requires explicit owner approval.
- Corrections to the dated section 8 snapshot: Otragh PR #303 is now MERGED into `develop` as `bd4c20ff5e699b8cf7f6b7d08ce6dd5e39d99f21` (2026-12-25T15:19:45Z); Otragh `main` is `90f26b6563f44e16d7bb245122b915c308a35213` after PR #304 (`23722db6...`); Otragh PR #301 merged as `5c844ca198f83b98c1f8bfd47b9df63799272d27` with trusted-ref restrictions on secret-bearing workflows and no production/release run. Engineering-system PR #48 is CLOSED/unmerged (not open). No deployment, release or merge was performed by the 2026-12-26 mission.
- Bootstrap standard: [docs/40-new-repository-bootstrap-standard.md](40-new-repository-bootstrap-standard.md). Evidence and addenda: [2026-12-26 report](operations/2026-12-26-dual-workstation-hardening-and-runner-readiness.md).
