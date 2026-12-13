# Free-Tier Operating Policy

**Status:** Proposed company-wide operating constraint; pending review through the central Engineering System PR.
**Applies to:** Telar Otagh Lab projects, repositories, design workflows, CI, hosting, and connected tooling.

## 1. Hard financial constraint

The company cannot rely on paid subscriptions, paid seats, paid runner usage, or newly purchased metered services as prerequisites for normal project delivery.

- Prefer free tiers, local execution, self-hosted execution where genuinely available, and existing already-paid-for resources only when their costs are known and accepted.
- Do not initiate purchases, plan upgrades, seat upgrades, payment-method changes, budget increases, or paid metered usage on the user's behalf.
- Before any potentially chargeable operation, stop and disclose the cost and ask for explicit approval. If cost is unknown, treat it as potentially chargeable and do not proceed.
- Never assume that a displayed included-usage amount is a payable balance. Distinguish gross usage, included credits/discounts, actual charges, and payment due.

## 2. Quality is not negotiable

Financial constraints do not authorize weakening engineering standards.

- Do not remove, skip, mute, bypass, or weaken tests and required quality checks to obtain a green status.
- If hosted CI is unavailable because included usage is exhausted or for another unresolved reason, preserve workflows and report the exact commit as BLOCKED or NOT VERIFIED.
- Run feasible checks locally or through verified free alternatives. Record the exact commit, commands, environment, results, and any checks not run.
- A local pass is not a hosted CI pass. A build pass is not a visual QA pass. Never conflate these evidence types.
- Recheck hosted CI when free included usage becomes available; do not silently assume a reset or successful allocation.

## 3. Design and browser-tool alternatives

- Do not require paid Figma seats or paid design-tool plans as a project gate.
- Use available free-tier design capabilities where permitted. If edit access is unavailable, preserve existing design files and keep specifications, tokens, prototypes, and handoff materials in the repository.
- Use existing free browser/preview capabilities for rendered evidence. If no real browser capture is available, mark browser/visual QA as blocked and request only the specific evidence that cannot be captured.
- Never claim screenshot, interaction, accessibility, responsive, or visual verification without corresponding evidence.

## 4. Decision and reporting

Every project should record:
1. The free-tier limitation and the evidence establishing it.
2. The affected workflow and exact commit/version.
3. Which checks ran, which did not, and why.
4. The free/local fallback used.
5. The remaining release gate and next recheck condition.

This policy preserves quality and financial control: report limitations honestly rather than converting blocked work into false completion.
