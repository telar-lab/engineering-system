---
name: product-design-workflow
description: "Use to coordinate an end-to-end product UI/UX initiative: new product design, major redesign, UX modernization, design-system creation or design-to-code delivery. Orchestrates discovery, UX/UI engineering, design-system engineering, frontend engineering and visual design QA in the required order."
version: 1.0.2
owner: Product + Design + Technical Lead
reviewed: 2026-12-26
standards: "POL-15; Product Design Workflow v1.0"
---
# Product Design Workflow

## Purpose
Coordinate a complete evidence-based design-to-code lifecycle. This is an orchestration Skill; specialist work belongs to the focused Skills it invokes.

## Required inputs
- Verified project/repository identity
- project profile and current product state
- user/business goals and known constraints
- approved brand assets
- existing journeys
- named decision owners.

## Required sequence
1. **Project preflight:** identify repository, branch, project profile, current product state, architecture, approved scope, owners, constraints and existing assets. Read project instructions and applicable standards.
2. **Discovery and audit:** invoke ux-ui-engineering to inspect journeys, users, content, pain points and business rules. Record evidence, assumptions and unknowns.
3. **Product definition:** establish target users, intended outcomes, scope/non-goals, critical journeys, acceptance criteria and risks. Do not proceed on invented requirements.
4. **Information architecture:** produce sitemap, navigation, page hierarchy, content model and primary/alternate/error/recovery flows.
5. **Visual direction:** use approved brand assets and references to establish a product-specific direction. Preserve supplied logos and banners unchanged unless explicitly authorized to edit them. If a material visual direction remains unresolved, present distinct visual concepts and obtain a choice before implementation.
6. **Design system:** invoke design-system-engineering to define semantic tokens, typography, grids, components, variants and states.
7. **Screen design and prototype:** create wireframes/high-fidelity designs for critical journeys; validate representative tasks and record decisions.
8. **Design handoff gate:** ensure every implementation item has design source, responsive/RTL behavior, content, component states, accessibility notes and acceptance criteria. No material UI implementation before this gate.
9. **Implementation:** invoke frontend-engineering and other relevant engineering Skills. Preserve approved behavior and design; record deviations rather than silently changing the source.
10. **Verification:** invoke quality-engineering and visual-design-qa; verify functionality, responsive fidelity, accessibility, RTL, regressions and exact-SHA evidence.
11. **Release readiness:** invoke release-management where release work is requested. Production deployment, public publication and external actions retain separate approval requirements.
12. **Documentation and learning:** update project design records, decisions, issue/PR links, screenshots, test evidence and portable handoff.

## Stage gates
G0 Preflight complete; G1 Discovery and product definition evidenced; G2 UX architecture and critical journeys reviewed; G3 Brand direction and design system defined; G4 Screens/prototype and design handoff accepted; G5 Frontend implementation complete; G6 Functional, visual and accessibility QA passed; G7 Release readiness and documentation complete.

A gate may be tailored for low-risk changes, but skipped work must be justified and recorded. Critical journeys, accessibility, required states and evidence cannot be silently waived.

## Required outputs
- Project preflight record with repository, branch, owner, scope, constraints and exact source references.
- Evidence-based product brief with users, outcomes, requirements, non-goals, assumptions and unresolved decisions.
- UX architecture package: sitemap, critical journeys, states, content/data requirements and acceptance criteria.
- Product-specific visual direction, token/component specification and approved design source for material UI changes.
- Implementation handoff with responsive/RTL behavior, assets, component states, accessibility requirements and traceable acceptance criteria.
- Implementation and verification record with exact SHA, test/screenshot evidence, defects, deviations and limitations.
- Release-readiness and operational handoff record when release work is in scope.

## Completion criteria
The workflow is complete only when each applicable gate G0–G7 has objective evidence or a justified, owner-approved skip; material design decisions and handoff are approved before implementation; implementation and QA evidence refer to the exact commit; no unresolved Critical/High UX, visual or accessibility defect remains; documentation and known limitations are recorded; and any release action has its own explicit authorization. A readiness record is not a deployment approval.

