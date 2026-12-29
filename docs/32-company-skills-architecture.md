# Company Skills Architecture

**Version:** 1.1.0  
**Status:** Approved architecture v1.0.2 under delegated owner authority; release and project adoption remain pending  
**Prepared:** 2026-12-19  
**Owner:** Company Engineering System Owner  
**Canonical implementation:** `skills/`  
**Applies to:** All current and future Telar Otagh Lab functions, products and delivery projects.

## 1. Purpose and design principles

The Company Skills Library is the reusable execution layer between company policy/standards and day-to-day human or agent work. It should make the right specialist method discoverable and executable without creating a monolithic instruction, duplicating standards or granting new authority.

Principles:
1. **Policy first:** Policies, contracts, project instructions and human approvals outrank Skills. A Skill never grants permission.
2. **One canonical source:** Shared Skills are maintained only in this repository. Project copies are pinned installations, not forks.
3. **Focused scope:** One Skill owns one coherent capability. Orchestrators sequence specialist Skills; they do not duplicate their detailed workflows.
4. **Progressive disclosure:** Keep `SKILL.md` actionable and concise; move deep reference material, templates and scripts into supporting files only when they add value.
5. **Evidence over assertion:** Inputs, outputs, completion criteria, stop conditions and evidence are explicit.
6. **Project tailoring:** The process is shared; brand, stack, architecture, providers, customer commitments and project constraints remain project-specific.
7. **Host portability:** A GitHub file is not automatically installed or activated in every assistant/agent host.
8. **Risk-based adoption:** Load only Skills needed for the task and its actual risk/dependencies.

## 2. Architecture layers

### Layer A — Universal operating protocol
- `agent-operating-protocol`: mandatory orientation, source-of-truth lookup, Skill selection, safe autonomous execution, evidence, approvals and API efficiency.

### Layer B — Business and product capabilities
- `business-strategy-and-market-intelligence`
- `product-management`
- `project-and-delivery-management`
- `finance-and-commercial-operations`
- `contract-and-legal-operations`
- `requirements-and-systems-analysis`
- `sales-and-crm`
- `marketing-and-growth`
- `content-strategy-and-seo`
- `customer-success-and-support`

### Layer C — Product experience and design
- `product-design-workflow` (orchestrator)
- `ux-ui-engineering`
- `design-system-engineering`
- `visual-design-qa`

### Layer D — Software and data engineering
- `software-architecture`
- `frontend-engineering`
- `backend-engineering`
- `api-and-integration-engineering`
- `database-engineering`
- `data-analytics-engineering`
- `mobile-and-cross-platform-engineering` (optional capability when a project has a mobile/native/PWA requirement)

### Layer E — Quality, security and platform operations
- `quality-engineering`
- `accessibility-engineering`
- `performance-engineering`
- `security-engineering`
- `privacy-and-data-governance`
- `devops-sre`
- `git-and-github-operations`
- `incident-management`
- `backup-and-disaster-recovery`
- `cost-and-resource-optimization`

### Layer F — AI and knowledge systems
- `ai-engineering`
- `rag-and-knowledge-systems`
- `agent-orchestration-and-tooling`
- `ai-evaluation-and-observability`

### Layer G — Knowledge and delivery
- `documentation-engineering`
- `release-management`

The catalogue intentionally does not create separate Skills for every technology, framework, provider or feature. Those belong in project profiles, references, examples or narrowly scoped supporting material unless a genuinely independent workflow emerges.

## 3. Capability coverage

