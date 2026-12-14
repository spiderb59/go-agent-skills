# Rule Ownership (`RULE_OWNERSHIP.md`)

Every normative rule belongs to **exactly one** skill. Other skills may cross-reference the owning skill, but must not restate or redefine the rule.

| Rule / Topic | Owner Skill | Notes |
| :--- | :--- | :--- |
| `gofmt` / `goimports` formatting | `go-style-and-naming` | |
| `MixedCaps`, initialisms, receiver & package naming | `go-style-and-naming` | |
| Doc comments & package comments | `go-style-and-naming` | |
| Closed sets as typed string constants + `Valid()` | `go-style-and-naming` | |
| Blank identifier discipline | `go-style-and-naming` | |
| Stdlib `errors` (`%w` vs `%v`, `errors.Is`/`As`/`Join`) | `go-error-handling` | D5 |
| Error string casing/punctuation, `Err`/`Error` naming | `go-error-handling` | |
| Typed-nil error trap & `panic` boundaries | `go-error-handling` | |
| Handle-once rule (never log and return) | `go-error-handling` | Cross-referenced by `go-logging` |
| `ctx` first parameter, never in struct, never nil/stored | `go-context` | |
| Cancellation, deadlines, typed `context.Value` keys | `go-context` | |
| Channel size `0` or `1` rule | `go-concurrency` | D9 |
| `errgroup.WithContext` + `SetLimit` default | `go-concurrency` | D9 |
| Documented goroutine lifetimes & stop mechanisms | `go-concurrency` | D9 |
| Mutex zero-value, non-copying, non-embedding; typed atomics | `go-concurrency` | |
| Consumer-side small interfaces (`1`–`2` methods) | `go-interfaces-and-design` | D10 |
| Accept interfaces, return concrete types | `go-interfaces-and-design` | D10 |
| Functional options threshold & struct embedding | `go-interfaces-and-design` | |
| Manual constructor injection (no Wire/dig/fx/globals/`init`) | `go-interfaces-and-design` | D8 |
| Comma-ok assertions / type-switch restraint | `go-interfaces-and-design` | |
| Earned-only generics | `go-interfaces-and-design` | |
| Handler = parse, call, respond; orchestration in a concrete domain service | `go-interfaces-and-design` | Cross-referenced by `go-http-production` (Rule 6) and `go-echo` (Rule 6) |
| Interface size follows the consumer's actual calls; store interfaces live in the domain | `go-interfaces-and-design` | Extends Rule 1; D10 stays the target |
| Table-driven subtests + `go-cmp` default | `go-testing` | D7 |
| Test naming, `t.Helper()`, benchmarks, fuzzing, `synctest` | `go-testing` | D7 |
| Coverage as diagnostic info (no mandated percentage) | `go-testing` | D7 |
| Progressive module layout (`internal/`, `cmd/`, no `pkg/`) | `go-project-layout` | D1 |
| `main` wires, libraries do not import `main` | `go-project-layout` | |
| Package = one idea; dependencies point one way toward the domain | `go-project-layout` | Defers to `go-sqlc-workflow` Rule 4 / D2 on generated types and db tags |
| File = one concern per package file (and per `_test.go`) | `go-project-layout` | |
| `main` stays thin: entry, dispatch, wiring, exit | `go-project-layout` | Extends Rule 3 |
| `log/slog` structured JSON to `stderr`, levels & attrs | `go-logging` | D6 |
| Errors logged as `slog` attrs, not format strings | `go-logging` | D6 |
| `golangci-lint` curated linter set & pre-push gate order | `go-quality-gates` | D7 |
| Go version sync across `go.mod`, `Dockerfile`, and CI | `go-quality-gates` | |
| Boundary input validation & `govulncheck` hygiene | `go-security` | |
| Parameterized SQL / no string-concatenated queries | `go-security` | |
| TLS defaults & secret-free source code | `go-security` | |
| `http.Server` four timeouts (`ReadHeader`/`Read`/`Write`/`Idle`) | `go-http-production` | |
| Graceful `SIGTERM` shutdown, `/healthz` + `/readyz` | `go-http-production` | |
| Middleware order (`recover -> request-id -> logging -> timeout`) | `go-http-production` | |
| OpenAPI as HTTP contract | `go-http-production` | |
| Echo v5 route groups, middleware, `HTTPErrorHandler` | `go-echo` | D4 |
| Echo binding vs validation & `c.Request().Context()` propagation | `go-echo` | D4 |
| Single `pgxpool.Pool` in `main` & DB-oriented pool sizing | `go-pgx-deep` | D2 |
| `pgtype` mapping, `pgx.Batch`/`COPY`, `LISTEN/NOTIFY` | `go-pgx-deep` | |
| `PgError` code translation (`23505`, etc.) & per-query timeout | `go-pgx-deep` | |
| `sqlc.yaml` v2 (`pgx/v5`), goose-dir schema source | `go-sqlc-workflow` | D2, D3 |
| `sqlc` annotations (`:one`/`:many`/`:exec`/`:execrows`) & `WithTx` | `go-sqlc-workflow` | |
| `sqlc` generated-code drift check & `pgx.ErrNoRows` translation | `go-sqlc-workflow` | |
| `goose` naming, `-- +goose Up/Down`, `//go:embed` provider | `go-migrations-goose` | D3 |
| Append-only migrations & expand/contract zero-downtime pattern | `go-migrations-goose` | D3 |
| `testcontainers` + `goose` + `sqlc` store test workflow | `go-postgres-testing` | |
| DB-per-test parallel isolation & `-short` skip strategy | `go-postgres-testing` | |
| Vue Vite dev proxy & `//go:embed` SPA production serving | `go-vue-spa-integration` | |
| SPA fallback routing (non-API -> `index.html`, `/api` -> JSON 404) | `go-vue-spa-integration` | |
| Dev-only CORS, `httpOnly` cookie + CSRF auth, OpenAPI -> TS types | `go-vue-spa-integration` | |
| Multi-stage Docker build, cache mounts, `CGO_ENABLED=0`, non-root | `go-docker-delivery` | |
| `-trimpath`, `-ldflags` version stamping, `docker-compose` dev stack | `go-docker-delivery` | |
| `slog` + OpenTelemetry traces + Prometheus RED metrics | `go-observability` | |
| `pgx` tracer hooks, `pprof` behind auth, separated metrics endpoint | `go-observability` | |
| Env-based config, fail-fast startup validation, no globals | `go-config` | |
| Viper rejected as default & secret redaction in config logs | `go-config` | |
