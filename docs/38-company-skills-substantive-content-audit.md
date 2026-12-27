# Company Skills Substantive Content Audit — Interim Findings

**Version:** 0.1.0  
**Status:** Interim audit; not complete and not an approval  
**Prepared:** 2026-12-27  
**Owner:** Company Engineering System Owner  
**Tracking:** [Issue #54](https://github.com/telar-lab/engineering-system/issues/54)  
**Candidate PR:** [#42](https://github.com/telar-lab/engineering-system/pull/42)

## 1. Purpose and evidence boundary

This audit moves beyond required-section presence to inspect actual operational usefulness, scope boundaries, duplicated ownership, reference consistency and maintainability of the 50-Skill candidate.

The initial review baseline was PR #42 head `8dcd376f195f57fda45599bc0e1211908bef7549`. Remediation commits following that baseline are recorded in the live PR and must be revalidated on the latest head. This document is an interim findings record; it does not imply that all 50 Skill bodies have received a full expert review.

## 2. Coverage completed in this pass

- Confirmed the repository tree contains 50 unique `skills/*/SKILL.md` paths.
- Inventoried frontmatter metadata, version, owner, trigger description, line count and H2 section structure for all 50 Skills.
- Scanned all 50 files for duplicate level-two headings.
- Read the complete current body of all 50 Skills in a first-pass content review.
- Performed deeper critical-domain scrutiny on 21 Skills spanning the new specializations, design workflow, AI/ML, data/platform, security, privacy, finance, contracts, people and procurement domains.
- Reviewed the structural validator implementation and its exact checks. It verifies metadata presence, basic workflow structure, required depth-section presence, local links and cross-catalogue set consistency; it does not assess substantive correctness, overlap, evidence quality, reference currency or runtime behavior.

**Coverage limitation:** all 50 bodies have received a first-pass read, but the deeper evidence-backed per-file quality disposition, independent subject-matter validation and exhaustive cross-Skill overlap review are not complete. A first-pass read is not a specialist sign-off or a final quality pass.

## 3. Confirmed findings and remediation

| ID | Finding | Severity | Remediation/status |
|---|---|---|---|
| SKA-001 | `product-design-workflow` contained repeated H2 sections for Quality gates, Failure modes, Metrics and References and maintenance, with overlapping guidance appended in multiple passes. | Medium | Consolidated into one ordered workflow, one stage-gate model and one authoritative section per quality topic. Version advanced to 1.0.3. |
| SKA-002 | `ux-ui-engineering` repeated Quality gates and References and maintenance, and repeated metric definitions. | Medium | Consolidated the content into a single coherent method and acceptance contract. Version advanced to 1.1.2. |
| SKA-003 | `software-supply-chain-assurance` correctly identified SLSA v1.2 as current in Tooling, but its References section still pointed to v1.1 as the operative reference. The central register identifies v1.2 as Approved/current and v1.1 as Retired. | High | Reconciled the References section to SLSA v1.2 and explicitly marked v1.1 as retired historical material. Version advanced to 1.0.1. |
| SKA-004 | The root README still described the company Skills library as a 38-Skill proposal. | Medium | Updated the overview to the 50-Skill candidate and its current unapproved status. |
| SKA-005 | Current governance/routing/validation text did not consistently state that the historical 38-Skill approval no longer covers any current version because those baseline files were modified and 12 candidates were added. | High | Clarified the approval boundary in governance, validation, audit and root overview records. Issue #53 remains the tracker for all 50 current versions. |
| SKA-006 | The validator did not detect duplicate YAML frontmatter keys or duplicate H2 headings, allowing a repeated-section defect to pass structural CI. | Medium | Added deterministic checks for duplicate frontmatter keys and duplicate H2 section headings. This is a structural safeguard, not a content-quality judge. |
| SKA-007 | Several adjacent Skills needed more explicit ownership boundaries: AI product integration vs custom ML lifecycle; analytics semantic models vs data-platform ingestion; application security vs supply-chain provenance; DevOps/SRE vs internal platform and specialist observability/recovery. | Medium | Clarified scope and handoff boundaries in the relevant Skill descriptions and bodies; remaining overlap review is still required. |
| SKA-008 | The universal operating protocol contained a company-name spelling inconsistency. | Medium | Corrected the spelling to **Telar Otragh Lab** in both `agent-operating-protocol` and `design-system-engineering`, and incremented their patch versions. |

## 4. Targeted ownership boundaries clarified

- `ai-engineering`: existing model/provider integration, AI product architecture, retrieval/agent/tool boundaries. Custom training, fine-tuning, feature pipelines and model serving route to `ml-engineering-and-mlops`; specialized retrieval to `rag-and-knowledge-systems`; formal regression evaluation to `ai-evaluation-and-observability`.
- `data-analytics-engineering`: analytics instrumentation, semantic metrics, reporting models and decision measurement. Platform ingestion/orchestration/replay reliability route to `data-engineering`; transactional schema/invariants route to `database-engineering`.
- `security-engineering`: application/product threat modeling and secure engineering. SBOM, dependency inventory, build provenance, signing and artifact integrity route to `software-supply-chain-assurance`.
- `devops-sre`: service delivery operations and service reliability. Reusable internal developer platform capabilities route to `platform-engineering`; telemetry architecture to `observability-engineering`; detailed backup/restore strategy to `backup-and-disaster-recovery`.

These boundaries reduce ambiguity but do not replace a complete cross-Skill dependency and overlap audit.

## 5. Validator enhancement

The structural validator now checks duplicate top-level YAML keys and duplicate H2 section headings in addition to its prior checks. A successful result still proves only the implemented deterministic checks. It does not establish:
- that instructions are substantively correct, sufficiently detailed or safe;
- that references are current or applicable in a given jurisdiction;
- that the Skills do not overlap in practice;
- that specialist reviewers approve the content;
- that a host discovers and loads the exact body; or
- that a model selects and follows the Skill correctly.

## 6. Remaining content-audit work

- [ ] Complete an evidence-backed per-file quality disposition for all 50 Skills against the quality contract, including trigger precision, prerequisites, decision method, ordered workflow, artifacts, measurable acceptance criteria, stop/recovery behavior, permissions and maintenance triggers.
- [ ] Perform deeper domain-specific review on the 29 Skills not yet included in the targeted critical-domain scrutiny.
- [ ] Reconcile cross-Skill overlap, routing, dependency order and ownership using concrete task scenarios.
- [ ] Verify cited standards and external references against authoritative primary sources; record edition/status, applicability and last-verified date. Do not infer jurisdictional legal obligations.
- [ ] Record findings with severity, exact file/version, evidence, owner and disposition; remediate blocking defects with patch-version changes.
- [ ] Re-run exact-head GitHub-hosted CI after remediation.
- [ ] Keep independent specialist review, supported-host activation, model-behavior evaluation and fresh exact-snapshot owner approval as separate gates in Issue #53.

## 7. Release and authority status

PR #42 remains Draft/open/unmerged. The current 50-Skill candidate is not covered by the historical owner approval, is not released or adopted, and is not behaviorally verified. No paid inference, host installation, production action or project adoption is authorized by this audit.

POL-19 remains controlling: GitHub-hosted standard runners only; no local/self-hosted runner. No paid model/API or external spend without exact owner approval.


## 8. Pinned native-host evidence — 2026-12-27

OpenCode v2.6.7 was installed on a GitHub-hosted `ubuntu-latest` runner from the installer pinned to tag `v2.6.7`. The no-inference workflow passed on exact PR head `e0a912a8a7f8cc633a87c27cdc15267cfe3865d1` in [run #52134599345](https://github.com/telar-lab/engineering-system/actions/runs/52134599345): 50 repository Skills discovered, all 50 exact model-facing bodies matched, and unknown Skill returned HTTP 404. The host exposed three allowed built-ins (`opencode`, `report`, `browser`) in addition to the 50 repository Skills.

This is Level B1 evidence only. The experimental file endpoint calls `Skill.Service.read` but bypasses `SkillTool.Plugin` permission assertion; B2 permission/tool invocation remains NOT RUN. Level C model selection/instruction following remains NOT RUN. The workflow now checks out and verifies the exact PR head; any subsequent candidate change requires a fresh run.
