---
name: frontend-engineering
description: "Use for implementing, refactoring or debugging frontend interfaces, responsive pages, forms, dashboards, components, client state, accessibility, performance and design-system integration. Material visual changes require an inspected codebase and approved UX/UI handoff."
version: 1.1.0
owner: Frontend Lead
reviewed: 2026-12-13
standards: "POL-04; POL-05; POL-15"
---
# Frontend Engineering

## Required inputs
- Exact repository, branch, commit and target environment.
- Framework/version, routing, rendering, state, styling, component library and test setup.
- Approved UX/UI handoff or documented reason why the change is implementation-only.
- Design tokens, assets, content source and responsive/RTL requirements.

## Workflow
1. Read project instructions, profile, applicable standards, current issue and architecture decisions.
2. Inspect implementation, dependencies, tests, build scripts and current behavior before editing.
3. Confirm approved design source, component states, content, breakpoints, RTL behavior and acceptance criteria. Escalate missing material design decisions rather than inventing them.
4. Map components to user tasks and domain boundaries; reuse existing patterns when meaning and behavior match.
5. Implement semantic, accessible, responsive UI using project conventions and typed contracts.
6. Keep presentation, domain logic, data access and state ownership explicit.
7. Implement applicable default, hover, focus, pressed, selected, disabled, loading, empty, validation, error, success and permission states.
8. Integrate semantic design tokens; avoid scattered raw colors, spacing and typography values.
9. Optimize fonts, images, bundles, rendering and network waterfalls based on measurement.
10. Add unit/component/integration/E2E coverage for critical journeys and regressions.
11. Verify console/network errors, keyboard use, responsive breakpoints, RTL, accessibility and visual alignment with the approved design.
12. Record deviations, commands, results, exact SHA and remaining limitations.

## Definition of frontend completion
Acceptance criteria pass on the exact current commit; no unexplained deviation from approved screens/tokens; critical responsive and interaction states are implemented; no new critical/high accessibility or UX defect; tests, lint, typecheck and production build are run where supported and results recorded.

## Guardrails
Avoid giant components, duplicated business logic, unsafe HTML, hidden global state and unnecessary dependencies. Never expose secrets in client bundles. Preserve existing behavior and conventions. A successful build alone does not establish visual or UX acceptance.
