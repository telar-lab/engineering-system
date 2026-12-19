---
name: ux-ui-engineering
description: "Use for user research synthesis, UX audits, user journeys, information architecture, navigation, wireframes, interaction design, responsive behavior, RTL, accessibility and design handoff. Do not use for implementation-only coding; route implementation to frontend-engineering."
version: 1.1.0
owner: Product + Design
reviewed: 2026-12-13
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
