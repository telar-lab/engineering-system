# New Repository Bootstrap Examples

Templates referenced by [docs/40-new-repository-bootstrap-standard.md](../../docs/40-new-repository-bootstrap-standard.md). Copy and adapt per repository; never add real tokens or secrets.

- `.github/workflows/docs-quality.yml.example` — base GitHub-hosted docs workflow.
- `provision-runner.sh.example` — dry-run-by-default runner registration template (requires existing repo; token kept in mode-600 temp file and deleted).
- `check-runner.sh.example` — disabled/healthy runner state check.
- `runner-unit.service.example` — systemd unit template to install disabled/inactive.
- `handoff-current.md.example` — handoff baseline.
- `event-log-entry.md.example` — append-only event row template.
