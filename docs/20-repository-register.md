# Repository Register and Cross-Project Baseline

**Version:** 1.4.0  
**Status:** Approved operational register  
**Prepared:** 2026-12-14  
**Central baseline:** Telar Otragh Lab Shared Engineering System v1.0.0 — approved SHA `66d6cc02784a8145c165dcae26908dd74da2dedc`  
**Latest portfolio/reconciliation evidence:** PR #23 merged as `0fa89419c6a5965b3920a72350006d34ce23c131`; Dama pilot refresh tracked in PR #25 (pending)

This register records verified repository boundaries and portfolio adoption status. The central policy baseline is approved; each project remains responsible for its own implementation, evidence, client approvals and local adoption.

## 1. Verified repository inventory

| Project | Repository | Visibility / access | Default branch / inspected SHA | Current evidence and status |
|---|---|---|---|---|
| Engineering System | `telar-lab/engineering-system` | Private; admin/push | `main` (re-read live before acting) | POL-00–POL-18 approved and merged. Approved v1.0.0 baseline commit `66d6cc02784a8145c165dcae26908dd74da2dedc` remains the immutable policy reference; portfolio audit PR #18 merged as `e4a6fb02bb5b4f7391a3dea3e95ecf2179d06a03`; process-deviation reconciliation PR #20 merged as `78ede032c15141f5616699cd6e6210ae526b91be`, with post-merge Documentation Quality run #48960088338 passed. |
| Dama Gostar / HM-SERVICE-001 | `telar-lab/hossein-mahdavi-services` | Private; admin/push | `main` / `33907cfbfaf1c43c4113af0ccab1c00b4fbdd73a` | Project-local adoption PRs #46/#47 merged. Current main contains only partial unlinked source (`src/app/about/page.tsx`, `tests/editorial-activity-layout.test.mjs`), no package manifest/lockfile or Web/Browser workflows; two main commits have no associated PRs and origin/approval is UNKNOWN. Draft PR #45 head `863a42e79ab88b879759bb9e8ba09314cf3de989` contains the Next.js foundation, package-lock, Web/Browser workflows and tests but is dirty/non-mergeable against current main (base SHA `7a9251f...`; current main is two commits ahead). Older full green code SHA `165ab6...` is historical; current exact-head checks fail before steps/logs. Draft PR #48 head `b366b44f6bbb47700f2f6ecf7f441f332b7fb662` is stacked on #45 and contains material Art Direction v2 UI; G4 handoff remains BLOCKED and no further material UI changes should proceed before acceptance. Draft PR #43 head `6b83bd8941c9556fce1c57e9dc7a5cc8e004c200` contains contract reconciliation only; changes are not on main and contract freeze remains BLOCKED. Main Docs #321 and current PR #43/#45/#48 workflows fail before executable steps/logs; current exact-head validation NOT VERIFIED. Main branch protection remains disabled. No backend, migrations, auth, request persistence, Staging or authorized Production release. Hosting/domain/backup gates remain open; existing Vercel Production-target deployment approval remains a separate R3 blocker in Issue #44. Pilot outcome PARTIAL; detailed evidence in project PR #49 `docs/engineering/MAINLINE-DRIFT-RECONCILIATION-2026-12-14.md`. |
| Sania Elevator | `telar-lab/sania-elevator-platform` | Private; admin/push | `main` / `6c6c5dee6c613baf473d503ff156b07abca48ab5` | Discovery/governance documentation only. No open PRs, no workflow files in inspected main tree, no implementation source. Client Discovery responses pending; MVP, stack, price, timeline and implementation not approved. |
| Otragh | `telar-lab/otragh` | Private; admin/push | `main` / `4384f04ef1d15c49d7907fb74c78710365d78b42`; `develop` / `59e0292d3c8a03f98f8b68ff7249ac6f78b7a1d3` | Production product; many branches and 10 open PRs observed. Owner-directed pause remains controlling. Read-only snapshot only; no audit, merge, issue change or implementation action performed. |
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

The initial portfolio audit and project-local adoption merges remain valid historical milestones. The current delivery-engineering pilot status is:

- Canonical repository: telar-lab/hossein-mahdavi-services; project main SHA: 7a9251fce64948454b7a66eb9c5fb9ce48b5b3fe.
- Project-local adoption records merged through PR #46 (control/dependency/profile records) and PR #47 (handoff/event-log synchronization). Both exact-head and post-merge documentation checks passed.
- PR #45 remains Draft/open/unmerged. Last validated code-bearing SHA 165ab6fac15ebd5feba79cf639ab4e4e04f69d5e passed Web Quality #129, Documentation Quality #153 and Browser Quality #43. Web Quality: npm ci, 25 source tests, ESLint, TypeScript, Production Build, npm audit (0 vulnerabilities at high threshold). Browser Quality: 20 passed / 4 intentional skips, WCAG 2.2 A/AA axe scan with zero violations, 18 screenshots (artifact #16630760872).
- Later documentation-only updates on PR #45 were followed by Actions runs #143/#167/#57, which completed in failure before runner allocation. GitHub job API shows runner_id=0, empty runner_name and steps=[]; no tests executed and no logs exist. Current PR-head CI is therefore NOT VERIFIED. See project DEP-015.
- About copy and detailed service catalogue remain withheld pending client approval; service-detail slugs return 404; Portfolio/Blog remain empty; request submission remains inactive.
- Browser-test tooling is not version-pinned (DEP-013). A Vercel bot comment references a Ready deployment, but the connected Vercel context cannot resolve a project linked to the current repository/commit (DEP-014).
- Issue #42 / PR #43 contract decisions, Issue #35 / PR #38 UX review, open content PRs #32/#34/#41, hosting verification and operations readiness remain material dependencies.
- GitHub branch API confirms project main SHA `7a9251fce64948454b7a66eb9c5fb9ce48b5b3fe` and `protected=false` on 2026-12-12; no platform branch-protection enforcement is active.

This update does not close central Issue #3: Dama still needs the authorized R1 end-to-end change, R2 tabletop/sandbox exercise and retrospective. It does not close Issue #16 or declare the project compliant. No Production authorization is granted.


## 7. Dama Gostar live-state correction — 2026-12-14

The prior Dama row and profile snapshot were superseded after a fresh project-repository read. Main is now `33907cfbfaf1c43c4113af0ccab1c00b4fbdd73a`; two commits since `7a9251f` have no associated PRs. PR #45 is Draft and dirty/non-mergeable against main; PR #48 is stacked on #45 with G4 blocked; PR #43 remains Draft with contract freeze blocked. Current exact-head Actions fail before steps/logs. The project remains PARTIAL and not Production-ready. This correction is sourced from the project audit PR #49 and does not imply project merge or implementation acceptance.
