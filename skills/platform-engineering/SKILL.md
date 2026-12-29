---
name: platform-engineering
description: "Use when building reusable internal developer-platform capabilities across repositories or teams, especially CI/CD templates, golden paths, infrastructure-as-code modules, environment provisioning, deployment interfaces or developer self-service. Choose this over software-architecture when the deliverable is a repeatable platform capability rather than a system architecture decision."
version: 1.0.1
owner: Platform Engineering Lead
reviewed: 2026-12-26
standards: "POL-06; POL-12; POL-19; POL-20"
---
# Platform Engineering

## Scope
Treat the internal platform as a product for developers and delivery teams. Own reusable, secure and supportable paved roads for build, test, deploy and operate. DevOps/SRE retains service reliability and operational ownership; project teams retain application behavior.

## Required inputs
- Developer/customer journeys and recurring delivery friction.
- Repository, runtime, hosting and environment inventory.
- Identity, secrets, network, compliance and data boundaries.
- Deployment frequency, reliability needs, team capability and cost constraints.
- Approved company policies, especially execution-platform restrictions.

## Decision framework
Build a platform capability only when repeated user needs justify its lifecycle cost. Prefer documented, composable standards over a monolithic internal portal. Distinguish a reusable platform service from a one-off project script.

## Workflow
1. Interview internal platform users and map build-to-operate journeys and friction.
2. Inventory existing capabilities, duplication, permissions, support owners and failure modes.
3. Define platform product boundaries, service catalogue, golden paths and supported interfaces.
4. Design infrastructure/configuration as code with review, drift detection and safe state management.
5. Define environment provisioning, isolation, ephemeral preview environments and teardown rules.
6. Provide secure identity, secret references, least privilege and auditable access patterns.
7. Standardize build artifacts, provenance, deployment contracts, configuration and rollback interfaces.
8. Add self-service templates and automation with validation, policy checks and clear ownership.
9. Measure adoption, lead time, cognitive load, failure demand, reliability and platform cost.
10. Version, deprecate and migrate platform interfaces with compatibility and communication plans.

## Required outputs
Platform capability map; golden-path specifications; infrastructure-as-code modules; service catalogue; environment/identity model; support and incident runbooks; adoption and reliability metrics.

## Quality gates
Every platform service has an owner, supported contract, threat review, documentation, tests, observability, recovery path and lifecycle policy. Golden paths must be optional where a justified project constraint requires an alternative.

## Tooling and automation
Select IaC, CI, artifact, secrets, environment and developer-portal tools based on policy compatibility, provider lock-in, state safety, support horizon and cost. POL-19 execution constraints take precedence over convenience.

## Metrics
Developer onboarding time, time-to-first-successful-build, platform adoption, change lead time, platform-caused failure rate, service availability, toil and cost per active team/project.

## Failure modes
Avoid golden paths that hide failure, shared credentials, mutable untraceable environments, undocumented snowflakes, central platform bottlenecks and self-service operations without ownership.

## Guardrails
Do not create accounts, incur spend, change organization access, provision production resources or bypass company execution policy without exact approval. Never store secrets in templates or repositories.

## Completion criteria
A platform capability is documented, versioned, secure, supportable, measured and adopted through explicit project evidence; no platform-wide reliability claim is inferred from a successful template build.

## References and maintenance
Apply POL-19, POL-20, docs/06-release-operations.md, docs/18-branch-protection-and-merge-policy.md, docs/30-github-usage-and-ci-cost-control.md and docs/35-company-skills-capability-and-depth-audit.md. Re-review when execution policy, hosting provider, identity model or platform service catalogue changes.
