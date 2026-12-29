# Company Skills Capability & Depth Audit

**Version:** 1.0.2  
**Status:** Expanded 50-Skill candidate; catalogue disposition and first/second-pass content review complete, independent specialist/reference validation and scenario-based overlap testing remain open  
**Prepared:** 2026-12-26  
**Owner:** Company Engineering System Owner  
**Tracking:** [Issue #54](https://github.com/telar-lab/engineering-system/issues/54)

## 1. Objective

The Company Skills Library must enable a product-focused technology company to consistently discover, design, build, verify, secure, release, operate and improve excellent websites, web/mobile applications, SaaS products, enterprise systems and AI-enabled products.

The target is not the largest possible catalogue. The target is complete capability coverage, deep actionable methods, clear accountability, measurable quality gates, reliable routing and evidence-backed improvement.

A Skill is an operational capability guide. It is not a substitute for policy, a product-specific engineering standard, a qualified professional, a tool's current official documentation or human decision rights.

## 2. Audit method and current finding

The audit reviewed all 38 current Skill identities, trigger descriptions, required inputs, workflow headings, outputs, guardrails and completion criteria, plus the Company Skills Architecture, routing guide, validation matrix and specialist/host activation protocol.

The existing 38 Skills form a useful lifecycle skeleton. However:
- Most Skill files are short execution outlines (many approximately 30–40 lines). Passing the current structural validator proves the presence of required sections, not professional depth or operational completeness.
- Several capabilities are combined in broad Skills and do not yet have independent workflows, artifacts, metrics or acceptance gates.
- The catalogue does not yet distinguish universal capabilities from conditional product-type specializations and regulated/industry-specific extensions consistently.
- There is no central, version-aware reference register that records source authority, exact edition/status, applicability, last verification and review triggers.
- The existing 38-row behavioral matrix validates routing intent on paper; it does not prove native host discovery or actual task performance.
- The live PR metadata and embedded historical status paragraphs have drifted. Current SHA must be read from GitHub metadata; historical checkpoints must not be presented as current.

**Conclusion:** 38/38 Skills are structurally represented, but the library is not yet demonstrated to be comprehensive or expert-depth. The current catalogue should be treated as a foundation requiring expansion and deepening.

## 3. Capability taxonomy

Every capability must be classified into one of these layers:

1. **Universal company capability:** needed for nearly all material company work (governance, product thinking, delivery, documentation, security, quality and release).
2. **Core product-engineering capability:** needed for most software products, selected according to architecture and risk (frontend, backend, data, accessibility, performance, platform and operations).
3. **Conditional product-type specialization:** activated only when a product has the relevant form or business model (mobile, commerce, multi-tenant SaaS, AI/ML, data platform, integrations, localization).
4. **Regulated or industry-specific extension:** activated only for the applicable jurisdiction, customer, data class or industry; must identify the qualified decision owner and must never imply legal compliance merely because a Skill was used.

The company must not force every Skill into every project. Each Project Engineering Profile must select the applicable capability profile, risk overlays, target quality levels and evidence requirements.

## 4. Disposition of the 38 baseline Skills (historical catalogue)

Disposition vocabulary:
- **DEEPEN:** retain the Skill and expand its operational depth, artifacts, metrics and evidence gates.
- **SPLIT:** retain the current Skill as a coordinator or narrower owner and create a distinct capability where the workflow is independently triggerable.
- **SPECIALIST REVIEW:** retain, but require qualified independent review before a release/behavioral claim in the relevant domain.
- **KEEP / TAILOR:** retain and apply only when the project profile makes the capability relevant.

| Current Skill | Audit disposition | Required depth / boundary |
|---|---|---|
| agent-operating-protocol | DEEPEN | Source-of-truth precedence, risk classification, task continuation, tool permissions, context hygiene, deterministic execution, evidence and handoff. |
| business-strategy-and-market-intelligence | DEEPEN | Primary research, market sizing methods, competitive evidence, business-model scenarios, pricing hypotheses, unit economics and decision quality. |
| product-management | DEEPEN | Discovery, product strategy, outcome metrics, roadmap, prioritization, product lifecycle, launch and post-launch learning. |
| project-and-delivery-management | DEEPEN | Estimation, capacity, dependencies, risk, change control, client delivery, acceptance and portfolio visibility. |
| finance-and-commercial-operations | DEEPEN + SPECIALIST REVIEW | Cost allocation, cash vs accrual distinctions, margin, forecast, reconciliation and accounting/tax escalation. |
| contract-and-legal-operations | DEEPEN + SPECIALIST REVIEW | Obligation matrix, SOW alignment, change control, notices, renewals, evidence preservation and counsel escalation. |
| requirements-and-systems-analysis | DEEPEN | Domain discovery, process models, state machines, functional/NFR traceability, edge cases and acceptance design. |
| sales-and-crm | DEEPEN | Qualification, pipeline governance, proposal workflow, consent, attribution, forecast and commercial authority boundaries. |
| marketing-and-growth | DEEPEN | Positioning, channel economics, experiments, campaign operations, conversion and truthful claims. |
| content-strategy-and-seo | DEEPEN | Technical SEO, information architecture, editorial governance, structured data, content quality, localization and search measurement. |
| customer-success-and-support | DEEPEN | Onboarding, support operations, service commitments, customer health, escalation, retention and feedback loops. |
| product-design-workflow | DEEPEN | End-to-end orchestration, discovery gates, research evidence, design critique, handoff and implementation feedback. |
| ux-ui-engineering | DEEPEN + SPLIT | Keep UX architecture and interaction design; separate specialist research and UX writing/content design workflows. |
| design-system-engineering | DEEPEN | Tokens, component contracts, accessibility states, governance, versioning, adoption, contribution and visual regression. |
| visual-design-qa | DEEPEN | Comparable captures, viewport/state coverage, design-token fidelity, visual diffs, responsive/RTL checks and defect severity. |
| software-architecture | DEEPEN | Quality attributes, domain boundaries, architecture fitness, threat/cost/reliability trade-offs, ADRs and evolution. |
| frontend-engineering | DEEPEN | Rendering strategy, component architecture, state, forms, resilience, browser support, accessibility, performance and test strategy. |
| backend-engineering | DEEPEN | Domain/application boundaries, authorization, transactions, concurrency, jobs, API behavior, resilience and secure implementation. |
| api-and-integration-engineering | DEEPEN | Contract-first design, versioning, auth, idempotency, webhooks, retries, reconciliation, sandbox and provider lifecycle. |
| database-engineering | DEEPEN | Data modeling, transaction semantics, query plans, indexes, migration safety, tenancy, retention and recovery. |
| data-analytics-engineering | DEEPEN + SPLIT | Retain analytics/metrics ownership; create a dedicated data-engineering workflow for ingestion, transformation, orchestration, lineage and data platforms. |
| mobile-and-cross-platform-engineering | KEEP / TAILOR | Native/hybrid/PWA decision, lifecycle, device capabilities, offline/sync, release signing and platform-specific quality. |
| quality-engineering | DEEPEN + SPLIT | Retain quality strategy, risk-based test design and release evidence; add dedicated test-automation engineering. |
| accessibility-engineering | DEEPEN | WCAG 2.2 mapping, manual and automated testing, assistive-technology matrix, cognitive access, localization and documented exceptions. |
| performance-engineering | DEEPEN | User-centric budgets, Core Web Vitals where applicable, profiling, load models, capacity, regressions and cost/performance trade-offs. |
| security-engineering | DEEPEN + SPLIT | Secure SDLC, threat modeling, application security verification, vulnerability response and security architecture; add explicit software supply-chain assurance. |
| privacy-and-data-governance | DEEPEN + SPECIALIST REVIEW | Data maps, purpose/minimization, rights workflows, processors, cross-border flow, retention and privacy impact escalation. |
| devops-sre | DEEPEN + SPLIT | Retain service reliability, deployment and operational readiness; add platform engineering and observability as independently triggerable workflows. |
| git-and-github-operations | DEEPEN | Branching, review, repository controls, provenance, API efficiency, release traceability and policy-specific safe operations. |
| incident-management | DEEPEN | Severity, command roles, communication, containment, forensics, recovery, postmortems and learning loops. |
| backup-and-disaster-recovery | DEEPEN | Backup integrity, immutability, restore drills, RPO/RTO, dependency order and evidence-backed recovery. |
| cost-and-resource-optimization | DEEPEN | FinOps, unit cost, capacity, cloud/API/AI/CI cost, budgets, forecasting and quality-preserving optimization. |
| ai-engineering | DEEPEN + SPLIT | AI product architecture, model selection, data boundaries, inference, safety and evaluation; add dedicated ML engineering/MLOps for model lifecycle. |
| rag-and-knowledge-systems | DEEPEN | Parsing, retrieval, authorization, hybrid search, evaluation, provenance, freshness, deletion and prompt-injection resilience. |
| agent-orchestration-and-tooling | DEEPEN | Planning/execution, tool schemas, least privilege, state, resumability, idempotency, approvals and auditability. |
| ai-evaluation-and-observability | DEEPEN | Offline/online evaluations, datasets, statistical confidence, safety, traces, drift, regression and cost/latency monitoring. |
| documentation-engineering | DEEPEN | Architecture docs, API docs, decision records, runbooks, customer docs, docs-as-code, versioning and information architecture. |
| release-management | DEEPEN | Release strategy, artifact provenance, progressive delivery, compatibility, rollback, communication and post-release verification. |

## 5. Disposition of 12 additional candidate capabilities

The following are justified candidates for the next catalogue increment. They are not automatically mandatory for every project.

| Proposed Skill | Class | Why it needs an explicit workflow | Relationship / boundary |
|---|---|---|---|
| data-engineering | Core / conditional by data complexity | Production ingestion, transformation, orchestration, lineage, quality, lake/warehouse/lakehouse and data lifecycle. | Complements database engineering and analytics; does not own business metric definitions. |
| platform-engineering | Core / conditional by delivery scale | Developer platforms, paved roads, infrastructure as code, environment provisioning, deployment interfaces and platform product thinking. | Complements DevOps/SRE; does not override POL-19 execution constraints. |
| observability-engineering | Core / conditional by service criticality | Telemetry architecture, logs/metrics/traces/profiles, semantic conventions, SLO signals, dashboards and alert quality. | Complements SRE and incident management; avoids duplicated operational ownership. |
| software-test-automation | Core | Test architecture, automation frameworks, fixtures, contract/E2E/visual testing, flake control, test data and CI feedback. | Complements quality engineering; quality strategy remains in quality engineering. |
| localization-and-internationalization | Core when multilingual or multi-region | Locale-aware UI/content/data, RTL/LTR, Unicode, pluralization, date/number/currency, translation workflow and locale testing. | Complements frontend, UX, accessibility and content/SEO. |
| product-experimentation-and-optimization | Conditional | Experiment design, feature flags, A/B tests, causal caution, conversion optimization and guardrail metrics. | Complements product management, analytics and marketing; requires lawful/ethical experimentation. |
| ux-writing-and-content-design | Core for interaction-heavy products | Microcopy, labels, errors, empty states, onboarding, information scent, voice/tone and content accessibility. | Complements UX/UI and content SEO; product-interface content is its scope. |
| ml-engineering-and-mlops | Conditional for predictive/custom model products | Dataset/version governance, training/evaluation, deployment, drift, reproducibility, model registry and rollback. | Complements AI engineering and AI evaluation; not needed for simple third-party API usage. |
| software-supply-chain-assurance | Core | Dependency governance, SBOM, provenance, signing, build integrity, vulnerability intake and artifact verification. | Complements security engineering, DevOps and release management. |
| people-and-talent-operations | Company capability | Role design, hiring, onboarding, performance, learning, capacity and succession processes. | Does not make employment/legal decisions or replace qualified HR/legal advice. |
| vendor-and-procurement-management | Company capability | Vendor evaluation, due diligence, procurement, contract linkage, renewal, access offboarding and supplier risk. | Complements finance, legal, privacy and security; spending remains approval-gated. |
| governance-risk-and-compliance-operations | Company / enterprise delivery | Control inventory, evidence collection, customer security questionnaires, risk register, policy mapping and audit readiness. | Operational evidence only; no certification or legal-compliance claim without qualified assessment. |

### Conditional specializations to defer until recurring demand is demonstrated

- commerce-systems-engineering: catalog, pricing, cart, checkout, inventory, order lifecycle, payment orchestration, refunds, tax/shipping integration and fraud controls.
- multi-tenant-saas-engineering: tenant isolation, entitlement/billing models, provisioning, tenant-aware authorization, noisy-neighbor controls and enterprise administration.
- cloud-architecture-engineering: cloud landing zones, network architecture, workload placement, resilience and cloud governance where the company actually owns cloud architecture.
- Industry-specific engineering extensions (e.g. health, finance, industrial/IoT) only after an actual product/client need and qualified domain owner exist.

Do not create a Skill merely because a technology or framework is popular. A new Skill needs a distinct trigger, accountable owner, reusable workflow, outputs, quality gates, boundaries and test scenarios.

## 6. Skill Quality Contract

The current structural contract is necessary but insufficient. Every Skill must satisfy the following operational contract before it can be considered expert-depth.

1. **Identity and trigger:** precise name, when-to-use description, non-trigger examples and intended user/task.
2. **Scope and ownership:** what the Skill owns, what it explicitly does not own, accountable role and handoff boundaries.
3. **Prerequisites and inputs:** exact source records, permissions, environment, versions, assumptions and missing-input handling.
4. **Decision framework:** selection criteria, trade-offs, decision trees, thresholds and when to choose a simpler alternative.
5. **Executable workflow:** ordered phases with action, method, rationale, expected result and stop conditions—not vague advice.
6. **Artifacts:** named outputs, templates, schemas, checklists, code/test examples or decision records where they materially help.
7. **Quality gates:** observable acceptance criteria, measurement method, thresholds or a rule for defining project-specific thresholds.
8. **Failure modes:** common defects, anti-patterns, negative cases, recovery and escalation paths.
9. **Tools and automation:** tool categories, selection criteria, safe usage and verification; never hardcode a vendor unless the workflow truly depends on it.
10. **Security, privacy and safety:** threat/data boundaries, least privilege, secrets handling, sensitive data minimization and approval gates.
11. **Metrics and feedback:** leading/lagging indicators, baselines, measurement caveats and continuous-improvement loop.
12. **References:** authoritative primary sources with exact edition/version/status, applicability and last-verified date.
13. **Maintenance:** owner, review cadence, change triggers, compatibility notes and version history.
14. **Validation:** positive, boundary/negative, failure-recovery and quality-evidence scenarios appropriate to the Skill's risk.

### Skill maturity levels

| Level | Name | Minimum evidence |
|---|---|---|
| 0 | Missing | No usable capability or owner. |
| 1 | Documented | Scope, trigger, owner and basic method exist. |
| 2 | Operational | Repeatable workflow, artifacts, guardrails and acceptance criteria exist. |
| 3 | Evidence-backed | Specialist review, representative test scenarios, references and measurable outcomes exist. |
| 4 | Behaviorally verified | Supported-host discovery and task behavior pass positive, boundary and recovery tests on exact Skill version. |
| 5 | Continuously improved | Real project feedback, defect trends, periodic review and controlled updates demonstrate sustained improvement. |

A Skill's maturity level must be reported separately from project quality, regulatory compliance, host installation and release status.

## 7. Product quality model

Use ISO/IEC 25010:2023 as a quality-model reference for specifying and evaluating product quality characteristics. Tailor quality requirements to the product, users, risk and operating context; do not treat a model mapping as certification.

Every project must define measurable targets or explicit acceptance methods for applicable dimensions, including:
- functional suitability and correctness;
- performance and resource behavior;
- compatibility and interoperability;
- usability and user experience;
- reliability and recoverability;
- security and privacy;
- maintainability and evolvability;
- flexibility and portability;
- safety/accessibility and context-specific quality attributes.

Quality requirements must be designed before implementation, traced to tests/evidence and re-evaluated after material changes.

## 8. Company-wide quality expectations

The following are default expectations, tailored by project risk and capability profile:

- **Product:** validated user problem, clear value proposition, defined outcomes, coherent scope and measurable acceptance.
- **UX/UI:** research-backed flows, coherent information architecture, deliberate visual hierarchy, polished responsive layouts, complete component states, content clarity and design-to-code fidelity.
- **Accessibility:** target WCAG 2.2 level explicitly selected by the authorized project owner; automated and manual testing; no claim based on scanner output alone.
- **Engineering:** clear boundaries, typed/validated contracts, secure defaults, maintainable code, peer review and automated regression coverage.
- **Security:** threat model, authorization checks, dependency/supply-chain controls, vulnerability handling and risk-based verification.
- **Performance:** user-centric budgets and reproducible baselines; no optimization claim without before/after evidence.
- **Data:** integrity, lineage, retention, tenant isolation where relevant, migration safety and tested recovery.
- **Operations:** observable services, documented ownership, incident response, backup/restore evidence and rollback.
- **SEO/discoverability:** crawlable architecture, useful verified content, technical correctness, structured data accuracy and measurement.
- **AI:** task-level evaluation, safety boundaries, privacy, tool permissions, fallback, traceability and cost/latency controls.
- **Delivery:** traceability from request to requirements, issue, implementation, tests, release and customer acceptance.

"World-class" is not a blanket claim. It is an aspiration translated into explicit targets, evidence and continuous improvement for each product.

## 9. Governance and release boundaries

- This audit does not release, merge, install or adopt Skills.
- PR #42 remains Draft/open until its own required specialist and host-behavior gates are satisfied; the expansion work must not silently erase those gates.
- Issue #53 tracks independent specialist review and supported-host activation for all 50 current Skill versions, followed by fresh exact-snapshot owner approval. Issue #54 tracks capability/depth modernization and the per-file content audit.
- Exact PR head/base and CI status must be refreshed from GitHub before any status update. Historical SHA values remain historical.
- POL-19 requires GitHub-hosted standard runners for engineering CI; no local/self-hosted runner.
- No paid model/API calls, subscriptions or external spending without exact owner approval.
- Specialist financial, legal, privacy, security and compliance determinations remain outside autonomous Skill authority.

## 10. Review cadence

Review the catalogue at least quarterly and immediately after a material policy/standard revision, security incident, recurring product defect, host/runtime change, new product type/jurisdiction/data category, provider contract change or evidence that a Skill is ambiguous, incomplete, duplicated or routinely bypassed.

Record source version, reviewer, exact commit and next review date. Prefer small, traceable updates over unreviewed bulk rewrites.


## 11. Structural expert-depth gate — 2026-12-26

The central validator now requires every Skill to expose decision/method, quality gates, failure modes, tooling guidance, metrics and references/maintenance in addition to metadata, inputs, workflow, outputs and guardrails. Exact-head GitHub-hosted run #51970047002 passed on d24f82c6a67f0ccf2cbb83212e6333e2357273c3: 130 Markdown files, 50 Skills, 50 unique names, 0 structural errors. This is a minimum structural contract, not an expert review or proof that the content is complete, accurate or behaviorally effective. The 12 additions remain candidates pending approval and required specialist/host tests.


## 12. Latest exact-head structural evidence — 2026-12-26

GitHub-hosted Documentation Quality run #51970139211 (run 451) passed on exact PR #42 head 522a475f0cf8a823b5741b69f26d026b0ee62ddd: 130 Markdown files passed; 50 Skills discovered; 50 unique names; 0 structural errors. The validator checks required expert-depth section presence but does not judge substantive correctness or prove behavior. Specialist review, native-host activation and owner approval for the 12 additions remain open.


## 13. Latest exact-head confirmation — 2026-12-26

GitHub-hosted Documentation Quality run #51970245617 (run 452) passed on exact PR #42 head 3b0e8b1ad9898df2cfa3e394cfafe8869043493b: 130 Markdown files; 50 Skills; 50 unique names; 0 structural errors. The evidence covers structure and local documentation integrity only.


## 14. Baseline Skill version hygiene — 2026-12-26

All 38 original Skills were deepened under the new operational contract and received a PATCH version increment plus reviewed date 2026-12-26. The 12 new candidate Skills remain initial version 1.0.0. Exact-head GitHub-hosted run #51970614544 passed on 10f5754f55e441bf98494feb9dc5b755e5c79358: 130 Markdown files; 50 Skills; 50 unique; 0 structural errors. Version changes are not a release or approval.


## 15. Exact-head confirmation after version refresh — 2026-12-26

GitHub-hosted run #51970688040 (run 470) passed on exact PR #42 head a28dca55c2d1573aedb26c61603897d2a0f9983f: 130 Markdown files, 50 Skills, 50 unique names and 0 structural errors. All 38 baseline Skills have patch version increments and reviewed date 2026-12-26. The 12 new Skills remain candidates.


## 16. Approval-scope correction — 2026-12-26

The prior delegated owner approval is historical and applies only to exact source snapshot 0dd83ba18dd30004a7c432c6340d87f4210bd6b3. The 38 baseline Skills have since been substantively changed and PATCH-versioned, and 12 new Skills have been added. Therefore no current Skill version is covered by that approval. A fresh exact-snapshot owner approval is required after specialist and supported-host behavioral gates for all 50 current Skills.

Issue #53 now tracks these specialist and host gates for all 50 current versions. Exact PR #42 head ea292283fe0e4881d06123ef764a27957ff1e9ee passed GitHub-hosted run #51970998681 (run 473): 130 Markdown files; 50 Skills; 50 unique; 0 structural errors. This is structural validation only.


## 17. Exact-head validation after approval-scope correction — 2026-12-26

GitHub-hosted run #51971102611 (run 474) passed on exact PR #42 head 28f73fb9dff50abc06a7e70f7b75d68c14692408: 130 Markdown files, 50 Skills, 50 unique names, 0 structural errors. The current 50-Skill candidate remains unapproved; the prior approval applies only to exact historical snapshot 0dd83ba18dd30004a7c432c6340d87f4210bd6b3.


## 18. Latest current-candidate exact-head evidence — 2026-12-26

GitHub-hosted run #51971210503 (run 476) passed on exact PR #42 head 2c7cbead143cd26d999fd3bee9051cd14abb2b23: 130 Markdown files; 50 Skills; 50 unique names; 0 structural errors. The current 50-Skill candidate is not owner-approved. The historical approval in docs/26 applies only to source snapshot 0dd83ba18dd30004a7c432c6340d87f4210bd6b3. Issue #53 now requires specialist review and native-host activation for all 50 current versions.


## 19. Supply-chain reference status correction — 2026-12-26

The standards register now identifies SLSA v1.2 as Approved/current and v1.1 as Retired historical material. The software-supply-chain-assurance Skill now points to v1.2 and requires verification of actual attestations/platform support before any level claim. GitHub-hosted run #51971489559 (run 479) passed on exact head 289a41774455cd91fcf68c6e90575138c123157c: 130 Markdown files; 50 Skills; 50 unique; 0 structural errors.


## 20. Complete disposition map for the 50-Skill candidate — 2026-12-27

The 38 baseline capabilities and their retain/deepen/split/specialist-review decisions are listed in Section 4. The following 12 additions complete the disposition map for the current 50-Skill candidate. These are catalogue-design dispositions, not independent specialist approval, native-host test results or release authorization.

| Additional Skill | Disposition | Ownership boundary and acceptance focus |
|---|---|---|
| data-engineering | ADD / CONDITIONAL CORE | Distinct production data lifecycle from analytics engineering; lineage, orchestration, data contracts, quality, reliability and access governance. |
| platform-engineering | SPLIT / DEEPEN | Own internal developer platform, golden paths, infrastructure as code and self-service; coordinate rather than duplicate DevOps/SRE operations. |
| observability-engineering | SPLIT / DEEPEN | Own telemetry architecture, semantic conventions, SLO signals and alert quality; operational incident response remains with SRE/incident management. |
| software-test-automation | SPLIT / DEEPEN | Own automated test architecture, fixtures, contract/E2E/visual automation and feedback; quality governance and release acceptance remain with Quality Engineering. |
| localization-and-internationalization | ADD / CONDITIONAL SPECIALIZATION | Activate for multilingual/multi-region products; cover Unicode, CLDR, locale-aware formatting, RTL/LTR, accessibility and content expansion. |
| product-experimentation-and-optimization | ADD / CONDITIONAL SPECIALIZATION | Activate where experimentation is appropriate; require valid hypotheses, guardrails, sample/measurement integrity, privacy and rollback/stop criteria. |
| ux-writing-and-content-design | SPLIT / DEEPEN | Own interface language, content patterns and localization-ready microcopy; coordinate with UX/UI and content strategy without duplicating brand/content ownership. |
| ml-engineering-and-mlops | SPLIT / CONDITIONAL SPECIALIZATION | Own custom model/data lifecycle, reproducibility, evaluation, deployment and drift; ordinary third-party model/API integration remains in AI Engineering. |
| software-supply-chain-assurance | SPLIT / DEEPEN | Own dependency, SBOM, provenance and artifact integrity; coordinate with Security Engineering and Platform Engineering without claiming SLSA levels absent evidence. |
| people-and-talent-operations | ADD / COMPANY OPERATIONS | Support role design, hiring process, onboarding and capacity records; employment decisions and jurisdiction-specific employment advice remain with authorized humans/counsel. |
| vendor-and-procurement-management | ADD / COMPANY OPERATIONS | Own vendor lifecycle, due diligence, renewals and exit readiness; purchases, subscriptions, contracts, account creation and access grants require exact human approval. |
| governance-risk-and-compliance-operations | ADD / COMPANY OPERATIONS | Coordinate control mapping, risk registers and evidence; legal interpretation, audit opinions, certification and risk acceptance remain with qualified/authorized parties. |

### Current evidence boundary

The 50-file inventory and cross-document catalogue are structurally validated on exact PR #42 head `512fbec1a2e748cd4bf700e50513a9081de1681e` by GitHub-hosted run [#52123865434](https://github.com/telar-lab/engineering-system/actions/runs/52123865434). This does not constitute a full substantive review of every Skill. A per-file content-quality review, independent domain reviews, native-host activation, model-behavior evaluation and fresh exact-snapshot owner approval remain separate gates. No current Skill is represented as Released, Adopted or Behaviorally Verified.


The live PR head and latest exact-head CI are maintained in PR #42 and Issue #53. The SHA above is historical and must not be copied as the current head after a later documentation commit.


## 21. Interim substantive content findings — 2026-12-27

The first- and second-pass content review of all 50 Skill bodies and the per-Skill disposition matrix are recorded in [docs/38-company-skills-substantive-content-audit.md](38-company-skills-substantive-content-audit.md). It found and corrected duplicated section structures in `product-design-workflow` and `ux-ui-engineering`, a contradictory SLSA version reference in `software-supply-chain-assurance`, stale 38-Skill root/governance wording, missing validator duplicate-heading detection, repeated measurement guidance and several ownership-boundary ambiguities. The remaining content gates are authoritative-source verification, scenario-based cross-Skill routing/overlap tests and independent specialist review. This is not specialist approval or release authorization.


## Company Skills v2 — final controlled internal candidate checkpoint (2026-12-29)

This checkpoint supersedes earlier status statements in this document that describe the 50-Skill catalogue as awaiting Level C evaluation or fresh delegated-owner approval.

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

## Latest routing evidence addendum — 2026-12-29

The content/ownership refinements for performance, RAG and platform routing were behaviorally sampled on candidate source SHA `2bbd8ba9e1a5145f905649117953e0d5aea49ce2`. The Qwen3-1.7B Q8_0 bounded evaluation scored 14/16 (87.5%; threshold 70%); RTE-C06 now selects `rag-and-knowledge-systems`, while RTE-C02 and RTE-C08 remain mismatches. Level A and native OpenCode B1/B2 checks passed on that source. See [docs/39](39-cross-skill-routing-scenario-matrix.md) for the exact run/artifact and limitations. This does not constitute a full domain-depth review, specialist approval or production certification.

## Exact-head routing stability addendum — 2026-12-29

The exact-head rerun on `77fc3e0216ec5c2e6d366027a1034bdfebb2396c` passed structural and native-host checks; the bounded model routing score was 13/16 (81.25%). The preceding Skill-content snapshot scored 14/16, with RTE-C06 changing back to `software-architecture` on this rerun. This variance means the routing refinement is not yet demonstrated as stable. Three mismatches remain; see [docs/39](39-cross-skill-routing-scenario-matrix.md). This is not a full domain-depth review or specialist approval.
