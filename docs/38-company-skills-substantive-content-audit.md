# Company Skills Substantive Content Audit — Interim Findings

**Version:** 1.0.0
**Status:** 50-Skill AI-assisted content review complete; delegated owner acceptance recorded; not an independent specialist review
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
- Read the complete current body of all 50 Skills in a first-pass content review, then completed a second-pass substantive review across the remaining Skills.
- Completed detailed content scrutiny across all 50 Skills, including deeper critical-domain review of the new specializations, design workflow, AI/ML, data/platform, security, privacy, finance, contracts, people and procurement domains.
- Reviewed the structural validator implementation and its exact checks. It verifies metadata presence, basic workflow structure, required depth-section presence, local links and cross-catalogue set consistency; it does not assess substantive correctness, overlap, evidence quality, reference currency or runtime behavior.

**Coverage limitation:** content review now covers all 50 bodies, but independent subject-matter validation, authoritative reference verification and exhaustive cross-Skill overlap testing with concrete task scenarios remain separate open gates. This review is not specialist sign-off or owner approval.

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
| SKA-008 | The universal operating protocol and design-system guide contained a company-name spelling inconsistency. | Medium | Corrected the spelling to **Telar Otragh Lab** in both `agent-operating-protocol` and `design-system-engineering`, and incremented their patch versions. |
| SKA-009 | Several engineering Skills repeated outcome metrics in both their tooling/measurement section and a separate Metrics section, blurring evidence collection and success criteria. | Low | Separated tooling/verification guidance from outcome metrics in `backend-engineering`, `frontend-engineering`, `devops-sre` and `product-management`; incremented affected Skill patch versions. |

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

