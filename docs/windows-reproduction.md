# Windows 再現手順

Windows x64 の MSVC 環境で、[ビルド手順](../README.md)と同じ PowerShell を使い、Cargo.toml があるディレクトリから実行します。日本語の描画試験には固定版の craft-fonts を使用します。

```powershell
$env:CARGO_TARGET_DIR = Join-Path $PWD "target"
cargo fetch --locked --target x86_64-pc-windows-msvc
cargo fmt --all -- --check
cargo test --locked --offline -j 4 -p alt-pptx --bins
cargo test --locked --offline -j 4 -p alt-pptx-mcp --lib
cargo test --workspace --locked --offline -j 4 --no-fail-fast
cargo clippy --workspace --all-targets --locked --offline -j 4 -- -D warnings
```

実行時の依存取得エラーやリンク失敗はテスト未実行として扱う。既存の dist は検証済みの置換候補ができるまで保全する。
