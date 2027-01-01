# GitHub Usage Review Checklist

Use this checklist for each repository and for any pull request that adds or changes a workflow file.

- Repository:
- Branch / commit SHA:
- Reviewer:
- Date:
- Central standard version / commit adopted: [GitHub Usage and CI Budget Control Standard](../docs/30-github-usage-and-ci-cost-control.md)

## Workflow inventory

| Workflow file | Trigger(s) | Branches / paths | Runs on docs-only? | Classification | Exception ID |
|---|---|---|---|---|---|
| | | | | docs / PR gate / app quality / heavy integration / manual-deploy | |

## Rule checks

- [ ] GHU-01: Every workflow has explicit narrow triggers (`branches` plus `paths` or `paths-ignore`).
- [ ] GHU-02: Any unfiltered `pull_request` trigger is a documented required PR gate with approving role and decision recorded.
- [ ] GHU-03: No change triggers two workflows that run the same validation; no duplicate `push` branch triggers.
- [ ] GHU-04: Documentation-only changes do not start build, test, audit, browser, packaging, deploy or database workflows.
- [ ] GHU-05: Deploy, publish, promotion, migration, staging smoke/E2E and heavy integration workflows are manual or narrowly approved.
- [ ] GHU-06: Pull-request and branch workflows define `concurrency` with `cancel-in-progress: true`.
- [ ] GHU-07: Every job sets `timeout-minutes`.
- [ ] GHU-08: Workflows use minimal `permissions`; third-party actions are pinned to a full commit SHA.
- [ ] GHU-09: No unapproved `schedule:` trigger, new workflow file or temporary workflow remains.
- [ ] GHU-10: Required validations are executed in GitHub Actions on the exact candidate SHA; local checks are optional convenience only; commits are grouped.
- [ ] GHU-11: Every job uses a standard GitHub-hosted runner; self-hosted and Larger Runners are prohibited; no runner on shared hosting such as cPanel.
- [ ] GHU-12: No test, audit, scan, quality gate or required evidence is removed or weakened.

## Runner and usage review (public-repository baseline)

- Repository visibility verified (`public` / `private=false`; date and evidence):
- Runner labels used (must be standard GitHub-hosted runners):
- Any Larger Runner or self-hosted runner detected? (must be No):
- Top workflows by run count:
- Documentation-only runs:
- Cancelled and rerun runs:
- Failed-before-start runs (`runner_id` = 0):
- Artifact/cache/storage review (track separately from standard-runner compute):
- If repository is private, policy reassessment issue/link:

## Approved exceptions

| Exception ID | Rule | Scope | Risk | Mitigation | Approver | Expiry |
|---|---|---|---|---|---|---|
| | | | | | | |

## Outcome

- Status: Compliant / Partial / Non-compliant / Not verified
- Evidence links:
- Required follow-up:
