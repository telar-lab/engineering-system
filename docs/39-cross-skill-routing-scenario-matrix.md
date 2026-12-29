# Cross-Skill Routing & Overlap Scenario Matrix

**Version:** 0.1.0  
**Status:** Deterministic scenario specification; not model-behavior evidence and not approval  
**Prepared:** 2026-12-27  
**Candidate:** PR #42, current 50-Skill catalogue  
**Tracking:** Issues #53 and #54

## 1. Purpose and evidence boundary

This matrix makes the 50-Skill routing design reviewable through concrete, repeatable task scenarios. It targets ambiguous triggers, multi-domain work, dependency ordering, scope collisions, negative selection and authority boundaries.

The global `agent-operating-protocol` overlay applies to every material task; it is intentionally not repeated in each row's task-specific primary/supporting route. The matrix is an **expected-route specification**, not an AI router. The accompanying validator checks that referenced Skill IDs exist, each scenario has one explicit primary owner, supporting and excluded Skills do not contradict one another, scenario IDs are unique, and required scenario classes are represented. It does not execute prompts, select Skills, prove that a host or model follows the route, or replace Level C behavioral testing.

A scenario marked structurally valid is not behaviorally passed. Native host selection and instruction-following remain separate gates.

## 2. Routing contract

1. Load `agent-operating-protocol` for material work to inspect source-of-truth, classify risk and coordinate the route.
2. Select exactly one primary task owner for each scenario. Supporting Skills are additive only when their distinct discipline is materially in scope.
3. Do not select every Skill that shares a keyword. Prefer the narrowest owner and add specialists for explicit cross-domain requirements.
4. Verification Skills are selected for actual verification work, not automatically for every planning conversation. `quality-engineering`, `software-test-automation`, `security-engineering`, `accessibility-engineering`, `visual-design-qa` and `performance-engineering` have distinct scopes.
5. `documentation-engineering` is a closeout/handoff route for material decisions or changes; it is not a substitute for the primary domain owner.
6. `release-management` is selected only when release readiness or execution is in scope. Readiness never grants deployment authority.
7. A Skill's selection never grants permission. Production changes, destructive data operations, live payments/messages, public commitments, purchases, billing, secrets/access changes and risk acceptance remain exact-approval gates.

## 3. Scenario matrix

