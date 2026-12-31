# Dated Addendum — Bootstrap (2026-12-26)

**Source documents:** `docs/33-shared-toolchain-and-bootstrap.md` (branch `feat/dual-workstation-engineering-standard-2026-12-23`), `project-bootstrap/README.md` on `main`.

**Addendum:** The permanent new-repository standard is now [docs/40-new-repository-bootstrap-standard.md](../../40-new-repository-bootstrap-standard.md), with repeatable templates under `bootstrap/new-repo/`: base GitHub-hosted docs workflow, runner provisioning script that is dry-run by default and verifies repository existence, token-safe `trap` cleanup, disabled runner unit template, health check, handoff and event-log templates. It registers only `telar-mac`/`telar-msi` repository-scoped names/labels for existing repositories, leaves services disabled under GHU-11, and forbids creating runners for nonexistent repositories or storing tokens in docs/logs.
