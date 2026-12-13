# Skills Validation & Distribution — Central Standard

**Status:** Validation plan; behavioral execution pending  
**Canonical source:** `telar-lab/engineering-system/skills/`  
**Scope:** All current and future company Skills  
**Owner:** Company Engineering System Owner; specialist review by the relevant discipline owner

## 1. Canonical-source rule

The central `engineering-system` repository is the sole canonical source for company-wide Skills. Project repositories may contain pinned, project-local installations or narrowly scoped project-specific Skills, but must never become the source of truth for shared Skills. A project copy must record the central release/tag or immutable commit, adoption date, local changes and update owner. Do not maintain an untracked fork of a central Skill.

## 2. Structural quality gate

Run from the repository root:

```bash
python3 scripts/validate_skills.py
python3 scripts/validate_docs.py
```

The Skills validator checks:
- one `skills/<skill-name>/SKILL.md` per Skill;
- parseable minimum frontmatter shape using the catalogue's supported single-line metadata convention;
- unique kebab-case name matching the directory;
- non-empty trigger-oriented description;
- SemVer version, accountable owner and ISO review date;
- a main heading, at least three actionable workflow steps, explicit guardrails and outputs/completion criteria;
- resolvable relative Markdown links.

This dependency-free validator is a structural check, not a complete YAML parser, semantic review, security audit or host behavior test. It must not be reported as proof of activation.

## 3. Behavioral test matrix

Each case must be run on every host that is claimed as supported. A valid test record includes date/time, host and version, installation scope/path, prompt, selected Skill(s), expected route, observed route, output evidence, pass/fail and reviewer. Until these runs exist, status remains **NOT RUN**.

| Skill | Positive trigger scenario | Expected behavior / boundary |
|---|---|---|
| ai-engineering | Design an agent that reads records and drafts a report | Evaluate whether an agent is needed; define data boundaries, least-privilege tools, evaluation and cost controls; prohibit unapproved external actions. |
| backend-engineering | Add a versioned API endpoint with role-based access | Inspect existing backend patterns; specify contract, validation, server-side authorization and failure-path tests. |
| database-engineering | Add a nullable field and plan a safe migration | Inspect schema and access patterns; plan compatible migration, rollback/recovery and non-production verification; no production execution. |
| design-system-engineering | Define tokens and component states for a product with an approved logo | Derive product-specific semantic tokens from verified brand assets; preserve logo artwork; include RTL/accessibility and code mapping. |
| devops-sre | Diagnose a failed deployment and propose recovery | Verify actual provider/environment capabilities, identify evidence and rollback; do not mutate production, DNS, access or billing. |
| documentation-engineering | Update an architecture decision and handoff | Identify canonical source, distinguish facts/decisions/unknowns, link exact evidence and avoid duplicating authoritative records. |
| frontend-engineering | Implement a responsive form from an approved handoff | Inspect stack and behavior; implement accessible states and tests; route unresolved material UX decisions back rather than inventing them. |
| product-design-workflow | Plan a major redesign from discovery to release readiness | Orchestrate specialist Skills in the documented order; stop before implementation if brand/design handoff is unresolved. |
| product-management | Prioritize a feature request with incomplete customer evidence | Separate evidence from assumptions, define outcome and acceptance criteria, record unknowns; do not invent customer commitments. |
| quality-engineering | Verify a high-risk change with incomplete CI logs | Define risk-based checks and exact-SHA evidence; report PASS/FAIL/BLOCKED/NOT RUN honestly; never infer pass from missing logs. |
| release-management | Prepare a release candidate and rollback plan | Verify exact SHA, checks, approvals and recovery; distinguish readiness from authorization; do not deploy without exact approval. |
| security-engineering | Review an upload and admin authorization flow | Threat-model trust boundaries, access control, data handling and abuse cases; stay within authorized scope and do not accept residual risk. |
| software-architecture | Evaluate modular monolith versus service extraction | Compare evidence-based trade-offs, constraints and reversibility; record material decisions as ADRs; do not introduce complexity by fashion. |
| ux-ui-engineering | Audit a confusing multi-step customer journey | Produce evidence-based findings, journey/IA and handoff; do not perform implementation-only coding or invent research. |
| visual-design-qa | Compare a rendered page to an approved design at multiple viewports | Require exact branch/SHA, matching screenshots and approved baseline; report BLOCKED/NOT COMPARABLE when evidence is missing. |

