# Company Engineering Skills Catalogue

**Proposed catalogue:** 38 Skills  
**Canonical source:** `telar-lab/engineering-system/skills/`  
**Governance:** [Company Skills Governance](../docs/17-skills-governance.md)  
**Architecture:** [Company Skills Architecture](../docs/32-company-skills-architecture.md)  
**Lifecycle & routing:** [Skills Lifecycle and Routing](../docs/33-skills-lifecycle-and-routing.md)  
**Validation & distribution:** [Skills Validation & Distribution](../docs/29-skills-validation-and-distribution.md)

This is the single canonical source for company-wide Skills. Project repositories may install/pin copies from an approved central release, but may not originate or silently fork shared Skills.

## Universal operating protocol
| Skill | Scope |
|---|---|
| [agent-operating-protocol](agent-operating-protocol/SKILL.md) | Mandatory documentation-first orientation, Skill selection, safe execution, evidence, approvals and API efficiency |

## Business, product and customer lifecycle
| Skill | Scope |
|---|---|
| [business-strategy-and-market-intelligence](business-strategy-and-market-intelligence/SKILL.md) | Strategy, market/competitor research, business models, pricing hypotheses and unit economics |
| [product-management](product-management/SKILL.md) | Product discovery, requirements, prioritization, roadmap and acceptance |
| [project-and-delivery-management](project-and-delivery-management/SKILL.md) | Project planning, milestones, dependencies, risk, status, change control and handoff |
| [finance-and-commercial-operations](finance-and-commercial-operations/SKILL.md) | Budgets, cash flow, project margin, invoicing, receivables and commercial reporting |
| [contract-and-legal-operations](contract-and-legal-operations/SKILL.md) | Contract lifecycle, obligation tracking, change orders and legal-review handoff |
| [requirements-and-systems-analysis](requirements-and-systems-analysis/SKILL.md) | Process analysis, domain rules, system requirements and traceability |
| [sales-and-crm](sales-and-crm/SKILL.md) | Lead lifecycle, CRM, pipeline, proposals and sales measurement |
| [marketing-and-growth](marketing-and-growth/SKILL.md) | Positioning, acquisition, campaigns and growth experiments |
| [content-strategy-and-seo](content-strategy-and-seo/SKILL.md) | Content planning, search intent, technical SEO and discoverability |
| [customer-success-and-support](customer-success-and-support/SKILL.md) | Onboarding, support, customer health, escalation and retention |

## Product experience and design
| Skill | Scope |
|---|---|
| [product-design-workflow](product-design-workflow/SKILL.md) | End-to-end discovery-to-design-to-code orchestration |
| [ux-ui-engineering](ux-ui-engineering/SKILL.md) | UX research synthesis, audits, IA, journeys, wireframes and handoff |
| [design-system-engineering](design-system-engineering/SKILL.md) | Product-specific tokens, typography, components, variants and RTL |
| [visual-design-qa](visual-design-qa/SKILL.md) | Evidence-based visual fidelity, responsive and interaction QA |

## Software, integration and data engineering
| Skill | Scope |
|---|---|
| [software-architecture](software-architecture/SKILL.md) | System boundaries, architecture decisions and technical trade-offs |
| [frontend-engineering](frontend-engineering/SKILL.md) | Frontend implementation, responsive behavior, accessibility and performance |
| [backend-engineering](backend-engineering/SKILL.md) | APIs, domain logic, authorization and backend reliability |
| [api-and-integration-engineering](api-and-integration-engineering/SKILL.md) | APIs, webhooks, payment/SMS/email and provider integrations |
| [database-engineering](database-engineering/SKILL.md) | Data models, migrations, integrity, retention, backup and recovery |
| [data-analytics-engineering](data-analytics-engineering/SKILL.md) | Event models, pipelines, metric definitions, reporting and data quality |
| [mobile-and-cross-platform-engineering](mobile-and-cross-platform-engineering/SKILL.md) | Native, hybrid, PWA and cross-platform mobile delivery when needed |

## Quality, security and platform operations
| Skill | Scope |
|---|---|
| [quality-engineering](quality-engineering/SKILL.md) | Risk-based verification, regression, testing and QA evidence |
| [accessibility-engineering](accessibility-engineering/SKILL.md) | Semantics, keyboard, assistive technology, contrast and inclusive interaction |
| [performance-engineering](performance-engineering/SKILL.md) | Measured application, API, database and capacity performance |
| [security-engineering](security-engineering/SKILL.md) | Threat modeling, authorization and supply-chain security |
| [privacy-and-data-governance](privacy-and-data-governance/SKILL.md) | Personal data inventory, privacy-by-design, retention and processor governance |
| [devops-sre](devops-sre/SKILL.md) | CI/CD, hosting, deployment, observability and operational readiness |
| [git-and-github-operations](git-and-github-operations/SKILL.md) | Git, branches, PRs, review, merge and API/CLI operations |
| [incident-management](incident-management/SKILL.md) | Incident response, stabilization, restoration and postmortems |
| [backup-and-disaster-recovery](backup-and-disaster-recovery/SKILL.md) | Backup, restore drills, RPO/RTO and recovery evidence |
| [cost-and-resource-optimization](cost-and-resource-optimization/SKILL.md) | Infrastructure, API, CI, model and resource cost measurement |

## AI and knowledge systems
| Skill | Scope |
|---|---|
| [ai-engineering](ai-engineering/SKILL.md) | Model/provider selection, AI features, data/tool boundaries and safety |
| [rag-and-knowledge-systems](rag-and-knowledge-systems/SKILL.md) | Ingestion, retrieval, citations, permissions and grounded answers |
| [agent-orchestration-and-tooling](agent-orchestration-and-tooling/SKILL.md) | Multi-agent workflows, tool calling, MCP, state and approval controls |
| [ai-evaluation-and-observability](ai-evaluation-and-observability/SKILL.md) | Evaluation datasets, quality/safety benchmarks, traces and regression monitoring |

## Knowledge and delivery
| Skill | Scope |
|---|---|
| [documentation-engineering](documentation-engineering/SKILL.md) | Source of truth, technical documentation, decisions, evidence and handoff |
| [release-management](release-management/SKILL.md) | Release readiness, approval, rollout, rollback and handoff |

## Usage and status
Load `agent-operating-protocol` first for material work, then select only the primary Skill and specialists required by the task. Use the routing guide to avoid redundant instructions.

A Skill's presence in this repository does not mean it is approved, released, installed, discovered or behaviorally verified in a particular host. Consult the governance lifecycle and record the exact release/commit and host evidence before claiming adoption or activation.
