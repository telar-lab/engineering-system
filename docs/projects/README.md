# Project Engineering Profiles
Profiles are initialized from information available to the team. Unknowns are explicit; these records do not replace repository inspection, client approval or contract evidence.

| Project | ID | Status | Engineering System adoption | Profile |
|---|---|---|---|
| Dama Gostar | HM-SERVICE-001 | Phase 1 quality-first delivery active; Issue #42 and product QA gates remain open | POL-19 CI PR #121, POL-21 PR #122, ACDP PR #123 and evidence sync PR #125 merged; GitHub Projects board pending | [Profile](dama-gostar.md) |
| Otragh | OTRAGH-CORE | ACTIVE — owner-authorized development; Sprint 0 not accepted; Production frozen | POL-21 PR #520, scoped RBAC PR #519, ACDP PR #521 and status/control refresh PR #523 merged to develop; GitHub Projects board pending | [Profile](otragh.md) |
| Banoye Shomal | BANOOYE-SHOMAL | Client product; two similarly named candidate repositories found; canonical mapping unresolved | BLOCKED — repo identity and write authority unresolved | [Profile](banoye-shomal.md) |
| ResearchOS | RESEARCHOS | Product definition / PRD evolution; no verified company repository mapping | BLOCKED — repository identity and authority unresolved | [Profile](researchos.md) |
| Sheypoor Shomal | SHEYPOOR-SHOMAL | Intake / scope not yet verified; no repository match found in current search | BLOCKED — identity, scope and repository mapping unresolved | [Profile](sheypoor-shomal.md) |
| Hossein Mahdavi | HOSSEIN-MAHDAVI | Separate profile; relationship to Dama Gostar client/repository not established | BLOCKED — project identity and repository mapping unresolved | [Profile](hossein-mahdavi.md) |
| Sania Elevator | SANIA-ELEVATOR | Discovery only; awaiting authorized client response; no implementation approved | POL-20/POL-21 PR #9 and ACDP PR #10 merged; GitHub Discovery view pending | [Profile](sania-elevator.md) |
| Engineering System | TELAR-ENG-SYS | Active internal governance; POL-20/POL-21/ACDP, operational templates, POL-07 and public-only portfolio register maintained | Central PRs #59, #61, #62, #63, #64, #65, #66, #68, #69, #70 and #72 merged; GitHub Company Portfolio Project pending | [Profile](../../README.md) |

Update only with verified repository, environment, client and owner evidence. Never copy one project's stack or operational constraints into another. GitHub Projects URLs remain unset until live boards are created and read back.


## Portfolio adoption

