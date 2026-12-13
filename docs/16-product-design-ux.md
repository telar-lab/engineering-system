# Product Design, UX & UI Engineering Standard

**Version:** 1.0.0  
**Status:** Approved — Effective 2026-12-12 (POL-15)  
**Applies to:** All customer-facing and internal software products, web apps, dashboards, admin panels and mobile experiences built by Telar Otragh Lab.

## 1. Purpose and quality principle

This standard makes product usability, information clarity and visual quality engineering requirements—not a final styling task. A feature is not complete merely because its code runs or its API works. Users must be able to understand the interface, complete the intended task, recover from mistakes and trust the information shown.

The company standardizes the design process and quality bar, not one visual identity or one frontend stack. Each product keeps its own brand, domain language, architecture and project-specific constraints.

## 2. Non-negotiable principles

1. **User task before screen:** start from user goals and real workflows, not a list of screens or database entities.
2. **Clarity over decoration:** visual polish must support comprehension, hierarchy and action.
3. **Information architecture before styling:** navigation, grouping, labels and relationships must be coherent before high-fidelity UI.
4. **Consistency without sameness:** shared interaction patterns and quality rules; product-specific brand and visual expression.
5. **Progressive disclosure:** show the information needed for the current task; keep advanced or infrequent detail available without overwhelming the default view.
6. **Safe operations:** destructive, financial, irreversible or externally visible actions need clear consequences, confirmation where appropriate, and a recoverable path where possible.
7. **Responsive by design:** mobile, tablet and desktop behavior are designed intentionally, not left to accidental CSS wrapping.
8. **Accessible by default:** semantic structure, keyboard operation, visible focus, labels, contrast and understandable feedback.
9. **Evidence over taste:** validate important design decisions through task walkthroughs, usability checks, accessibility review and production evidence.
10. **Preserve working behavior:** redesign must not silently remove business rules, permissions, data meaning or existing capabilities.

## 3. Required design lifecycle

| Gate | Required work | Evidence / deliverable |
| --- | --- | --- |
| G1 Discovery | Identify user groups, jobs, pain points, context, constraints and success outcomes | Discovery notes, user/persona hypotheses, problem statement |
| G2 Definition | Define scope, non-goals, critical journeys, business rules and measurable acceptance criteria | Product brief, journey inventory, acceptance criteria |
| G3 Information architecture | Map navigation, page hierarchy, entities, labels, relationships and findability | Sitemap, navigation model, content/data hierarchy |
| G3 UX design | Map primary, alternate, empty, loading, error and recovery paths | User flows, wireframes, interaction notes |
| G3 Visual design | Define product tokens, typography, layout, responsive behavior and component states | Design system/library, high-fidelity screens |
| G3 Prototype validation | Walk through critical tasks before implementation; revise confusing paths | Clickable prototype, review findings and decisions |
| G4 Implementation | Build reusable, accessible components and responsive layouts aligned with approved design | Code, component documentation, implementation notes |
| G5 Verification | Test real tasks, visual consistency, responsive behavior, accessibility and regressions | UX/UI QA report, screenshots/evidence, defects |
| G6 Release | Confirm known limitations, telemetry/support readiness and release approval | Release readiness record |

For a small R0/R1 change, the project may use a lightweight version of these artifacts. Any omitted artifact must be justified by risk and scope; critical journeys, accessibility and acceptance must not be skipped.

## 4. UX and information architecture requirements

Every project must identify its user roles and the tasks each role performs. For each critical journey, document: entry point, user intent, required information, actions, system response, possible errors, exit state and recovery path.

Navigation and information architecture must:
- use language users understand rather than internal database or engineering terminology;
- group items by user task and mental model, not by backend table or implementation module;
- expose current location and relevant context;
- keep primary actions predictable and secondary actions visually subordinate;
- avoid duplicate destinations, ambiguous labels and unexplained status names;
- provide search, filtering, sorting or grouping when a dataset makes browsing impractical;
- preserve useful context when moving from a list to a detail view and back.

