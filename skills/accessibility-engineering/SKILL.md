---
name: accessibility-engineering
description: "Use when auditing or implementing accessibility for web/mobile interfaces, assistive technology, keyboard interaction, semantic structure, contrast, forms or inclusive interaction."
version: 1.0.0
owner: UX / Frontend / Quality Lead
reviewed: 2026-12-19
standards: "POL-05; POL-15"
---
# Accessibility Engineering

## Required inputs
User journeys; target platforms; design/code source; applicable accessibility target; supported languages and input modalities.

## Workflow
1. Identify critical tasks, user contexts, assistive technologies and applicable conformance target.
2. Inspect semantic structure, landmarks, headings, names/roles/values and document language.
3. Verify keyboard-only operation, logical focus order, visible focus, dialogs and focus restoration.
4. Review forms, instructions, errors, status announcements and accessible validation.
5. Measure text/non-text contrast, zoom/reflow, target size and motion preferences.
6. Check screen-reader output and dynamic updates on representative supported combinations.
7. Verify RTL, localization, mixed-script text and accessible names for icon-only controls.
8. Use automated tools as aids, then perform manual checks; record tool/version and limitations.
9. Prioritize barriers by task impact, severity and user reach; re-test fixes.

## Required outputs
Accessibility test matrix; findings with reproduction steps; remediation guidance; manual and automated evidence; conformance limitations.

## Guardrails
Automated zero-violation scans do not prove conformance. Do not claim legal compliance or certification. Never exclude disabled users from acceptance by assumption; material exceptions require accountable human review.

## Completion criteria
Critical journeys have documented keyboard, semantic, contrast, reflow and assistive-technology checks; defects and untested combinations are explicit.
