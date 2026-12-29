---
name: software-supply-chain-assurance
description: "Use when governing software dependencies, SBOMs, build provenance, artifact signing, release integrity, dependency risk or third-party software supply-chain controls."
version: 1.0.1
owner: Security / Platform Engineering Lead
reviewed: 2026-12-27
standards: "POL-06; POL-07; POL-18; NIST SSDF SP 800-218; SLSA v1.2; OpenSSF Scorecard"
---
# Software Supply Chain Assurance

## Scope
Own assurance of source, dependencies, build inputs, artifacts and release provenance. Application threat modeling remains with security engineering; CI platform operation remains with platform engineering.

## Required inputs
- Repository, build workflow, package managers and artifact inventory.
- Dependency graph, licenses, maintainers and vulnerability sources.
- Build identities, signing capability and artifact distribution path.
- Release risk, customer requirements and policy constraints.
- Approved exception and vulnerability-remediation owners.

## Decision framework
Prioritize direct and transitive dependencies by exploitability, reachability, privilege, exposure, maintenance health and business criticality. Do not equate a scanner score with a security verdict.

## Workflow
1. Inventory source repositories, build workflows, packages, containers, actions, plugins and release artifacts.
2. Establish dependency pinning, lockfiles, update policy and trusted registries.
3. Generate and validate SBOMs in an agreed format for applicable release artifacts.
4. Scan dependencies and build components for known vulnerabilities, malicious packages, license issues and abandoned maintainers.
5. Verify provenance claims, build identity, source revision, workflow definition and artifact digest.
6. Apply artifact signing and verification where supported; document trust roots and key custody.
7. Harden CI permissions, isolate untrusted pull-request execution and protect release credentials.
8. Define vulnerability triage by severity, exploitability, reachability, exposure and remediation SLA.
9. Record exceptions with owner, compensating controls, expiry and re-evaluation date.
10. Verify artifact integrity between build, registry, deployment and customer handoff.

## Required outputs
Dependency inventory; SBOM; provenance/attestation record where supported; signing/verification policy; vulnerability triage report; exception register; release integrity evidence.

## Quality gates
Critical release artifacts have traceable source revision and digest. Dependency updates are reviewable. Known exploitable critical issues are resolved or formally dispositioned by an authorized risk owner. Build permissions are least-privilege.

## Tooling and automation
Evaluate package scanners, SBOM generators, provenance/signing and OpenSSF tools. Record exact tool versions and coverage gaps. Use SLSA v1.2 (Approved/current) as the current reference and treat v1.1 as retired historical material. Verify actual attestation and platform support before claiming any SLSA level.

## Metrics
Dependency inventory coverage, critical vulnerability age, remediation time, signed/provenance-covered artifact percentage, stale dependency rate and exception age.

## Failure modes
Avoid floating dependencies, unverified binaries, compromised actions, leaked signing keys, unreviewed transitive dependencies and provenance that cannot be verified.

## Guardrails
Do not expose secrets to untrusted builds. Do not publish or sign release artifacts without the required release authorization. Security exceptions require the authorized risk owner.

## Completion criteria
The release dependency/build path is inventoried, material risks are triaged, artifact identity is traceable and the evidence is attached to the exact release candidate.

## References and maintenance
Apply NIST SSDF SP 800-218 v1.1, OWASP SAMM, OpenSSF Scorecard, SLSA v1.2 and docs/07-security-privacy.md. Treat SLSA v1.2 as the current approved reference; v1.1 is retired historical material and must not be used as the current target. Verify actual attestation and platform support before claiming any SLSA level. Re-review after dependency ecosystem, build platform, signing or release policy changes.