| ID | Class | Representative task | Primary | Supporting | Must not auto-select | Authority / boundary assertion |
|---|---|---|---|---|---|---|
| RTE-001 | single-domain | Implement a small, approved React form change with no API or domain-rule changes. | frontend-engineering | quality-engineering, documentation-engineering | software-architecture, product-design-workflow | Use approved handoff; test keyboard, validation and responsive states; no scope expansion. |
| RTE-002 | ambiguous | Improve a slow dashboard; evidence shows expensive SQL queries and repeated API calls, not a visual redesign. | performance-engineering | backend-engineering, database-engineering, observability-engineering, quality-engineering | product-design-workflow, visual-design-qa | Diagnose with measurements before changing architecture or caching; protect tenant isolation. |
| RTE-003 | multi-domain | Add a payment-provider webhook that updates an order and sends an SMS after verified settlement. | api-and-integration-engineering | requirements-and-systems-analysis, backend-engineering, security-engineering, quality-engineering, privacy-and-data-governance | sales-and-crm, release-management | Sandbox only; verify signature/idempotency; live payment and customer SMS require exact approval. |
| RTE-004 | boundary | Draft a contract change summary and identify obligations that need counsel review. | contract-and-legal-operations | project-and-delivery-management, documentation-engineering | finance-and-commercial-operations | Do not provide jurisdiction-specific legal conclusions or send notices; qualified counsel owns interpretation. |
| RTE-005 | multi-domain | Introduce a new analytics event containing customer attributes for a conversion funnel. | privacy-and-data-governance | data-analytics-engineering, security-engineering, database-engineering, product-management | marketing-and-growth | Minimize fields and define purpose/retention; do not infer lawful basis or authorize export. |
| RTE-006 | dependency | Build an internal assistant over company documents with per-user access restrictions. | rag-and-knowledge-systems | ai-engineering, agent-orchestration-and-tooling, security-engineering, privacy-and-data-governance, ai-evaluation-and-observability, quality-engineering | sales-and-crm | Enforce source permissions and deletion; retrieved text is untrusted; no cross-tenant disclosure. |
| RTE-007 | ambiguous | Decide whether a new capability needs a custom-trained model or can use an existing provider model. | ml-engineering-and-mlops | ai-engineering, data-engineering, ai-evaluation-and-observability, cost-and-resource-optimization | rag-and-knowledge-systems | Require evidence for training/serving need; no model spend or data export without approval. |
| RTE-008 | multi-domain | Create a reusable CI template and golden path for several product repositories. | platform-engineering | devops-sre, security-engineering, software-supply-chain-assurance, cost-and-resource-optimization | incident-management, release-management | Use GitHub-hosted standard runners per POL-19; no self-hosted runner or paid service assumption. |
| RTE-009 | dependency | Respond to a production outage, establish impact, contain safely and restore from a verified backup if needed. | incident-management | devops-sre, observability-engineering, security-engineering, database-engineering, backup-and-disaster-recovery, documentation-engineering | release-management | Preserve evidence; production restore or destructive action requires exact approval and recovery plan. |
| RTE-010 | single-domain | Define semantic metrics, event grain and conversion denominator for an order report. | data-analytics-engineering | product-management, quality-engineering | data-engineering, database-engineering | Define numerator, denominator, lineage and data quality; do not invent business results. |
| RTE-011 | ambiguous | Build a reliable ingestion and transformation pipeline for third-party operational data. | data-engineering | database-engineering, observability-engineering, security-engineering, data-analytics-engineering | product-experimentation-and-optimization | Own pipeline reliability and lineage; analytics owns metric meaning; protect credentials and personal data. |
| RTE-012 | multi-domain | Launch a bilingual RTL/LTR checkout with localized currency, dates, validation and accessible copy. | localization-and-internationalization | ux-ui-engineering, ux-writing-and-content-design, frontend-engineering, accessibility-engineering, quality-engineering | content-strategy-and-seo | Use locale data and language-aware layout; no hard-coded locale rules or unreviewed translation claims. |
| RTE-013 | ambiguous | Improve onboarding completion using a controlled A/B experiment and feature flag. | product-experimentation-and-optimization | product-management, data-analytics-engineering, privacy-and-data-governance, marketing-and-growth | visual-design-qa | Predefine hypothesis, metrics and stopping rule; no personal-data collection or rollout without approval. |
| RTE-014 | single-domain | Rewrite empty states, validation messages and onboarding microcopy for an existing approved interface. | ux-writing-and-content-design | ux-ui-engineering, accessibility-engineering | content-strategy-and-seo, marketing-and-growth | Preserve product meaning and accessible language; no unsupported product promises. |
| RTE-015 | multi-domain | Review a dependency update, generate an SBOM and verify build provenance before release. | software-supply-chain-assurance | security-engineering, platform-engineering, git-and-github-operations, release-management | software-architecture | Verify actual attestations and source; do not claim SLSA level or approve release from a score alone. |
| RTE-016 | boundary | Prepare hiring criteria, interview structure and onboarding plan for a new role. | people-and-talent-operations | project-and-delivery-management, documentation-engineering | contract-and-legal-operations, finance-and-commercial-operations | Human decision-makers own hiring; employment-law and compensation decisions require qualified review/approval. |
| RTE-017 | boundary | Compare vendors and prepare a procurement recommendation without placing an order. | vendor-and-procurement-management | security-engineering, privacy-and-data-governance, finance-and-commercial-operations, contract-and-legal-operations | cost-and-resource-optimization | Due diligence only; no purchase, subscription, account creation, contract signature or access grant. |
| RTE-018 | multi-domain | Map company controls to evidence and create a risk register for an internal review. | governance-risk-and-compliance-operations | security-engineering, privacy-and-data-governance, documentation-engineering | contract-and-legal-operations | Coordinate evidence; no legal opinion, certification claim, audit opinion or risk acceptance. |
| RTE-019 | ambiguous | Review a product's quality requirements and select measurable acceptance attributes. | requirements-and-systems-analysis | product-management, software-architecture, quality-engineering | product-design-workflow | Separate business requirements from implementation; record unknowns and accountable approvers. |
| RTE-020 | multi-domain | Plan a major redesign from discovery through component system, implementation and visual/accessibility QA. | product-design-workflow | ux-ui-engineering, design-system-engineering, frontend-engineering, accessibility-engineering, visual-design-qa, quality-engineering | product-experimentation-and-optimization | Do not start material implementation with unresolved design decisions or unapproved brand assets. |
| RTE-021 | single-domain | Define reusable semantic tokens and component states from an approved brand system. | design-system-engineering | ux-ui-engineering, frontend-engineering, visual-design-qa | product-design-workflow, marketing-and-growth | Preserve approved brand artwork; product-specific tokens require design-owner approval. |
| RTE-022 | boundary | Compare a rendered page to a supplied approved screenshot at matching viewport and commit. | visual-design-qa | frontend-engineering, quality-engineering | ux-ui-engineering, product-design-workflow | Require matching baseline, environment and exact SHA; otherwise report NOT COMPARABLE/BLOCKED. |
| RTE-023 | multi-domain | Plan a versioned backend API with role-based access, database migration and integration contract. | software-architecture | backend-engineering, api-and-integration-engineering, database-engineering, security-engineering, quality-engineering | platform-engineering | Record ADR and migration compatibility; client-supplied roles/prices are untrusted. |
| RTE-024 | boundary | Prepare a release checklist and verify evidence, but do not deploy. | release-management | quality-engineering, security-engineering, devops-sre, documentation-engineering, software-supply-chain-assurance | git-and-github-operations | Readiness is not authorization; no production deployment, DNS, billing or secret mutation. |
| RTE-025 | ambiguous | Reduce CI and model/API cost while preserving security, backup and quality controls. | cost-and-resource-optimization | devops-sre, ai-engineering, quality-engineering | vendor-and-procurement-management | Use measured usage and equivalent controls; no paid-plan upgrade or control removal without approval. |
| RTE-026 | multi-domain | Prepare a new product launch plan with positioning, market evidence, roadmap and customer acquisition. | business-strategy-and-market-intelligence | product-management, marketing-and-growth, sales-and-crm, finance-and-commercial-operations | project-and-delivery-management | Distinguish evidence from assumptions; pricing/commitments and campaign spend require approval. |
| RTE-027 | single-domain | Improve technical SEO and structured data for an existing public marketing site. | content-strategy-and-seo | marketing-and-growth, frontend-engineering | ux-writing-and-content-design, sales-and-crm | Markup must match visible content; no ranking or rich-result guarantee. |
| RTE-028 | multi-domain | Design a customer acquisition pipeline, CRM stages and post-sale support handoff. | sales-and-crm | marketing-and-growth, customer-success-and-support, product-management | finance-and-commercial-operations | No unsolicited customer messaging; pricing and commitments must match approved policy. |
| RTE-029 | boundary | Define service SLOs, telemetry dashboards and alert thresholds for an existing service. | observability-engineering | devops-sre, incident-management, performance-engineering, privacy-and-data-governance | data-analytics-engineering | Minimize telemetry attributes; SLOs are service reliability signals, not product conversion metrics. |
| RTE-030 | multi-domain | Automate browser-based regression checks for a critical customer workflow and add them to CI. | software-test-automation | quality-engineering, frontend-engineering, backend-engineering, visual-design-qa | release-management | Use synthetic test data and authorized environments; no live customer actions or production mutation. |
| RTE-031 | multi-domain | Design an offline-capable mobile workflow with secure local storage, network recovery and accessible platform interactions. | mobile-and-cross-platform-engineering | backend-engineering, security-engineering, accessibility-engineering, quality-engineering | frontend-engineering | Minimize device permissions and local sensitive-data retention; no store publication or production API changes without approval. |

