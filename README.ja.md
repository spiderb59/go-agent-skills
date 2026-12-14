[English](README.md) | [日本語](README.ja.md)

# go-agent-skills

プロフェッショナルな **Go 1.25+** 開発のためのユニバーサルな **エージェントスキル**（`SKILL.md`）集。標準ライブラリ優先のイディオムから、現代的な本番スタック（**Echo v5**、**pgx v5**、**sqlc**、**goose**、**testcontainers**、**Vue 3 SPA + `//go:embed`**、**Docker**、**OpenTelemetry/Prometheus**、**環境変数設定**）までを網羅する。

---

## このリポジトリの特徴

1. **パッケージング規律**: すべての `SKILL.md` は `225` 行以下、深い解説は `references/`、機械検証できるルールには `scripts/` チェッカーを同梱し、各ルールの所有者は [RULE_OWNERSHIP.md](docs/RULE_OWNERSHIP.md) で **1 つ** に限定している。
2. **明確なハウス決定**: 不採用案と理由、および出典の優先順位を [decisions.ja.md](docs/decisions.ja.md)（英語版: [decisions.md](docs/decisions.md)）に明記している。
3. **空白領域スタックの網羅**: **Echo v5**、**`pgx/v5`**、**`sqlc`**、**`goose`**、**Go + Vue SPA `//go:embed` 統合**、**Docker デリバリ** の実戦ワークフローをバージョン固定で提供する。
4. **日英バイリンガル同期**: すべてのスキルに固定用語集（[glossary-ja.md](docs/glossary-ja.md)）に基づく `SKILL.ja.md` を同梱する。

> **翻訳同期ルール**: `SKILL.md` を変更する PR は、同じ PR 内で対応する `SKILL.ja.md` も同時に更新しなければならない。

---

## スキル一覧（20）

### Core（10）

| スキル | 対象範囲 | 英語 |
| :--- | :--- | :--- |
| [go-style-and-naming](skills/go-style-and-naming/SKILL.ja.md) | `gofmt`/`goimports`、`MixedCaps`、頭字語、レシーバ名・パッケージ名、Doc コメント、閉じた集合の型付き文字列列挙値、ブランク識別子 | [EN](skills/go-style-and-naming/SKILL.md) |
| [go-error-handling](skills/go-error-handling/SKILL.ja.md) | 標準 `errors`（`%w` 対 `%v`）、`Err`/`Error` 命名、`errors.Join`、1 回処理原則、型付き nil | [EN](skills/go-error-handling/SKILL.md) |
| [go-context](skills/go-context/SKILL.ja.md) | 第 1 引数 `ctx`、構造体格納禁止、デッドライン、型付き `context.Value`（`scripts/check_ctx.py`） | [EN](skills/go-context/SKILL.md) |
| [go-concurrency](skills/go-concurrency/SKILL.ja.md) | チャネルサイズ `0`/`1`、`errgroup.WithContext` + `SetLimit`、ゴルーチン寿命、ミューテックス、`synctest` | [EN](skills/go-concurrency/SKILL.md) |
| [go-interfaces-and-design](skills/go-interfaces-and-design/SKILL.ja.md) | 利用側の小さなインターフェース、インターフェース受け取り／具象型返却、手動 DI、Options、ハンドラとサービスの分離、利用側基準のインターフェース、型 switch の抑制、必要な場合のみのジェネリクス | [EN](skills/go-interfaces-and-design/SKILL.md) |
| [go-testing](skills/go-testing/SKILL.ja.md) | テーブル駆動 `t.Run`、`go-cmp`、`t.Helper()`、ファジング、`b.Loop()`、診断的カバレッジ | [EN](skills/go-testing/SKILL.md) |
| [go-project-layout](skills/go-project-layout/SKILL.ja.md) | 段階的構成（`internal/`, `cmd/`）、`pkg/` なし、パッケージ依存の向き、1 ファイル 1 関心事、薄い `main` | [EN](skills/go-project-layout/SKILL.md) |
| [go-logging](skills/go-logging/SKILL.ja.md) | `log/slog` による `stderr` JSON 出力、静的メッセージ、エラー属性、`*Context` メソッド | [EN](skills/go-logging/SKILL.md) |
| [go-quality-gates](skills/go-quality-gates/SKILL.ja.md) | 厳選 `golangci-lint` v2、`go vet`、`-race`、CI、Go バージョン同期（`scripts/check_go_version.py`） | [EN](skills/go-quality-gates/SKILL.md) |
| [go-security](skills/go-security/SKILL.ja.md) | 境界検証、パラメータ化 SQL、TLS 1.2+、シークレット管理、`govulncheck` | [EN](skills/go-security/SKILL.md) |