| Lifecycle / business capability | Primary Skill(s) | Typical supporting Skills |
|---|---|---|
| Company strategy, market, competition, pricing hypotheses | business-strategy-and-market-intelligence | product-management, cost-and-resource-optimization |
| Offer, product discovery, roadmap, prioritization | product-management | business-strategy-and-market-intelligence, requirements-and-systems-analysis |
| Project planning, client delivery and handoff | project-and-delivery-management | product-management, sales-and-crm, documentation-engineering, release-management |
| Budget, cash flow, invoicing and project margin | finance-and-commercial-operations | business-strategy-and-market-intelligence, project-and-delivery-management |
| Contract obligations, changes and renewal tracking | contract-and-legal-operations | sales-and-crm, project-and-delivery-management, release-management |
| Lead acquisition and sales operations | marketing-and-growth, sales-and-crm | content-strategy-and-seo, customer-success-and-support |
| Content, organic search and discoverability | content-strategy-and-seo | marketing-and-growth, product-management |
| Customer onboarding, support and retention | customer-success-and-support | sales-and-crm, incident-management |
| Requirements and process/system analysis | requirements-and-systems-analysis | product-management, software-architecture |
| UX discovery through design-to-code | product-design-workflow | ux-ui-engineering, design-system-engineering, frontend-engineering, quality-engineering, visual-design-qa |
| Architecture and technical decisions | software-architecture | security-engineering, performance-engineering, devops-sre |
| Frontend/web implementation | frontend-engineering | accessibility-engineering, performance-engineering, quality-engineering |
| Backend/domain/API implementation | backend-engineering | api-and-integration-engineering, database-engineering, security-engineering |
| Data model and migrations | database-engineering | backend-engineering, backup-and-disaster-recovery |
| Reporting, events and analytics | data-analytics-engineering | database-engineering, product-management |
| Mobile/native/PWA | mobile-and-cross-platform-engineering | frontend-engineering, backend-engineering, accessibility-engineering |
| Testing and acceptance | quality-engineering | accessibility-engineering, performance-engineering, visual-design-qa |
| Security engineering and threat controls | security-engineering | api-and-integration-engineering, ai-engineering |
| Personal data inventory, retention and privacy-by-design | privacy-and-data-governance | security-engineering, database-engineering, ai-engineering |
| CI/CD, hosting and reliability | devops-sre | git-and-github-operations, backup-and-disaster-recovery, cost-and-resource-optimization |
| Git, branches, PRs and merge operations | git-and-github-operations | agent-operating-protocol, quality-engineering |
| Incident response and recovery | incident-management | security-engineering, devops-sre, backup-and-disaster-recovery |
| Backup and disaster recovery | backup-and-disaster-recovery | database-engineering, devops-sre |
| Infrastructure/API/AI/CI spend | cost-and-resource-optimization | devops-sre, ai-engineering |
| AI feature and model selection | ai-engineering | ai-evaluation-and-observability, security-engineering |
| Knowledge retrieval and grounded answers | rag-and-knowledge-systems | ai-engineering, security-engineering, data-analytics-engineering |
| Multi-agent and tool workflow | agent-orchestration-and-tooling | ai-engineering, security-engineering, ai-evaluation-and-observability |
| AI quality and operational traces | ai-evaluation-and-observability | ai-engineering, quality-engineering |
| Documentation, handoff and decisions | documentation-engineering | agent-operating-protocol, software-architecture |
| Release readiness and controlled rollout | release-management | quality-engineering, security-engineering, devops-sre |

## 4. Mandatory Skill contract

Every Skill must contain:
- Valid YAML frontmatter: stable `name`, trigger-oriented `description`, SemVer `version`, accountable role `owner`, ISO `reviewed` date and relevant `standards`.
- Purpose and scope, including explicit non-ownership boundaries.
- Required inputs, prerequisites, source-of-truth and permission assumptions.
- Decision framework, trade-offs and when to choose a simpler alternative.
- Ordered, actionable workflow with expected results and stop conditions.
- Named artifacts, outputs and observable completion criteria.
- Measurable quality gates and failure/recovery handling.
- Tool/automation selection guidance, safe usage and verification.
- Security, privacy, data handling and human-authority boundaries.
- Metrics, references with exact edition/status, maintenance triggers and test scenarios.
- Named dependencies and routing sequence where it orchestrates or depends on other Skills.
- Version/change history in the central catalogue release record.

The full Skill Quality Contract and maturity model are maintained in docs/35-company-skills-capability-and-depth-audit.md.