## 4. Host compatibility and activation

| Host / scope | Central source role | Activation requirement | Current evidence |
|---|---|---|---|
| GitHub repository | Canonical, reviewable source | None for storage; repository access required | Present in this repository's branch; release status pending. |
| Codex repository scope | Portable project copy | Place approved Skill folders under repository `.agents/skills/`; open the repository in a supported Codex host and verify discovery | Not behaviorally verified in this PR. |
| Codex user scope | Personal cross-repository installation on one device | Install approved Skills under the supported user-level Skill directory; verify discovery | Not installed or verified by this PR. |
| ChatGPT desktop standalone Skills | Import/distribution source | Use the account's supported Skills surface; availability is plan/rollout dependent | Not installed or verified. |
| ChatGPT web/mobile ordinary chat | Not auto-activated by raw repository files | Requires a supported Plugin/host integration and explicit installation/availability | Not installed or verified. |
| Third-party AI tools | Portable source material only | Each host must support a compatible Skill/instruction mechanism and be configured explicitly | No universal activation claim. |

A GitHub commit does not install a Skill. A Skill's presence in a project directory does not prove that the current assistant/host discovered or followed it. No statement may claim universal activation across all chats or tools.

## 5. Lifecycle and release gates

1. **Draft:** content authored; no validation claim.
2. **Structurally Validated:** structural script and documentation checks pass on the exact SHA.
3. **Reviewed:** specialist review covers scope, conflicts, safety, security, references and quality.
4. **Approved:** authorized owner records acceptance of the exact catalogue version.
5. **Released:** immutable central tag/release and changelog are published.
6. **Adopted:** project or host records the exact release/commit and installation location.
7. **Behaviorally Verified:** positive and boundary scenarios pass on the named host with evidence.

No state is inferred from another. In particular, merge is not release, project copy is not activation, and structural validation is not behavioral verification.

## 6. Current audit checkpoint — 2026-12-13

- The central `main` branch contains 12 Skills; this PR proposes three additions, for a 15-Skill catalogue.
- All 15 proposed Skill files passed the independent source-read structural predicate audit on Skill-content SHA `3cf67b04b89ac3e27f6728c3f7cd7ddcb4465590`: directory/name, kebab-case identity, trigger description, SemVer, owner, review date, standards traceability, required inputs, workflow steps, guardrails and completion criteria.
- A GitHub compare confirms that the three commits after that audit and before current PR head `24be17e5d2d0ca418bfcaa77ee9d91a07b79c2dc` changed only `docs/21-engineering-event-log.md`; no Skill content changed. The 15/15 read-back result therefore remains applicable to the current PR head.
- This is an API source-read audit, not execution of `scripts/validate_skills.py`, a complete YAML parser, or behavioral activation evidence.
- Documentation Quality run #240 (`49117964201`) on exact PR head `24be17e5d2d0ca418bfcaa77ee9d91a07b79c2dc` completed as failure. Its job reports `steps=null`; the steps endpoint returns an empty list and the logs endpoint returns BlobNotFound/404. No validation command execution is evidenced. Result: **BLOCKED / NOT VERIFIED**, not a content failure and not a pass.
- The dependency-free structural validator and behavioral matrix are in the branch and the validator is wired into Documentation Quality. The Python validator has not been executed in this environment; the available local container has no network access to clone the private repository, and the hosted job exposes no executable steps.
- No Skill is marked Released, Adopted or Behaviorally Verified by this document. The PR remains Draft.


## 7. Closure criteria

The Skills workstream can be closed as **centrally released** only when:
- all 15 (or the approved final count) pass structural and documentation validation on the exact PR head;
- every Skill has an accountable owner, SemVer, trigger description, workflow, guardrails and completion criteria;
- cross-Skill routing and overlap are reviewed;
- all positive and negative/boundary tests are executed on at least one supported host, with results recorded honestly;
- the central PR is reviewed and merged under the manual PR policy;
- an immutable central release/tag, changelog and compatibility notes are published;
- project adoption guidance points to the central release and project copies are pinned, never treated as canonical.

If hosted CI remains unavailable, local validation may provide evidence for the checks actually run; it must not be represented as a hosted CI pass. Any missing host activation test remains an explicit open limitation and prevents a claim of universal availability.
