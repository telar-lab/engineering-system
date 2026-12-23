# Capability-based Self-hosted CI

**Standard ID:** DWS-004
**Version:** 1.0.0 (draft for owner review)
**Prepared:** 2026-12-23
**Evaluator:** `scripts/evaluate_runner_capabilities.py`
**Fixture inventory:** `fixtures/runners/inventory-2026-12-23.json`
**Templates:** `templates/workflows/`
**Parent standard:** [Dual Workstation Engineering Standard](31-dual-workstation-engineering-standard.md)

## 1. Core contract

1. **Self-hosted only.** No `ubuntu-*`, `windows-*`, `macos-*` or any GitHub-hosted runner label. No cloud build agent, paid runner or paid service.
2. **Repository-scoped runners only.** One runner registration per repository per host. Never organization-level; never copy credentials/config between hosts.
3. **Shared capability labels.** Every shared workflow uses:
   ```yaml
   runs-on: [self-hosted, linux-ci, <repository-name>]
   ```
   `self-hosted`, `linux-ci` and the exact repository name are mandatory. Device labels (`msi`, `telar-msi`, `mac`, `mac-utm`) are forbidden in shared `runs-on` lists; they may exist only as informational labels on the runner itself.
4. **Queue, don't fallback.** If no eligible runner is online, GitHub Actions holds the job queued. Never add a hosted fallback to clear the queue.
5. **Trusted refs only for risky jobs.** Only trusted private-repository code runs on these runners. Secret-bearing, release, deploy, promotion, migration and browser/heavy jobs are never triggered by `pull_request`; they must run from a trusted branch/ref (for example `main`/`develop`) and require owner approval before activation.
6. **No gate weakening.** Routing changes must not delete, skip or weaken tests, audits, security scans, timeouts, concurrency controls or quality gates.
7. **Hardening.** Pin third-party actions to full commit SHAs, declare minimal `permissions`, set `timeout-minutes`, define `concurrency`, keep triggers narrow, and skip heavy/browser/application workflows on docs-only changes.

## 2. Label model

| Label | Where | Meaning |
| --- | --- | --- |
| `self-hosted` | Runner + shared `runs-on` | GitHub Actions self-hosted runner |
| `linux-ci` | Runner + shared `runs-on` | Approved private Linux CI environment (MSI WSL2 or Mac UTM Ubuntu) |
| `<repository-name>` | Runner + shared `runs-on` | Repository scope (for example `engineering-system`, `otragh`, `hossein-mahdavi-services`, `sania-elevator-platform`) |
| `Linux`, `X64`, `ARM64` | Runner auto/explicit labels only | Informational/specific; include in `runs-on` only for a deliberately architecture-pinned job with verified capability |
| `msi`, `telar-msi`, `mac`, `mac-utm` | Runner only (informational) | Device identity for ownership/capacity bookkeeping; forbidden in shared workflows |
| `ubuntu-latest`, `ubuntu-24.04`, `windows-*`, `macos-*` | Forbidden | GitHub-hosted compute, prohibited by company policy |

## 3. Runner inventory snapshot — 2026-12-23 12:53 local (UTC+03:30)

Read-only `gh api repos/<repo>/actions/runners` results:

| Repository | Runner | ID | Status | Busy | Labels |
| --- | --- | --- | --- | --- | --- |
| telar-lab/engineering-system | msi-wsl-engineering-system | 21 | online | false | self-hosted, Linux, X64, linux-ci, msi, engineering-system |
| telar-lab/otragh | msi-wsl-otragh | 22 | online | false | self-hosted, Linux, X64, otragh, telar-msi, linux-ci, msi |
| telar-lab/otragh | telar-private-ci-otragh | 21 | offline | false | self-hosted, Linux, X64, otragh |
| telar-lab/hossein-mahdavi-services | msi-wsl-hossein-mahdavi-services | 21 | online | false | self-hosted, Linux, X64, linux-ci, msi, hossein-mahdavi-services |
| telar-lab/sania-elevator-platform | msi-wsl-sania-elevator-platform | 2 | online | false | self-hosted, Linux, X64, linux-ci, msi, sania-elevator-platform |

The offline `telar-private-ci-otragh` is the existing Mac-associated Otragh runner. It must not be modified, replaced or have labels changed without owner inspection/approval; Otragh Issue #286 tracks the UTM/runner gating.

## 4. Capability model and evaluator

