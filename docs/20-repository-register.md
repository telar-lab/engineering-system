# Repository Register and Cross-Project Baseline

**Version:** 1.3.0  
**Status:** Approved operational register  
**Prepared:** 2026-12-14  
**Central baseline:** Telar Otragh Lab Shared Engineering System v1.0.0 — approved SHA `66d6cc02784a8145c165dcae26908dd74da2dedc`  
**Latest portfolio/reconciliation evidence:** PR #20 merged as `78ede032c15141f5616699cd6e6210ae526b91be`

This register records verified repository boundaries and portfolio adoption status. The central policy baseline is approved; each project remains responsible for its own implementation, evidence, client approvals and local adoption.

## 1. Verified repository inventory

| Project | Repository | Visibility / access | Default branch / inspected SHA | Current evidence and status |
|---|---|---|---|---|
| Engineering System | `telar-lab/engineering-system` | Private; admin/push | `main` (re-read live before acting) | POL-00–POL-18 approved and merged. Approved v1.0.0 baseline commit `66d6cc02784a8145c165dcae26908dd74da2dedc` remains the immutable policy reference; portfolio audit PR #18 merged as `e4a6fb02bb5b4f7391a3dea3e95ecf2179d06a03`; process-deviation reconciliation PR #20 merged as `78ede032c15141f5616699cd6e6210ae526b91be`, with post-merge Documentation Quality run #48960088338 passed. |
| Dama Gostar / HM-SERVICE-001 | `telar-lab/hossein-mahdavi-services` | Private; admin/push | `main` / `c9b5959aa74319f3e535bcc4b1a6d50b6081d6fa` | Documentation and design baseline on main. Draft PR #45 contains the first Next.js frontend foundation; exact-head Web Quality run #48950483920 passed on SHA `4676b33f0aabbeacb82118ca68beee6a45ae6b87`. PR #37 documentation workflow passed on SHA `801d4fe87345cf8c6966e64db3c01c8072e3dd01`. PRs #37, #38, #43 and #45 are open; #45 is Draft. No Production authorization. |
| Sania Elevator | `telar-lab/sania-elevator-platform` | Private; admin/push | `main` / `6c6c5dee6c613baf473d503ff156b07abca48ab5` | Discovery/governance documentation only. No open PRs, no workflow files in inspected main tree, no implementation source. Client Discovery responses pending; MVP, stack, price, timeline and implementation not approved. |
| Otragh | `telar-lab/otragh` | Private; admin/push | `main` / `4384f04ef1d15c49d7907fb74c78710365d78b42`; `develop` / `59e0292d3c8a03f98f8b68ff7249ac6f78b7a1d3` | Production product; owner authorized scoped bug stabilization on 2026-12-14. 11 open PRs observed; PR #274 is Draft. Issues #97/#83/#27/#29/#158 updated and new Issues #269–#273/#275 created. No Staging runtime QC or Production action performed; CI for #274 currently fails before runner allocation, so no test result is available. See Section 10 and `docs/projects/otragh.md`. |
| Banoye Shomal — candidate A | `Mohammad-GoliTalari/banoye-shomal-web` | Public; connected account read-only | `main`; repository size reported 0 | Same-name candidate; not established as canonical. No write permission in connected GitHub session. |
| Banoye Shomal — candidate B | `Mohammad-Goli-Talari/banoye-shomal-web` | Public; connected account read-only | `main`; repository size reported 1719 | Same-name candidate; not established as canonical. No write permission in connected GitHub session. |
| ResearchOS | No verified company repository mapping | Search returned multiple unrelated repositories | Not established | No repository is selected by name similarity. The project profile remains the only verified internal product-context record. |
| Sheypoor Shomal | No repository match found in current search | Not established | Not established | Identity, approved scope and repository mapping remain unresolved. |
| Hossein Mahdavi (separate profile) | No separate repository mapping | Not established | Not established | Do not merge this profile with Dama Gostar without verified project/client relationship. The Dama repository itself is mapped to HM-SERVICE-001. |

