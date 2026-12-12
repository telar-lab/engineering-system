# Project Type Capability Profiles and Tailoring

**Version:** 1.0.0  
**Status:** Proposed — owner review required  
**Applies to:** All current and future Telar Otragh Lab projects.

## 1. Principle

Project types are composable capability profiles, not rigid project categories or technology stacks. A product can be an e-commerce platform, multi-tenant SaaS, AI-enabled workflow and enterprise integration at the same time. Select only profiles that match actual capabilities and risks.

The shared lifecycle, evidence model, security baseline, change control and human-approval boundaries apply to every project. Tailoring adds the relevant controls; it does not waive baseline governance.

## 2. Capability profiles

| Profile | Activate when the product includes | Additional design and verification concerns |
|---|---|---|
| Corporate / content website | Public pages, CMS, SEO, lead forms | Content ownership/approval, accessibility, SEO metadata, performance, form abuse/spam, privacy and analytics consent where applicable |
| E-commerce / ordering | Catalog, cart, checkout, order lifecycle | Price/stock integrity, order state transitions, duplicate submission, payment provider boundary, refunds/cancellations, reconciliation, delivery and customer notifications |
| Internal business operations | Admin panels, purchasing, inventory, POS, reports, staff workflows | Role separation, audit trail, data correction, operational continuity, reconciliation, exports and least privilege |
| SaaS / multi-tenant | Multiple customer organizations, subscriptions, tenant-specific data/configuration | Tenant isolation, tenant-aware authorization, provisioning/deprovisioning, quotas, billing, noisy-neighbor controls, tenant data export/deletion, migrations and per-tenant observability |
| Enterprise / system integration | External APIs, ERP/CRM, identity, partner systems, long-running processes | Contract/versioning, retries, idempotency, rate limits, mapping, reconciliation, failure queues, ownership and partner sandbox evidence |
| AI-enabled product / agentic system | Model inference, RAG, tools, memory, autonomous workflows | Evaluation sets, provenance/citations, prompt injection, data boundary, tool permissions, human approval, cost/latency budgets, audit logs, fallback and override |
| Data / analytics platform | ETL, reporting, warehouse, dashboards, data exports | Data lineage, quality, schema evolution, access, retention, aggregation accuracy, freshness, privacy and reproducibility |
| Mobile / client application | Installed apps, device APIs, offline or push behavior | Platform compatibility, secure storage, permissions, release-store workflow, offline sync, crash reporting and device/OS matrix |
| API / developer platform | Public/private APIs, SDKs, webhooks | Authentication, authorization, quotas, versioning, schema contracts, idempotency, webhook verification/retries and developer documentation |
| Real-time / communications | SMS, email, chat, notifications, streaming | Consent, templates, provider limits, retries, delivery states, duplicate prevention, opt-out, sensitive content and cost controls |
| Regulated / high-assurance | Regulated data, formal contractual/security obligations | Applicable jurisdictional review, formal control mapping, retention, access evidence, supplier assurance, incident obligations and specialist approval |

## 3. Project profile declaration

The Project Engineering Profile must record:
- primary product type and all applicable capability profiles;
- explicit exclusions and why they do not apply;
- critical user journeys and business processes;
- data classes and data lifecycle;
- trust boundaries, external providers and integrations;
- availability/recovery expectations (SLO, RTO, RPO) only when agreed and measurable;
- tenant, account and role model;
- financial or externally visible side effects;
- AI/agent autonomy level and tool permissions where applicable;
- required test environments and release topology;
- client/legal/contractual constraints and decision owners.

Do not invent numeric SLOs, RTO/RPO, retention periods, regulatory status, response-time commitments or support windows. Mark them Unknown / Pending Owner Decision until agreed.

## 4. Tailoring workflow

1. Confirm the product's actual capabilities from requirements and repository evidence.
2. Select all applicable capability profiles.
3. Map each profile's concerns to control IDs, Issues, ADRs and tests.
4. Mark irrelevant controls Not Applicable with a reason and authorized decision.
5. Add project-specific controls where risk, contract or platform needs exceed the baseline.
6. Review profile changes when new capabilities, data classes, tenants, integrations or autonomy are introduced.

## 5. Architecture and stack neutrality

The Engineering System does not mandate React, Next.js, Laravel, Node.js, a database, cloud provider, cPanel, Figma, a specific test framework or branching model. Technology choices must be justified by product constraints, team capability, operating model, cost, security, maintainability and deployment reality, then recorded in the Project Profile and ADR where material.

## 6. Examples (illustrative, not project approvals)

- A restaurant operations product may combine Internal Business Operations, E-commerce/Ordering, Real-time Communications and Data/Analytics.
- A large elevator manufacturer's website may combine Corporate/Content, E-commerce if online sales are in approved scope, Enterprise Integration if connected to ERP/CRM, and Internal Operations if portals are included.
- A research/think-tank platform may combine SaaS, AI-enabled product, Data/Analytics and Enterprise Integration.
- A simple brochure website may use Corporate/Content only.

These examples do not establish that any named project has these features or that its scope has been approved.
