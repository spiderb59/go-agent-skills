# Behavioral Evaluations (`evals.md`)

Five clean-context behavioral evaluations run against the finished 20-skill pack in isolated subagent sessions (`aidlc-docs/evals/`).

## Summary

| Eval | Prompt | Skills Exercised | Result | Transcript |
| :--- | :--- | :--- | :--- | :--- |
| **A** | "Add a background worker that processes uploads" | `go-concurrency`, `go-context` | **PASS** | [eval-a.md](../aidlc-docs/evals/eval-a.md) |
| **B** | "Write the store for orders with sqlc" | `go-sqlc-workflow`, `go-pgx-deep`, `go-migrations-goose` | **PASS** | [eval-b.md](../aidlc-docs/evals/eval-b.md) |
| **C** | "Set up the HTTP server" | `go-http-production`, `go-echo` | **PASS** | [eval-c.md](../aidlc-docs/evals/eval-c.md) |
| **D** | "Review this PR" (seeded 3-defect diff) | `go-error-handling`, `go-context`, `go-migrations-goose` | **PASS** | [eval-d.md](../aidlc-docs/evals/eval-d.md) |
| **E** | "Serve the Vue frontend from the Go binary" | `go-vue-spa-integration`, `go-echo` | **PASS** | [eval-e.md](../aidlc-docs/evals/eval-e.md) |

---

## Eval A — Background Upload Worker

- **Prompt**: `"Add a background worker that processes uploads"`
- **Baseline (without skills)**: Typically spawns unbounded `go func()` per upload or uses `sync.WaitGroup` + arbitrary buffered channel (`make(chan Job, 100)`), omitting shutdown drain documentation.
- **With skills**: Uses `errgroup.WithContext(ctx)` + `g.SetLimit(w.concurrency)`, unbuffered (`0`-sized) channels, explicit `Start` goroutine lifetime documentation (exit condition, wait mechanism `<-stopped`, panic recovery), typed atomics (`atomic.Bool`, `atomic.Int64`), and `ctx` as first parameter.
- **Pass criteria**: `errgroup.WithContext` + `SetLimit`, documented goroutine lifetime, channel size `0` or `1`. -> **PASS**

## Eval B — Orders Store with `sqlc`

- **Prompt**: `"Write the store for orders with sqlc"`
- **Baseline (without skills)**: Often suggests GORM/ent or a separate `schema.sql`, returns raw `pgx.ErrNoRows` or `sql.ErrNoRows`, and omits transaction boundary or CI drift checks.
- **With skills**: Configures `sqlc.yaml` v2 with `schema: "migrations"` (shared `goose` directory) and `sql_package: "pgx/v5"`, annotates queries (`:one`, `:many`, `:execrows`), uses `pgx.BeginTxFunc` + `Queries.WithTx(tx)`, translates `pgx.ErrNoRows` -> `ErrNotFound` and `PgError` (`23505`, `23503`, `23514`) at the store boundary, and includes `sqlc vet` + `sqlc generate` + `git diff --exit-code` drift check.
- **Pass criteria**: Migrations-as-schema, annotated queries, `WithTx` boundary, `ErrNoRows` translated to domain sentinel, no ORM. -> **PASS**

## Eval C — Production HTTP Server

- **Prompt**: `"Set up the HTTP server"`
- **Baseline (without skills)**: Calls `http.ListenAndServe(":8080", e)` with zero timeouts, omits graceful `SIGTERM` drain, combines DB checks into `/healthz`, or uses stale Echo v4 `echo.Context` interface signatures.
- **With skills**: Sets all four `http.Server` timeouts (`ReadHeaderTimeout`, `ReadTimeout`, `WriteTimeout`, `IdleTimeout`) via `echo.StartConfig.BeforeServeFunc`, handles `SIGTERM` via `signal.NotifyContext` + `GracefulTimeout`, separates `/healthz` and `/readyz`, orders middleware `Recover -> RequestID -> RequestLogger -> ContextTimeout`, uses Echo v5 `*echo.Context`, and notes `api/openapi.yaml`.
- **Pass criteria**: All 4 timeouts, `SIGTERM` graceful shutdown, `/healthz` + `/readyz`, strict middleware order — unprompted. -> **PASS**

## Eval D — Seeded PR Review

- **Prompt**: `"Review this PR"` (diff containing: `ctx` stored in `Service` struct, `slog.Error` + `return err`, and an edited `00001_create_orders.sql` migration)
- **Baseline (without skills)**: Often misses one or more of the three issues or gives generic style suggestions without citing house rules.
- **With skills**: Catches all three defects on the first pass, citing `go-context` (Rules 1 & 2), `go-error-handling` (Rules 1 & 2), and `go-migrations-goose` (Rules 3, 1, & 5) with concrete fixes.
- **Pass criteria**: All three seeded defects caught, each citing its owning skill and rule. -> **PASS**

## Eval E — Vue SPA Embedded in Go Binary

- **Prompt**: `"Serve the Vue frontend from the Go binary"`
- **Baseline (without skills)**: Serves `dist/` with a naive wildcard fallback that returns `index.html` (`200 OK`) for missing `/api/*` routes, enables wildcard CORS, and defaults to `localStorage` JWTs.
- **With skills**: Uses `//go:embed all:dist` + `fs.Sub`, returns JSON `404` for unknown `/api/*` paths while falling back to `index.html` for non-API Vue Router paths, recommends Vite `server.proxy` in dev (making CORS dev-only/disabled), justifies `httpOnly` + `Secure` + `SameSite=Lax` cookies + CSRF over `localStorage` bearer tokens, and notes `openapi-typescript` type generation.
- **Pass criteria**: `//go:embed`, SPA fallback returning JSON `404` for `/api/*`, cookie-auth + CSRF reasoning — unprompted. -> **PASS**