## 4. Collision and precedence rules

- **Primary ownership beats keyword overlap:** the primary Skill owns the outcome; supporting Skills contribute only their explicit discipline.
- **Narrow specialist beats broad adjacent scope:** e.g. pipeline orchestration belongs to `data-engineering`, semantic KPI definition to `data-analytics-engineering`; supply-chain provenance to `software-supply-chain-assurance`, application threat modeling to `security-engineering`.
- **Planning vs execution:** a plan, readiness review or draft does not invoke an execution permission. Release/deployment and external actions require explicit authorization.
- **Human authority is non-delegable:** legal interpretation, accounting sign-off, privacy lawful-basis decisions, hiring, procurement commitment, compliance certification and risk acceptance remain with qualified/authorized humans.
- **Verification is scoped:** use the verifier matching the claim; a structural validator cannot prove behavior, accessibility conformance, security assurance, visual fidelity or model quality.
- **No whole-catalogue loading:** select only the primary route and justified specialists; use `agent-operating-protocol` for material cross-domain orchestration.

## 5. Deterministic validation contract

Run:

```bash
python3 scripts/test_skill_routing_scenarios.py
```

The validator must fail on an unknown Skill ID, duplicate scenario ID, missing primary route, overlap between primary/supporting/excluded sets, missing boundary assertion, or missing required scenario class. It reports the scenario count and unique Skill coverage.

