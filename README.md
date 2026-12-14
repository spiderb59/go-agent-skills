[English](README.md) | [日本語](README.ja.md)

# go-agent-skills

Universal, stdlib-first **Agent Skills** (`SKILL.md`) for professional **Go 1.25+** development — covering core Go idioms and the full modern production stack (**Echo v5**, **pgx v5**, **sqlc**, **goose**, **testcontainers**, **Vue 3 SPA + `//go:embed`**, **Docker**, **OpenTelemetry/Prometheus**, and **env config**).

---

## Why This Pack Exists

1. **Packaging discipline**: Every `SKILL.md` is strictly `<= 225` lines, deep material lives in `references/`, mechanical rules ship checker `scripts/`, and every rule has **one** owner in [RULE_OWNERSHIP.md](docs/RULE_OWNERSHIP.md).
2. **House clarity**: Explicit architectural decisions ([decisions.md](docs/decisions.md)) with rejected alternatives and a strict source precedence ladder.
3. **White-space stack coverage**: Dedicated, version-pinned workflows for **Echo v5**, **`pgx/v5`**, **`sqlc`**, **`goose`**, **Go + Vue SPA `//go:embed` integration**, and **Docker delivery**.
4. **Bilingual parity**: Every skill ships with a synchronized Japanese twin (`SKILL.ja.md`) using a fixed glossary ([glossary-ja.md](docs/glossary-ja.md)).

> **Translation Sync Rule**: Any PR that modifies a `SKILL.md` must update its `SKILL.ja.md` twin in the same PR.

---

## Skill Catalog (20)

### Core (10)

| Skill | Scope | Twin |
| :--- | :--- | :--- |
| [go-style-and-naming](skills/go-style-and-naming/SKILL.md) | `gofmt`/`goimports`, `MixedCaps`, initialisms, receiver & package naming, doc comments, closed-set typed-string enums, blank identifier | [JA](skills/go-style-and-naming/SKILL.ja.md) |
| [go-error-handling](skills/go-error-handling/SKILL.md) | Stdlib `errors` (`%w` vs `%v`), `Err`/`Error` naming, `errors.Join`, handle-once, typed-nil | [JA](skills/go-error-handling/SKILL.ja.md) |
| [go-context](skills/go-context/SKILL.md) | `ctx` first param, never in struct, deadlines, typed `context.Value` keys (`scripts/check_ctx.py`) | [JA](skills/go-context/SKILL.ja.md) |
| [go-concurrency](skills/go-concurrency/SKILL.md) | Channel size `0`/`1`, `errgroup.WithContext` + `SetLimit`, goroutine lifetimes, mutexes, `synctest` | [JA](skills/go-concurrency/SKILL.ja.md) |
| [go-interfaces-and-design](skills/go-interfaces-and-design/SKILL.md) | Consumer-side small interfaces, accept interfaces / return concrete, manual DI, options, handler/service separation, consumer-sized interfaces, type-switch restraint, earned-only generics | [JA](skills/go-interfaces-and-design/SKILL.ja.md) |
| [go-testing](skills/go-testing/SKILL.md) | Table-driven `t.Run` subtests, `go-cmp`, `t.Helper()`, fuzzing, `b.Loop()`, diagnostic coverage | [JA](skills/go-testing/SKILL.ja.md) |
| [go-project-layout](skills/go-project-layout/SKILL.md) | Progressive layout (`internal/`, `cmd/`), no `pkg/`, package dependency direction, one concern per file, thin `main` | [JA](skills/go-project-layout/SKILL.ja.md) |
| [go-logging](skills/go-logging/SKILL.md) | `log/slog` JSON to `stderr`, static messages, error attrs, `*Context` methods | [JA](skills/go-logging/SKILL.ja.md) |
| [go-quality-gates](skills/go-quality-gates/SKILL.md) | Curated `golangci-lint` v2, `go vet`, `-race`, CI, Go version sync (`scripts/check_go_version.py`) | [JA](skills/go-quality-gates/SKILL.ja.md) |
| [go-security](skills/go-security/SKILL.md) | Boundary validation, parameterized SQL, TLS 1.2+, secrets hygiene, `govulncheck` | [JA](skills/go-security/SKILL.ja.md) |