The Engineering System adoption portfolio is tracked in [Issue #16](https://github.com/telar-lab/engineering-system/issues/16). No project is presumed compliant. Two complementary pilots have been selected by comparative portfolio review: Dama Gostar for delivery-engineering adoption and Sania Elevator for discovery-governance adoption. Neither is a company-wide stack or architecture template. Future projects must receive a Project ID, profile and adoption record during intake.


## Company Portfolio and Project Operations — 2027-01-01

The Notion Company Project Portfolio is the company-wide portfolio index and currently contains eight records: four projects with verified canonical repositories (Otragh, Dama Gostar, Sania Elevator, Engineering System) and four Blocked/Unverified portfolio-only records (Banoye Shomal, ResearchOS, Sheypoor Shomal and the separate Hossein Mahdavi engagement). It is a management index only; GitHub Issues/PRs remain the execution source of truth. POL-21 v1.0.0 is merged on central `main` (PR #59; Documentation Quality #611 PASS); POL-20 v1.1.0 / ACDP via PR #61; daily/weekly/iteration templates via PR #62; local project adoption evidence via PR #63; final project portfolio evidence via PR #64; Engineering System register row via PR #65; public repository data-handling standard via PR #68; project-local public exposure adoption via PR #69; POL-07 template propagation via PR #70; public-only register and audit reconciliation via PR #72. PR #70 exact-head #53187137257 and post-merge #53187354840 PASS; PR #72 exact-head #53187672464 and post-merge #53187897697 PASS. Current central main: `436bbef66ed492f063df2bb52264950b718561d4`.

- Otragh: POL-21 [PR #520](https://github.com/telar-lab/otragh/pull/520), scoped POS RBAC [PR #519](https://github.com/telar-lab/otragh/pull/519), ACDP [PR #521](https://github.com/telar-lab/otragh/pull/521) and status/control refresh [PR #523](https://github.com/telar-lab/otragh/pull/523) merged to Develop. Current Develop: `0376706528d9e62dbc521beb75a34038f886da9e`; exact-head Backend Quality #53162236109 PASS. Issue #372 remains open; Sprint 0 is not accepted; Production remains frozen.
- Dama Gostar: GitHub-hosted CI correction [PR #121](https://github.com/telar-lab/hossein-mahdavi-services/pull/121), POL-21 [PR #122](https://github.com/telar-lab/hossein-mahdavi-services/pull/122), ACDP [PR #123](https://github.com/telar-lab/hossein-mahdavi-services/pull/123) and evidence sync [PR #125](https://github.com/telar-lab/hossein-mahdavi-services/pull/125) merged. Current main: `0b9c786190e78f665ab179c241b479ba5e3934c1`; exact-head and post-merge Documentation Quality PASS. Product delivery gates remain open.
- Sania Elevator: POL-20/POL-21 [PR #9](https://github.com/telar-lab/sania-elevator-platform/pull/9) and ACDP [PR #10](https://github.com/telar-lab/sania-elevator-platform/pull/10) merged. Current main: `7694f211354edf14036b673cded6c98772075e14`; exact-head and post-merge Documentation Quality PASS. Discovery-only boundary remains.
- Four portfolio-only records remain Blocked/Paused until canonical repo, owner and access are verified. No GitHub execution board or progress percentage is created for those records.

GitHub Projects v2 boards, live URLs, fields, Iterations, safe automation and end-to-end adoption verification remain pending in [Issue #58](https://github.com/telar-lab/engineering-system/issues/58). Public-repository exposure audit remains open in [Issue #67](https://github.com/telar-lab/engineering-system/issues/67); current evidence includes an unverified Otragh backup bundle, an Otragh contact value matching the public storefront footer pending owner confirmation, 52 Otragh Actions artifacts (3 representative artifacts sampled; 49 remain uninspected), and unverified Secret Scanning alert state. No credential leak is confirmed.

## 2026-12-12 portfolio baseline audit

The initial read-only audit is recorded in [Portfolio Baseline Audit](../adoption/2026-12-12-portfolio-baseline-audit.md). Outcomes are not compliance declarations:
- Dama Gostar: PARTIAL.
- Sania Elevator: PARTIAL.
- Otragh: NOT ASSESSED (owner-directed pause).
- Banoye Shomal, ResearchOS, Sheypoor Shomal and separate Hossein Mahdavi profile: BLOCKED pending repository/identity/authority mapping.

Pilot approach selected from current portfolio evidence:
- Dama Gostar: bounded delivery-engineering adoption pilot (R2 controls; no Production authority).
- Sania Elevator: discovery-governance adoption pilot (no implementation authorization).
These are complementary pilots, not a company-wide stack or architecture template. Otragh's active-development governance adoption is now recorded separately in its profile. Company-wide POL-20/POL-21/ACDP local adoption is complete for the three verified project repositories; GitHub Projects board adoption remains pending.


## Portfolio-only records (no verified canonical repository)

The following four records are tracked in the private [Notion Company Project Portfolio](https://app.notion.com/p/448b73a448ec81c39902cf583f9cbb2b), but deliberately have no repository-specific Project Profile until owner/repository identity is confirmed:

| Project | Portfolio status | Blocker |
|---|---|---|
| Banoye Shomal | Blocked | Two same-name repositories surfaced in a prior audit; official repository and access are not verified. |
| ResearchOS | Paused / Blocked | PRD v0.2 is known; canonical repository and owner are not confirmed. |
| Sheypoor Shomal | Blocked | Historical Header/Footer/build status exists; canonical repository and current SHA are not verified. |
| Hossein Mahdavi — Independent Engagement | Blocked | Must be confirmed as distinct from Dama Gostar before a repository/profile is assigned. |

Do not create a replacement repository, duplicate Issues, attach an unverified repository to a GitHub Project, or report progress for these records until canonical identity and access are confirmed.
