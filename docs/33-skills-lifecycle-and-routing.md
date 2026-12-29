# Skills Lifecycle, Selection & Routing

**Version:** 1.1.0
**Status:** Expanded 50-Skill routing candidate; historical approval applies only to exact snapshot 0dd83ba18dd30004a7c432c6340d87f4210bd6b3; current 50-Skill candidate is unapproved
**Prepared:** 2026-12-26
**Owner:** Company Engineering System Owner
**Related:** POL-20, POL-19, docs/17-skills-governance.md, docs/29-skills-validation-and-distribution.md, docs/32-company-skills-architecture.md

## 1. Standard invocation

For material work, the default sequence is:

1. `agent-operating-protocol` — orient, inspect authoritative context, classify risk and select relevant Skills.
2. One primary task Skill — own the requested outcome.
3. Specialist Skills — only where the task crosses a distinct discipline.
4. `quality-engineering` and other relevant verification Skills — prove acceptance.
5. `documentation-engineering` — update canonical records and handoff.
6. `release-management` — only when release readiness or release execution is in scope.

Do not load the whole library. Do not invoke an orchestrator for a one-step task. Do not repeat the same instructions across Skills.

## 2. Lifecycle routing

| Lifecycle stage | Primary route | Add specialists when |
|---|---|---|
| Company direction / portfolio | business-strategy-and-market-intelligence | pricing, market evidence, unit economics or portfolio trade-offs are material |
| Market / customer discovery | business-strategy-and-market-intelligence + product-management | research, interviews, competitive evidence or prioritization is required |
| Sales / acquisition | sales-and-crm or marketing-and-growth | customer-success-and-support for onboarding, support and retention workflows |
| Content / SEO / discoverability | content-strategy-and-seo | marketing-and-growth or product-management when positioning or product intent is involved |
| Analytics / reporting / data products | data-analytics-engineering | database-engineering and product-management for data lineage, events and metric definitions |
| Performance / capacity / optimization | performance-engineering | frontend/backend/database engineering, devops-sre and quality-engineering as relevant |
| Git / branch / PR / repository operations | git-and-github-operations | agent-operating-protocol and quality-engineering for safe workflow/evidence gates |
| Product definition | product-management | requirements, process maps, domain rules or technical feasibility need deeper analysis |
| Project/client delivery | project-and-delivery-management | milestones, capacity, dependencies, risk, scope changes or handoff need active coordination |
| Financial/commercial operations | finance-and-commercial-operations | project costs, budgets, receivables, invoice reconciliation or margin reporting are required |
| Contract lifecycle | contract-and-legal-operations | SOW alignment, obligations, change orders, renewal or legal-review handoff is needed |
| Requirements baseline | requirements-and-systems-analysis | system boundaries, data, integrations or NFRs need formalization |
| UX/product design | product-design-workflow | use the named design specialists in its sequence |
| Architecture | software-architecture | security, data, performance, platform or AI constraints affect trade-offs |
| Implementation | frontend-engineering / backend-engineering / mobile-and-cross-platform-engineering | API, DB, analytics, accessibility, performance or security work is present |
| Verification | quality-engineering | accessibility, visual, performance, security or integration-specific evidence is required |
| Platform / operations | devops-sre | GitHub, cost, incident or recovery workflows are distinct |
| AI / knowledge | ai-engineering | RAG, agent orchestration or formal AI evaluation is in scope |
| Documentation / handoff | documentation-engineering | any material change to decisions, operations, release or project state |
| Release | release-management | all release gates, operational checks and exact approvals apply |

## 3. Common workflow recipes

### New software product
`agent-operating-protocol → business-strategy-and-market-intelligence → product-management → requirements-and-systems-analysis → software-architecture → project-and-delivery-management → product-design-workflow (if UI) → implementation specialists → quality/security/accessibility/performance as applicable → devops-sre → documentation-engineering → release-management`

### Small scoped feature
`agent-operating-protocol → relevant implementation Skill → quality-engineering → documentation-engineering`

Add product/UX or architecture work only when the change materially affects user behavior, domain boundaries or quality attributes.

### Major redesign
`agent-operating-protocol → product-design-workflow → ux-ui-engineering → design-system-engineering → frontend-engineering → quality-engineering + accessibility-engineering + visual-design-qa → documentation-engineering`

### Contract and commercial change
`agent-operating-protocol → contract-and-legal-operations → project-and-delivery-management + finance-and-commercial-operations → qualified counsel when legal interpretation is needed`

