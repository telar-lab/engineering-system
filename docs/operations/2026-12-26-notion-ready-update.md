# Notion-Ready Update — 2026-12-26

**Status:** NOTION WRITE BLOCKED — no Notion integration or connection is available in the agent environment. Nothing was read from or written to Notion. Paste the sections below manually when an owner approves; do not claim Notion was updated.

## Page: Telar Dual-Workstation Infrastructure / 2026-12-26

- Policy: GitHub-hosted Actions remains the only project CI path (GHU-11 v1.1.0). Dedicated Mac/MSI runners are registered and kept disabled; no project workflow may use them until a new versioned owner-approved policy exists.
- Mac: user-level settlement applied to UTM startup/window handling; UTM saved state backed up; no auto-login, FileVault Off; system LaunchDaemons for MCP/tunnel/log maintenance staged and require administrator installation; no-login VM startup not feasible with current UTM/QEMU packaging; cold-boot test pending.
- Ubuntu VM: OpenCode Supervisor healthy and aligned to disk version; one OpenCode server on 127.0.0.1:49374, tunnel listener 18766, health timer active; boot recovery observed.
- Runners: four Mac-role disabled runners (`telar-mac-<repo>`, Linux x64 labels) registered for engineering-system, otragh, hossein-mahdavi-services, sania-elevator-platform; all offline with disabled/inactive units and protected credentials. Four MSI-role registrations offline; `telar-msi` label added via API; live MSI/WSL2 verification BLOCKED.
- Workflow audit: engineering-system, Otragh (main/develop), Sania are hosted-only. Hossein main `docs-quality.yml` still targets self-hosted labels; hosted fix is Draft PR #71 unmerged; legacy online runner matching those labels remains. Otragh PR #301 merged (trusted-ref secret workflow restrictions) reviewed, no deployment; Otragh PR #69 and Hossein PR #69 closed/unmerged (not used).
- Bootstrap standard: engineering-system `docs/40-new-repository-bootstrap-standard.md` and `bootstrap/new-repo/` templates ready.
- iPhone OpenCode Mobile Wi-Fi/Cellular: NOT TESTED. Live tunnel restart test: NOT TESTED. Notion update: BLOCKED (this page is ready content only).

## Evidence links (GitHub)

- `docs/operations/2026-12-26-dual-workstation-hardening-and-runner-readiness.md`
- `docs/operations/2026-12-26-addenda/README.md`
- `docs/40-new-repository-bootstrap-standard.md`
