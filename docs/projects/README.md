# Project Engineering Profiles
Profiles are initialized from information available to the team. Unknowns are explicit; these records do not replace repository inspection, client approval or contract evidence.

| Project | ID | Status | Engineering System adoption | Profile |
|---|---|---|---|
| Dama Gostar | HM-SERVICE-001 | Phase 1 frontend foundation in Draft PR #45 (DIRTY; local snapshot checks pass); PR #61 docs self-hosted check passes with Vercel blocked; main remains documentation baseline | PARTIAL — profile refreshed 2026-12-22; project-local adoption records remain open | [Profile](dama-gostar.md) |
| Otragh | OTRAGH-CORE | Active product; bounded development resumed by owner 2026-12-15; Release/Production frozen; MSI MySQL gates passed run 51021473944 | PARTIAL — profile refreshed 2026-12-22; adoption audit remains open | [Profile](otragh.md) |
| Banoye Shomal | BANOOYE-SHOMAL | Client product; two similarly named candidate repositories found; canonical mapping unresolved | BLOCKED — repo identity and write authority unresolved | [Profile](banoye-shomal.md) |
| ResearchOS | RESEARCHOS | Product definition / PRD evolution; no verified company repository mapping | BLOCKED — repository identity and authority unresolved | [Profile](researchos.md) |
| Sheypoor Shomal | SHEYPOOR-SHOMAL | Intake / scope not yet verified; no repository match found in current search | BLOCKED — identity, scope and repository mapping unresolved | [Profile](sheypoor-shomal.md) |
| Hossein Mahdavi | HOSSEIN-MAHDAVI | Separate profile; relationship to Dama Gostar client/repository not established | BLOCKED — project identity and repository mapping unresolved | [Profile](hossein-mahdavi.md) |
| Sania Elevator | SANIA-ELEVATOR | Discovery intake; private repository contains governance/discovery docs only; runner smoke PR #6 green | PARTIAL — profile refreshed 2026-12-22; no implementation authorization implied | [Profile](sania-elevator.md) |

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
These are complementary pilots, not a company-wide stack or architecture template. Otragh was excluded while paused at the time of this baseline.

## 2026-12-22 profile refresh

- Otragh's earlier pause was superseded by the owner's 2026-12-15 authorization for bounded product development; Release/Production remain frozen. The profile now records `main`/`develop`/security-branch SHAs, the successful MySQL run `51021473944`, PR #293/#294/#296 state, and local frontend checks on the `cf9f575` snapshot.
- Dama Gostar profile now records PR #61's self-hosted documentation success with external Vercel blocked, PR #45's current DIRTY/Draft state with a present lockfile, and local Node.js 24.24.0 `npm ci`/test/lint/typecheck/build results on the PR #45 snapshot.
- Sania Elevator profile now records the verified private repository, documentation-only main branch, PR #5/#6 state and the successful MSI runner smoke runs.
- These updates are evidence refreshes only; no compliance status, merge approval or Production authorization is granted.