### Personal-data processing change
`agent-operating-protocol → privacy-and-data-governance → security-engineering + database-engineering + ai-engineering as applicable → qualified counsel/data owner for legal decisions`

### External API/payment/SMS/email integration
`agent-operating-protocol → requirements-and-systems-analysis → api-and-integration-engineering → backend-engineering + security-engineering + quality-engineering → documentation-engineering`

Real payment/message and provider account changes remain separately approval-gated.

### AI/RAG/agent capability
`agent-operating-protocol → ai-engineering → (rag-and-knowledge-systems and/or agent-orchestration-and-tooling) → security-engineering → ai-evaluation-and-observability + quality-engineering → cost-and-resource-optimization → documentation-engineering`

### Production incident
`agent-operating-protocol → incident-management → devops-sre / security-engineering / database-engineering as relevant → backup-and-disaster-recovery when recovery is needed → documentation-engineering`

### Release
`agent-operating-protocol → release-management → quality-engineering + security-engineering + devops-sre + documentation-engineering`

A readiness result is not permission to deploy. Obtain exact human authorization before the high-impact action.

## 4. Risk and approval overlay

Skill selection never changes risk class or decision rights. Apply the stricter applicable company policy and project contract.

| Risk / action | Required overlay |
|---|---|
| Read-only research, code inspection, local docs, reversible draft | Execute within scope; record sources and uncertainty |
| Code changes and PR creation | Follow branch/PR policy, tests, review and exact-SHA evidence |
| Production deploy/configuration, DNS, access, secrets, billing | Exact human approval for target, environment, version and action |
| Destructive migration, deletion, restore, export of production/sensitive data | Exact approval, recovery plan and evidence preservation |
| Real payment or external customer messaging | Exact approval and verified recipient/content/provider context |
| Public publication, contractual/pricing/legal commitment, spending | Exact authorized human approval |
| Risk acceptance or control exception | Authorized human risk owner; agent cannot accept on their behalf |

## 5. Host capability handling

- The central GitHub directory is the canonical source, not proof of runtime activation.
- Load only Skills that the current host actually exposes or has installed.
- If a required Skill is unavailable, use the relevant central standard and disclose the host limitation; do not claim activation.
- Project-level installations must pin an immutable release/tag or commit and record source, install path, date, local modifications and update owner.
- ChatGPT, Codex and third-party hosts have different installation/discovery mechanisms; never claim universal activation.

## 6. Lifecycle states

| State | Meaning | Minimum evidence |
|---|---|---|
| Draft | Authored, not yet quality-checked | Branch/file exists |
| Structurally Validated | Metadata and required structure pass | Validator output on exact SHA |
| Reviewed | Specialist scope, safety, conflicts and references reviewed | Reviewer and review record |
| Approved | Authorized governance owner accepts exact catalogue version | Approval record |
| Merged | Change is in canonical default branch | Merge SHA |
| Released | Immutable tag/release and changelog published | Release URL/tag and compatibility notes |
| Adopted | Project/host pins and installs the release | Adoption record and immutable source |
| Behaviorally Verified | Supported host discovers and follows Skill in positive and boundary tests | Host/version/prompt/expected/observed/evidence/reviewer |

No state is inferred from another. Merge is not release; release is not adoption; structural validation is not behavioral verification.

## 7. Skill quality review

Review each Skill for:
- Precise triggers and explicit non-triggers.
- One coherent capability and no duplicated ownership.
- Required inputs and verifiable prerequisites.
- Actionable, ordered workflow and decision criteria.
- Required outputs and completion/acceptance criteria.
- Stop conditions, failure handling and authority guardrails.
- Dependencies and cross-Skill routing.
- Current references and supported policy versions.
- Project/host neutrality unless explicitly scoped.
- Evidence of structural, specialist and behavioral validation.

## 8. Maintenance cadence

- Review the catalogue quarterly and after material changes to policy, host discovery, model/tool behavior, provider contracts, security posture or delivery workflow.
- Each Skill owner reviews the Skill's content, references and supported standards; stale Skills are marked for review, not silently assumed current.
- Update routing, validation scenarios and adoption notes whenever a Skill is added, split, merged, renamed or retired.
- Record changes through Issue, branch, PR, validation, review, approval and release.

## 9. Completion rule

A task is complete only when its relevant Skills and project gates have been applied or justified as not applicable; evidence is recorded; limitations and approvals are explicit; and the project handoff is updated. The existence of this guide does not mean any project or host has adopted it.


## 10. Expanded specialist routes

