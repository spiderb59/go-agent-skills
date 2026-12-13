# 日本語用語集 / Japanese Glossary (`glossary-ja.md`)

All `SKILL.ja.md`, `README.ja.md`, and `docs/decisions.ja.md` files MUST use this fixed English -> Japanese term mapping.

## Style Rules

- **Register**: Concise technical Japanese (`である体`), Zenn/Qiita register.
- **Loanwords**: Keep established katakana terms (`インターフェース`, `ハンドラ`, `ミドルウェア`, `コンテキスト`).
- **Code blocks**: Copy fenced code blocks byte-identical from the English canonical file. Translate only prose, headings, table cells, and checklist items.
- **Sync rule**: Any PR modifying a `SKILL.md` must update its `SKILL.ja.md` in the same PR.

## Fixed Term Map

| English | Japanese | Notes |
| :--- | :--- | :--- |
| agent skill | エージェントスキル | |
| append-only | 追記専用 | For migrations |
| blank identifier | ブランク識別子 | `_` |
| channel | チャネル | |
| closed set | 閉じた集合 | Typed string constants + `Valid()` |
| consumer side | 利用側 | For interface definitions |
| context | コンテキスト | `context.Context` |
| context cancellation | コンテキストのキャンセル | |
| deadline | デッドライン | |
| dependency injection | 依存性注入 | |
| domain error | ドメインエラー | |
| drift check | 乖離チェック | For `sqlc` generated code |
| embedding | 埋め込み | Struct/interface embedding or `//go:embed` |
| error wrapping | エラーのラップ | |
| expand/contract | 拡張・縮小 | Zero-downtime migration pattern |
| fail-fast | フェイルファスト | |
| functional options | Functional Options パターン | Keep established name |
| generics | ジェネリクス | |
| goroutine | ゴルーチン | |
| graceful shutdown | グレースフルシャットダウン | |
| handler | ハンドラ | |
| health check | ヘルスチェック | |
| idiomatic | イディオマティック | |
| in-flight request | 処理中リクエスト | |
| initialism | 頭字語 | e.g., `ID`, `URL`, `HTTP` |
| interface | インターフェース | |
| linter | リンター | |
| middleware | ミドルウェア | |
| migration | マイグレーション | |
| mutex | ミューテックス | |
| producer side | 提供側 | |
| quality gate | 品質ゲート | |
| race condition | データ競合 | |
| receiver | レシーバ | |
| route group | ルートグループ | |
| sentinel error | センチネルエラー | |
| static binary | 静的バイナリ | |
| structured logging | 構造化ロギング | |
| table-driven test | テーブル駆動テスト | |
| timeout | タイムアウト | |
| transaction boundary | トランザクション境界 | |
| trust boundary | 信頼境界 | |
| type switch | 型 switch | |
| typed nil | 型付き nil | |
| zero value | ゼロ値 | |
