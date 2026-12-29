---
name: ux-ui-engineering
description: "Use for user research synthesis, UX audits, user journeys, information architecture, navigation, wireframes, interaction design, responsive behavior, RTL, accessibility and design handoff. Do not use for implementation-only coding; route implementation to frontend-engineering."
version: 1.1.2
owner: Product + Design
reviewed: 2026-12-27
standards: "POL-15; Product Design Workflow v1.0"
---
# UX/UI Engineering

## Purpose
Turn verified user and business needs into clear, testable product experiences. Start with user tasks and evidence, not screen decoration. Own experience research, interaction architecture and design handoff; frontend implementation belongs to `frontend-engineering`.

## Required inputs
- Project profile, repository identity and current product state.
- Product goals, user roles, business rules, permissions and constraints.
- Existing journeys/screens, analytics or research where available, and approved brand assets.
- Customer-approved content and decisions, where applicable.
- Supported devices, browsers, locales, assistive technologies and acceptance owners.

Mark missing information as unknown; do not fabricate research, analytics or approval.

## Workflow
1. Read project instructions, profile, applicable standards, current issue and design records.
2. Inspect the live implementation and existing flows; identify what works and must be preserved.
3. Separate verified evidence, assumptions, hypotheses and unknowns. Identify user roles, tasks, context, pain points and desired outcomes.
4. Select research/audit methods based on uncertainty; record question, method, participants/sample limits, date and confidence.
5. Audit critical journeys and classify friction by severity, reach and user impact.
6. Define scope, non-goals, business rules, permissions, content requirements and measurable acceptance criteria.
7. Produce information architecture: sitemap, navigation model, page hierarchy, labels and content/data grouping.
8. Map primary, alternate, empty, loading, error, permission-denied, retry and recovery journeys.
9. Produce wireframes and interaction specifications before high-fidelity styling.
10. Define product-specific visual direction using approved brand assets; preserve supplied logos/artwork unless edit permission exists.
11. Coordinate with `design-system-engineering` on semantic tokens, typography, grids, components, variants and states.
12. Create high-fidelity screens/prototypes for critical journeys and validate representative tasks before implementation.
13. Handoff approved design source, flows, component variants, content, responsive/RTL rules, accessibility notes, assets and acceptance criteria.
14. Record decisions, open questions, deviations and evidence in project documentation.

## Required outputs
- UX audit/findings where an existing experience exists.
- User/task and journey inventory with evidence and sample limitations.
- Sitemap/information architecture and critical task flows.
- Wireframes or prototype for material UI changes.
- Interaction/state matrix and product-specific visual direction.
- Design handoff with content, assets, responsive/RTL, accessibility and acceptance criteria.
- Prioritized findings with severity, reproduction/context and owner.

## Research and evidence method
- Select methods by uncertainty: interviews for motivations/workarounds, contextual inquiry for real workflows, usability tests for task friction, surveys for structured breadth and analytics for observed behavior.
- Record research question, participant criteria, sample limitations, method, date, findings and confidence. Distinguish direct observation from interpretation.
- Do not claim statistical representativeness from small qualitative samples. Recruit participants matching target roles where feasible.
- Convert findings into problem statements and prioritized opportunities; preserve contradictory evidence rather than averaging it away.
- When direct user research is unavailable, label expert review and assumptions clearly; do not present them as user validation.

## Interaction and information architecture quality
- Define navigation taxonomy, page purpose, content hierarchy, user orientation, search/filter behavior and permission-aware visibility.
- Specify critical interaction states: validation, empty, loading, error, success, disabled, permission denied, retry and destructive confirmation.
- Define responsive behavior by content and task constraints, not only named device widths.
- Ensure forms minimize cognitive load, preserve entered data after recoverable errors and explain required formats and consequences.
- Align labels and terminology with user vocabulary and the product's approved content/locale system.

## Quality gates
- Critical tasks are testable end-to-end and navigation labels are understandable to target users.
- No unresolved Critical/High usability blocker remains at handoff unless an authorized exception records impact, mitigation, owner and expiry.
- Business rules, data meaning and permissions are preserved; primary, alternate and recovery states are specified.
- Keyboard, screen-reader, zoom/reflow, contrast, focus, touch and RTL requirements are reviewed with `accessibility-engineering`.
- Visual QA compares rendered implementation to the approved source at matching states/viewports and exact implementation SHA.
- Findings distinguish observed evidence, interpretation, hypothesis and unknown; sample size and limitations accompany research claims.

## Guardrails
Never invent user research, analytics, testimonials, client approvals or product capabilities. Do not treat visual preference or competitor similarity as usability evidence. Do not silently remove working behavior, domain rules or access boundaries. Shared company patterns do not imply one universal product identity. Do not begin material implementation when the visual target or intended user outcome is unresolved.

## Failure modes
Avoid aesthetic-only redesigns, generic personas, invented research, inaccessible custom controls, inconsistent terminology, missing error recovery, overlong forms, deceptive patterns, permission-blind navigation and unreviewed content that changes business meaning.

## Metrics
Measure critical-task success, completion time, user error/recovery, navigation success, comprehension, abandonment, accessibility defects, support contacts and design-handoff rework. Record method, participant profile, sample size and limitations for each result.

## Tooling and verification
Use Figma/prototypes, journey maps, research repositories, usability-test recordings, analytics and browser evidence only with approved access and privacy controls. Record source version, viewport, state, implementation SHA and capture method. Use automated tools as aids; human task evaluation and accessibility checks remain necessary.

## References and maintenance
Apply POL-15, docs/16-product-design-ux.md, docs/28-product-design-workflow.md, WCAG 2.2 where applicable, docs/35-company-skills-capability-and-depth-audit.md and the approved project design source. Re-review when user roles, business rules, supported locales, device mix, critical journeys or design tooling change.