Skills must not embed secrets, customer-specific confidential data, unverified provider instructions or claims of universal host activation.

## 5. Selection and execution model

1. Load `agent-operating-protocol` for every material task.
2. Identify the task's lifecycle stage, expected artifact, project capability profile and risk class.
3. Select one primary Skill; add only necessary specialist Skills and explicit dependencies.
4. For multi-stage work, use the relevant orchestrator (currently `product-design-workflow`) and keep specialist execution in focused Skills.
5. Use project profile and repository standards to tailor tools, stack and acceptance.
6. Record any missing Skill/host capability as a limitation; do not invent an invoked specialist.
7. Do not load every Skill by default. Unused catalogue entries remain discoverable but inactive.

## 6. Deliberate boundaries and non-goals

- This library is not a substitute for company policies, project profiles, contracts, qualified professional advice or human decision rights.
- It does not assert ISO/IEC, SOC 2, PCI DSS, GDPR or other legal/certification compliance.
- It does not define one shared stack, visual identity, provider or deployment topology.
- It does not authorize Production, payments, customer communications, public publication, spending, access changes, data deletion or risk acceptance.
- Legal, tax, accounting, investment and regulated advice remain outside autonomous Skill authority and require qualified human review.
- Skills do not replace product-specific runbooks, API documentation, provider manuals or code-level source of truth.

## 7. Extension and retirement criteria

Add a new Skill only when the capability has a distinct trigger, workflow, accountable owner, output and quality/authority boundary that cannot be maintained clearly within an existing Skill. Otherwise extend the existing Skill or add a reference.

Retire or merge Skills when triggers overlap materially, no independent owner/workflow exists, the capability is obsolete or maintenance cost exceeds value. Preserve redirects/migration notes and update routing/tests before removal.

## 8. Expanded capability architecture

The expanded candidate catalogue distinguishes universal company functions from core engineering capabilities and conditional specializations. The following 12 Skills have been added to the 38-Skill baseline as unapproved candidates:

### Data, platform and engineering assurance
- data-engineering
- platform-engineering
- observability-engineering
- software-test-automation
- software-supply-chain-assurance

### Product experience and growth
- localization-and-internationalization
- product-experimentation-and-optimization
- ux-writing-and-content-design

### AI/ML engineering
- ml-engineering-and-mlops

### Company operations and governance
- people-and-talent-operations
- vendor-and-procurement-management
- governance-risk-and-compliance-operations

The conditional specializations commerce-systems-engineering, multi-tenant-saas-engineering and cloud-architecture-engineering remain deferred until recurring demand, a distinct owner/workflow and testable acceptance criteria justify them. Industry-specific extensions require a real project need and qualified domain owner.

The full disposition of all 38 baseline Skills, proposed additions, depth contract and quality expectations are defined in docs/35-company-skills-capability-and-depth-audit.md. External source editions/status are recorded in docs/36-engineering-standards-reference-register.md.

## 9. Historical 38-Skill governance status

The original 38-Skill architecture is approved under delegated Company Owner authority for controlled central instruction use at exact source snapshot `0dd83ba18dd30004a7c432c6340d87f4210bd6b3`. PR #42 remains open/Draft and unmerged; therefore the architecture is not yet part of `main`, released, installed or adopted by any project/host. Exact-head GitHub-hosted structural and cross-document validation passed on PR head `75378819ad091dd6e66ea109a0e8d11599a3bb19` (run #51962491431). Independent specialist review and supported-host behavioral tests remain pending. These states must not be conflated.


## 10. Expanded catalogue approval boundary

The prior delegated approval applies only to exact historical 38-Skill source snapshot 0dd83ba18dd30004a7c432c6340d87f4210bd6b3. The 38 baseline Skills have since been substantively changed and PATCH-versioned, and 12 new Skills have been added; therefore the current 50-Skill candidate has no owner approval yet. All current versions require applicable review, validation and fresh exact-snapshot owner approval before release. Catalogue growth does not itself imply increased maturity.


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
