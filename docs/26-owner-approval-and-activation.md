# Owner Approval and Engineering System Activation

**Version:** 1.1.4  
**Status:** Policy baseline approved and merged; immutable baseline pinned; project adoption in progress  
**Decision date:** 2026-12-12

## 1. Approval and delegation record

The Company Owner, Mohammad Goli Talari, explicitly instructed the engineering reviewer in the current conversation to review and approve all company policies across structural, corporate, technical and engineering dimensions, and explicitly stated that the reviewer's approval constitutes the owner's approval.

The engineering reviewer completed the cross-functional review of POL-00 through POL-18 and recorded ACCEPTED decisions in `docs/15-policy-register.md`. This is a truthful record of delegated approval. It does not represent a cryptographic signature, legal opinion, or acceptance by other team members or clients.

## 2. State model

1. **Authored:** documents, templates and Skills exist in version control.
2. **Reviewed:** the engineering reviewer inspected policy content, cross-document consistency, project boundaries, risk gates and evidence model.
3. **Approved:** the Company Owner's explicit delegation was exercised and the policy decisions were recorded individually.
4. **Merged:** GitHub reports the central changes merged into `main`.
5. **Released:** an approved version/tag and release notes exist. Until a tag/release object is published, a project may adopt the approved baseline by pinning its exact immutable commit SHA and labelling it `Approved baseline — untagged`; this is not a claim that a GitHub Release/tag exists.
6. **Adopted:** each project has a verified profile, local records and an adoption decision.
7. **Verified / Compliant:** evidence demonstrates the applicable controls work; central policy approval alone never proves project compliance.

These states are distinct. Policy approval and central merge are complete. The approved v1.0.0 policy baseline commit is `66d6cc02784a8145c165dcae26908dd74da2dedc`, an immutable ancestor of current main. The process-deviation reconciliation PR #20 merged as `78ede032c15141f5616699cd6e6210ae526b91be`; exact-head run #48960028866 and post-merge run #48960088338 passed. The deviation is recorded in Issue #19 and the event log. A GitHub tag/release object has not been published; projects may begin adoption using the exact approved baseline SHA. Project adoption and compliance remain separate.

## 3. Role assignments and decision boundaries

- Company Engineering System Owner: Mohammad Goli Talari.
- Business/Product decision owner: Mohammad Goli Talari.
- Technical Authority: Amirhossein Movahedi Qolzam, subject to project-specific confirmation.
- Growth & Business Operations: Sina Altafi, within approved scope.
- Project/System Owner, Data Owner, client acceptance authority and any delegated release operator: verify per project; do not infer from repository access.
- Security/Privacy accountability remains with the Company Owner; technical assessment/remediation is led by the Technical Authority. Obtain specialist/legal review where required.
- Incident technical lead: Technical Authority; business coordination and authorized external communication: Company Owner or explicitly named delegate.

Role assignment does not create equity, employment status, legal signing authority, or acceptance by another person. Each project profile must verify its actual authority map.

## 4. Approval boundaries

The original standing delegation covered policy review and routine internal Engineering System documentation changes in the six baseline PRs. On 2026-12-12 and in the current continuation, the Company Owner also delegated approval of routine internal Engineering System rules, Skills, validators, documentation and GitHub PR operations when they remain within the approved central scope and exact-head validation gates. The 38-Skill catalogue approval recorded in Section 10 is an exercise of this delegated authority. This extension does not include specialist professional sign-off, public release, project adoption, or any action excluded below.

It does not authorize an agent to independently:
- deploy to Production or change Production configuration;
- perform destructive migrations, restore/delete/export sensitive data;
- change access, credentials, secrets, DNS, billing, plans or account ownership;
- initiate real payments, send real customer messages or incur external spend;
- publish externally or make legal, contractual or customer commitments;
- accept R2/R3 residual risk on behalf of a human owner.

These actions require exact human approval identifying action, target, environment, version/SHA, scope, timing and recovery plan.

## 5. Platform enforcement strategy