### Stack (10)

| Skill | Scope | Twin |
| :--- | :--- | :--- |
| [go-http-production](skills/go-http-production/SKILL.md) | 4 `http.Server` timeouts, `SIGTERM` drain, `/healthz` + `/readyz`, middleware order, OpenAPI | [JA](skills/go-http-production/SKILL.ja.md) |
| [go-echo](skills/go-echo/SKILL.md) | Echo **v5** (`*echo.Context`), route groups, `HTTPErrorHandler`, `Bind`/`Validate`, `StartConfig` | [JA](skills/go-echo/SKILL.ja.md) |
| [go-pgx-deep](skills/go-pgx-deep/SKILL.md) | Single `pgxpool.Pool`, DB-capacity sizing, `pgtype`, `Batch`/`CopyFrom`, `PgError`, `LISTEN/NOTIFY` | [JA](skills/go-pgx-deep/SKILL.ja.md) |
| [go-sqlc-workflow](skills/go-sqlc-workflow/SKILL.md) | `sqlc.yaml` v2 (`pgx/v5`), `goose` schema source, annotations, `WithTx`, CI drift check | [JA](skills/go-sqlc-workflow/SKILL.ja.md) |
| [go-migrations-goose](skills/go-migrations-goose/SKILL.md) | Sequential SQL, `-- +goose Up/Down`, `//go:embed`, append-only, expand/contract | [JA](skills/go-migrations-goose/SKILL.ja.md) |
| [go-postgres-testing](skills/go-postgres-testing/SKILL.md) | `testcontainers-go` + `goose` + `sqlc`, DB-per-test parallel safety, `-short` skip | [JA](skills/go-postgres-testing/SKILL.ja.md) |
| [go-vue-spa-integration](skills/go-vue-spa-integration/SKILL.md) | Vite proxy, `//go:embed` SPA, JSON `404` for `/api/*`, `httpOnly` cookie + CSRF, OpenAPI TS | [JA](skills/go-vue-spa-integration/SKILL.ja.md) |
| [go-docker-delivery](skills/go-docker-delivery/SKILL.md) | Multi-stage BuildKit cache, `CGO_ENABLED=0`, `distroless:nonroot`, `-trimpath`/`-ldflags`, compose | [JA](skills/go-docker-delivery/SKILL.ja.md) |
| [go-observability](skills/go-observability/SKILL.md) | `slog` + OTel traces + Prometheus RED metrics, `otelpgx`, isolated `/metrics` & `pprof` | [JA](skills/go-observability/SKILL.ja.md) |
| [go-config](skills/go-config/SKILL.md) | Env-based `Config` struct, fail-fast `Validate()`, no globals, secret redaction, no Viper | [JA](skills/go-config/SKILL.ja.md) |

---

## Installation

### `npx skills` (Universal)

```bash
npx skills add spiderb59/go-agent-skills
```

### Claude Code

```text
/plugin marketplace add spiderb59/go-agent-skills
/plugin install go-agent-skills@go-agent-skills
```

### Cursor

Add the repository via `.cursor-plugin/marketplace.json` or clone into `.cursor/skills/`.

### Antigravity / Copilot / Codex / Windsurf

- **Antigravity**: Install as a plugin via `plugin.json` or copy `skills/` into `.gemini/skills/`.
- **GitHub Copilot**: Copy or symlink `skills/` into `.github/skills/`.
- **Codex / Windsurf**: Copy or symlink `skills/` into `.agents/skills/` or `.windsurf/skills/`.

---

## Validation & Behavioral Evals

```bash
python3 scripts/validate.py --min-skills 20
```

All 5 behavioral evaluations (`A`–`E`) passed in isolated clean-context subagent runs; see [docs/evals.md](docs/evals.md).

---

## About the Author

**Shital Mainali** — backend engineer based in Osaka, Japan. Builds and runs [Travel & Transit](https://travel-transit.com).

- GitHub: [https://github.com/spiderb59](https://github.com/spiderb59)
- LinkedIn: [https://www.linkedin.com/in/shitalmainali](https://www.linkedin.com/in/shitalmainali)

## License

[MIT](LICENSE)
