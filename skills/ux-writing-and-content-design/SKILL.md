---
name: ux-writing-and-content-design
description: "Use when designing product-interface language, microcopy, labels, navigation terms, onboarding, empty/error states, forms, notifications or conversational content."
version: 1.0.0
owner: UX Content Design Lead
reviewed: 2026-12-26
standards: "POL-05; POL-15; WCAG 2.2"
---
# UX Writing & Content Design

## Scope
Own clarity and usefulness of language inside product experiences. Marketing/editorial SEO content remains with content strategy; UX/UI owns interaction architecture; legal and product owners approve binding policy language.

## Required inputs
- User roles, goals, tasks and vocabulary evidence.
- Information architecture, interaction flows and component states.
- Product rules, approved policies, error semantics and support content.
- Brand voice, supported locales and accessibility requirements.
- Content ownership, review and release workflow.

## Decision framework
Write for the user's task and decision, not internal organization structure. Prefer plain, specific and actionable language. Use consistent terminology and explain consequences before irreversible actions.

## Workflow
1. Map content to user journey, task, decision and component state.
2. Inventory labels, navigation, field instructions, validation, errors, empty/loading/success states and notifications.
3. Define voice principles, terminology, capitalization, numbers, punctuation and glossary.
4. Draft concise labels and instructions using user vocabulary and explicit action verbs.
5. Design error messages with cause when known, recovery action and support path; never blame the user.
6. Explain destructive, financial, privacy or permission consequences before confirmation.
7. Ensure button labels describe outcomes and distinguish primary, secondary and dangerous actions.
8. Review screen-reader announcements, accessible names, reading order, localization expansion and RTL behavior.
9. Test comprehension with representative users or a documented expert review when user research is unavailable.
10. Maintain content source, ownership, translation keys and change history alongside interface changes.

## Required outputs
UX content inventory; voice/tone and terminology guide; approved microcopy; error/empty-state matrix; content review notes; localization handoff and evidence.

## Quality gates
Every critical action, form, error and empty state has clear language. Labels are unambiguous out of context where assistive technology requires it. No invented policy, SLA, fee, eligibility or legal promise appears in copy.

## Tooling and automation
Use content design systems, string extraction, localization management and linting where supported. Automated readability scores are diagnostic only and cannot replace comprehension testing.

## Metrics
Task completion, form error recovery, support contacts caused by unclear copy, comprehension findings, translation defects and content-related abandonment.

## Failure modes
Avoid vague labels, unexplained jargon, false reassurance, blame language, inconsistent synonyms, ambiguous dates and destructive actions hidden behind misleading copy.

## Guardrails
Do not invent legal/financial commitments, medical/safety advice or customer promises. Route policy wording to the authorized product/business/legal owner. Minimize personal data in content examples.

## Completion criteria
Critical interface content is consistent, accessible, tested, approved by the correct owner and traceable to the exact product release.

## References and maintenance
Apply POL-15, docs/16-product-design-ux.md, WCAG 2.2, localization-and-internationalization and the product's approved terminology/brand guide. Re-review when product policy, voice, locale, accessibility target or interaction model changes.
