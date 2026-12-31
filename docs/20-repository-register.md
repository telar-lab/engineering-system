# Repository Register and Cross-Project Baseline

**Version:** 1.2.0  
**Status:** Approved operational register  
**Prepared:** 2026-12-12  
**Central baseline:** Telar Otragh Lab Shared Engineering System v1.0.0 — approved SHA `66d6cc02784a8145c165dcae26908dd74da2dedc`  
**Latest portfolio/reconciliation evidence:** PR #20 merged as `78ede032c15141f5616699cd6e6210ae526b91be`

This register records verified repository boundaries and portfolio adoption status. The central policy baseline is approved; each project remains responsible for its own implementation, evidence, client approvals and local adoption.

## 1. Verified repository inventory

| Project | Repository | Visibility / access | Default branch / inspected SHA | Current evidence and status |
|---|---|---|---|---|
| Engineering System | `telar-lab/engineering-system` | Private; admin/push | `main` (re-read live before acting) | POL-00–POL-18 approved and merged. Approved v1.0.0 baseline commit `66d6cc02784a8145c165dcae26908dd74da2dedc` remains the immutable policy reference; portfolio audit PR #18 merged as `e4a6fb02bb5b4f7391a3dea3e95ecf2179d06a03`; process-deviation reconciliation PR #20 merged as `78ede032c15141f5616699cd6e6210ae526b91be`, with post-merge Documentation Quality run #48960088338 passed. |
| Dama Gostar / HM-SERVICE-001 | `telar-lab/hossein-mahdavi-services` | Private; admin/push | `main` / `c9b5959aa74319f3e535bcc4b1a6d50b6081d6fa` | Documentation and design baseline on main. Draft PR #45 contains the first Next.js frontend foundation; exact-head Web Quality run #48950483920 passed on SHA `4676b33f0aabbeacb82118ca68beee6a45ae6b87`. PR #37 documentation workflow passed on SHA `801d4fe87345cf8c6966e64db3c01c8072e3dd01`. PRs #37, #38, #43 and #45 are open; #45 is Draft. No Production authorization. |
| Sania Elevator | `telar-lab/sania-elevator-platform` | Private; admin/push | `main` / `6c6c5dee6c613baf473d503ff156b07abca48ab5` | Discovery/governance documentation only. No open PRs, no workflow files in inspected main tree, no implementation source. Client Discovery responses pending; MVP, stack, price, timeline and implementation not approved. |
| Otragh | `telar-lab/otragh` | Private; admin/push | `main` / `4384f04ef1d15c49d7907fb74c78710365d78b42`; `develop` / `59e0292d3c8a03f98f8b68ff7249ac6f78b7a1d3` | Production product; many branches and 10 open PRs observed. Owner-directed pause remains controlling. Read-only snapshot only; no audit, merge, issue change or implementation action performed. |
| Banoye Shomal — candidate A | `Mohammad-GoliTalari/banoye-shomal-web` | Public; connected account read-only | `main`; repository size reported 0 | Same-name candidate; not established as canonical. No write permission in connected GitHub session. |
| Banoye Shomal — candidate B | `Mohammad-Goli-Talari/banoye-shomal-web` | Public; connected account read-only | `main`; repository size reported 1719 | Same-name candidate; not established as canonical. No write permission in connected GitHub session. |
| ResearchOS | No verified company repository mapping | Search returned multiple unrelated repositories | Not established | No repository is selected by name similarity. The project profile remains the only verified internal product-context record. |
| Sheypoor Shomal | No repository match found in current search | Not established | Not established | Identity, approved scope and repository mapping remain unresolved. |
| Hossein Mahdavi (separate profile) | No separate repository mapping | Not established | Not established | Do not merge this profile with Dama Gostar without verified project/client relationship. The Dama repository itself is mapped to HM-SERVICE-001. |

## 2. Project boundaries

- Product source, customer data, issues, secrets, environments and deployment credentials stay in their owning project.
- Shared standards are maintained only in `engineering-system`; project implementation and evidence remain in the project repository.
- Otragh's Laravel, payment, SMS, cPanel, deployment and operational topology must not be generalized to another project.
- Sania scope must come from authorized Discovery evidence, not competitor assumptions.
- Dama Gostar/Hossein client facts and assets must not be reused elsewhere without permission.
- A repository found by name similarity is only a candidate until owner, identity and authority are verified.