`project-onboarding/*/capability-manifest.json` (or a project's `docs/engineering/capability-manifest.json`) declares:

- project identity, repository, default branch, central reference;
- baseline runner requirements (`os`, `cpu_min`, `memory_mb_min`, `storage_gb_min`, `docker`, `network`);
- jobs with `runs_on_labels`, required `capabilities`, `heavy`, `secrets`, and trusted-ref flags.

`scripts/evaluate_runner_capabilities.py --manifest <path> --runners <inventory.json>` validates the manifest and reports which online repository-scoped runners satisfy each job. It rejects hosted/device labels, missing repository labels, secret-bearing jobs without `trusted_ref_only: true` and `pull_request_enabled: false`, missing resources/capabilities, and returns exit `1` when any job has zero eligible runners. Use it as a routing simulation, not as proof that a runner executed something.

Current-project manifests live in `project-onboarding/current-projects/`:

- **engineering-system:** docs and standard-tests route to `msi-wsl-engineering-system`; verified.
- **sania-elevator-platform:** runner-smoke routes to `msi-wsl-sania-elevator-platform`; verified.
- **otragh:** frontend-quality routes to `msi-wsl-otragh`; backend-quality has **0 eligible runners** because Docker daemon/MySQL capability is unverified for the CI user. The manifest deliberately does not claim Docker for the MSI runner.
- **dama (hossein-mahdavi-services):** docs-quality (and web-quality where Node/npm are present) route to the MSI runner; browser-quality (Playwright missing) and backend-quality (Docker/MySQL missing) have **0 eligible runners**.

These gaps are blockers, not reasons to weaken gates or enable hosted runners.

## 5. Workflow templates

Templates are outside `.github/workflows` and are not active until a reviewed project PR adapts and activates them:

- `templates/workflows/docs-quality-self-hosted.yml.template`
- `templates/workflows/standard-tests-self-hosted.yml.template`
- `templates/workflows/heavy-integration-self-hosted.yml.template`
- `templates/workflows/release-trusted-ref.yml.template`

Every template uses `[self-hosted, linux-ci, <repository-name>]`, narrow path triggers, minimal permissions, concurrency, timeout-minutes, pinned `actions/checkout`, and trusted-ref restrictions for secret-bearing jobs. Project owners must replace placeholder commands with the project's exact existing gates; templates are not a license to weaken or replace a project's checks.

## 6. Migration sequence (per repository)

1. Verify runner labels and resources for the repository.
2. Add/refresh the capability manifest and run the evaluator against the snapshot.
3. For docs/smoke jobs, open a reviewed PR changing only `runs-on` to shared labels; keep all existing steps/tests.
4. Confirm exact-head run **SUCCESS** on a self-hosted runner; record run/job IDs and runner name.
5. For heavy/secret-bearing/browser jobs, verify required capability (Docker daemon, MySQL container/tmpfs, Playwright cache, PHP extensions) and trusted-ref boundaries **before** routing; otherwise leave the workflow unchanged and record the blocker.
6. Never remove device pins from another workflow before the capability routing and parity run pass.
7. Rollback is a reviewed revert restoring the previous routing; never force-push shared branches.

Current repo workspace status:

- **engineering-system:** this mission's branch (PR #45) changes `docs-quality.yml` from `ubuntu-latest` to shared self-hosted labels and adds `dual-workstation-standard.yml`; both executed SUCCESS on `msi-wsl-engineering-system` at `816f095ad9ea0c9c56e7e752d5927cb8db6342bf` (Run `51299870860` / Job `158471906966`; Run `51299871148` / Job `158471908318`). The equivalent docs migration also exists in open PR #44 (not merged). Reconciliation is an owner decision; no merge/close was performed.
- **otragh:** `develop` workflows remain hosted (`ubuntu-latest`) as of the snapshot; PR #290 proposes self-hosted native MySQL quality but is Draft/unstable and gated by Issue #286; PR #293 addresses trusted-ref boundaries. Do not claim Otragh CI is self-hosted yet.
- **hossein-mahdavi-services:** `main` docs workflow remains `ubuntu-24.04`; PR #61 proposes self-hosted docs, PR #45 adds web/browser workflows still on hosted labels. Browser/backend capability not verified on MSI.
- **sania-elevator-platform:** PR #6 provides self-hosted runner smoke on shared labels; merge/verification state must be checked live.

## 7. Known unverified items

- Direct queue behavior when all runners are offline was not re-tested in this pass; it follows GitHub's self-hosted queue semantics and must not be bypassed with hosted compute.
- Mac runner registration/labels/parity are not verified.
- Docker daemon access for CI jobs and Docker-backed MySQL are not verified on MSI.
- Browser/Playwright capability is not verified on either host.
- Hosted billing block and owner merge decisions remain open.
