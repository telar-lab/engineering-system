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


## Architecture and decision framework
- Choose rendering and data-fetching strategy from SEO, personalization, freshness, latency, caching, privacy and hosting constraints; verify the framework's current supported behavior.
- Define component boundaries by responsibility and reuse evidence. Prefer composition and explicit state over deeply coupled abstractions.
- Keep server/client boundaries, cache scope, authorization and tenant context explicit. Client-side checks are never the security boundary.
- Select state ownership deliberately: URL for shareable navigation state, server/cache for remote data, local component state for transient interaction and shared state only for genuinely shared workflows.

## Required implementation artifacts
Component/state inventory; route/rendering map; API/data contract references; responsive and interaction-state matrix; test-to-acceptance map; dependency and bundle impact; visual comparison evidence; known deviations.

## Quality gates
- No secret, privileged key or authorization decision is shipped to the browser.
- All forms have labels, validation, accessible error association, pending state, duplicate-submit protection and recovery behavior.
- Critical journeys work with keyboard, zoom/reflow, screen readers and supported RTL/locales.
- Layouts are tested at project-defined viewports and content extremes; no unintended horizontal overflow.
- Images/fonts/scripts are optimized and loading behavior is measured; avoid layout shifts and unnecessary client JavaScript.
- No new high/critical console, hydration, runtime or network errors remain unexplained.
- Typecheck, lint, relevant tests and production build are run on the exact candidate SHA when supported.

## Failure modes
Watch for hydration mismatch, stale cache leakage across users/tenants, race conditions, uncontrolled inputs, inaccessible custom widgets, unsafe HTML injection, over-fetching, unbounded client bundles, layout shift, keyboard traps and framework-specific security regressions.

## Tooling and measurement
Use browser devtools, profilers, accessibility inspection, bundle analyzers, network traces and automated tests. Pin browser/test versions where visual reproducibility matters. Measure Core Web Vitals where applicable, route-level JavaScript, error rate, interaction latency and user task completion; optimize only measured bottlenecks.

## References and maintenance
Apply docs/04-development.md, docs/05-quality.md, docs/16-product-design-ux.md, POL-07 and WCAG 2.2 where applicable. Re-review on framework/runtime upgrades, rendering/cache changes, new locale/device support or changes to auth/session handling.

## Metrics
Track critical task completion, route-level performance, client error rate, bundle/runtime size, accessibility regression, visual defect escape and frontend rework. Compare before/after on the same target environment and exact SHA.