The Company Owner has explicitly made this repository public and confirmed that public visibility is intentional during the current development period. Do not change repository visibility automatically. Under POL-19 v1.1.0, all engineering execution must use GitHub Actions on GitHub-hosted standard runners; self-hosted and local-machine execution dependencies are prohibited. The central repository's `main` branch currently reports `protected=false`; PR, review and CI rules are manual compensating controls, not technically enforced required checks. No paid plan upgrade or external spend is authorized.

The approved compensating procedure is:
- Issue → branch → PR for material changes;
- exact-head CI evidence;
- written review checklist and review outcome;
- manual merge gate and post-merge SHA verification;
- event-log record and periodic audit.

These controls are manual, not technically enforced. They do not prevent an owner/admin from bypassing them. Never report them as native branch protection or required checks.

## 6. Central PR dependency chain and execution

The six central PRs were stacked and merged in this order:

1. PR #1 — baseline, merged as `ed18a485684158c713a0fbba7836c6df34c9ac58`.
2. PR #6 — Skills and Project Profiles, merged as `aae59a41ca99fb769f077c639858671e3094814c`.
3. PR #9 — governance controls, merged as `dd7e29ba389e474aef9bb370d2cd9334ff492539`.
4. PR #11 — adoption and audit kit, merged as `0eca51e97429872cc4030b58103aa7be57923584`.
5. PR #13 — risk and capability profiles, merged as `bcf02616886817fe095e755b7a1517f9eb92327c`.
6. PR #15 — standards lifecycle and bootstrap, merged as `66d6cc02784a8145c165dcae26908dd74da2dedc`.

Post-merge Documentation Quality run #48958172534 passed on final main SHA `66d6cc02784a8145c165dcae26908dd74da2dedc`.

The reviewer is authorized to:
- inspect each live diff and dependency;
- verify exact current head SHA and exact-head Documentation Quality run;
- mark each PR ready for review after review;
- merge in dependency order using squash merge where available;
- retarget the next stacked PR to `main` after its base has merged, re-read mergeability and rerun checks;
- verify final `main` contents and checks;
- prepare release notes and a proposed immutable tag after validation; publishing a public tag/Release still requires exact owner authorization for the target version and SHA under Section 4.

If a PR head changes, its old check evidence is stale and must be rerun. Do not merge a dependent PR before its base. This authority includes the six baseline PRs above and subsequent routine internal Engineering System policy, Skills, validator, documentation and GitHub PR operations when they remain within the Company's approved scope and exact-head validation gates. It does not extend to project/client commitments, Production, payments, external messaging, spending, access/secrets, destructive data operations, legal/contractual commitments or R2/R3 risk acceptance.

## 7. Activation exit criteria

- [x] POL-00 through POL-18 individually reviewed and accepted in the Policy Register.
- [x] Company-level decision rights and R2/R3 approval boundaries recorded.
- [x] Owner-confirmed public repository visibility and GitHub-hosted-only execution are recorded; current `main` branch protection status is explicitly documented as disabled, with manual compensating controls.
- [x] PRs #1, #6, #9, #11, #13 and #15 merged in dependency order.
- [x] Initial policy-baseline main SHA and post-merge documentation CI verified: `66d6cc02784a8145c165dcae26908dd74da2dedc`, run #48958172534 success.
- [x] Portfolio audit PR #18 merge checkpoint verified: `e4a6fb02bb5b4f7391a3dea3e95ecf2179d06a03`, post-merge Documentation Quality run #48959711439 success.
- [x] Direct-push process deviation after PR #18 reconciled and documented through Issue #19, PR #20 and the append-only event log; exact-head and post-merge Documentation Quality checks passed. Subsequent changes return to branch/PR workflow.
- [x] Approved v1.0.0 baseline pinned to immutable main SHA; GitHub tag/release object remains pending and is not a blocker when projects pin the exact SHA.
- [x] Initial portfolio baseline audit dispositions recorded for all seven known Project Profiles; detailed project-local adoption and control verification remain open per the audit report.
- [x] No project labelled compliant without project-level evidence.

## 8. Portfolio adoption disposition (2026-12-12)