### Stack（10）

| スキル | 対象範囲 | 英語 |
| :--- | :--- | :--- |
| [go-http-production](skills/go-http-production/SKILL.ja.md) | `http.Server` 4 タイムアウト、`SIGTERM` ドレイン、`/healthz` + `/readyz`、ミドルウェア順、OpenAPI | [EN](skills/go-http-production/SKILL.md) |
| [go-echo](skills/go-echo/SKILL.ja.md) | Echo **v5**（`*echo.Context`）、ルートグループ、`HTTPErrorHandler`、`Bind`/`Validate`、`StartConfig` | [EN](skills/go-echo/SKILL.md) |
| [go-pgx-deep](skills/go-pgx-deep/SKILL.ja.md) | 単一 `pgxpool.Pool`、DB 容量サイジング、`pgtype`、`Batch`/`CopyFrom`、`PgError`、`LISTEN/NOTIFY` | [EN](skills/go-pgx-deep/SKILL.md) |
| [go-sqlc-workflow](skills/go-sqlc-workflow/SKILL.ja.md) | `sqlc.yaml` v2（`pgx/v5`）、`goose` スキーマ連携、アノテーション、`WithTx`、CI 乖離チェック | [EN](skills/go-sqlc-workflow/SKILL.md) |
| [go-migrations-goose](skills/go-migrations-goose/SKILL.ja.md) | 連番 SQL、`-- +goose Up/Down`、`//go:embed`、追記専用、拡張・縮小パターン | [EN](skills/go-migrations-goose/SKILL.md) |
| [go-postgres-testing](skills/go-postgres-testing/SKILL.ja.md) | `testcontainers-go` + `goose` + `sqlc`、テスト毎 DB 分離並列安全、`-short` スキップ | [EN](skills/go-postgres-testing/SKILL.md) |
| [go-vue-spa-integration](skills/go-vue-spa-integration/SKILL.ja.md) | Vite プロキシ、`//go:embed` SPA、`/api/*` JSON `404`、`httpOnly` Cookie + CSRF、OpenAPI TS | [EN](skills/go-vue-spa-integration/SKILL.md) |
| [go-docker-delivery](skills/go-docker-delivery/SKILL.ja.md) | マルチステージ BuildKit キャッシュ、`CGO_ENABLED=0`、`distroless:nonroot`、`-trimpath`/`-ldflags`、compose | [EN](skills/go-docker-delivery/SKILL.md) |
| [go-observability](skills/go-observability/SKILL.ja.md) | `slog` + OTel トレース + Prometheus RED メトリクス、`otelpgx`、分離 `/metrics` & `pprof` | [EN](skills/go-observability/SKILL.md) |
| [go-config](skills/go-config/SKILL.ja.md) | 環境変数ベース `Config`、起動時フェイルファスト検証、グローバル禁止、伏せ字、Viper 不採用 | [EN](skills/go-config/SKILL.md) |

---

## インストール

### `npx skills`（汎用）

```bash
npx skills add spiderb59/go-agent-skills
```

### Claude Code

```text
/plugin marketplace add spiderb59/go-agent-skills
/plugin install go-agent-skills@go-agent-skills
```

### Cursor

`.cursor-plugin/marketplace.json` 経由で追加するか、`.cursor/skills/` に配置する。

### Antigravity / Copilot / Codex / Windsurf

- **Antigravity**: `plugin.json` からプラグインとして導入するか、`skills/` を `.gemini/skills/` にコピーする。
- **GitHub Copilot**: `skills/` を `.github/skills/` にコピーまたはシンボリックリンクする。
- **Codex / Windsurf**: `skills/` を `.agents/skills/` または `.windsurf/skills/` にコピーまたはシンボリックリンクする。

---

## 検証とビヘイビア評価

```bash
python3 scripts/validate.py --min-skills 20
```

5 つのビヘイビア評価（`A`〜`E`）はすべて独立コンテキストのサブエージェント実行で初回合格した。詳細は [docs/evals.md](docs/evals.md) を参照。

---

## 著者について

**Shital Mainali** — 大阪を拠点とするバックエンドエンジニア。[Travel & Transit](https://travel-transit.com) を開発・運営している。

- GitHub: [https://github.com/spiderb59](https://github.com/spiderb59)
- LinkedIn: [https://www.linkedin.com/in/shitalmainali](https://www.linkedin.com/in/shitalmainali)

## ライセンス

[MIT](LICENSE)
