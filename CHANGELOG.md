# Changelog

All notable changes to `go-agent-skills` are documented in this file.

## [1.2.1] - 2026-12-14

### Fixed

- `go-interfaces-and-design` checklist no longer contradicts Rule 9: interfaces are sized by what the consumer calls, not a fixed 1-2 count (EN + JA).
- `go-interfaces-and-design` Rule 8: explicit ban/allow sentence so a handler's narrow consumer-side interface is allowed, while a `services/` layer or a whole-service re-declaration is not (EN + JA).
- `go-interfaces-and-design` Rule 9: split oversized interfaces by concern (login, OTP, passkey, session), not reader/writer (EN + JA).
- `go-interfaces-and-design` Rule 8: wrong-shape and right-shape handler examples now shown together as concrete code (EN + JA).
- Discoverability: `go-interfaces-and-design` and `go-project-layout` descriptions and README rows (EN + JA) now mention handler/service separation, package/file concerns, and thin `main`.
- `go-http-production` Rule 6 trimmed to a title plus pointer to `go-interfaces-and-design` Rule 8, so rule text is not duplicated (EN + JA).
- `docs/RULE_OWNERSHIP.md` records the handler rule's pointers in the Notes column ("Cross-referenced by"), matching the existing convention.

## [1.2.0] - 2026-12-14

### Added

- Separation-of-concerns rules in `go-project-layout` (EN + JA): one idea per package with dependencies pointing toward the domain (Rule 5), one concern per file and per `_test.go` (Rule 6), and a thin `main` limited to entry, dispatch, wiring, and exit (Rule 7).
- Separation-of-concerns rules in `go-interfaces-and-design` (EN + JA): handlers parse, call, respond with orchestration in a concrete domain service (Rule 8), and interface size follows the consumer's actual calls with store interfaces defined in the domain package (Rule 9).
- Handler-thinness pointer rules in `go-http-production` and `go-echo` (EN + JA), owned by `go-interfaces-and-design` Rule 8.
- `docs/RULE_OWNERSHIP.md` rows for the five new rules.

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
