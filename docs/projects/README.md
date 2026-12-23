# Project Engineering Profiles
Profiles are initialized from information available to the team. Unknowns are explicit; these records do not replace repository inspection, client approval or contract evidence.

| Project | ID | Status | Engineering System adoption | Profile |
|---|---|---|---|
| Dama Gostar | HM-SERVICE-001 | Phase 1 frontend foundation in draft PR #45; main remains documentation baseline | PARTIAL — standalone profile refreshed 2026-12-23; naming PR #62, docs PR #61, browser/backend capabilities unverified | [Profile](dama-gostar.md) |
| Otragh | OTRAGH-CORE | Active development; Staging/Production frozen; PR #296/#294 CLEAN, PR #290 Draft gated by Issue #286 | PARTIAL — active project; Dual Workstation handoff 2026-12-23; self-hosted heavy CI unverified | [Profile](otragh.md) |
| Banoye Shomal | BANOOYE-SHOMAL | Client product; two similarly named candidate repositories found; canonical mapping unresolved | BLOCKED — repo identity and write authority unresolved | [Profile](banoye-shomal.md) |
| ResearchOS | RESEARCHOS | Product definition / PRD evolution; no verified company repository mapping | BLOCKED — repository identity and authority unresolved | [Profile](researchos.md) |
| Sheypoor Shomal | SHEYPOOR-SHOMAL | Intake / scope not yet verified; no repository match found in current search | BLOCKED — identity, scope and repository mapping unresolved | [Profile](sheypoor-shomal.md) |
| Hossein Mahdavi | HOSSEIN-MAHDAVI | Separate profile; relationship to Dama Gostar client/repository not established | BLOCKED — project identity and repository mapping unresolved | [Profile](hossein-mahdavi.md) |
| Sania Elevator | SANIA-ELEVATOR | Discovery preparation complete; awaiting authorized client responses | PARTIAL — refreshed 2026-12-23; self-hosted runner smoke PR #6 CLEAN; discovery-governance adoption records remain open | [Profile](sania-elevator.md) |

Update only with verified repository, environment, client and owner evidence. Never copy one project's stack or operational constraints into another.


## Portfolio adoption

The Engineering System adoption portfolio is tracked in [Issue #16](https://github.com/telar-lab/engineering-system/issues/16). No project is presumed compliant. Two complementary pilots have been selected by comparative portfolio review: Dama Gostar for delivery-engineering adoption and Sania Elevator for discovery-governance adoption. Neither is a company-wide stack or architecture template. Future projects must receive a Project ID, profile and adoption record during intake.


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
