# Project Engineering Profiles
Profiles are initialized from information available to the team. Unknowns are explicit; these records do not replace repository inspection, client approval or contract evidence.

| Project | ID | Status | Engineering System adoption | Profile |
|---|---|---|---|
| Dama Gostar | HM-SERVICE-001 | Phase 1 delivery active; current exact status must be reconciled from live Issues/PRs and acceptance evidence | POL-19 CI correction PR #121 and POL-21 local adoption PR #122 merged; GitHub Projects board pending | [Profile](dama-gostar.md) |
| Otragh | OTRAGH-CORE | ACTIVE — owner-authorized product development; Release/Production frozen | POL-21 local adoption PR #520 merged to develop; GitHub Projects board pending | [Profile](otragh.md) |
| Banoye Shomal | BANOOYE-SHOMAL | Client product; two similarly named candidate repositories found; canonical mapping unresolved | BLOCKED — repo identity and write authority unresolved | [Profile](banoye-shomal.md) |
| ResearchOS | RESEARCHOS | Product definition / PRD evolution; no verified company repository mapping | BLOCKED — repository identity and authority unresolved | [Profile](researchos.md) |
| Sheypoor Shomal | SHEYPOOR-SHOMAL | Intake / scope not yet verified; no repository match found in current search | BLOCKED — identity, scope and repository mapping unresolved | [Profile](sheypoor-shomal.md) |
| Hossein Mahdavi | HOSSEIN-MAHDAVI | Separate profile; relationship to Dama Gostar client/repository not established | BLOCKED — project identity and repository mapping unresolved | [Profile](hossein-mahdavi.md) |
| Sania Elevator | SANIA-ELEVATOR | Discovery only; awaiting authorized client responses; no implementation approved | POL-20/POL-21 local adoption PR #9 merged; GitHub Discovery view pending | [Profile](sania-elevator.md) |

Update only with verified repository, environment, client and owner evidence. Never copy one project's stack or operational constraints into another. GitHub Projects URLs remain unset until live boards are created and read back.


## Portfolio adoption

The Engineering System adoption portfolio is tracked in [Issue #16](https://github.com/telar-lab/engineering-system/issues/16). No project is presumed compliant. Two complementary pilots have been selected by comparative portfolio review: Dama Gostar for delivery-engineering adoption and Sania Elevator for discovery-governance adoption. Neither is a company-wide stack or architecture template. Future projects must receive a Project ID, profile and adoption record during intake.


## Company Portfolio and Project Operations — 2027-01-01

The Notion Company Project Portfolio contains the four current canonical entries and is a management index only; GitHub Issues/PRs remain the execution source of truth. POL-21 v1.0.0 is merged on central `main` (PR #59; merge SHA `e8744dd36612f2d275ec4fb10d6057849b2ab38f`; Documentation Quality #611 PASS). POL-20 v1.1.0 / ACDP is merged via PR #61; daily/weekly/iteration templates are merged via PR #62. GitHub Projects v2 boards are not yet created or adopted; track this work in [Issue #58](https://github.com/telar-lab/engineering-system/issues/58).

- Otragh: local POL-21 adoption merged via [PR #520](https://github.com/telar-lab/otragh/pull/520); Develop/Release/Production gates remain separate.
- Dama Gostar: GitHub-hosted CI correction [PR #121](https://github.com/telar-lab/hossein-mahdavi-services/pull/121) and POL-21 adoption [PR #122](https://github.com/telar-lab/hossein-mahdavi-services/pull/122) merged.
- Sania Elevator: POL-20/POL-21 adoption [PR #9](https://github.com/telar-lab/sania-elevator-platform/pull/9) merged; Discovery-only boundary remains.

All three repositories have local governance references. GitHub Project board creation, live URLs, fields, Iterations, automation and end-to-end adoption verification remain pending.

## 2026-12-12 portfolio baseline audit

The initial read-only audit is recorded in [Portfolio Baseline Audit](../adoption/2026-12-12-portfolio-baseline-audit.md). Outcomes are not compliance declarations:
- Dama Gostar: PARTIAL.
- Sania Elevator: PARTIAL.
- Otragh: NOT ASSESSED (owner-directed pause).
- Banoye Shomal, ResearchOS, Sheypoor Shomal and separate Hossein Mahdavi profile: BLOCKED pending repository/identity/authority mapping.

Pilot approach selected from current portfolio evidence:
- Dama Gostar: bounded delivery-engineering adoption pilot (R2 controls; no Production authority).
- Sania Elevator: discovery-governance adoption pilot (no implementation authorization).
These are complementary pilots, not a company-wide stack or architecture template. Otragh is excluded while paused.
