# Standards Versioning, Adoption and Compatibility Lifecycle

**Version:** 1.0.0  
**Status:** APPROVED — EFFECTIVE 2026-12-12  
**Owner:** Mohammad Goli Talari — Company Engineering System Owner

## 1. Purpose

This standard governs how the central Engineering System evolves and how project repositories identify, adopt and update the applicable version. It prevents silent drift, ambiguous copies and incompatible changes.

## 2. Source of truth and distribution

- The `telar-lab/engineering-system` repository is the canonical source for shared standards, policy register, Skills, templates and bootstrap material.
- Each project repository is authoritative for its implementation, project-specific requirements, evidence, decisions, risks and approved tailoring.
- Project repositories reference a tagged/released central version or immutable commit; they must not rely solely on a moving branch name.
- A copied template is a project-owned adaptation after adoption; the source version and local deviations must be recorded.
- Never put secrets, client confidential material or project source into the central repository.

## 3. Versioning model

Use Semantic Versioning for published Engineering System releases:

- **MAJOR:** incompatible governance changes, changed mandatory control semantics, removed/renamed required records or changed approval boundaries.
- **MINOR:** backward-compatible new controls, capability profiles, templates or guidance.
- **PATCH:** clarifications, typo/link fixes and non-semantic corrections.

A merge to a branch is not a published release. A release/tag requires explicit owner approval, completed changelog, policy-state reconciliation and compatibility notes.

Every release includes:
- version and immutable commit/tag;
- release date and approving owner;
- summary of additions, changes, deprecations and removals;
- migration actions and affected project types;
- compatibility with prior versions;
- known limitations and next review date.

## 4. Policy state versus document version

Document version and policy approval are separate dimensions. A document can be merged and versioned while its policy remains Proposed. Only the authoritative Policy Register records acceptance, approver, decision date and effective date.

Do not backdate an effective date. Do not infer approval from a PR merge, CI pass, tag, generated file or Skill version.

## 5. Project adoption metadata

Every project profile records:
- central Engineering System version/tag and immutable reference;
- project profile version;
- local standards index and control register location;
- last compatibility review date;
- adoption owner;
- pending central changes;
- local extensions and approved exceptions;
- current conformance audit outcome and evidence reference.

The approved v1.0.0 baseline is identified by immutable SHA `66d6cc02784a8145c165dcae26908dd74da2dedc`. Each project that has not yet completed local adoption must record this reference and label it **Approved baseline — untagged** until a GitHub tag/release object is published. This is not an unreleased proposal: central policy approval and merge are recorded in the Policy Register and activation record; project adoption remains separate.

## 6. Update workflow

1. Detect a new central release or proposed change.
2. Compare release notes and control/template changes against project capabilities.
3. Classify each change: Required, Applicable, Not Applicable, Informational or Needs Owner Decision.
4. Create a project Issue for required/adopted work; identify risk, owner and acceptance.
5. Update local records through a project branch and PR.
6. Re-run affected checks and capture exact-SHA evidence.
7. Update adoption metadata and handoff.
8. Record deviations and exceptions with approver and expiry.
9. Obtain project owner review; never auto-merge central updates into a project.

## 7. Deprecation and migration

A deprecated control or template must include:
- reason and replacement;
- affected versions and projects/capabilities;
- migration steps;
- transition period or explicit immediate safety reason;
- owner and review date.

Do not delete historical evidence or rewrite prior decisions. Mark superseded records and link replacements.

## 8. Compatibility rules

- A project may remain on an older central version only with an owner, rationale, risk assessment and review date.
- Critical security or legal corrections may require expedited adoption, subject to owner approval and contract constraints.
- Local extensions may add controls but may not silently weaken accepted mandatory controls.
- Conflicts between project contract, law, company policy and technical guidance must be escalated; do not resolve by guessing.
- An agent must state which central version/commit it used when making a conformance claim.

## 9. Cross-project change impact

For every proposed central change, the PR must identify:
- standards, templates, Skills and controls affected;
- capability profiles likely affected;
- whether existing projects need migration;
- whether the change alters a mandatory gate or approval boundary;
- validation evidence and rollback/revert considerations.

The central repository may track affected projects, but project owners remain responsible for local adoption and evidence.

## 10. Review

Review this lifecycle after the first two project adoptions and after the first tagged release. The owner (or explicitly delegated authority) must approve each release and policy state. The v1.0.0 policy state is approved; the GitHub tag/release object remains a separate publication step.
