---
name: mobile-and-cross-platform-engineering
description: "Use when building or reviewing native, hybrid, progressive web or cross-platform mobile experiences, device integrations, app lifecycle, offline behavior or store delivery."
version: 1.0.0
owner: Mobile / Frontend Technical Lead
reviewed: 2026-12-19
standards: "POL-03; POL-04; POL-05; POL-07"
---
# Mobile & Cross-Platform Engineering

## Required inputs
Target platforms/devices; user journeys; distribution model; existing stack; API contracts; privacy/security requirements; offline and accessibility needs.

## Workflow
1. Verify whether native, hybrid, responsive web or PWA best fits required capabilities and distribution.
2. Inspect existing stack, supported OS versions, build/signing process and team capability.
3. Define navigation, lifecycle, permissions, deep links, notifications and offline/sync behavior.
4. Design adaptive layouts, touch targets, keyboard/screen-reader behavior and localization.
5. Minimize device permissions and explain sensitive access at the point of need.
6. Secure local storage, tokens, transport, backups and device-loss scenarios.
7. Handle intermittent connectivity, retries, idempotency, conflict resolution and background limits.
8. Test representative physical/emulated devices, OS versions, network states and accessibility settings.
9. Verify package signing, release channels, crash reporting, privacy disclosures and rollback/update strategy.

## Required outputs
Platform decision; compatibility matrix; app architecture; permission/data-flow map; device test matrix; release and support runbook.

## Guardrails
Do not assume browser behavior equals native behavior. Do not collect device data or request permissions without a user need. App-store publication, signing-key changes and public release require exact authorization.

## Completion criteria
Critical journeys pass on the declared platform/device matrix; permissions, offline behavior, security, accessibility and release mechanics are evidenced; unsupported devices and limitations are explicit.


## Platform and lifecycle decision framework
- Compare native, cross-platform, hybrid, responsive web and PWA against device capability, distribution, offline, performance, accessibility, team skills and lifecycle cost.
- Define supported OS/device/browser matrix and minimum versions before implementation.
- Model app lifecycle, permission requests, background execution, push/deep links, offline queueing and conflict resolution explicitly.
- Keep secrets out of app bundles; use platform secure storage and server-side authorization.

## Required artifacts
Platform decision record; supported device/OS matrix; navigation/lifecycle model; permission inventory; offline/sync contract; accessibility plan; signing/release checklist; crash/telemetry and rollback plan.

## Quality gates
Critical journeys pass on representative supported devices and OS versions. Permission prompts are contextual and least-privilege. Offline behavior is explicit and recoverable. Local data and credentials are protected. App signing, update and rollback paths are tested. Accessibility and localization are verified on actual devices.

## Failure modes
Watch for lifecycle data loss, background task assumptions, stale offline writes, duplicate sync, insecure local storage, overbroad permissions, platform UI inconsistency and untested store review/update behavior.

## Metrics
Crash-free sessions, startup time, interaction latency, offline sync success, battery/network use, permission denial, app update adoption and task completion by device class.

## References and maintenance
Apply docs/03-architecture.md, docs/04-development.md, docs/05-quality.md, docs/07-security-privacy.md, WCAG 2.2 and the relevant platform vendor's current official guidance. Re-review on OS, SDK, signing or distribution changes.

## Tooling and verification
Use official platform SDKs, device simulators and a representative physical-device matrix, signing tools and crash diagnostics. Verify OS/SDK versions, permissions, background execution and store policy against current official vendor documentation.