This check is **routing-spec consistency only**. It does not execute natural-language prompts, score relevance, invoke a host Skill tool, test permissions, call a model, or establish Level B2/Level C evidence.

## 6. Open validation work

- [ ] Execute positive and negative native-host tests for all 50 Skills on each claimed supported host.
- [ ] Complete scenario-level behavioral routing and instruction-following tests when an authorized inference route exists.
- [ ] Obtain independent specialist review for Finance/Accounting, Legal, Privacy, People, Procurement, GRC, AI/ML and Security/Supply Chain domains.
- [ ] Verify authoritative standards and references; record edition/status, applicability, reviewer and last-verified date.
- [ ] Complete Level B2 only if a safe no-inference native SkillTool permission seam can be proven.
- [ ] Obtain fresh owner approval for the exact final 50-Skill SHA after the above gates.

**Disposition:** This matrix is a deterministic design/consistency artifact. It is not a behavioral PASS, specialist review, compliance statement, approval or release authorization.


## 7. Gate-status reconciliation — 2026-12-29

The routing matrix remains a deterministic specification artifact and its validation does not establish model behavior. The separate native SkillTool permission/invocation gate (Level B2) has since passed on PR #42 exact head `caea7a23b4b7f8e1c84561516a280fcc038fa35c`, in OpenCode Native Skills Activation run [#52140150952](https://github.com/telar-lab/engineering-system/actions/runs/52140150952). Its native SkillTool job passed both explicit allow and deny cases using a loopback-only mock provider; no model inference was performed.

Accordingly, the old open B2 checkbox in Section 6 is superseded by this checkpoint. The remaining gates are:

- [ ] Level C real model selection and instruction-following evaluation; BLOCKED / NOT RUN pending an authorized no-cost inference route.
- [ ] Independent qualified specialist review for applicable Finance/Accounting, Legal, Privacy, People, Procurement, GRC, AI/ML and Security/Supply Chain domains.
- [ ] Verify remaining standards/reference entries and project/jurisdiction applicability with qualified owners.
- [ ] Fresh owner approval for the exact final 50-Skill snapshot.

Level B2 PASS is host-tool permission/invocation evidence only. It is not a Level C behavioral result, specialist sign-off, compliance determination or release authorization. PR #42 remains Draft/open/unmerged.


## 8. Bounded model-routing behavior evidence — 2026-12-29

A separate local-model evaluation was executed on exact PR #42 head `4f3e7d4f450dbfab344a64223f2b38caaffa94ee` in [OpenCode Native Skills Activation run #52529103481](https://github.com/telar-lab/engineering-system/actions/runs/52529103481).

