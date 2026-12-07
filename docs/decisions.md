# Architectural & House Decisions

This document records the non-negotiable house positions for `go-agent-skills`. Every skill follows these decisions without re-litigating them.

## Baseline & Source Precedence

**Baseline**: Go **1.25**. Any feature introduced in a later Go release is explicitly version-gated with a minimum-version note and a Go 1.25-compatible fallback.

When sources disagree, skills resolve conflicts using this precedence ladder (highest to lowest):

1. **`docs/decisions.md`** (this document — house choices).
2. **Google Go Style Guide** (`google.github.io/styleguide/go`) — ordered Guide > Decisions > Best Practices.
3. **Go Code Review Comments** (`go.dev/wiki/CodeReviewComments`).
4. **Effective Go** (`go.dev/doc/effective_go`) — core idioms only; it predates modules, generics, `context`, and `log/slog`, so any rule conflicting with modern practice loses.
5. **Uber Go Style Guide** — production flavour and company-specific conventions; never presented as Go-team doctrine.
6. **100 Go Mistakes and How to Avoid Them** (Teiva Harsanyi, 2022) — pitfalls and subtle failure modes.

Go Proverbs are rationale, never normative rules. They appear only as reasoning inside `references/`.

---

## D1. Project Layout

- **Decided**: Progressive layout per `go.dev/doc/modules/layout` — start flat at the module root; add `internal/` for package privacy; add `cmd/<binary>/` only when a real executable exists.
- **Rejected**: `golang-standards/project-layout` and a default `pkg/` directory.
- **Reason**: `golang-standards/project-layout` is not an official Go standard; premature `pkg/`, `internal/`, and `cmd/` nesting creates empty indirection in small-to-medium services.

## D2. Data Access

- **Decided**: `pgx/v5` + `sqlc` (reading SQL queries and generating typed Go code). Dynamic queries with genuinely variable predicates may drop to bare `pgx` inside the store layer.
- **Rejected**: ORMs (`gorm`, `ent`, `bun`) for new code.
- **Reason**: ORMs hide generated SQL, invite N+1 queries, and couple domain structs to database tags. `sqlc` keeps SQL explicit and type-checked at build time.

## D3. Schema Migrations

- **Decided**: `goose`, append-only once merged, embedded into the binary via `//go:embed`. `sqlc` reads the `goose` migrations directory directly as its schema source.
- **Rejected**: Separate `schema.sql` files drifting from migrations, or editing already-merged migration files.
- **Reason**: Sharing one source of truth between `goose` and `sqlc` eliminates schema drift, and append-only migrations preserve production rollback/audit integrity.

## D4. HTTP Framework

- **Decided**: Echo **v5** (`github.com/labstack/echo/v5`, requires Go 1.25+), version-pinned. Handlers stay close to `net/http` idioms, and `c.Request().Context()` always propagates downstream to stores and clients.
- **Rejected**: Unpinned framework versions, `echo/v4` for new Go 1.25+ projects, or heavy batteries-included frameworks that hide `http.Server`.
- **Reason**: Echo major versions have broken APIs (v4 `echo.Context` interface vs v5 `*echo.Context` struct and `echo.StartConfig`). Pinning v5 keeps examples accurate while preserving stdlib `net/http` interoperability.

## D5. Error Handling

- **Decided**: Stdlib `errors` and `fmt.Errorf` only — `%w` by default for internal wrapping, `%v` at trust boundaries, `Err` sentinel vars or `*Error` types when callers must match (`errors.Is`/`errors.As`), and `errors.Join` for independent failures. An error is handled **once**: never log and return the same error.
- **Rejected**: Third-party error libraries (`pkg/errors`, `cockroachdb/errors`, `emperror`).
- **Reason**: Stdlib `errors` covers wrapping, unwrapping, multi-errors, and stack-free structured attribution via `log/slog` without dependency lock-in.

## D6. Logging

- **Decided**: Stdlib `log/slog` only, emitting structured JSON to `stderr` in containers.
- **Rejected**: `zap`, `zerolog`, `logrus`, and `fmt.Println` in production services.
- **Reason**: `log/slog` is in the standard library, integrates natively with Echo v5, and avoids third-party logger adapters across libraries.

## D7. Testing & Quality Gates

- **Decided**: Stdlib `testing` with table-driven subtests (`t.Run`) and `google/go-cmp` for structural diffs. Quality gate order: `go vet` -> `golangci-lint` -> `go test -race`. Use `goleak` for goroutine leaks, `testing` fuzzing for parsers, and `testing/synctest` (Go 1.25+) for deterministic concurrency tests.
- **Rejected**: `testify` as the default assertion library, and arbitrary coverage percentage mandates (such as "80% minimum").
- **Reason**: `go-cmp` produces clearer diffs without reflection-heavy assertion DSLs (teams already standardized on `testify` may keep it). Coverage is diagnostic information, not a correctness target.

## D8. Dependency Injection

- **Decided**: Manual constructor injection in `main` (or a dedicated `wire`-free app constructor). No global state, no `init()` wiring.
- **Rejected**: `google/wire`, `uber-go/dig`, `uber-go/fx`, and package-level singletons.
- **Reason**: Explicit constructor calls keep the dependency graph readable, compile-checked, and trivial to trace without codegen or runtime reflection.

## D9. Concurrency & Channels

- **Decided**: Channel buffer size `0` or `1`; any other size requires a written justification at the declaration site. Prefer `errgroup.WithContext` with `SetLimit` over hand-rolled `WaitGroup` fan-out. Every goroutine must have a documented lifetime and stop mechanism.
- **Rejected**: Arbitrary channel buffer sizes (e.g. `make(chan T, 100)`), fire-and-forget `go fn()`, and unbounded goroutine spawning.
- **Reason**: Unjustified buffers mask backpressure bugs; undocumented goroutines leak memory and sockets during shutdown.

## D10. Interfaces

- **Decided**: Define small interfaces (`1`–`2` methods) on the **consumer** side. Accept interfaces, return concrete types.
- **Rejected**: Producer-side "Java-style" mirror interfaces and fat service interfaces.
- **Reason**: Consumer-side interfaces keep dependencies decoupled, prevent import cycles, and let callers mock only what they actually use.
