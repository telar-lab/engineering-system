---
name: product-design-workflow
description: "Use to coordinate an end-to-end product UI/UX initiative: new product design, major redesign, UX modernization, design-system creation or design-to-code delivery. Orchestrates discovery, UX/UI engineering, design-system engineering, frontend engineering and visual design QA in the required order."
version: 1.0.3
owner: Product + Design + Technical Lead
reviewed: 2026-12-27
standards: "POL-15; Product Design Workflow v1.0"
---
# Product Design Workflow

## Purpose
Coordinate a complete evidence-based design-to-code lifecycle. This is an orchestration Skill; specialist work belongs to the focused Skills it invokes. It standardizes process and quality, not product identity, visual style or technology.

## Required inputs
- Verified project/repository identity, branch and current product state.
- Project profile, architecture, approved scope, constraints and decision owners.
- User/business goals, known requirements, existing journeys and available evidence.
- Approved brand assets, content sources and existing design records.
- Applicable accessibility, localization, responsive and platform requirements.

## Required sequence
1. **Project preflight:** inspect project instructions, profile, repository, branch, architecture, current state, approved scope, owners, constraints and assets.
2. **Discovery and audit:** invoke `ux-ui-engineering` to inspect user roles, tasks, journeys, content, pain points and business rules. Separate evidence, assumptions, hypotheses and unknowns.
3. **Product definition:** establish target users, outcomes, scope/non-goals, critical journeys, business rules, acceptance criteria and risks. Do not invent requirements or customer approval.
4. **Information architecture:** define sitemap, navigation, page hierarchy, content/data model and primary, alternate, empty, loading, error, permission and recovery flows.
5. **Visual direction:** establish a product-specific visual direction from approved brand assets and evidence. Preserve supplied logos and artwork unchanged unless explicit edit permission exists. If a material direction remains unresolved, present distinct concepts and obtain the decision before implementation.
6. **Design system:** invoke `design-system-engineering` for semantic tokens, typography, grids, components, variants, interaction states and RTL rules.
7. **Screen design and prototype:** create wireframes and high-fidelity designs for critical journeys; validate representative tasks and record decisions and limitations.
8. **Design handoff gate:** ensure implementation items have approved design source, content, assets, responsive/RTL behavior, component states, accessibility notes and observable acceptance criteria.
9. **Implementation:** invoke `frontend-engineering` and other relevant engineering Skills. Preserve approved behavior and domain rules; record deviations instead of silently changing the source.
10. **Verification:** invoke `quality-engineering`, `accessibility-engineering` and `visual-design-qa` as applicable. Verify functionality, responsive fidelity, accessibility, RTL, regressions and exact-SHA evidence.
11. **Release readiness:** invoke `release-management` only when release work is in scope. Production deployment, public publication and external actions retain separate approval requirements.
12. **Documentation and learning:** update design records, decisions, issue/PR links, source versions, screenshots, test evidence, open risks and portable handoff.

## Stage gates
- **G0 — Preflight:** repository, branch, product state, owners, scope and constraints verified.
- **G1 — Discovery/product definition:** user/problem evidence, requirements, non-goals and unknowns recorded.
- **G2 — UX architecture:** information architecture, critical journeys, interaction states and acceptance criteria reviewed.
- **G3 — Visual foundation:** product identity, design direction, semantic tokens, component rules and responsive/RTL approach defined.
- **G4 — Design handoff:** source frames/prototype, assets, content, states, accessibility notes and acceptance criteria available and accepted by the decision owner.
- **G5 — Implementation:** approved handoff implemented; deviations and exact commit recorded.
- **G6 — Verification:** functional, visual, responsive, accessibility and regression evidence passes on the exact candidate SHA.
- **G7 — Closure/readiness:** documentation, known limitations and operational handoff complete; release authorization remains separate.

A gate may be tailored for a genuinely low-risk implementation-only change. Record the skipped work, rationale, impact and approving owner. Critical journeys, required states, accessibility and evidence cannot be silently waived.

## Decision framework
Use the smallest workflow that resolves the actual uncertainty. A small implementation-only change may skip full discovery when user behavior, brand, business rules and visual intent are unchanged and that fact is evidenced. A new product or major redesign requires discovery, UX architecture, visual direction, design-system alignment, approved handoff and evidence-based verification. Do not treat a Figma file, competitor reference or screenshot as proof of usability.

## Required outputs
- Project preflight record with repository, branch, owner, scope, constraints and source references.
- Evidence-based product brief with users, outcomes, requirements, non-goals, assumptions and unresolved decisions.
- UX package: sitemap, critical journeys, states, content/data requirements and acceptance criteria.
- Product-specific visual direction, token/component specification and approved design source for material UI changes.
- Implementation handoff with responsive/RTL behavior, assets, component states and accessibility requirements.
- Implementation/verification record with exact SHA, test and screenshot evidence, defects, deviations and limitations.
- Release-readiness and operational handoff record when release work is in scope.

## Dependency handling
The core sequence uses `ux-ui-engineering`, `design-system-engineering`, `frontend-engineering`, `quality-engineering` and `visual-design-qa`. Add `product-management`, `software-architecture`, backend/database, security, documentation, localization and release Skills only when the task crosses those domains. If the host does not expose a named Skill, do not claim it was invoked; use the approved company standard and disclose the host limitation.

## Stop conditions
Report BLOCKED when repository/branch identity is uncertain, critical requirements conflict, a material brand/user/business-rule decision lacks an owner, approved assets are missing or unclear, or a required environment/tool is unavailable. Continue independent low-risk analysis and documentation without fabricating completion.

## Guardrails
This Skill grants no permission to alter production, credentials, DNS, billing, access, customer data, payment/SMS providers or public content. Obtain exact human authorization for consequential external actions. Never claim a design, test, review or deployment exists without a verifiable artifact.

## Quality gates
- Each completed stage has objective exit evidence and a named decision owner.
- Critical user tasks, roles, business rules, permissions and error/recovery states are explicit.
- No unresolved Critical/High UX or accessibility blocker passes handoff without a documented, authorized exception.
- Material design decisions are accepted before implementation; source, assets, content, responsive/RTL rules and component states are available.
- Implementation maps to the approved source and preserves domain behavior; deviations are traceable.
- Visual QA uses a comparable approved baseline, matching viewport/state and exact implementation SHA.
- Functional, keyboard, screen-reader, zoom/reflow, contrast, responsive and locale checks are evidenced as applicable.
- A readiness result is never treated as permission to deploy or publish.

## Failure modes
Avoid jumping from a vague brief to high-fidelity screens; ceremonial stage completion; copying competitor assets or interfaces without rights and user evidence; building components before states are understood; skipping user validation; silently changing business rules; and accepting screenshots without interaction/accessibility testing.

## Metrics
Track stage rework, decision latency, time from approved discovery to handoff, critical-task success, design-to-code deviation, accessibility/visual defect escape, post-release UX recurrence and implementation rework.

## Tooling and verification
Use research/prototyping/design tools, repository screenshots, browser automation and visual-diff tools only where they produce relevant evidence. Record source version, viewport, state, implementation SHA, browser/OS and capture method. Use usability evidence and task outcomes rather than aesthetic preference or raw pixel scores alone.

## References and maintenance
Apply POL-15, docs/16-product-design-ux.md, docs/28-product-design-workflow.md, the approved project design source and the relevant UX/UI, design-system, accessibility, frontend and visual-QA Skills. Re-review when user roles, business rules, brand, supported locales, platform scope or design tooling changes.