For data-heavy screens, show a useful summary first and details on demand. A table must answer the user's practical questions, not merely expose every stored field. Define default sort, filter behavior, pagination or virtualization needs, row actions, responsive fallback and empty states.

## 5. Forms, records and operational workflows

Forms must be designed around the user's task and the minimum information required at that point.

- Group related fields into clearly named sections.
- Use persistent labels; placeholders are examples or hints, not substitutes for labels.
- Explain unusual fields, units, formats and consequences close to the field.
- Mark required/optional fields consistently and validate both client-side and server-side.
- Place error messages next to the relevant field and preserve valid user input after errors.
- Use appropriate input types, masks, defaults and autocomplete only when they reduce effort without hiding meaning.
- Distinguish Save, Submit, Approve, Pay, Cancel and Delete; never make materially different actions look interchangeable.
- For long or multi-step forms, show progress, save state and a clear way to review or return.
- Confirm destructive or financially significant actions with a specific description of what will happen.

For customer, order, invoice, payment and sales records, define the business meaning of each amount, status, date and action. Separate concepts such as order total, paid amount, outstanding balance, refund and invoice status. Never rely on color alone to communicate financial or operational state.

## 6. Required interface states

Every interactive component and important page must consider applicable states:

- Initial / default
- Hover and keyboard focus
- Pressed / selected
- Disabled (with understandable reason when useful)
- Loading / pending
- Empty / no results
- Validation error
- System or network error
- Success / completed
- Partial success or asynchronous processing
- Permission denied / unavailable
- Offline or stale data, where relevant

Feedback must be timely, specific and actionable. Avoid generic success messages when the user needs a reference number, next step or explanation of what changed.

## 7. Visual design system

Each product must define and document:
- brand and semantic color tokens, including text, surface, border, interactive, success, warning and danger roles;
- typography scale, font families, weights, line heights and readable text widths;
- spacing, sizing, grid, breakpoints, radius, elevation and icon rules;
- component variants and interaction states;
- form, table, navigation, dialog, notification and data-visualization patterns;
- light/dark themes only when required by product scope and designed consistently;
- RTL/LTR behavior and localization rules when the product supports multiple writing directions.

Tokens must be semantic (for example, `text-primary`, `surface-muted`, `status-warning`) rather than scattered raw values. Shared components must be reused where behavior and meaning match; do not force unrelated patterns into one oversized component.

A company-level pattern library may be shared, but product-specific brand tokens and domain components belong to the product library.

## 8. Persian, RTL and localization

For Persian-first products:
- set document direction and text alignment semantically; do not simulate RTL by reversing arbitrary layouts;
- verify mixed Persian/Latin text, URLs, phone numbers, identifiers and punctuation;
- define consistent Persian font fallbacks, weights and line heights;
- define number, currency, date and time formatting explicitly per project;
- distinguish display formatting from stored/API values;
- test long labels, wrapping, truncation, digits and bidirectional text;
- mirror directional icons only when their meaning is directional.

Calendar, timezone, currency and legal-format behavior are project decisions and must be recorded rather than guessed globally.

## 9. Responsive and accessibility baseline

Design and test the critical journeys at the project-defined viewport/device matrix. At minimum, verify a narrow mobile viewport, a common tablet width where relevant, and desktop. Avoid fixed-width layouts that cause horizontal scrolling for primary workflows.

Accessibility baseline:
- semantic HTML and correct heading hierarchy;
- accessible names and labels for controls;
- complete keyboard access and visible focus;
- logical focus order and focus management in dialogs;
- sufficient text and non-text contrast;
- status and error communication not dependent on color alone;
- meaningful alternative text for informative images;
- reduced-motion respect when animation is present;
- usable zoom/reflow and touch target sizing.

Automated accessibility checks are necessary where practical but do not replace keyboard, screen-reader and human review of critical journeys.

## 10. Design-to-code and implementation rules

