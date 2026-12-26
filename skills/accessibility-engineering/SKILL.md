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


## Conformance and evaluation method
- Confirm applicable target (e.g. WCAG 2.2 A/AA/AAA) with the authorized product/customer owner; do not infer a legal target.
- Build an accessibility test matrix for critical journeys, supported browsers/devices, input modalities and representative assistive technologies.
- Combine automated scanning with manual keyboard, screen-reader, zoom/reflow, contrast, focus, forms, dynamic updates and cognitive-usability review.
- Record exceptions with affected task, user impact, rationale, mitigation, owner, expiry and retest date.

## Required artifacts
Accessibility target; component/journey audit; assistive-technology matrix; automated/manual findings; defect severity; remediation evidence; exception register and accessibility statement inputs.

## Quality gates
Critical tasks work without a mouse. Focus is visible, logical and restored appropriately. Names/roles/values and announcements are meaningful. Text and non-text contrast meet the selected target. Zoom/reflow, touch targets, motion preferences, forms and error recovery are verified. No claim is based only on an automated scan.

## Failure modes
Avoid inaccessible custom widgets, color-only status, keyboard traps, focus loss, inaccessible validation, missing language metadata, motion without preference handling and RTL mirroring that breaks meaning.

## Metrics
Critical journey conformance, unresolved blocker count, keyboard task success, screen-reader defect rate, accessibility regression rate and time to remediate.

## References and maintenance
Use WCAG 2.2 and W3C Understanding/Techniques, POL-15 and docs/16-product-design-ux.md. Re-review on new components, design system, locale, browser or assistive-technology support changes.

## Tooling and verification
Use automated accessibility scanners, browser accessibility trees, keyboard-only testing, screen readers and contrast/zoom tools as complementary instruments. Record browser/OS/assistive-technology versions and known limitations. Never interpret a clean scanner result as conformance proof.
