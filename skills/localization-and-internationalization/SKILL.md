---
name: localization-and-internationalization
description: "Use when designing or implementing multilingual, multi-region or bidirectional products, including RTL/LTR layouts, locale-aware content, formatting and translation workflows."
version: 1.0.0
owner: Product Design / Frontend Lead
reviewed: 2026-12-26
standards: "POL-04; POL-05; POL-15; WCAG 2.2; Unicode CLDR 49 / UTS #35"
---
# Localization & Internationalization

## Scope
Own product architecture and implementation for language, locale and regional adaptation. Translation quality and market-specific content require qualified language and business review.

## Required inputs
- Target languages, locales, scripts, regions and fallback policy.
- User journeys, content inventory, brand voice and legal/product terminology.
- Supported devices, browsers, assistive technologies and rendering stack.
- Date, time, number, currency, address, measurement and calendar requirements.
- Translation ownership, release cadence and privacy constraints.

## Decision framework
Separate internationalization (designing a locale-capable product) from localization (adapting it for a specific locale). Never infer language solely from IP. Distinguish language from region and script. Keep content externalized and avoid concatenated sentence fragments.

## Workflow
1. Inventory all user-visible strings, assets, templates, notifications, emails, URLs, metadata and generated content.
2. Define locale identifiers, language negotiation, user override, persistence and fallback behavior.
3. Externalize strings with stable keys, context, descriptions and plural/select rules.
4. Implement Unicode-safe storage, normalization, collation, search and input validation.
5. Apply locale-aware formatting for dates, calendars, time zones, numbers, currencies, units and addresses.
6. Support RTL/LTR mirroring, logical CSS properties, mixed-direction text, punctuation, icons and bidirectional controls.
7. Design layouts for text expansion, variable line breaks, font coverage, truncation and responsive behavior.
8. Define translation workflow, glossary, terminology review, pseudo-localization and version synchronization.
9. Localize accessibility names, errors, announcements, metadata, SEO and structured data where applicable.
10. Test every supported locale on critical journeys, including fallback, missing strings, long text and mixed-script content.
11. Verify locale changes do not corrupt stored values, URLs, analytics or user preferences.

## Required outputs
Locale support matrix; internationalization architecture; string inventory and key policy; glossary/translation workflow; RTL/LTR design rules; locale test evidence; fallback and rollout plan.

## Quality gates
No user-facing text is hardcoded in application logic without an explicit exception. Dates/numbers/currencies use locale-aware APIs. RTL is tested in actual rendered screens, not inferred from CSS direction alone. Missing translations and fallback behavior are observable.

## Tooling and automation
Use established locale/message-format libraries and Unicode/CLDR data appropriate to the stack. Avoid custom date/currency/translation engines unless justified. Pin locale data versions where reproducibility matters.

## Metrics
Locale coverage, untranslated-key rate, locale-specific defect rate, task completion by locale, translation turnaround and layout regression rate.

## Failure modes
Watch for string concatenation, incorrect pluralization, hardcoded widths, mirrored icons that should not mirror, broken bidirectional text, timezone ambiguity and translation updates out of sync with releases.

## Guardrails
Do not translate legal, financial, safety or contractual text as authoritative without qualified review. Do not send customer content to external translation services unless data handling is approved.

## Completion criteria
Supported locales are documented; all critical journeys pass locale-specific tests; RTL/LTR, formatting, accessibility, SEO and fallback behavior are verified; language owners and update process are explicit.

## References and maintenance
Apply WCAG 2.2, Unicode CLDR 49 / UTS #35, POL-15, docs/16-product-design-ux.md and the standards register. Re-review when locale data, Unicode, supported scripts, translation workflow or runtime internationalization libraries change.
