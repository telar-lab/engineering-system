# Product Design Workflow — Company Standard

**Version:** 1.0.1  
**Status:** Proposed implementation standard; governed by POL-15 and Skills Governance  
**Prepared:** 2026-12-13  
**Applies to:** New products, major redesigns, UX modernization and material user-facing features.

## 1. Purpose

Make product experience, visual quality and design-to-code fidelity explicit engineering outcomes. The company standardizes the process and acceptance bar; each product retains its own brand, domain language, architecture and technical constraints.

This document operationalizes the Product Design, UX & UI Engineering Standard (POL-15). It does not silently amend that policy or grant production/client approval.

## 2. Required lifecycle

| Gate | Work | Evidence required | Exit condition |
|---|---|---|---|
| G0 — Preflight | Verify project, repository, branch, profile, owners, architecture, current state and constraints | Preflight record, exact SHA, source links, unknowns | Scope and source of truth are clear |
| G1 — Discovery | Identify users, tasks, context, pain, business rules and outcomes; audit current experience | Research/evidence log, UX audit, problem statement | User problem and intended outcome are explicit |
| G2 — UX architecture | Define sitemap, navigation, content hierarchy, critical journeys and recovery paths | Sitemap, flows, wireframes, acceptance criteria | Critical tasks and information architecture are coherent |
| G3 — Visual foundation | Establish brand direction, semantic tokens, typography, grid, components and states | Brand constraints, design tokens, component inventory | Product-specific visual system is documented |
| G4 — Design validation | Produce high-fidelity screens/prototype and walk through representative tasks | Approved design source, prototype, findings and decisions | Material design decisions are resolved and handoff is complete |
| G5 — Implementation | Build reusable responsive interfaces against approved handoff | Code, component notes, tests, documented deviations | Functional implementation matches approved behavior and design |
| G6 — Quality verification | Test critical journeys, viewports, RTL, accessibility, visual fidelity and regressions | QA report, screenshots, exact SHA, test results | No open Critical/High UX, visual or accessibility defect |
| G7 — Release readiness | Confirm limitations, operational readiness, approvals and handoff | Release record, known issues, support/rollback notes | Authorized release gate is satisfied |

## 3. Discovery and evidence

For each material initiative, distinguish verified facts from repository/product evidence, hypotheses requiring validation, temporary assumptions and unknowns. Do not invent personas, interviews, customer feedback, analytics, testimonials, service promises or client approvals. When direct research is unavailable, label work as a heuristic audit or hypothesis-driven design.

## 4. Brand and visual direction

Each product must have its own visual identity and design rationale. Use actual approved logo, banner, imagery, typography and brand constraints as source material. Do not recolor, redraw, crop destructively or replace approved brand artwork without explicit permission.

Derive the interface palette from verified brand materials, then test semantic contrast and usability. Brand colors are not automatically suitable for every text, surface or interactive state. Use semantic tokens rather than raw values scattered through components.

Competitor references may inform patterns and market expectations; they must not be copied as a substitute for product strategy, brand ownership or usability validation.

## 5. Design system minimum

Document, as applicable:
- Semantic color roles for text, surfaces, borders, focus, actions and status.
- Typography families, scale, weights, line heights and readable widths.
- Spacing, grid, containers, breakpoints, radii, elevation and motion.
- Component inventory, variants and interaction states.
- Forms, navigation, tables, dialogs, feedback and data-display patterns.
- RTL/LTR, localization, mixed-script and formatting rules.
- Design-to-code mapping, ownership and version/change notes.

Reuse company patterns only when user meaning and behavior match. Do not force identical visual styling across unrelated products.

## 6. Design handoff contract

A material UI change is ready for implementation only when the handoff identifies user/task and acceptance criteria; approved design source and version; screens/routes and component inventory; content and asset sources; responsive breakpoints; RTL/localization behavior; component states and interaction rules; accessibility requirements; business rules, permissions and data meaning; known limitations and explicit deviations.

## 7. Visual and UX acceptance

For material user-facing changes, verify primary task completion; hierarchy, labels and grouping; visual alignment with approved brand/design source; narrow mobile, common mobile, tablet where relevant and desktop; RTL and mixed Persian/Latin content where applicable; loading, empty, error, success, disabled, focus and permission states; keyboard operation, focus order, semantic labels and contrast; and no critical regression in existing behavior.

Severity:
- **Critical:** core task blocked, misleading critical data, irreversible/financial error risk or severe accessibility failure.
- **High:** major confusion, inaccessible primary action, serious layout failure or material brand/design violation.
- **Medium:** localized friction or inconsistency with a viable workaround.
- **Low:** minor polish issue without material user impact.

Critical and High defects block acceptance unless an authorized owner records a specific exception, mitigation and expiry.

## 8. Required Skills and routing

| Work | Skill |
|---|---|
| Product discovery, UX audit, IA, journeys, wireframes and handoff | ux-ui-engineering |
| End-to-end design-to-code orchestration | product-design-workflow |
| Tokens, typography, components and visual foundations | design-system-engineering |
| Frontend implementation | frontend-engineering |
| Functional and risk-based verification | quality-engineering |
| Screenshot comparison, responsive fidelity and visual acceptance | visual-design-qa |
| Release approval and handoff | release-management |

Skills are reusable instructions, not permissions. Read project instructions and standards first. Record skipped gates and reasons.

## 9. Dama Gostar pilot adoption

Dama Gostar is one of two complementary pilots selected in central Issue #3: it is the delivery-engineering pilot; Sania Elevator is the discovery-governance pilot. This standard may be exercised in Dama Gostar only for user-facing work within its separately authorized project scope. It is not the sole portfolio pilot and does not authorize implementation, client-content changes or Production actions. The project-specific profile and repository remain authoritative for scope, architecture, brand assets and implementation state.

Pilot sequence:
1. Reconcile this workflow with the current Dama Gostar project profile and live repository.
2. Audit the current website and existing screens without changing production.
3. Confirm the approved logo and banner as immutable brand inputs; preserve the intended palette and visual character.
4. Rebuild the UX architecture and page priorities from verified requirements.
5. Define the Dama Gostar visual direction and semantic design tokens.
6. Produce and review page-level designs before implementation.
7. Implement in the project's existing stack and architecture.
8. Run visual-design-qa and functional/accessibility checks on exact commits.
9. Record findings, decisions, screenshots, deviations and lessons in the project repository and central event log.

This plan records intended adoption only. It does not claim the pilot has passed any gate. Any material UI work must first be authorized through the project's own issue/approval process; a central Skill or standard does not grant that authority.

## 10. Governance and change control

The central Skills catalogue is maintained in skills/ under docs/17-skills-governance.md. Material changes use an Issue, dedicated branch and PR. Record validation against the exact PR head.

Do not update a screenshot baseline merely to clear a diff. Do not merge a policy change without its required approval. Do not deploy, publish, mutate production data or contact customers without exact authorization.