The initial portfolio baseline audit is recorded in `docs/adoption/2026-12-12-portfolio-baseline-audit.md` and merged via PR #18 as `e4a6fb02bb5b4f7391a3dea3e95ecf2179d06a03`. Dama Gostar and Sania Elevator are the complementary bounded adoption pilots; Otragh remains excluded while paused. The four unresolved project mappings remain BLOCKED. This does not imply project-local adoption or compliance.

## 9. Status vocabulary

- **Authored:** content exists.
- **Validated:** a named check passed on an exact SHA.
- **Reviewed:** review evidence exists.
- **Approved:** authorized decision recorded.
- **Merged:** GitHub reports merged.
- **Released:** approved version/tag exists.
- **Adopted:** project-local records and controls are mapped.
- **Verified:** evidence demonstrates a control works.
- **Compliant:** only when the defined audit criteria pass.

These terms are not interchangeable.

## 10. Delegated approval — Company Skills catalogue — 2026-12-26

Under the Company Owner's explicit standing delegation to review and approve routine internal Engineering System rules and engineering decisions (recorded 2026-12-12 and reiterated in the 2026-12-12 continuation), the engineering reviewer exercises delegated approval for the exact central Company Skills catalogue snapshot at commit `a435d05597bfb77045522b9ba528b28422e00ff7`:

- 38 canonical Skill files, each with unique lowercase kebab-case identity, SemVer, accountable owner, standards metadata, reviewed date, inputs, actionable workflow, guardrails and completion criteria.
- Company Skills Governance v1.2.3; Architecture v1.0.2; Lifecycle & Routing v1.0.2; Validation & Distribution v1.1.11 at the approved source snapshot (v1.1.12 is the evidence/status-only follow-up); cross-document validator and routing matrix.
- Exact-head GitHub-hosted Documentation Quality run #51961929965 passed on PR head `a435d05597bfb77045522b9ba528b28422e00ff7` (merge ref `ecadd69`): 115 Markdown files passed; 38 Skills discovered; 38 unique names; 0 structural errors.

This approval authorizes the catalogue as a controlled central instruction standard. It does **not** represent independent legal, tax, accounting, privacy or other external specialist sign-off; it does not authorize regulated decisions, external/customer actions, Production operations, release, project adoption or a compliance claim. The Finance, Contract/Legal and Privacy Skills retain explicit referral to qualified specialists for decisions outside team competence. Independent specialist confirmation and supported-host positive/boundary behavior tests remain NOT RUN and are required before behavioral verification, release or host adoption. The operational protocol and evidence template are defined in `docs/34-skills-activation-and-specialist-review-plan.md`.

## 11. PATCH refresh approval — Skills structure and testability — 2026-12-26

Under the same delegated Company Owner authority described in Sections 1, 4 and 10, the engineering reviewer reviewed and approved the refreshed 38-Skill central catalogue snapshot at exact source commit `0dd83ba18dd30004a7c432c6340d87f4210bd6b3` for controlled central instruction use.

The refresh makes no new permission grant and does not widen any Skill's action authority. It contains documentation/structure-only PATCH changes to eight Skills (AI Engineering, Backend Engineering, Database Engineering, DevOps & SRE, Documentation Engineering, Product Management, Release Management and Security Engineering) and Software Architecture. These changes normalize explicit workflow, required-output and guardrail sections; the updated Skills carry PATCH version `1.0.1` and review date `2026-12-26`. The test matrix now contains separate positive and boundary/negative prompts for all 38 Skills, and the structural validator enforces explicit workflow/sequence and guardrails headings plus four-column matrix rows.

Exact-head GitHub-hosted Documentation Quality run #51965981738 passed on commit `0dd83ba18dd30004a7c432c6340d87f4210bd6b3`: 116 Markdown files passed; 38 Skills discovered; 38 unique names; 0 structural errors. This is structural evidence only.

This delegated approval remains limited to controlled central instruction use. It does not substitute for independent finance/accounting, legal or privacy specialist review; does not establish host activation; and does not authorize merge, public release, project adoption, Production actions or compliance claims. Those gates remain separate and open.
