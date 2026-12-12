# Owner Approval and Engineering System Activation

**Version:** 1.1.0  
**Status:** Policy baseline approved; repository release and project adoption in progress  
**Decision date:** 2026-12-12

## 1. Approval and delegation record

The Company Owner, Mohammad Goli Talari, explicitly instructed the engineering reviewer in the current conversation to review and approve all company policies across structural, corporate, technical and engineering dimensions, and explicitly stated that the reviewer's approval constitutes the owner's approval.

The engineering reviewer completed the cross-functional review of POL-00 through POL-18 and recorded ACCEPTED decisions in `docs/15-policy-register.md`. This is a truthful record of delegated approval. It does not represent a cryptographic signature, legal opinion, or acceptance by other team members or clients.

## 2. State model

1. **Authored:** documents, templates and Skills exist in version control.
2. **Reviewed:** the engineering reviewer inspected policy content, cross-document consistency, project boundaries, risk gates and evidence model.
3. **Approved:** the Company Owner's explicit delegation was exercised and the policy decisions were recorded individually.
4. **Merged:** GitHub reports the central changes merged into `main`.
5. **Released:** an approved version/tag and release notes exist.
6. **Adopted:** each project has a verified profile, local records and an adoption decision.
7. **Verified / Compliant:** evidence demonstrates the applicable controls work; central policy approval alone never proves project compliance.

These states are distinct. At this point, policy approval is recorded; central PR merging/release and project adoption still need completion.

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

The standing delegation covers policy review and routine internal Engineering System documentation changes in the six identified central PRs, provided the exact-head documentation checks pass and the change remains within the documented scope.

It does not authorize an agent to independently:
- deploy to Production or change Production configuration;
- perform destructive migrations, restore/delete/export sensitive data;
- change access, credentials, secrets, DNS, billing, plans or account ownership;
- initiate real payments, send real customer messages or incur external spend;
- publish externally or make legal, contractual or customer commitments;
- accept R2/R3 residual risk on behalf of a human owner.

These actions require exact human approval identifying action, target, environment, version/SHA, scope, timing and recovery plan.

## 5. Platform enforcement strategy

The central repository is private and the owner-confirmed plan is GitHub Free. GitHub's published plan matrix makes native branch protection and rulesets unavailable for private repositories on Free. No visibility change or plan upgrade is authorized.

The approved compensating procedure is:
- Issue → branch → PR for material changes;
- exact-head CI evidence;
- written review checklist and review outcome;
- manual merge gate and post-merge SHA verification;
- event-log record and periodic audit.

These controls are manual, not technically enforced. They do not prevent an owner/admin from bypassing them. Never report them as native branch protection or required checks.

## 6. Central PR dependency chain and execution

The six central PRs are stacked in this order:

1. PR #1 — baseline, base `main`.
2. PR #6 — base PR #1 head.
3. PR #9 — base PR #6 head.
4. PR #11 — base PR #9 head.
5. PR #13 — base PR #11 head.
6. PR #15 — base PR #13 head.

The reviewer is authorized to:
- inspect each live diff and dependency;
- verify exact current head SHA and exact-head Documentation Quality run;
- mark each PR ready for review after review;
- merge in dependency order using squash merge where available;
- retarget the next stacked PR to `main` after its base has merged, re-read mergeability and rerun checks;
- verify final `main` contents and checks;
- prepare and publish the central v1.0.0 release/tag after the full chain is merged and validated.

If a PR head changes, its old check evidence is stale and must be rerun. Do not merge a dependent PR before its base. This authority applies only to the six central documentation PRs named above.

## 7. Activation exit criteria

- [x] POL-00 through POL-18 individually reviewed and accepted in the Policy Register.
- [x] Company-level decision rights and R2/R3 approval boundaries recorded.
- [x] GitHub Free private-repository enforcement limitation documented with manual compensating controls.
- [ ] PRs #1, #6, #9, #11, #13 and #15 merged in dependency order.
- [ ] Final `main` SHA and post-merge documentation CI verified.
- [ ] v1.0.0 tag/release and release notes published.
- [ ] Portfolio adoption records created and baseline audits performed for all known projects.
- [ ] No project labelled compliant without project-level evidence.

## 8. Status vocabulary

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
