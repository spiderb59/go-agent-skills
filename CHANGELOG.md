# Changelog

All notable changes to `go-agent-skills` are documented in this file.

## [1.1.0] - 2026-12-14

### Added

- Closed-set enum rule (typed string + `Valid()`, runtime-editable sets are tables) and blank identifier rule in `go-style-and-naming` (EN + JA).
- Type-switch/assertion restraint and earned-only generics rules in `go-interfaces-and-design` (EN + JA).

## [1.0.0] - 2026-12-07

### Added

- **House Decisions & Governance**: `docs/decisions.md` + `docs/decisions.ja.md` (D1–D10 + source precedence ladder), `docs/RULE_OWNERSHIP.md`, `docs/glossary-ja.md`, and `docs/evals.md`.
- **10 Core Go Skills (EN + JA)**: `go-style-and-naming`, `go-error-handling`, `go-context` (+ `scripts/check_ctx.py`), `go-concurrency`, `go-interfaces-and-design`, `go-testing`, `go-project-layout`, `go-logging`, `go-quality-gates` (+ `scripts/check_go_version.py`), and `go-security`.
- **10 Stack Go Skills (EN + JA)**: `go-http-production`, `go-echo` (pinned to Echo v5), `go-pgx-deep`, `go-sqlc-workflow`, `go-migrations-goose`, `go-postgres-testing`, `go-vue-spa-integration`, `go-docker-delivery`, `go-observability`, and `go-config`.
- **Tooling & Distribution**: `scripts/validate.py` stdlib validator, GitHub Actions CI, and plugin manifests for Claude Code, Cursor, Antigravity, Copilot, Codex, Windsurf, and `npx skills`.
- **Behavioral Evaluations**: Evals A–E executed in isolated subagents with recorded transcripts in `aidlc-docs/evals/`.
