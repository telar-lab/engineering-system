---
name: ux-ui-engineering
description: "Use for user research synthesis, UX audits, user journeys, information architecture, navigation, wireframes, interaction design, responsive behavior, RTL, accessibility and design handoff. Do not use for implementation-only coding; route implementation to frontend-engineering."
version: 1.1.1
owner: Product + Design
reviewed: 2026-12-26
standards: "POL-15; Product Design Workflow v1.0"
---
# UX/UI Engineering

## Purpose
Turn verified user and business needs into clear, testable product experiences. Start with tasks and evidence, not screen decoration.

## Required inputs
- Project profile, repository identity and current state.
- Product goals, user roles, business rules and known constraints.
- Existing journeys/screens and available brand assets.
- Customer-approved content and decisions, where applicable.
Mark missing information as unknown; do not fabricate research or approval.

## Workflow
1. Read project instructions, profile, applicable standards, current issue and design records.
2. Inspect the live implementation and existing flows; identify what works and what must be preserved.
3. Separate verified evidence, assumptions, hypotheses and unknowns. Identify user roles, tasks, context, pain points and outcomes.
4. Audit critical journeys and classify friction by severity and user impact.
5. Define scope, non-goals, business rules, permissions, content requirements and measurable acceptance criteria.
6. Produce information architecture: sitemap, navigation model, page hierarchy, labels and content/data grouping.
7. Map primary, alternate, empty, loading, error, permission and recovery journeys.
8. Produce wireframes and interaction specifications before high-fidelity styling.
9. Define product-specific visual direction using approved brand assets and references. Preserve supplied logos and brand artwork unchanged unless explicit permission to edit them exists.
10. Coordinate with design-system-engineering to define semantic tokens, typography, grids, components and states.
11. Create high-fidelity screens/prototypes for critical journeys and validate representative tasks before implementation.
12. Handoff approved design source, flows, component variants, content, responsive rules, accessibility notes, assets and acceptance criteria.
13. Record decisions, open questions, deviations and evidence in project documentation.

## Required outputs
- UX audit/findings where an existing experience exists.
- User/task and journey inventory.
- Sitemap / information architecture.
- Wireframes or prototype for material UI changes.
- Product-specific visual direction and design handoff.
- Prioritized UX findings and observable acceptance criteria.

## Quality gates
Navigation and labels use the user's language; primary tasks are clear; responsive, RTL and accessibility are intentional; forms and data-heavy views cover validation and recovery; business rules and permissions are preserved. Critical and High UX defects block implementation handoff unless an authorized, documented exception exists.

## Guardrails
Never invent user research, analytics, testimonials, client approvals or product capabilities. Do not treat visual preference or competitor similarity as usability evidence. Do not silently remove working behavior, domain rules or access boundaries. Shared company patterns do not imply one universal product identity. Do not start implementation when the visual target or intended user outcome is unresolved.


## Research and evidence method
- Select methods by uncertainty: interviews for motivations/workarounds, contextual inquiry for real workflows, usability tests for task friction, surveys for structured breadth and analytics for observed behavior.
- Record research question, participant criteria, sample limitations, method, date, findings and confidence. Distinguish direct observation from interpretation.
- Do not claim statistical representativeness from small qualitative samples. Use representative task scenarios and recruit users matching the target roles where feasible.
- Convert findings into problem statements and prioritized opportunities; preserve contradictory evidence rather than averaging it away.

## Interaction and information architecture quality
- Define navigation taxonomy, page purpose, content hierarchy, user orientation, search/filter behavior and permission-aware visibility.
- Specify every critical interaction state, including validation, empty, loading, error, success, disabled, permission denied, retry and destructive confirmation.
- Define responsive behavior by content and task constraints, not only named device widths.
- Ensure forms minimize cognitive load, preserve entered data after recoverable errors and explain required formats and consequences.

## Design review artifacts
Produce research plan/findings, journey maps, task flows, information architecture, wireframes, interaction/state matrix, prototype, design rationale, responsive/RTL rules, content specification and implementation handoff. Link each major design decision to evidence or mark it as a hypothesis.

## Quality gates
Critical tasks must be testable end-to-end. Navigation labels are understandable to target users. The design has no unresolved critical/high usability blocker at handoff. Keyboard, screen-reader, zoom/reflow, contrast, focus, touch and RTL requirements are explicitly reviewed with accessibility-engineering. Visual design QA must compare the rendered implementation to the approved source at matching states and viewports.

## Failure modes
Avoid aesthetic-only redesigns, generic personas, invented research, inaccessible custom controls, inconsistent terminology, missing error recovery, overlong forms, deceptive patterns and unreviewed content that changes business meaning.

## Tooling and metrics
Use Figma/prototypes, journey maps, research repositories, usability test recordings and analytics only with approved access and privacy controls. Measure task success, completion time, error/recovery rate, navigation success, comprehension, abandonment and support contacts; document sample size and limitations.

## References and maintenance
Apply POL-15, docs/16-product-design-ux.md, docs/28-product-design-workflow.md, WCAG 2.2 where applicable, and docs/35-company-skills-capability-and-depth-audit.md. Re-review when user roles, business rules, supported locales, device mix or critical journeys change.

## Metrics
Track critical-task success, completion time, user error/recovery, navigation success, comprehension, abandonment, accessibility defects and design handoff rework. Record method, participant profile and sample limitations for each result.

## References and maintenance
Apply POL-15, docs/16-product-design-ux.md, docs/28-product-design-workflow.md, WCAG 2.2 where applicable and docs/35-company-skills-capability-and-depth-audit.md. Re-review when user roles, product flows, locale or platform scope changes.