## 3. Branch protection and merge controls

Fresh GitHub branch metadata reads on 2026-12-12 show `protected=false` for:
- `engineering-system/main`
- `hossein-mahdavi-services/main`
- `sania-elevator-platform/main`
- `otragh/main`

The Otragh branch inventory also showed `develop` and sampled feature/documentation branches unprotected. The two Banoye candidates are read-only to the connected session; no branch protection claim is made for them.

All known `telar-lab` repositories in this audit are private under the owner-confirmed GitHub Free plan. Native branch protection/rulesets are not available as an enforceable control for those private repositories under the current plan. The approved manual compensating procedure is defined in `docs/18-branch-protection-and-merge-policy.md`. These controls are not platform-enforced and do not prevent an owner/admin bypass.

## 4. Portfolio audit outcomes

The read-only baseline audit is recorded in `docs/adoption/2026-12-12-portfolio-baseline-audit.md`.

| Project | Outcome | Reason / next gate |
|---|---|---|
| Dama Gostar | PARTIAL | Strong documentation baseline and active frontend foundation PR; local control/dependency/event/handoff records and current architecture/hosting/QA evidence need reconciliation. |
| Sania Elevator | PARTIAL | Discovery governance and handoff records exist; local project profile/control/dependency mapping and CI evidence are incomplete; client responses remain pending. |
| Otragh | NOT ASSESSED | Explicit owner-directed pause; no project work performed. |
| Banoye Shomal | BLOCKED | Two similarly named candidate repositories, no canonical mapping, and read-only permissions. |
| ResearchOS | BLOCKED | No verified repository mapping; search results are unrelated/ambiguous. |
| Sheypoor Shomal | BLOCKED | No repository match or verified identity/scope in current evidence. |
| Hossein Mahdavi (separate profile) | BLOCKED | Relationship to Dama Gostar and any separate scope/repository unresolved. |

No project is declared PASS or compliant.

## 5. Pilot selection — portfolio-based

Two complementary bounded pilots are selected from the observed portfolio:

1. **Dama Gostar — delivery-engineering adoption pilot.** It is the only currently active, non-paused client implementation candidate with a concrete Project ID, canonical repository, detailed requirements/design documents and a live application-foundation PR. Pilot scope is repository adoption, architecture/hosting/CI/QA traceability and controlled frontend/API delivery. Project changes remain in the Dama repository and its dedicated workflow. R2 controls apply to auth, personal data, API and persistence work. Production remains separately gated.
2. **Sania Elevator — discovery-governance adoption pilot.** It has a real canonical repository and mature discovery/governance preparation, but client responses and MVP approval are pending. Pilot scope is validating intake, evidence, requirements, decisions and project-local registers before implementation. No feature implementation is authorized.

Otragh is excluded while paused despite its production complexity. Banoye Shomal, ResearchOS and Sheypoor Shomal are not pilot candidates until repository identity and authority are verified. These pilot choices are learning scopes, not a company-wide architecture or technology default.

## 6. Freshness and audit limits

Before acting on any branch, PR, workflow or project status:
1. Fetch current repository metadata and branch HEAD.
2. Fetch current PR head/base SHA and state.
3. Fetch latest relevant workflow run and jobs.
4. Read current project profile/status and linked Issue.
5. Update the register through a reviewed change when status materially changes.

This audit used GitHub repository metadata, branch inventories, repository trees, selected project documents, open PR metadata and exact-head workflow evidence available on 2026-12-12. It did not execute local builds, tests, security scans, runtime checks, database checks, staging tests, client interviews or production verification. It did not inspect secrets or customer data. Outcomes are preliminary baseline dispositions, not final compliance certification.

## 7. Approved central baseline reference

