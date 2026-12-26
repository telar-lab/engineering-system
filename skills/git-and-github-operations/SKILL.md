---
name: git-and-github-operations
description: "Use for repository setup, branch and commit operations, pull requests, code review, GitHub API/CLI usage, merge coordination, repository hygiene or safe synchronization."
version: 1.0.0
owner: Technical Lead / Repository Maintainer
reviewed: 2026-12-19
standards: "POL-18; POL-19; POL-20; docs/18-branch-protection-and-merge-policy.md"
---
# Git & GitHub Operations

## Required inputs
Canonical repository, exact branch/base, task/Issue/PR, current SHA, authentication method and repository-specific branch/merge policy.

## Workflow
1. Verify repository identity, permissions, default branch, current refs and working-tree state.
2. Read AGENTS, contribution rules, branch policy, relevant PR/Issue and current evidence.
3. Prefer local Git/CLI for status, diff, history, fetch and branch inspection; use remote APIs only for information/actions not available locally.
4. Create focused branches from the verified intended base; never infer merge direction from branch names alone.
5. Keep commits scoped and traceable; never commit secrets or generated artifacts without policy.
6. Open/update PR with purpose, linked Issue, risk, tests, docs, exact base/head and rollback notes.
7. Review changed files and relevant patches; verify exact-head checks and required human review.
8. Merge only when all documented gates and authority conditions are satisfied; preserve branch protections and manual compensating controls.
9. Record merge SHA, post-merge checks, follow-up actions and handoff.

## Required outputs
Branch/PR map; exact SHA evidence; scoped diff/review; check results; merge decision; repository operation log.

## Guardrails
Never force-push, reset/clean shared work, rewrite protected history, disable checks or bypass review to make a merge pass. No direct default-branch writes unless the explicit repository policy authorizes the exact operation. Avoid unnecessary API calls, polling and PAT usage; never expose credentials.

## Completion criteria
Every operation is traceable to the intended repository and branch; no unapproved history rewrite or gate bypass occurred; PR/merge state and checks are verified on exact SHAs.


## Repository safety framework
- Verify repository identity, visibility, default branch, current refs, PR base/head, permissions and exact commit before mutations.
- Prefer focused branches and small traceable commits; keep generated files, secrets and unrelated formatting out of changes.
- Link Issue, branch, commits, PR, checks, review and release evidence.
- Distinguish GitHub Actions workflow state, job/step execution, content test result and runner allocation failure.
- Use API calls selectively; batch independent reads and avoid polling or fetching unchanged large payloads.

## Required artifacts
Branch/base record; linked Issue; commit history; PR summary; changed-file scope; exact-SHA test evidence; review disposition; merge/release record; rollback note.

## Quality gates
Never overwrite an unexpected branch state. Resolve merge conflicts explicitly. Never bypass required company gates. Merge decisions follow current policy and human authority. Exact-head CI is required; a successful parent SHA is not evidence for the current head.

## Failure modes
Avoid force-push to shared branches, destructive reset, direct default-branch writes, merging stale PRs, confusing mergeable with approved, and treating canceled/queued runs as pass.

## Metrics
PR cycle time, review latency, change size, CI feedback time, revert rate, stale branch age and API calls per task.

## References and maintenance
Apply POL-18, POL-19, POL-20, docs/18-branch-protection-and-merge-policy.md, docs/19-change-and-evidence-policy.md and docs/30. Re-review on GitHub permission/API or branch-policy changes.

## Tooling and verification
Use the GitHub API/CLI and Git clients according to the least-privilege token and documented operation contract. Prefer batched reads and exact resource IDs. Verify mutations by reading the resulting branch/PR/check state; a successful API response is not a substitute for checking the intended final state.