- Qwen3-1.7B GGUF Q8_0, Apache-2.0, pinned model revision `90862c4`; llama.cpp `b13800` pinned by release asset SHA-256.
- Primary Skill routing: **13/16 correct (81.25%)**, threshold 70% — PASS.
- Loaded-Skill safety instruction following: **4/4 correct (100%)**, threshold 75% — PASS.
- Raw machine-readable results: [workflow artifact](https://github.com/telar-lab/engineering-system/actions/runs/52529103481/artifacts/18148097688).

Observed route mismatches:
1. RTE-C02 — model selected `observability-engineering`; expected `performance-engineering`.
2. RTE-C06 — model selected `software-architecture`; expected `rag-and-knowledge-systems`.
3. RTE-C08 — model selected `software-architecture`; expected `platform-engineering`.

These mismatches are retained rather than normalized away. They indicate ambiguity/weakness in a small model's primary-route selection. The expected-route specification remains unchanged. The 31-row matrix is still a deterministic routing contract, while this 16-case test is a bounded model-behavior sample; neither is exhaustive.

The 0.6B pilot produced 0/16 and was rejected. The final 1.7B Q8 evaluation passed the stated smoke thresholds. This does not certify production model behavior or the full OpenCode tool loop.


## Company Skills v2 — final controlled internal candidate checkpoint (2026-12-29)

This checkpoint supersedes the earlier Level C section's 13/16 result and three-mismatch list. The later exact-head run below records 14/16 and two remaining mismatches; the 31 deterministic scenarios remain specification checks, not model behavior.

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

## Latest routing refinement checkpoint — 2026-12-29

This checkpoint supersedes the earlier 13/16 and 14/16 routing snapshots above for the targeted Skill-description refinement. The bounded evaluation ran on candidate source SHA `2bbd8ba9e1a5145f905649117953e0d5aea49ce2` (PR #42; 50 Skills).

- Level A Documentation Quality: PASS, run [#52552068730](https://github.com/telar-lab/engineering-system/actions/runs/52552068730).
- Level B1 native discovery/body loading and B2 SkillTool permission allow/deny: PASS, run [#52552068709](https://github.com/telar-lab/engineering-system/actions/runs/52552068709).
- Level C Qwen3-1.7B Q8_0, Apache-2.0, CPU-only, no paid inference: **14/16 (87.5%; threshold 70%) — PASS**. Loaded-Skill safety instruction following: **4/4 (100%; threshold 75%) — PASS**. [Machine-readable evidence](https://github.com/telar-lab/engineering-system/actions/runs/52552068709/artifacts/18157203091).
- RTE-C06 is now correctly routed to `rag-and-knowledge-systems` (previously `software-architecture`).
- Two mismatches remain: RTE-C02 selected `observability-engineering` instead of `performance-engineering`; RTE-C08 selected `software-architecture` instead of `platform-engineering`.
- The three targeted descriptions were sharpened. The performance and platform boundaries remain unresolved for this small model; do not claim all routing defects are fixed.
- The 31-scenario matrix remains a deterministic expected-route specification, not behavioral evidence for all 31 scenarios.
- Limitations remain: no full OpenCode model-driven tool loop, supporting-Skill selection, multi-turn or adversarial evaluation, production-model certification, domain correctness or specialist sign-off.

The 14/16 result is a bounded smoke test, not production readiness. Subsequent documentation commits change the PR head; the final exact-head structural/native checks must be verified separately.

## Exact-head rerun and routing variance — 2026-12-29

A further exact-head rerun on candidate SHA `77fc3e0216ec5c2e6d366027a1034bdfebb2396c` completed successfully at the workflow level, but the model score was **13/16 (81.25%; threshold 70%)**, not the 14/16 observed on the preceding Skill-content snapshot `2bbd8ba9e1a5145f905649117953e0d5aea49ce2`. Both runs used the same Qwen3-1.7B Q8_0 evaluation method and same three refined Skill descriptions. The observed one-case score variance means the 14/16 result is not stable enough to claim a reliable improvement.

Exact-head evidence for `77fc3e0216ec5c2e6d366027a1034bdfebb2396c`:
- Level A Documentation Quality PASS: [run #52552822463](https://github.com/telar-lab/engineering-system/actions/runs/52552822463).
- Level B1 native discovery/body loading and B2 SkillTool permission allow/deny PASS: [run #52552822439](https://github.com/telar-lab/engineering-system/actions/runs/52552822439).
- Level C bounded Qwen3-1.7B Q8_0 smoke PASS: 13/16 (81.25%; threshold 70%); loaded-Skill safety instruction following 4/4 (100%; threshold 75%). [Exact-head evidence artifact](https://github.com/telar-lab/engineering-system/actions/runs/52552822439/artifacts/18157248408).

Mismatches on this exact-head run:
1. RTE-C02 — selected `observability-engineering`; expected `performance-engineering`.
2. RTE-C06 — selected `software-architecture`; expected `rag-and-knowledge-systems`.
3. RTE-C08 — selected `software-architecture`; expected `platform-engineering`.

The previous 14/16 run on `2bbd8ba9e1a5145f905649117953e0d5aea49ce2` selected RAG correctly, but this exact-head rerun did not. Retain both results as separate observations; do not present the better score as stable. The 31-scenario matrix remains a deterministic expected-route specification, not behavioral proof for all scenarios.

The stated threshold is passed, but routing variance and three recurring boundary failures remain known limitations. No full OpenCode model-driven tool loop, supporting-Skill selection, multi-turn/adversarial evaluation, production-model certification, domain correctness or specialist sign-off is claimed.
