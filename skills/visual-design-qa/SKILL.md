---
name: visual-design-qa
description: "Use after frontend implementation when an approved visual source exists, to verify visual fidelity, responsive layouts, RTL, typography, spacing, assets, component states, accessibility and browser screenshots before handoff or release."
version: 1.0.1
owner: Frontend Lead + Quality Engineering
reviewed: 2026-12-26
standards: "POL-05; POL-15; Product Design Workflow v1.0"
---
# Visual Design QA

## Entry conditions
An approved design source exists (Figma frame, prototype, screenshot, wireframe with visual rules or signed-off handoff); a rendered implementation is available in a known environment; exact branch and commit SHA are known.

If no approved visual source exists, report BLOCKED / NOT COMPARABLE; do not invent a baseline.

## Workflow
1. Capture the approved source and implementation at matching viewport dimensions and states.
2. Verify a project-defined matrix covering narrow mobile, common mobile, tablet where relevant and desktop.
3. Compare layout, hierarchy, spacing, typography, colors, borders, radii, icons, image crop, content density and alignment.
4. Check responsive transitions, overflow, wrapping, sticky/fixed elements and touch targets.
5. For RTL products, inspect Persian text, mixed Latin/number strings, punctuation, icons and bidirectional controls.
6. Exercise default, hover, focus, pressed, selected, disabled, loading, empty, error, success and permission states where applicable.
7. Run keyboard and accessibility checks; include contrast and semantic/label review.
8. Inspect console and network errors that affect visible behavior.
9. Record screenshots, viewport, browser, environment, exact SHA, defects and reproducible steps.
10. Classify findings Critical, High, Medium or Low; re-test fixes against the same baseline.

## Acceptance
No Critical or High visual/interaction defect remains open; no material unapproved deviation from brand or design source; primary journeys work at required viewports and writing direction; accessibility baseline and key component states are verified; evidence is tied to exact implementation SHA.

## Guardrails
A screenshot alone does not prove functionality, usability or accessibility. Do not approve from a single viewport. Do not update visual baselines merely to make a diff pass; review and approve the reason for each baseline change. Distinguish an unavailable browser/runner from a passing check.


## Comparison protocol
- Capture the approved source and implementation at matching viewport, zoom, content, locale, data state and interaction state.
- Record source version, implementation SHA, browser/OS, viewport and capture method.
- Compare hierarchy, geometry, spacing, typography, color, assets, crop, content density, responsive transitions and component states.
- Use pixel/image diffs as diagnostics; judge visual defects by user impact and approved design intent rather than raw pixel score alone.

## Required evidence
Source and implementation captures; viewport/state matrix; annotated diffs; defect list with severity; retest captures; unresolved deviations and approval references.

## Quality gates
No PASS without a valid approved visual baseline and exact implementation SHA. Critical pages cover all agreed breakpoints and interaction states. No unintended overflow, clipped content, broken typography, asset substitution or severe visual inconsistency. RTL and mixed-script content are tested where relevant.

## Failure modes
Avoid comparing different content/viewport states, trusting screenshot similarity without interaction testing, ignoring focus/error/loading states, accepting placeholder assets and claiming pixel-perfect accuracy without controlled capture conditions.

## Metrics
High-severity visual defect count, responsive regression rate, design-to-code deviation, rework after handoff and time to resolve visual defects.

## References and maintenance
Apply POL-05, POL-15, docs/16-product-design-ux.md and the approved project design source. Rebaseline only with design-owner approval; preserve previous baseline and reason for change.

## Tooling and verification
Use controlled screenshot capture, browser automation, image-diff tools and device emulation. Record browser/OS/font versions and rendering conditions. Treat automated visual scores as triage signals and inspect each high-impact difference against the approved design intent.