## Dependency handling
The core sequence uses ux-ui-engineering, design-system-engineering, frontend-engineering, quality-engineering and visual-design-qa. Use product-management, software-architecture, backend/database, security, documentation and release-management when the task scope requires them. If a host does not have a named specialist Skill available, do not claim it was invoked; use the corresponding approved company standard and report the host limitation.

## Project-specific tailoring
The workflow standardizes process and quality, not brand or technology. Use each project's own approved identity, architecture, content, users, language, hosting and client constraints. Shared patterns may be reused only when meaning and behavior match.

## Stop conditions
Stop and report BLOCKED when repository/branch identity is uncertain, critical requirements conflict, approved brand assets are missing or unclear, a design decision requires client approval, or a required environment/tool is unavailable. Continue independent low-risk documentation and analysis without fabricating completion.

## Guardrails
This Skill grants no permission to alter production, credentials, DNS, billing, access, customer data, payment/SMS providers or public content. Obtain exact human authorization for consequential external actions. Never claim a design, test, review or deployment exists without a verifiable artifact.


## Stage-gate quality model
- Discovery gate: verified user/business problem, roles, constraints, evidence and decision owner.
- UX gate: journeys, information architecture, critical states, accessibility and research limitations documented.
- Visual gate: approved product identity, design direction, semantic tokens, responsive/RTL rules and component system.
- Handoff gate: source frames/prototype, assets, content, interaction states, acceptance criteria and known deviations complete.
- Implementation gate: frontend implementation maps to approved source and preserves domain behavior.
- Verification gate: visual, functional, accessibility, responsive and cross-browser evidence exists before handoff/release readiness.

## Orchestration artifacts
Stage decision log; user/problem brief; UX audit; sitemap/journeys; prototype; design-system specification; design handoff; implementation deviation log; visual QA report and closure record.

## Quality gates
A stage cannot be marked complete because its file exists; evidence must satisfy its exit criteria. Material unresolved brand, user-task, business-rule or interaction decisions block implementation. Exceptions identify owner, impact, mitigation and expiry.

## Failure modes
Avoid jumping from vague brief to high-fidelity screens, treating reference websites as permission to copy assets, skipping user validation, building components before interaction states are known and accepting screenshots without testing behavior.

## Metrics
Stage rework, decision latency, design-to-code deviation, task success, usability defect escape, accessibility issues and time from approved handoff to verified implementation.

## References and maintenance
Apply POL-15, docs/16-product-design-ux.md, docs/28-product-design-workflow.md, UX/UI, design-system, accessibility, frontend and visual-design-qa Skills. Re-review when the product's user groups, brand, supported locales or platform scope changes.


## Decision framework
Use the smallest design workflow that resolves the actual uncertainty. A small implementation-only change may skip full discovery when user behavior, brand, domain rules and visual intent are unchanged; record why. A major redesign or new product requires discovery, UX architecture, visual direction, design-system alignment, implementation handoff and evidence-based verification.

## Quality gates
Each stage has explicit entry/exit evidence and a named decision owner. Unresolved user outcomes, business rules, permissions, brand assets or critical interaction states block the dependent stage. Handoff is complete only when source files, content, assets, responsive/RTL rules, component states and acceptance criteria are available. Final visual QA requires a comparable approved source and exact implementation SHA.

## Failure modes
Avoid ceremonial stage completion, copying competitor interfaces without user evidence, starting implementation before material decisions are resolved, treating a Figma file as proof of usability, and allowing visual QA to pass without testing interactions or accessibility.

## Tooling and measurement
Use research/prototyping/design tools, repository screenshots, browser automation and visual-diff tools only where they produce evidence. Record source version, viewport, state, implementation SHA and tool/browser version. Track stage rework, design-to-code deviation, task success, accessibility defects and handoff delay.


## Metrics
Track stage rework, time from approved discovery to handoff, critical-task success, design-to-code deviation, accessibility/visual defect escape and post-release UX issue recurrence.

## References and maintenance
Apply POL-15, docs/16-product-design-ux.md, docs/28-product-design-workflow.md and the standards register. Re-review when user roles, brand, supported locales, platform scope or design tooling changes.
