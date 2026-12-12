# Owner Approval and Engineering System Activation

**Version:** 1.0.0  
**Status:** Proposed — owner decision required  
**Purpose:** Convert the proposed Engineering System into an explicitly approved, versioned and operational company baseline.

## 1. Why this gate exists

The Engineering System has three distinct states:
1. **Authored:** documents, templates and Skills exist in a reviewed branch.
2. **Approved:** the authorized company owner has explicitly accepted or rejected each policy and assigned authorities/effective dates.
3. **Activated:** the approved release is published, project owners have adopted it, and operational controls have been verified or explicitly recorded as manual/absent.

The current repository work establishes authored proposals and validation evidence. It does not by itself establish approval or activation.

## 2. Decisions the Owner must make

### A. Policy decisions

Review every policy in `docs/15-policy-register.md` individually. For each policy choose:
- **Accept**
- **Reject**
- **Changes Requested**

Record approver, authority, decision date, scope, effective date (only for Accepted), exceptions and next review. A blanket approval is valid only if the owner explicitly identifies the exact version and all included policies; per-policy decisions remain preferred.

### B. Governance roles

Assign named people (not only role titles) for:
- Company Engineering System Owner
- Business/Product decision owner
- Technical/Architecture authority
- Project Owner for each active project
- Security/Privacy risk owner
- Data owner/custodian where applicable
- Release/Production approver
- Incident lead and authorized customer/public communicator
- Client acceptance authority per contract

One person may hold multiple roles in a small team, but the role and conflict-of-interest/independent-review limitations must be recorded. An agent or automated workflow is never the accountable human owner.

### C. Approval boundaries

Confirm who may authorize:
- R2 architecture/security/data risk acceptance;
- R3 production deployment, destructive migration/restore, access/secret changes;
- real payments and customer messaging;
- public publication and external commitments;
- spend/provider/plan changes;
- customer acceptance, support commitments and contract changes.

Approval must identify exact action, target, environment, version/SHA and scope. No role is inferred from repository write access.

### D. Enforcement strategy

For each canonical repository, choose and record:
- current plan/account and repository visibility;
- whether platform-enforced branch rules are available and enabled;
- exact required checks and review rules, verified through platform state;
- manual compensating controls where technical enforcement is unavailable;
- owner who reviews bypass/direct-push exceptions.

Do not change plan, organization, visibility, billing or access as part of this document. Those are separate owner decisions. Until technical enforcement is proven, label the control Manual / Not Enforced.

### E. Effective date and review

- Choose an effective date after policy decisions and merge/release; never backdate.
- Define review cadence and policy owners.
- Record any transitional period for existing projects.
- Decide whether critical controls apply immediately after approval or after a project-specific adoption gate.

## 3. PR and merge activation sequence

1. Confirm the full PR dependency graph and inspect diffs, not just titles.
2. Review exact current head/base SHAs and mergeability.
3. Verify current exact-head Documentation Quality runs for all PRs in dependency order.
4. Review and accept/reject policies using the Policy Register.
5. Approve the required merge sequence explicitly.
6. Merge only the approved PRs in topological order; rebase/refresh dependent PRs and rerun checks after each base update.
7. Verify resulting main SHA, files and checks.
8. Publish an approved SemVer tag/release only after policy approval and release notes.
9. Update the Policy Register with effective date and next review.
10. Begin project adoption through the portfolio register; no project is presumed compliant.

This document does not authorize an agent to merge PRs or modify branch protection. The owner must explicitly authorize the merge sequence and any platform/account changes.

## 4. Current known PR dependency graph

As last verified on 2026-12-12:
- PR #1: base `main`
- PR #6: base PR #1 head
- PR #9: base PR #6 head
- PR #11: base PR #9 head
- PR #13: base PR #11 head
- PR #15: base PR #13 head

All were Draft/open/unmerged and mergeable at that verification. Re-read live state before any merge. Do not merge a child before its base is merged or deliberately retargeted/reconciled.

## 5. Activation exit criteria

The Engineering System may be labelled **Approved Baseline** only when:
- [ ] Policy Register has explicit decisions for every included policy.
- [ ] Named governance and project roles are recorded.
- [ ] Effective date and review calendar are set by the Owner.
- [ ] All required PRs are reviewed and merged in dependency order.
- [ ] Exact final main SHA and CI evidence are recorded.
- [ ] SemVer release/tag and release notes are published by authorized owner.
- [ ] Enforcement limitations are accurately documented.
- [ ] Portfolio adoption records exist for all known projects, including explicit Unknown/Blocked states.
- [ ] No claim of project compliance is made without project-level audit evidence.

## 6. Status vocabulary

- **Authored:** content exists.
- **Validated:** a named check passed on an exact SHA.
- **Reviewed:** review evidence exists.
- **Approved:** authorized human decision recorded.
- **Merged:** GitHub reports merged.
- **Released:** approved version/tag exists.
- **Adopted:** project-local records and controls are mapped.
- **Verified:** evidence demonstrates a control works.
- **Compliant:** only when the defined audit criteria pass.

These terms are not interchangeable.
