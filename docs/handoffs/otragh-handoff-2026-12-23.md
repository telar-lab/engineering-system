# Portable Engineering Handoff — Otragh

## Identity
- Project ID / name: OTRAGH-CORE / Otragh
- Repository URL: https://github.com/telar-lab/otragh
- Default branch: `develop` (production release path frozen; `main` is separate)
- Current working branch: `ci/dual-hosted-runners` (PR #298, draft)
- Exact HEAD SHA: `develop` = `fe92312ad767c0ee106b2dba680cc10842327b23`; PR #298 head = `ec868422a1e8b121f2ec5309b2a751d218eab08e` (2026-12-24)
- Handoff timestamp / timezone: 2026-12-24 (UTC) — updated from 2026-12-23 baseline
- Prepared by: coding agent, with GitHub read/build/run evidence

## Current state
- Lifecycle stage: active development; Staging/Production not changed by this handoff
- Architecture decision: **Active-Active** self-hosted runners. MSI (`msi-wsl-otragh`, runner id 22) and Mac/UTM (`telar-private-ci-otragh`, runner id 21) are equal hosts using shared labels `[self-hosted, Linux, X64, otragh]`. Neither host is Primary or Backup; no job is pinned to a host.
- Approved scope: CI/workflows/docs on branch `ci/dual-hosted-runners` for PR #298; quality, tests, build and release packaging must work on either host.
- Explicitly prohibited / unauthorized actions: Production or `deploy/production` changes, direct edits on `deploy/staging` or `main`, secrets, sudo or Docker-group grants to runner users, weakening tests/audits/gates, hosted runners.
- Current Issue(s): #286 OPEN (UTM/QEMU clocksource and runner reliability observation); #295 OPEN (Composer advisories; `develop` composer audit is clean in the latest run).
- Current PR(s):
  - #298 `ci/dual-hosted-runners` @ `ec868422a1e8b121f2ec5309b2a751d218eab08e` — Draft; Active-Active workflows, runner identity evidence, release task lease, updated policy doc.
  - #296, #294, #293, #290, #287, #288 remain open as recorded before; not part of this change.
- Latest relevant CI runs:
  - MSI full quality: Run #51311649840 SUCCESS on `fe92312ad767c0ee106b2dba680cc10842327b23`.
  - MSI Staging packaging: Run #51312528550 SUCCESS on the same develop SHA.
  - Mac rootless Docker smoke: Run #51594451736 SUCCESS.
  - Mac full quality attempt 1: Run #51596691283 (SHA `0fc33ff8c5e7175de71acf17893ed46bde0f604f`) failed only at package smoke because `rsync` was missing; 397 backend tests and all earlier steps passed.
  - Mac full quality attempt 2: Run #51596755507 (SHA `4e26c4fd56f4aa516069be5718d59f0cf386921d`), runner id 21 `telar-private-ci-otragh`; result recorded in PR #298 comments.
  - PR #298 head run: Run #51608691859 (SHA `ec868422a1e8b121f2ec5309b2a751d218eab08e`) queued/in progress; exact-head full quality must pass before merge.
- Release/deployment state: not inferred from merge; Staging/Production not changed by this handoff.

## Changes since previous handoff
- CI PR #298: shared runner labels on both workflows, removed global concurrency from quality, task-scoped release concurrency `backend-cpanel-release` with fast-forward-only publish fencing, dynamic MySQL loopback port, Docker endpoint auto-detection and verified MySQL image fallback, runner identity step in both workflows, updated `docs/operations/QUALITY_GATE_POLICY_FA.md` section 4.1.
- Host remediation: `rsync` 3.5.2, `perl` 5.40.1 and `shasum` 6.04 verified on the Mac host; no sudo or Docker-group access granted to the runner.

## Risks, blockers and dependencies
| ID | Description | Owner | Status | Impact | Unblock condition | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| OT-298 | Exact-head full quality run and Mac attempt 2 final gate results not yet complete | Technical owner | IN PROGRESS | PR #298 cannot merge yet | Successful run on current PR head SHA with recorded runner identity; all post-quality gates green | Run #51596755507, Run #51608691859 |
| OT-286 | UTM/QEMU clocksource and long-term runner reliability observation | Technical owner + owner at Mac | OPEN | Long-term reliability risk for Mac host | Continued stable runs and owner-side observation | Issue #286 |
| OT-290 | Draft native MySQL quality PR; not merged | Technical owner | OPEN | Alternative MySQL path not adopted | Review and owner decision | PR #290 |
| OT-293 | Trusted workflow boundaries PR open | Technical owner | OPEN | Workflow hardening pending | Review and merge after gates | PR #293 |
| OT-295 | Composer advisories; develop audit is clean | Security/Technical owner | OPEN | Supply-chain tracking | Focused PR if owner approves | Issue #295 |

## Decisions needed
| Decision | Decision owner | Options / recommendation | Deadline | Blocking? |
| --- | --- | --- | --- | --- |
| Review/merge Otragh PR #298 after exact-head gates pass | Otragh Technical Owner | Merge only when exact-head full quality and review are green | Before next Staging release | Yes for this CI change |
| Approve/reject central Dual Workstation standard and POL-20 | Company Engineering System Owner | Review PR #45 | Before adoption | Yes for standard effectiveness |
| Staging release dispatch after merge | Otragh Technical Owner | Dispatch `backend-cpanel.yml` on `develop` only after full quality is green on the exact develop SHA | After merge | Yes for Staging update |

## Known limitations and unverified facts
- Mac full-gate parity is not claimed until attempt 2 (SHA `4e26c4fd...`) and/or the current PR head run on runner id 21 completes green; runner hostname is `telar-private-ci` and must be matched with runner id/hostname/machine fingerprint logged by the identity step.
- MSI was offline in the latest runner snapshot; its earlier full-quality and packaging runs are valid historical evidence but not a live check.
- `develop` and `main` histories remain divergent; do not merge them directly.
- PHP runtime on Mac is 8.5.4; exact PHP 8.4.x runtime parity is not claimed.

## Next safe action
1. Verify the exact-head run on PR #298 head (`ec868422...`) is green and that `Record runner identity` logs match the real host (runner name, agent id, hostname, machine fingerprint).
2. Update PR #298 evidence and Issue #286 with actual run results.
3. Merge PR #298 only after gates pass; then confirm post-merge full quality on the exact `develop` SHA.
4. Dispatch `backend-cpanel.yml` on `develop` for Staging packaging only when its exact-SHA quality gate succeeds; verify release artifact manifest and SHA.
5. Keep a Task Lease for the shared Staging publish task; quality jobs need no shared lock.

## Evidence links
- Otragh PR #298: https://github.com/telar-lab/otragh/pull/298
- Otragh policy: https://github.com/telar-lab/otragh/blob/ci/dual-hosted-runners/docs/operations/QUALITY_GATE_POLICY_FA.md
- Attempt 2 run: https://github.com/telar-lab/otragh/actions/runs/51596755507
- Head run: https://github.com/telar-lab/otragh/actions/runs/51608691859
- Standard: [Dual Workstation Engineering Standard](../31-dual-workstation-engineering-standard.md)
- Final report: [2026-12-23 final report](../38-dual-workstation-final-report-2026-12-23.md)
