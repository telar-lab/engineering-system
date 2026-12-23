# Project Handoff and Onboarding

**Standard ID:** DWS-005
**Version:** 1.0.0 (draft for owner review)
**Prepared:** 2026-12-23
**Onboarding validator:** `scripts/validate_project_onboarding.py`
**Future-project fixture:** `project-onboarding/examples/future-project/`
**Handoff template:** `templates/agent-handoff.md`

## 1. Handoff continuity

Every project records a portable handoff at `docs/handoff/current.md` (or the project's existing equivalent mapped to the template). A handoff must let another agent/operator on a different workstation continue without guessing.

Required fields:

1. Project ID/name, repository URL, default branch, current branch and exact HEAD SHA.
2. Central Engineering System reference and Project Profile version.
3. Timestamp/timezone and preparer.
4. Current lifecycle stage, approved scope and explicitly prohibited actions.
5. Open Issue(s)/PR(s), dependency order and latest exact-SHA CI run evidence.
6. Tests actually run (command, environment, result) and tests **not run** / NOT VERIFIED.
7. Active or recent Task Lease details: task key, lease ref commit, holder, status/expiry (never the token).
8. Runner/capability state and any routing blockers.
9. Changes since previous handoff with commit/PR/evidence.
10. Risks, blockers, decisions needed, owner actions and next safe action.

Handoffs must never contain credentials, tokens, pairing links, QR codes, tunnel addresses or customer data. State observations separately from assumptions and unverified claims. A handoff is not proof of completion; it points to evidence.

For this pass the Otragh handoff is recorded at [Otragh Handoff 2026-12-23](handoffs/otragh-handoff-2026-12-23.md).

## 2. New-project onboarding bundle

A new or newly adopted repository provides:

```text
README.md
AGENTS.md
docs/project-profile.md
docs/engineering/capability-manifest.json
docs/engineering/github-usage.md
docs/engineering/control-register.md
docs/handoff/current.md
.github/pull_request_template.md
.github/workflows/<at-least-one-self-hosted-workflow>.yml
```

The `project-bootstrap/` kit remains the general starter; the Dual Workstation additions are:

- `project-onboarding/README.md` — procedure;
- `project-onboarding/capability-manifest.schema.json` — manifest schema reference;
- `project-onboarding/examples/future-project/` — executable compatibility fixture (not an application scaffold);
- `project-onboarding/current-projects/` — manifests for current repositories;
- `scripts/validate_project_onboarding.py` — structural validator.

Onboarding steps:

1. Confirm Project ID, repository visibility/ownership, default branch, owner roles and risk class in the Project Profile.
2. Create/refresh the capability manifest declaring runner minimums and jobs with capability labels.
3. Add at least one self-hosted workflow from `templates/workflows/` using `[self-hosted, linux-ci, <repository-name>]`; keep existing gates intact.
4. Ensure a repository-scoped runner exists on the approved host with the matching shared labels; record runner name/ID/labels/status in evidence.
5. Run `python3 scripts/toolchain_check.py --check --profile <profile>` on that host.
6. Run `python3 scripts/validate_project_onboarding.py --root <project-root>`.
7. Claim a Task Lease for onboarding changes if multiple devices/agents may work concurrently.
8. Open a branch + PR with exact-SHA local and CI evidence; owner reviews/merges; never claim compliance from structural validation alone.
9. Record adoption status, limitations and next review in the handoff.

## 3. Validator scope and rules

`scripts/validate_project_onboarding.py` checks:

- required onboarding files exist;
- `capability-manifest.json` is valid JSON and passes `evaluate_runner_capabilities.validate_manifest` (schema version, repository `owner/name`, Linux requirement, required jobs fields, capability labels containing `self-hosted`, `linux-ci`, repository name, forbidding hosted/device labels, secret-bearing jobs requiring `trusted_ref_only: true` and `pull_request_enabled: false`, Docker declaration consistency);
- every workflow has at least one `runs-on`, uses only allowed shared labels, contains no hosted label text, no `pull_request_target`, and pins non-local `uses:` actions to 40-character commit SHAs;
- no legacy company/product spelling (the pre-standard company-name token) in active text files;
- no credential-shaped patterns (`ghp_...`, `github_pat_...`, private key header, `AKIA...`).

The validator is read-only and does not contact GitHub. Passing it means "structurally compatible", not "runner exists", "workflow executed" or "project compliant".

## 4. Future compatibility testing

`tests/test_project_onboarding.py` copies the future-project fixture and verifies:

- the fixture passes structural validation;
- when a simulated Mac-like online runner is added (with an informational `mac` runner label, never used in `runs-on`), every fixture job becomes eligible on both MSI-like and Mac-like runners through shared labels — proving failover routing logic without a real Mac;
- a hosted `runs-on` label, a device label in `runs-on`, legacy naming and missing handoff each produce a failing validation.

This test is part of the standard acceptance suite (`python3 -m unittest discover -s tests -v`) and runs on the self-hosted MSI docs runner for engineering-system PRs.

## 5. Existing-project mapping

- **engineering-system:** capability manifest, workflows and onboarding records live here.
- **otragh:** remote `develop` at `32b75892b03302dca680eb81665aaecdd812bc77` (snapshot); manifest recorded centrally in `project-onboarding/current-projects/otragh/`; project-local adoption/handoff updates remain owner/PR work in Otragh; see handoff.
- **hossein-mahdavi-services (Dama):** default branch `main` at `6e49e40ab1dfbee821df5b9577b42cce0fabeca3` (snapshot); official naming corrected in PR #62; capability manifest recorded centrally; PR #61/#45 workflows not yet fully migrated/verified.
- **sania-elevator-platform:** discovery-stage project; smoke runner verified previously on PR branch; manifest recorded centrally; no broader implementation authorization implied.

## 6. Anti-patterns

- Copying a stack, labels or deployment assumptions between projects.
- Creating a second issue tracker or handoff silo.
- Treating a merged doc, passing structural validator or merged PR as deployment/compliance/acceptance.
- Leaving `runs-on` on hosted labels "temporarily" to clear a queue.
- Storing tokens or customer data in handoffs, manifests or runbooks.