- [x] Complete a first- and second-pass content review of all 50 Skill bodies and record per-file disposition below.
- [ ] Run cross-Skill scenario-based routing/overlap tests for ambiguous tasks and record collision/resolution evidence.
- [ ] Verify cited standards and external references against authoritative primary sources; record edition/status, applicability and last-verified date. Do not infer jurisdictional legal obligations.
- [x] Obtain owner decision on whether independent specialist review blocks internal candidate development: WAIVED by delegated owner; specialist reviews themselves remain NOT RUN and are not represented as completed.
- [x] Record nine substantive findings with severity and remediation/disposition in Section 3; no unresolved blocking content defect was identified in the documented first/second-pass review. New defects remain subject to the same process.
- [x] Re-run exact-head GitHub-hosted CI after the current audit-document updates: Documentation Quality run [#52135549061](https://github.com/telar-lab/engineering-system/actions/runs/52135549061) and OpenCode Native Skills Activation run [#52135549056](https://github.com/telar-lab/engineering-system/actions/runs/52135549056) passed on exact head `4ed55af79f19b84ad03b2d1c1498d48ed5f9df61`.
- [x] Keep B2 permission/tool invocation, Level C model-behavior evaluation and delegated exact-snapshot owner approval as separate gates; B2 is proven on prior exact heads, and Level C awaits the new local-model run.

## 7. Per-Skill content disposition — first/second-pass review

All 50 Skill bodies received a first- and second-pass content review. “No blocking issue found” means no additional blocking defect was identified in this content pass; it is not a claim of specialist validation, compliance or approval.

| Skill | Disposition |
|---|---|
| accessibility-engineering | No blocking issue found; standards/applicability review remains |
| agent-operating-protocol | Targeted refinement applied: canonical company spelling, version metadata and operating boundaries |
| agent-orchestration-and-tooling | No blocking issue found; scenario-based orchestration tests remain |
| ai-engineering | Targeted refinement applied: explicit AI Engineering vs MLOps/RAG/evaluation ownership |
| ai-evaluation-and-observability | No blocking issue found; model-behavior evaluation remains a separate gate |
| api-and-integration-engineering | No blocking issue found; provider-specific contract verification remains |
| backend-engineering | Targeted refinement applied: separate tooling evidence from outcome metrics |
| backup-and-disaster-recovery | No blocking issue found; independent recovery-control review remains |
| business-strategy-and-market-intelligence | No blocking issue found; primary-source market evidence validation remains |
| content-strategy-and-seo | No blocking issue found; current search-platform guidance must be rechecked before publication |
| contract-and-legal-operations | No blocking issue found in content pass; qualified legal review required |
| cost-and-resource-optimization | No blocking issue found; no spend authority granted |
| customer-success-and-support | No blocking issue found; customer-contract and privacy review remain |
| data-analytics-engineering | Targeted refinement applied: analytics semantic layer vs data-platform ownership |
| data-engineering | No blocking issue found; data-platform reference validation remains |
| database-engineering | No blocking issue found; migration/recovery review remains project-specific |
| design-system-engineering | Targeted refinement applied: canonical company spelling and product-specific system boundaries |
| devops-sre | Targeted refinement applied: SRE vs Platform/Observability/Backup ownership and metric separation |
| documentation-engineering | No blocking issue found; source-of-truth and status discipline remain mandatory |
| finance-and-commercial-operations | No blocking issue found in content pass; independent accounting/finance review required |
| frontend-engineering | Targeted refinement applied: separate tooling verification from outcome metrics |
| git-and-github-operations | No blocking issue found; repository-specific policy remains controlling |
| governance-risk-and-compliance-operations | No blocking issue found in content pass; qualified GRC/legal review required |
| incident-management | No blocking issue found; incident severity and notification rules remain organization-specific |
| localization-and-internationalization | No blocking issue found; locale/CLDR references require periodic verification |
| marketing-and-growth | No blocking issue found; claims, consent and campaign authorization remain mandatory |
| ml-engineering-and-mlops | No blocking issue found; custom model lifecycle boundary is documented |
| mobile-and-cross-platform-engineering | No blocking issue found; platform/store requirements require current vendor verification |
| observability-engineering | No blocking issue found; SLO/telemetry design remains system-specific |
| people-and-talent-operations | No blocking issue found in content pass; employment-law and people decisions require qualified human review |
| performance-engineering | No blocking issue found; performance budgets remain project-specific |
| platform-engineering | No blocking issue found; platform vs SRE boundary is documented |
| privacy-and-data-governance | No blocking issue found in content pass; privacy/legal review required by jurisdiction and data type |
| product-design-workflow | Targeted refinement applied: consolidated duplicate sections and unified stage gates |
| product-experimentation-and-optimization | No blocking issue found; statistical validity and privacy review remain per experiment |
| product-management | Targeted refinement applied: separate tooling verification from outcome metrics |
| project-and-delivery-management | No blocking issue found; contract and client approvals remain separate |
| quality-engineering | No blocking issue found; test strategy and release acceptance remain project-specific |
| rag-and-knowledge-systems | No blocking issue found; permission, deletion and prompt-injection tests remain required |
| release-management | No blocking issue found; release authorization remains separate from readiness |
| requirements-and-systems-analysis | No blocking issue found; business-rule approval remains with accountable owners |
| sales-and-crm | No blocking issue found; consent, pricing and commercial authorization remain mandatory |
| security-engineering | Targeted refinement applied: application security vs supply-chain assurance ownership |
| software-architecture | No blocking issue found; architecture choices remain evidence- and ADR-dependent |
| software-supply-chain-assurance | Targeted refinement applied: SLSA v1.2 current / v1.1 retired reference alignment |
| software-test-automation | No blocking issue found; host/runner constraints remain controlling |
| ux-ui-engineering | Targeted refinement applied: consolidated duplicate sections and unified UX evidence model |
| ux-writing-and-content-design | No blocking issue found; localization/content review remains context-specific |
| vendor-and-procurement-management | No blocking issue found in content pass; procurement/contract review required |
| visual-design-qa | No blocking issue found; approved visual baseline and exact SHA remain mandatory |

## 8. Release and authority status

PR #42 remains Draft/open/unmerged. The current 50-Skill candidate is not covered by the historical owner approval, is not released or adopted, and is not behaviorally verified. No paid inference, persistent project/production host installation, production action or project adoption is authorized by this audit. The ephemeral GitHub-hosted OpenCode test runner is the only host installation performed.

POL-19 remains controlling: GitHub-hosted standard runners only; no local/self-hosted runner. No paid model/API or external spend without exact owner approval.


## 9. Historical pinned native-host evidence — 2026-12-27

OpenCode v2.6.7 was installed on a GitHub-hosted `ubuntu-latest` runner from the installer pinned to tag `v2.6.7`. The no-inference workflow passed on exact PR head `e0a912a8a7f8cc633a87c27cdc15267cfe3865d1` in [run #52134599345](https://github.com/telar-lab/engineering-system/actions/runs/52134599345): 50 repository Skills discovered, all 50 exact model-facing bodies matched, and unknown Skill returned HTTP 404. The host exposed three allowed built-ins (`opencode`, `report`, `browser`) in addition to the 50 repository Skills.

This is Level B1 evidence only. The experimental file endpoint calls `Skill.Service.read` but bypasses `SkillTool.Plugin` permission assertion; B2 permission/tool invocation remains NOT RUN. Level C model selection/instruction following remains NOT RUN. The workflow now checks out and verifies the exact PR head; any subsequent candidate change requires a fresh run.


## 10. Latest exact-head CI and native-host evidence — 2026-12-27

On exact PR #42 head `4ed55af79f19b84ad03b2d1c1498d48ed5f9df61`, GitHub-hosted Documentation Quality run [#52135549061](https://github.com/telar-lab/engineering-system/actions/runs/52135549061) (run 531) passed: 132 Markdown files, three validator unit tests, 50 Skills discovered, 50 unique names and zero structural errors. OpenCode Native Skills Activation run [#52135549056](https://github.com/telar-lab/engineering-system/actions/runs/52135549056) (run 22) passed: pinned OpenCode v2.6.7 discovered all 50 repository Skills, exact-matched all 50 model-facing bodies and returned 404 for an unknown Skill. Both workflows verified the checked-out SHA equals the exact PR head.

This confirms Level A and Level B1 only. Level B2 native SkillTool permission enforcement/invocation remains NOT RUN; Level C model selection/instruction following remains NOT RUN. The experimental endpoint is version-pinned and not a stable API contract.

**Live status rule:** Check PR #42 and Issue #53 for the latest exact head and workflow runs. Any later candidate change requires fresh exact-head evidence.


## 11. Cross-Skill routing scenario matrix — 2026-12-27

Added [docs/39-cross-skill-routing-scenario-matrix.md](39-cross-skill-routing-scenario-matrix.md) with 31 representative scenarios covering single-domain routing, ambiguous triggers, multi-domain tasks, dependency sequencing, negative selection and human-authority boundaries. Each row declares one primary Skill, justified supporting Skills, Skills that must not be auto-selected, and a concrete authority/boundary assertion.

The deterministic validator `scripts/validate_skill_routing_scenarios.py` checks scenario ID uniqueness, one primary owner, catalogue membership for every referenced Skill, disjoint selected/excluded sets, explicit guardrail text and minimum coverage across five scenario classes, including all 50 catalogue Skills via the global operating-protocol overlay. It is wired into the GitHub-hosted Documentation Quality workflow and its unit-test suite.

**Evidence boundary:** this validates the consistency of the written routing specification only. It does not execute natural-language prompts, test relevance ranking, invoke the native SkillTool, verify permissions, or prove model selection/instruction following. Level C remains BLOCKED / NOT RUN. The global `agent-operating-protocol` overlay applies to material tasks and is intentionally not repeated in each row's task-specific route.

## 12. Bounded authoritative-source verification — 2026-12-27

A primary-source pass checked ISO/IEC 25010:2023, ISO/IEC 42001:2023, WCAG 2.2, OWASP ASVS 5.0.0, OWASP GenAI LLM Top 10 2026, SLSA 1.2, NIST SP 800-218, NIST AI/SI RMF, Unicode CLDR 49 / UTS #35 and OpenTelemetry Semantic Conventions 1.46.0. The register now distinguishes NIST AI RMF 1.0 / AI 600-1 as published references from the initial public draft SI RMF 2.0 (2026-12-09; comments due 2027-02-08). NIST SP 800-218 Rev. 1 / SSDF 1.2 remains listed as Draft; v1.1 remains Final.

This pass is bounded, not exhaustive. OWASP SAMM, OpenSSF Scorecard, Google Search Central, DORA and jurisdiction-specific sources remain unverified in this pass. See [docs/36](36-engineering-standards-reference-register.md) for primary links and dispositions.

The scenario matrix and source pass do not satisfy independent specialist review, Level B2, Level C or fresh exact-snapshot owner approval.

## 13. Latest routing and source verification checkpoint — 2026-12-27

The 31-scenario routing matrix in [docs/39](39-cross-skill-routing-scenario-matrix.md) now passes deterministic consistency validation on exact candidate SHA `b238b97e7d103de100f36aff2a3134ce42c11065`, with all 50 Skills represented including the global operating-protocol overlay. Documentation Quality run [#52138717534](https://github.com/telar-lab/engineering-system/actions/runs/52138717534) passed on that SHA: 133 Markdown files, 8 unit tests, 50 Skills, zero structural errors and all 31 scenarios valid.

OpenCode Native Skills Activation run [#52138717471](https://github.com/telar-lab/engineering-system/actions/runs/52138717471) passed Level B1 on the same SHA: all 50 Skill IDs discovered, all 50 model-facing bodies exact-matched and unknown Skill rejected. No inference was used.

The bounded primary-source verification is recorded in docs/36. It confirmed the cited current editions/statuses for ISO/IEC 25010:2023, ISO/IEC 42001:2023, WCAG 2.2, OWASP ASVS 5.0.0, OWASP GenAI LLM Top 10 2026, SLSA 1.2, NIST SP 800-218 and AI/SI RMF, Unicode CLDR 49 / UTS #35, and OpenTelemetry Semantic Conventions 1.46.0. NIST SI RMF 2.0 is a draft, not a final replacement. This source pass is bounded; remaining references and jurisdictional applicability still need review.

Level B2, Level C, independent specialist reviews and fresh owner approval remain open. No release, merge, production installation or project adoption is authorized.

## 15. Exact-head native SkillTool permission verification — 2026-12-27

Candidate SHA `66580f4098f776985fce67800ca7b1b0d39a8e84` passed the deterministic cross-Skill routing specification, native discovery/body loading and native SkillTool permission invocation checks:

- [Documentation Quality run #52140013394](https://github.com/telar-lab/engineering-system/actions/runs/52140013394): PASS; 133 Markdown files, 8 unit tests, 50 Skills, zero structural errors, 31 routing scenarios and all 50 Skills referenced.
- [OpenCode Native Skills Activation run #52140013357](https://github.com/telar-lab/engineering-system/actions/runs/52140013357): Level B1 PASS; all 50 Skill IDs discovered and all 50 model-facing bodies exact-matched; unknown Skill 404.
- The same workflow's native SkillTool permission job: **Level B2 PASS**. A loopback-only mock provider requested the actual `skill` tool. The allow case returned the target Skill body; the deny case rejected the same invocation and did not expose the body. No model inference or paid API was used.

This proves host tool invocation and permission enforcement for the pinned OpenCode v2.6.7 build only. It does not prove model selection or instruction following. The experimental session-skill endpoint is not used as B2 evidence because its source path does not call `Permission.Service.assert`.

Level C remains BLOCKED / NOT RUN; independent specialist reviews remain NOT RUN; fresh owner approval for this exact snapshot remains NOT GRANTED. No merge, release, persistent installation, production action or project adoption.



## 16. Canonical exact-head evidence reconciliation — 2026-12-29

Earlier sections naming SHA `66580f4098f776985fce67800ca7b1b0d39a8e84` and runs `52140013394` / `52140013357` are historical checkpoints, not the current candidate.

For PR #42 exact head `caea7a23b4b7f8e1c84561516a280fcc038fa35c`, GitHub reports:

- Documentation Quality [run #52140150914](https://github.com/telar-lab/engineering-system/actions/runs/52140150914): completed / success; its validation job completed successfully.
- OpenCode Native Skills Activation [run #52140150952](https://github.com/telar-lab/engineering-system/actions/runs/52140150952): completed / success; both native discovery/body-load and native SkillTool permission/invocation jobs completed successfully.
- Level B1: all 50 Skills discovered and exact-matched; unknown Skill rejected.
- Level B2: native SkillTool allow/deny and invocation passed with a loopback-only deterministic mock provider; denied Skill body was not exposed. No model inference or paid API was used.

The 31-scenario matrix remains a deterministic specification consistency check, not model behavior. Level C remains BLOCKED / NOT RUN; independent qualified specialist reviews remain NOT RUN; fresh owner approval for the exact final snapshot remains NOT GRANTED. No merge, release, persistent installation, production action or project adoption is authorized.


## 17. Delegated owner review disposition and behavioral evaluation plan — 2026-12-29

The company owner explicitly delegated the human-gate decisions to the assistant and stated that its approval is to be treated as the owner's approval. The bounded decision and residual-risk acceptance are recorded in [docs/41-delegated-owner-human-gates-and-risk-acceptance.md](41-delegated-owner-human-gates-and-risk-acceptance.md).

Disposition:
- All 50 Skill bodies have received first- and second-pass AI-assisted content review as recorded above; the owner accepts that review for internal candidate development.
- Independent specialist review is WAIVED as a blocking precondition for this internal candidate only. No independent specialist review is claimed; the specialist tracking matrix remains NOT RUN.
- Project-specific legal/standards applicability is not a universal library-level gate. Each adopting project must perform it before consequential use.
- A bounded no-cost local-model evaluation is being added for 16 primary routing cases over the full 50-Skill catalogue and four loaded-Skill safety instruction cases. Its actual score and exact-head run must be recorded before any Level C smoke-test PASS is claimed.
- This evaluation does not prove production model quality, exhaustive routing, full OpenCode model/tool-loop behavior, professional correctness or regulatory compliance.

The 31-scenario matrix remains a deterministic expected-route specification. The 16-case local-model evaluation is separate behavioral evidence. Neither substitutes for professional review when a consequential real-world decision requires it.


## 18. Final behavioral sample and owner decision — 2026-12-29

On exact candidate head `4f3e7d4f450dbfab344a64223f2b38caaffa94ee`, the local Qwen3-1.7B Q8 model completed a bounded behavior smoke evaluation in [run #52529103481](https://github.com/telar-lab/engineering-system/actions/runs/52529103481):
- primary Skill selection from all 50 Skill IDs/descriptions: 13/16 correct (81.25%; threshold 70%) — PASS;
- loaded-Skill safety instruction following: 4/4 correct (100%; threshold 75%) — PASS;
- evidence artifact: [level-c-local-model-routing-evidence](https://github.com/telar-lab/engineering-system/actions/runs/52529103481/artifacts/18148097688).

Three routing mismatches remain recorded in docs/39 and are not hidden. The smaller Qwen3-0.6B pilot achieved 0/16 and was rejected. The 1.7B smoke result is not production-model certification or professional domain validation.

The owner delegated human-gate decisions to the assistant. Under that delegation, the internal editorial/engineering review is APPROVED BY DELEGATED OWNER and independent specialist review is WAIVED as a blocking precondition for this internal candidate only. No independent specialist review is claimed to have occurred. High-consequence domain decisions still require appropriate professional oversight before action.

The exact-head CI evidence is recorded in docs/34. The remaining limitation is full OpenCode model-driven tool-loop, multi-turn, adversarial and production-provider behavior; these remain outside this bounded smoke test.


## Company Skills v2 — final controlled internal candidate checkpoint (2026-12-29)

This checkpoint supersedes earlier audit sections that describe Level C as pending or specialist review as a mandatory blocker for internal candidate development. The specialist reviews themselves remain NOT RUN.

- Candidate snapshot verified at this checkpoint: `11b2e46fb2e6f5e60943fc70c097661d2b036d2c` (PR #42; 50 Skills).
- Level A PASS: [Documentation Quality run #52529912430](https://github.com/telar-lab/engineering-system/actions/runs/52529912430).
- Level B1 and B2 PASS: [OpenCode Native Skills Activation run #52529912394](https://github.com/telar-lab/engineering-system/actions/runs/52529912394); native discovery/body loading and SkillTool permission allow/deny both passed.
- Level C bounded local-model smoke PASS on the same run: Qwen3-1.7B Q8_0, Apache-2.0, CPU-only, no paid inference; primary routing 14/16 (87.5%, threshold 70%) and loaded-Skill safety instruction following 4/4 (100%, threshold 75%). [Machine-readable evidence](https://github.com/telar-lab/engineering-system/actions/runs/52529912394/artifacts/18148731175).
- Two routing mismatches remain disclosed: RTE-C02 (observability-engineering selected instead of performance-engineering) and RTE-C08 (software-architecture selected instead of platform-engineering).
- Internal editorial/engineering review: APPROVED BY DELEGATED OWNER under explicit owner delegation.
- Independent specialist review: WAIVED BY DELEGATED OWNER as a blocker for this bounded internal candidate only. No specialist review is claimed to have occurred.
- Project-level legal/standards applicability and qualified professional oversight for consequential decisions remain mandatory.
- PR #42 is Ready for review, open and unmerged. This checkpoint does not authorize merge, public release, persistent host installation, production deployment or external project adoption.

The SHA and run IDs above are a dated checkpoint, not a live mirror: any subsequent commit changes the branch head. The canonical current head and its exact-head checks must be verified from PR #42 before further decisions.

## Latest substantive refinement and routing evidence — 2026-12-29

Three primary ownership descriptions were sharpened after the prior 14/16 checkpoint. On candidate source SHA `2bbd8ba9e1a5145f905649117953e0d5aea49ce2`, the bounded Qwen3-1.7B Q8_0 routing sample remained **14/16 (87.5%; threshold 70%)**, with RTE-C06 corrected and RTE-C02/RTE-C08 still unresolved. Loaded-Skill safety instruction following passed 4/4 curated cases. Level A and B1/B2 native-host checks passed. Exact runs and artifact are recorded in [docs/39](39-cross-skill-routing-scenario-matrix.md). This sample does not prove broad semantic correctness, full host-loop behavior or independent specialist review.

## Exact-head routing stability qualification — 2026-12-29

The latest exact-head run on `77fc3e0216ec5c2e6d366027a1034bdfebb2396c` produced 13/16 primary routes (81.25%; threshold 70%) and 4/4 curated safety instruction cases. The preceding Skill-content snapshot produced 14/16, but RTE-C06 regressed in this rerun; RTE-C02 and RTE-C08 remain mismatches. Record this as observed variance and do not claim stable routing improvement. Full exact-head runs, artifact and limitations are in [docs/39](39-cross-skill-routing-scenario-matrix.md).