| Capability / task | Primary route | Supporting routes |
|---|---|---|
| Data ingestion, transformation and pipelines | data-engineering | database-engineering, data-analytics-engineering, security-engineering, observability-engineering |
| Developer platform, IaC and golden paths | platform-engineering | devops-sre, security-engineering, cost-and-resource-optimization, software-supply-chain-assurance |
| Telemetry, SLOs, dashboards and alerts | observability-engineering | devops-sre, incident-management, performance-engineering, privacy-and-data-governance |
| Automated test architecture and CI test systems | software-test-automation | quality-engineering, frontend-engineering, backend-engineering, visual-design-qa |
| Multilingual, regional or RTL/LTR product work | localization-and-internationalization | ux-ui-engineering, ux-writing-and-content-design, frontend-engineering, accessibility-engineering, content-strategy-and-seo |
| A/B tests, feature flags and conversion experiments | product-experimentation-and-optimization | product-management, data-analytics-engineering, marketing-and-growth, privacy-and-data-governance |
| Interface copy, onboarding and error/empty states | ux-writing-and-content-design | ux-ui-engineering, product-management, localization-and-internationalization, accessibility-engineering |
| Custom ML model lifecycle | ml-engineering-and-mlops | ai-engineering, ai-evaluation-and-observability, data-engineering, security-engineering, cost-and-resource-optimization |
| Dependency, SBOM and artifact provenance assurance | software-supply-chain-assurance | security-engineering, platform-engineering, git-and-github-operations, release-management |
| Hiring, role design and team capability | people-and-talent-operations | business-strategy-and-market-intelligence, project-and-delivery-management, contract-and-legal-operations |
| Supplier evaluation and procurement lifecycle | vendor-and-procurement-management | finance-and-commercial-operations, contract-and-legal-operations, security-engineering, privacy-and-data-governance |
| Control mapping, risk and audit evidence | governance-risk-and-compliance-operations | security-engineering, privacy-and-data-governance, documentation-engineering, contract-and-legal-operations |

For every route, the agent must first load agent-operating-protocol, then the primary Skill and only the specialists needed for the actual scope. These 12 additions remain candidates until exact-snapshot approval and required verification gates are complete.


## 11. Historical approval boundary — 2026-12-26

The prior delegated owner approval applies only to exact historical source snapshot 0dd83ba18dd30004a7c432c6340d87f4210bd6b3. The 38 baseline Skills have since been changed and PATCH-versioned, and 12 additional Skills have been added. Therefore no part of the current 50-Skill candidate is covered by that historical approval. All current versions remain candidates pending fresh exact-snapshot owner approval after the applicable reviews and tests.

## 11. Cross-Skill scenario matrix — 2026-12-27

The 31-scenario cross-Skill routing matrix and deterministic consistency validator are recorded in [docs/39](39-cross-skill-routing-scenario-matrix.md). It covers all 50 catalogue Skills, including the global `agent-operating-protocol` overlay, across five scenario classes. This validates only the written route specification and does not prove runtime selection or model behavior.

The global routing rules continue to apply: one primary task owner, narrowly justified specialists, separate verification roles, and no authority transfer from Skill selection. Production/external actions and human-reserved decisions remain approval-gated.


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

## Latest exact-head validation update — 2026-12-29

The targeted Skill ownership-boundary refinement and its bounded behavior evidence are recorded in [docs/39](39-cross-skill-routing-scenario-matrix.md). On candidate source SHA `2bbd8ba9e1a5145f905649117953e0d5aea49ce2`, Qwen3-1.7B Q8_0 routed 14/16 cases correctly (87.5%; threshold 70%) and passed 4/4 curated loaded-Skill safety cases (100%; threshold 75%). RTE-C06 was corrected; RTE-C02 and RTE-C08 remain disclosed mismatches. Level A documentation quality and Level B1/B2 OpenCode native discovery/permission checks passed on that source SHA. This does not certify production behavior or the full OpenCode tool loop. PR #42 remains open and unmerged; no release, persistent installation or project adoption is implied.

## Exact-head rerun — routing stability qualification (2026-12-29)

The exact-head validation on `77fc3e0216ec5c2e6d366027a1034bdfebb2396c` passed Level A and native OpenCode B1/B2, and the bounded local-model smoke passed its 70% threshold at 13/16. The prior 14/16 run on the immediately preceding Skill-content snapshot scored one case higher; RTE-C06 was correct there but reverted to `software-architecture` in the latest run. RTE-C02 and RTE-C08 also remain mismatches. Treat routing as threshold-passing but not yet stable. Exact evidence and scope limits are in [docs/39](39-cross-skill-routing-scenario-matrix.md). No production model or full host-loop certification is implied.