## 2. Project boundaries

- Product source, customer data, issues, secrets, environments and deployment credentials stay in their owning project.
- Shared standards are maintained only in `engineering-system`; project implementation and evidence remain in the project repository.
- Otragh's Laravel, payment, SMS, cPanel, deployment and operational topology must not be generalized to another project.
- Sania scope must come from authorized Discovery evidence, not competitor assumptions.
- Dama Gostar/Hossein client facts and assets must not be reused elsewhere without permission.
- A repository found by name similarity is only a candidate until owner, identity and authority are verified.

## 3. Branch protection and merge controls

Fresh GitHub branch metadata reads on 2026-12-12 show `protected=false` for:
- `engineering-system/main`
- `hossein-mahdavi-services/main`
- `sania-elevator-platform/main`
- `otragh/main`

The Otragh branch inventory also showed `develop` and sampled feature/documentation branches unprotected. The two Banoye candidates are read-only to the connected session; no branch protection claim is made for them.

All known `telar-lab` repositories in this audit are private under the owner-confirmed GitHub Free plan. Native branch protection/rulesets are not available as an enforceable control for those private repositories under the current plan. The approved manual compensating procedure is defined in `docs/18-branch-protection-and-merge-policy.md`. These controls are not platform-enforced and do not prevent an owner/admin bypass.

## 4. Portfolio audit outcomes

The read-only baseline audit is recorded in `docs/adoption/2026-12-12-portfolio-baseline-audit.md`.

| Project | Outcome | Reason / next gate |
|---|---|---|
| Dama Gostar | PARTIAL | Strong documentation baseline and active frontend foundation PR; local control/dependency/event/handoff records and current architecture/hosting/QA evidence need reconciliation. |
| Sania Elevator | PARTIAL | Discovery governance and handoff records exist; local project profile/control/dependency mapping and CI evidence are incomplete; client responses remain pending. |
| Otragh | NOT ASSESSED | Explicit owner-directed pause; no project work performed. |
| Banoye Shomal | BLOCKED | Two similarly named candidate repositories, no canonical mapping, and read-only permissions. |
| ResearchOS | BLOCKED | No verified repository mapping; search results are unrelated/ambiguous. |
| Sheypoor Shomal | BLOCKED | No repository match or verified identity/scope in current evidence. |
| Hossein Mahdavi (separate profile) | BLOCKED | Relationship to Dama Gostar and any separate scope/repository unresolved. |

No project is declared PASS or compliant.

## 5. Pilot selection — portfolio-based

Two complementary bounded pilots are selected from the observed portfolio:

1. **Dama Gostar — delivery-engineering adoption pilot.** It is the only currently active, non-paused client implementation candidate with a concrete Project ID, canonical repository, detailed requirements/design documents and a live application-foundation PR. Pilot scope is repository adoption, architecture/hosting/CI/QA traceability and controlled frontend/API delivery. Project changes remain in the Dama repository and its dedicated workflow. R2 controls apply to auth, personal data, API and persistence work. Production remains separately gated.
2. **Sania Elevator — discovery-governance adoption pilot.** It has a real canonical repository and mature discovery/governance preparation, but client responses and MVP approval are pending. Pilot scope is validating intake, evidence, requirements, decisions and project-local registers before implementation. No feature implementation is authorized.

Otragh is excluded while paused despite its production complexity. Banoye Shomal, ResearchOS and Sheypoor Shomal are not pilot candidates until repository identity and authority are verified. These pilot choices are learning scopes, not a company-wide architecture or technology default.

## 6. Freshness and audit limits

Before acting on any branch, PR, workflow or project status:
1. Fetch current repository metadata and branch HEAD.
2. Fetch current PR head/base SHA and state.
3. Fetch latest relevant workflow run and jobs.
4. Read current project profile/status and linked Issue.
5. Update the register through a reviewed change when status materially changes.