- Version: Telar Otragh Lab Shared Engineering System v1.0.0.
- Policy approval: POL-00 through POL-18 accepted on 2026-12-12.
- Immutable approved baseline SHA: `66d6cc02784a8145c165dcae26908dd74da2dedc`.
- PR #18 portfolio audit merge SHA: `e4a6fb02bb5b4f7391a3dea3e95ecf2179d06a03`. PR #20 process-deviation reconciliation merge SHA: `78ede032c15141f5616699cd6e6210ae526b91be`.
- Post-merge Documentation Quality run #48959711439 passed on PR #18 merge SHA `e4a6fb02bb5b4f7391a3dea3e95ecf2179d06a03`. The three subsequent bookkeeping commits are recorded as an unplanned process deviation in Issue #19. PR #20 reconciled the record and passed exact-head run #48960028866; post-merge run #48960088338 also passed on PR #20 merge SHA `78ede032c15141f5616699cd6e6210ae526b91be`.
- GitHub tag/release object: not published; projects must pin the approved immutable SHA and label it `Approved baseline — untagged`.


## 8. Live central repository verification — 2026-12-12

The following is a live central-repository verification addendum; it does not refresh the project-specific repository snapshots in Sections 1–6:

- Live `engineering-system/main` at this follow-up verification: `0fa89419c6a5965b3920a72350006d34ce23c131` (PR #23 merge SHA; verified from GitHub branch API). PR #22 merge checkpoint: `008def25342e54f38bb40cc9a75a0f9bd5a17e89`; PR #21 checkpoint: `bfc718183bde4e68ac41dd1c8292a2fa760fd694`.
- PR #21 merged at that exact main SHA. PR #21 exact-head Documentation Quality run #48960310291 passed on `66def594f6ee79be10d5b8b17fd33dc209551be0`; post-merge Documentation Quality run #48960363117 passed on live main.
- The immutable approved policy baseline remains `66d6cc02784a8145c165dcae26908dd74da2dedc`; it is not the same as the current main SHA.
- `main.protected=false`; manual controls remain compensating process, not GitHub-enforced protection.
- Issue #3 and Issue #16 remain OPEN because pilot execution and project-local adoption evidence remain incomplete. Their closure gates are consolidated in [Central Readiness and Closure Gates](27-central-readiness-and-closure.md).
- PR #18, #20, #21, #22 and #23 are merged. PR #22 adds central readiness and closure gates (exact-head #48963549482; post-merge #48964080537). PR #23 synchronized the central register/event log with the PR #22 merge (exact-head #48964171867; post-merge #48964198988). PR #21 completed the final documented closure of the direct-push deviation reconciliation; historical commits remain explicitly identified as unreviewed direct pushes, not retroactively validated.
- Project-specific rows above remain dated audit observations and must be refreshed in each project's dedicated workflow before implementation decisions.


## 9. Project adoption refresh — Dama Gostar / HM-SERVICE-001 — 2026-12-12

The initial portfolio audit in Sections 1–6 remains a dated snapshot. The following project-local adoption update was verified after that snapshot:

- Canonical repository: `telar-lab/hossein-mahdavi-services`; current main SHA: `7a9251fce64948454b7a66eb9c5fb9ce48b5b3fe`.
- PR #37 merged ADR-0001 and documentation-quality CI as `1220bf834439c275330ee4f72526fd88bbd9048a`; exact-head run #48833900582 and post-merge run #48964568665 passed.
- PR #46 merged project-local adoption records as `2ef150310348c7b585989d79f9edb0cfd68868ef`; exact-head run #48964921908 and post-merge run #48965037651 passed.
- PR #47 merged the refreshed handoff and event-log evidence as `7a9251fce64948454b7a66eb9c5fb9ce48b5b3fe`; exact-head run #48965117288 and post-merge run #48965166007 passed.
- Project Profile, Control Register, Dependency Register, Event Log and Current Handoff now exist on the project main branch. Audit outcome remains PARTIAL; adoption records do not prove all controls are Verified.
- Project main remains unprotected (`protected=false`). PR #45 remains Draft/open; Web Quality run #48950483920 passed on its exact head, but the branch has no package lockfile and no browser/accessibility QA evidence.
- Issue #42 / PR #43 contract decisions, Issue #35 / PR #38 UX review, open content PRs #32/#34/#41, hosting verification and operations readiness remain material dependencies.

This update does not close central Issue #3: Dama still needs the authorized R1 end-to-end change, R2 tabletop/sandbox exercise and retrospective. It does not close Issue #16: Sania and the remaining portfolio mapping/adoption work are still outstanding.

## 10. POL-20 adoption status — 2026-12-18

This live addendum tracks adoption of the central Agent Operating, Documentation-First and API Efficiency Standard. It does not replace the dated audit snapshots above.

- Central Engineering System: POL-20 v1.0.0 recorded APPROVED/EFFECTIVE in Policy Register v1.5.0. Central implementation is in [PR #41](https://github.com/telar-lab/engineering-system/pull/41), open/unmerged at head `aea6ca0ea3a502cee93b321a5674d610f5619d7d`. Documentation Quality run #310 (`50380193630`) failed before runner allocation: job metadata reports `runner_id=0`, empty runner name and `steps=[]`; no validation steps ran. Root cause of runner allocation failure is not verified. No CI PASS is claimed.
- Dama Gostar / HM-SERVICE-001: local AGENTS, docs index, handoff and event log updated in [PR #58](https://github.com/telar-lab/hossein-mahdavi-services/pull/58), open/unmerged at head `b41973eaafcab62ae3d4a017585eaf8f1f594bd9`. Documentation Quality run #527 (`50380623737`) likewise failed before runner allocation with `runner_id=0` and `steps=[]`; no validation steps ran. Project conformance remains PARTIAL.
- Sania Elevator: local AGENTS, AI Agent Handoff, README, project status and event log updated in [PR #5](https://github.com/telar-lab/sania-elevator-platform/pull/5), open/unmerged at head `ee65037913e91a2884bfbce81f146d67e0337b70`. No PR workflow runs were returned for this head; no automated validation is claimed. Discovery-only scope and client approval gates remain unchanged.
- Otragh / OTRAGH-CORE remains PAUSED under explicit owner direction; no repository changes were made as part of this adoption pass.
- ResearchOS still has no verified canonical company repository mapping; no repository was selected by name similarity and no local repository change was attempted.

Central policy approval is not project adoption. Each local PR requires its own review, valid checks or documented compliant alternative, merge and follow-up conformance evidence. No PR listed here is merged.

## 11. 2026-12-26 dated register reconciliation

Verified live on 2026-12-26 ~13:20–13:50 UTC after a fresh mirror fetch and GitHub API read; historical sections above are preserved unchanged.

| Project | Verified live heads (2026-12-26) | CI / runner status |
|---|---|---|
| Engineering System | `main` `c288b1c804a54cff217023d4a1d126bec7b0ca96` | `docs-quality.yml` hosted `ubuntu-latest`. Disabled dedicated runners: Mac role ID 22 `telar-mac-engineering-system`; MSI role ID 21 `msi-wsl-engineering-system` (offline, `telar-msi` added). |
| Otragh | `main` `90f26b6563f44e16d7bb245122b915c308a35213`; `develop` `3d9591e9ab76050074478631a436d9fceb2a79e6` | main 7 / develop 10 workflows, all GitHub-hosted; PR #304 merged to main (`23722db6...`), PR #303 merged to develop (`bd4c20ff...`), PR #301 merged (`5c844ca1...`) trusted-ref restrictions, PR #69 closed/unmerged customer-source fix unrelated to CI. Disabled dedicated runners: Mac role ID 23 `telar-mac-otragh`; MSI role ID 22 `msi-wsl-otragh` (offline, `telar-msi`); legacy online runner 21 `telar-private-ci-otragh` remains. |
| Hossein Mahdavi / Dama Gostar | `main` `a03d92b...` | `docs-quality.yml` still runs on `[self-hosted, linux-ci, hossein-mahdavi-services]` — GHU-11 violation; hosted fix in open Draft PR #71, unmerged; legacy online runner 22 `telar-private-ci-dama` matches those labels. Disabled dedicated runners: Mac role ID 23 `telar-mac-hossein-mahdavi-services`; MSI role ID 21 `msi-wsl-hossein-mahdavi-services` (offline, `telar-msi`). |
| Sania Elevator | `main` `095e877...` | `docs-quality.yml` hosted `ubuntu-24.04`. Disabled dedicated runners: Mac role ID 22 `telar-mac-sania-elevator-platform`; MSI role ID 2 `msi-wsl-sania-elevator-platform` (offline, `telar-msi`). |

No repository merge, deployment, release, visibility change or workflow reroute occurred during this reconciliation. Full evidence: [2026-12-26 dual-workstation hardening report](operations/2026-12-26-dual-workstation-hardening-and-runner-readiness.md).

Late update (~14:20 UTC): the legacy Hossein (ID 22) and Otragh (ID 21) runner registrations were deleted via the GitHub API; the late evidence addendum records the refreshed runner state.

2026-12-30 update: legacy `linux-ci`/`msi` labels were removed from all four MSI registrations and six stale self-hosted workflow registrations were disabled; Hossein `main` remains self-hosted pending PR #71 owner approval. See [2026-12-30 infrastructure closure](operations/2026-12-30-infrastructure-closure.md).

2026-12-30 supplemental update (15:10 UTC): independent hosted-only Draft PR #101 (`ci/68-main-docs-quality-hosted`, head `ecd043e5ba9ae3b1fd380703760e866164f025b1`) adds a second Hossein fix candidate; exact-head Documentation Quality run `52772145586` / job `163339386499` passed on hosted `ubuntu-24.04` at 14:39:55–14:40:01 UTC. PR #101 remains Draft/open/unmerged because Vercel Git integration still targets Production from `main` (PR #71 remains separate Draft/open with Vercel check failure; Issue #68 open). The broad `otragh` label was removed from Otragh repo-scoped runners IDs 22/23 at 14:42 UTC; 14:51 UTC reconciliation found zero historical workflow jobs matching any of the eight offline dedicated runners across 58/468/141/16 refs. Ubuntu administrator cleanup/archive and system-logrotate packages are staged (unit restart loop NRestarts=428, sudo blocked); Mac Stage A review/fixes are complete (pinned host key, strict checking, MCP readiness wait, installer preflight, updated README and Stage B runbook) with Stage B blocked on administrator maintenance window. See [2026-12-30 infrastructure closure](operations/2026-12-30-infrastructure-closure.md) §8.

2026-12-31 recovery/cutover attempt update (12:18 UTC): [2026-12-30 infrastructure closure](operations/2026-12-30-infrastructure-closure.md) §11 records verification-only progress. Legacy Otragh unit still restart-looping (NRestarts 135; `Runner.Listener` ~101–104% CPU per ~18 s cycle; deleted registration); active Otragh run `52962798918`/job `163979533070` used hosted `ubuntu-24.04` runner `GitHub Actions 1000006333`, all eight dedicated runners remain offline/busy=false; OpenCode/tunnel/MCP health re-test UP. Ubuntu `sudo -n` rc=1 (interactive auth required) blocks stop/disable/mask and system logrotate install; Mac `sudo -n -l` requires a password and no maintenance window/physical console exists, blocking Stage B (canonical VM still started; no clone backup/keys/LaunchDaemons/cutover; Ubuntu host is a QEMU guest inside the canonical VM, so Stage B must run from Mac/out-of-VM admin session); Phase 3 tuning and Phase 4 cold boots/iPhone/network tests remain BLOCKED/NOT TESTED. No production, service, VM/config, secret, or merge change; PR #52 docs/CI updated and PR remains unmerged.

2026-12-31 urgent mission Stage 1 update (12:01 UTC): read-only baseline/diagnosis recorded in [2026-12-30 infrastructure closure](operations/2026-12-30-infrastructure-closure.md) §10. Mac QEMULauncher PID 894 consumed 68–213% host CPU (earlier 170–253%) for an 8-vCPU/4 GiB UTM VM on an 8-thread Mac; guest legacy Otragh unit restart-looped every ~28 s because its GitHub registration was deleted (NRestarts 10→81; ~8–14 s CPU per ~18 s run). `TALAppsToRelaunchAtLogin` repopulated again by 11:58Z with Firefox/Finder/UTM, and user LaunchAgent `com.telar.utm-autostart` hidden Launch Services launch crashed UTM 4.7.5 with `NSInternalInconsistencyException [self canBecomeMainWindow]` at 11:24:16Z; the script timed out at 11:28:20Z and the VM started only after a separate Dock/AppleEvent activation at 11:29:27Z. No production change, Stage B action, key/Keychain/authorized_keys change, VM/backup edit, workflow/runner change, or merge occurred; Ubuntu `sudo -n` still blocked and system logrotate absent. Status remains PARTIAL with GUI/performance fixes, Stage B, two physical no-login cold boots, iPhone Wi-Fi/Cellular, network recovery, Ubuntu admin cleanup, MSI/WSL2, and Notion BLOCKED/NOT TESTED.

2026-12-31 comprehensive mission update (12:46 UTC): [2026-12-30 infrastructure closure](operations/2026-12-30-infrastructure-closure.md) §12 records the re-audit and two successful user-level recovery tests. Mac `sudo -n` rc=1 (password required) and Ubuntu `sudo -n` rc=1 (interactive auth required); health/tunnel/MCP UP with exact key fingerprints verified; tunnel SSH PID 482→1976 and MCP Node PID 481→2000 restarted automatically by existing user LaunchAgents with MCP `initialize` OK through `127.0.0.1:18766`. Canonical VM `6C3BA266...` remains started on `vmnet-shared`; all eight dedicated runners offline/busy=false; PR #52 OPEN/unmerged, PR #101/#71 Draft/open/unmerged unchanged. Otragh NRestarts 213 and system logrotate absent; Stage B, vCPU/RAM tuning benchmark, two physical no-login cold boots, real iPhone Wi-Fi/Cellular and network recovery, MSI/WSL2, and Notion remain BLOCKED/NOT TESTED. No production, service, VM/config, secret, workflow/runner or merge change.

2026-12-31 supplemental update (11:38 UTC): Mac GUI audit identified loginwindow persistent-app restoration (`TALAppsToRelaunchAtLogin`) as the boot/session GUI launch source; active loginwindow repopulated the list after both delete and explicit empty-array writes, including again at 11:34 UTC on 2026-12-31, so clearing is defense-in-depth only and Stage B must clear immediately before physical power-off and verify after the no-login cold boot. Staging hardened (`ExitTimeOut`, installer loginwindow backup/empty-array/log pre-creation/key checks, wrapper duplicate-lock exit 1, `rotate-logs.sh` `.log/.out/.err`/audit coverage) and copy-level headless tests validated pinned host key, direct `qemu-headless-launcher` process/port/stop behavior, duplicate/lock refusal, and QMP stop fallback; these remain process/network/stop validation only, not no-login acceptance. Read-only recheck at 11:36-11:38 UTC: all eight dedicated runners offline/busy=false, queued 0, six workflows `disabled_manually`; two transient Otragh PR runs used hosted `ubuntu-24.04` only; Ubuntu `sudo -n` blocked, `logrotate` absent, legacy units still enabled, user timers active; PR #101 Draft/open, PR #71 Draft/open/`UNSTABLE`; PR #52 remains open/unmerged. See [2026-12-30 infrastructure closure](operations/2026-12-30-infrastructure-closure.md) §9.

2026-12-31 administrator handoff package update (13:42 UTC): the repository now contains `ops/admin-handoff-20261231/` with Persian `README.fa.md`/`RISKS.fa.md`, `MANIFEST.sha256` (33 entries; manifest SHA-256 `0d7f0baa2b3a95e391b259b90e43fe854bc0c11f6ed48927b8747ab18bf81fa5`), modular Mac 00–91 scripts and Ubuntu scripts including fail-closed GitHub job preflight before legacy runner stop/mask, logrotate install/rollback, restricted key install, and standalone `run-all-ubuntu.sh`. Package copies delivered to Mac `/Users/quy/telar-mac-agent/admin-handoff-20261231/` and Ubuntu `/home/ciadmin/admin-handoff-20261231/`; staging scripts updated with backups. Read-only Mac and Ubuntu preflight PASS; all syntax/plist/manifest checks PASS. No privileged execution, merge, deployment, Production/Vercel change, secret creation, or runner/workflow change occurred; Otragh legacy unit remains restarting (`NRestarts` 393), logrotate and restricted tunnel key still absent, canonical VM still started. See [2026-12-30 infrastructure closure](operations/2026-12-30-infrastructure-closure.md) §13.

2026-12-31 13:43 UTC package CI/state confirmation: package commit `8599edad39a94e49365cf61a5f2b04a6dc5eacd1` passed exact-head hosted Documentation Quality run `52974997720` (`success`, `ubuntu-latest`, 13:41:28–13:41:32Z); PR #52 remains OPEN/non-Draft/CLEAN/MERGEABLE/unmerged. PR #101 Draft OPEN CLEAN head `ecd043e5...`, PR #71 Draft OPEN UNSTABLE head `dcdc077b...`; all eight dedicated runners offline/busy=false, no active runs, workflow disabled states unchanged. No merge or privileged change.

2026-12-31 14:10 UTC post-handoff package fixes: fixed `mac/30-backup-vm.sh` (`config.plist` case + `plutil -lint`, physical-path canonical detection, MODE-based destination suffix), `mac/40-verify-backup.sh` (stale `VERIFY_PASSED` removed before re-verification; fail-closed on manifest failure), `mac/50-restore-test.sh` (waits for real guest `ssh-ed25519` host key instead of open QEMU hostfwd port; stops real wrapper PID), `mac/80-postinstall-verify.sh` (waits for real guest host key + MCP before process assertions), `ubuntu/10-stop-disable-mask-legacy-runners.sh` (blocks active/queued `self-hosted` jobs; pipe-delimited job parsing), `ubuntu/20-install-logrotate.sh` (candidate validation before atomic replace), and `RISKS.fa.md`. All shell/Python/plist/manifest checks pass; `MANIFEST.sha256` 33 entries, manifest SHA-256 `f5b40ed0e3511d6744054bb81544bf5f4e4775f2e00113257909b7e24c1b4c63`. Synced to Mac and Ubuntu copies; no privileged execution or merge. See [2026-12-30 infrastructure closure](operations/2026-12-30-infrastructure-closure.md) §13.5.

2026-12-31 14:14 UTC post-fix confirmation: package `MANIFEST.sha256` SHA-256 `f5b40ed0e3511d6744054bb81544bf5f4e4775f2e00113257909b7e24c1b4c63` verified on repo, Mac `/Users/quy/telar-mac-agent/admin-handoff-20261231/`, and Ubuntu `/home/ciadmin/admin-handoff-20261231/` copies; Mac and Ubuntu read-only preflights PASS; commit `cfdc2007d003c80020e6379b168a747c6a924e0b` passed exact-head hosted Documentation Quality run `52979696636` (`success`). Live checks: PR #52 OPEN/non-Draft/CLEAN/MERGEABLE/unmerged; PR #101 Draft OPEN CLEAN, PR #71 Draft OPEN UNSTABLE; all eight dedicated runners offline/busy=false; active Otragh jobs hosted-only (`ubuntu-24.04`), no legacy/self-hosted dependency; canonical VM still started under UTM GUI on `vmnet-shared`; Otragh legacy unit NRestarts 501; no privileged/service/VM/key/runner/workflow/merge change.

2026-12-31 16:50 UTC network decision and second package review: headless architecture keeps QEMU user networking (`-netdev user,id=net0,hostfwd=tcp:127.0.0.1:2222-:22`); custom launcher lacks `com.apple.vm.networking` entitlement (only hypervisor/jit), so `vmnet-shared` depends on UTM's entitled/helper path, while user-net is self-contained and matches pinned `[127.0.0.1]:2222`. iPhone access stays via Ubuntu OpenCode remote/OpenTunnel (`remoteAccepted=true`, route `1f29d643bc82a668`, outbound HTTPS to Cloudflare), independent of guest LAN IP; previous `vmnet-shared` was Mac-internal bridge only. Package hardened: `70` pinned fingerprint precheck + automatic `80` verify before install success with shared rollback; `90` stops new jobs/waits wrapper, restores agent files before restoring/bootstrapping old plists; `50` early-failure cleanup by unique `--state-dir`; `80` waits 90 s for tunnel SSH; wrapper default 4 vCPU (overridable); `ubuntu/30` restores prior `authorized_keys` on sshd/forwarding/verification failure; README/RISKS add network decision and one-Mac-session + one-Ubuntu-session runbook. All 23 shell scripts `bash -n`, Python/plist parse, manifest 33 entries SHA-256 `b76a52ea96633146e9ce583e7b55bd925358b97b30d4a90154e433f0a16556f3`, verified on repo/Mac/Ubuntu copies. Commit `8b3408d35e51c4c88f3baab4a4e34c8bca7c0b9f` passed exact-head hosted Documentation Quality run `53002599963` (`success`, 16:48:15–16:48:20Z). Canonical VM still started under UTM GUI on `vmnet-shared`; privileged execution and physical acceptance remain BLOCKED/NOT TESTED; no service/VM/key/runner/workflow/merge/Production change. See [2026-12-30 infrastructure closure](operations/2026-12-30-infrastructure-closure.md) §13.6.
