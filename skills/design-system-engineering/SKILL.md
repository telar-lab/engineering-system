---
name: design-system-engineering
description: "Use when creating, auditing, documenting or evolving a product-specific design system: brand and semantic color tokens, typography, spacing, grids, breakpoints, component foundations, variants, interaction states, RTL rules or design-to-code token synchronization."
version: 1.0.2
owner: Product Design + Frontend Lead
reviewed: 2026-12-27
standards: "POL-15; Product Design Workflow v1.0"
---
# Design System Engineering

## Purpose
Create a coherent, maintainable visual and interaction language for one product. Standardize reusable foundations without forcing the same brand or visual style onto every Telar Otragh Lab product.

## Inputs
Approved brand identity and usage constraints; UX architecture and visual direction; existing code/design tokens and component library; target devices, writing direction, accessibility and localization requirements.

## Workflow
1. Inspect existing brand assets, styles, components, tokens and rendered pages.
2. Inventory values and classify them as brand, semantic, layout, typography, elevation, motion or component tokens.
3. Define semantic tokens for text, surface, border, interactive, focus, status and feedback roles. Keep raw palette values behind semantic aliases.
4. Define typography roles, font families/fallbacks, weights, line heights and readable text widths.
5. Define spacing scale, container widths, grid, breakpoints, radii, elevation, iconography and motion rules.
6. Define reusable primitives and patterns only where user intent and behavior are genuinely shared.
7. Specify component variants and complete states, including keyboard focus, disabled, loading, error and responsive behavior.
8. Define RTL/LTR behavior and Persian/Latin mixed-content handling where relevant.
9. Implement tokens in the project's existing styling architecture; do not introduce a new UI framework without an ADR.
10. Document naming, usage, anti-patterns, accessibility constraints and examples.
11. Validate contrast, consistency and representative screens; synchronize design and code sources.
12. Version material changes and record migration/deprecation guidance.

## Required outputs
Token inventory and semantic map; typography, spacing, grid and responsive foundations; component inventory with variants/states; RTL/accessibility rules where applicable; design-to-code mapping and change log.

## Guardrails
Never redraw, recolor, crop destructively or replace approved logo/brand artwork without explicit permission. Do not derive a palette solely from generic industry convention; use verified brand material and deliberate contrast testing. Do not create a component library for hypothetical reuse. A design system is not a substitute for user research or page-level information architecture.


## Token and component governance
- Separate primitive tokens from semantic tokens and component-level decisions. Components must consume semantic roles rather than hardcoded palette values.
- Define tokens for typography, spacing, layout, color, elevation, borders, motion, focus and status; include contrast-safe variants.
- Specify component API, anatomy, variants, slots, responsive behavior, accessibility semantics and all interaction states.
- Define contribution, review, deprecation, migration and versioning policy. Product design systems remain product-specific.

## Required artifacts
Token dictionary; component inventory; usage guidance; interaction/state matrix; accessibility annotations; design-to-code mapping; release/version policy; visual regression baselines.

## Quality gates
Components are accessible by default, responsive, documented and tested. Tokens have semantic names and contrast validation. Variant growth is justified by real use cases. Breaking changes include migration notes and compatibility checks. Design source and code implementation remain synchronized.

## Failure modes
Avoid one-off styling, token proliferation, global brand leakage between products, inaccessible default states, undocumented variants and design-system components that force product teams into unsuitable interaction patterns.

## Metrics
Component adoption, token compliance, duplicate component rate, design drift, accessibility defects, migration effort and time to deliver a consistent new flow.

## References and maintenance
Apply POL-15, docs/16-product-design-ux.md, docs/28-product-design-workflow.md, WCAG 2.2 and the capability/depth audit. Re-review on brand, typography, supported locale or framework changes.

## Tooling and verification
Use token pipelines, component documentation, visual regression, accessibility checks and design-to-code mapping. Keep design source and implementation versions linked; visual baselines require explicit design-owner approval.