This audit used GitHub repository metadata, branch inventories, repository trees, selected project documents, open PR metadata and exact-head workflow evidence available on 2026-12-12. It did not execute local builds, tests, security scans, runtime checks, database checks, staging tests, client interviews or production verification. It did not inspect secrets or customer data. Outcomes are preliminary baseline dispositions, not final compliance certification.

## 7. Approved central baseline reference

- Version: Telar Otragh Lab Shared Engineering System v1.0.0.
- Policy approval: POL-00 through POL-18 accepted on 2026-12-12.
- Immutable approved baseline SHA: `66d6cc02784a8145c165dcae26908dd74da2dedc`.
- PR #18 portfolio audit merge SHA: `e4a6fb02bb5b4f7391a3dea3e95ecf2179d06a03`. PR #20 process-deviation reconciliation merge SHA: `78ede032c15141f5616699cd6e6210ae526b91be`.
- Post-merge Documentation Quality run #48959711439 passed on PR #18 merge SHA `e4a6fb02bb5b4f7391a3dea3e95ecf2179d06a03`. The three subsequent bookkeeping commits are recorded as an unplanned process deviation in Issue #19. PR #20 reconciled the record and passed exact-head run #48960028866; post-merge run #48960088338 also passed on PR #20 merge SHA `78ede032c15141f5616699cd6e6210ae526b91be`.
- GitHub tag/release object: not published; projects must pin the approved immutable SHA and label it `Approved baseline — untagged`.


## 8. Live central repository verification — 2026-12-12

The following is a live central-repository verification addendum; it does not refresh the project-specific repository snapshots in Sections 1–6:

- Live `engineering-system/main` at this follow-up verification: `0fa89419c6a5965b3920a72350006d34ce23c131` (PR #23 merge SHA; verified from GitHub branch API). PR #22 merge checkpoint: `008def25342e54f38bb40cc9a75a0f9bd5a17e89`; PR #21 checkpoint: `bfc718183bde4e68ac41dd1c8292a2fa760fd694`.
- PR #21 merged at that exact main SHA. PR #21 exact-head Documentation Quality run #48960310291 passed on `66def594f6ee79be10d5b8b17fd33dc209551be0`; post-merge Documentation Quality run #48960363117 passed on live main.
- The immutable approved policy baseline remains `66d6cc02784a8145c165dcae26908dd74da2dedc`; it is not the same as the current main SHA.
- `main.protected=false`; manual controls remain compensating process, not GitHub-enforced protection.
- Issue #3 and Issue #16 remain OPEN because pilot execution and project-local adoption evidence remain incomplete. Their closure gates are consolidated in [Central Readiness and Closure Gates](27-central-readiness-and-closure.md).
- PR #18, #20, #21, #22 and #23 are merged. PR #22 adds central readiness and closure gates (exact-head #48963549482; post-merge #48964080537). PR #23 synchronized the central register/event log with the PR #22 merge (exact-head #48964171867; post-merge #48964198988). PR #21 completed the final documented closure of the direct-push deviation reconciliation; historical commits remain explicitly identified as unreviewed direct pushes, not retroactively validated.
- Project-specific rows above remain dated audit observations and must be refreshed in each project's dedicated workflow before implementation decisions.


## 9. Project adoption refresh — Dama Gostar / HM-SERVICE-001 — 2026-12-12

The initial portfolio audit in Sections 1–6 remains a dated snapshot. The following project-local adoption update was verified after that snapshot:

- Canonical repository: `telar-lab/hossein-mahdavi-services`; current main SHA: `7a9251fce64948454b7a66eb9c5fb9ce48b5b3fe`.
- PR #37 merged ADR-0001 and documentation-quality CI as `1220bf834439c275330ee4f72526fd88bbd9048a`; exact-head run #48833900582 and post-merge run #48964568665 passed.
- PR #46 merged project-local adoption records as `2ef150310348c7b585989d79f9edb0cfd68868ef`; exact-head run #48964921908 and post-merge run #48965037651 passed.
- PR #47 merged the refreshed handoff and event-log evidence as `7a9251fce64948454b7a66eb9c5fb9ce48b5b3fe`; exact-head run #48965117288 and post-merge run #48965166007 passed.
- Project Profile, Control Register, Dependency Register, Event Log and Current Handoff now exist on the project main branch. Audit outcome remains PARTIAL; adoption records do not prove all controls are Verified.
- Project main remains unprotected (`protected=false`). PR #45 remains Draft/open; Web Quality run #48950483920 passed on its exact head, but the branch has no package lockfile and no browser/accessibility QA evidence.
- Issue #42 / PR #43 contract decisions, Issue #35 / PR #38 UX review, open content PRs #32/#34/#41, hosting verification and operations readiness remain material dependencies.

This update does not close central Issue #3: Dama still needs the authorized R1 end-to-end change, R2 tabletop/sandbox exercise and retrospective. It does not close Issue #16: Sania and the remaining portfolio mapping/adoption work are still outstanding.


## 10. Otragh owner-authorized stabilization refresh — 2026-12-14

The owner has superseded the previous Otragh pause for a narrowly scoped bug-stabilization program. The authorization is recorded in `docs/projects/otragh.md`; it does not authorize unrelated feature expansion, Production deployment, live payment/SMS or operational data mutation.

- Verified repository state: main `4384f04ef1d15c49d7907fb74c78710365d78b42`; develop `59e0292d3c8a03f98f8b68ff7249ac6f78b7a1d3`; both currently report native branch protection disabled.
- Production baseline recorded by project docs: package SHA `bcf21678f2268abaea0b6fdab5a3d7e8663bc81a`; source SHA `f4f0c9c19be380e145de57523004a31ec090b365`; production remains FROZEN / NO TOUCH.
- Existing Issues #97, #83, #27, #29 and #158 were updated to reflect owner reports. New Issues #269, #270, #271, #272, #273 and #275 were created for multi-instance workspace, receivables/reconciliation, table scroll, POS card overflow, performance profiling and delivery scooter icon.
- Otragh PR #274 is Draft and not merged. It covers the first invoice-edit correction slice. PR #255 and #259 remain open security dependency work; #274 temporarily includes the exact Composer lockfile content from #255 for CI evaluation and must not be merged before #255 is merged and the diff is rechecked.
- Latest PR #274 Actions jobs completed with failure before runner allocation (runner_id=0, no steps). This is not a test result. The exact cause is not available in the observed job metadata; restore a functioning runner before treating CI as passed/failed.
- Staging preparation is authorized after development gates; any dispatch/runtime test must use a pinned SHA and synthetic data, with real payment/SMS disabled. Production promotion requires separate exact-action owner approval.
- Otragh remains excluded from the central adoption pilot and no portfolio compliance status is inferred from this stabilization authorization.


### Cross-repository Actions runner blocker — 2026-12-14

The same no-runner failure has now been observed on Otragh PR #274 and central Engineering System PR #28: GitHub job metadata reports runner_id=0, empty runner_name and steps=[]. A rerun of Otragh's failed job returned the same result. GitHub Status currently reports Actions operational and no current incident; this does not prove account health or identify the root cause. Treat included compute/budget, repository/organization Actions policy and runner provisioning as unresolved checks. No workflow test result is available until a runner actually starts and records steps. GitHub's billing documentation states that private-repository hosted-runner usage draws from plan-included compute and that usage is blocked after the included amount is consumed when no valid payment method is on file; verify actual account usage before drawing a conclusion. No plan upgrade or spending is authorized by this record.


### Otragh historical backlog disposition — 2026-12-14

- Issue #39 closed as not planned under the current GitHub Free plan. Branch protection remains disabled; the closure is not a compliance pass and the manual governance exception remains in force.
- Issue #56 closed as not planned for the current release because card-to-card is deferred. This does not authorize or promote the existing card-to-card implementation.
- Detailed triage report: https://github.com/telar-lab/otragh/blob/fix/97-invoice-editability-audit-corrections/docs/reports/2026-12-14-owner-bug-stabilization-triage.md