The design file is the visual reference; the repository is the source of truth for executable behavior. Each project must record where its approved design, tokens, components and decision history live.

- Build reusable components from stable patterns, not one-off page duplication.
- Keep content, domain logic, presentation and state responsibilities clear.
- Use the project's established stack unless an ADR approves a change.
- Do not add a UI framework or replace a component library solely for aesthetic preference.
- Document component props, variants, states and accessibility behavior.
- Keep design tokens synchronized between design source and code; avoid silent drift.
- Review implementation against the approved design at representative breakpoints.
- Treat screenshots and visual diffs as evidence, not as the only quality criterion.

Figma is the preferred collaborative design tool when the project has suitable edit access. An equivalent source may be used if access, licensing, client constraints or project context require it. Tool connection alone does not establish edit permission or create a completed design artifact.

## 11. UX/UI verification and acceptance

A feature with user-facing impact is not Done until applicable checks pass:

- critical user task can be completed without unexplained steps;
- navigation, labels and statuses are understandable to the target user;
- information is prioritized and related data is grouped coherently;
- forms handle valid, invalid, missing and server-error cases;
- list/detail transitions preserve context and actions are unambiguous;
- empty, loading, error, success and permission states are implemented;
- responsive behavior is verified at the project viewport matrix;
- accessibility baseline is checked;
- implementation matches approved design decisions or documented deviations;
- no critical visual or interaction regression is introduced;
- usability findings and known limitations are recorded.

Severity guidance:
- **Critical:** user cannot complete a core task, risks irreversible/financial error, or critical information is misleading.
- **High:** major confusion, repeated work, inaccessible primary action or serious layout failure in a common viewport.
- **Medium:** localized friction or inconsistency with a viable workaround.
- **Low:** minor visual polish or non-blocking inconsistency.

Critical and High UX defects block release unless an authorized owner explicitly accepts a documented exception with scope, mitigation and expiry.

## 12. Design review checklist

Before approving a screen or flow, reviewers ask:
1. Who is the user and what task are they trying to complete?
2. Is the next action obvious without explanation?
3. Is the most important information visually dominant?
4. Are labels and statuses expressed in the user's language?
5. Are related records and amounts understandable together?
6. Can users recover from mistakes without losing work?
7. Are loading, empty, error, success and permission states covered?
8. Does the design work on the target devices and writing direction?
9. Can keyboard and assistive-technology users operate the flow?
10. Does the design preserve business rules, permissions and data meaning?

## 13. Tooling guidance (non-exclusive)

| Need | Preferred option | Alternatives / notes |
| --- | --- | --- |
| Collaborative UI design and prototypes | Figma | Use only with suitable edit permissions |
| UX discovery and journey review | Product Design workflow | Can be run in supported Work environment; otherwise use this standard and review template manually |
| Component workbench | Storybook | Use when component complexity and team workflow justify it |
| End-to-end user journey testing | Playwright | Use the project's established test framework if equivalent |
| Visual regression | Playwright screenshots or approved visual testing tool | Baseline updates require review |
| Accessible primitives | Existing project library or shadcn/ui where compatible | Select after stack and accessibility review; not a mandatory stack |
| Usage analytics | Privacy-reviewed product analytics | Define events and retention per project; do not collect unnecessary personal data |

Tools are means, not quality evidence. A project may use alternatives, but it must demonstrate equivalent design, verification and handoff outcomes.

## 14. Governance and exceptions

This standard was accepted as POL-15 and is effective from 2026-12-12. Its operational workflow is detailed in docs/28-product-design-workflow.md and the governed Skills catalogue. A new tool, plugin or AI-generated design does not bypass product discovery, human review, accessibility, security, testing or client approval requirements. Future material amendments must follow the Policy Register and versioned change-control process.

Exceptions must identify the affected product/flow, reason, user impact, risk, mitigation, owner, approver, expiry and follow-up. No exception may silently waive legal obligations, security controls or explicit customer commitments.
