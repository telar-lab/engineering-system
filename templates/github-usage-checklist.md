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
- [ ] GHU-10: Local checks run first; commits are grouped; no push-per-edit rerun loops.
- [ ] GHU-11: No unapproved self-hosted or paid runner; no runner on shared hosting such as cPanel.
- [ ] GHU-12: No test, audit, scan, quality gate or required evidence is removed or weakened.

## Budget check

- Actions minutes used / included (source: GitHub Settings, Billing and plans, Plans and usage, Actions; include date):
- Top workflows by run count:
- Documentation-only runs:
- Cancelled and rerun runs:
- Failed-before-start runs (`runner_id` = 0):
- Storage usage:

## Approved exceptions

| Exception ID | Rule | Scope | Risk | Mitigation | Approver | Expiry |
|---|---|---|---|---|---|---|
| | | | | | | |

## Outcome

- Status: Compliant / Partial / Non-compliant / Not verified
- Evidence links:
- Required follow-up:
